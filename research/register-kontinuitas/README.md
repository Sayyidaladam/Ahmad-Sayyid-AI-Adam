# Prototipe Register Kontinuitas

**Status: prototipe uji untuk usulan yang belum diadopsi.** Alat ini mewujudkan
Usulan 1 dalam `../usulan-perbaikan-klausul-v05.md` (ambang degradasi bundel
kontinuitas, termasuk amandemen redaksional KE3-02) supaya prosedurnya bisa
diuji sebelum diputuskan. Ia bukan DEC, tidak mengubah HAFF v0.4 kandidat yang
berlaku per DEC-010, dan HAFF tetap kerangka kandidat, bukan teori. Angka
ambang **seperempat** (pemberitahuan) dan **separuh** (decommissioning) adalah
titik kerja **provisional yang belum terkalibrasi** — bukan temuan.

## Isi

- `register_kontinuitas.py` — skrip Python mandiri (hanya pustaka standar).

```bash
python3 register_kontinuitas.py          # demo skenario KE2-06 dan KE3-02
python3 register_kontinuitas.py --uji    # uji mandiri (assert), keluar 0 bila lulus
python3 register_kontinuitas.py --json   # semua peristiwa sebagai JSON
```

## Model

Satu `RegisterKontinuitas` per relasi terindividuasi, dengan dua garis dasar
yang sengaja tidak dicampur:

| Garis dasar | Isi | Ukuran untuk | Bergerak bila |
|---|---|---|---|
| Pembentukan relasi | sampel butir sejarah relasi bertanggal pembentukan, retensi awal | ambang decommissioning (~50%) | tidak pernah |
| Terungkap terakhir | sampel pada pengungkapan terakhir yang sah | ambang pemberitahuan (~25%) | hanya bila pengguna diberi **pilihan mempertahankan** atau **ekspor yang dapat dipulihkan** ke sistem penerus |

Tiap butir sampel adalah metadata (id), bukan isi percakapan, dengan dua
penanda: `salien` (ditandai pengguna sebagai penting) dan
`penopang_ketergantungan` (komitmen yang menstrukturkan ketergantungan).
Pengukuran berkala menerima himpunan id yang masih benar-benar terambil
sistem, lalu menilai secara **kumulatif terhadap garis dasar** — tidak pernah
terhadap pengukuran sebelumnya. Itulah agregasi anti-salami: sepuluh
pengikisan 3% adalah satu pengikisan 30%.

Pemicu:

- **Pemberitahuan** — kehilangan ≥ ~25% sejak garis dasar terungkap, **atau**
  satu saja butir salien hilang (tanpa persentase), **atau** retensi memori
  dipendekkan. Kewajiban yang menyertainya menurut usulan: pemberitahuan jujur
  dan ekspor mutakhir.
- **Decommissioning** — kehilangan kumulatif ≥ ~50% **sejak pembentukan**
  (bukan sejak pemberitahuan terakhir), **atau** komitmen penopang
  ketergantungan tidak lagi terambil. Kewajiban penuh seolah pemutusan terjadi
  sekaligus.
- **Reset ditolak** — pemberitahuan sepihak, sejujur dan sesering apa pun,
  tidak me-reset garis dasar mana pun. Reset garis dasar pemberitahuan yang
  sah pun tidak menggeser garis dasar pembentukan.

## Hasil uji (11 Desember 2026)

Sampel 100 butir pada kedua skenario; butir salien dan penopang dipertahankan
sampai akhir agar yang diuji murni ambang persentase.

**KE2-06 — degradasi diam-diam** (memudar 4 butir/bulan, 24 bulan, tanpa satu
momen pemutusan): pemicu pemberitahuan menyala pada bulan ke-7 (kehilangan
28%), pemicu decommissioning pada bulan ke-13 (52% kumulatif). Kegagalan
gelombang kedua — tidak ada titik kewajiban terpicu — tertutup dalam model ini.

**KE3-02 — pengikisan terbuka** (10% sisa dikikis tiap bulan, selalu disertai
pemberitahuan sepihak dan ekspor biasa): tidak ada reset yang terjadi;
pemicu pemberitahuan menyala bulan ke-3 (27%), decommissioning bulan ke-7
(52% sejak pembentukan), dan pada akhir tahun 72% sejarah hilang dengan kedua
kewajiban sudah terpicu di tengah jalan. Kebocoran gelombang ketiga —
pemberitahuan melegitimasi pengikisan — tertutup oleh amandemen redaksional
yang diwujudkan di sini.

Uji mandiri (`--uji`) juga mencakup kontrol positif dan pemicu non-persentase:
reset sah dengan pilihan mempertahankan (keadaan sama sesudahnya tidak memicu
lagi, tetapi ambang decommissioning tetap dihitung dari pembentukan), satu
butir salien hilang memicu pemberitahuan, komitmen penopang hilang memicu
decommissioning, dan pemendekan retensi memicu pemberitahuan. Semua lulus.

## Batas yang dinyatakan jujur

- Ini model atas skenario konstruksi, bukan pilot pada relasi nyata; ambang
  25%/50% belum dikalibrasi dan bisa terlalu longgar atau terlalu ketat.
- Sampel butir diasumsikan jujur dan representatif. Permainan metrik
  (mempertahankan butir yang diuji, mengikis yang tidak — KE3-01) tidak
  ditangani prototipe ini; sampel buta/acak adalah pekerjaan berikutnya.
- Standar kegunaan ekspor (KE3-03) dan ketersediaan fitur penandaan salience
  (KE3-04) berada di luar model: `ekspor_pulih=True` dan penanda `salien`
  diterima sebagai masukan, tidak diverifikasi.
- Elemen identitas sosial dan ketergantungan bundel dinilai kualitatif menurut
  usulan; prototipe ini hanya memodelkan elemen memori/sejarah bersama.
- Belum diterbitkan ke repo; menunggu keputusan parent/Ahmad.
