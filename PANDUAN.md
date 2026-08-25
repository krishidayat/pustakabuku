# Panduan Pustaka Buku

Sistem otak kedua untuk bisnis buku & penulisan. Tiga pintu masuk, satu otak yang sama.

## 1. Sehari-hari dari HP — @ai0iko_bot (Telegram)

| Anda kirim | Hasil |
|---|---|
| Pertanyaan apa pun | Dijawab dari isi vault (dengan sitasi sumber) |
| File dokumen (PDF/docx/txt/md) | Masuk otomatis ke `raw/inbox/` |
| `ingest` atau `ingest <nama file>` | Dokumen diproses → halaman wiki dibuat/diperbarui |
| Ide mentah bebas (brain dump) | Disimpan mentah + draft wiki status `draft` |
| `/lint` | Audit kesehatan: kontradiksi, link rusak, celah data |
| `/status` | Kondisi vault, tunnel, jumlah inbox |
| `/start` | Info bantuan |

Hanya ID pemilik (5562385069) yang dilayani.

## 2. Browsing & Tanya — WebUI https://ai.oikoumene.id

Login: `pustakabuku`.

- **Dashboard** — status, jumlah halaman, aktivitas terakhir
- **Wiki** — semua pengetahuan ter-render; klik tautan untuk navigasi
- **Podcast & Video** — pemutar langsung hasil generate
- **Tanya** — kotak pertanyaan (1–5 menit, menjawab dari vault)
- **Log** — kronologi seluruh operasi sistem

## 3. Tenaga Penuh — sesi opencode di laptop

```bash
cd ~/otak-buku && opencode
```

Di sini semua operasi jalan: ingest besar-besaran, lint mendalam,
`"buat podcast tentang X"` → MP3, `"buat video tentang X"` → MP4.
Wiki juga nyaman dibuka lewat aplikasi Obsidian (Open folder as vault → `~/otak-buku`).

## Ritme yang Disarankan

| Kapan | Lakukan | Lewat mana |
|---|---|---|
| Kapan saja ide muncul | Brain dump mentah | Telegram |
| Setiap dapat dokumen | Kirim + `ingest` | Telegram |
| 1× seminggu (15 mnt) | `/lint` + jawab pertanyaan riset dari hasil lint | Telegram/WebUI |
| 1× sebulan | Review `sintesis.md`, minta rekomendasi strategi | opencode |

## Prinsip Penting

1. **Raw itu suci** — dokumen di `raw/` tidak pernah diedit sistem; itu jangkar kebenaran.
2. **Semua lewat wiki** — keputusan tanpa halaman wiki = keputusan mudah hilang.
3. **Angka wajib bertanggal** — harga/royalti/penjualan selalu disertai sumber.
4. **Jangan menumpuk tanpa mengolah** — inbox boleh penuh, tapi triage mingguan.

## Jika Terjadi Masalah

| Gejala | Solusi |
|---|---|
| WebUI down | Jalankan ulang gateway (lihat `gateway/`) atau hubungi sesi opencode |
| Bot tidak membalas | Cek `/tmp/opencode/tgbot.log`; jalankan ulang bot |
| Jawaban terasa salah/kadaluarsa | Minta `/lint`, lalu ingest sumber lebih baru |
