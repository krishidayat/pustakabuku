# Log Pustaka Buku

Kronologi append-only. Entri baru ditambahkan di bawah.

## [2026-08-24] init | Pembangunan vault

- Struktur dibuat: raw/{inbox,naskah,pasar,operasional,assets}, wiki/{karya,audiens,konsep,mitra}, index.md, sintesis.md.
- AGENTS.md ditulis: skema operasi ingest/query/lint/triage untuk domain buku & penulisan.
- Sumber pertama di-ingest sebagai uji coba: [[konsep/llm-wiki]] dari gist Karpathy (lihat entri berikutnya).

## [2026-08-24] ingest | LLM Wiki (Karpathy)

- Sumber: `raw/inbox/llm-wiki-karpathy.md` (salinan gist, immutable).
- Dibuat: `wiki/konsep/llm-wiki.md` (pola dasar + operasi + relevansi bisnis buku).
- Index diperbarui; halaman hilang terdeteksi: `konsep/rag-vs-wiki` (dicatat di index).

## [2026-08-24] query | Uji coba pertanyaan

- Pertanyaan: "Bagaimana cara kerja sistem ini dan apa bedanya dengan RAG?"
- Jawaban dari `index.md` → `wiki/konsep/llm-wiki.md`, tersitasi ke `raw/inbox/llm-wiki-karpathy.md`.
- Info yang belum ada di wiki dilaporkan jujur (belum ada data pasar/naskah).

## [2026-08-24] lint | Cek kesehatan perdana

- Skrip python cek wikilink & orphan: 1 broken link (`konsep/rag-vs-wiki`) — sudah tercatat di index sebagai halaman perlu dibuat; 0 halaman yatim.
- Tindak lanjut riset: isi raw/pasar dengan data tren buku Indonesia; buat halaman persona audiens.

## [2026-08-24] init | Skills & tooling audio/video

- 5 skill dibuat di `.opencode/skill/`: ingest, lint, triage, podcast (+tts_podcast.py), video (+make_video.py).
- Dependensi terpasang tanpa sudo: edge-tts 7.2.8, ffmpeg (statis), node 22.14 + marp-cli 4.5.0 (tidak terpakai — marp butuh browser; renderer video diganti Pillow + DejaVu).
- PATH `~/.local/bin` ditambahkan permanen ke `.bashrc`.

## [2026-08-24] query | podcast llm-wiki

- Sumber: `wiki/konsep/llm-wiki.md` → naskah `output/podcast/script-llm-wiki-2026-08-24.md`.
- Hasil: `output/podcast/llm-wiki-2026-08-24.mp3` (97,7 detik, 9 giliran dialog, 2 suara id-ID).

## [2026-08-24] query | video tes

- Sumber: deck uji 2 slide → `output/video/tes-2026-08-24.mp4` (26,5 detik, 1280x720, narasi per slide).

## [2026-08-24] keputusan | domain gateway

- Pemilik menetapkan **ai.oikoumene.id** sebagai domain sistem Pustaka Buku.
- Halaman `wiki/konsep/infrastruktur.md` dibuat: arsitektur Cloudflare Tunnel (mesin di balik NAT + tanpa sudo).
- Menunggu konfirmasi: DNS oikoumene.id dikelola di Cloudflare?

## [2026-08-24] init | ai.oikoumene.id live

- Konfirmasi pemilik: oikoumene.id di Cloudflare (rick & jasmine nameservers).
- cloudflared login + tunnel `otak-buku` dibuat; CNAME `ai` → tunnel.
- `gateway/server.py` berjalan di :8787; `/health` terverifikasi publik via https://ai.oikoumene.id/health.
- Endpoint `/webhook/*` siap menerima callback bot (WA/TG/Discord).

## [2026-08-24] init | Bot Telegram + checklist pemilik

- `gateway/telegram_bot.py` selesai: polling, auto-pairing owner di /start pertama, kirim dokumen → raw/inbox/, /status & /lint.
- `gateway/config.json` menunggu telegram_token dari pemilik.
- Halaman [[konsep/tugas-pemilik]] dibuat: daftar tugas yang butuh aksi pemilik.

## [2026-08-24] init | Bot Telegram AKTIF

- Token @ai0iko_bot dipasang; bot polling (detached, log /tmp/opencode/tgbot.log).
- Owner auto-paired via /start: Krishidayat (5562385069) — pesan sambutan terkonfirmasi diterima di Telegram pemilik.
- Sistem kini bisa diakses dari HP: tanya-jawab wiki, upload dokumen ke inbox, /status, /lint.

## [2026-08-24] init | WebUI ai.oikoumene.id

- `server.py` v2: dashboard, pembaca wiki, log, pemutar output, form tanya-jawab (ThreadingHTTPServer + markdown + Basic Auth).
- Kredensial login disimpan di gateway/config.json (basic_auth).
- Terverifikasi publik: /health ok, dashboard & wiki 200 dengan auth.

## [2026-08-25] init | Panduan & Peta Jalan

- `PANDUAN.md` dibuat di root vault: manual 3 pintu (Telegram, WebUI, opencode) + ritme harian/mingguan + prinsip.
- `wiki/konsep/peta-jalan.md`: rancangan pengembangan 5 fase dengan checklist hidup.
- Kredensial WebUI diganti ke pustakabuku (permintaan pemilik).

## [2026-08-25] migrasi | Pustaka Buku pindah ke VPS 43.156.59.245

- Evonic dihapus dari VPS (service + folder; backup dibatalkan pemilik karena kosong).
- Vault ditransfer ke `/home/ubuntu/otak-buku`; dependensi terpasang (edge-tts, markdown, pillow, ffmpeg, font DejaVu, cloudflared).
- 3 service systemd aktif + enable: pustakabuku-gateway/-bot/-tunnel (Restart=always).
- Tunnel & bot dipindah dari laptop; layanan lokal dimatikan setelah verifikasi.
- Terverifikasi publik: /health ok, /diagram 200, bot polling dari VPS.
- Repo GitHub krishidayat/pustakabuku = referensi/backup; laptop = salinan dingin.
- Menunggu: sinkronisasi draft MBY dari webapp kolaborasi → raw/naskah/.

## [2026-08-25] init | Pustaka Penulis Rohani (4 entri)

- Dibuat 4 halaman overview di `wiki/karya/`:
  - `henri-nouwen-overview.md` — profil, 40+ karya, rencana wiki & komunitas
  - `jwa-overview.md` — Pdt. Joseph Widyaatmaja, daftar karya pending
  - `ymi-overview.md` — Pdt. Yoel M. Indrasmoro, daftar tulisan pending
  - `mby-makan-bareng-yesus.md` — rencana buku "Makan Bareng Yesus", status konsep
- `wiki/index.md` diperbarui: bagian Karya diisi dengan 4 entri penulis rohani.
- Total halaman wiki: 7 (3 konsep + 4 karya). Catatan: JWA & YMI butuh sumber untuk ingest.
