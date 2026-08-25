import json
import os
import subprocess
import time
import urllib.request
import urllib.parse
from pathlib import Path

BASE = "https://api.telegram.org/bot{token}/{method}"
CONFIG = Path(__file__).parent / "config.json"
VAULT = os.path.expanduser("~/otak-buku")
INBOX = Path(VAULT) / "raw" / "inbox"
MAX_TG = 4096


def load_config():
    return json.loads(CONFIG.read_text())


def save_config(cfg):
    CONFIG.write_text(json.dumps(cfg, indent=2))


def api(token, method, **params):
    url = BASE.format(token=token, method=method)
    data = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(url, data=data)
    with urllib.request.urlopen(req, timeout=70) as r:
        result = json.loads(r.read())
    if not result.get("ok"):
        raise RuntimeError(f"API {method}: {result}")
    return result["result"]


def send(token, chat_id, text):
    for i in range(0, len(text), MAX_TG):
        api(token, "sendMessage", chat_id=chat_id, text=text[i:i + MAX_TG])


def typing(token, chat_id):
    try:
        api(token, "sendChatAction", chat_id=chat_id, action="typing")
    except Exception:
        pass


def ask_opencode(question):
    proc = subprocess.run(
        ["opencode", "run", question],
        cwd=VAULT, capture_output=True, text=True, timeout=600,
    )
    out = (proc.stdout or "").strip()
    err = (proc.stderr or "").strip()
    return out or err or "(tidak ada jawaban)"


def handle_message(token, msg, cfg):
    chat_id = msg["chat"]["id"]
    user = msg.get("from", {})
    uid = user.get("id")

    if cfg.get("owner_id") is None:
        cfg["owner_id"] = uid
        cfg["owner_username"] = user.get("username")
        save_config(cfg)
        send(token, chat_id,
             f"Selamat datang! Anda terdaftar sebagai pemilik Pustaka Buku "
             f"(id: {uid}). Bot ini sekarang hanya akan menuruti Anda.")
        return

    if uid != cfg.get("owner_id"):
        send(token, chat_id, "Maaf, bot ini privat. Hanya pemilik yang bisa menggunakannya.")
        return

    if "document" in msg:
        doc = msg["document"]
        name = doc.get("file_name") or f"file-{doc['file_id'][:8]}"
        safe = "".join(c for c in name if c.isalnum() or c in "._- ") or "tanpa-nama"
        dest = INBOX / f"{int(time.time())}-{safe}"
        info = api(token, "getFile", file_id=doc["file_id"])
        url = f"https://api.telegram.org/file/bot{token}/{info['file_path']}"
        urllib.request.urlretrieve(url, dest)
        send(token, chat_id,
             f"📄 Tersimpan: raw/inbox/{dest.name}\n"
             f"Ukuran {doc.get('file_size', 0)} byte.\n"
             f"Ketik 'ingest {dest.name}' untuk memprosesnya ke wiki.")
        return

    text = (msg.get("text") or "").strip()
    if not text:
        return

    if text.startswith("/start"):
        send(token, chat_id,
             "🧠 Pustaka Buku siap.\n\n"
             "• Kirim pesan teks apa pun → saya jawab dari wiki bisnis buku Anda\n"
             "• Kirim dokumen → masuk raw/inbox/\n"
             "• 'ingest' → proses inbox ke wiki\n"
             "• '/lint' → cek kesehatan otak\n"
             "• '/status' → kondisi sistem")
        return

    if text == "/status":
        tunnel = subprocess.run(["pgrep", "-f", "cloudflared tunnel"],
                                capture_output=True, text=True)
        send(token, chat_id,
             f"Vault: {'✅' if os.path.isdir(VAULT) else '❌'} {VAULT}\n"
             f"Tunnel ai.oikoumene.id: {'✅' if tunnel.stdout.strip() else '❌'}\n"
             f"Inbox: {len(list(INBOX.glob('*')))} item")
        return

    typing(token, chat_id)
    answer = ask_opencode(text)
    send(token, chat_id, answer)


def main():
    token = load_config().get("telegram_token")
    if not token:
        raise SystemExit("Isi telegram_token di gateway/config.json dulu.")
    offset = 0
    print("Telegram bot polling...", flush=True)
    while True:
        try:
            updates = api(token, "getUpdates", offset=offset, timeout=50)
            for u in updates:
                offset = u["update_id"] + 1
                msg = u.get("message")
                if not msg:
                    continue
                try:
                    handle_message(token, msg, load_config())
                except Exception as e:
                    print(f"ERROR handling: {e}", flush=True)
                    try:
                        send(token, msg["chat"]["id"], f"⚠️ Error internal: {e}")
                    except Exception:
                        pass
        except Exception as e:
            print(f"POLL ERROR: {e}; retry 5s", flush=True)
            time.sleep(5)


if __name__ == "__main__":
    main()
