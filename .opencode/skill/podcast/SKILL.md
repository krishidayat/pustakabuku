---
name: podcast
description: Gunakan skill ini saat pemilik minta versi audio/podcast dari halaman wiki atau topik ("/podcast", "jadikan audio", "buat podcast tentang X"). Mengubah konten wiki menjadi MP3 dialog 2 suara berbahasa Indonesia via edge-tts.
---

# Skill Podcast

Mengubah halaman wiki menjadi episode podcast gaya obrolan 2 host (MP3).

## Alur

1. Tentukan sumber: halaman wiki yang dimaksud (baca dari `wiki/index.md` bila perlu). Boleh gabungan beberapa halaman.
2. Tulis naskah dialog ke `output/podcast/<tanggal>-<slug>.script.md` dengan format KETAT:

```
A: Kalimat host pertama...
B: Balasan host kedua...

A: Lanjutan pembahasan.
```

Aturan naskah:
- Baris HARUS dimulai `A:` (suara pria — id-ID-ArdiNeural) atau `B:` (suara wanita — id-ID-GadisNeural).
- Baris kosong = jeda; baris tanpa label dianggap sambungan baris sebelumnya.
- Teks polos untuk TTS: tanpa markdown/link/kode; angka ditulis sebagaimana diucapkan (mis. "30 persen").
- Pembuka menyapa topik, penutup merangkum 2–3 poin kunci. Durasi target ±3–6 menit (±500–900 kata).

3. Generate MP3:

```bash
python3 .opencode/skill/podcast/tts_podcast.py output/podcast/<nama>.script.md output/podcast/<nama>.mp3
```

Skrip otomatis: TTS per baris (edge-tts), sisipkan jeda antar giliran, concat via ffmpeg.

4. Verifikasi file MP3 ada & durasinya masuk akal (`ffprobe -show_entries format=duration`). Laporkan path hasil + durasi.

## Catatan

- Butuh `~/.local/bin` di PATH (sudah disetel di `.bashrc`); jika edge-tts tak ditemukan, jalankan dengan `export PATH="$HOME/.local/bin:$PATH"` terlebih dulu.
- Naskah yang sudah jadi adalah dokumen bernilai — tambahkan barisnya ke `log.md` (`## [YYYY-MM-DD] podcast | <judul>`), dan bila relevan tautkan dari halaman wiki sumbernya.
