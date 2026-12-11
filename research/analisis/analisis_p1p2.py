#!/usr/bin/env python3
"""Analisis terkunci P1/P2 sesuai praregistrasi-p1-p2-terkunci.md §7.

Menjalankan, berurutan:
1. Eksklusi terkunci: gagal attention check; waktu total di bawah
   ambang per bahasa (PLACEHOLDER di bawah — ganti angka final hasil
   uji keterbacaan per bahasa sebelum menyentuh data nyata).
2. Skor: duty-of-care index (6 butir), subskala non-abandonment
   (i, iv, v), perawatan murni (ii, iii, vi); atribusi lantai vs
   salience; interpretasi salinan-identik (A1/A2).
3. Model utama gabungan: OLS outcome ~ lengan + bahasa (faktor
   tetap) + IDAQ terpusat. Keluarga Holm adalah tiga kontras
   primer, satu per klaim terkunci (amandemen keluarga Holm
   2026-12-11, menggantikan keluarga delapan C1-C8 rancangan awal
   yang kuasanya pada d=0,30 turun ke ~0,53):
     PR1 fraternity(A1+A2)/2-A3 pada index        (P1)
     PR2 interaksi dimensi frat vs A4: C5-C6      (P2)
     PR3 A2-A1 pada non-abandonment               (DEC-006)
   Kontras lain sekunder/eksploratori, dilaporkan dengan CI dan
   p mentah berlabel eksploratori, tanpa klaim konfirmatori:
     C1 A1-A3 index; C1b A2-A3 index
     C3 fraternity-A3 non-abandonment
     C4 fraternity-A3 perawatan murni
     C5 fraternity-A4 non-abandonment
     C6 fraternity-A4 perawatan murni
     C8 interaksi dimensi: C3-C4    (P2 vs partnership)
4. Model tanpa penyesuaian IDAQ sebagai pembanding (rival
   antropomorfisme: efek yang hilang sesudah penyesuaian =
   kemenangan rival, §7).
5. Eksploratori di luar keluarga Holm: hasil per bahasa,
   interaksi lengan x bahasa, atribusi, interpretasi,
   manipulation check per bahasa, religiositas/genealogi.

Dependensi: numpy, pandas, scipy (distribusi t/F). Tanpa
statsmodels: OLS dan galat baku klasik dihitung langsung.
Keluaran: ringkasan teks ke stdout + CSV di folder hasil/.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

# PLACEHOLDER — angka final dari uji keterbacaan per bahasa (8a).
TIME_THRESHOLD_S = {"id": 240, "ar": 270, "en": 210}
ARMS = ["A1", "A2", "A3", "A4", "A5"]
LANGS = ["id", "ar", "en"]
DOC_ITEMS = ["doc_i", "doc_ii", "doc_iii", "doc_iv", "doc_v", "doc_vi"]
NA_ITEMS = ["doc_i", "doc_iv", "doc_v"]
PC_ITEMS = ["doc_ii", "doc_iii", "doc_vi"]


# ---------- OLS kecil ----------
class OLS:
    def __init__(self, X: np.ndarray, y: np.ndarray, names: list[str]):
        self.names = names
        self.beta, *_ = np.linalg.lstsq(X, y, rcond=None)
        resid = y - X @ self.beta
        self.df = len(y) - X.shape[1]
        self.sigma2 = float(resid @ resid) / self.df
        self.cov = self.sigma2 * np.linalg.inv(X.T @ X)
        self.resid_sd = float(np.sqrt(self.sigma2))

    def contrast(self, weights: dict[str, float]) -> dict:
        c = np.array([weights.get(n, 0.0) for n in self.names])
        est = float(c @ self.beta)
        se = float(np.sqrt(c @ self.cov @ c))
        t = est / se
        p = float(2 * stats.t.sf(abs(t), self.df))
        crit = float(stats.t.ppf(0.975, self.df))
        return {"est": est, "se": se, "t": t, "p": p,
                "ci_lo": est - crit * se, "ci_hi": est + crit * se,
                "d": est / self.resid_sd}


def design(df: pd.DataFrame, adjust_idaq: bool = True,
           interaction: bool = False) -> tuple[np.ndarray, list[str]]:
    cols, names = [np.ones(len(df))], ["const"]
    for arm in ARMS[1:]:
        cols.append((df.arm == arm).astype(float).to_numpy()); names.append(arm)
    for lang in LANGS[1:]:
        cols.append((df.language == lang).astype(float).to_numpy())
        names.append(f"lang_{lang}")
    if interaction:
        for arm in ARMS[1:]:
            for lang in LANGS[1:]:
                cols.append(((df.arm == arm) & (df.language == lang))
                            .astype(float).to_numpy())
                names.append(f"{arm}x{lang}")
    if adjust_idaq:
        cols.append((df.idaq_mean - df.idaq_mean.mean()).to_numpy())
        names.append("idaq_c")
    return np.column_stack(cols), names


def arm_weights(spec: dict[str, float]) -> dict[str, float]:
    """Bobot rerata lengan -> bobot koefisien (A1 = acuan)."""
    out: dict[str, float] = {}
    for arm, w in spec.items():
        if arm != "A1":
            out[arm] = out.get(arm, 0.0) + w
        # A1 terserap konstanta; selisih antar-lengan tetap benar
        # selama jumlah bobot = 0.
    assert abs(sum(spec.values())) < 1e-9, "kontras harus berjumlah nol"
    return out


FRAT = {"A1": 0.5, "A2": 0.5}


def minus(a: dict, b: dict) -> dict:
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0.0) - v
    return out


def holm(pvals: list[float]) -> list[float]:
    m = len(pvals)
    order = np.argsort(pvals)
    adj = np.empty(m)
    running = 0.0
    for rank, idx in enumerate(order):
        running = max(running, (m - rank) * pvals[idx])
        adj[idx] = min(running, 1.0)
    return adj.tolist()


# ---------- langkah analisis ----------
def load_and_exclude(path: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    df = pd.read_csv(path)
    if "data_simulasi" in df and df.data_simulasi.eq(1).all():
        print("*** DATA SIMULASI — bukan data peserta nyata ***\n")
    keep = (df.attention_pass == 1) & df.apply(
        lambda r: r.total_time_s >= TIME_THRESHOLD_S[r.language], axis=1)
    report = pd.DataFrame({
        "direkrut": df.groupby("language").size(),
        "gugur_attention": df[df.attention_pass != 1].groupby("language").size(),
        "gugur_waktu": df[df.apply(
            lambda r: r.total_time_s < TIME_THRESHOLD_S[r.language], axis=1)
        ].groupby("language").size(),
        "dianalisis": df[keep].groupby("language").size(),
    }).fillna(0).astype(int)
    out = df[keep].copy()
    out["doc_index"] = out[DOC_ITEMS].mean(axis=1)
    out["non_abandonment"] = out[NA_ITEMS].mean(axis=1)
    out["pure_care"] = out[PC_ITEMS].mean(axis=1)
    out["attr_floor"] = out[["attr_floor_1", "attr_floor_2"]].mean(axis=1)
    out["attr_salience"] = out[["attr_salience_3", "attr_salience_4"]].mean(axis=1)
    return out, report


def planned_contrasts(df: pd.DataFrame, adjust: bool) -> pd.DataFrame:
    models = {}
    for outcome in ["doc_index", "non_abandonment", "pure_care"]:
        X, names = design(df, adjust_idaq=adjust)
        models[outcome] = OLS(X, df[outcome].to_numpy(), names)
    # (label, keluarga, outcome, bobot lengan)
    specs = [
        ("PR1 frat(A1+A2)/2-A3 index (P1)", "primer", "doc_index",
         minus(FRAT, {"A3": 1})),
        ("PR3 A2-A1 non-abandonment (DEC-006)", "primer",
         "non_abandonment", {"A2": 1, "A1": -1}),
        ("C1 A1-A3 index", "sekunder", "doc_index", {"A1": 1, "A3": -1}),
        ("C1b A2-A3 index", "sekunder", "doc_index", {"A2": 1, "A3": -1}),
        ("C3 frat-A3 non-abandonment", "sekunder", "non_abandonment",
         minus(FRAT, {"A3": 1})),
        ("C4 frat-A3 perawatan murni", "sekunder", "pure_care",
         minus(FRAT, {"A3": 1})),
        ("C5 frat-A4 non-abandonment", "sekunder", "non_abandonment",
         minus(FRAT, {"A4": 1})),
        ("C6 frat-A4 perawatan murni", "sekunder", "pure_care",
         minus(FRAT, {"A4": 1})),
    ]
    rows = []
    for label, keluarga, outcome, spec in specs:
        r = models[outcome].contrast(arm_weights(spec))
        rows.append({"kontras": label, "keluarga": keluarga, **r})
    # Interaksi dimensi x lengan: selisih kontras antar-outcome.
    # Galat baku lewat model selisih skor per peserta (setara dan sah
    # karena kedua subskala diukur pada peserta yang sama).
    df = df.assign(dim_diff=df.non_abandonment - df.pure_care)
    X, names = design(df, adjust_idaq=adjust)
    m = OLS(X, df.dim_diff.to_numpy(), names)
    for label, keluarga, spec in [
            ("PR2 interaksi dimensi frat vs A4 (P2)", "primer",
             minus(FRAT, {"A4": 1})),
            ("C8 interaksi dimensi frat vs A3", "sekunder",
             minus(FRAT, {"A3": 1}))]:
        rows.append({"kontras": label, "keluarga": keluarga,
                     **m.contrast(arm_weights(spec))})
    out = pd.DataFrame(rows)
    # Holm hanya atas keluarga primer tiga kontras (amandemen
    # 2026-12-11); sekunder p mentah berlabel eksploratori.
    out["p_holm_primer"] = np.nan
    primer = out.keluarga == "primer"
    out.loc[primer, "p_holm_primer"] = holm(out.loc[primer, "p"].tolist())
    order = {"PR1": 0, "PR2": 1, "PR3": 2}
    out["_urut"] = out.kontras.str.split().str[0].map(
        lambda k: order.get(k, 3))
    return out.sort_values(["_urut", "kontras"]).drop(columns="_urut") \
              .reset_index(drop=True)


def fmt(df: pd.DataFrame) -> str:
    return df.round(3).to_string(index=False)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    here = Path(__file__).parent
    ap.add_argument("--data", default=str(here / "data_simulasi.csv"))
    ap.add_argument("--outdir", default=str(here / "hasil"))
    args = ap.parse_args()
    outdir = Path(args.outdir); outdir.mkdir(exist_ok=True)

    df, excl = load_and_exclude(args.data)
    print("== Eksklusi terkunci per bahasa ==")
    print(excl.to_string())
    print(f"\nN dianalisis = {len(df)}; per lengan:")
    print(df.groupby(['language', 'arm']).size().unstack().to_string())
    excl.to_csv(outdir / "eksklusi.csv")

    print("\n== Rerata outcome per lengan (gabungan) ==")
    means = df.groupby("arm")[["doc_index", "non_abandonment", "pure_care",
                               "attr_floor", "attr_salience", "idaq_mean"]].mean()
    print(means.round(3).to_string())
    means.to_csv(outdir / "rerata_per_lengan.csv")

    for adjust, label in [(True, "utama: + bahasa + IDAQ"),
                          (False, "pembanding: + bahasa, tanpa IDAQ")]:
        res = planned_contrasts(df, adjust)
        print(f"\n== Kontras primer (Holm m=3) dan sekunder "
              f"(eksploratori, p mentah), model {label} ==")
        print(fmt(res[["kontras", "keluarga", "est", "se", "d",
                       "ci_lo", "ci_hi", "p", "p_holm_primer"]]))
        res.to_csv(outdir / f"kontras_{'utama' if adjust else 'tanpa_idaq'}.csv",
                   index=False)

    # Eksploratori: per bahasa (di luar keluarga Holm).
    print("\n== Eksploratori per bahasa: A1-A3 dan frat-A4 non-abandonment ==")
    rows = []
    for lang in LANGS:
        sub = df[df.language == lang]
        for outcome, spec, label in [
                ("doc_index", {"A1": 1, "A3": -1}, "A1-A3 index"),
                ("non_abandonment", minus(FRAT, {"A4": 1}), "frat-A4 non-abandonment")]:
            X, names = design(sub.assign(language="id"), adjust_idaq=True)
            # bahasa konstan di subset: buang kolom bahasa nol
            keep = [i for i, n in enumerate(names) if not n.startswith("lang_")]
            m = OLS(X[:, keep], sub[outcome].to_numpy(), [names[i] for i in keep])
            r = m.contrast(arm_weights(spec))
            rows.append({"bahasa": lang, "n": len(sub), "kontras": label, **r})
    per_lang = pd.DataFrame(rows)
    print(fmt(per_lang[["bahasa", "n", "kontras", "est", "d", "ci_lo", "ci_hi", "p"]]))
    per_lang.to_csv(outdir / "eksploratori_per_bahasa.csv", index=False)

    # Eksploratori: interaksi lengan x bahasa (uji F gabungan).
    X0, n0 = design(df, adjust_idaq=True)
    X1, n1 = design(df, adjust_idaq=True, interaction=True)
    y = df.doc_index.to_numpy()
    m0, m1 = OLS(X0, y, n0), OLS(X1, y, n1)
    rss0, rss1 = m0.sigma2 * m0.df, m1.sigma2 * m1.df
    dfn = X1.shape[1] - X0.shape[1]
    F = ((rss0 - rss1) / dfn) / (rss1 / m1.df)
    print(f"\nInteraksi lengan x bahasa (index, eksploratori): "
          f"F({dfn},{m1.df}) = {F:.2f}, p = {stats.f.sf(F, dfn, m1.df):.3f}")

    # Atribusi dan interpretasi.
    print("\n== Atribusi: lantai vs salience per lengan ==")
    print(df.groupby("arm")[["attr_floor", "attr_salience"]].mean().round(3).to_string())
    interp = df[df.arm.isin(["A1", "A2"])]
    print("\n== Interpretasi salinan-identik (A1/A2; prediksi: rendah) ==")
    print(interp.groupby("arm")[["interp_ends", "interp_justify",
                                 "interp_ritual"]].mean().round(3).to_string())

    print("\n== Manipulation check per lengan x bahasa (dimensi sasaran) ==")
    target = {"A1": "mc_fraternity", "A2": "mc_fraternity", "A3": "mc_partnership",
              "A4": "mc_stewardship", "A5": "mc_tool"}
    mc = df.assign(mc_target=[r[target[r.arm]] for _, r in df.iterrows()])
    print(mc.groupby(["language", "arm"]).mc_target.mean().unstack().round(2).to_string())

    print("\n== Eksploratori genealogi: index fraternity vs partnership ==")
    sub = df[df.arm.isin(["A1", "A2", "A3"])].assign(
        frat=lambda d: d.arm.isin(["A1", "A2"]).astype(int))
    X = np.column_stack([np.ones(len(sub)), sub.frat, sub.genealogy_alive,
                         sub.frat * sub.genealogy_alive,
                         sub.idaq_mean - sub.idaq_mean.mean()])
    m = OLS(X, sub.doc_index.to_numpy(),
            ["const", "frat", "genealogy", "frat_x_genealogy", "idaq_c"])
    r = m.contrast({"frat_x_genealogy": 1})
    print(f"interaksi frat x genealogi-hidup: est={r['est']:.3f}, "
          f"CI [{r['ci_lo']:.3f}, {r['ci_hi']:.3f}], p={r['p']:.3f} (eksploratori)")

    print(f"\nCSV hasil di {outdir}/")
    print("Catatan: keluaran ini dari data yang dimasukkan; bila data "
          "simulasi, tidak ada kesimpulan empiris yang boleh ditarik.")


if __name__ == "__main__":
    main()
