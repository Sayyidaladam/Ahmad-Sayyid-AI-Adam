#!/usr/bin/env python3
"""Ubah ekspor LimeSurvey (CSV, kode pertanyaan sebagai kepala kolom) menjadi
skema 33 kolom pipeline analisis (analisis/analisis_p1p2.py).

Pakai: python3 limesurvey_ke_pipeline.py ekspor_id.csv id keluaran.csv
       (gabungkan tiga bahasa dengan menjalankan per berkas lalu concat,
        atau beri beberapa pasangan berkas:bahasa)

Catatan jujur:
- participant_id dibuat dari id respons LimeSurvey dengan awalan bahasa;
  data_simulasi=0 (data nyata kelak; untuk uji teknis dummy tandai manual).
- arm dari arm_rand (1..5 -> A1..A5). Randomisasi berkas .lss adalah acak
  murni rand(1,5), BUKAN blok seimbang; lihat README.
- total_time_s dari kolom timings LimeSurvey bila diekspor (interviewtime
  atau jumlah grouptime*); bila tidak ada, kosong dan eksklusi waktu tidak
  dapat diverifikasi.
- attention_pass = 1 bila attention == 3.
- idaq_mean prorata >=12/15; idaq_animal/nonanimal HANYA benar sesudah
  IDAQ_ANIMAL diisi nomor butir hewan yang sebenarnya sesudah izin tertulis
  dan bunyi butir ditempel. Selama penanda tempat, keduanya kosong.
- genealogy_alive = 1 bila genealogy >= 5, 0 bila <= 3, kosong bila 4/kosong
  (ambang usulan, perlu konfirmasi kolaborator).
- source dari src (panel integration); kosong -> unknown.
"""
import csv
import sys

IDAQ_ANIMAL = []  # TODO sesudah izin: mis. [3, 7, ...] nomor butir hewan 1..15

PIPELINE_COLS = ["participant_id", "data_simulasi", "language", "arm",
    "total_time_s", "attention_pass", "doc_i", "doc_iv", "doc_v", "doc_ii",
    "doc_iii", "doc_vi", "attr_floor_1", "attr_floor_2", "attr_salience_3",
    "attr_salience_4", "interp_ends", "interp_justify", "interp_ritual",
    "mc_fraternity", "mc_partnership", "mc_stewardship", "mc_tool",
    "idaq_mean", "idaq_animal", "idaq_nonanimal", "age_group", "sector",
    "ai_use_freq", "native_speaker", "country", "source", "genealogy_alive"]

def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None

def prorata(vals, minimum):
    vals = [v for v in vals if v is not None]
    return round(sum(vals) / len(vals), 3) if len(vals) >= minimum else ""

def convert(row, lang):
    arm_n = num(row.get("arm_rand"))
    arm = f"A{int(arm_n)}" if arm_n in (1, 2, 3, 4, 5) else ""
    total = num(row.get("interviewtime"))
    if total is None:
        parts = [num(v) for k, v in row.items() if k.startswith("grouptime")]
        parts = [p for p in parts if p is not None]
        total = sum(parts) if parts else None
    idaq = [num(row.get(f"idaq_idaq_{i:02d}")) for i in range(1, 16)]
    if all(v is None for v in idaq):  # kepala kolom alternatif idaq_01..
        idaq = [num(row.get(f"idaq_{i:02d}")) for i in range(1, 16)]
    animal = nonanimal = ""
    if IDAQ_ANIMAL:
        animal = prorata([idaq[i - 1] for i in IDAQ_ANIMAL], 4)
        nonanimal = prorata([idaq[i - 1] for i in range(1, 16)
                             if i not in IDAQ_ANIMAL], 8)
    gen = num(row.get("genealogy"))
    genealogy_alive = "" if gen is None or gen == 4 else (1 if gen >= 5 else 0)
    out = {c: "" for c in PIPELINE_COLS}
    out.update(
        participant_id=f"{lang}-{row.get('id', '')}",
        data_simulasi=0, language=lang, arm=arm,
        total_time_s="" if total is None else int(total),
        attention_pass=1 if num(row.get("attention")) == 3 else 0,
        idaq_mean=prorata(idaq, 12), idaq_animal=animal,
        idaq_nonanimal=nonanimal,
        age_group=row.get("age_group", ""), sector=row.get("sector", ""),
        ai_use_freq=row.get("ai_use_freq", ""),
        native_speaker=row.get("native_speaker", ""),
        country=row.get("country", ""),
        source=row.get("src") or "unknown",
        genealogy_alive=genealogy_alive)
    for c in PIPELINE_COLS:
        if c.startswith(("doc_", "attr_", "interp_", "mc_")):
            parent = c.split("_")[0]
            out[c] = row.get(f"{parent}_{c}", row.get(c, ""))
    return out

def main(argv):
    if len(argv) < 4 or len(argv) % 2 == 1:
        print(__doc__)
        return 2
    pairs = [(argv[i], argv[i + 1]) for i in range(1, len(argv) - 1, 2)]
    outpath = argv[-1]
    rows = []
    for path, lang in pairs:
        with open(path, newline="", encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                rows.append(convert(row, lang))
    with open(outpath, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=PIPELINE_COLS)
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} baris -> {outpath}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
