---
name: triage
description: Gunakan saat pemilik minta membersihkan raw/inbox atau melakukan brain dumping ("/triage", "proses inbox", "catat ide ini"). Memindahkan tangkapan mentah ke lokasi tepat lalu ingest.
---

# Skill: Triage Inbox

## Mode 1 — Proses Inbox

1. List isi `raw/inbox/` dalam tabel: nama file | ukuran/jenis | tebakan isi | tujuan usulan.
   Tujuan valid: `raw/naskah/` (manuskrip), `raw/pasar/` (riset/kompetitor/review), `raw/operasional/` (kontrak/keuangan/platform), hapus (butuh konfirmasi), atau biarkan.
2. Presentasikan tabel, minta konfirmasi pemilik (batch approve boleh).
3. Pindahkan dengan `mv` (ini satu-satunya operasi yang boleh memindahkan file raw — bukan mengedit isinya).
4. Untuk setiap file yang sudah di tempat akhirnya, jalankan alur **Ingest** (skill ingest atau ikuti AGENTS.md).

## Mode 2 — Brain Dump

Saat pemilik melempar ide acak (teks panjang/terbata-bata):

1. JANGAN langsung dirapikan menjadi keputusan. Identifikasi: ini ide konten, strategi bisnis, lore naskah, atau admin?
2. Simpan mentahnya dulu ke `raw/inbox/brain-dump-YYYY-MM-DD.md` (immutable, jejak asli terjaga).
3. Buat/perbarui draft halaman wiki relevan dengan `status: draft` di frontmatter.
4. Ajukan 2–3 pertanyaan klarifikasi untuk mentransformasi draft → klaim solid pada ingest berikutnya.
5. Catat di `log.md`: `## [YYYY-MM-DD] triage | brain dump / pemindahan N file`.
