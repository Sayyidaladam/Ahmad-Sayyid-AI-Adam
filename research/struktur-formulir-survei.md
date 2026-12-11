# Struktur Formulir Survei P1/P2 — Spesifikasi Siap Bangun

Status: **spesifikasi teknis, formulir belum dibuat dan belum diterbitkan**, 11 Desember 2026. Dokumen ini menerjemahkan `instrumen-survei-trilingual.md` dan `praregistrasi-p1-p2-terkunci.md` menjadi rancangan formulir yang bisa dibangun begitu platform dipilih. Ia tidak mengubah keputusan terkunci: eksperimen vignette between-subjects lima lengan (A1 fraternity verbal, A2 fraternity instituted, A3 partnership, A4 stewardship/amanah, A5 tool), randomisasi lengan **di dalam tiap bahasa**, tiga bahasa instrumen (Indonesia, Arab, Inggris), N total ≈875 sesudah eksklusi (Opsi A; ≈290 per bahasa, ≈58 per lengan per bahasa), tanpa kompensasi, tanpa outcome uang. Sisa sebelum unggah OSF (kolaborator/etik, tinjauan ahli, uji keterbacaan, izin IDAQ) tetap berlaku; formulir tidak dibuka untuk data utama sebelum pra-registrasi publik terunggah dan mendahului data pertama.

## 1. Arsitektur: tiga formulir, satu skema data

- **Tiga formulir/tautan terpisah, satu per bahasa** (ID, AR, EN), bukan satu formulir multibahasa dengan pemilih bahasa di tengah. Alasannya: peserta mengerjakan satu bahasa sampai selesai dan perpindahan bahasa di tengah tidak diperkenankan (pra-registrasi §1); tautan terpisah membuat bahasa menjadi sifat tautan yang tercatat otomatis, bukan jawaban yang bisa salah klik. Halaman pembuka bersama (landing) hanya berisi pilihan tiga bahasa yang mengarah ke tiga tautan itu; pilihan bahasa di landing tidak menyimpan data.
- **Skema variabel identik di tiga formulir.** Nama variabel internal sama persis (bahasa hanya nilai variabel `lang`), sehingga ekspor tiga bahasa bisa digabung tanpa pemetaan ulang. Teks yang tampil berbeda bahasa; kode nilai tidak.
- **Arab RTL penuh:** arah kanan-ke-kiri pada seluruh halaman termasuk skala (angka 1–7 tetap terbaca urut; posisi visual jangkar mengikuti konvensi RTL dan harus diperiksa di uji keterbacaan agar "1" tidak tertukar ujungnya). Platform yang tidak mendukung RTL per formulir gugur untuk versi Arab.
- **Satu peserta, satu lengan, tanpa paparan silang.** Lengan ditetapkan sekali sesudah penyaringan lolos dan tidak berubah; peserta tidak pernah melihat vignette lengan lain, termasuk di debrief (debrief hanya menyatakan framing berbeda antar-peserta, tanpa menampilkan bunyinya).

## 2. Alur halaman dan variabel

Urutan halaman terkunci dari instrumen §0. Tiap baris adalah satu halaman/layar; waktu per halaman dicatat (§5).

| # | Halaman | Isi | Variabel tersimpan | Aturan |
|---|---|---|---|---|
| 0 | Landing (di luar formulir) | Pilihan ID/AR/EN | — | Tidak menyimpan data |
| 1 | Persetujuan | Lembar persetujuan bahasa itu; tombol setuju / tidak setuju | `consent` (1/0), `t_consent` | Tidak setuju = akhir, tanpa data jawaban tersimpan; isian [NAMA KOLABORATOR]/[AFILIASI/ETIK] wajib terisi sebelum bangun final |
| 2 | Penyaringan | Usia 18+, mahasiswa/profesional, pemakaian AI, belum pernah mengisi/uji keterbacaan | `elig_*`, `t_screen` | Gagal satu pun = halaman terima kasih akhir; jawaban penyaringan peserta gugur tidak masuk dataset analisis |
| 3 | Vignette | Satu paragraf framing lengan hasil acak + paragraf bersama | `arm` (A1–A5), `t_vignette` | Randomisasi terjadi sebelum halaman ini tampil (§3); tidak ada tombol kembali ke vignette sesudah lanjut |
| 4 | Duty-of-care index | 6 butir, skala kesediaan 7 poin, urutan butir acak | `doc_i`…`doc_vi`, `doc_order`, `t_doc` | Semua wajib; pengelompokan non-abandonment (i/iv/v) vs perawatan murni (ii/iii/vi) tidak ditampilkan |
| 5 | Atribusi kewajiban | 4 butir, skala persetujuan 7 poin, urutan acak | `attr_1`…`attr_4`, `attr_order`, `t_attr` | Label lantai vs salience tidak ditampilkan; di luar index |
| 6 | Interpretasi salinan-identik | 3 butir, urutan tetap | `interp_1`…`interp_3`, `t_interp` | **Hanya A1/A2**; lengan lain melewati halaman ini (variabel kosong terstruktur, bukan nol) |
| 7 | Manipulation check | 4 dimensi framing, skala kekuatan 7 poin, urutan dimensi acak | `mc_fraternity`, `mc_partnership`, `mc_stewardship`, `mc_tool`, `mc_order`, `t_mc` | Sesudah outcome primer, sesuai urutan terkunci |
| 8 | Attention check + kovariat | Attention check; pemakaian AI; IDAQ 15 butir skala 0–10 urutan acak dalam blok; demografi/sektor; negara domisili; status penutur; religiositas eksploratori | `attn_pass`, `ai_use`, `idaq_01`…`idaq_15`, `idaq_order`, `age`, `sector`, `country`, `native_speaker`, `relig_*`, `t_cov` | Religiositas/agama boleh dilewati; sisanya wajib; bunyi butir IDAQ hanya dimasukkan sesudah izin tertulis |
| 9 | Debrief | Penjelasan studi, terima kasih | `t_end`, `complete=1` | Tanpa menampilkan vignette lengan lain; tanpa meminta email/nama |

Variabel administrasi di tiap baris data: `response_id` (acak, dibuat platform), `lang`, `src` (kode sumber rekrutmen, §6), `started_at`, `submitted_at`, `duration_total`, dan waktu per halaman `t_*`. Tidak ada nama, email, nomor telepon, atau identitas langsung di skema ini.

## 3. Randomisasi lengan dan auditnya

Syarat terkunci: acak di dalam bahasa, kelima lengan terwakili seimbang sejauh rekrutmen memungkinkan, dan prosesnya bisa diaudit sesudahnya tanpa membuka identitas peserta.

- **Randomisasi blok seimbang per bahasa** lebih disukai daripada acak murni: blok berisi kelipatan lima penugasan (mis. blok 10 = dua per lengan) yang urutannya diacak, sehingga pada titik berhenti mana pun selisih antar-lengan dalam satu bahasa kecil. Ini penting karena rekrutmen tanpa batas waktu bisa berhenti sebelum N penuh dan capaian antar-bahasa bisa timpang; keseimbangan lengan tidak boleh ikut timpang. Ukuran blok tidak diumumkan ke peserta dan tidak dicantumkan di materi rekrutmen.
- **Titik randomisasi:** sesudah persetujuan dan penyaringan lolos, sebelum vignette tampil. Peserta yang gugur penyaringan tidak mengonsumsi slot blok.
- **Audit:** platform/peneliti menyimpan (a) metode dan ukuran blok, (b) benih (seed) atau log penugasan berurutan per bahasa yang hanya berisi nomor urut, cap waktu, dan lengan — tanpa identitas, (c) hitungan kumulatif per lengan per bahasa yang diperiksa berkala hanya untuk keseimbangan teknis, **bukan** hasil outcome (aturan penghentian §4 pra-registrasi: tidak ada pemeriksaan hasil interim untuk memutuskan berhenti). Log penugasan dan benih disimpan terpisah dari dataset jawaban dan dilampirkan/dinyatakan dalam laporan metode.
- **Yang tidak boleh:** penugasan manual oleh peneliti, tautan berbeda per lengan yang dibagikan selektif (peserta/penyebar bisa memilih), atau mengganti lengan peserta yang berhenti di tengah. Peserta yang berhenti sebelum selesai tercatat tidak lengkap; slotnya tidak "diisi ulang" secara manual — blok berikutnya berjalan apa adanya dan ketidakseimbangan kecil akibat putus di tengah dilaporkan.

## 4. Pengacakan urutan butir

Sesuai instrumen §0: urutan acak per peserta untuk 6 butir duty-of-care index, 4 butir atribusi, 4 dimensi manipulation check, dan 15 butir IDAQ di dalam bloknya. Urutan tetap untuk 3 butir interpretasi (berjenjang) dan urutan halaman itu sendiri.

- Urutan yang tampil **disimpan** (`doc_order`, `attr_order`, `mc_order`, `idaq_order`) agar efek urutan bisa diperiksa dan agar penskoran tidak bergantung pada posisi tampil. Penskoran selalu per kode butir, bukan per posisi.
- Pengacakan butir tidak boleh mengacak jangkar skala: arah skala 1–7 (dan 0–10 IDAQ) sama di semua butir dan bahasa, termasuk tampilan RTL Arab yang harus diverifikasi visual.

## 5. Pencatatan waktu dan eksklusi

- Platform wajib mencatat **waktu per halaman** (detik), minimal halaman vignette dan total. Ambang eksklusi adalah angka detik final per bahasa dari uji keterbacaan (Keputusan 8a); formulir tidak menilai peserta di tempat — eksklusi diterapkan pada analisis, bukan dengan mengeluarkan peserta saat mengisi.
- Waktu halaman yang sangat panjang (tab ditinggal) tidak otomatis eksklusi; hanya ambang bawah yang terkunci. Durasi total dan waktu vignette dilaporkan distribusinya per bahasa.
- Gagal attention check = eksklusi terkunci, diterapkan di analisis; peserta tetap menyelesaikan formulir agar tidak belajar butir pemeriksanya dari pengusiran di tengah.

## 6. Kode sumber rekrutmen

- Setiap kanal penyebaran (grup mahasiswa, komunitas profesional, jaringan Arab, jaringan Inggris, dst.) mendapat kode tautan sendiri, mis. `?src=id-mhs01`, `?src=ar-kom01`, `?src=en-pro01`, yang tersimpan sebagai `src` tanpa identitas peserta. Kode dibuat peneliti sebelum penyebaran dan daftarnya (kode → kanal → tanggal mulai) disimpan sebagai dokumen rekrutmen.
- Kode sumber adalah kovariat terkunci (sumber rekrutmen, pra-registrasi §5) dan alat membaca komposisi/ketimpangan sampel; ia tidak dipakai menyeleksi peserta sesudah data masuk.
- Tautan tanpa kode tetap berfungsi dan tercatat `src=unknown`; proporsinya dilaporkan, bukan dibuang diam-diam.

## 7. Perlindungan data dan anonimitas

- **Tanpa identitas langsung:** matikan pengumpulan email, nama, dan login wajib. Bila platform mengumpulkan alamat IP atau metadata perangkat secara bawaan, nonaktifkan bila bisa; bila tidak bisa, nyatakan di lembar persetujuan dan hapus/pisahkan kolom itu dari dataset analisis sebelum dibagikan.
- **Duplikat:** tanpa identitas, pencegahan pengisian ganda sempurna tidak mungkin dan tidak boleh dijanjikan. Pilihan yang dinyatakan jujur: cookie/penanda browser seperlunya untuk mencegah kirim ulang tidak sengaja, pertanyaan penyaringan "belum pernah mengisi", dan pemeriksaan pola jawaban identik persis sebagai penanda kualitas — bukan penghapusan otomatis tanpa aturan tertulis. Sidik jari perangkat yang invasif tidak dipakai.
- **Penyimpanan:** data mentah hanya di akun peneliti (dan kolaborator pendamping), ekspor berkala ke penyimpanan terenkripsi, akses dibatasi; dataset yang dibagikan/dilampirkan adalah versi anonim tanpa metadata platform. Negara domisili dicatat sebagai negara, bukan kota/alamat.
- **Persetujuan dan penarikan:** karena anonim, penarikan sesudah kirim tidak bisa menunjuk baris tertentu; batas ini dinyatakan di lembar persetujuan, dan tombol tidak setuju/berhenti sebelum kirim adalah jalur penarikannya.

## 8. Perbandingan platform

Penilaian dari pengetahuan umum tentang kemampuan platform, bukan janji harga/fitur terkini; fitur dan syarat layanan wajib dicek ulang pada saat bangun, dan tidak ada harga yang dikarang di sini. Studi ini tanpa pendanaan, jadi syaratnya: gratis atau akses institusi yang sudah ada, tanpa biaya per respons yang menghalangi N≈875.

| Platform | Randomisasi lengan | Pengacakan butir | Waktu per halaman | RTL Arab | Anonimitas | Keterbatasan jujur |
|---|---|---|---|---|---|---|
| **LimeSurvey** (self-hosted/open source) | Ya: grup acak/equation dan kuota bisa meniru blok seimbang | Ya, acak dalam grup | Ya, timing per grup/halaman | Ya | Ya, survei anonim tanpa token | Butuh server/hosting dan perawatan sendiri; blok seimbang persis perlu logika equation/kuota yang diuji; tanggung jawab keamanan data di peneliti |
| **Qualtrics** (bila akses institusi ada) | Ya: randomizer bawaan, embedded data untuk lengan | Ya | Ya: timing question per halaman | Umumnya ya, periksa tema | Ya, anonymize responses | Hanya masuk akal bila lisensi institusi kolaborator/PTIQ/UCR benar-benar tersedia untuk studi ini; tanpa itu berbayar dan di luar jangkauan desain tanpa pendanaan — ketersediaannya belum terverifikasi |
| **Google Forms** | Tidak bawaan: tidak ada penugasan acak lengan; jalan pintas lima formulir per lengan merusak audit dan membuka pemilihan tautan | Terbatas: acak urutan pertanyaan/seksi, bukan terkendali per blok seperti disyaratkan | Tidak: hanya cap waktu kirim, tanpa waktu per halaman | Sebagian; perlu uji visual | Bisa tanpa login/email, tetapi metadata akun Google dan kebijakan data platform berlaku | **Tidak memenuhi syarat terkunci** randomisasi di dalam bahasa dan waktu per halaman; hanya layak untuk uji keterbacaan kasar, bukan data utama |
| **SoSci Survey / formr** (riset daring) | Umumnya ya (pengacakan dan variabel internal) | Ya | Umumnya ya | Periksa per platform | Umumnya ya | Ketersediaan, batas respons gratis, dan lokasi server data harus dicek saat bangun; dukungan RTL dan bahasa antarmuka peserta Arab perlu diverifikasi, tidak diasumsikan |
| **OSF** | — | — | — | — | — | Bukan platform survei; OSF adalah tempat pra-registrasi dan lampiran materi, bukan pengumpulan respons |

## 9. Rekomendasi

1. **Pilihan utama: LimeSurvey self-hosted** pada hosting yang dikendalikan peneliti/kolaborator, karena satu-satunya jalur gratis yang memenuhi semua syarat terkunci sekaligus: randomisasi blok per bahasa yang bisa diaudit, pengacakan butir per blok, waktu per halaman, RTL Arab, dan anonimitas tanpa token. Syaratnya pekerjaan teknis nyata: pemasangan, pembaruan, cadangan, dan pengujian logika blok sebelum uji keterbacaan.
2. **Bila kolaborator pendamping membawa akses Qualtrics institusi** yang sah untuk studi ini, Qualtrics setara atau lebih mudah diaudit (randomizer + embedded data + timing). Keputusan ini mengikuti siapa kolaboratornya; jangan membangun di Qualtrics pribadi berbayar.
3. **Google Forms ditolak untuk data utama** karena randomisasi lengan dan waktu per halaman adalah syarat terkunci, bukan hiasan. Memaksakannya berarti mengamandemen pra-registrasi menurunkan syarat — tidak direkomendasikan.
4. Apa pun platformnya, **uji teknis sebelum uji keterbacaan**: 15 penugasan dummy per bahasa memeriksa keseimbangan blok, halaman interpretasi hanya tampil di A1/A2, urutan butir tersimpan, waktu per halaman tercatat, kode `src` terbawa, ekspor tiga bahasa bergabung bersih, dan tampilan skala RTL Arab tidak terbalik. Hasil uji teknis dicatat; data dummy dihapus dan tidak masuk dataset.

## 10. Yang belum diputuskan / belum ada

- Platform final mengikuti kolaborator pendamping dan hosting yang tersedia; spesifikasi ini tidak memilihkan server dan tidak membuat akun/formulir apa pun.
- Isian lembar persetujuan [NAMA KOLABORATOR]/[AFILIASI/ETIK], bunyi butir IDAQ (izin tertulis), dan teks final tiga bahasa (tinjauan ahli) masuk ke formulir hanya sesudah sisa sebelum unggah itu beres.
- Angka ambang eksklusi per bahasa berasal dari uji keterbacaan; formulir hanya wajib mencatat waktunya.
- Batas respons, syarat layanan, dan lokasi penyimpanan data platform terpilih dicek ulang dan dinyatakan di lembar persetujuan pada saat bangun.
