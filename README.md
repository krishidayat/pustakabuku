# Pustaka Buku 🧠📚

*Second brain* (otak kedua) untuk bisnis buku & penulisan — pola **LLM Wiki**
dari [Andrej Karpathy](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f),
dioperasikan lewat [opencode](https://opencode.ai).

Alih-alih RAG yang mencari ulang dokumen setiap kali bertanya, sistem ini
memelihara **wiki permanen** yang saling terhubung: setiap sumber baru
di-*ingest*, diintegrasikan ke halaman yang ada, kontradiksi ditandai,
dan jawaban bernilai disimpan kembali — pengetahuan terus menggumpal.

## Struktur

```
AGENTS.md            skema & aturan main wiki (dibaca otomatis oleh agen)
PANDUAN.md           manual penggunaan harian
raw/                 sumber mentah immutable (inbox, naskah, pasar, operasional)
wiki/                halaman milik agen (karya, audiens, konsep, mitra, sintesis)
log.md               kronologi semua operasi
gateway/             server WebUI + bot Telegram (config.json = rahasia, tidak di-commit)
.opencode/skill/     skill: ingest, lint, triage, podcast (TTS), video (PIL+ffmpeg)
output/              hasil podcast/video (tidak di-commit)
```

## Menjalankan di server baru

1. Install dependensi:
   ```bash
   apt update && apt install -y python3-pip curl fonts-dejavu-core ffmpeg
   pip3 install --user edge-tts markdown pillow
   curl -fsSL https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64 -o /usr/local/bin/cloudflared && chmod +x /usr/local/bin/cloudflared
   ```
2. Salin `gateway/config.example.json` → `gateway/config.json`, isi token bot & password.
3. Jalankan:
   ```bash
   python3 gateway/server.py          # WebUI :8787
   python3 gateway/telegram_bot.py    # bot polling
   cloudflared tunnel run <nama>      # publik via Cloudflare
   ```
4. Buka `PANDUAN.md` untuk cara pakai sehari-hari.
