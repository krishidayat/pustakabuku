---
name: ingest
description: Gunakan saat pemilik meminta memasukkan/memproses sumber baru ke wiki Pustaka Buku ("ingest", "masukkan sumber", "proses dokumen ini"). Ikuti alur Ingest di AGENTS.md.
---

# Skill: Ingest Sumber

Ikuti spesifikasi lengkap operasi Ingest di `AGENTS.md` vault ini. Ringkasan eksekusi:

## Langkah

1. Tentukan sumbernya. Jika tidak disebutkan eksplisit, cari file baru/belum diproses dengan membandingkan isi `raw/inbox/` (dan subfolder `raw/` lain jika diminta) terhadap entri terakhir di `log.md`. Jika ambigu >1 kandidat, tanyakan ke pemilik.
2. Baca sumber SEPENUHNYA sebelum menulis apa pun. Untuk PDF/gambar, ekstrak teks dulu (mis. `pdftotext` atau baca sebagai attachment).
3. Rangkum poin penting ke pemilik dalam 3–5 butir SEBELUM integrasi besar (kecuali mode batch diminta).
4. Integrasi ke wiki:
   - Buat/perbarui halaman topik yang relevan di `wiki/{karya,audiens,konsep,mitra}/`.
   - Perbarui klaim lama yang tersentuh; tandai kontradiksi dengan blok `> ⚠️ Kontradiksi:` + kedua sumber.
   - Angka wajib disertai tanggal + sumber.
5. Perbarui `wiki/index.md` dan `wiki/sintesis.md` (jika gambaran besar berubah).
6. Append entri `log.md`: `## [YYYY-MM-DD] ingest | <judul>` + daftar halaman berubah.

## Aturan

- JANGAN mengedit file apa pun di `raw/`.
- Satu sumber boleh menyentuh banyak halaman — jangan pelit memperbarui cross-reference.
- Selesai: laporkan jumlah halaman yang dibuat/diubah + daftarnya.
