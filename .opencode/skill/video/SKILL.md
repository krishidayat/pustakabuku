---
name: video
description: Gunakan skill ini saat pemilik minta versi video dari halaman wiki/topik ("/video", "buat video explainer", "ubah jadi mp4"). Menghasilkan MP4 slide + narasi suara bahasa Indonesia (Pillow + edge-tts + ffmpeg, tanpa browser).
---

# Skill Video

Mengubah konten wiki menjadi video explainer sederhana (MP4 1280x720): slide dirender otomatis dari markdown + narasi TTS per slide.

## Alur

1. Tentukan sumber halaman wiki yang diminta.
2. Tulis deck markdown ke `output/video/<tanggal>-<slug>.deck.md`. Format ketat:

```markdown
# Judul Presentasi

Subjudul singkat

- Poin pertama
- Poin kedua

<!-- narasi: Kalimat pembuka yang dibacakan host. -->

---

## Slide Kedua

- Butir satu
- Butir dua

<!-- narasi: Narasi untuk slide ini, bisa beberapa kalimat. -->
```

Aturan deck:
- Slide dipisahkan baris berisi hanya `---`.
- Setiap slide WAJIB punya komentar `<!-- narasi: ... -->` (bisa multi-baris sampai `-->`). Slide tanpa narasi ditahan diam 3 detik.
- Baris `#`/teks biasa = judul; baris `-` = butir. Maksimal ±8 baris konten per slide agar terbaca; detail disampaikan lewat narasi.
- Fakta hanya dari wiki; angka disertai tahun bila ada. Target ±4–8 slide.

3. Render:
   ```
   cd otak-buku && python3 .opencode/skill/video/make_video.py output/video/<nama>.deck.md output/video/<nama>.mp4
   ```
4. Verifikasi durasi via ffprobe. Laporkan path MP4 + jumlah slide + durasi.
5. Append entri `log.md`: `## [YYYY-MM-DD] query | video <slug>` + halaman sumber.

Catatan teknis: renderer memakai Pillow dengan font DejaVu di `~/.local/share/fonts/`; butuh PATH berisi `~/.local/bin` (ffmpeg). Tidak perlu browser.
