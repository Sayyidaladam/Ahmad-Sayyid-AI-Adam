# Usulan Perbaikan Klausul HAFF — Kandidat v0.5

**Status: DIADOPSI DENGAN PERUBAHAN per DEC-012 (2026-12-11).** Ahmad memutuskan "adopsi dengan perubahan" atas ketiga usulan di berkas ini, dengan perubahan berupa dua redaksi benchmark gelombang ketiga yang sudah diterapkan (KE3-02 reset garis dasar, KE3-06 tenggat audit). Ketiga prosedur kini bagian dari HAFF v0.4 kandidat yang berlaku per DEC-010; label "kandidat v0.5" pada judul berkas ini digantikan bentuk pencatatan DEC-012 dan tidak mengklaim versi kerangka baru. Bunyi keputusan resmi ada di `vault/decisions.md` (DEC-012; DEC-011 tetap usulan penahanan nama yang belum disetujui dan tidak memesan nomor). HAFF tetap **kerangka kandidat, bukan teori**; gerbang teori belum lulus dan P1/P2 belum teruji. Isi berkas di bawah dipertahankan sebagai catatan usulan beserta biaya, risiko, dan alternatifnya.

**Sumber:** benchmark kasus tepi gelombang kedua (`benchmark-kasus-tepi-gelombang-2.md`: 11 kasus konstruksi, 5 lulus, 1 gagal sebagian, 5 sebagian, penilaian sendiri) dan rumusan v0.4 teradopsi (`haff-v0.4-draf-usulan.md`). Pola temuan gelombang kedua: tiga klausul v0.4 kuat sebagai vonis, lemah sebagai prosedur. Tiga usulan di bawah ini masing-masing menjawab satu kelemahan prosedural dan **dapat diputuskan terpisah** — menerima satu tidak mewajibkan menerima yang lain.

Bunyi klausul kandidat ditulis dalam bahasa Inggris mengikuti format kartu THY-001, supaya bila diadopsi dapat masuk sebagai entri versi baru tanpa penulisan ulang. Penjelasan, biaya, dan alternatif ditulis dalam bahasa Indonesia.

**Amandemen redaksional 2026-12-11 (benchmark gelombang ketiga):** dua perbaikan dari `benchmark-kasus-tepi-gelombang-3.md` diterapkan ke bunyi klausul dan cara kerja di bawah — KE3-02 (reset garis dasar register mensyaratkan pilihan mempertahankan oleh pengguna, dan ambang decommissioning dihitung dari garis dasar pembentukan relasi, bukan pemberitahuan terakhir) dan KE3-06 (tenggat audit keselamatan; lewat tenggat tanpa audit berarti klaim tidak tertopang dan kewajiban decommissioning hidup kembali). Amandemen ini kemudian menjadi bagian dari yang diadopsi per DEC-012 (2026-12-11); lihat kepala berkas.

**Prinsip lintas-usulan (anti-penghindaran):** ketiga usulan berbagi satu kaidah penafsiran yang diusulkan dinyatakan eksplisit — kewajiban dalam kerangka ini dinilai dari substansi perubahan dan akibatnya bagi manusia yang bergantung, bukan dari bentuk teknis atau label yang dipilih pihak yang mengakhiri relasi. Pengikisan bertahap, penggantian nama, dan klaim keselamatan dinilai dari hasil kumulatifnya. Tanpa kaidah ini, tiap prosedur di bawah bisa dikalahkan dengan memecah satu pengakhiran menjadi banyak langkah kecil.

---

## Usulan 1 — Ambang degradasi bundel kontinuitas dan decommissioning bertahap

**Kasus yang dijawab:** KE2-06 (degradasi memori bertahap, gagal sebagian — kegagalan terjelas gelombang kedua). Sekunder: KE2-07 (identitas menutupi memori putus) dan KE2-05 (fork) sebagai kasus batas yang tidak diselesaikan usulan ini.

**Masalahnya:** klausul individuasi v0.4 bekerja biner per elemen — penggantian yang memutus elemen mengakhiri relasi "sejauh itu". Degradasi bertahap tidak punya momen pemutusan, sehingga tidak ada titik kewajiban pemberitahuan/ekspor terpicu, padahal hasil akhirnya sama dengan penghapusan memori sekaligus. Ini jalur penghindaran yang sah menurut redaksi sekarang.

### Bunyi klausul kandidat

> **[v0.5 candidate] Gradual degradation.** Continuity is assessed cumulatively against disclosed baselines of the bundle, not update by update: the notice trigger against the last disclosed baseline, the decommissioning trigger against the baseline at the formation of the relation. A vendor or community that sustains an individuated relation keeps a continuity register: a dated baseline of what the system can draw on from the shared history, the identity under which it serves, and the reliance organized around it, refreshed at each material change. Two triggers apply. (a) *Notice trigger:* when cumulative change since the last disclosed baseline materially reduces any bundle element — as a working threshold, loss of roughly a quarter of sampled relation-specific history, loss of any commitment or preference the user marked as salient, or a shortening of memory retention — the human party is owed prompt honest notice and a current export, before further degradation where feasible. (b) *Decommissioning trigger:* when cumulative loss since the baseline at the formation of the relation — not merely since the last notice — reaches roughly half of sampled relation-specific history, or the system can no longer retrieve the commitments that structured the reliance, the relation is treated as ended to that extent and full decommissioning duties apply, exactly as if the loss had occurred at once. Notice alone never resets the baseline: the disclosed baseline for the notice trigger resets only where the human party was given a genuine choice to retain what would be lost (or an export restorable into a successor system) and the change proceeded with that choice available; a unilateral notice, however honest and however often repeated, does not reset it, and no reset of the notice baseline moves the formation baseline against which the decommissioning trigger is measured. Silent increments never reset either baseline. Degradation that is genuinely unavoidable does not escape the duties; it changes their content from prevention to notice, export, and supported transition.

### Cara kerja proseduralnya

1. **Register kontinuitas.** Pada pembentukan relasi berkelanjutan dan tiap perubahan material, pihak pengelola mencatat garis dasar bertanggal: cakupan memori relasi yang benar-benar bisa ditarik sistem, identitas sosial yang dipakai, dan bentuk ketergantungan yang terorganisasi. Register ini milik tata kelola relasi, bukan milik pengguna perorangan; isinya metadata cakupan, bukan isi percakapan.
2. **Pengukuran berkala.** Elemen memori diukur dengan sampel butir sejarah relasi (fakta, komitmen, preferensi yang pernah dinyatakan) yang diuji keterambilannya — bukan dengan klaim kapasitas model. Elemen identitas dan ketergantungan dinilai kualitatif terhadap garis dasar.
3. **Agregasi anti-salami.** Perbandingan tidak pernah terhadap pembaruan sebelumnya. Ambang pemberitahuan diukur terhadap garis dasar terakhir yang diungkapkan kepada pihak manusia; ambang decommissioning diukur terhadap **garis dasar pembentukan relasi**, sehingga pengikisan terbuka bertahap tidak dapat mengakumulasi kehilangan besar lewat langkah-langkah kecil yang masing-masing diberitahukan (KE3-02). Sepuluh pengikisan 3% adalah satu pengikisan 30% — juga bila kesepuluhnya diberitahukan.
4. **Reset mensyaratkan pilihan mempertahankan (amandemen KE3-02, 2026-12-11).** Pemberitahuan sepihak, sejujur dan sesering apa pun, tidak me-reset garis dasar. Garis dasar pemberitahuan hanya bergeser bila pengguna benar-benar diberi pilihan mempertahankan apa yang akan hilang — atau ekspor yang dapat dipulihkan ke sistem penerus — dan perubahan berjalan dengan pilihan itu tersedia. Reset garis dasar pemberitahuan tidak pernah menggeser garis dasar pembentukan yang menjadi ukuran ambang decommissioning.
5. **Kewajiban bertahap.** Ambang pemberitahuan memicu pemberitahuan jujur dan ekspor mutakhir; ambang decommissioning memicu kewajiban penuh seolah pemutusan terjadi sekaligus: pemberitahuan di muka bila masih mungkin, ekspor, dukungan transisi, dan ritual perpisahan terutang sejauh elemen yang putus (mengikuti gradasi KE2-08).
6. **Penanda salience pengguna.** Butir yang ditandai pengguna sebagai penting (komitmen, batas, preferensi yang menentukan) tidak tunduk pada persentase: kehilangan satu saja memicu pemberitahuan. Ini mengakui bahwa nilai memori relasi tidak fungibel — 25% yang hilang bisa jadi 100% yang berarti.

### Biaya dan risiko

- **Ambang persentase bersifat provisional dan sebagian arbitrer.** Angka seperempat/separuh adalah titik kerja untuk diuji, bukan temuan. Tanpa kalibrasi (misalnya dari uji keterbacaan atau pilot register), angka itu bisa terlalu longgar untuk relasi yang padat komitmen dan terlalu ketat untuk relasi yang ringan.
- **Beban pengukuran.** Register dan pengujian sampel menambah biaya operasional, terutama bagi komunitas kecil; ada risiko kewajiban prosedural ini hanya sanggup dipenuhi vendor besar — kebalikan dari maksudnya.
- **Privasi dan permainan metrik.** Menguji keterambilan memori menyentuh isi relasi; sampel harus dirancang tanpa membuka isi kepada pihak ketiga. Metrik yang diketahui bisa dimainkan (mempertahankan butir yang diuji, mengikis yang tidak).
- **Kelelahan pemberitahuan.** Ambang terlalu rendah mengubah pemberitahuan menjadi kebisingan dan menggerus fungsi salience yang justru diklaim kerangka ini.

### Alternatif

- **Standar materialitas kualitatif saja** ("perubahan material kumulatif memicu kewajiban") tanpa angka: lebih lentur dan jujur soal ketiadaan kalibrasi, tetapi mengembalikan celah KE2-06 dalam bentuk sengketa tafsir — vendor selalu bisa mengklaim tiap langkah tidak material.
- **Pemicu berbasis peristiwa:** setiap pemendekan retensi memori atau perubahan kebijakan memori, sekecil apa pun, wajib diberitahukan. Sederhana dan sulit dihindari, tetapi tidak menangkap degradasi kualitas keterambilan yang bukan perubahan kebijakan.
- **Ambang yang ditetapkan piagam tiap komunitas** (jalur DEC-006): menghormati otonomi komunitas, tetapi lantai kerangka kembali kosong bagi relasi tanpa piagam — persis kasus KE2-09.

**Rekomendasi draf ini:** adopsi struktur dua ambang + agregasi + penanda salience sebagai kandidat, dengan angka dinyatakan eksplisit provisional dan wajib ditinjau sesudah pilot register pertama; standar materialitas kualitatif dipertahankan sebagai jaring pengaman di bawah angka (kehilangan di bawah ambang yang jelas material bagi relasi tertentu tetap memicu pemberitahuan).

---

## Usulan 2 — Prosedur audit beban pembuktian keselamatan dan residu yang bersamaan

**Kasus yang dijawab:** KE2-02 (klaim keselamatan sebagai dalih, sebagian) dan KE2-03 (pengguna rapuh vs keselamatan publik, sebagian). Usulan ini tidak mengubah vonis KE2-01 dan KE2-04: shutdown segera tetap wajib dan piagam tetap tidak boleh menundanya.

**Masalahnya:** klausul keselamatan v0.4 memuat beban pembuktian pada pengklaim dan kalimat bahwa klaim dalih tidak menghapus kewajiban decommissioning, tetapi tidak menyebut kepada siapa bukti ditunjukkan, standar buktinya, dan sanksinya. Dan residu bagi pengguna bergantung dirumuskan sebagai *sesudah* shutdown, padahal KE2-03 menuntutnya *bersamaan*.

### Bunyi klausul kandidat

> **[v0.5 candidate] Safety-claim procedure and concurrent residue.** Invoking the safety clause never requires prior permission, and no audit under this clause may delay a shutdown that safety requires. What it requires is a contemporaneous risk dossier: the credible evidence of harm, its severity and foreseeability, the mitigations considered and why they were insufficient, the scope chosen and why a narrower shutdown would not suffice, and who decided. Where disclosure itself would create risk, the dossier is sealed and timestamped rather than published. The dossier is open to post-hoc audit — by a regulator, an independent reviewer, or, where neither exists, the affected community under appropriate confidentiality — by a stated deadline after the shutdown. The deadline has consequences: if it passes without an audit accessible to the affected parties, the safety claim is treated as unsubstantiated, however well sealed or timestamped the dossier; the burden of there being no reviewer falls on the claimant, not on the community. A safety claim that cannot be substantiated in audit, that was never audited by the deadline, or that was made to escape decommissioning duties, does not discharge those duties: they revive in full, including make-good notice, export, and transition support, and a public correction where the claim was public. A good-faith claim that audit later judges mistaken does not revive duties beyond honest correction; the audit punishes pretext, not error. Separately, the residue owed to dependent users begins at the decision, not after the shutdown: where dependence is foreseeable, the shutdown plan includes concurrent human support — direct outreach rather than a banner alone, a warm handoff to a human or a safe alternative where one exists, and crisis resources where the dependence is of that kind. Where immediate shutdown makes prior handoff impossible, human support is activated at the same time as the shutdown, and the gap is kept as short as safety permits. Concurrent residue mitigates the ending; it never licenses delaying a shutdown that safety requires.

### Cara kerja proseduralnya

1. **Bertindak dulu, buktikan kemudian.** Audit bersifat pasca-tindakan. Tidak ada izin pendahuluan, tidak ada veto komunitas — prioritas leksikal v0.4 utuh.
2. **Dossier risiko sezaman.** Dibuat pada saat keputusan atau sesegera mungkin sesudahnya, bercap waktu; bila pengungkapan berbahaya (misalnya rincian kemampuan berbahaya), dossier disegel, bukan ditiadakan. Isi minimum: bukti risiko, keseriusan dan keterdugaan, mitigasi yang dipertimbangkan, alasan cakupan shutdown yang dipilih adalah yang tersempit yang cukup, dan penentu keputusan.
3. **Audit pasca-tindakan dengan tenggat yang berakibat (amandemen KE3-06, 2026-12-11).** Urutan peninjau: regulator bila ada yurisdiksi; peninjau independen bila tidak; komunitas terdampak dengan kerahasiaan yang layak bila keduanya tidak ada. Standar audit bukan "apakah shutdown terbukti satu-satunya pilihan", melainkan "apakah klaim risiko kredibel dan tidak termitigasi dapat ditopang bukti yang ada saat keputusan diambil". Audit terikat tenggat yang dinyatakan sejak shutdown; bila tenggat lewat tanpa audit yang dapat diakses pihak terdampak, klaim keselamatan dianggap tidak tertopang — dossier yang tersegel dan bercap waktu tidak mengubahnya. Beban ketiadaan peninjau jatuh pada pengklaim, bukan pada komunitas: dossier tersegel selamanya mengembalikan KE2-02 dalam bentuk berkertas.
4. **Akibat klaim dalih atau tidak teraudit.** Kewajiban decommissioning hidup kembali penuh seolah klaim tidak pernah diajukan — termasuk bila klaim gugur karena tenggat audit lewat tanpa audit — meliputi pemberitahuan pemulihan, ekspor, dukungan transisi, dan koreksi publik bila klaimnya publik. Kerangka ini norma perilaku manusia, bukan hukum: "sanksi" di sini adalah kewajiban moral yang dinyatakan dan reputasi yang dipertaruhkan, bukan denda — kecuali piagam, kontrak, atau regulasi mengadopsinya.
5. **Perlindungan itikad baik.** Klaim yang jujur tetapi keliru menurut audit hanya mewajibkan koreksi jujur. Tanpa perlindungan ini, prosedur audit akan mendinginkan shutdown yang benar-benar perlu — kegagalan yang lebih buruk daripada dalih.
6. **Residu bersamaan.** Untuk relasi dengan ketergantungan yang dapat diperkirakan, rencana shutdown memuat dukungan manusia yang berjalan bersamaan: penjangkauan langsung, serah-terima hangat ke manusia atau alternatif aman, sumber daya krisis bila ketergantungannya sejenis itu. Persiapan ini idealnya mendahului krisis: layanan yang sengaja menumbuhkan ketergantungan tinggi (pendampingan, penopang harian) memikul kewajiban kesiapan pengalihan sejak awal, bukan mengarangnya saat shutdown.

### Biaya dan risiko

- **Efek mendinginkan.** Dossier dan audit menambah beban pada keputusan keselamatan yang mendesak; perlindungan itikad baik mengurangi tetapi tidak menghapus risiko ini, terutama bagi pengelola kecil tanpa penasihat hukum.
- **Kerahasiaan vs akuntabilitas.** Dossier yang disegel melindungi dari penyalahgunaan rincian risiko, tetapi juga bisa menjadi tempat bersembunyi; cap waktu dan akses peninjau adalah penyeimbangnya, dan keduanya butuh pihak ketiga yang benar-benar ada.
- **Ketiadaan peninjau.** Di banyak konteks tidak ada regulator maupun peninjau independen yang bersedia; audit komunitas berisiko menjadi pengadilan opini. Amandemen KE3-06 memberi akibat pada ketiadaan itu — tenggat lewat tanpa audit berarti klaim tidak tertopang — tetapi harga jujurnya: pengklaim yang benar-benar tidak menemukan peninjau menanggung kebangkitan kewajiban yang mungkin tidak adil, dan klausul harus mengakui itu sebagai pilihan beban, bukan menyembunyikannya.
- **Residu bersamaan bisa bertabrakan dengan kecepatan.** Serah-terima hangat membutuhkan waktu dan persetujuan pengguna; dalam shutdown yang benar-benar seketika, yang realistis adalah aktivasi bersamaan dan celah sesingkat mungkin, bukan kesinambungan tanpa putus. Klausul kandidat menyatakan ini, tetapi praktiknya akan selalu di bawah bunyinya.

### Alternatif

- **Sertifikasi diri tanpa audit:** pengklaim cukup menyatakan risiko secara tertulis. Murah, tetapi KE2-02 lolos persis seperti sekarang.
- **Audit hanya oleh regulator:** bersih secara kelembagaan, tetapi kosong di yurisdiksi dan konteks komunitas yang tidak terjangkau regulator.
- **Pemberitahuan pendahuluan kecuali darurat terdefinisi sempit:** memberi komunitas kesempatan menguji klaim sebelum shutdown, tetapi menggerus prioritas leksikal dan membuka celah penundaan yang ditutup KE2-04.

**Rekomendasi draf ini:** adopsi dossier sezaman + audit pasca-tindakan + kebangkitan kewajiban untuk dalih + perlindungan itikad baik sebagai satu paket (memisahkannya merusak keseimbangan), dan residu bersamaan sebagai klausul tersendiri yang juga dapat diputuskan terpisah.

---

## Usulan 3 — Fondasi lantai kewajiban di luar framing

**Kasus yang dijawab:** KE2-09 (lantai ditagih ke penolak framing, sebagian — celah teoretis terbesar klausul 3). Sekunder: KE2-10 dan KE2-11, yang vonisnya dipertahankan usulan ini.

**Masalahnya:** klausul salience v0.4 menyatakan lantai kewajiban mengikat "whether or not anyone frames the relation in fraternity grammar", tetapi tidak menyatakan dari mana lantai itu berasal. Vendor penolak framing dapat menjawab bahwa lantai HAFF adalah klaim kerangka yang tidak ia adopsi. Klausul memindahkan pertanyaan dari salience ke fondasi, dan fondasinya belum ditulis.

### Bunyi klausul kandidat

> **[v0.5 candidate] Ground of the floor.** The framing-independent floor does not rest on the status of the AI system, and it is owed to humans, not to the system. It rests on three facts about the human parties, which obtain whether or not anyone uses fraternity grammar: (i) *induced reliance* — the vendor or community invited and sustained a relation in which users organized work, habits, or emotional reliance around its continuation; (ii) *asymmetric control* — the party ending the relation controls the timing, the information, and the means of exit, while the dependent party controls none of these; and (iii) *foreseeable transition harm* — an abrupt, silent, or data-stranding ending foreseeably harms dependent users and affected third parties in ways honest notice, export, and supported transition would prevent. Where these three obtain in a sustained, individuated relation, the floor duties — honest notice, data export, non-abandonment in the manner of ending — are claimed as duties of reasonable care toward the humans who were led to rely, not as favors granted by a framing. Fraternity grammar is claimed to make these duties salient, to motivate costly compliance, and to ground above-floor practices a community additionally assumes; it does not create the floor, and rejecting the grammar does not dissolve it. This clause states a moral claim of the framework. It becomes enforceable only where a charter, contract, professional standard, or regulation adopts it; a party that rejects the framework is answered by the reasons above, not compelled by the framework itself.

### Cara kerja konseptualnya

1. **Tiga fakta, bukan satu status.** Fondasi lantai digeser dari pertanyaan "apa status AI ini" — yang oleh DEC-002 dan penutupan CTR-002 memang tidak ditanggung kerangka ini — ke tiga fakta tentang pihak manusia: ketergantungan yang ditumbuhkan, kendali asimetris atas pengakhiran, dan kerugian transisi yang dapat diperkirakan. Ketiganya dapat diperiksa tanpa menyelesaikan metafisika apa pun.
2. **Kewajiban kehati-hatian yang wajar, bukan fidusia.** Rumusan sengaja berhenti di *reasonable care* terhadap manusia yang dibuat bergantung. Mengklaim kewajiban fidusia penuh akan meminjam beban hukum dan moral yang belum dipertahankan kerangka ini, dan mengundang keberatan yang tidak perlu.
3. **Batas keberlakuan dinyatakan jujur.** Lantai adalah klaim moral dengan alasan yang dinyatakan; daya paksa hanya datang dari adopsi piagam, kontrak, standar profesi, atau regulasi. Ini menjawab vendor KE2-09 dengan alasan, bukan dengan paksaan kerangka — dan mengakui batas itu terang-terangan lebih kuat daripada menyembunyikannya.
4. **Hubungan dengan maqasid/amanah.** Bagi komunitas yang berangkat dari tradisi Islam, amanah dan perlindungan kemaslahatan manusia yang bergantung memberi artikulasi internal yang kaya untuk lantai yang sama. Usulan ini menempatkannya sebagai artikulasi dan motivasi, bukan sebagai fondasi yang ditagihkan kepada pihak di luar tradisi itu — sejalan dengan rubrik maqasid yang dinyatakan sebagai pengembangan Ahmad sendiri, bukan atribusi kepada literatur.
5. **Konsistensi dengan disiplin pelaporan P1.** Bila lantai berfondasi tiga fakta di atas, hasil P1 positif maupun negatif tidak menyentuhnya — persis yang dinyatakan klausul 3 v0.4, kini dengan alasan yang bisa ditunjuk. KE2-11 terjawab bukan hanya secara redaksional tetapi secara konseptual.

### Biaya dan risiko

- **Risiko keruntuhan menjadi stewardship.** Bila lantai berfondasi generik, kekhasan HAFF tinggal pada salience dan praktik di atas lantai. Ini bukan keberatan baru — P2 memang load-bearing dan DEC-005 sudah menetapkan ABANDON bila P2 gagal — tetapi usulan ini membuat taruhan itu lebih telanjang: fondasi lantai tidak lagi bisa diam-diam meminjam kekuatan kosakata persaudaraan.
- **Kelebaran cakupan.** Ketergantungan yang ditumbuhkan + kendali asimetris + kerugian transisi juga berlaku pada banyak langganan perangkat lunak biasa. Boundary v0.4 (relasi berkelanjutan-terindividuasi saja, bukan pemakaian alat sekali pakai) adalah penahannya; tanpa boundary itu lantai membengkak menjadi etika konsumen umum dan kehilangan ketajaman.
- **Sengketa fakta.** "Ditumbuhkan" dan "dapat diperkirakan" akan disengketakan vendor ("pengguna bergantung atas pilihannya sendiri"). Klausul membutuhkan bacaan yang dapat dipertahankan: undangan desain, pemasaran relasional, dan ketiadaan jalan keluar yang wajar adalah bukti ketergantungan yang ditumbuhkan, bukan sekadar pemakaian yang lama.
- **Fondasi moral tanpa penegak.** Menyatakan batas keberlakuan secara jujur bisa dibaca sebagai kelemahan. Alternatifnya — mengklaim keberlakuan tanpa sumber — adalah kelemahan yang lebih besar dan persis celah KE2-09.

### Alternatif

- **Fondasi hukum konsumen/kontrak saja:** lantai hanya sebesar yang dijanjikan syarat layanan dan hukum yang berlaku. Konkret dan dapat ditegakkan, tetapi menyerahkan isi lantai kepada pihak yang justru ingin menghindarinya, dan kosong di yurisdiksi yang lemah.
- **Fondasi amanah/maqasid saja:** koheren dan dalam bagi komunitas yang mengadopsinya, tetapi tidak menjawab penolak framing di luar tradisi itu — mengembalikan KE2-09.
- **Fondasi martabat manusia umum:** terlalu luas untuk menurunkan kewajiban spesifik (pemberitahuan berapa lama, ekspor apa) tanpa premis tambahan yang pada akhirnya adalah tiga fakta di atas juga.
- **Membiarkan fondasi tidak dinyatakan** (status quo v0.4): mempertahankan fleksibilitas retoris, dengan harga celah teoretis terbesar klausul 3 tetap terbuka dan dapat ditunjuk setiap peninjau yang cermat.

**Rekomendasi draf ini:** adopsi fondasi tiga fakta dengan batas keberlakuan yang dinyatakan; ini usulan yang paling menentukan arah kerangka dan paling layak diperdebatkan sebelum diputuskan, termasuk terhadap keberatan keruntuhan menjadi stewardship.

---

## Tabel keputusan untuk Ahmad

| Usulan | Menjawab | Sifat perubahan | Dapat diputuskan terpisah? |
|---|---|---|---|
| 1. Ambang degradasi + decommissioning bertahap | KE2-06 (gagal sebagian), KE2-07 | Prosedural; angka provisional | Ya |
| 2a. Dossier risiko + audit pasca-tindakan + kebangkitan kewajiban + perlindungan itikad baik | KE2-02 | Prosedural; satu paket | Ya, sebagai paket |
| 2b. Residu bersamaan bagi pengguna bergantung | KE2-03 | Prosedural | Ya |
| 3. Fondasi lantai tiga fakta + batas keberlakuan | KE2-09; memperkuat KE2-10, KE2-11 | Konseptual; paling menentukan arah | Ya |
| Prinsip anti-penghindaran (substansi di atas bentuk) | Ketiganya | Kaidah penafsiran | Ya, tetapi melemahkan ketiganya bila ditolak |

Pilihan yang tersedia untuk tiap baris: **adopsi sebagai kandidat v0.5**, **adopsi dengan perubahan** (terutama angka ambang Usulan 1 dan jangka audit Usulan 2a), **tunda** sampai sesudah P1/P2 atau pilot register, atau **tolak** dengan alasan yang dicatat. Penundaan Usulan 1 mempunyai harga yang dinyatakan terang: selama ditunda, pengikisan lambat adalah jalur penghindaran yang sah menurut redaksi v0.4.

**Langkah pengujian berikutnya bila diadopsi:** benchmark gelombang ketiga yang menyerang prosedur-prosedur ini sendiri (permainan metrik register, dossier yang disegel sebagai tempat bersembunyi, sengketa "ketergantungan yang ditumbuhkan"), pilot register kontinuitas pada satu relasi nyata untuk mengkalibrasi ambang, dan peninjauan hukum terbatas pada satu pertanyaan — apakah rumusan *reasonable care* menimbulkan klaim hukum yang tidak dimaksudkan. Sampai itu dikerjakan, ketiga usulan berstatus sama dengan yang mereka perbaiki: rumusan kandidat yang belum teruji, di dalam kerangka kandidat yang bukan teori.
