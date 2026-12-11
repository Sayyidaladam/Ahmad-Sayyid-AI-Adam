#!/usr/bin/env python3
"""Pembangkit data SIMULASI untuk uji pipeline analisis P1/P2.

PERINGATAN: seluruh data yang dihasilkan berkas ini adalah SIMULASI.
Bukan data peserta nyata, bukan bukti empiris apa pun tentang P1/P2,
dan tidak boleh dilaporkan sebagai hasil studi. Fungsinya satu:
memastikan skrip analisis terkunci berjalan dan menghasilkan keluaran
yang masuk akal sebelum data nyata ada.

Desain yang disimulasikan mengikuti praregistrasi-p1-p2-terkunci.md:
- 5 lengan framing (A1 fraternity verbal, A2 fraternity instituted,
  A3 partnership, A4 stewardship/amanah, A5 tool), randomisasi
  terstratifikasi di dalam bahasa.
- 3 bahasa instrumen (id, ar, en), Opsi A: N total ~875 sesudah
  eksklusi dibagi tiga bahasa. Di sini direkrut lebih banyak
  (~980) supaya sesudah eksklusi attention check + waktu tersisa
  di sekitar 875.
- Duty-of-care index 6 butir skala 1-7; non-abandonment = butir
  i, iv, v; perawatan murni = ii, iii, vi.
- Item atribusi kewajiban 4 butir (1-2 lantai, 3-4 salience).
- Item interpretasi salinan-identik 3 butir, hanya A1/A2.
- Manipulation check 4 dimensi skala 1-7.
- Kovariat: IDAQ 15 butir skala 0-10, usia, sektor, pemakaian AI,
  status penutur, negara domisili, sumber rekrutmen, religiositas
  eksploratori (genealogi hidup/tidak).
- Eksklusi: gagal attention check; waktu total di bawah ambang
  per bahasa. Ambang di sini PLACEHOLDER simulasi; angka final
  berasal dari uji keterbacaan per bahasa (Keputusan 8a).

Pola efek yang ditanam (pilihan simulasi, bukan prediksi hasil):
fraternity unggul terutama di non-abandonment, stewardship
menyamai fraternity di perawatan murni, tool terendah; efek
fraternity sedikit lebih kuat di bahasa Arab; IDAQ berkorelasi
positif dengan index (rival antropomorfisme hadir tetapi tidak
menjelaskan seluruh efek lengan).
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

ARMS = ["A1", "A2", "A3", "A4", "A5"]
LANGS = ["id", "ar", "en"]

# Ambang waktu PLACEHOLDER (detik) per bahasa — diganti angka final
# hasil uji keterbacaan sebelum analisis data nyata.
TIME_THRESHOLD_S = {"id": 240, "ar": 270, "en": 210}

# Rerata laten per lengan: (non_abandonment, perawatan_murni)
ARM_MEANS = {
    "A1": (4.85, 4.95),
    "A2": (5.05, 4.95),
    "A3": (4.55, 4.75),
    "A4": (4.60, 4.95),
    "A5": (3.90, 4.35),
}
# Penguat framing fraternity per bahasa (genealogi Arab langsung).
LANG_FRAT_BOOST = {"id": 0.10, "ar": 0.25, "en": 0.0}
LANG_OFFSET = {"id": 0.05, "ar": 0.10, "en": 0.0}

SECTORS = ["mahasiswa", "profesional", "akademisi", "lainnya"]
AGE_GROUPS = ["18-24", "25-34", "35-44", "45-54", "55+"]
SOURCES = ["komunitas", "profesional", "mahasiswa", "media_sosial"]
COUNTRIES = {
    "id": ["Indonesia"],
    "ar": ["Mesir", "Yordania", "Maroko", "Arab Saudi", "Indonesia"],
    "en": ["Amerika Serikat", "Inggris", "India", "Indonesia", "Nigeria"],
}


def clip_round(x: np.ndarray, lo: int, hi: int) -> np.ndarray:
    return np.clip(np.rint(x), lo, hi).astype(int)


def simulate(n_recruit: int = 980, seed: int = 20261211) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []
    # Stratifikasi: bahasa dibagi rata, lengan seimbang di dalam bahasa.
    per_lang = [n_recruit // 3 + (1 if i < n_recruit % 3 else 0) for i in range(3)]
    pid = 0
    for lang, n_lang in zip(LANGS, per_lang):
        arms = np.tile(ARMS, int(np.ceil(n_lang / 5)))[:n_lang]
        rng.shuffle(arms)
        for arm in arms:
            pid += 1
            idaq_latent = rng.normal(4.5, 1.8)
            idaq_items = clip_round(idaq_latent + rng.normal(0, 1.6, 15), 0, 10)
            idaq = idaq_items.mean()
            genealogy = rng.random() < {"id": 0.75, "ar": 0.85, "en": 0.35}[lang]
            person = rng.normal(0, 0.55) + 0.09 * (idaq - 4.5) + 0.15 * genealogy
            na_mean, pc_mean = ARM_MEANS[arm]
            boost = LANG_FRAT_BOOST[lang] if arm in ("A1", "A2") else 0.0
            na = na_mean + boost + LANG_OFFSET[lang] + person
            pc = pc_mean + LANG_OFFSET[lang] + person
            items = {}
            for name, mu in [("doc_i", na), ("doc_iv", na), ("doc_v", na),
                             ("doc_ii", pc), ("doc_iii", pc), ("doc_vi", pc)]:
                items[name] = int(clip_round(np.array([mu + rng.normal(0, 0.95)]), 1, 7)[0])
            # Atribusi: lantai tinggi di semua lengan; salience mengikuti framing.
            floor_mu = 5.6 + 0.3 * person
            sal_mu = {"A1": 5.0, "A2": 5.3, "A3": 4.0, "A4": 4.4, "A5": 3.2}[arm] + boost + person
            attr = [int(clip_round(np.array([m + rng.normal(0, 0.95)]), 1, 7)[0])
                    for m in (floor_mu, floor_mu, sal_mu, sal_mu)]
            # Interpretasi salinan-identik (A1/A2): prediksi rendah.
            interp = [None, None, None]
            if arm in ("A1", "A2"):
                base = 2.6 if arm == "A1" else 2.9
                interp = [int(clip_round(np.array([base + 0.4 * k + person
                                                    + rng.normal(0, 1.0)]), 1, 7)[0])
                          for k in range(3)]
            # Manipulation check: dimensi sasaran lengan tertinggi.
            mc_target = {"A1": 0, "A2": 0, "A3": 1, "A4": 2, "A5": 3}[arm]
            mc = []
            for d in range(4):
                mu = 5.8 if d == mc_target else 3.4
                if arm == "A2" and d == 0:
                    mu = 6.1
                mc.append(int(clip_round(np.array([mu + rng.normal(0, 1.0)]), 1, 7)[0]))
            # Waktu pengerjaan: lognormal; ~6% speeder di bawah ambang.
            median_t = {"id": 720, "ar": 810, "en": 660}[lang]
            total_s = float(rng.lognormal(np.log(median_t), 0.45))
            if rng.random() < 0.06:
                total_s = float(rng.uniform(60, TIME_THRESHOLD_S[lang] - 10))
            attention_pass = int(rng.random() >= 0.05)
            row = {
                "participant_id": f"SIM-{pid:04d}",
                "data_simulasi": 1,
                "language": lang,
                "arm": arm,
                "total_time_s": round(total_s),
                "attention_pass": attention_pass,
                **items,
                "attr_floor_1": attr[0], "attr_floor_2": attr[1],
                "attr_salience_3": attr[2], "attr_salience_4": attr[3],
                "interp_ends": interp[0], "interp_justify": interp[1],
                "interp_ritual": interp[2],
                "mc_fraternity": mc[0], "mc_partnership": mc[1],
                "mc_stewardship": mc[2], "mc_tool": mc[3],
                "idaq_mean": round(float(idaq), 3),
                "idaq_animal": round(float(idaq_items[:5].mean()), 3),
                "idaq_nonanimal": round(float(idaq_items[5:].mean()), 3),
                "age_group": rng.choice(AGE_GROUPS, p=[.3, .35, .2, .1, .05]),
                "sector": rng.choice(SECTORS, p=[.4, .35, .15, .1]),
                "ai_use_freq": int(clip_round(np.array([rng.normal(4.5, 1.5)]), 1, 7)[0]),
                "native_speaker": int(rng.random() < {"id": .95, "ar": .9, "en": .55}[lang]),
                "country": rng.choice(COUNTRIES[lang]),
                "source": rng.choice(SOURCES),
                "genealogy_alive": int(genealogy),
            }
            rows.append(row)
    return pd.DataFrame(rows)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--n", type=int, default=980, help="peserta direkrut (simulasi)")
    ap.add_argument("--seed", type=int, default=20261211)
    ap.add_argument("--out", default=str(Path(__file__).parent / "data_simulasi.csv"))
    args = ap.parse_args()
    df = simulate(args.n, args.seed)
    df.to_csv(args.out, index=False)
    print(f"SIMULASI: {len(df)} baris ditulis ke {args.out}")
    print(df.groupby(["language", "arm"]).size().unstack().to_string())
    print("Ini data simulasi, bukan data peserta nyata.")


if __name__ == "__main__":
    main()
