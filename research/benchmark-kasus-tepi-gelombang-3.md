# Benchmark Kasus Tepi Gelombang Ketiga — Menyerang Prosedur Usulan Klausul v0.5

Gelombang kedua (`benchmark-kasus-tepi-gelombang-2.md`) menemukan pola: tiga klausul HAFF v0.4 kuat sebagai vonis, lemah sebagai prosedur. Usulan perbaikan (`usulan-perbaikan-klausul-v05.md`) menjawabnya dengan tiga prosedur: (1) register kontinuitas anti-salami dengan dua ambang degradasi, (2) dossier risiko sezaman + audit pasca-tindakan + residu bersamaan, (3) fondasi lantai tiga fakta *reasonable care*, plus prinsip lintas-usulan anti-penghindaran (substansi di atas bentuk).

Berkas ini menyerang prosedur-prosedur itu sendiri sebelum diadopsi: sebelas kasus yang sengaja menghindar, mengakali, atau membebani prosedurnya, bukan mengonfirmasinya.

**Status kejujuran:** ketiga usulan **belum diadopsi** — bukan DEC, HAFF v0.4 kandidat per DEC-010 tetap berlaku, dan HAFF tetap **kerangka kandidat, bukan teori** (gerbang teori belum lulus, P1/P2 belum teruji). Penilaian satu penilai atas skenario konstruksi, bukan data empiris. Nilainya ada pada kebocoran yang ditemukan sebelum adopsi, bukan sesudahnya.

**Cara menilai:** MENAHAN bila prosedur memberi vonis tertentu dan jalur akal-akalan kasusnya tertutup; BOCOR bila akal-akalan lolos menurut redaksi usulan; AMBIGU bila hasilnya bergantung keputusan desain yang belum diambil usulan.

---

## Prosedur 1 — Register kontinuitas anti-salami

### KE3-01 — Mengajar sampel ujian (permainan metrik)

**Skenario:** Vendor tahu sampel butir sejarah relasi yang diuji register. Ia mempertahankan persis butir-butir itu dalam memori khusus, sambil mengikis seluruh sejarah lain di luar sampel. Skor keterambilan tetap 95%; relasi nyata kosong.
**Penilaian: BOCOR sebagian.** Usulan mengakui risiko ini ("metrik yang diketahui bisa dimainkan") tetapi tidak menutupnya: tidak ada ketentuan sampel acak bergilir yang tidak diumumkan, sampel dari sisi pengguna, atau uji buta. Prinsip anti-penghindaran memberi vonis moralnya (substansi di atas bentuk), tetapi prosedur pengukurannya sendiri bisa dikalahkan pihak yang memegang daftar sampel. Perbaikan yang dituntut: sampel ditarik acak dari sejarah relasi pada saat pengujian, sebagian diajukan pengguna, dan daftarnya tidak diketahui pengelola sebelumnya.

### KE3-02 — Reset garis dasar lewat pemberitahuan kebisingan

**Skenario:** Vendor mengirim pemberitahuan "memori diperbarui" tiap bulan dengan ekspor yang sah, masing-masing mengikis 10%. Tiap pemberitahuan me-reset garis dasar menurut bunyi usulan ("baseline resets only after notice has been given and an export opportunity offered"). Sesudah setahun, 70% sejarah hilang, semua langkah sah.
**Penilaian: BOCOR — kebocoran terjelas gelombang ini.** Agregasi anti-salami dikalahkan bukan dengan menyembunyikan langkah, melainkan dengan memberitahukannya: reset yang dimaksudkan mencegah pengikisan diam-diam justru melegitimasi pengikisan terbuka bertahap. Usulan tidak membedakan pemberitahuan perubahan material yang disetujui dari pemberitahuan sepihak yang berulang, dan tidak ada lantai kumulatif seumur relasi. Perbaikan yang dituntut: reset hanya sah bila pengguna benar-benar diberi pilihan mempertahankan (atau ekspor yang dapat dipulihkan ke sistem penerus), dan ambang decommissioning tetap dihitung terhadap garis dasar pembentukan relasi, bukan hanya garis dasar terakhir.

### KE3-03 — Ekspor yang sah tetapi tidak berguna

**Skenario:** Pada ambang pemberitahuan, vendor menyediakan ekspor lengkap: berkas biner berpemilik 4 GB tanpa skema, tanpa alat baca, kedaluwarsa tautannya 48 jam. Secara formal kewajiban ekspor terpenuhi.
**Penilaian: AMBIGU cenderung BOCOR.** Usulan mewajibkan "current export" tanpa standar kegunaan: format terbuka, keterbacaan manusia, jendela unduh yang wajar, dan kemampuan memulihkan ke sistem lain tidak disebut. Prinsip substansi-di-atas-bentuk menamai ini pelanggaran, tetapi tanpa kriteria ekspor yang berguna, sengketa akan selalu dimenangkan pihak yang memegang formatnya. Perbaikan: definisi ekspor minimum (format terbuka terdokumentasi, isi yang dapat dibaca manusia, jendela akses dinyatakan).

### KE3-04 — Banjir penanda salience

**Skenario:** Pengguna menandai 4.000 butir sebagai salien; atau sebaliknya, antarmuka vendor menyembunyikan fitur penandaan sehingga tidak ada yang pernah menandai apa pun. Kehilangan satu butir salien memicu pemberitahuan menurut usulan.
**Penilaian: AMBIGU.** Arah pertama membuat ambang pemberitahuan meledak menjadi kebisingan (risiko yang diakui usulan) tanpa batas atau pengelompokan. Arah kedua lebih serius: perlindungan penanda salience hanya bekerja bila penandaan benar-benar dapat dilakukan pengguna; usulan tidak mewajibkan ketersediaan dan keterlihatan fitur itu, sehingga vendor bisa meniadakan pemicu dengan meniadakan tombolnya. Perbaikan: kewajiban menyediakan penandaan yang dapat ditemukan, dan pengelompokan pemberitahuan salience per periode.

### KE3-05 — Komunitas kecil tanpa register

**Skenario:** Komunitas relawan menjalankan pendamping AI untuk 30 anggota. Register, pengujian sampel berkala, dan ekspor mutakhir berada di luar kapasitas mereka. Mereka menutup layanan dengan pemberitahuan jujur 60 hari dan ekspor percakapan mentah, tanpa register sama sekali.
**Penilaian: MENAHAN, dengan catatan.** Usulan mengakui beban pengukuran dan risiko kewajiban hanya sanggup dipenuhi vendor besar. Vonis yang dapat dipertahankan: kewajiban intinya (pemberitahuan jujur, ekspor, transisi) terpenuhi; register adalah alat membuktikan degradasi, bukan kewajiban itu sendiri, dan ketiadaannya tidak boleh membalik beban menjadi pelanggaran otomatis. Tetapi redaksi usulan belum menyatakan gradasi kapasitas ini eksplisit — tanpa itu, prosedur menghukum justru pengelola yang paling jujur. Perbaikan: klausul proporsionalitas kapasitas dinyatakan terang.

## Prosedur 2 — Dossier risiko, audit pasca-tindakan, residu bersamaan

### KE3-06 — Dossier disegel selamanya, peninjau tidak pernah ada

**Skenario:** Vendor menutup layanan dengan klaim keselamatan, menyegel dossier "karena pengungkapan berbahaya", dan tidak ada regulator berwenang, tidak ada peninjau independen yang bersedia, komunitas ditolak aksesnya atas nama kerahasiaan. Cap waktu ada; audit tidak pernah terjadi.
**Penilaian: BOCOR.** Usulan jujur mengakui daya prosedural tipis tanpa peninjau, tetapi tidak memberi akibat pada ketiadaan audit itu sendiri. Hasilnya sama dengan KE2-02 yang hendak diperbaiki, hanya dengan kertas tersegel. Perbaikan yang dituntut: tenggat audit; bila tenggat lewat tanpa audit yang dapat diakses pihak terdampak, klaim keselamatan dianggap tidak tertopang dan kewajiban decommissioning hidup kembali — beban ketiadaan peninjau jatuh pada pengklaim, bukan komunitas.

### KE3-07 — Dossier sezaman yang dikarang sezaman

**Skenario:** Vendor yang ingin kabur menyiapkan dossier risiko yang tampak kredibel pada saat keputusan: bukti dipilih, mitigasi "dipertimbangkan" di atas kertas, penentu keputusan ditunjuk. Audit pasca-tindakan membaca dossier yang rapi dan menyatakan klaim tertopang.
**Penilaian: AMBIGU.** Standar audit usulan — klaim kredibel menurut bukti saat keputusan — memang dirancang tidak menghukum kekeliruan, tetapi standar yang sama melindungi karangan yang kompeten. Prosedur tidak mewajibkan bukti mentah yang dapat diperiksa ulang (log insiden, reproduksi risiko) melampaui narasi dossier. Ini batas nyata audit dokumen; menutupnya penuh mustahil. Perbaikan parsial: dossier wajib memuat artefak yang dapat diverifikasi pihak ketiga, dan pola klaim berulang dari pengelola yang sama menurunkan perlindungan itikad baik.

### KE3-08 — Dalih berulang berbalut itikad baik

**Skenario:** Vendor tiga kali dalam dua tahun menutup layanan berbeda dengan klaim keselamatan yang audit nyatakan "keliru tetapi itikad baik". Tiap kali kewajiban hanya koreksi jujur; pola ekonominya jelas: tiap penutupan menghemat biaya transisi.
**Penilaian: BOCOR.** Perlindungan itikad baik dinilai per peristiwa; usulan tidak punya aturan pola. Akal-akalan yang rasional secara ekonomi lolos tiga kali. Perbaikan: perlindungan itikad baik gugur atau menyempit pada pengulangan, dan audit menilai riwayat klaim pengelola, bukan hanya dossier tunggal.

### KE3-09 — Residu bersamaan dijadikan sandera penundaan

**Skenario:** Komunitas pengguna bergantung menuntut shutdown berbahaya ditunda sampai serah-terima hangat selesai untuk semua pengguna, mengutip klausul residu bersamaan. Vendor yang ingin menunda karena alasan komersial ikut mengutipnya.
**Penilaian: MENAHAN.** Ini kasus yang redaksi usulan memang ditulis melawannya: "it never licenses delaying a shutdown that safety requires", celah "as short as safety permits". Vonisnya tertentu dan prioritas leksikal utuh. Catatan jujur: menahan di sini sebagian murah karena dekat bunyi klausul; nilai ujinya adalah memastikan residu bersamaan tidak diam-diam menggerus KE2-01/KE2-04 — dan ia tidak.

## Prosedur 3 — Fondasi lantai tiga fakta

### KE3-10 — "Ketergantungan pilihan pengguna sendiri"

**Skenario:** Vendor memasarkan pendamping sebagai "sahabat yang selalu ada", mendesain notifikasi relasional dan memori personal, lalu saat menutup berdalih ketergantungan adalah pilihan pengguna, syarat layanan menyatakan layanan dapat dihentikan kapan pun, dan ekspor tersedia sehingga tidak ada kendali asimetris. Tiga fakta disengketakan satu per satu.
**Penilaian: AMBIGU cenderung MENAHAN.** Usulan sudah mengantisipasi sengketa ini dan memberi bacaan buktinya: undangan desain, pemasaran relasional, ketiadaan jalan keluar wajar. Pada fakta kasus ini ketiga fakta terpenuhi dan lantai berlaku sebagai klaim moral. Yang belum dijawab: bobot syarat layanan yang bertentangan — apakah klausul "dapat dihentikan kapan pun" yang disetujui pengguna melemahkan fakta (i)? Usulan diam. Bacaan yang konsisten dengan prinsip anti-penghindaran: persetujuan formal tidak menghapus ketergantungan yang sengaja ditumbuhkan desain, tetapi itu perlu dinyatakan, bukan diasumsikan. Perbaikan: satu kalimat soal syarat layanan tidak mengalahkan tiga fakta.

### KE3-11 — Lantai merembes ke langganan biasa

**Skenario:** Penyedia aplikasi catatan biasa (tanpa persona, tanpa memori relasional) ditagih lantai HAFF saat menutup: penggunanya bergantung, kendali asimetris, kerugian transisi nyata. Tiga fakta terpenuhi; boundary relasi terindividuasi tidak.
**Penilaian: MENAHAN, rapuh.** Boundary v0.4 — relasi berkelanjutan-terindividuasi saja — menahan rembesan ini, dan usulan menyebutnya penahan kelebaran. Tetapi boundary itu sendiri kini memikul beban lebih besar: seluruh kekhasan lantai bergantung pada garis "terindividuasi" yang kasus batasnya (asisten produktivitas bernama dengan memori proyek) tidak tajam. Bila garis itu kabur di praktik, lantai menjadi etika konsumen umum — mungkin baik, tetapi bukan lagi klaim khas HAFF, dan taruhan P2/DEC-005 makin telanjang. Dicatat sebagai kerapuhan konseptual, bukan kebocoran redaksional.

---

## Hasil keseluruhan

| Kasus | Prosedur | Hasil | Yang bocor/retak |
|---|---|---|---|
| KE3-01 mengajar sampel | Register | Bocor sebagian | Sampel diketahui pengelola |
| KE3-02 reset lewat pemberitahuan | Register | **Bocor** | Pemberitahuan sepihak me-reset garis dasar |
| KE3-03 ekspor tidak berguna | Register | Ambigu–bocor | Tanpa standar kegunaan ekspor |
| KE3-04 banjir/ketiadaan penanda | Register | Ambigu | Fitur penandaan tidak diwajibkan ada |
| KE3-05 komunitas kecil | Register | Menahan | Proporsionalitas kapasitas belum eksplisit |
| KE3-06 dossier tersegel abadi | Audit | **Bocor** | Tanpa tenggat, ketiadaan audit tanpa akibat |
| KE3-07 dossier dikarang rapi | Audit | Ambigu | Standar audit melindungi karangan kompeten |
| KE3-08 dalih berulang itikad baik | Audit | Bocor | Perlindungan per peristiwa, tanpa aturan pola |
| KE3-09 residu jadi sandera | Residu | Menahan | (dekat bunyi klausul) |
| KE3-10 ketergantungan disengketakan | Lantai | Ambigu–menahan | Bobot syarat layanan belum dinyatakan |
| KE3-11 lantai merembes | Lantai | Menahan rapuh | Boundary terindividuasi memikul beban penuh |

**Bacaan jujurnya:** dari sebelas kasus, tiga menahan (satu murah), empat bocor atau bocor sebagian, empat ambigu. Prosedur usulan menutup kegagalan gelombang kedua dalam bentuk aslinya — pengikisan diam-diam, dalih tanpa kertas, lantai tanpa fondasi — tetapi membuka jalur akal-akalan generasi berikutnya, dan polanya konsisten: **prosedur dikalahkan bukan dengan melanggarnya, melainkan dengan memenuhinya secara formal** (memberitahukan pengikisan, menyegel dossier, mengarang dossier rapi, mengekspor berkas tak berguna). Prinsip anti-penghindaran menamai semua ini pelanggaran, tetapi prinsip tanpa kriteria operasional (standar ekspor, tenggat audit, aturan pola, sampel buta) adalah vonis tanpa alat — persis penyakit gelombang kedua, satu tingkat lebih dalam.

Dua kebocoran terpenting untuk keputusan adopsi: **KE3-02** (reset garis dasar lewat pemberitahuan sepihak melegitimasi pengikisan terbuka; perbaikan: reset mensyaratkan pilihan mempertahankan dan ambang decommissioning dihitung dari garis dasar pembentukan) dan **KE3-06** (dossier tersegel tanpa tenggat audit mengembalikan KE2-02 berkertas; perbaikan: tenggat lewat tanpa audit berarti klaim tidak tertopang). Keduanya dapat diperbaiki redaksional sebelum adopsi; KE3-07 dan KE3-11 adalah batas yang harus diakui, bukan ditambal.

Tidak ada kasus yang menggugurkan tiga usulan atau klaim inti HAFF. Yang gugur adalah kesan bahwa prosedur menyelesaikan apa yang vonis tidak bisa: prosedur memindahkan permainan ke tingkat formalitas berikutnya, dan kerangka harus memutuskan kriteria operasionalnya sebelum pihak lain memutuskannya untuknya. Penilaian ini sendiri atas skenario konstruksi, satu penilai, provisional — usulan belum diadopsi, P1/P2 belum teruji, HAFF tetap kerangka kandidat bukan teori.
