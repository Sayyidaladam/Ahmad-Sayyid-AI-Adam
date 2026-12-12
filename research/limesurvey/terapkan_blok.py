#!/usr/bin/env python3
"""Tanam randomisasi blok seimbang (least-filled) ke p1p2-{id,ar,en}.lss.

Mekanisme (per bahasa, karena tiga survei terpisah):
- Di grup penyaringan, 5 equation tersembunyi cnt_a1..cnt_a5 mencatat
  snapshot jumlah penugasan tiap lengan yang sudah tercatat di survei
  itu, memakai statCountIf dari plugin inti StatFunctions (aktif sejak
  LimeSurvey 4.1.0; wajib diaktifkan di Plugin Manager). Parameter
  submitted=0: respons belum selesai yang sudah terassign ikut dihitung,
  sesuai aturan "slot tidak diisi ulang". Nilai disimpan +1 agar pola
  pembekuan if(is_empty(self), ..., self) bekerja juga saat hitungan 0;
  hitungan sebenarnya = cnt_ai - 1.
- 5 equation tersembunyi prio_a1..prio_a5 menyimpan prioritas acak
  seragam untuk memecah seri secara seragam di antara lengan terkecil.
- arm_rand di grup vignette memilih lengan dengan cnt terkecil
  (seri dipecah prioritas terbesar), lalu membeku.

Di bawah pencatatan berurutan ini setara blok permutasi 5: selisih
antar-lengan tidak pernah lebih dari 1 penugasan. Lihat simulasi_blok.py
dan README untuk batas jujurnya (konkurensi, snapshot basi, plugin).
"""
import os
import xml.etree.ElementTree as ET

BASE = os.path.dirname(os.path.abspath(__file__))
ARMS = range(1, 6)

CNT = {i: f'{{if(is_empty(self), statCountIf(arm_rand.sgqa, "{i}", 0) + 1, self)}}'
       for i in ARMS}
PRIO = {i: "{if(is_empty(self), rand(1, 1000000), self)}" for i in ARMS}

_m = "min(" + ", ".join(f"cnt_a{i}" for i in ARMS) + ")"
_tie = {i: f"(cnt_a{i} == {_m})" for i in ARMS}
_maxp = "max(" + ", ".join(
    f"if({_tie[i]}, prio_a{i}, 0)" for i in ARMS) + ")"
_pick = "5"
for i in (4, 3, 2, 1):
    _pick = f"if({_tie[i]} and prio_a{i} == {_maxp}, {i}, {_pick})"
ARM = "{if(is_empty(self), " + _pick + ", self)}"


def rows(root, name):
    return root.find(name).find("rows")


def add_question(root, sid, lang, qid, gid, order, title, expr):
    row = ET.SubElement(rows(root, "questions"), "row")
    fields = [("qid", qid), ("parent_qid", 0), ("sid", sid), ("gid", gid),
              ("type", "*"), ("title", title), ("question", expr),
              ("preg", None), ("help", None), ("other", "N"),
              ("mandatory", "N"), ("question_order", order),
              ("language", lang), ("scale_id", 0), ("same_default", 0),
              ("relevance", 1), ("modulename", None)]
    for tag, val in fields:
        el = ET.SubElement(row, tag)
        if val is not None:
            el.text = str(val)


def add_hidden_attr(root, qaid, qid):
    row = ET.SubElement(rows(root, "question_attributes"), "row")
    for tag, val in [("qaid", qaid), ("qid", qid),
                     ("attribute", "hidden"), ("value", 1),
                     ("language", None)]:
        el = ET.SubElement(row, tag)
        if val is not None:
            el.text = str(val)


for lang in ("id", "ar", "en"):
    path = os.path.join(BASE, f"p1p2-{lang}.lss")
    tree = ET.parse(path)
    root = tree.getroot()
    qs = [{c.tag: (c.text or "") for c in r}
          for r in rows(root, "questions")]
    titles = {q["title"] for q in qs}
    if "cnt_a1" in titles:
        print(lang, "sudah diterapkan, lewati")
        continue
    sid = next(q["sid"] for q in qs if q["title"] == "arm_rand")
    qid, qaid, order = 1062, 7, 4
    for i in ARMS:  # snapshot hitungan, grup penyaringan (gid 2)
        add_question(root, sid, lang, qid, 2, order, f"cnt_a{i}", CNT[i])
        add_hidden_attr(root, qaid, qid)
        qid, qaid, order = qid + 1, qaid + 1, order + 1
    for i in ARMS:  # prioritas acak pemecah seri
        add_question(root, sid, lang, qid, 2, order, f"prio_a{i}", PRIO[i])
        add_hidden_attr(root, qaid, qid)
        qid, qaid, order = qid + 1, qaid + 1, order + 1
    for r in rows(root, "questions"):
        d = {c.tag: c for c in r}
        if d["title"].text == "arm_rand":
            d["question"].text = ARM
    ET.indent(tree, space=" ")
    tree.write(path, encoding="UTF-8", xml_declaration=True)
    print(lang, "diterapkan; panjang ekspresi arm_rand:", len(ARM))
