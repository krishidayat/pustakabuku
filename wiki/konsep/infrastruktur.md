---
title: Infrastruktur Gateway Pustaka Buku
type: konsep
updated: 2026-08-24
sources: 0
status: aktif
---

# Infrastruktur: ai.oikoumene.id

Keputusan pemilik (2026-08-24): sistem Pustaka Buku (vault + gateway chat) memakai domain **ai.oikoumene.id**, subdomain dari bisnis buku oikoumene.id.

## Arsitektur Terpilih *(revisi 2026-08-25)*

**Server produksi: VPS 43.156.59.245 (ubuntu)** — bersama webapp MBY (`makanbarengyesus.web.id`, Next.js :3000/:3001).

```
[WA/TG/Discord] [WebUI]
        ↓ https://ai.oikoumene.id (Cloudflare Edge)
   cloudflared tunnel  ← systemd: pustakabuku-tunnel
        ↓ localhost:8787
   gateway/server.py    ← systemd: pustakabuku-gateway
   telegram_bot.py      ← systemd: pustakabuku-bot
        ↓
   ~/otak-buku (vault produksi)
```

Semua layanan `Restart=always` + autostart saat reboot. Evonic sudah dihapus dari VPS (2026-08-25). Mesin laptop = cadangan/referensi (sinkron via GitHub krishidayat/pustakabuku).

## Peta Endpoint (rencana)

| Path | Fungsi |
|---|---|
| `/` | **WebUI dashboard** (Basic Auth): status, aktivitas, tautan cepat |
| `/wiki/<halaman>` | Pembaca wiki ter-render (default: `index.md`) |
| `/log.md` | Log operasi |
| `/outputs` | Pemutar podcast & video |
| `/ask` | Tanya-jawab via opencode dari browser |
| `/health` | Status publik (tanpa login) |
| `/webhook/wa` | Callback WhatsApp Business Cloud API |

## Prasyarat

1. DNS `oikoumene.id` dikelola (atau dipindahkan) ke Cloudflare.
2. `cloudflared` login sekali oleh pemilik (autentikasi browser).
3. Record CNAME tunnel `ai` dibuat otomatis oleh `cloudflared tunnel route dns`.

## Status

- [x] Keputusan domain dicatat
- [x] DNS oikoumene.id di Cloudflare (nameserver rick & jasmine)
- [x] cloudflared 2026.8.2 terpasang; tunnel `otak-buku` id `1584e097-5a7e-41e5-85bd-81f13fb040c2`; CNAME `ai` dibuat
- [x] Gateway berjalan (`gateway/server.py`, port 8787) — `/health` live di https://ai.oikoumene.id/health sejak 2026-08-24
- [x] Bot Telegram aktif & teruji — @ai0iko_bot, owner Krishidayat (5562385069), polling sejak 2026-08-24
- [ ] Bot Discord
- [ ] WhatsApp Cloud API (webhook: `/webhook/wa`)

Catatan operasional: gateway & tunnel berjalan via nohup (log di /tmp/opencode/gateway.log dan tunnel.log). Untuk permanen setelah reboot perlu mekanisme autostart tingkat user.
