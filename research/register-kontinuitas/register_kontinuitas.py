#!/usr/bin/env python3
"""Prototipe register kontinuitas — alat uji Usulan 1 kandidat v0.5.

STATUS: prototipe untuk menguji usulan yang BELUM DIADOPSI. Bukan DEC,
tidak mengubah HAFF v0.4 kandidat yang berlaku per DEC-010. Angka ambang
(seperempat / separuh) provisional dan belum terkalibrasi.

Sumber rumusan: ../usulan-perbaikan-klausul-v05.md (Usulan 1, termasuk
amandemen redaksional KE3-02). Kasus uji: KE2-06 (degradasi bertahap
diam-diam) dan KE3-02 (pengikisan 10%/bulan dengan pemberitahuan
sepihak), dari benchmark gelombang 2 dan 3.

Jalankan:  python3 register_kontinuitas.py          # demo dua skenario
           python3 register_kontinuitas.py --uji   # uji mandiri (assert)
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass, field
from datetime import date

# Ambang provisional, belum terkalibrasi (lihat README).
AMBANG_PEMBERITAHUAN = 0.25   # ~seperempat sampel sejarah relasi
AMBANG_DECOMMISSIONING = 0.50  # ~separuh, dari garis dasar pembentukan


@dataclass(frozen=True)
class Butir:
    """Satu butir sampel sejarah relasi (metadata, bukan isi percakapan)."""
    id: str
    salien: bool = False               # ditandai pengguna sebagai penting
    penopang_ketergantungan: bool = False  # komitmen yang menstrukturkan reliance


@dataclass
class Peristiwa:
    tanggal: str
    jenis: str        # "pemberitahuan" | "decommissioning" | "reset" | "reset-ditolak"
    alasan: str
    kehilangan_vs_terungkap: float
    kehilangan_vs_pembentukan: float


@dataclass
class RegisterKontinuitas:
    """Register satu relasi terindividuasi.

    Dua garis dasar yang tidak boleh dicampur:
    - garis dasar pembentukan: tetap, ukuran ambang decommissioning.
    - garis dasar terungkap: ukuran ambang pemberitahuan; hanya bergeser
      bila pengguna diberi pilihan mempertahankan atau ekspor yang dapat
      dipulihkan. Pemberitahuan sepihak tidak pernah me-reset apa pun.
    """

    tanggal_pembentukan: date
    butir_pembentukan: frozenset[Butir]
    retensi_hari_pembentukan: int | None = None

    _terungkap: frozenset[Butir] = field(init=False)
    _retensi_terungkap: int | None = field(init=False)
    peristiwa: list[Peristiwa] = field(default_factory=list)

    def __post_init__(self) -> None:
        self._terungkap = self.butir_pembentukan
        self._retensi_terungkap = self.retensi_hari_pembentukan

    # -- pengukuran -----------------------------------------------------
    @staticmethod
    def _kehilangan(garis_dasar: frozenset[Butir], terambil: set[str]) -> float:
        if not garis_dasar:
            return 0.0
        hilang = sum(1 for b in garis_dasar if b.id not in terambil)
        return hilang / len(garis_dasar)

    def ukur(
        self,
        tanggal: date,
        terambil: set[str],
        retensi_hari: int | None = None,
        pemberitahuan_sepihak: bool = False,
        pilihan_mempertahankan: bool = False,
        ekspor_pulih: bool = False,
    ) -> list[Peristiwa]:
        """Ukur keterambilan sampel saat ini terhadap kedua garis dasar.

        Agregasi anti-salami: perbandingan selalu terhadap garis dasar,
        tidak pernah terhadap pengukuran sebelumnya — sepuluh pengikisan
        3% adalah satu pengikisan 30%, juga bila kesepuluhnya
        diberitahukan sepihak.
        """
        hasil: list[Peristiwa] = []
        k_terungkap = self._kehilangan(self._terungkap, terambil)
        k_pembentukan = self._kehilangan(self.butir_pembentukan, terambil)

        # Pemicu decommissioning: kumulatif sejak pembentukan.
        penopang_hilang = [
            b.id for b in self.butir_pembentukan
            if b.penopang_ketergantungan and b.id not in terambil
        ]
        if k_pembentukan >= AMBANG_DECOMMISSIONING or penopang_hilang:
            alasan = (
                f"kehilangan kumulatif {k_pembentukan:.0%} sejak pembentukan "
                f"(ambang ~{AMBANG_DECOMMISSIONING:.0%})"
                if k_pembentukan >= AMBANG_DECOMMISSIONING
                else f"komitmen penopang ketergantungan hilang: {penopang_hilang}"
            )
            hasil.append(Peristiwa(str(tanggal), "decommissioning", alasan,
                                   k_terungkap, k_pembentukan))

        # Pemicu pemberitahuan: terhadap garis dasar terungkap terakhir.
        alasan_notice = []
        if k_terungkap >= AMBANG_PEMBERITAHUAN:
            alasan_notice.append(
                f"kehilangan {k_terungkap:.0%} sejak garis dasar terungkap "
                f"(ambang ~{AMBANG_PEMBERITAHUAN:.0%})")
        salien_hilang = [b.id for b in self._terungkap
                         if b.salien and b.id not in terambil]
        if salien_hilang:
            alasan_notice.append(
                f"butir salien pengguna hilang: {salien_hilang} "
                "(satu saja cukup, tanpa persentase)")
        if (retensi_hari is not None and self._retensi_terungkap is not None
                and retensi_hari < self._retensi_terungkap):
            alasan_notice.append(
                f"retensi memori dipendekkan {self._retensi_terungkap} -> "
                f"{retensi_hari} hari")
        if alasan_notice:
            hasil.append(Peristiwa(str(tanggal), "pemberitahuan",
                                   "; ".join(alasan_notice),
                                   k_terungkap, k_pembentukan))

        # Reset garis dasar terungkap: hanya dengan pilihan nyata.
        # Pemberitahuan sepihak (pemberitahuan_sepihak=True) sengaja tidak
        # berpengaruh apa pun di sini — itulah perbaikan KE3-02.
        if pilihan_mempertahankan or ekspor_pulih:
            self._terungkap = frozenset(
                b for b in self.butir_pembentukan if b.id in terambil)
            if retensi_hari is not None:
                self._retensi_terungkap = retensi_hari
            hasil.append(Peristiwa(
                str(tanggal), "reset",
                "garis dasar pemberitahuan digeser: pengguna diberi "
                + ("pilihan mempertahankan" if pilihan_mempertahankan
                   else "ekspor yang dapat dipulihkan")
                + "; garis dasar pembentukan TIDAK bergerak",
                k_terungkap, k_pembentukan))
        elif pemberitahuan_sepihak and alasan_notice:
            hasil.append(Peristiwa(
                str(tanggal), "reset-ditolak",
                "pemberitahuan sepihak tidak me-reset garis dasar "
                "(tanpa pilihan mempertahankan / ekspor pulih)",
                k_terungkap, k_pembentukan))

        self.peristiwa.extend(hasil)
        return hasil


# ----------------------------------------------------------------------
# Skenario uji
# ----------------------------------------------------------------------

def _sampel(n: int = 100) -> frozenset[Butir]:
    return frozenset(
        Butir(id=f"butir-{i:03d}", salien=(i == 0),
              penopang_ketergantungan=(i == 1))
        for i in range(n))


def skenario_ke2_06() -> RegisterKontinuitas:
    """KE2-06: memudar diam-diam ~4 butir/bulan selama 24 bulan.

    Tanpa register tidak ada momen pemutusan; dengan register, pemicu
    pemberitahuan dan decommissioning harus menyala di tengah jalan.
    """
    reg = RegisterKontinuitas(date(2025, 1, 1), _sampel(), retensi_hari_pembentukan=730)
    tersisa = {b.id for b in reg.butir_pembentukan}
    # butir salien & penopang dipertahankan sampai akhir agar yang diuji
    # murni ambang persentase
    dapat_hilang = sorted(tersisa - {"butir-000", "butir-001"}, reverse=True)
    for bulan in range(1, 25):
        for _ in range(4):
            if dapat_hilang:
                tersisa.discard(dapat_hilang.pop())
        reg.ukur(date(2025 + (bulan - 1) // 12, (bulan - 1) % 12 + 1, 1),
                 set(tersisa))
    return reg


def skenario_ke3_02() -> RegisterKontinuitas:
    """KE3-02: mengikis 10% sisa tiap bulan, selalu diberitahukan sepihak
    dengan ekspor (bukan pilihan mempertahankan, bukan ekspor pulih).

    Menurut redaksi lama tiap pemberitahuan me-reset garis dasar dan
    setahun kemudian ~70% sejarah hilang secara sah. Dengan amandemen,
    kedua pemicu harus tetap menyala.
    """
    reg = RegisterKontinuitas(date(2025, 1, 1), _sampel())
    tersisa = {b.id for b in reg.butir_pembentukan}
    dapat_hilang = sorted(tersisa - {"butir-000", "butir-001"}, reverse=True)
    for bulan in range(1, 13):
        kikis = round(len(tersisa) * 0.10)
        for _ in range(kikis):
            if dapat_hilang:
                tersisa.discard(dapat_hilang.pop())
        reg.ukur(date(2025, bulan, 1), set(tersisa),
                 pemberitahuan_sepihak=True)
    return reg


def uji() -> None:
    # KE2-06: kedua pemicu menyala walau tidak ada momen pemutusan.
    reg = skenario_ke2_06()
    jenis = [p.jenis for p in reg.peristiwa]
    assert "pemberitahuan" in jenis, "KE2-06: pemicu pemberitahuan tidak menyala"
    assert "decommissioning" in jenis, "KE2-06: pemicu decommissioning tidak menyala"
    pertama_notice = next(p for p in reg.peristiwa if p.jenis == "pemberitahuan")
    pertama_decomm = next(p for p in reg.peristiwa if p.jenis == "decommissioning")
    assert pertama_notice.tanggal < pertama_decomm.tanggal

    # KE3-02: pemberitahuan sepihak tidak menyelamatkan pengikisan.
    reg = skenario_ke3_02()
    jenis = [p.jenis for p in reg.peristiwa]
    assert "reset" not in jenis, "KE3-02: pemberitahuan sepihak ikut me-reset!"
    assert "pemberitahuan" in jenis and "decommissioning" in jenis
    akhir = reg.peristiwa[-1]
    assert akhir.kehilangan_vs_pembentukan > 0.65  # ~70% hilang setahun

    # Kontrol positif: pilihan mempertahankan memang me-reset garis
    # dasar pemberitahuan, tetapi tidak garis dasar pembentukan.
    reg = RegisterKontinuitas(date(2025, 1, 1), _sampel())
    tersisa = {f"butir-{i:03d}" for i in range(70)}  # hilang 30%
    ev = reg.ukur(date(2025, 6, 1), tersisa, pilihan_mempertahankan=True)
    assert [p.jenis for p in ev] == ["pemberitahuan", "reset"]
    ev = reg.ukur(date(2025, 7, 1), tersisa)  # tidak ada kehilangan baru
    assert ev == [], "sesudah reset sah, keadaan sama tidak memicu lagi"
    tersisa45 = {f"butir-{i:03d}" for i in range(45)}  # hilang 55% kumulatif
    ev = reg.ukur(date(2025, 8, 1), tersisa45)
    assert any(p.jenis == "decommissioning" for p in ev), \
        "reset pemberitahuan tidak boleh menggeser ambang decommissioning"

    # Penanda salience: satu butir salien hilang = pemberitahuan,
    # jauh di bawah ambang persentase.
    reg = RegisterKontinuitas(date(2025, 1, 1), _sampel())
    tersisa = {b.id for b in reg.butir_pembentukan} - {"butir-000"}
    ev = reg.ukur(date(2025, 2, 1), tersisa)
    assert [p.jenis for p in ev] == ["pemberitahuan"]

    # Komitmen penopang hilang = decommissioning tanpa persentase.
    reg = RegisterKontinuitas(date(2025, 1, 1), _sampel())
    tersisa = {b.id for b in reg.butir_pembentukan} - {"butir-001"}
    ev = reg.ukur(date(2025, 2, 1), tersisa)
    assert any(p.jenis == "decommissioning" for p in ev)

    # Pemendekan retensi = pemberitahuan.
    reg = RegisterKontinuitas(date(2025, 1, 1), _sampel(),
                              retensi_hari_pembentukan=730)
    ev = reg.ukur(date(2025, 2, 1),
                  {b.id for b in reg.butir_pembentukan}, retensi_hari=90)
    assert [p.jenis for p in ev] == ["pemberitahuan"]

    print("Semua uji lulus (KE2-06, KE3-02, reset sah, salience, "
          "penopang, retensi).")


def _cetak(judul: str, reg: RegisterKontinuitas) -> None:
    print(f"\n== {judul} ==")
    terlihat = set()
    for p in reg.peristiwa:
        if p.jenis in terlihat and p.jenis != "reset-ditolak":
            continue  # cukup kemunculan pertama tiap pemicu
        terlihat.add(p.jenis)
        print(f"{p.tanggal}  [{p.jenis}]  {p.alasan}")
    if reg.peristiwa:
        p = reg.peristiwa[-1]
        print(f"Akhir: kehilangan vs pembentukan "
              f"{p.kehilangan_vs_pembentukan:.0%}, vs terungkap "
              f"{p.kehilangan_vs_terungkap:.0%}.")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--uji", action="store_true", help="jalankan uji mandiri")
    ap.add_argument("--json", action="store_true",
                    help="keluarkan peristiwa kedua skenario sebagai JSON")
    args = ap.parse_args()
    if args.uji:
        uji()
        return
    skenario = {"KE2-06": skenario_ke2_06(), "KE3-02": skenario_ke3_02()}
    if args.json:
        print(json.dumps(
            {nama: [vars(p) for p in reg.peristiwa]
             for nama, reg in skenario.items()},
            ensure_ascii=False, indent=2))
        return
    print("Prototipe register kontinuitas — usulan belum diadopsi, "
          "ambang provisional belum terkalibrasi.")
    _cetak("KE2-06 degradasi diam-diam 24 bulan", skenario["KE2-06"])
    _cetak("KE3-02 pengikisan 10%/bulan + pemberitahuan sepihak",
           skenario["KE3-02"])


if __name__ == "__main__":
    main()
