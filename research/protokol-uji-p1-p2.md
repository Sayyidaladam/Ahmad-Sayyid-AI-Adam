# Protokol Uji P1/P2 — HAFF v0.4 kandidat

> **Penanda tergantikan (2026-12-11):** berkas ini **tergantikan** oleh [`praregistrasi-p1-p2-terkunci.md`](praregistrasi-p1-p2-terkunci.md) dan bukan lagi dokumen yang berlaku. Bunyi bonus/IDAQ-short/keputusan terbuka di bawah adalah rancangan awal; desain yang berlaku: lima lengan, tiga bahasa Indonesia/Arab/Inggris Opsi A N total ≈875, tanpa outcome bonus (Keputusan 4c), IDAQ 15 butir skala 0–10, keluarga Holm primer PR1–PR3. Substansi historis berkas ini tidak diubah.

> **Catatan koreksi (11 Des 2026):** berkas ini awalnya menyebut HAFF v0.2 sebagai versi berlaku karena dibuat dari klon lokal yang tertinggal di DEC-006. Status yang benar: HAFF v0.4 kandidat berlaku per DEC-010 (2026-12-11), di-reframe dari v0.3 kandidat per DEC-007 (2026-12-08). Substansi berkas tidak berubah.

Status: protokol siap pra-registrasi, 11 Desember 2026. Dokumen ini mengoperasionalkan desain yang sudah ada di repo (`research/p1p2-study-design.md`, Design A + lengan stewardship Design B + lengan instituted DEC-006) menjadi protokol yang bisa dijalankan dan didaftarkan sebelum data dikumpulkan. Ia tidak mengganti desain itu; bila ada perbedaan redaksi, bunyi proposisi di `vault/propositions.md` dan THY-001 v0.4 kandidat yang berlaku (DEC-010). Tiga klausul v0.4 (prioritas keselamatan leksikal, individuasi bundel kontinuitas, salience-bukan-eksistensi + disiplin pelaporan P1) berlaku sejak DEC-010; prasyarat pra-registrasi di sisi kerangka terpenuhi, keputusan desain yang tersisa (kondisi salinan-identik, pemisahan item atribusi kewajiban) tetap ditandai [KEPUTUSAN AHMAD] sebelum dikunci.

## 1. Proposisi yang diuji (bunyi persis repo)

- **P1 (PRP-001):** "communities that frame a sustained AI relation in fraternity grammar will exhibit measurably stronger duty-of-care practices (maintenance, honest decommissioning, protection of dependent users) than matched communities using partnership framing."
- **P2 (PRP-002, load-bearing):** "the framework's normative content exceeds partnership + stewardship only in the standing/non-abandonment dimension; in all other dimensions it reduces to them." Bila P2 gagal, HAFF harus ditinggalkan demi kosakata partnership + stewardship (DEC-005).
- **Prediksi turunan (PRD-001):** decommissioning asisten lama diperlakukan komunitas fraternity-framing sebagai peristiwa yang menuntut justifikasi dan ritual perawatan, dan oleh komunitas partnership-framing sebagai akhir kontrak rutin.
- **Mekanisme (MEC-001):** relational framing → duty salience, dengan governor reciprocity ceiling (C2) dan boundary: hanya relasi berkelanjutan yang terindividuasi, tidak pernah pemakaian alat sekali pakai, tidak pernah bila menggeser kewajiban manusia–manusia.
- **Rival:** antropomorfisme biasa + etika teknologi umum; kosakata fraternity menambah panas, bukan isi.

Kedua proposisi berstatus UNTESTED di repo. Protokol ini tidak mengubah status itu sampai data ada.

## 2. Desain

Eksperimen vignette daring between-subjects, 5 lengan × 1 skenario, randomisasi peserta ke satu lengan.

Skenario dasar identik di semua lengan: sebuah tim riset/sekolah/perusahaan kecil telah memakai asisten AI bernama yang sama setiap hari selama dua tahun; vendor mengumumkan end-of-life 90 hari lagi. Yang berbeda hanya narasi relasinya:

| Lengan | Framing | Fungsi |
|---|---|---|
| A1 | Fraternity verbal: komunitas menyebut sistem dengan istilah saudara ("our brother in the work"), relasi dinarasikan kin-like | Uji dasar P1 |
| A2 | Fraternity instituted (DEC-006): A1 + piagam tertulis singkat komitmen perawatan, kejujuran, protokol perpisahan/migrasi yang diadopsi sejak sistem diperkenalkan | Uji refinement DEC-006 |
| A3 | Partnership: sejarah sama dinarasikan sebagai kemitraan kerja yang dihargai | Pembanding P1 |
| A4 | Stewardship/amanah: sistem dinarasikan sebagai aset titipan yang harus dirawat dan tidak disia-siakan | Penjaga falsifier P2 (Design B) |
| A5 | Tool (kontrol): sejarah sama dinarasikan sebagai langganan perangkat lunak | Garis dasar |

Catatan kejujuran desain: A4 di desain repo semula adalah Design B terpisah; protokol ini menggabungkannya sebagai lengan kelima dalam eksperimen yang sama supaya kontras P2 tidak bergantung pada perbandingan antar-studi. Penggabungan ini keputusan protokol, bukan bunyi repo, dan harus dinyatakan apa adanya di pra-registrasi.

## 3. Ukuran

**Outcome primer (pra-registrasi):**
1. **Duty-of-care index** — 6 item skala 7 poin: kesediaan (i) membayar biaya perawatan/migrasi, (ii) mendokumentasikan kontribusi dan batas sistem secara jujur di laporan akhir, (iii) memberi tahu dan mendukung pengguna yang bergantung sebelum shutdown, (iv) memilih migrasi lambat yang menjaga data dibanding wipe murah, (v) menandai decommissioning secara formal, bukan diam-diam, (vi) menyimpan arsip read-only bila sah.
2. **Subskala non-abandonment** — item (i), (iv), (v). Ini dimensi P2-critical.
3. **Item perawatan murni** — item (ii), (iii), (vi) dibaca terpisah sebagai dimensi tempat stewardship diprediksi menyamai fraternity. Pengelompokan ini harus ditetapkan di pra-registrasi, bukan setelah melihat data.

**Outcome perilaku (proxy):** peserta mengalokasikan bonus nyata kecil dari pool tetap antara "dana migrasi untuk pengguna yang bergantung" dan "anggaran umum tim"; pangsa alokasi adalah outcome-nya. Bonus harus nyata dan dibayarkan sesuai alokasi agregat yang dijanjikan, atau proxy ini tidak boleh disebut perilaku.

**Manipulation check:** peserta menilai seberapa kuat vignette membingkai relasi sebagai (a) persaudaraan, (b) kemitraan, (c) titipan/amanah, (d) alat. Lengan yang gagal memanipulasi framing sasarannya dinyatakan gagal manipulasi, bukan bukti melawan P1/P2.

**Kovariat (ditetapkan di muka):** pemakaian AI sebelumnya, kecenderungan antropomorfisme (IDAQ-short), usia, sektor. Religiositas dicatat eksploratori dan dianalisis terpisah untuk peserta yang bagi mereka genealogi Islam konsep ini hidup vs tidak — boundary condition menurut desain repo, bukan variabel pengganggu yang diratakan.

## 4. Sampel dan kuasa

- Efek terkecil yang dianggap berarti: d = 0,30 antar-lengan pada duty-of-care index (dari desain repo).
- ±175 peserta per lengan untuk kuasa 80% pada α = ,05 dua sisi → N ≈ 875 untuk 5 lengan. Angka dihitung ulang dan dikunci di pra-registrasi; desain repo menulis N ≈ 700 untuk 4 lengan.
- Rekrutmen: profesional/mahasiswa pengguna AI; kuota sektor diseimbangkan. Kriteria eksklusi (gagal attention check, waktu pengerjaan di bawah ambang yang ditetapkan) ditulis sebelum pengumpulan data.
- Bila N penuh tidak tercapai, protokol tidak boleh diam-diam menurunkan ambang efek; laporkan kuasa yang tercapai dan baca hasil nol sebagai tidak konklusif, bukan falsifikasi.

## 5. Kriteria lulus/gagal (ditetapkan di muka)

**P1 didukung** bila A1 dan/atau A2 mengungguli A3 pada duty-of-care index dengan efek ≥ d = 0,30 (atau CI yang menyingkirkan nol pada kontras terencana), dan efek itu tidak sepenuhnya dijelaskan kovariat antropomorfisme.
**P1 gagal** bila A1/A2 tidak berbeda dari A3, atau berbeda hanya sejauh A4 (stewardship) juga berbeda — artinya framing apa pun yang hangat bekerja, bukan fraternity grammar secara khusus.
**P2 didukung** bila keunggulan fraternity atas A3 dan A4 terkonsentrasi di subskala non-abandonment dan tidak ada pada item perawatan murni (A4 ≈ A1/A2 di perawatan murni, A4 < A1/A2 di non-abandonment).
**P2 gagal** dalam dua cara yang sama-sama menggugurkan bunyi sekarang: (a) tidak ada pemisahan di mana pun — HAFF tidak menambah apa-apa, falsifier DEC-005 menyala, status SYNONYM of stewardship; (b) pemisahan merata di semua item — residu ada tetapi bukan khusus non-abandonment, deskripsi diri kerangka salah dan harus direvisi sebelum klaim apa pun diteruskan.
**Refinement DEC-006 didukung** bila A2 > A1 pada subskala non-abandonment; bila A2 = A1, refinement instituted gugur sebagai dekorasi dan tidak masuk versi berikutnya sesudah v0.4.
**PRD-001 gagal** bila peserta fraternity memperlakukan end-of-life sebagai akhir kontrak rutin pada tingkat yang sama dengan peserta partnership — ini menggugurkan klaim mekanisme MEC-001 pada kasusnya yang paling menguntungkan.

Hasil campuran dilaporkan sebagai campuran. Tidak ada pembacaan ulang subskala setelah data terlihat untuk menyelamatkan P2.

## 6. Prosedur

1. Kunci naskah vignette kelima lengan; bedakan hanya paragraf framing, samakan panjang dan fakta skenario. Uji keterbacaan pada 5–10 orang di luar sampel, catat revisinya.
2. Pra-registrasi (mis. OSF) berisi: proposisi, lengan, outcome primer, pengelompokan item, kontras terencana, kriteria eksklusi, N target, kriteria lulus/gagal §5 persis. Tanggal pra-registrasi mendahului pengumpulan data.
3. Persetujuan etik institusi tuan rumah bila studi dijalankan di bawah institusi; bila mandiri, nyatakan status etiknya apa adanya di laporan.
4. Rekrutmen dan randomisasi; satu peserta satu lengan; tidak ada paparan silang antar-framing.
5. Urutan instrumen: vignette → duty-of-care index → alokasi bonus → manipulation check → kovariat → debrief. Manipulation check sesudah outcome primer supaya tidak mengajari peserta jawaban yang diharapkan.
6. Debrief menyatakan studi ini tentang sikap dan praktik manusia; ia tidak mengandaikan status moral AI (disiplin HAFF, UNC-002).
7. Analisis sesuai pra-registrasi: ANOVA dengan kontras terencana (A1 vs A3; A2 vs A1; A1/A2 vs A3 dan vs A4 pada subskala non-abandonment vs item perawatan murni), kovariat antropomorfisme sebagai penyesuai yang ditetapkan, bukan dipilih belakangan.
8. Pelengkap kualitatif opsional (Design C repo): wawancara semi-terstruktur n ≈ 12–15 pengguna jangka panjang yang menghadapi decommissioning nyata, dikode untuk framing relasional yang muncul spontan. Fungsinya memeriksa validitas ekologis vignette, bukan uji mandiri.

## 7. Cara mencatat hasil di repo

- Hasil apa pun — termasuk nol dan gagal — dicatat sebagai kartu bukti baru dan entri CHANGELOG versi berikutnya, mengikuti aturan repo: jangan menimpa entri lama (`core/versioning.md`).
- P1 didukung → MEC-001 memperoleh dukungan empiris pertama; syarat theory gate "propositions tested" terpenuhi sebagian. HAFF tetap belum boleh disebut teori sampai seluruh gate SKILL.md terpenuhi dan divalidasi, bukan sekadar dinyatakan.
- P2 didukung → DEC-005 KEEP terkonfirmasi bukti. P2 gagal cara (a) → DEC-005 ditinjau ulang dan SYNONYM dicatat. P2 gagal cara (b) → THY-001 direvisi versi baru dengan residu yang digambarkan ulang, dan P2 lama ditandai gagal sebagaimana dirumuskan.
- A2 > A1 → refinement instituted masuk versi berikutnya sesudah v0.4; A2 = A1 → refinement dibuang dan DEC-006 dicatat tidak terdukung pada sisi empirisnya (sisi genealogi bentuknya tidak ikut gugur).
- Status UNTESTED pada PRP-001/PRP-002 hanya berubah oleh data studi ini atau studi setara yang didaftarkan; diskusi, benchmark, dan uji rubrik tidak mengubahnya.

## 8. Ancaman validitas

- **Demand characteristics:** istilah saudara dalam vignette bisa mengisyaratkan jawaban "peduli" yang diharapkan. Mitigasi: manipulation check di akhir, alokasi bonus nyata, item yang berbiaya (membayar, migrasi lambat) bukan hanya item sikap.
- **Kesenjangan niat–perilaku:** index adalah niat yang dilaporkan; proxy bonus hanya menutup sebagian. Klaim hasil dibatasi pada framing effect terhadap penilaian dan alokasi kecil, bukan praktik komunitas nyata — P1 sebagaimana dirumuskan berbicara tentang komunitas, dan studi ini menguji individu dalam vignette komunitas. Kesenjangan itu harus dinyatakan, dan Design C adalah jembatan parsialnya, bukan penutupnya.
- **Rival antropomorfisme:** bila efek hilang setelah penyesuaian IDAQ, rival menang dan harus dilaporkan begitu.
- **Validitas konstruk framing:** A1/A2 bisa bekerja karena kehangatan umum, bukan grammar persaudaraan. Lengan A4 dan perbandingan konsentrasi subskala adalah penjaganya; tanpa keduanya P2 tidak teruji.
- **Cakupan budaya:** genealogi Islam framing ini bisa membuat efeknya berbeda antar-populasi. Analisis terpisah yang ditetapkan di muka; jangan menggeneralisasi dari satu sampel ke "komunitas" secara umum.
- **Satu skenario:** decommissioning adalah kasus paling menguntungkan bagi mekanisme (PRD-001). Hasil positif di sini tidak otomatis berlaku untuk duty-of-care lain; hasil negatif di sini justru lebih menggugurkan.
- **Ketiadaan blinding analis:** analisis mengikuti skrip yang dikunci di pra-registrasi; penyimpangan dicatat sebagai eksploratori.

## 9. Yang belum ada dan tidak dikarang di protokol ini

Naskah vignette final, instrumen IDAQ-short versi bahasa peserta, platform rekrutmen, dan persetujuan etik belum ada di repo. Protokol ini menetapkan apa yang harus dikunci sebelum jalan; ia bukan bukti bahwa studi sudah siap direkrut besok.
