# Analisis Kuasa Statistik Desain P1/P2 — Opsi A

**Status:** analisis kuasa *a priori* atas desain terkunci di `praregistrasi-p1-p2-terkunci.md` (N total ≈875 sesudah eksklusi, lima lengan, tiga bahasa Indonesia/Arab/Inggris, Opsi A: ≈290 peserta per bahasa, ≈58 per lengan per bahasa; analisis gabungan utama, per bahasa dan interaksi lengan × bahasa eksploratori). Dokumen ini tidak mengubah pra-registrasi; ia menghitung konsekuensi kuasa dari angka yang sudah dikunci, supaya pelaporan hasil kelak jujur. **Addendum keputusan 2026-12-11 di akhir dokumen**: keluarga Holm dipersempit menjadi tiga kontras primer dan kuasanya dihitung ulang di sana; tabel keluarga delapan di badan dokumen dipertahankan sebagai riwayat yang memotivasi keputusan itu. Dihitung 2026-12-11 dengan Python (SciPy, distribusi t non-sentral).

## Metode dan asumsi

- **Uji:** kontras linear antar-lengan pada duty-of-care index (atau subskala), dua sisi, α = 0,05, sesuai patokan desain repo (±175/lengan untuk kuasa 80% pada d = 0,30).
- **Kuasa dihitung analitik** dari distribusi t non-sentral: parameter non-sentralitas = d / SE kontras, dengan SE = √(Σ wᵢ²/nᵢ) dalam satuan SD gabungan, derajat bebas dari model sel lengan × bahasa (gabungan: 875 − 15; per bahasa: 290 − 5). Ini setara kuasa uji-t dua kelompok untuk kontras berpasangan dan generalisasinya untuk kontras gabungan lengan.
- **Kontras yang dihitung** mengikuti keluarga terencana §7 pra-registrasi: A1 vs A3 (mewakili juga A2 vs A1, n sama), dan (A1+A2)/2 vs A3 (mewakili juga vs A4). Interaksi bahasa dihitung sebagai selisih kontras (A1−A3) antara dua bahasa.
- **Koreksi Holm:** keluarga kontras §7 memuat empat kontras (A1 vs A3; A2 vs A1; A1/A2 vs A3; A1/A2 vs A4) yang masing-masing dijalankan pada dua subskala (non-abandonment dan perawatan murni), sehingga keluarga yang masuk koreksi berukuran **delapan** — kecuali bila Ahmad/kolaborator menetapkan penghitungan lain sebelum unggah (kontras interaksi dimensi × lengan untuk P2 bisa menambahnya lagi). Holm bersifat bertahap: p terkecil diuji pada α/8 = 0,00625, berikutnya α/7, dan seterusnya sampai α. Tabel menampilkan α = 0,05 (tanpa koreksi), α/4 = 0,0125 (bila keluarga dihitung empat), dan α/8 = 0,00625 (kasus terberat Holm untuk keluarga delapan). Kuasa sesungguhnya untuk kontras tertentu bergantung peringkat p-nya; angka α/8 adalah batas bawah kuasa kontras dalam keluarga.
- **Asumsi lain:** pembagian bahasa rata (≈58/sel; ketimpangan capaian antar-bahasa menurunkan kuasa sel terkecil lebih jauh), varians homogen antar-lengan/bahasa, efek searah antar-bahasa untuk analisis gabungan, dan **tanpa** keuntungan penyesuaian kovariat (IDAQ, pemakaian AI, dll. bisa menaikkan kuasa bila menjelaskan varians outcome, tetapi besarnya tidak diasumsikan di sini). Angka N adalah N sesudah eksklusi.

## Hasil

### Kuasa kontras utama gabungan (175/lengan)

| Kontras | d = 0,20 | d = 0,30 | d = 0,40 |
|---|---|---|---|
| A1 vs A3, α = 0,05 | 0,46 | **0,80** | 0,96 |
| A1 vs A3, α/4 = 0,0125 | 0,26 | 0,62 | 0,89 |
| A1 vs A3, α/8 = 0,00625 | 0,19 | 0,53 | 0,84 |
| (A1+A2)/2 vs A3, α = 0,05 | 0,58 | 0,90 | 0,99 |
| (A1+A2)/2 vs A3, α/4 | 0,37 | 0,77 | 0,97 |
| (A1+A2)/2 vs A3, α/8 | 0,28 | 0,69 | 0,94 |

Patokan desain terkonfirmasi persis: 175/lengan memberi kuasa 0,80 pada d = 0,30 **sebelum** koreksi multiplisitas. Sesudah Holm atas keluarga delapan, kuasa kontras berpasangan pada d = 0,30 turun ke kisaran **0,53–0,80** bergantung peringkat p (0,53 untuk p terkecil yang diuji pada α/8), dan kontras gabungan lengan (A1+A2)/2 vs A3 ke **0,69–0,90**. Efek terkecil yang terdeteksi dengan kuasa 80% (MDE) pada α/8 adalah d = 0,38 untuk kontras berpasangan dan d = 0,33 untuk kontras gabungan lengan. Lebar setengah interval kepercayaan 95% kontras gabungan ≈ ±0,21 SD (berpasangan) dan ±0,18 SD (gabungan lengan).

### Kuasa per bahasa (58/lengan/bahasa)

| Kontras per bahasa | d = 0,20 | d = 0,30 | d = 0,40 |
|---|---|---|---|
| A1 vs A3, α = 0,05 | 0,19 | 0,36 | 0,57 |
| A1 vs A3, α/8 | 0,05 | 0,13 | 0,28 |
| (A1+A2)/2 vs A3, α = 0,05 | 0,24 | 0,46 | 0,70 |
| (A1+A2)/2 vs A3, α/8 | 0,07 | 0,19 | 0,40 |

Per bahasa, kuasa pada d = 0,30 hanya **0,36** (berpasangan, tanpa koreksi) — jauh di bawah 80%. MDE 80% per bahasa adalah d = 0,52 (berpasangan) dan d = 0,45 (gabungan lengan) pada α = 0,05. Setengah lebar CI 95% per bahasa ≈ ±0,37 SD, sehingga estimasi per bahasa hanya bisa membedakan efek nol dari efek besar. Ini persis konsekuensi Opsi A yang sudah dinyatakan di §4 pra-registrasi; angka-angkanya kini terkuantifikasi.

### Kuasa interaksi lengan × bahasa

Selisih efek (A1−A3) antara dua bahasa (58/sel) mempunyai SE = 0,26 SD. Kuasa mendeteksi perbedaan efek antar-bahasa sebesar Δd:

| Δd antar-bahasa | 0,20 | 0,30 | 0,40 | 0,60 |
|---|---|---|---|---|
| Kuasa, α = 0,05 | 0,12 | 0,21 | 0,33 | 0,63 |

MDE 80% interaksi adalah Δd = 0,74 — hanya perbedaan efek antar-bahasa yang sangat besar (mis. d = 0,40 di satu bahasa dan d = −0,34 di bahasa lain) yang bisa dikonfirmasi. Setengah lebar CI 95% interaksi ≈ ±0,52 SD. Interaksi memang eksploratori, sebagaimana dikunci.

### N yang dibutuhkan untuk kuasa 80% per bahasa (d = 0,30)

| Target | per lengan per bahasa | N total (5 lengan × 3 bahasa) |
|---|---|---|
| Kontras berpasangan, α = 0,05 | 175 | ≈2.625 |
| Kontras berpasangan, α/4 (Holm keluarga 4) | 248 | ≈3.726 |
| Kontras berpasangan, α/8 (Holm keluarga 8) | 285 | ≈4.274 |
| Kontras (A1+A2)/2 vs A3, α = 0,05 | 131 | ≈1.968 |
| Kontras (A1+A2)/2 vs A3, α/8 | 214 | ≈3.208 |
| Interaksi Δd = 0,30, α = 0,05 | 349 per sel | ≈5.234 |
| Interaksi Δd = 0,40, α = 0,05 | 196 per sel | ≈2.945 |

Angka baris pertama adalah Opsi B yang tidak dipilih (≈875 per bahasa). Dengan Holm keluarga delapan, bahkan Opsi B tidak memberi kuasa 80% per bahasa untuk kontras berpasangan pada d = 0,30 (butuh ≈285/lengan/bahasa).

## Implikasi jujur untuk pelaporan

1. **Klaim kuasa 80% desain ini berlaku untuk analisis gabungan sebelum koreksi Holm.** Sesudah Holm, kuasa kontras utama pada efek terkecil yang dianggap berarti (d = 0,30) adalah sekitar 0,53–0,80 (berpasangan) — studi ini bisa melewatkan efek d = 0,30 yang nyata dengan peluang yang tidak kecil, terutama bila kontrasnya bukan yang p-nya terkecil. Hasil nol gabungan karenanya dibaca sebagai *tidak konklusif terhadap d = 0,30* kecuali CI-nya menyingkirkan 0,30, bukan sebagai falsifikasi bersih. Ini perlu dinyatakan di pra-registrasi sebelum unggah, atau keluarga Holm dipersempit secara sah di muka (mis. menetapkan satu kontras primer per proposisi di luar keluarga, atau keluarga empat bukan delapan dengan subskala sebagai analisis sekunder) — keputusan Ahmad bersama kolaborator, bukan perubahan sesudah data.
2. **Hasil per bahasa bersifat deskriptif.** Kuasa 0,36 dan CI ±0,37 SD berarti bahasa yang "signifikan" dan yang "tidak" tidak bisa dibandingkan sebagai bukti perbedaan; perbedaan antar-bahasa hanya dinilai lewat interaksi, yang kuasanya 0,21 pada Δd = 0,30. Bahasa Arab — tempat genealogi konsep ini hidup — tidak bisa memberi vonis sendiri pada Opsi A; ia menyumbang sepertiga data gabungan dan estimasi deskriptif.
3. **Efek yang lebih kecil dari patokan (d = 0,20) kemungkinan besar terlewat** bahkan gabungan (kuasa 0,46 sebelum koreksi, 0,19 pada α/8). Sebaliknya efek d = 0,40 terdeteksi andal gabungan (0,96; 0,84 pada α/8).
4. **Ketimpangan capaian antar-bahasa memperburuk sel terkecil.** Angka di atas mengasumsikan pembagian rata; bahasa yang hanya mencapai separuh target mempunyai kuasa per bahasa di bawah 0,25 pada d = 0,30. Pembagian target antar-bahasa dan aturan berhenti per bahasa yang dinyatakan sebelum unggah (§4) menentukan seberapa buruk ini.
5. **Penyesuaian kovariat adalah satu-satunya penolong kuasa yang sah tanpa menambah N** — bila IDAQ dan kovariat lain menjelaskan, katakan, 10% varians outcome, SE menyusut ±5% dan kuasa naik beberapa poin. Besarannya tidak boleh diklaim di muka; ia dilaporkan apa adanya dari data.
6. Angka-angka ini sebaiknya **dilampirkan atau dirujuk di pra-registrasi** (§4/§7) sebelum unggah, menggantikan kalimat kualitatif "orde kuasa rancangan semula", supaya pembaca OSF melihat batas kuasa yang sama dengan yang peneliti lihat.

## Reproduksibilitas

Dihitung analitik dengan distribusi t non-sentral (SciPy 1.11.4): kuasa = P(|T_df(ncp)| > t_{1−α/2,df}), ncp = d/SE, SE = √(Σ wᵢ²/nᵢ). N kebutuhan dicari dengan akar numerik atas fungsi kuasa yang sama. Tidak ada simulasi Monte Carlo; hasil analitik eksak untuk model normal varians homogen yang diasumsikan.

## Addendum keputusan (2026-12-11): keluarga Holm dipersempit menjadi kontras primer

Sesudah analisis kuasa di atas, Ahmad menetapkan keluarga Holm dipersempit dari delapan kontras menjadi **tiga kontras primer, satu untuk tiap klaim terkunci**, sebelum pra-registrasi diunggah dan sebelum data apa pun dikumpulkan. Amandemennya tercatat di kepala `praregistrasi-p1-p2-terkunci.md` dan §6–§7 dokumen itu; skrip `analisis/analisis_p1p2.py` disesuaikan dan diuji ulang pada data simulasi.

**Keluarga primer persisnya:**

| Kontras | Klaim | Definisi |
|---|---|---|
| PR1 | P1 | Fraternity gabungan (A1+A2)/2 vs partnership A3 pada duty-of-care index |
| PR2 | P2 | Interaksi dimensi × lengan fraternity vs stewardship A4: keunggulan fraternity pada non-abandonment dikurangi keunggulannya pada perawatan murni (selisih skor dimensi per peserta) |
| PR3 | Refinement DEC-006 | A2 vs A1 pada subskala non-abandonment |

Alasan pemilihannya prinsipil: PR1 adalah bunyi P1 sendiri (kedua lengan fraternity adalah instansiasi fraternity grammar; pemisahan A1/A2 adalah pertanyaan DEC-006); PR2 adalah uji P2 yang sebenarnya terhadap penjaga falsifier-nya (residu yang diklaim adalah kelebihan atas stewardship khusus di non-abandonment); PR3 adalah penentu empiris refinement instituted. Kontras lain (A1 vs A3 dan A2 vs A3 pada index; fraternity vs A3/A4 per subskala; interaksi dimensi fraternity vs A3; perbandingan ke tool A5; per bahasa; interaksi lengan × bahasa) menjadi sekunder/eksploratori: dilaporkan dengan ukuran efek, CI, dan p mentah berlabel eksploratori, tanpa klaim konfirmatori.

**Kuasa keluarga primer pada d = 0,30** (metode dan asumsi sama dengan badan dokumen; Holm m = 3, ambang bertahap α/3 = 0,0167 untuk p terkecil sampai α = 0,05 untuk p terbesar; angka pertama adalah kuasa pada ambang terberat, yaitu batas bawahnya):

| Kontras primer | Kuasa pada α/3 | Kuasa pada α | MDE 80% pada α/3 |
|---|---|---|---|
| PR1 (A1+A2)/2 vs A3, index | **0,80** | 0,90 | d = 0,30 |
| PR2 interaksi dimensi vs A4, r antar-subskala = 0,5 | **0,80** | 0,90 | Δd = 0,30 |
| PR2 pada r = 0,3 / r = 0,7 | 0,63 / 0,96 | 0,78 / 0,99 | Δd = 0,36 / 0,23 |
| PR3 A2 vs A1, non-abandonment | **0,66** | 0,80 | d = 0,35 |

Catatan kuasa PR2: Δd adalah selisih keunggulan antar-dimensi (mis. keunggulan d = 0,30 di non-abandonment dan 0 di perawatan murni). Karena kontrasnya selisih skor dalam peserta yang sama, galat bakunya menyusut bila kedua subskala berkorelasi; r = 0,5 adalah asumsi netral yang dinyatakan terbuka, bukan klaim empiris, dan sensitivitasnya ditampilkan. PR3 tetap yang terlemah karena kontras berpasangan 175 vs 175; itu diterima karena refinement DEC-006 adalah klaim turunan, bukan load-bearing, dan hasil nolnya dibaca terhadap CI, bukan sebagai bukti A2 = A1 persis.

Dengan keluarga primer ini, dua klaim utama (P1 dan P2) kembali berkuasa ≈0,80 pada efek terkecil yang dianggap berarti sesudah koreksi multiplisitas — persis patokan rancangan semula — tanpa menambah N dan tanpa melonggarkan α. Harga yang dibayar dinyatakan terbuka: kontras sekunder tidak lagi bisa memberi vonis konfirmatori, termasuk pemisahan A1 vs A2 terhadap partnership dan interaksi dimensi terhadap partnership; pola sekunder hanya membacakan konsistensi arah di sekitar vonis primer.
