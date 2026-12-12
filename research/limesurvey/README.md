# Berkas Impor LimeSurvey — Survei P1/P2

Status: **belum dipasang, belum untuk peserta**, 11 Desember 2026. Rekrutmen
hanya dibuka sesudah pra-registrasi OSF terunggah publik dan mendahului data
pertama, kolaborator/etik jelas, instrumen final lolos tinjauan ahli dan uji
keterbacaan, dan izin tertulis IDAQ diterima. Berkas ini persiapan teknis,
bukan formulir yang boleh disebar.

## Isi folder

| Berkas | Isi |
|---|---|
| `p1p2-id.lss` | Survei Bahasa Indonesia (sumber) |
| `p1p2-ar.lss` | Survei Arab MSA (draf, wajib tinjauan penutur/ahli; RTL mengikuti bahasa survei LimeSurvey) |
| `p1p2-en.lss` | Survei Inggris (draf, wajib tinjauan penutur/ahli) |
| `limesurvey_ke_pipeline.py` | Ubah ekspor CSV LimeSurvey menjadi skema 33 kolom pipeline analisis |
| `validasi_lss.py` | Validasi lokal struktur XML dan rujukan internal |

Tiga berkas terpisah, satu per bahasa, sesuai arsitektur terkunci
`struktur-formulir-survei.md` §1: bahasa adalah sifat tautan, kode variabel
identik di tiga formulir, peserta tidak berpindah bahasa di tengah.

## Struktur tiap survei

Format grup-per-halaman (`format=G`), 10 grup: persetujuan → penyaringan →
vignette → duty-of-care index → atribusi → interpretasi (hanya A1/A2) →
manipulation check → attention + kovariat + IDAQ → tidak layak → debrief.
Grup sesudah penyaringan ber-relevance kelayakan penuh; peserta menolak/gugur
hanya melihat grup tidak layak.

- **Randomisasi lengan:** pertanyaan equation tersembunyi `arm_rand`
  (`{rand(1,5)}`) di grup vignette; lima teks vignette tampil menurut
  relevance `arm_rand == 1..5`. **Keterbatasan jujur:** ini acak murni,
  bukan blok seimbang per bahasa seperti yang disukai spesifikasi §3.
  Blok seimbang persis tidak bawaan LimeSurvey; pilihannya sebelum data
  utama: (a) terima acak murni dan amandemenkan catatannya, (b) bangun
  logika kuota/equation blok dan uji, atau (c) plugin randomisasi.
  Keputusan ini milik Ahmad/kolaborator dan harus tercatat sebelum OSF.
  Audit: `arm_rand` tersimpan di tiap respons; hitungan per lengan per
  bahasa diperiksa hanya untuk keseimbangan teknis, bukan outcome.
- **Pengacakan butir:** atribut `random_order` pada array duty-of-care (6),
  atribusi (4), manipulation check (4), IDAQ (15). Interpretasi urutan tetap.
  Urutan tampil yang teracak **tidak** tersimpan sebagai variabel urutan oleh
  LimeSurvey bawaan (spesifikasi menginginkan `doc_order` dst.); penskoran
  per kode butir tidak bergantung urutan, tetapi pemeriksaan efek urutan
  tidak bisa dilakukan tanpa plugin/equation tambahan. Catat sebagai
  keterbatasan atau tambahkan sebelum uji keterbacaan.
- **Waktu per halaman:** `savetimings=Y`; ekspor timings memberi waktu per
  grup dan total (`interviewtime`). Ambang eksklusi per bahasa dari uji
  keterbacaan diterapkan di analisis, bukan di formulir.
- **Anonimitas:** `anonymized=Y`, `ipaddr=N`, tanpa token, tanpa email/nama.
  `allowprev=N` (tidak kembali ke vignette), `usecookie=N`.
- **Kode sumber:** pertanyaan tersembunyi `src`. Sesudah impor, aktifkan
  manual di *Survey settings → Panel integration*: parameter `src` →
  pertanyaan `src`, supaya tautan `?src=id-mhs01` terbawa. Tanpa langkah
  manual ini `src` kosong dan terbaca `unknown` di pipeline.
- **IDAQ:** 15 subpertanyaan array skala 0–10 berlabel penanda tempat.
  Bunyi butir **tidak** ada di berkas ini; tempel hanya sesudah izin tertulis
  Waytz/Epley atau SAGE, beserta terjemahan yang ditinjau ahli. Sesudah itu
  isi `IDAQ_ANIMAL` di `limesurvey_ke_pipeline.py` dengan nomor butir hewan.
- **Persetujuan:** isian [NAMA KOLABORATOR]/[AFILIASI/ETIK] masih penanda;
  wajib diisi sebelum bangun final. Butir bertanda usulan di instrumen
  sumber tetap memerlukan persetujuan Ahmad/kolaborator.
- Manipulation check hanya 4 dimensi terkunci; butir kelima komitmen
  tertulis tidak dimasukkan karena memerlukan amandemen pra-registrasi.

## Pemasangan (nanti, sesudah syarat di kepala berkas terpenuhi)

1. Pasang LimeSurvey self-hosted pada hosting yang dikendalikan
   peneliti/kolaborator; perbarui, aktifkan HTTPS dan cadangan.
2. *Create survey → Import* tiap berkas `.lss` (tiga survei terpisah).
   Periksa tema (bawaan `fruity`) dan arah RTL survei Arab secara visual,
   terutama ujung skala 1–7 dan 0–10 tidak tertukar.
3. Aktifkan panel integration `src` di ketiga survei.
4. Isi penanda kolaborator/etik, tempel bunyi IDAQ sesudah izin, terapkan
   revisi tinjauan ahli secara identik dengan naskah vignette/instrumen.
5. Putuskan dan catat soal blok seimbang vs acak murni (di atas).
6. Uji teknis (di bawah), hapus data dummy, baru aktifkan sesudah OSF.

## Uji teknis wajib sebelum uji keterbacaan

Sesuai `struktur-formulir-survei.md` §9.4, per bahasa:

- [ ] 15 penugasan dummy: kelima lengan muncul, `arm_rand` tersimpan,
      vignette yang tampil sesuai lengan, tidak ada paparan silang.
- [ ] Menolak persetujuan dan tiap kegagalan penyaringan hanya sampai
      halaman tidak layak; tidak mengonsumsi penugasan yang teranalisis.
- [ ] Interpretasi hanya tampil di A1/A2; kosong terstruktur di lengan lain.
- [ ] Urutan butir array teracak antar-respons; jangkar skala tidak terbalik,
      termasuk RTL Arab di tablet dan ponsel.
- [ ] Timings per grup dan total tercatat di ekspor.
- [ ] `?src=...` terbawa ke kolom `src`; tanpa kode terbaca kosong/unknown.
- [ ] Ekspor CSV (kepala kolom = kode pertanyaan) diubah
      `limesurvey_ke_pipeline.py` menjadi 33 kolom yang identik nama dan
      urutannya dengan `analisis/data_simulasi.csv`; periksa nama kolom array
      pada ekspor nyata (`doc_doc_i` vs `doc[doc_i]` bergantung pengaturan
      ekspor — sesuaikan skrip bila perlu) dan gabungan tiga bahasa bersih.
- [ ] Religiositas boleh dilewati; butir wajib lain menahan lanjut.
- [ ] Data dummy dihapus dan tidak masuk dataset.

## Validasi yang sudah dilakukan lokal

`validasi_lss.py` lulus untuk ketiga berkas: XML well-formed, qid/title unik,
rujukan grup/parent/jawaban/atribut/relevance valid, 5 vignette, 15 penanda
IDAQ, kode array 1–7 dan 0–10, `savetimings/anonymized` aktif, IP mati.
Skrip transformasi diuji pada ekspor dummy buatan: keluar 33 kolom identik
skema pipeline, `attention_pass`, prorata IDAQ ≥12/15, dan `src` kosong
menjadi `unknown` bekerja.

**Keterbatasan validasi:** berkas belum pernah diimpor ke LimeSurvey sungguhan
(tidak ada server di lingkungan kerja ini), jadi kompatibilitas versi
(DBVersion 359 pada berkas; LimeSurvey 5/6 umumnya mengimpor format lama,
tetapi ini belum terverifikasi), perilaku equation `rand(1,5)` yang dievaluasi
sekali dan stabil antar-halaman, relevance grup, panel integration, dan
tampilan RTL **belum teruji**. Semua itu hanya bisa dibuktikan pada uji
teknis di server nyata; jangan aktifkan survei sebelum uji itu lulus.
