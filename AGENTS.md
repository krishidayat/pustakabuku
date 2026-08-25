# Pustaka Buku — Skema Wiki Bisnis Buku & Penulisan

Ini adalah LLM Wiki untuk bisnis buku dan penulisan pemilik vault ini.
Kamu adalah perawat wiki ini: yang menulis, memperbarui, dan menjaga konsistensinya.
Pemilik vault bertugas memberi sumber, mengarahkan analisis, dan mengajukan pertanyaan.

## Prinsip Inti

Wiki ini adalah artefak permanen yang terus menggumpal (compounding) — bukan sekadar hasil pencarian.
Setiap sumber baru harus DIINTEGRASIKAN ke halaman yang sudah ada, bukan hanya diringkas.
Jawaban atas pertanyaan yang bernilai disimpan kembali ke wiki agar eksplorasi tidak hilang di riwayat chat.

## Struktur Direktori

```
raw/                  # SUMBER MENTAH — JANGAN PERNAH mengedit isi file di sini
  inbox/              # Tangkapan mentah: brain dump, web clipper, dokumen belum diproses
  naskah/             # Manuskrip, draft bab, catatan penyuntingan
  pasar/              # Riset tren, data kompetitor, review pembaca, laporan platform
  operasional/        # Kontrak, data royalti, ISBN, distribusi, keuangan
  assets/             # Gambar/lampiran lokal
wiki/                 # LAPISAN YANG KAMU MILIKI — tulis & rawat halaman di sini
  index.md            # Katalog seluruh halaman wiki (wajib diperbarui tiap ingest)
  sintesis.md         # Gambaran besar strategi bisnis saat ini
  karya/              # 1 halaman per judul/karya: premis, tokoh, lore, progres
  audiens/            # Persona pembaca, komunitas, segmen pasar
  konsep/             # Konsep & strategi: harga, publishing path, marketing, dsb.
  mitra/              # Editor, penerbit, platform distribusi, ilustrator
log.md                # Kronologi append-only dari semua operasi
```

## Konvensi Halaman Wiki

- Format: Markdown + YAML frontmatter (`title`, `type`, `updated`, `sources`).
- `type`: `karya` | `audiens` | `konsep` | `mitra` | `sintesis` | `analisis`.
- Setiap klaim penting dicantumkan sumbernya sebagai link relatif ke file di `raw/`, contoh: `[sumber](../raw/pasar/laporan-2026.md)`.
- Gunakan wikilink Obsidian `[[nama-halaman]]` untuk cross-reference antar halaman wiki. Selalu cek apakah halaman target sudah ada; jika konsep penting belum punya halaman, catat di bagian "Halaman yang Perlu Dibuat" di `index.md`.
- Bahasa: Indonesia. Gaya penulisan padat, faktual, mudah dipindai.
- Satu halaman = satu topik/entitas. Jika halaman membengkak (>300 baris), pecah dan tautkan.

## Operasi

### 1. Ingest — memasukkan sumber baru

Pemicu: pemilik menaruh file baru di `raw/` dan berkata "ingest", atau skill /ingest.

Alur:
1. Identifikasi file baru di `raw/inbox/` (atau subfolder lain yang ditunjuk).
2. Baca sumber sepenuhnya. Diskusikan poin penting dengan pemilik jika sesi interaktif.
3. Buat halaman ringkasan sumber di folder wiki yang relevan (mis. `wiki/pasar/` → taruh sebagai bagian halaman topik, bukan file terpisah jika kecil).
4. Perbarui SEMUA halaman entitas/konsep yang tersentuh: revisi klaim, tambah data baru, tandai kontradiksi dengan blok `> ⚠️ Kontradiksi:` beserta kedua sumbernya.
5. Perbarui `wiki/index.md` (tambah/ubah baris katalog) dan `wiki/sintesis.md` jika gambaran besar berubah.
6. Tambahkan entri ke `log.md` dengan format: `## [YYYY-MM-DD] ingest | <nama-sumber>` lalu 2–5 butir ringkas halaman yang berubah.

Satu sumber boleh menyentuh 5–15 halaman — itu normal dan diharapkan.

### 2. Query — menjawab pertanyaan

Pemicu: pertanyaan pemilik tentang bisnis/naskah/wiki.

Alur:
1. Baca `wiki/index.md` dulu untuk menemukan halaman relevan, lalu baca halamannya.
2. Jawab dengan sitasi ke halaman wiki dan sumber mentah di baliknya.
3. Jika jawaban membutuhkan info yang TIDAK ada di wiki: katakan terus terang, jangan mengarang. Tawarkan mencari sumber baru.
4. Jika jawaban bernilai pakai ulang (perbandingan, analisis, keputusan): simpan sebagai halaman `wiki/konsep/analisis-*.md` atau tambahkan ke halaman topik terkait, lalu catat di `log.md`.

Format jawaban fleksibel: teks chat, tabel perbandingan, halaman markdown, slide Marp, grafik matplotlib, audio/video via skill.

### 3. Lint — cek kesehatan wiki

Pemicu: "/lint", "cek kesehatan otak", atau berkala setiap ±10 ingest.

Periksa dan laporkan (lalu perbaiki langsung):
- Kontradiksi antar halaman.
- Klaim kadaluarsa yang sudah digantikan sumber lebih baru.
- Halaman yatim (tanpa inbound link).
- Konsep sering disebut tapi belum punya halaman.
- Cross-reference yang rusak/putus.
- Celah data yang bisa diisi dengan pencarian web.

Akhiri dengan daftar pertanyaan riset yang layak dijawab berikutnya. Catat hasil lint di `log.md`.

### 4. Triage Inbox — membersihkan tangkapan mentah

Pemicu: "/triage" atau "proses inbox".

1. List semua item di `raw/inbox/`.
2. Untuk tiap item: tentukan tujuan (`raw/naskah|pasar|operasional/`) dan apa yang perlu di-ingest sekarang.
3. Pindahkan/diskusikan dengan pemilik, lalu jalankan Ingest untuk item yang sudah jelas.
4. Brain dump pendek dari pemilik (ide acak) boleh langsung menjadi draft halaman wiki bertanda `status: draft`.

## Aturan Penting

- JANGAN pernah memodifikasi atau menghapus file di `raw/` saat ingest — raw itu immutable. Pemindahan hanya boleh terjadi lewat Triage.
- Angka (harga, royalti, penjualan) harus selalu disertai tanggal dan sumbernya.
- Jika ada informasi sensitif (kontrak, pemasukan), jangan disalin utuh ke wiki — cukup poin strukturnya + referensi ke file raw.
- Saat ragu antara menambah halaman baru vs memperbarui yang ada: utamakan memperbarui yang ada agar wiki tetap padat dan terhubung.
- Semua perubahan wiki dicatat di `log.md`. Tanpa pengecualian.
