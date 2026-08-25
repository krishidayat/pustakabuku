---
name: lint
description: Gunakan skill ini saat pemilik meminta cek kesehatan wiki ("lint", "cek kesehatan otak", "audit wiki"), atau berkala setiap ±10 ingest. Memeriksa link rusak, halaman yatim, kontradiksi, dan celah data.
---

# Skill Lint

Ikuti **Operasi 3. Lint** di `otak-buku/AGENTS.md`.

Prosedur:

1. Jalankan pemeriksaan mekanis dengan skrip Python inline:
   - Kumpulkan semua halaman `wiki/**/*.md`.
   - Ekstrak semua `[[wikilink]]`, normalisasi (cocokkan nama file tanpa path jika unik).
   - Laporkan: wikilink ke halaman yang tidak ada, halaman tanpa inbound link (yatim), halaman >300 baris yang perlu dipecah.
2. Pemeriksaan semantik (baca isi):
   - Kontradiksi angka/klaim antar halaman → tandai blok `> ⚠️ Kontradiksi:` bila belum ada.
   - Klaim kadaluarsa vs sumber lebih baru di `raw/`.
   - Konsep yang disebut ≥2 kali lintas halaman tapi belum punya halaman → tambahkan ke "Halaman yang Perlu Dibuat" di `wiki/index.md` (atau buatkan langsung stub-nya).
3. Perbaiki langsung yang aman (link rusak dikoreksi, stub dibuat). Untuk kontradiksi faktual: tandai + laporkan, jangan memihak sendiri.
4. Sajikan laporan ringkas: temuan | aksi yang sudah diambil | 3–5 pertanyaan riset berikutnya.
5. Append `log.md`: `## [YYYY-MM-DD] lint | <ringkasan temuan>`.
