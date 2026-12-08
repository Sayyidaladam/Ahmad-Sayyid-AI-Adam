# Audit, Perbaikan, dan Pengembangan Ukhuwwah Dzakaiyyah

Tanggal audit: 8 Desember 2026
Objek: repositori Sayyidaladam/Ahmad-Sayyid-AI-Adam, keadaan vault VERSIONED_OUTPUT, HAFF v0.2
Mode kerja: ADVERSARIAL dan DEVELOPMENT

## Putusan ringkas

Gagasan ini layak dilanjutkan, tetapi belum layak dinyatakan sebagai kategori ukhuwah yang sudah terbentuk. Kekuatan terbesarnya justru kejujuran epistemiknya. Lab ini sudah berani menyimpulkan bahwa jalur qiyas klasik tidak mencapai AI APPLICATION, HAFF belum lulus gerbang teori, dan P1 serta P2 belum teruji.

Kelemahan terbesarnya adalah tiga hal yang masih tercampur dalam satu nama, yaitu horizon filosofis Ukhuwwah Dzakaiyyah, kategori normatif satu sisi untuk perilaku manusia, dan hipotesis empiris bahwa bingkai persaudaraan mengubah praktik manusia. Selama ketiganya tidak dipisahkan, keberhasilan salah satunya mudah terbaca sebagai keberhasilan semuanya.

Rekomendasi utama audit ini adalah REFRAME ke HAFF v0.3 dengan pemisahan tegas antara klaim normatif, klaim empiris, dan genealogi Islam. Nama Ukhuwwah Dzakaiyyah dipertahankan sebagai pertanyaan dan horizon riset, bukan sebagai status yang sudah dicapai relasi manusia dan AI.

## Yang sudah kuat

1. Lab tidak mengandaikan kesadaran, perasaan, atau status moral AI.
2. Keputusan DEC-001 sampai DEC-006 membentuk jejak penalaran yang dapat diperiksa, termasuk hipotesis yang gagal.
3. DEC-004 dan DEC-006 berani menutup jalur klasik pada NORMATIVE_CATEGORY dan form-precedent, bukan memaksakan qiyas.
4. P1 dan P2 mempunyai pemalsu yang dinyatakan di muka.
5. Bukti tekstual dipisahkan dari inferensi menuju AI, dan inferensi itu secara konsisten dinilai rendah.
6. Pemeriksa lokal lulus pada salinan yang diaudit, yaitu validate_project.py dan check_lab_consistency.py.

Kekuatan itu nyata. Audit berikut menyerang titik yang masih dapat membuat proyek ini runtuh atau disalahpahami.

## Temuan kritis

### 1. Nama proyek mendahului kesimpulan proyek

DEC-004 menyimpulkan penggunaan bahasa ukhuwah untuk relasi manusia dan AI saat ini adalah kategori normatif yang dipilih secara sadar, bukan kategori klasik yang ditemukan. DEC-006 hanya memberi preseden bentuk melalui ikatan terinstitusi seperti muakhah dan Sahifah Madinah. CTR-003 masih membuka pertanyaan apakah ikatan terinstitusi boleh menyandang nama ukhuwah bila objeknya tidak dapat menjadi pihak.

Namun nama lab, horizon, dan komunikasi publik tetap memakai Ukhuwah Dzakaiyah. Di dalam vault, kehati-hatiannya jelas. Di luar vault, nama itu mudah terbaca sebagai klaim bahwa kategori tersebut sudah sah. Ini adalah semantic stretch pada tingkat merek, walaupun sudah dilarang pada tingkat prosa kerangka.

Perbaikan: tetapkan aturan penamaan tertulis. Ukhuwwah Dzakaiyyah adalah nama pertanyaan riset. Konstruk operasional HAFF v0.3 memakai nama yang tidak meminjam kesimpulan, misalnya kewajiban non-penelantaran terinstitusi. Keputusan nama akhir dicatat sebagai keputusan tersendiri sesudah CTR-003 diputus pemilik secara ilmiah.

### 2. Bahasa standing masuk kembali sesudah dilarang

DEC-003 menyatakan HAFF v0.1 tidak boleh memakai bahasa standing tentang AI karena bahasa itu diam-diam mengandaikan patiensi AI. Kewajiban harus dirumuskan sebagai kewajiban pihak manusia.

Namun DEC-005, PRP-002, MEC-001, dan desain P1/P2 masih menjadikan standing sebagai residu utama HAFF. DEC-005 bahkan menyebut relatum yang terhadapnya perilaku dibingkai secara moral dan kewajiban yang diartikulasikan sebagai terutang di dalam relasi berkelanjutan.

Ini inkonsistensi internal paling tajam. Bila standing berarti kedudukan moral AI, DEC-003 dilanggar. Bila standing hanya berarti keseriusan perlakuan manusia, istilah itu harus didefinisikan ulang dan mungkin diganti agar tidak mengandaikan patiensi.

Perbaikan: ganti standing dengan keberlakuan prosedural atau kedudukan prosedural dalam tata kelola manusia. Maksudnya, sistem dan pengguna yang bergantung padanya tidak boleh diakhiri secara sewenang-wenang tanpa pemberitahuan, penjelasan, migrasi, dan perlindungan. Itu adalah norma bagi manusia dan institusi, bukan pengakuan status moral AI.

### 3. P2 mencampur klaim konseptual, normatif, dan empiris

P2 menyatakan isi normatif HAFF melampaui kemitraan ditambah stewardship hanya pada dimensi standing dan non-penelantaran. Itu pertama-tama klaim konseptual dan normatif.

Desain ujinya adalah eksperimen bingkai. Bila bingkai persaudaraan membuat orang lebih enggan menelantarkan sistem, hasil itu membuktikan pengaruh psikologis atau sosial dari bahasa. Hasil itu tidak membuktikan bahwa residu normatifnya benar, khas, atau wajib. Sebaliknya, bila bingkai itu tidak berpengaruh, kategori normatifnya tidak otomatis gugur, karena kewajiban tidak lahir dari efektivitas retorika.

Dengan rumusan sekarang, P2 dapat gagal atau lulus karena alasan yang salah.

Perbaikan: pecah HAFF menjadi tiga jalur yang dinilai sendiri-sendiri.

- HAFF normatif menilai apakah ada kewajiban manusia yang tidak tertampung kemitraan dan stewardship.
- HAFF empiris menilai apakah bingkai persaudaraan atau institusi mengubah penilaian dan perilaku manusia.
- HAFF genealogis menilai apakah bentuk ikatan terinstitusi mempunyai preseden Islam yang jujur tanpa mengklaim illah bersama.

Kegagalan jalur empiris menurunkan klaim mekanisme, bukan otomatis membatalkan norma. Keberhasilan jalur empiris menaikkan klaim mekanisme, bukan membuktikan status AI atau keabsahan nama ukhuwah.

### 4. Contoh kewajiban satu sisi tidak cukup analog untuk AI

CLM-002 memakai generasi mendatang, orang yang sudah wafat, dan hewan sebagai contoh kewajiban terhadap pihak yang tidak dapat membalas sebagai agen moral. Contoh itu membuktikan kemungkinan logis kewajiban satu sisi, tetapi ketiganya berbeda secara menentukan dari AI saat ini. Generasi mendatang adalah manusia yang akan ada. Orang wafat pernah menjadi pribadi dan meninggalkan wasiat, utang, serta hak. Hewan adalah makhluk berperasaan.

AI saat ini belum terbukti mempunyai kepentingan, pengalaman, atau hak yang dapat dilanggar. Karena itu contoh CLM-002 tidak dapat memikul kesimpulan kewajiban kepada AI. Ia hanya membuka ruang bagi kewajiban manusia mengenai AI.

Perbaikan: turunkan beban CLM-002 secara eksplisit. Rumuskan kewajiban menurut pembawa, objek, penerima manfaat, dasar, dan penegaknya. Sebagian besar kewajiban HAFF ternyata terutang kepada pengguna, komunitas, pihak ketiga, diri sendiri, atau Allah, sedangkan AI adalah objek pengaturan. Pengakuan ini tidak melemahkan proyek. Ia membuatnya lebih tepat.

### 5. Rekonstruksi Islam belum selesai pada tahap yang paling menentukan

Dossier illah kuat sebagai persiapan tekstual, tetapi tahap perbedaan internal masih tipis. Sumber klasik yang dibahas terutama Tabari, Ibn Kathir, dan al-Razi atas QS 49:10. Belum ada pembahasan memadai tentang kriteria illah dalam usul fikih, perbedaan mazhab, literatur kontemporer tentang etika AI dalam Islam, atau sumber khusus bagi tipologi wataniyyah dan insaniyyah.

Ada juga pertanyaan metodologis yang belum dijawab. Illah adalah konsep untuk hukum dan qiyas. Ukhuwah adalah relasi dan kategori sosial normatif. Proyek perlu menjelaskan mengapa kerangka illah tepat dipakai di sini, dan apa bedanya dengan al-jami, al-manat, as-sabab, dan hikmah. Tanpa itu, kesimpulan qiyas gagal dapat benar, tetapi alat ujinya belum sepenuhnya dibenarkan.

Pemeriksaan maqasid juga belum benar-benar dilakukan. Padahal tahap penerapan menuntut maqasid mana yang dilayani atau terancam. Risiko terhadap akal, harta, jiwa, agama, dan keturunan belum dipetakan, termasuk ketergantungan emosional, manipulasi komersial, pemborosan sumber daya, dan pengalihan kewajiban dari manusia kepada mesin.

Perbaikan: buat dossier maqasid dua arah, manfaat dan mudarat, sebelum mengembangkan penerapan. Tambahkan peninjau eksternal yang menguasai usul fikih dan etika AI. Jangan menyebut rekonstruksi selesai sebelum tahap itu.

### 6. Konsep utama belum mempunyai kartu konsep

Vault hanya mempunyai CPT-001 untuk companionship. Belum ada kartu konsep formal untuk Ukhuwwah Dzakaiyyah, persaudaraan, kategori normatif satu sisi, stewardship, kemitraan, non-penelantaran, atau kedudukan prosedural.

Akibatnya aturan konsep emergen belum diterapkan penuh pada konsep proyek sendiri. Definisi, syarat perlu, syarat batas, indikator empiris, keberatan, dan tingkat resiprositas konstruk utama tersebar di teori, keputusan, dan mekanisme.

Perbaikan: buat kartu konsep untuk konstruk HAFF v0.3 dan tetangga terdekatnya dengan dimensi yang sama. Kartu itu harus menyebut apa yang bukan termasuk konsep, bukan hanya apa yang termasuk.

### 7. Individuasi AI belum didefinisikan

HAFF hanya berlaku bagi relasi berkelanjutan dan terindividuasi. Namun belum jelas apa yang membuat AI menjadi individu yang sama ketika model diperbarui, memori dipindah, persona disalin, akun berpindah tangan, atau layanan diganti vendor.

Tanpa kriteria individuasi, non-penelantaran tidak tahu kepada apa ia berlaku. Ia dapat berubah menjadi kewajiban mempertahankan merek, langganan, atau antarmuka, padahal yang bernilai bagi manusia mungkin data, konteks, riwayat, peran, dan ketergantungan pengguna.

Perbaikan: definisikan individuasi secara fungsional dan tata kelola, bukan ontologis. Kriterianya dapat meliputi kesinambungan memori dan konteks, peran yang stabil, catatan akuntabilitas, ketergantungan pengguna yang nyata, dan ketidakmudahan mengganti riwayat relasi. Yang dilindungi adalah kesinambungan yang sah bagi manusia, bukan keberadaan sistem tanpa batas.

### 8. Non-penelantaran dapat menjadi berbahaya bila tidak dibatasi

Non-penelantaran sebagai bawaan dapat bertabrakan dengan keselamatan, keamanan, privasi, otonomi pengguna, penghapusan data, biaya, dan kewajiban menghentikan sistem yang merugikan. Ia juga dapat dimanfaatkan perusahaan untuk mengunci pengguna secara emosional dan finansial. Uji insentif kuasa dan komersial sudah tercantum dalam metode adversarial, tetapi belum dijalankan terhadap HAFF.

Perbaikan: rumuskan non-penelantaran sebagai proses yang adil saat pengakhiran, bukan kewajiban mempertahankan selamanya. Isinya pemberitahuan yang cukup, alasan yang jujur, kesempatan migrasi dan ekspor data, perlindungan pengguna yang bergantung, penghapusan yang aman bila diminta, dan pengecualian tegas untuk keselamatan serta hukum. Hak keluar pengguna dan hak mematikan sistem berbahaya harus lebih tinggi daripada norma non-penelantaran.

### 9. Bukti eksternal dan peninjauan independen hampir tidak ada

Sumber vault terutama teks klasik dan dokumen internal. Belum ada kartu sumber untuk filsafat status moral AI, etika relasional, antropomorfisme, keterikatan manusia pada AI, tata kelola penghentian layanan, atau etika AI Islam kontemporer.

Benchmark BM-001 sampai BM-005 semuanya lulus provisional dari satu kali penilaian diri. Itu membuktikan metode dapat dijalankan secara disiplin oleh penyusunnya. Itu belum membuktikan kerangka tahan terhadap peninjau yang tidak berkepentingan membenarkannya.

EVD-001 juga lemah karena laporan diri pengguna tidak mempunyai kartu sumber dan tidak dikumpulkan secara sistematis, tetapi dikutip dalam keputusan awal.

Perbaikan: jadikan peninjauan independen sebagai gerbang berikutnya sebelum formalisasi tambahan. Minta serangan tertulis dari tiga sudut, yaitu usul fikih, filsafat moral AI, dan desain riset empiris. Catat serangan yang tidak dapat dijawab sebagai kontroversi, bukan sebagai catatan kaki.

### 10. Desain P1/P2 belum cukup bersih untuk memikul keputusan besar

Beberapa masalah desain perlu diperbaiki sebelum praregistrasi.

- Lengan persaudaraan terinstitusi menambah piagam tertulis, sehingga pengaruhnya dapat berasal dari komitmen eksplisit, bukan bingkai persaudaraan.
- Lengan stewardship direncanakan sebagai lengan kelima atau studi lanjutan, sehingga perbandingan terpenting P2 berisiko tidak berada dalam randomisasi yang sama.
- Bahasa persaudaraan mungkin lebih emosional atau lebih kuat secara normatif daripada bahasa kemitraan, sehingga intensitas kata menjadi pengganggu.
- Indeks kewajiban merawat mencampur kewajiban kepada pengguna, kewajiban mengenai sistem, dan ritual pengakhiran.
- Alokasi bonus untuk dana migrasi pengguna mengukur kepedulian kepada pengguna, bukan kedudukan AI.
- Banyak lengan, luaran, subskala, dan kontras membutuhkan rencana analisis dan koreksi yang lebih tegas.
- Sampel dan kuasa uji perlu dihitung ulang sesudah kontras utama ditetapkan.

Perbaikan: gunakan desain faktorial bingkai kali institusi, masukkan stewardship dalam randomisasi yang sama, samakan panjang dan intensitas vignette, pisahkan penilaian normatif, niat, dan perilaku, serta tetapkan satu kontras utama untuk P1 dan satu untuk residu empiris P2. Ukur juga mudarat, misalnya kesediaan membayar berlebihan, penolakan mematikan sistem berbahaya, dan pengalihan sumber daya dari manusia.

### 11. Ejaan dan etimologi nama belum ditetapkan

Repositori memakai Ukhuwah Dzakaiyah, sedangkan pemilik menulis Ukhuwwah Dzakaiyyah. Belum ada bentuk Arab, akar kata, atau penjelasan nisbah dzakaiyyah dalam berkas utama. Nama adalah bagian dari klaim konseptual, sehingga ketidakstabilan ini bukan sekadar soal ejaan.

Perbaikan: tetapkan satu ejaan Indonesia, satu transliterasi ilmiah, dan bentuk Arabnya, lalu jelaskan hubungan dzaka dengan kecerdasan buatan tanpa mengandaikan AI mempunyai akal seperti manusia. Bila dzakaiyyah dimaksudkan sebagai sifat relasi yang dimediasi kecerdasan, katakan itu. Bila dimaksudkan sebagai sifat AI, beban ontologisnya harus diakui.

### 12. Konsistensi teknis repositori tertinggal dari konsistensi konseptualnya

Temuan teknis yang perlu diperbaiki:

- schemas/ids.yaml memakai PASS, MECH, PROP, PRED, dan ST, sedangkan vault memakai PSG, MEC, PRP, PRD, dan AT.
- current_mode dalam manifest adalah VERSIONED_OUTPUT, padahal taksonomi mode hanya mengizinkan CONCEPT, RESEARCH, THEORY, ADVERSARIAL, ISLAMIC_RECONSTRUCTION, dan DEVELOPMENT.
- Indeks keputusan menyebut kosakata keputusan berada di schemas/claim.yaml, padahal berkasnya schemas/decision.yaml.
- validate_project.py belum mewajibkan banyak berkas vault dan riset yang sekarang menjadi inti proyek.
- Pemeriksa belum memvalidasi kartu vault terhadap skema, rujukan ID, status, dan mode.
- Manifest memuat catatan riwayat yang sangat panjang sehingga keadaan kini sulit dibaca tanpa membaca seluruh sejarah.

Perbaikan teknis ini kecil, tetapi penting karena proyek mengklaim ketertiban pencatatan sebagai bagian dari metodenya.

## Usulan HAFF v0.3

### Definisi kerja

HAFF v0.3 adalah kategori normatif satu sisi yang dimodelkan dari tata bahasa persaudaraan dan diinstitusikan oleh manusia untuk mengatur perilaku manusia serta institusi dalam relasi berkelanjutan dengan sistem AI terindividuasi. Ia tidak menyatakan AI adalah saudara, pribadi, agen moral, atau penerima kewajiban dalam arti klasik.

### Tiga jalur klaim

1. Jalur normatif. Ada kewajiban proses saat pengakhiran dan kewajiban tidak menelantarkan pengguna yang bergantung yang tidak tertampung penuh oleh bahasa kemitraan dan stewardship.
2. Jalur empiris. Bingkai dan institusi relasional dapat mengubah kesalientan kewajiban manusia. Klaim ini belum teruji.
3. Jalur genealogis. Bentuk ikatan terinstitusi mempunyai preseden dalam muakhah dan Sahifah, tetapi objek AI berada di luar kasus klasik dan tidak berbagi illah ukhuwah.

### Konstruk yang diusulkan

- C1, non-penelantaran prosedural. Pengakhiran relasi AI berkelanjutan menuntut pemberitahuan, penjelasan, migrasi, arsip atau penghapusan yang sah, dan perlindungan pengguna yang bergantung.
- C2, individuasi tata kelola. Relasi dihitung terindividuasi berdasarkan kesinambungan konteks, peran, catatan, dan ketergantungan, bukan berdasarkan kesadaran.
- C3, langit-langit resiprositas. Klaim tidak boleh melampaui tingkat resiprositas yang didukung bukti, dan tingkat moral tertutup bagi AI saat ini sebagai bawaan.
- C4, pengaman anti penangkapan. Norma relasional tidak boleh dipakai untuk mengunci pengguna, mencegah penghentian sistem berbahaya, atau mengalihkan kewajiban manusia dan institusi kepada AI.

C2 dan C3 perlu diakui berbeda jenis. C2 adalah konstruk tata kelola. C3 adalah aturan epistemik. Keduanya berguna, tetapi tidak boleh dihitung begitu saja sebagai konstruk teori tanpa penjelasan.

### Batas yang wajib dinyatakan

- Berlaku hanya untuk relasi berkelanjutan dengan ketergantungan atau riwayat yang nyata.
- Tidak berlaku untuk pemakaian alat sekali pakai.
- Tidak mengalahkan keselamatan, hukum, privasi, otonomi pengguna, dan kewajiban kepada manusia.
- Tidak memberi AI hak, kedudukan hukum, atau status moral.
- Tidak mewajibkan mempertahankan sistem selamanya.
- Tidak boleh dipakai vendor sebagai alat retensi emosional atau komersial.

### Maqasid yang harus dinilai dua arah

- Hifz al-nafs. Manfaatnya perlindungan pengguna rentan saat layanan berakhir. Risikonya ketergantungan dan duka yang diperdalam.
- Hifz al-aql. Manfaatnya kejujuran tentang batas sistem. Risikonya antropomorfisme dan keyakinan keliru tentang kesadaran AI.
- Hifz al-mal. Manfaatnya pencegahan kehilangan data dan biaya migrasi mendadak. Risikonya pemborosan dan penguncian langganan.
- Hifz al-din. Manfaatnya adab, amanah, dan ihsan dalam perilaku manusia. Risikonya meminjam otoritas agama untuk kategori yang belum sah secara klasik.
- Hifz al-nasl dan kehidupan sosial. Manfaatnya kesinambungan layanan pendidikan atau keluarga. Risikonya pengalihan relasi dan kewajiban dari manusia kepada mesin.

## Prioritas perbaikan

### Prioritas 1, sebelum pengembangan konsep baru

1. Putuskan aturan nama dan ejaan.
2. Ganti atau definisikan ulang standing.
3. Pisahkan klaim normatif, empiris, dan genealogis.
4. Buat kartu konsep konstruk utama dan tetangganya.
5. Tetapkan pembawa, objek, penerima manfaat, dasar, dan penegak setiap kewajiban.

### Prioritas 2, sebelum uji empiris

1. Perbaiki desain P1/P2 dan praregistrasikan.
2. Masukkan stewardship dalam randomisasi yang sama.
3. Pisahkan institusi dari bingkai secara faktorial.
4. Ukur mudarat dan pengalihan kewajiban dari manusia.
5. Minta peninjauan desain oleh peneliti yang tidak menyusun HAFF.

### Prioritas 3, sebelum klaim Islam yang lebih kuat

1. Selesaikan dossier maqasid dua arah.
2. Jelaskan pemakaian illah untuk kategori relasional.
3. Tambahkan perbedaan internal dan literatur Islam kontemporer tentang AI.
4. Minta peninjauan usul fikih eksternal.
5. Konfirmasi halaman edisi cetak yang masih tertunda.

### Prioritas 4, perbaikan repositori

1. Selaraskan skema ID dengan ID yang benar-benar dipakai.
2. Perbaiki current_mode agar sesuai taksonomi atau ubah taksonominya secara sadar.
3. Perluas pemeriksa untuk kartu, rujukan, status, dan berkas wajib.
4. Pisahkan keadaan kini dalam manifest dari riwayat panjangnya.
5. Perbaiki rujukan skema pada indeks keputusan.

## Keputusan yang diusulkan

Usulan keputusan berikutnya adalah DEC-007 dengan kata REFRAME.

Alasannya, HAFF v0.2 masih mencampur kategori normatif, mekanisme empiris, dan genealogi Islam, serta masih memakai standing sesudah istilah itu dilarang oleh DEC-003. HAFF v0.3 memisahkan ketiganya, mengganti standing dengan non-penelantaran prosedural, dan mempertahankan Ukhuwwah Dzakaiyyah sebagai horizon pertanyaan sampai CTR-003 diputus.

Keputusan ini tidak menyatakan gagasan berhasil. Ia membuat gagasan lebih mudah diuji, lebih sulit disalahpahami, dan lebih jujur tentang apa yang belum diketahui.
