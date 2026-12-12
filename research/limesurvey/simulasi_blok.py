#!/usr/bin/env python3
"""Simulasi penugasan lengan P1/P2: least-filled (blok permutasi 5)
vs acak murni, termasuk efek konkurensi (snapshot basi).

Bukan data peserta. Menguji logika yang ditanam di berkas .lss:
cnt_ai = jumlah penugasan lengan i yang sudah tercatat (semua respons,
selesai atau tidak); lengan dipilih acak seragam di antara lengan
dengan cnt terkecil.
"""
import random
import statistics

ARMS = 5


def assign_least_filled(counts, rng):
    m = min(counts)
    ties = [i for i, c in enumerate(counts) if c == m]
    return rng.choice(ties)


def run_sequential(n, rng):
    counts = [0] * ARMS
    max_imbalance = 0
    for _ in range(n):
        counts[assign_least_filled(counts, rng)] += 1
        max_imbalance = max(max_imbalance, max(counts) - min(counts))
    return counts, max_imbalance


def run_concurrent(n, batch, rng):
    """Peserta dalam satu batch membaca snapshot yang sama (race/stale)."""
    counts = [0] * ARMS
    max_imbalance = 0
    done = 0
    while done < n:
        b = min(batch, n - done)
        snapshot = list(counts)
        picks = [assign_least_filled(snapshot, rng) for _ in range(b)]
        for p in picks:
            counts[p] += 1
        done += b
        max_imbalance = max(max_imbalance, max(counts) - min(counts))
    return counts, max_imbalance


def run_pure_random(n, rng):
    counts = [0] * ARMS
    for _ in range(n):
        counts[rng.randrange(ARMS)] += 1
    return counts


def main():
    rng = random.Random(20261211)
    reps = 2000
    for n in (50, 145, 290):  # per bahasa: berhenti dini, separuh, target
        lf_final, lf_max, pr_final = [], [], []
        for _ in range(reps):
            c, mx = run_sequential(n, rng)
            lf_final.append(max(c) - min(c))
            lf_max.append(mx)
            c = run_pure_random(n, rng)
            pr_final.append(max(c) - min(c))
        print(f"n={n}/bahasa  least-filled: selisih akhir maks={max(lf_final)}, "
              f"selisih sesaat maks={max(lf_max)} | acak murni: selisih akhir "
              f"rerata={statistics.mean(pr_final):.1f}, p95="
              f"{sorted(pr_final)[int(.95*reps)]}, maks={max(pr_final)}")
    for batch in (2, 5, 10):
        finals = []
        for _ in range(reps):
            c, _ = run_concurrent(290, batch, rng)
            finals.append(max(c) - min(c))
        print(f"konkurensi batch={batch}: selisih akhir rerata="
              f"{statistics.mean(finals):.1f}, maks={max(finals)}")


if __name__ == "__main__":
    main()
