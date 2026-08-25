# Arsip Sesi Pembangunan Pustaka Buku — 24–25 Agustus 2026

Catatan lengkap bagaimana sistem ini dibangun dari nol hingga produksi.
Disimpan sebagai sumber sejarah proyek (raw = immutable).

## Hari 1 (24 Aug) — Fondasi di laptop

1. **Studi**: video Last Minute Creator "Otak Bisnis" + pola LLM Wiki Karpathy → diringkas ke `wiki/konsep/llm-wiki`.
2. **Vault dibangun**: struktur raw/wiki/log + `AGENTS.md` (skema ingest/query/lint/triage khusus bisnis buku).
3. **Uji tuntas**: ingest pertama (gist Karpathy), query bersitasi, lint deteksi broken-link/orphan — semua lolos.
4. **Dependensi lokal** (tanpa sudo): edge-tts 7.2.8, ffmpeg statis, node 22 + marp 4.5.0, Pillow, font DejaVu.
5. **Skills dibuat** (`.opencode/skill/`): ingest, lint, triage, podcast (`tts_podcast.py`, TTS 2 suara id-ID), video (`make_video.py`, PIL+ffmpeg — marp diganti karena butuh browser).
6. **Uji output**: podcast `llm-wiki` 97,7 dtk ✅ · video tes 26,5 dtk ✅.

## Hari 1–2 — Infrastruktur publik

7. **Domain ditetapkan pemilik**: `ai.oikoumene.id`.
8. **Cloudflare Tunnel**: login + tunnel `otak-buku` (id 1584e097…) + CNAME `ai`.
9. **Gateway** `server.py` :8787 → `/health` live.
10. **Bot Telegram @ai0iko_bot**: token dipasang, auto-pairing owner (Krishidayat, 5562385069) — terbukti dari HP.
11. **Rebranding** "Otak Buku" → **"Pustaka Buku"** dieksekusi oleh bot sendiri via Telegram (+ lahir 4 halaman karya penulis rohani: Nouwen, JWA, YMI, MBY).
12. **WebUI v2**: dashboard, pembaca wiki, log, pemutar output, halaman `/diagram` (SVG arsitektur), form `/ask`; Basic Auth.

## Hari 2 (25 Aug) — Migrasi produksi ke VPS

13. **Repo GitHub**: `krishidayat/pustakabuku` (deploy key ed25519, branch main).
14. **VPS 43.156.59.245** disurvei: nginx + webapp MBY (bengkelttm Next.js :3000/:3001) + authoragent + evonic (:8080).
15. **Evonic dihapus** atas instruksi pemilik (service systemd + folder 539MB; backup dibatalkan karena kosong).
16. **Pustaka Buku dipindah** ke `/home/ubuntu/otak-buku` + dependensi terpasang.
17. **3 service systemd** (enable + Restart=always): `pustakabuku-gateway`, `-bot`, `-tunnel`.
18. **Tunnel & bot dipindah** dari laptop; verifikasi publik lolos (health/diagram/bot). Laptop jadi salinan dingin.
19. **Password SSH VPS** diganti pemilik; alat otomatis diperbarui.

## Keputusan Penting

| Keputusan | Alasan |
|---|---|
| Pola LLM Wiki, bukan RAG | Pengetahuan menggumpal, konsistensi lore terjaga |
| Evonic tidak dipakai | Terlalu rumit; roadmap Pustaka Buku lebih jelas |
| Produksi di VPS MBY | Satu atap dengan web kolaborasi nulis |
| `ai.makanbarengyesus.web.id` tidak disentuh | Instruksi pemilik |

## Rahasia & Kredensial (lokasi, bukan isinya)

- Token Telegram + Basic Auth: `gateway/config.json` di VPS (tidak masuk repo).
- Kredensial Cloudflare Tunnel: `~/.cloudflared/` di VPS dan laptop.
- Password SSH: diketahui pemilik; tersimpan di skrip kerja lokal `~/vps.py`.

## Belum Selesai (lihat [[../konsep/peta-jalan]])

- Sinkronisasi bab MBY: ekspor SQLite `book_chapters` → `raw/naskah/mby/` (skrip+cron menunggu persetujuan).
- WhatsApp Cloud API & Discord gateway.
- Deploy key di VPS agar `git pull` langsung dari sana.
