# Pipeline Analisis P1/P2 — Teruji Data Simulasi

Skrip analisis terkunci untuk studi P1/P2, ditulis dan diuji
**sebelum data nyata ada**, sesuai rencana analisis
`../praregistrasi-p1-p2-terkunci.md` §7. Tujuannya memastikan
analisis bisa dijalankan apa adanya begitu data terkumpul, dan
penyimpangan apa pun sesudahnya tercatat sebagai eksploratori.

> **Peringatan.** `data_simulasi.csv` dan semua keluaran di
> `hasil/` berasal dari **data simulasi**. Bukan data peserta,
> bukan bukti empiris, dan tidak boleh dikutip sebagai hasil
> studi. P1/P2 tetap UNTESTED.

## Cara jalan

```bash
cd analisis/
python3 simulasi_data.py      # menulis data_simulasi.csv (980 baris)
python3 analisis_p1p2.py      # ringkasan ke stdout, CSV ke hasil/
```

Dependensi: Python 3, `numpy`, `pandas`, `scipy` (distribusi t/F).
`statsmodels` tidak tersedia di lingkungan ini dan tidak dipakai;
OLS, galat baku klasik, kontras, dan koreksi Holm dihitung
langsung. Untuk data nyata:

```bash
python3 analisis_p1p2.py --data data_nyata.csv --outdir hasil_nyata/
```

Kolom yang wajib ada mengikuti keluaran `simulasi_data.py`:
`language` (id/ar/en), `arm` (A1–A5), `total_time_s`,
`attention_pass` (1/0), butir `doc_i`…`doc_vi`,
`attr_floor_1/2`, `attr_salience_3/4`, `interp_ends/justify/ritual`
(kosong di luar A1/A2), `mc_fraternity/partnership/stewardship/tool`,
`idaq_mean`, dan kovariat demografi.

## Yang dijalankan (terkunci §7)

1. **Eksklusi**: gagal attention check; waktu total di bawah
   ambang per bahasa. Ambang di skrip adalah **placeholder**
   (id 240 dtk, ar 270, en 210) — ganti dengan angka final hasil
   uji keterbacaan per bahasa (Keputusan 8a) sebelum data nyata
   disentuh.
2. **Skor**: duty-of-care index 6 butir; non-abandonment
   (i, iv, v); perawatan murni (ii, iii, vi); atribusi lantai
   (butir 1–2) vs salience (3–4).
3. **Model utama gabungan**: OLS outcome ~ lengan + bahasa
   (faktor tetap tiga taraf) + IDAQ terpusat. Keluarga kontras
   terencana C1–C8 dengan koreksi **Holm**:
   C1 A1−A3 index (P1); C2 A2−A1 non-abandonment (DEC-006);
   C3/C4 fraternity gabungan − A3 pada non-abandonment/perawatan
   murni; C5/C6 fraternity − A4 pada dua dimensi itu;
   C7/C8 interaksi dimensi × lengan vs A4/A3 (uji P2 sebenarnya,
   dihitung dari selisih skor dimensi per peserta).
4. **Model pembanding tanpa IDAQ**: efek yang hilang sesudah
   penyesuaian antropomorfisme dilaporkan sebagai kemenangan
   rival (§7).
5. **Eksploratori, di luar keluarga Holm**: kontras per bahasa
   (kuasa rendah, Opsi A — hasil nol per bahasa bukan bukti
   ketiadaan efek), uji F interaksi lengan × bahasa, atribusi,
   interpretasi salinan-identik, manipulation check per bahasa,
   interaksi fraternity × genealogi-hidup.

## Hasil uji simulasi (11 Des 2026)

Data simulasi menanam pola yang diprediksi kerangka pada orde
efek terkecil berarti (d ≈ 0,30): fraternity unggul terutama di
non-abandonment, stewardship menyamai di perawatan murni, lantai
atribusi tinggi di semua lengan, interpretasi salinan-identik
rendah. Pipeline memulihkan pola itu: dari 980 direkrut, 854
dianalisis sesudah eksklusi; C1 d = 0,46 (p Holm < 0,001),
C5 d = 0,51, C6 tidak signifikan (sesuai tanaman: stewardship
menyamai perawatan murni), C7 interaksi dimensi d = 0,36
(p Holm = 0,001), C2 A2−A1 kecil dan tidak signifikan pada
tanaman efek 0,20 poin — pipeline tidak mengarang signifikansi.
Ini hanya membuktikan skripnya jalan dan arahnya benar, bukan
apa-apa tentang dunia.

## Batas dan yang harus diputuskan sebelum unggah

- Susunan persis keluarga Holm C1–C8 adalah operasionalisasi §7
  butir pertama oleh skrip ini; konfirmasi bersama kolaborator
  pendamping dan kunci di pra-registrasi sebelum unggah OSF.
- Ambang waktu placeholder wajib diganti angka uji keterbacaan.
- Galat baku klasik OLS; bila kolaborator menghendaki galat baku
  robust (HC3) atau model ordinal, itu keputusan pra-unggah,
  bukan pasca-data.
- Kovariat selain bahasa dan IDAQ (usia, sektor, pemakaian AI,
  status penutur, sumber) dicatat dan tersedia di data, tetapi
  model utama terkunci hanya menyesuaikan bahasa + IDAQ sesuai
  §7; penyesuaian tambahan bersifat sensitivitas/eksploratori.
- Reliabilitas IDAQ dan index per bahasa belum dihitung skrip
  ini; tambahkan sebelum unggah bila dinyatakan di pra-registrasi.
