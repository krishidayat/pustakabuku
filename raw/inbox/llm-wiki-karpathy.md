# LLM Wiki (Andrej Karpathy, April 2026)

> Sumber asli: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
> Disimpan sebagai salinan baca-only untuk vault ini. Raw tidak pernah diedit.

## Ide Inti

Kebanyakan orang memakai LLM untuk dokumen lewat pola RAG: upload file, LLM mengambil potongan relevan saat ditanya. Bekerja, tapi tidak ada akumulasi — setiap pertanyaan disintesis ulang dari nol (NotebookLM, ChatGPT file upload bekerja begini).

Pola LLM Wiki berbeda: LLM secara bertahap membangun dan merawat wiki permanen — kumpulan file markdown terstruktur dan saling tertaut yang berada di antara pengguna dan sumber mentah. Saat sumber baru masuk, LLM membacanya, mengekstrak info kunci, dan mengintegrasikannya: memperbarui halaman entitas, merevisi ringkasan topik, menandai kontradiksi. Pengetahuan dikompilasi sekali lalu dijaga tetap mutakhir, bukan diturunkan ulang tiap query.

Wiki adalah artefak yang menggumpal: cross-reference sudah jadi, kontradiksi sudah ditandai, sintesis sudah mencerminkan semua sumber. Pengguna jarang menulis wiki sendiri — tugas manusia: kurasi sumber, eksplorasi, pertanyaan yang tepat. Tugas LLM: summarizing, cross-referencing, filing, bookkeeping.

Analogi: Obsidian adalah IDE-nya; LLM adalah programmernya; wiki adalah codebase-nya.

## Arsitektur (3 Layer)

1. **Raw sources** — koleksi dokumen sumber yang terkurasi. Immutable; hanya dibaca.
2. **Wiki** — direktori markdown hasil LLM: ringkasan, halaman entitas, konsep, perbandingan, sintesis. Dimiliki & dirawat LLM sepenuhnya.
3. **Schema** — dokumen konfigurasi (AGENTS.md / CLAUDE.md): struktur wiki, konvensi, workflow ingest/query/maintenance. Diko-evolusi bersama pengguna.

## Operasi

- **Ingest**: sumber baru masuk ke raw → LLM membaca, membuat halaman ringkasan, memperbarui indeks, memperbarui halaman entitas/konsep terkait, menambah log. Satu sumber bisa menyentuh 10–15 halaman.
- **Query**: bertanya terhadap wiki; jawaban dengan sitasi. Jawaban bagus difilekan balik ke wiki agar eksplorasi ikut menggumpal.
- **Lint**: health-check berkala — cari kontradiksi, klaim kadaluarsa, halaman yatim tanpa inbound link, konsep tanpa halaman, cross-reference hilang, celah data.

## Indeksing & Logging

- `index.md`: orientasi konten — katalog semua halaman + ringkasan satu baris; diperbarui tiap ingest; dibaca dulu saat menjawab pertanyaan. Cukup efektif hingga ±100 sumber/ratusan halaman tanpa RAG berbasis embedding.
- `log.md`: kronologi append-only (ingest, query, lint). Prefix konsisten (`## [tanggal] operasi | judul`) membuatnya parseable dengan unix tools.

## Tips Praktis

- Obsidian Web Clipper untuk menyimpan artikel web sebagai markdown.
- Unduh gambar lokal (attachment folder path).
- Graph view Obsidian untuk melihat bentuk wiki (hub vs orphan).
- Marp untuk slide deck dari markdown; Dataview untuk tabel dinamis dari frontmatter.
- Wiki = repo git → dapat version history gratis.

## Mengapa Berhasil

Bagian menyulitkan knowledge base bukan membaca/berpikir, melainkan bookkeeping (update cross-reference, konsistensi puluhan halaman). Manusia meninggalkan wiki karena biaya maintenance tumbuh lebih cepat dari nilainya; LLM tidak bosan dan bisa menyentuh 15 file dalam satu pass. Terinspirasi Memex Vannevar Bush (1945); yang tak bisa ia pecahkan — siapa yang merawat — dijawab oleh LLM.
