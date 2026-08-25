---
title: Peta Jalan Pengembangan
type: konsep
updated: 2026-08-25
sources: 0
status: aktif
---

# Peta Jalan Pengembangan Pustaka Buku

## Fase 1 — Fondasi Pengetahuan *(berjalan)*

- [x] Vault + AGENTS.md + skill dasar (ingest/lint/triage/podcast/video)
- [x] Gateway ai.oikoumene.id + WebUI + bot Telegram @ai0iko_bot
- [ ] Jawaban 3 fondasi pemilik → isi [[sintesis]]
- [ ] Halaman karya lengkap per penulis (Nouwen, JWA, YMI, MBY) dengan data nyata
- [ ] Ritme mingguan jalan: triage inbox + `/lint`

## Fase 2 — Otak Makin Cerdas

- Podcast/video untuk setiap peluncuran buku (naskah → promo audio otomatis)
- Halaman analisis strategi: harga, kanal distribusi, funnel pembaca
- Version control vault (`git init` + remote backup) agar semua riwayat aman
- Pencarian cepat saat wiki membesar (skrip search lokal / qmd)
- Voice note Telegram → transkrip otomatis → inbox

## Fase 3 — Gateway Lengkap & Tangguh

- WhatsApp Cloud API via `/webhook/wa` (butuh app Meta + nomor khusus)
- Bot Discord
- Autostart permanen pasca-reboot (systemd user unit / cron @reboot)
- Keamanan naik kelas: Cloudflare Access atau ganti password berkala

## Fase 4 — Dari Otak ke Pasar

- Halaman publik katalog buku (di-generate dari `wiki/karya/`) untuk pembaca
- Mesin konten: 1 ide wiki → newsletter + post sosial + podcast segment
- Feedback loop penjualan: data platform → ingest → revisi [[sintesis]] tiap bulan

## Fase 5 — Skala

- Multi-akses tim (editor/co-writer) dengan hak berbeda
- Backup otomatis terjadwal (off-site)
- WebUI jadi PWA agar bisa "dipasang" seperti aplikasi di HP

## Prinsip Peta Jalan

Urutan menyesuaikan nilai bisnis: **pengetahuan dulu → kecerdasan → kanal → pasar**.
Setiap fase selesai dicatat di [[log]] dan checklist ini diperbarui lewat operasi biasa (bukan dokumen mati).
