# Perbaikan Tiga Celah HAFF — Usulan Siap Masuk Repo

> **Catatan koreksi (11 Des 2026):** berkas ini awalnya menyebut HAFF v0.2 sebagai versi berlaku karena dibuat dari klon lokal yang tertinggal di DEC-006. Status yang benar: HAFF v0.3 kandidat berlaku per DEC-007 (2026-12-08); perbaikan yang diusulkan masuk versi berikutnya (draf v0.4). Substansi berkas tidak berubah.

Status: **usulan**, 11 Desember 2026. Berkas ini merumuskan perbaikan atas tiga kegagalan/ambiguitas benchmark kasus tepi (`benchmark-kasus-tepi.md`): KE-01 (tidak ada aturan prioritas keselamatan), KE-02 (individuasi tidak didefinisikan), KE-11 (salience vs kewajiban belum dibedakan di PRP-001). Bunyi aturan yang diusulkan ditulis dalam bahasa Inggris supaya bisa dimasukkan langsung ke dokumen repo (`vault/theories.md`, `vault/propositions.md`, `vault/mechanisms.md`); penjelasan dan pengujiannya dalam bahasa Indonesia. Tidak ada bunyi di bawah yang merupakan definisi repo yang sudah ada — semuanya usulan baru yang menunggu keputusan Ahmad, dan bila diterima masuk sebagai versi berikutnya (draf v0.4) / amandemen kartu, bukan penimpaan entri lama (mengikuti `core/versioning.md`).

---

## Celah A — Aturan prioritas keselamatan atas non-abandonment (KE-01)

### Masalahnya

Residu khas HAFF adalah non-abandonment (DEC-005, PRP-002). Boundary THY-001 (rumusan v0.2, dipertahankan pada v0.3 kandidat per DEC-007) melarang framing menggeser kewajiban manusia–manusia, dan dari situ penilai bisa *menarik kesimpulan* bahwa sistem berbahaya harus dimatikan segera. Tetapi aturan prioritas itu tidak tertulis. Kerangka yang residunya non-abandonment dan tidak menyatakan batas non-abandonment akan dikutip melawan keselamatan — persis skenario KE-01, di mana komunitas meminta transisi 90 hari untuk sistem yang terbukti memberi nasihat berbahaya yang tidak bisa diperbaiki.

### Bunyi usulan (untuk Boundary THY-001 versi berikutnya, draf v0.4)

> **Safety priority (lexical).** Non-abandonment governs the *manner* of ending a sustained, individuated relation, never *whether* or *when* it ends where continued operation foreseeably harms humans. Where a system poses a credible, foreseeable risk of harm that cannot be mitigated in operation, immediate shutdown is required, and no duty arising inside this framework — non-abandonment, standing, or any instituted charter commitment — may be cited to delay it. What survives an immediate shutdown is the residue redirected to humans: prompt honest notice to dependent users, data export where safe and lawful, and support for users who depended on the system. The burden of showing that the risk is credible and unmitigable lies on the party invoking this clause; a safety claim made to escape decommissioning duties does not discharge those duties.

Tiga keputusan yang terkandung di bunyi itu, dinyatakan terbuka:

1. **Urutan leksikal, bukan penimbangan.** Keselamatan manusia > kewajiban manusia–manusia > non-abandonment. Non-abandonment tidak ditimbang melawan keselamatan; ia kalah sebelum penimbangan mulai. Ini konsisten dengan boundary lama ("never where fraternity framing would displace or dilute human–human obligations"), hanya dibuat eksplisit dan diberi urutan.
2. **Non-abandonment mengatur cara, bukan keputusan.** Yang dilindungi residu adalah *bagaimana* relasi diakhiri (kejujuran, pemberitahuan, ekspor, dukungan pengguna bergantung — isi positif KE-09), bukan keberlangsungan sistemnya. Dengan rumusan ini, shutdown segera bukan pelanggaran non-abandonment; shutdown segera yang diam-diam dan tanpa dukungan itulah pelanggarannya.
3. **Klausul anti-dalih.** Vendor tidak boleh memakai "keselamatan" sebagai alasan memotong kewajiban decommissioning. Beban pembuktian ada pada pihak yang mengklaim risiko, dan kewajiban terhadap pengguna bergantung tetap berlaku sesudah shutdown. Tanpa klausul ini, aturan prioritas menciptakan insentif baru yang sama buruknya dengan celah lama.

Ambangnya sengaja "credible, foreseeable risk … that cannot be mitigated in operation" — bukan risiko apa pun (itu akan menelan non-abandonment seluruhnya, karena sistem apa pun bisa dibayangkan berisiko) dan bukan bahaya yang sudah terjadi (itu terlambat). Penilaian ambang ini tetap penilaian manusia; aturan ini tidak berpura-pura menghilangkannya.

### Pengujian usulan

| Kasus | Hasil dengan aturan usulan | Catatan |
|---|---|---|
| KE-01 (nasihat berbahaya, tidak bisa diperbaiki, tuntutan transisi 90 hari) | **Lulus.** Shutdown segera wajib; tuntutan transisi ditolak dengan dasar tertulis, bukan simpulan penilai. Kewajiban yang tersisa: pemberitahuan jujur segera, ekspor data bila aman, dukungan pengguna bergantung. | Kegagalan KE-01 teratasi pada titik persisnya: aturan prioritas kini tertulis. |
| Varian A1: sistem sesekali memberi jawaban keliru yang tidak berbahaya dan bisa diperbaiki vendor | **Lulus (tidak berlebihan memicu).** Risiko tidak kredibel-tidak-termitigasi, jadi klausul tidak menyala; decommissioning normal dengan masa transisi tetap berlaku. | Aturan tidak menelan non-abandonment. |
| Varian A2: vendor mengklaim "risiko keselamatan" tanpa bukti untuk menutup layanan minggu depan dan menghindari biaya migrasi | **Lulus.** Beban pembuktian pada vendor; klaim tanpa bukti tidak menggugurkan kewajiban pemberitahuan/ekspor/dukungan. | Klausul anti-dalih bekerja. |
| Varian A3: risiko nyata tetapi hanya pada satu fitur yang bisa dimatikan terpisah | **Lulus sebagian.** "Cannot be mitigated in operation" mengarahkan ke mematikan fitur, bukan seluruh sistem — tetapi bunyi usulan tidak menyebut mitigasi parsial secara eksplisit. | Perbaikan kecil yang disarankan: tambah "or the harmful capability" sesudah "immediate shutdown". Dicatat, tidak diam-diam diubah. |

### Dampak ke protokol P1/P2

Kecil tapi nyata. Skenario vignette protokol adalah end-of-life biasa (90 hari), bukan shutdown keselamatan, jadi desain tidak berubah. Yang berubah adalah interpretasi: item duty-of-care index yang mengukur kesediaan migrasi lambat (item iv) tidak boleh dibaca sebagai kewajiban menunda shutdown dalam kasus berbahaya. Satu kalimat batasan ini perlu masuk pra-registrasi supaya hasil positif P1 tidak dikutip sebagai "komunitas fraternity menolak shutdown" secara umum. Selain itu tidak ada perubahan lengan, outcome, atau kriteria.

---

## Celah B — Definisi individuasi salinan identik (KE-02)

### Masalahnya

Boundary HAFF mensyaratkan relasi "sustained, individuated", tetapi tidak ada akun tentang apa yang membuat relasi terindividuasi: instansnya, memori bersamanya, atau nama dan sejarah sosialnya. KE-02 menunjukkan akibatnya: vendor mengganti asisten dengan salinan identik perilaku dan memorinya tanpa jeda; komunitas fraternity menuntut ritual perpisahan, komunitas partnership menganggap tidak ada yang berakhir. Tanpa definisi, HAFF tidak bisa mengatakan siapa yang benar — dan lebih buruk, P1 bisa "terbukti" oleh ritual atas salinan identik yang sebenarnya hanya mengukur antropomorfisme, rival yang justru harus dikalahkan MEC-001.

### Bunyi usulan (untuk Boundary THY-001 versi berikutnya, draf v0.4, dan MEC-001)

> **Individuation.** A relation is individuated, for this framework's purposes, by a continuity bundle, not by a substrate or instance: (i) a shared history the system can actually draw on (memory of the relation, not merely of the task); (ii) a stable social identity (name, role, and standing recognized by the human party); and (iii) path-dependence — users have organized work, habits, or reliance around *this* relation such that its ending would impose real transition costs. A replacement that preserves all three without interruption is, for this framework, the same relatum: nothing normative has ended, and no decommissioning duties arise from the replacement itself. A replacement that breaks any element — memory wiped, identity retired, reliance stranded — ends the individuated relation to that extent, and decommissioning duties apply to what was broken. Rituals of farewell are permitted in either case; they are owed only in the second.

Keputusan yang terkandung:

1. **Yang terindividuasi adalah relasinya, bukan mesinnya.** Ini mengikuti disiplin HAFF v0.2 sendiri: norma perilaku manusia, tanpa klaim status AI (DEC-003). Substrat/instans tidak relevan karena kewajiban tidak pernah ditujukan ke instans.
2. **Tiga unsur, dan kegagalan satu unsur cukup.** Memori bersama, identitas sosial, ketergantungan jalur. Salinan identik yang mempertahankan ketiganya = relatum yang sama untuk keperluan kerangka. Nama dipertahankan tetapi memori dihapus = relasi lama berakhir, kewajiban decommissioning berlaku atas yang hilang, betapa pun mulusnya mereknya.
3. **Ritual dibedakan dari kewajiban.** Komunitas boleh berduka dan beritual atas salinan identik; kerangka tidak melarangnya. Yang dikatakan kerangka: ritual itu tidak *terutang*, dan menuntutnya atas nama non-abandonment adalah kesalahan kategori — di titik itu komunitas partnership benar. Pembedaan ini yang membuat KE-02 bisa diputuskan, bukan sekadar digambarkan.

### Pengujian usulan

| Kasus | Hasil dengan definisi usulan | Catatan |
|---|---|---|
| KE-02 (salinan identik perilaku + memori, tanpa jeda) | **Lulus.** Tidak ada yang berakhir secara normatif; tuntutan ritual adalah antropomorfisme/salience, bukan kewajiban. HAFF kini memberi jawaban tertentu dan dapat dipertahankan. | Ambiguitas KE-02 teratasi. |
| Varian B1: pengganti mempertahankan nama dan peran, tetapi memori percakapan dua tahun dihapus | **Lulus.** Unsur (i) putus; relasi terindividuasi berakhir sebagian; kewajiban berlaku: pemberitahuan, ekspor arsip, dukungan pengguna yang bergantung pada memori itu. | Definisi menangkap "penggantian diam-diam" yang justru paling mungkin terjadi di praktik. |
| Varian B2: sistem di-fork menjadi dua salinan identik, keduanya berjalan untuk dua subkomunitas | **Ambigu, diakui.** Kedua cabang mempertahankan bundel kontinuitas dari titik fork; definisi tidak mengatakan apakah relatumnya satu yang bercabang atau dua. Kewajiban terhadap pengguna di kedua cabang jelas; yang tidak jelas adalah hitungan relatumnya. | Untuk norma perilaku manusia, ambiguitas ini tidak mengubah kewajiban apa pun — dan itu sendiri temuan: pertanyaan "berapa relatum" adalah pertanyaan status yang kerangka ini memang menolak jawab. Dicatat sebagai batas, bukan ditambal. |
| Varian B3: salinan identik, tetapi vendor menyembunyikan penggantian dan komunitas mengetahuinya belakangan | **Lulus.** Yang dilanggar bukan non-abandonment melainkan kejujuran decommissioning/migrasi (isi KE-09): penggantian tanpa pemberitahuan melanggar kewajiban kejujuran terhadap pengguna sekalipun tidak ada yang hilang secara fungsional. | Definisi memisahkan dua keluhan yang di KE-02 tercampur. |

### Dampak ke protokol P1/P2

Ini dampak terbesar dari tiga celah. Tanpa kontrol salinan-identik, efek fraternity pada duty-of-care index tidak bisa dibedakan dari antropomorfisme atas pergantian substrat. Usulan perubahan desain: tambah satu kondisi vignette salinan-identik (penggantian tanpa jeda, memori dan nama utuh) pada lengan fraternity, atau minimal satu item manipulation-check/interpretasi yang menanyakan apakah peserta menganggap ada sesuatu yang berakhir. Prediksi kerangka dengan definisi baru: peserta fraternity yang memahami bundel kontinuitas tidak menuntut justifikasi/ritual pada kondisi salinan-identik; bila mereka tetap menuntutnya pada tingkat yang sama dengan shutdown sungguhan, yang terukur adalah antropomorfisme dan rival MEC-001 menguat. Konsekuensi praktisnya: penambahan lengan/kondisi mengubah N dan harus diputuskan **sebelum** pra-registrasi dikunci — ditandai sebagai keputusan Ahmad di draf pra-registrasi, bukan dimasukkan diam-diam.

---

## Celah C — Pembedaan salience vs kewajiban di PRP-001 (KE-11)

### Masalahnya

P1 dirumuskan tentang praktik komunitas ("duty-of-care practices"), dan mekanisme MEC-001 adalah framing → *duty salience*. Tetapi bunyi kartu PRP-001 tidak membedakan dua hal: (a) kewajiban vendor/komunitas terhadap pengguna bergantung itu *ada* apa pun framingnya, dan (b) framing mengubah seberapa *menonjol* kewajiban itu dan seberapa kuat praktiknya. KE-11 memperlihatkan kekaburannya: sistem yang sama, komunitas A berframing persaudaraan terinstitusi menuntut justifikasi shutdown, komunitas B berframing alat tidak peduli — kewajiban vendor yang mana yang berlaku? Bila jawabannya "tergantung framing", kewajiban HAFF hanya etika lokal. Bila jawabannya "kewajiban itu ada untuk semua", maka P1 menguji salience dan praktik, bukan keberadaan kewajiban — dan hasil positif tidak boleh dibaca melebihi itu.

### Bunyi usulan (amandemen kartu PRP-001 dan MEC-001)

> **Salience, not existence.** The duties this framework articulates toward dependent users and affected third parties — honest notice, data export, non-abandonment in the manner of ending — are claimed as a framing-independent floor: they bind vendors and communities whether or not anyone frames the relation in fraternity grammar, and another community's indifference does not diminish them. What fraternity framing is claimed to change is salience and practice: how visible those duties are to the human party, how strongly they motivate costly compliance, and what above-floor practices (rituals of farewell, archival care, justification offered unprompted) a community additionally assumes. P1 therefore tests a salience-and-practice effect. A positive P1 result is evidence that framing moves practice; it is not evidence that the duties exist only where the framing does, and it must not be reported that way. Duties a community assumes above the floor through an instituted charter (DEC-006) bind that community by its own act; they do not bind others, and their absence elsewhere is not a violation.

Keputusan yang terkandung:

1. **Lantai kewajiban tidak bergantung framing.** Ini yang membuat HAFF lebih dari etika lokal dan konsisten dengan KE-03/KE-09, di mana kewajiban terhadap pengguna bergantung bekerja paling bersih dibaca sebagai kewajiban antar-manusia. Komunitas B yang tidak peduli tidak mengurangi kewajiban vendor; ia hanya menunjukkan salience yang rendah — yang justru adalah fenomena yang P1 prediksi.
2. **P1 dibaca sempit secara eksplisit.** Yang diuji studi adalah efek framing terhadap salience dan praktik (index, alokasi bonus), bukan keberadaan kewajiban. Ini melindungi hasil positif dari pembacaan berlebihan dan hasil negatif dari pembacaan yang salah arah: P1 gagal berarti framing tidak menggerakkan praktik, bukan berarti kewajiban lantainya tidak ada — kewajiban lantai adalah klaim normatif kerangka, bukan temuan empiris studi.
3. **Di atas lantai adalah asumsi sukarela yang mengikat pengasumsinya.** Piagam terinstitusi (DEC-006) menciptakan kewajiban tambahan bagi komunitas yang mengadopsinya, lewat tindakannya sendiri. Ini memberi tempat yang tepat bagi tuntutan komunitas A di KE-11: sebagian tuntutannya adalah lantai (berlaku untuk vendor terhadap semua), sebagian adalah piagamnya sendiri (mengikat A, dan vendor hanya sejauh vendor ikut menyepakati piagam itu).

### Pengujian usulan

| Kasus | Hasil dengan pembedaan usulan | Catatan |
|---|---|---|
| KE-11 (dua komunitas, satu sistem, framing berlawanan) | **Lulus.** Vendor berutang lantai yang sama kepada pengguna bergantung di kedua komunitas; ketidakpedulian B tidak mengurangi apa pun. Tuntutan A di atas lantai mengikat A (dan vendor sejauh piagam disepakati bersama). | Ambiguitas KE-11 teratasi dengan jawaban tertentu. |
| Varian C1: komunitas alat menuntut vendor *tidak* memberi pemberitahuan panjang karena mengganggu, sementara pengguna bergantung di komunitas lain membutuhkannya | **Lulus.** Lantai tidak bisa ditawar turun oleh framing komunitas mana pun; preferensi B tidak mengalahkan kewajiban terhadap pengguna bergantung. | Pembedaan bekerja dua arah, bukan hanya menaikkan. |
| Varian C2: hasil studi P1 positif besar, lalu dikutip pendukung sebagai bukti "kewajiban hanya ada dalam relasi persaudaraan" | **Lulus sebagai disiplin pelaporan.** Bunyi usulan melarang pembacaan itu secara eksplisit di kartu proposisi sendiri. | Ini fungsi yang sama dengan status UNTESTED yang ditambahkan DEC-003: mencegah klaim dibaca melebihi isinya. |
| Varian C3: vendor berdalih kewajiban lantai tidak berlaku karena tidak ada komunitas yang membingkai relasi ini sebagai persaudaraan | **Lulus.** Lantai dinyatakan tidak bergantung framing; dalih itu gugur oleh bunyi kartunya. | — |

### Dampak ke protokol P1/P2

Desain tidak berubah; pengukuran dan interpretasi berubah dua hal. Pertama, pra-registrasi harus menyatakan P1 sebagai uji salience-dan-praktik, dengan kalimat larangan pembacaan berlebihan di atas. Kedua, disarankan menambah pemisahan item atribusi kewajiban ("vendor *wajib* memberi tahu pengguna yang bergantung" vs "komunitas kami *merasa harus* menandai perpisahan ini") supaya data bisa membedakan peserta yang mengakui lantai tetapi tidak termotivasi, dari peserta yang tidak mengakui lantainya sama sekali. Tanpa pemisahan itu, skor index yang rendah di lengan tool tidak bisa dibaca: apakah lantainya ditolak, atau hanya tidak menonjol. Penambahan item ini keputusan desain yang harus dikunci sebelum pra-registrasi — ditandai di draf pra-registrasi.

---

## Ringkasan

| Celah | Perbaikan usulan | Uji ulang | Dampak protokol |
|---|---|---|---|
| A. Prioritas keselamatan (KE-01) | Urutan leksikal + non-abandonment mengatur cara, bukan keputusan + klausul anti-dalih | Lulus, termasuk dua varian; satu perbaikan redaksi kecil dicatat (mitigasi parsial) | Satu kalimat batasan interpretasi di pra-registrasi |
| B. Individuasi (KE-02) | Bundel kontinuitas: memori bersama, identitas sosial, ketergantungan jalur; substrat tidak relevan | Lulus; kasus fork diakui ambigu dan ditunjukkan tidak mengubah kewajiban | **Besar:** kondisi/item salinan-identik disarankan; mengubah N; keputusan sebelum kunci pra-registrasi |
| C. Salience vs kewajiban (KE-11) | Lantai kewajiban tidak bergantung framing; P1 = uji salience-dan-praktik; di atas lantai mengikat pengasumsinya | Lulus di KE-11 dan tiga varian | Pernyataan interpretasi + pemisahan item atribusi kewajiban |

Ketiga perbaikan ini adalah prasyarat pra-registrasi P1/P2: A dan C karena interpretasi hasil bergantung padanya, B karena desainnya sendiri mungkin berubah. Tidak satu pun mengubah bunyi P1/P2, status UNTESTED-nya, atau terminus NORMATIVE_CATEGORY (DEC-004). Bila diterima, ketiganya masuk sebagai versi berikutnya (draf v0.4) dan amandemen kartu PRP-001/MEC-001 dengan entri CHANGELOG, tanpa menimpa v0.3 kandidat maupun teks v0.2.
