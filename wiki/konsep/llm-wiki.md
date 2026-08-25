---
title: LLM Wiki (Pola Dasar Pustaka Buku)
type: konsep
updated: 2026-08-24
sources: 1
status: inti
---

# LLM Wiki

Pola membangun knowledge base personal dengan LLM, dari Andrej Karpathy ([sumber](../raw/inbox/llm-wiki-karpathy.md)). Ini fondasi cara kerja seluruh vault Pustaka Buku.

## Inti

Berbeda dengan RAG ([[konsep/rag-vs-wiki]]) yang mencari ulang potongan dokumen setiap ditanya, LLM Wiki **mengompilasi pengetahuan sekali** ke halaman markdown saling tertaut yang dirawat terus-menerus oleh agen. Setiap sumber baru diintegrasikan — bukan sekadar diindeks — sehingga cross-reference, kontradiksi, dan sintesis sudah siap sebelum pertanyaan datang.

Pembagian kerja:
- Manusia: kurasi sumber, arah analisis, pertanyaan yang tepat.
- Agen: semua bookkeeping — ringkasan, taut silang, filing, konsistensi puluhan halaman.

## Tiga Layer

1. `raw/` — sumber mentah immutable (lihat [[sintesis]] untuk peta folder vault ini).
2. `wiki/` — halaman milik agen.
3. `AGENTS.md` — skema/konvensi yang diko-evolusi.

## Operasi Kunci

| Operasi | Fungsi | Frekuensi |
|---|---|---|
| Ingest | Integrasi sumber baru; bisa sentuh 10–15 halaman | Tiap sumber masuk |
| Query | Jawab dengan sitasi; simpan balik jawaban bernilai | Kapan saja |
| Lint | Cek kontradiksi, halaman yatim, klaim kadaluarsa | ± tiap 10 ingest |
| Triage | Proses inbox & brain dump menjadi sumber terkurasi | Harian/mingguan |

`index.md` sebagai katalog terbukti cukup hingga ±100 sumber tanpa perlu RAG berbasis embedding.

## Relevansi untuk Bisnis Buku

- Manuskrip panjang → lore/tokoh/tema punya halaman sendiri yang selalu konsisten antar bab.
- Keputusan penerbitan (harga, platform, royalti) terdokumentasi dengan sumber dan tanggal.
- Riset pasar menggumpal: laporan baru otomatis merevisi strategi di [[sintesis]].
