import base64
import html
import json
import os
import re
import subprocess
import secrets
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import markdown

VAULT = Path.home() / "otak-buku"
CONFIG_PATH = VAULT / "gateway" / "config.json"
WIKI = VAULT / "wiki"
OUTPUT = VAULT / "output"

MD_EXT = ["tables", "fenced_code", "nl2br"]

STYLE = """
body{font-family:system-ui,sans-serif;background:#0f172a;color:#e2e8f0;margin:0}
nav{background:#1e293b;padding:12px 24px;display:flex;gap:20px;align-items:center;flex-wrap:wrap}
nav a{color:#38bdf8;text-decoration:none;font-weight:600}
main{max-width:860px;margin:0 auto;padding:28px 20px}
h1,h2,h3{color:#7dd3fc}
a{color:#38bdf8}
code,pre{background:#1e293b;border-radius:6px;padding:2px 6px;overflow-x:auto}
table{border-collapse:collapse}td,th{border:1px solid #334155;padding:6px 10px}
.card{background:#1e293b;border-radius:12px;padding:18px;margin-bottom:16px}
.muted{color:#94a3b8;font-size:.9em}
audio,video{width:100%;margin-top:8px}
input[type=text]{width:70%;padding:10px;border-radius:8px;border:1px solid #334155;background:#0f172a;color:#e2e8f0}
button{padding:10px 18px;border-radius:8px;border:0;background:#38bdf8;color:#0f172a;font-weight:700;cursor:pointer}
.badge{display:inline-block;padding:2px 10px;border-radius:99px;font-size:.8em;background:#134e4a;color:#5eead4}
"""


def cfg():
    return json.loads(CONFIG_PATH.read_text())


def md_to_html(text):
    def wikilink(m):
        target = m.group(1).strip()
        label = (m.group(2) or target).strip() if m.group(2) else target
        return f'<a href="/wiki/{target}.md">{html.escape(label)}</a>'
    text = re.sub(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", wikilink, text)
    text = re.sub(r"\]\((?!https?://|/|#)([^)]+\.md)\)", lambda m: f"](/raw-src/{m.group(1)})", text)
    return markdown.markdown(text, extensions=MD_EXT)


def page(title, body):
    return f"""<!doctype html><html lang="id"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} — Pustaka Buku</title><style>{STYLE}</style></head>
<body><nav><strong style="color:#e2e8f0">🧠 Pustaka Buku</strong>
<a href="/">Dashboard</a><a href="/wiki/index.md">Wiki</a><a href="/log.md">Log</a>
<a href="/outputs">Podcast & Video</a><a href="/diagram">Diagram</a><a href="/ask">Tanya</a></nav>
<main>{body}</main></body></html>"""


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="text/html; charset=utf-8"):
        data = body if isinstance(body, bytes) else body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _authed(self):
        auth = self.headers.get("Authorization", "")
        if not auth.startswith("Basic "):
            return False
        try:
            decoded = base64.b64decode(auth[6:]).decode()
        except Exception:
            return False
        user, _, pw = decoded.partition(":")
        c = cfg().get("basic_auth", {})
        return secrets.compare_digest(f"{user}:{pw}", f"{c.get('user')}:{c.get('password')}")

    def _deny(self):
        self.send_response(401)
        self.send_header("WWW-Authenticate", 'Basic realm="Pustaka Buku"')
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(b"<h1>401 Login diperlukan</h1>")

    def _safe_path(self, base, rel):
        p = (base / rel).resolve()
        return p if str(p).startswith(str(base.resolve())) and p.is_file() else None

    # ---------- GET ----------
    def do_GET(self):
        if self.path == "/health":
            ok = WIKI.is_dir()
            return self._send(200, json.dumps({"service": "otak-buku-gateway", "status": "ok" if ok else "degraded"}), "application/json")

        if not self._authed():
            return self._deny()

        path = self.path.split("?")[0]
        try:
            if path in ("/", "/index"):
                return self.dashboard()
            if path.startswith("/wiki/"):
                rel = path[len("/wiki/"):]
                f = self._safe_path(WIKI, rel) or self._safe_path(WIKI, rel + ".md") or self._safe_path(WIKI, rel + "/index.md")
                if not f:
                    return self._send(404, page("404", "<h1>Halaman tidak ada</h1>"))
                raw = f.read_text(encoding="utf-8")
                title_m = re.search(r"^title:\s*(.+)$", raw[:400], re.M)
                title = title_m.group(1) if title_m else f.stem
                body_md = re.sub(r"^---\n.*?\n---\n", "", raw, count=1, flags=re.S)
                back = '<p><a href="/wiki/index.md">← indeks wiki</a></p>' if rel != "index.md" else ""
                return self._send(200, page(title, back + md_to_html(body_md)))
            if path == "/log.md":
                log = VAULT / "log.md"
                return self._send(200, page("Log Operasi", md_to_html(log.read_text(encoding="utf-8"))))
            if path == "/outputs":
                return self.outputs()
            if path == "/diagram":
                return self._send(200, page("Diagram", DIAGRAM_SVG))
            if path.startswith("/files/"):
                parts = path[len("/files/"):].split("/", 1)
                kind = parts[0] if parts else ""
                name = parts[1] if len(parts) > 1 else ""
                f = self._safe_path(OUTPUT / kind, Path(name).name)
                if not f:
                    return self._send(404, page("404", "<h1>File tidak ada</h1>"))
                ctype = {".mp3": "audio/mpeg", ".mp4": "video/mp4", ".png": "image/png", ".pdf": "application/pdf"}.get(f.suffix, "application/octet-stream")
                return self._send(200, f.read_bytes(), ctype)
            if path == "/ask":
                return self._send(200, page("Tanya Pustaka Buku", ask_form(None)))
            if path.startswith("/raw-src/"):
                rel = path[len("/raw-src/"):]
                src = self._safe_path(VAULT, rel.replace("../", ""))
                if not src or "/raw/" not in str(src):
                    return self._send(404, page("404", "<h1>Sumber tidak ada</h1>"))
                raw = src.read_text(encoding="utf-8")
                return self._send(200, page(src.name, f'<p class="muted">Sumber mentah (read-only): <code>{html.escape(str(src.relative_to(VAULT)))}</code></p>' + md_to_html(raw)))
            return self._send(404, page("404", "<h1>Tidak ada</h1>"))
        except BrokenPipeError:
            pass
        except Exception as e:
            try:
                self._send(500, page("Error", f"<h1>Error</h1><pre>{html.escape(str(e))}</pre>"))
            except Exception:
                pass

    # ---------- POST ----------
    def do_POST(self):
        if not self._authed():
            return self._deny()
        length = int(self.headers.get("Content-Length", 0))
        form = self.rfile.read(length).decode()
        params = dict(p.split("=", 1) for p in form.split("&") if "=" in p)
        q = params.get("q", "")
        import urllib.parse
        q = urllib.parse.unquote_plus(q).strip()
        if not q:
            return self._send(200, page("Tanya", ask_form("(pertanyaan kosong)")))
        proc = subprocess.run(["opencode", "run", q], cwd=VAULT, capture_output=True, text=True, timeout=900)
        answer = (proc.stdout or proc.stderr or "(kosong)").strip()
        return self._send(200, page("Jawaban", ask_form(q) + f'<div class="card"><h2>Jawaban</h2>\n{md_to_html(answer)}</div>'))

    # ---------- views ----------
    def dashboard(self):
        n_pages = len(list(WIKI.rglob("*.md")))
        n_inbox = len(list((VAULT / "raw/inbox").glob("*")))
        outs = list((OUTPUT / "podcast").glob("*.mp3")) + list((OUTPUT / "video").glob("*.mp4"))
        entries = re.findall(r"^## (.+)$", (VAULT / "log.md").read_text(), re.M)[-6:][::-1]
        log_html = "".join(f"<li>{html.escape(e)}</li>" for e in entries)
        body = f"""
<h1>Dashboard</h1>
<div class="card"><span class="badge">LIVE</span> <b>ai.oikoumene.id</b>
<p>📄 {n_pages} halaman wiki &nbsp;·&nbsp; 📥 {n_inbox} item inbox &nbsp;·&nbsp; 🎧 {len(outs)} output audio/video</p></div>
<div class="card"><h3>Aktivitas terakhir</h3><ul>{log_html}</ul></div>
<div class="card"><h3>Aksi cepat</h3>
<ul><li><a href="/wiki/index.md">Baca wiki</a></li><li><a href="/outputs">Dengar/lihat hasil</a></li>
<li><a href="/ask">Tanya otak bisnis Anda</a></li></ul>
<p class="muted">Ingest dokumen tetap via Telegram (@ai0iko_bot) atau sesi opencode.</p></div>"""
        return self._send(200, page("Dashboard", body))

    def outputs(self):
        rows = []
        labels = {"podcast": "🎧 Podcast", "video": "🎬 Video"}
        for kind in ("podcast", "video"):
            files = sorted((OUTPUT / kind).glob("*"), key=lambda p: p.stat().st_mtime, reverse=True)
            for f in files:
                if f.suffix == ".mp3":
                    player = f'<audio controls preload="none" src="/files/{kind}/{f.name}"></audio>'
                elif f.suffix == ".mp4":
                    player = f'<video controls preload="none" src="/files/{kind}/{f.name}"></video>'
                else:
                    continue
                rows.append(f'<div class="card">{labels[kind]} — <b>{html.escape(f.name)}</b>{player}</div>')
        if not rows:
            rows = ["<p>Belum ada output. Buat via Telegram atau opencode: 'buat podcast dari sintesis'.</p>"]
        return self._send(200, page("Outputs", "\n".join(rows)))


def ask_form(prefill_q):
    val = html.escape(prefill_q or "", quote=True)
    return f"""<h1>Tanya Pustaka Buku</h1>
<form method="post" action="/ask">
<input type="text" name="q" value="{val}" placeholder="mis. Strategi harga buku pertama saya?" autofocus>
<button type="submit">Tanya</button></form>
<p class="muted">Menjawab dari isi vault via opencode — bisa memakan waktu 1–5 menit.</p>"""


def _box(x, y, w, h, title, sub="", fill="#1e293b", stroke="#38bdf8"):
    sub_tsp = f'<tspan x="{x + w / 2}" dy="22" font-size="13" fill="#94a3b8">{html.escape(sub)}</tspan>' if sub else ""
    return f'''<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="2"/>
<text x="{x + w / 2}" y="{y + (28 if sub else 38)}" text-anchor="middle" font-size="17" font-weight="700" fill="#e2e8f0">{html.escape(title)}{sub_tsp}</text>'''


def _arrow(x1, y1, x2, y2, label="", color="#38bdf8", dashed=False):
    dash = 'stroke-dasharray="6 5"' if dashed else ""
    lbl = f'<text x="{(x1 + x2) / 2}" y="{(y1 + y2) / 2 - 8}" text-anchor="middle" font-size="13" fill="#94a3b8">{html.escape(label)}</text>' if label else ""
    mx = (x1 + x2) / 2
    return f'''{lbl}<path d="M {x1} {y1} L {mx} {y1} L {mx} {y2} L {x2 - 6} {y2}" fill="none" stroke="{color}" stroke-width="2" {dash}/>
<polygon points="{x2},{y2} {x2 - 9},{y2 - 5} {x2 - 9},{y2 + 5}" fill="{color}"/>'''


DIAGRAM_SVG = f"""<div class="card"><h2>Peta Arsitektur Pustaka Buku</h2></div>
<div style="overflow-x:auto"><svg viewBox="0 0 900 700" style="min-width:720px;width:100%;height:auto" xmlns="http://www.w3.org/2000/svg">
<text x="450" y="26" text-anchor="middle" font-size="15" fill="#94a3b8">3 PINTU MASUK — SATU OTAK YANG SAMA</text>

{_box(20, 45, 260, 74, "📱 Telegram", "@ai0iko_bot · polling")}
{_box(320, 45, 260, 74, "🌐 WebUI", "ai.oikoumene.id · Basic Auth")}
{_box(620, 45, 260, 74, "💻 opencode / Obsidian", "sesi penuh di laptop")}

{_arrow(150, 119, 400, 168)}
{_arrow(450, 119, 450, 168)}
{_arrow(750, 119, 500, 168)}

{_box(280, 172, 340, 58, "☁️ Cloudflare Tunnel", "", "#0c4a6e")}
{_arrow(450, 230, 450, 258)}

{_box(280, 262, 340, 58, "⚙️ Gateway + Agen opencode", "server.py :8787 · telegram_bot.py", "#134e4a", "#5eead4")}

{_arrow(200, 320, 160, 392, "perintah pemilik")}
{_arrow(450, 320, 450, 392)}
{_arrow(700, 320, 740, 392)}

{_box(30, 396, 260, 96, "📁 raw/", "sumber mentah — suci, tak pernah diedit", "#450a0a", "#f87171")}
{_box(320, 396, 260, 96, "🧠 wiki/", "pengetahuan milik agen", "#134e4a", "#5eead4")}
{_box(610, 396, 260, 96, "📜 log.md", "kronologi semua operasi", "#1e293b")}

{_arrow(160, 492, 380, 496, "ingest", "#f87171")}
{_arrow(520, 492, 610, 455, "", "#94a3b8", True)}
{_arrow(610, 435, 520, 468, "", "#94a3b8", True)}

{_arrow(450, 492, 450, 552, "query · lint · triage")}

{_box(180, 556, 540, 66, "🎧 podcast · 🎬 video · 📊 analisis", "output yang menggumpal — jawaban bagus disimpan balik ke wiki", "#312e81", "#a5b4fc")}
{_arrow(380, 622, 380, 660, "", "#a5b4fc", True)}
<text x="450" y="682" text-anchor="middle" font-size="13" fill="#94a3b8">↺ hasil &amp; jawaban bernilai kembali memperkaya wiki — efek compounding</text>
</svg></div>
<p class="muted">💡 Untuk graf pengetahuan antar-halaman (siapa terhubung ke siapa): buka vault di aplikasi <b>Obsidian</b> → ikon <b>Graph View</b>.</p>"""


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8787"))
    print(f"Pustaka Buku WebUI on :{port}", flush=True)
    ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
