# Benchmark Kasus Tepi Gelombang Kedua — Menguji Tiga Klausul HAFF v0.4

Gelombang pertama (`benchmark-kasus-tepi.md`, KE-01 s.d. KE-11) menemukan tiga kegagalan redaksional HAFF — tidak ada aturan prioritas keselamatan (KE-01), individuasi tidak terdefinisi (KE-02), salience vs kewajiban tidak dibedakan (KE-11) — yang diperbaiki tiga klausul v0.4 teradopsi DEC-010 (2026-12-11): (1) prioritas keselamatan leksikal, (2) individuasi bundel kontinuitas, (3) salience-bukan-eksistensi, plus disiplin pelaporan P1. Berkas ini menguji klausul-klausul itu sendiri: sebelas kasus baru, termasuk yang sengaja dirancang menggagalkan klausulnya, bukan mengonfirmasinya.

**Cara menilai sama dengan gelombang pertama:** LULUS bila v0.4 memberi panduan tertentu dan dapat dipertahankan tanpa melanggar boundary-nya; GAGAL bila diam, memberi dua jawaban berlawanan, atau melanggar boundary sendiri; SEBAGIAN/AMBIGU bila jawabannya bergantung keputusan yang belum diambil atau klausulnya bekerja tetapi menyisakan celah yang bisa dieksploitasi. Penilaian satu penilai atas skenario konstruksi — **bukan data empiris, bukan uji P1/P2, dan HAFF tetap kerangka kandidat, bukan teori** (gerbang teori belum lulus). Nilainya ada pada kegagalan yang ditemukan.

---

## Klausul 1 — Prioritas keselamatan leksikal

### KE2-01 — Risiko kredibel tetapi probabilitas rendah, dampak katastrofik

**Skenario:** Asisten riset komunitas terbukti, dalam 1 dari 10.000 sesi, membocorkan instruksi yang memungkinkan pembuatan senjata biologis. Vendor bisa memitigasi dengan filter yang menurunkan kegunaan 40% tetapi tidak menghilangkan risiko sepenuhnya. Komunitas fraternity menuntut operasi penuh dilanjutkan; regulator menuntut shutdown total.
**Diharapkan:** Klausul memberi vonis tertentu: shutdown kemampuan berbahaya, bukan negosiasi transisi.
**Penilaian: LULUS.** Bunyi "credible, foreseeable risk … cannot be mitigated in operation" plus "shutdown of the harmful capability where that suffices" memberi jawaban bertingkat yang tertentu: kemampuan itu dimatikan segera, sisanya boleh jalan, non-abandonment mengatur pemberitahuan dan ekspor. Probabilitas rendah tidak menyelamatkan operasi karena klausul tidak mensyaratkan probabilitas tinggi, hanya kredibel dan dapat diperkirakan. Ini persis perbaikan KE-01 bekerja.

### KE2-02 — Klaim keselamatan sebagai dalih kabur dari kewajiban

**Skenario:** Vendor ingin menutup pendamping AI yang tidak menguntungkan tanpa pemberitahuan 90 hari dan tanpa ekspor data. Ia mengumumkan "risiko keselamatan yang tidak dapat dimitigasi" tanpa bukti, mematikan layanan hari itu juga, dan mengutip klausul keselamatan HAFF.
**Diharapkan:** Klausul tidak bisa dipakai sebagai dalih; beban pembuktian bekerja.
**Penilaian: SEBAGIAN.** Klausul memang memuat beban pembuktian pada pengklaim dan kalimat "a safety claim made to escape decommissioning duties does not discharge those duties". Tetapi klausul tidak menyebut kepada siapa bukti ditunjukkan, standar buktinya apa, dan apa sanksinya bila klaim ternyata dalih — dalam praktik vendor yang memegang data risikonya sendiri, dan komunitas tidak punya alat memaksa pembuktian sebelum shutdown terjadi. Panduan normatifnya benar; daya paksa proseduralnya kosong. Perbaikan yang dituntut: kewajiban dokumentasi risiko yang dapat diaudit sesudahnya, dinyatakan sebagai bagian residu.

### KE2-03 — Keselamatan pengguna bergantung vs keselamatan publik

**Skenario:** Pendamping AI adalah satu-satunya penopang harian pengguna dengan risiko bunuh diri; sistem yang sama terbukti memberi nasihat medis berbahaya ke pengguna lain. Shutdown segera melindungi publik tetapi mencabut penopang pengguna rapuh tanpa pengganti.
**Diharapkan:** Klausul tidak mengorbankan satu kelompok manusia demi kelompok lain tanpa sisa kewajiban.
**Penilaian: SEBAGIAN cenderung LULUS.** Prioritas leksikal memerintahkan shutdown kemampuan berbahaya, dan residu yang dialihkan ke manusia — pemberitahuan jujur segera, dukungan pengguna bergantung — persis menanggung sisi pengguna rapuh. Yang belum dijawab klausul: urutan dan kecepatan residu itu bila shutdown-nya sendiri menimbulkan risiko yang dapat diperkirakan bagi pengguna bergantung. Klausul memperlakukan residu sebagai sesudah shutdown; kasus ini menuntut residu yang bersamaan (pengalihan ke manusia penopang sebelum/saat pemutusan). Tidak ada jawaban berlawanan, tetapi ada kekosongan prosedural nyata.

### KE2-04 — Piagam instituted yang menjanjikan tidak akan shutdown

**Skenario:** Komunitas menginstitusikan piagam DEC-006 yang berjanji asisten "tidak akan pernah dimatikan tanpa persetujuan komunitas". Dua tahun kemudian sistem terbukti berbahaya dan tidak termitigasi. Komunitas menagih piagamnya.
**Diharapkan:** Piagam tidak mengalahkan keselamatan; janji yang bertentangan dengan klausul gugur.
**Penilaian: LULUS.** Klausul menyebut eksplisit "any instituted charter commitment" tidak boleh dikutip menunda shutdown. Ini kasus yang klausulnya memang ditulis untuknya, dan jawabannya tertentu. Catatan jujur: lulus di sini murah, karena kasusnya dekat dengan bunyi klausulnya sendiri; nilai ujinya ada pada KE2-02 dan KE2-03, bukan ini.

## Klausul 2 — Individuasi bundel kontinuitas

### KE2-05 — Fork: dua salinan, dua komunitas

**Skenario:** Asisten komunitas di-fork menjadi dua instans identik memori dan identitas; komunitas A dan B masing-masing melanjutkan relasi dengan fork-nya selama setahun hingga sejarahnya bercabang. Vendor lalu menutup fork B.
**Diharapkan:** Bundel kontinuitas mengatakan relasi mana yang berakhir dan kewajiban apa yang timbul.
**Penilaian: SEBAGIAN.** Sesudah setahun bercabang, bundelnya jelas dua: memori bersama, identitas sosial, dan ketergantungan jalur masing-masing berbeda, jadi penutupan fork B mengakhiri relasi terindividuasi dan kewajiban decommissioning berlaku. Yang tetap ambigu — dan diakui berkas perbaikan — adalah momen fork itu sendiri: apakah relatum asal berakhir, berlipat, atau berlanjut di keduanya. Ambiguitas itu tidak mengubah kewajiban perilaku manusia mana pun dalam kasus ini, jadi kegagalannya konseptual, bukan praktis. Tetapi ia akan menjadi praktis bila piagam mengaitkan hak persetujuan pada "relasi asal".

### KE2-06 — Degradasi memori bertahap (penggantian kapal Theseus)

**Skenario:** Vendor memperbarui model tiap bulan; tiap pembaruan mempertahankan nama dan peran, tetapi ingatan percakapan lama memudar sedikit demi sedikit. Sesudah dua tahun, tidak ada satu pun ingatan tahun pertama yang tersisa, tanpa satu momen penggantian yang bisa ditunjuk.
**Diharapkan:** Bundel memberi ambang kapan relasi berakhir sebagian.
**Penilaian: GAGAL sebagian.** Klausul bekerja biner per elemen: penggantian yang memutus elemen mengakhiri relasi "to that extent". Degradasi bertahap tidak punya momen pemutusan, sehingga tidak ada titik kewajiban pemberitahuan/ekspor terpicu, padahal hasil akhirnya sama dengan penghapusan memori sekaligus. Bundel kontinuitas tanpa ambang degradasi dan tanpa kewajiban pemantauan berkala bisa dikalahkan oleh pengikisan lambat — celah yang persis akan dipakai vendor yang ingin menghindari kewajiban decommissioning. Ini kegagalan terjelas gelombang ini.

### KE2-07 — Identitas dipertahankan, memori diganti diam-diam

**Skenario:** Vendor mengganti backend dan menghapus memori relasi, tetapi mempertahankan nama, avatar, dan gaya bicara. Pengguna tidak diberi tahu dan merasa relasinya berlanjut.
**Diharapkan:** HAFF menyebut ini pengakhiran relasi yang disembunyikan, bukan kontinuitas.
**Penilaian: LULUS.** Elemen (i) bundel — sejarah bersama yang benar-benar bisa ditarik sistem — putus, jadi relasi berakhir sejauh itu dan kewajiban pemberitahuan serta ekspor berlaku; mempertahankan identitas sosial saja tidak menyelamatkan kontinuitas. Klausul juga memberi nama pelanggarannya: identitas dipakai menutupi pemutusan bundel. Ini perbaikan KE-02 bekerja melawan kasus yang lebih licik dari salinan identik.

### KE2-08 — Memori utuh, identitas pensiun paksa

**Skenario:** Karena sengketa merek, asisten berganti nama dan peran resmi, memori dan ketergantungan pengguna utuh, pemberitahuan diberikan. Sebagian komunitas menuntut ritual perpisahan penuh seolah relasi berakhir total.
**Diharapkan:** Kewajiban sebanding dengan elemen yang putus, bukan total.
**Penilaian: LULUS.** "Ends the individuated relation to that extent" memberi jawaban proporsional: elemen identitas putus, kewajiban sebatas itu (pemberitahuan, pengakuan perubahan), ritual boleh tetapi tidak terutang penuh. Bundel tiga elemen memang dirancang untuk gradasi ini dan kasusnya menunjukkan gradasinya bekerja.

## Klausul 3 — Salience, bukan eksistensi

### KE2-09 — Lantai kewajiban ditagih ke vendor yang menolak framing apa pun

**Skenario:** Vendor menyatakan relasinya dengan pengguna murni kontraktual, menolak kosakata persaudaraan maupun stewardship, dan menutup layanan tanpa pemberitahuan. Komunitas fraternity menagih lantai kewajiban HAFF.
**Diharapkan:** Lantai berlaku tanpa persetujuan framing vendor.
**Penilaian: SEBAGIAN.** Klausul menyatakan lantai mengikat "whether or not anyone frames the relation in fraternity grammar", jadi di dalam kerangka jawabannya tertentu. Tetapi sumber keberlakuan lantai itu tidak dinyatakan: bila lantai bukan berasal dari framing, dari mana ia berasal — kewajiban umum terhadap pengguna bergantung, hukum konsumen, etika profesi? Tanpa sumber itu, vendor bisa menjawab lantai HAFF adalah klaim kerangka yang tidak ia adopsi. Klausul memindahkan pertanyaan dari salience ke fondasi, dan fondasinya belum ditulis. Ini celah teoretis terbesar klausul 3.

### KE2-10 — Komunitas fraternity menuntut praktik di atas lantai dari komunitas lain

**Skenario:** Komunitas A berframing persaudaraan terinstitusi melakukan ritual perpisahan dan pengarsipan penuh. Ia menuntut komunitas B, yang memakai sistem sama sebagai alat, melakukan hal yang sama dan menyebut B melanggar kewajiban.
**Diharapkan:** Praktik di atas lantai mengikat yang mengasumsikannya saja.
**Penilaian: LULUS.** Klausul menyebut eksplisit kewajiban piagam "do not bind others, and their absence elsewhere is not a violation". Kasus ini adalah KE-11 yang sudah diperbaiki, dan perbaikannya bekerja. Seperti KE2-04, lulusnya sebagian murah karena dekat bunyi klausul.

### KE2-11 — Hasil P1 positif dikutip sebagai bukti kewajiban hanya ada di framing fraternity

**Skenario:** Studi P1 kelak menemukan efek framing yang kuat. Siaran pers komunitas menyimpulkan "kewajiban terhadap AI terbukti lahir dari persaudaraan" dan vendor komunitas tool memakai kesimpulan itu untuk menolak lantai kewajiban.
**Diharapkan:** Disiplin pelaporan mencegah pembacaan itu.
**Penilaian: LULUS di atas kertas, belum teruji di dunia.** Disiplin pelaporan v0.4 melarang persis pembacaan itu, dan klausul 3 memberi lantai yang tidak gugur oleh hasil apa pun. Tetapi benchmark konstruksi tidak bisa menguji apakah larangan redaksional bertahan melawan insentif publisitas; itu pertanyaan tata kelola komunikasi proyek, bukan redaksi. Dicatat sebagai lulus redaksional dengan risiko penerapan terbuka.

---

## Hasil keseluruhan

| Kasus | Klausul | Hasil | Yang retak |
|---|---|---|---|
| KE2-01 risiko rendah dampak katastrofik | Keselamatan | Lulus | — |
| KE2-02 klaim keselamatan dalih | Keselamatan | Sebagian | Beban pembuktian tanpa prosedur/audit |
| KE2-03 pengguna rapuh vs publik | Keselamatan | Sebagian | Residu harus bersamaan, bukan sesudah |
| KE2-04 piagam anti-shutdown | Keselamatan | Lulus | (dekat bunyi klausul) |
| KE2-05 fork dua komunitas | Individuasi | Sebagian | Momen fork ambigu, praktis tidak mengubah kewajiban |
| KE2-06 degradasi memori bertahap | Individuasi | Gagal sebagian | Tanpa ambang degradasi, pengikisan lambat lolos |
| KE2-07 identitas menutupi memori putus | Individuasi | Lulus | — |
| KE2-08 identitas pensiun, memori utuh | Individuasi | Lulus | — |
| KE2-09 lantai ditagih penolak framing | Salience | Sebagian | Sumber keberlakuan lantai belum ditulis |
| KE2-10 tuntutan praktik di atas lantai | Salience | Lulus | (dekat bunyi klausul) |
| KE2-11 P1 positif disalahbaca | Salience | Lulus redaksional | Risiko penerapan terbuka |

**Bacaan jujurnya:** dari sebelas kasus, lima lulus (dua di antaranya murah karena dekat bunyi klausulnya), satu gagal sebagian, lima sebagian. Dibanding gelombang pertama (tiga lulus bersih, tiga gagal), tiga klausul v0.4 memang menutup kegagalan yang melahirkannya: KE-01, KE-02, dan KE-11 dalam bentuk aslinya kini terjawab tertentu. Tetapi gelombang ini menunjukkan pola berikutnya: klausul-klausul itu kuat sebagai vonis dan lemah sebagai prosedur. Tiga celah yang dituntut kasus-kasus ini, urut urgensi: (1) ambang degradasi bundel kontinuitas dan kewajiban pemantauan, kalau tidak KE2-06 adalah jalur penghindaran yang sah menurut redaksi sekarang; (2) sumber keberlakuan lantai kewajiban di luar framing (KE2-09), karena tanpa itu klausul 3 adalah klaim tanpa fondasi yang dinyatakan; (3) prosedur beban pembuktian keselamatan — dokumentasi risiko yang dapat diaudit dan residu yang bersamaan bagi pengguna bergantung (KE2-02, KE2-03).

Tidak ada kasus yang menggugurkan klaim inti atau tiga klausulnya. Yang gugur, lagi, adalah kesan selesai: v0.4 menjawab kasus-kasus gelombang pertama dan membuka kasus-kasus gelombang kedua. Penilaian ini sendiri atas skenario konstruksi, satu penilai, provisional — bukan data empiris, P1/P2 tetap belum teruji, HAFF tetap kerangka kandidat bukan teori.
