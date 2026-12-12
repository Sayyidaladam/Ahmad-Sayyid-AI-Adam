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
| `terapkan_blok.py` | Generator logika randomisasi blok seimbang yang ditanam di ketiga `.lss` (idempoten) |
| `simulasi_blok.py` | Simulasi keseimbangan least-filled vs acak murni dan efek konkurensi (bukan data peserta) |

Tiga berkas terpisah, satu per bahasa, sesuai arsitektur terkunci
`struktur-formulir-survei.md` §1: bahasa adalah sifat tautan, kode variabel
identik di tiga formulir, peserta tidak berpindah bahasa di tengah.

## Struktur tiap survei

Format grup-per-halaman (`format=G`), 10 grup: persetujuan → penyaringan →
vignette → duty-of-care index → atribusi → interpretasi (hanya A1/A2) →
manipulation check → attention + kovariat + IDAQ → tidak layak → debrief.
Grup sesudah penyaringan ber-relevance kelayakan penuh; peserta menolak/gugur
hanya melihat grup tidak layak.

- **Randomisasi lengan — blok seimbang least-filled per bahasa**
  (ditanam 11 Desember 2026, menggantikan acak murni `rand(1,5)`):
  di grup penyaringan, lima equation tersembunyi `cnt_a1..cnt_a5`
  mencatat snapshot jumlah penugasan tiap lengan yang sudah tercatat
  di survei bahasa itu, memakai `statCountIf(arm_rand.sgqa, "i", 0)`
  dari plugin inti **StatFunctions** (tersedia sejak LimeSurvey 4.1.0;
  **wajib diaktifkan manual di Plugin Manager** — tanpa itu ekspresi
  gagal dan tidak ada vignette yang tampil, jadi kegagalannya terlihat
  di uji teknis, bukan diam-diam). Parameter `submitted=0` berarti
  respons belum selesai yang sudah terassign ikut dihitung: slot tidak
  diisi ulang, sesuai spesifikasi §3. Nilai `cnt_ai` disimpan +1 agar
  pembekuan `if(is_empty(self), ..., self)` bekerja saat hitungan 0;
  hitungan sebenarnya = `cnt_ai - 1`. Lima equation `prio_a1..prio_a5`
  menyimpan prioritas acak seragam. `arm_rand` di grup vignette lalu
  memilih lengan dengan `cnt` terkecil, seri dipecah prioritas
  terbesar, dan membeku; lima teks vignette tampil menurut relevance
  `arm_rand == 1..5`. Peserta gugur penyaringan tidak mengonsumsi slot
  (`arm_rand` mereka kosong dan tidak terhitung), walau snapshot `cnt`
  mereka ikut tersimpan.
  - Di bawah pencatatan berurutan mekanisme ini **setara blok permutasi
    5**: selisih antar-lengan tidak pernah lebih dari 1 penugasan pada
    titik berhenti mana pun (simulasi `simulasi_blok.py`: pada
    n=290/bahasa selisih akhir 0, berbanding rerata 17,7 dan maks 45
    untuk acak murni). Redaksi pra-registrasi/OSF harus menyebut metode
    ini apa adanya — least-filled setara blok 5 — bukan blok 10 contoh
    spesifikasi §3; catat sebelum unggah OSF.
  - **Audit:** tiap respons menyimpan snapshot `cnt_a1..a5`,
    `prio_a1..a5`, dan `arm_rand`, sehingga penugasan dapat direkonstruksi
    dan diperiksa ulang tanpa identitas peserta. Hitungan kumulatif per
    lengan per bahasa diperiksa berkala hanya untuk keseimbangan
    teknis, bukan outcome.
  - **Batas jujur:** (1) tidak ada penguncian transaksional — peserta
    yang bersamaan membaca snapshot yang sama dapat menerima lengan
    yang sama; simulasi batch bersamaan 5 memberi selisih akhir rerata
    4,0 pada n=290. Snapshot diambil saat halaman penyaringan tampil,
    jadi peserta yang lama berhenti di halaman itu menambah kebasian
    yang sama. (2) Keseimbangan berlaku untuk penugasan, bukan
    penyelesaian: putus di tengah yang berbeda antar-lengan tetap bisa
    menimpangkan n teranalisis dan dilaporkan apa adanya. (3) Slot
    terakhir tiap blok 5 dapat diramalkan oleh siapa pun yang tahu
    hitungan saat itu; hitungan tidak ditampilkan ke peserta dan akses
    admin dibatasi, ukuran blok tidak diumumkan di materi rekrutmen.
    (4) Respons dummy/uji ikut terhitung: semua data uji wajib dihapus
    dan hitungan diverifikasi nol (snapshot peserta pertama
    `cnt_ai = 1` untuk semua i) sebelum peluncuran; tidak ada entri uji
    sesudah data utama mulai.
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
3. Aktifkan panel integration `src` di ketiga survei, dan aktifkan
   plugin inti **StatFunctions** di Plugin Manager (syarat randomisasi
   blok di atas).
4. Isi penanda kolaborator/etik, tempel bunyi IDAQ sesudah izin, terapkan
   revisi tinjauan ahli secara identik dengan naskah vignette/instrumen.
5. Catat metode least-filled setara blok 5 di pra-registrasi/OSF.
6. Uji teknis (di bawah), hapus data dummy dan verifikasi hitungan
   penugasan kembali nol, baru aktifkan sesudah OSF.

## Uji teknis wajib sebelum uji keterbacaan

Sesuai `struktur-formulir-survei.md` §9.4, per bahasa:

- [ ] 15 penugasan dummy: kelima lengan muncul, `arm_rand` tersimpan,
      vignette yang tampil sesuai lengan, tidak ada paparan silang.
- [ ] Blok seimbang: 25 penugasan dummy berurutan per bahasa memberi
      tepat 5 per lengan; snapshot `cnt_ai - 1` pada tiap respons cocok
      dengan hitungan penugasan sebelumnya; `arm_rand` tidak berubah
      antar-halaman; peserta gugur penyaringan tidak mengubah hitungan.
      Ulangi dengan StatFunctions nonaktif untuk memastikan kegagalan
      terlihat (vignette kosong), lalu aktifkan kembali.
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
IDAQ, kode array 1–7 dan 0–10, `savetimings/anonymized` aktif, IP mati,
dan logika blok (`cnt_a1..a5` memakai `statCountIf(..., 0)`, `prio_a1..a5`
tersembunyi di grup penyaringan, `arm_rand` least-filled membeku tanpa
`rand(1,5)`). Formula `arm_rand` diverifikasi terhadap implementasi acuan
pada 20.000 kombinasi hitungan/prioritas acak, dan `simulasi_blok.py`
memverifikasi selisih antar-lengan ≤1 di bawah pencatatan berurutan.
Skrip transformasi diuji pada ekspor dummy buatan: keluar 33 kolom identik
skema pipeline, `attention_pass`, prorata IDAQ ≥12/15, dan `src` kosong
menjadi `unknown` bekerja.

**Keterbatasan validasi:** berkas belum pernah diimpor ke LimeSurvey sungguhan
(tidak ada server di lingkungan kerja ini), jadi kompatibilitas versi
(DBVersion 359 pada berkas; LimeSurvey 5/6 umumnya mengimpor format lama,
tetapi ini belum terverifikasi), perilaku `statCountIf` atas nilai equation
`arm_rand` (termasuk format tersimpan "1".."5" dan hitungan respons belum
selesai), pembekuan equation `is_empty(self)` antar-halaman, relevance grup,
panel integration, dan tampilan RTL **belum teruji**. Semua itu hanya bisa dibuktikan pada uji
teknis di server nyata; jangan aktifkan survei sebelum uji itu lulus.
