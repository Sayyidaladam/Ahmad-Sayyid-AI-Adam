# Survei Dummy Lokal P1/P2 — Uji Teknis

**DUMMY UJI TEKNIS, bukan untuk peserta nyata. Data tidak terkirim
ke mana pun.**

`index.html` adalah satu berkas mandiri tanpa server dan tanpa
koneksi jaringan. Ia menjalankan alur instrumen
`../instrumen-survei-trilingual.md` untuk memeriksa logika
formulir sebelum platform final (rekomendasi LimeSurvey, lihat
`../struktur-formulir-survei.md`) dibangun.

## Cara menjalankan

- Buka `index.html` langsung di browser (klik dua kali / File →
  Open), atau
- sajikan lokal: `python3 -m http.server` di folder ini lalu buka
  `http://localhost:8000/`.
- Kode sumber rekrutmen dummy bisa diuji lewat parameter, mis.
  `index.html?src=id-mhs01`; tanpa parameter tercatat
  `source=unknown`.

## Alur yang diuji

Pilih bahasa ID/AR/EN (Arab RTL penuh) → persetujuan →
penyaringan kelayakan → randomisasi lengan A1–A5 di dalam bahasa
(acak murni per muatan halaman; blok seimbang adalah syarat
platform final, bukan dummy ini) → vignette → duty-of-care index
6 butir teracak → atribusi 4 butir teracak → interpretasi
salinan-identik (hanya A1/A2) → manipulation check 4 dimensi
teracak → attention check + kovariat (pemakaian AI, IDAQ
penanda tempat 15 butir skala 0–10 teracak, demografi/sektor,
negara, status penutur, religiositas opsional) → debrief.

Waktu per halaman dicatat (`t_consent_s` … `t_cov_s`) dan
`total_time_s` adalah jumlahnya. Urutan butir tersimpan
(`doc_order`, `attr_order`, `mc_order`, `idaq_order`).

## Ekspor CSV

Tombol di halaman debrief mengunduh CSV satu baris ke perangkat
ini saja. 33 kolom pertamanya identik urutan dan nama dengan
skema pipeline `../analisis/` (`participant_id` berawalan
`DUMMY-`, `data_simulasi=1`, `language`, `arm`, `total_time_s`,
`attention_pass`, `doc_*`, `attr_*`, `interp_*`, `mc_*`,
`idaq_mean/animal/nonanimal`, kovariat), diikuti kolom tambahan
dummy (waktu per halaman, urutan butir, nilai penanda tempat
IDAQ per butir). Baris dummy tidak boleh masuk dataset nyata.

Butir IDAQ adalah **penanda tempat**: bunyi resmi menunggu izin
tertulis penulis/penerbit, jadi nilai `idaq_*` dari dummy ini
tidak bermakna psikometrik.

## Validasi yang sudah dilakukan

- `node --check` pada skrip tertanam: lolos.
- Uji logika Node dengan DOM stub: kelengkapan teks tiga bahasa
  (5 framing, 6 butir index, 4 atribusi, 3 interpretasi,
  4 dimensi manipulation check), arah RTL Arab, dan `buildRow()`
  menghasilkan 33 kolom pertama persis skema pipeline.
- Belum diuji klik-per-klik di browser sungguhan; itu langkah uji
  teknis berikutnya sebelum uji keterbacaan.
