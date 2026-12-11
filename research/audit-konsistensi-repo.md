# Audit Tautan dan Konsistensi Repo Ukhuwwah Dzakaiyyah

11 Desember 2026. Diaudit dari berkas terkini GitHub raw repo `Sayyidaladam/Ahmad-Sayyid-AI-Adam` (main): `README.md`, `CHANGELOG.md`, `research/README.md` dan 33 berkas `research/*.md`, `vault/decisions.md`, `vault/theories.md`, `docs/index.html` — 38 berkas. Tautan relatif diperiksa terhadap pohon berkas repo lengkap (110 entri). Audit ini tidak mengubah repo.

Acuan konsistensi: HAFF v0.4 kandidat berlaku per DEC-010 (2026-12-11); CTR-002 tertutup DEC-008; CTR-001 terbuka DEC-009; penahanan nama usulan DEC-011 belum disetujui, CTR-003 terbuka; 13 keputusan terjawab; tiga bahasa Indonesia/Arab/Inggris Opsi A N total ≈875; Holm keluarga primer PR1–PR3; IDAQ 15 butir skala 0–10; tanpa outcome bonus (Keputusan 4c).

## Ringkasan

- **Tautan relatif: bersih.** Nol tautan relatif rusak di 38 berkas, nol tautan `sandbox://`.
- **Permukaan status utama konsisten**: README akar (baris Status), indeks research, vault decisions/theories, kartu dan footer lab semuanya menyatakan v0.4 kandidat DEC-010, CTR-002 tertutup, CTR-001/003 terbuka, usulan DEC-011.
- **Drift terkonsentrasi di berkas yang tergantikan** (draf pra-registrasi lama, protokol, desain awal) yang kepala statusnya masih mengklaim siap dan memuat bunyi basi, plus beberapa permukaan yang tertinggal satu langkah: indeks research belum memuat 7 berkas + 2 folder terbaru, `s8next` lab masih menyuruh menjawab 13 keputusan, VER-041 CHANGELOG masih menyebut dua negara/bahasa dan vignette dwibahasa.

## 1. Tautan relatif

Bersih. Semua tautan Markdown dan `href/src` HTML yang relatif menunjuk berkas/folder yang ada di pohon repo. Catatan kelengkapan, bukan kerusakan: indeks `research/README.md` belum menyebut berkas yang terbit sesudah indeks diperbarui — `analisis-kuasa-p1p2.md`, `brief-kolaborator.md`, `paket-unggah-osf.md`, `struktur-formulir-survei.md`, `undangan-uji-keterbacaan.md`, folder `analisis/` dan `survei-dummy/` — serta dua berkas lama yang memang tidak pernah masuk indeks: `audit-ukhuwah-dzakaiyah-2026-12-08.md` dan `maqasid-dua-arah-dan-peta-kewajiban.md`. Usulan: tambahkan ketujuhnya (dan putuskan dua berkas lama itu) ke indeks pada penyelarasan berikutnya.

## 2. Status versi dan CTR

Konsisten di permukaan utama:

- `README.md` Status: "HAFF v0.4 is a candidate framework (reframed from the v0.3 candidate by DEC-010, 2026-12-11)… P1/P2 remain untested".
- `research/README.md:5` dan `:13`: v0.4 berlaku, CTR-002 tertutup, CTR-001 terbuka, CTR-003 menunggu usulan DEC-011.
- `vault/decisions.md`: DEC-001–DEC-010 berurutan, tanggal konsisten (DEC-007 2026-12-08; DEC-008/009/010 2026-12-11); indeks dan bunyi DEC-010 menyebut usulan penahanan nama digeser menjadi usulan DEC-011.
- `vault/theories.md`: THY-001 v0.4 current, v0.3/v0.2/v0.1 superseded.
- `docs/index.html`: kartu CTR, timeline DEC-008–010, dan footer konsisten tiga bahasa.

Temuan drift:

1. **`research/draf-praregistrasi-p1-p2.md:3` dan `research/protokol-uji-p1-p2.md:3`** — catatan koreksi berbunyi "Status yang benar: HAFF v0.4 kandidat berlaku per DEC-007 (2026-12-08)". Salah rujuk: DEC-007 adalah reframe v0.2→v0.3; v0.4 berlaku per DEC-010. Baris 5 kedua berkas juga masih berbunyi "THY-001 v0.3 kandidat yang berlaku (DEC-007)". Usulan: perbaiki catatan koreksi menjadi DEC-010 dan tambahkan penanda tergantikan oleh `praregistrasi-p1-p2-terkunci.md`, karena kedua berkas ini sudah bukan dokumen berlaku (lihat §4).
2. **`research/perbaikan-tiga-celah-haff.md:3`** — catatan koreksi menyebut "HAFF v0.3 kandidat berlaku per DEC-007… masuk versi berikutnya (draf v0.4)", padahal baris status di bawahnya sudah benar: diadopsi lewat DEC-010. Catatan koreksinya tertinggal satu langkah. Usulan: samakan dengan bunyi status di bawahnya.
3. **`research/penutupan-ctr.md:5`** — "Usulan DEC-010 (penahanan nama ukhuwwah) TIDAK disetujui…", dikoreksi dua baris di bawahnya (:7, DEC-010 dipakai adopsi v0.4, usulan digeser DEC-011). Pembaca yang berhenti di baris pertama mendapat nomor yang salah. Usulan: gabungkan jadi satu catatan status.
4. **`README.md:31`** — draf pra-registrasi digambarkan "menunggu keputusan pemilik proyek"; 13 keputusan sudah terjawab dan dokumen terkunci sudah ada tetapi belum disebut di daftar Riset terbaru README akar. Usulan: ganti butir itu dengan dokumen terkunci dan tandai draf sebagai tergantikan.

## 3. Angka berulang

Konsisten di dokumen berlaku: N total ≈875 Opsi A tiga bahasa (≈290/bahasa, ≈58/lengan/bahasa) di dokumen terkunci, indeks research, lab tiga bahasa, paket OSF, analisis kuasa; IDAQ 15 butir skala 0–10 di dokumen terkunci, instrumen, paket OSF, struktur formulir, lab; Holm primer PR1–PR3 di dokumen terkunci, kepala instrumen/vignette, addendum analisis kuasa; tanggal keputusan konsisten.

Temuan drift:

1. **`docs/index.html` `s8next` (ID :551, EN :707, AR :863)** — "Langkah berikutnya: menjawab 13 keputusan pra-registrasi, lalu menjalankan P1/P2". Keputusan sudah terjawab 11 Des dan kartu latC5 di halaman yang sama menyatakannya. Usulan: ganti langkah berikutnya menjadi sisa unggah OSF (kolaborator, tinjauan ahli, uji keterbacaan, izin IDAQ).
2. **`CHANGELOG.md` VER-041 baris UNRESOLVED_QUESTIONS** — "pre-registration upload still needs a named collaborator, the two countries/languages, the readability-test exclusion threshold, and bilingual vignette texts". Dua negara/bahasa dan dwibahasa sudah digantikan tiga bahasa Opsi A pada hari yang sama; entri VER berikutnya layak mencatatnya, atau baris ini diamandemen bertanggal. (Badan VER-041 sendiri konsisten.)
3. **`research/paket-unggah-osf.md:46`** — baris Inference criteria masih berbunyi "§7 koreksi Holm atas keluarga kontras terencana… Keluarga Holm = kontras gabungan terencana", belum menyebut keluarga primer PR1–PR3 hasil amandemen. Usulan: selaraskan dengan §7 dokumen terkunci.
4. **`research/amandemen-tiga-bahasa.md:88`** — bunyi pengganti §7 di dalamnya menyatakan keluarga Holm "tidak berubah… kontras terencana gabungan"; benar pada saat amandemen itu ditulis, kini tergantikan amandemen keluarga primer. Berkas ini catatan amandemen historis; cukup tambahkan satu baris penunjuk ke amandemen Holm supaya tidak dibaca sebagai bunyi berlaku.
5. **`research/rencana-uji-keterbacaan.md:87`** — "sesudah amandemen dua bahasa menjadi tiga bahasa disetujui Ahmad"; amandemen sudah diterapkan. Usulan: ubah menjadi pernyataan selesai.

## 4. Sisa bunyi basi

Bersih di dokumen berlaku: dokumen terkunci, instrumen, vignette, indeks, lab tidak memuat IDAQ-short sebagai sebutan berlaku, dua bahasa sebagai desain berlaku, atau bonus sebagai outcome; kemunculannya di sana adalah riwayat amandemen yang dinyatakan terbuka. `ringkasan-13-keputusan-praregistrasi.md` memuat bonus/dua bahasa sebagai pilihan historis dengan jawaban tercatat di tabel akhir — sah, walau baris "Status: menghalangi unggah" per keputusan kini terbaca basi tanpa penanda terjawab di tiap butir (kepala dokumen sudah menyatakannya terjawab).

Bunyi basi yang masih tampil sebagai berlaku, semuanya di berkas tergantikan:

1. **`research/draf-praregistrasi-p1-p2.md`** — kepala "draf siap unggah" padahal 12 tanda [KEPUTUSAN AHMAD] masih terbuka di dalamnya (:14–18, :47, :51–55, :66, :90, :93); outcome bonus nyata (:16, :64, :72, :97); IDAQ-short (:70, :88); Holm belum diputuskan (:90). Berkas ini tergantikan dokumen terkunci; tanpa penanda tergantikan di kepalanya, pembaca bisa mengira ini draf yang menunggu unggah.
2. **`research/protokol-uji-p1-p2.md`** — kepala "protokol siap pra-registrasi"; outcome bonus (:40, :70, :85–86); IDAQ-short (:44, :95); keputusan desain tersisa dinyatakan belum dikunci (:5).
3. **`research/p1p2-study-design.md`** — desain awal: N≈700 empat lengan (:27), bonus proxy (:25, :44), IDAQ-short (:23). Sah sebagai sejarah desain, tetapi tidak ada penanda di berkas bahwa desain berlaku kini lima lengan tiga bahasa N≈875 tanpa bonus.
4. **`research/perbaikan-tiga-celah-haff.md:86`** — "index, alokasi bonus" sebagai bacaan P1; konteksnya penjelasan historis perbaikan, outcome bonus sudah dicabut Keputusan 4c. Layak diberi catatan kaki satu baris.
5. **`research/draf-artikel-ukhuwwah.md:108`** — menyebut desain empat lengan dan IDAQ-short dari desain awal; artikel draf, perlu diselaraskan bila artikel dilanjutkan.

Usulan perbaikan menyeluruh untuk §4: tambahkan satu baris penanda tergantikan bertanggal di kepala ketiga berkas pertama ("Tergantikan oleh praregistrasi-p1-p2-terkunci.md per 2026-12-11; bunyi bonus/IDAQ-short/keputusan terbuka di bawah adalah rancangan awal"), tanpa mengubah substansi historisnya. Itu menutup hampir semua drift audit ini dalam satu suntingan kecil.

## Kesimpulan

Tidak ada tautan rusak dan tidak ada inkonsistensi pada permukaan status utama. Drift yang ada adalah berkas tergantikan yang belum ditandai tergantikan, indeks yang tertinggal tujuh berkas, dan tiga permukaan satu-langkah-tertinggal (s8next lab, UNRESOLVED_QUESTIONS VER-041, baris Holm paket OSF). Semuanya perbaikan redaksional kecil; tidak ada yang mengubah klaim riset.
