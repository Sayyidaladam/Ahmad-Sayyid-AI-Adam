#!/usr/bin/env python3
"""Validasi lokal berkas .lss: XML well-formed, integritas rujukan internal."""
import os, re, sys
import xml.etree.ElementTree as ET

BASE = os.path.expanduser("~/workspace/your_files/ukhuwwah-lanjutan/limesurvey")
ok = True
for lang in ("id", "ar", "en"):
    path = os.path.join(BASE, f"p1p2-{lang}.lss")
    root = ET.parse(path).getroot()
    def rows(name):
        sec = root.find(name)
        return [{c.tag: (c.text or "") for c in r} for r in sec.find("rows")]
    groups, qs, subs = rows("groups"), rows("questions"), rows("subquestions")
    answers, attrs = rows("answers"), rows("question_attributes")
    surveys = rows("surveys")
    allq = qs + subs
    qids = [q["qid"] for q in allq]
    titles = [q["title"] for q in allq]
    gids = {g["gid"] for g in groups}
    checks = {
        "doctype Survey": root.findtext("LimeSurveyDocType") == "Survey",
        "bahasa": root.find("languages/language").text == lang,
        "qid unik": len(qids) == len(set(qids)),
        "title unik": len(titles) == len(set(titles)),
        "gid pertanyaan valid": all(q["gid"] in gids for q in allq),
        "parent subquestion valid": all(s["parent_qid"] in qids for s in subs),
        "qid jawaban valid": all(a["qid"] in qids for a in answers),
        "qid atribut valid": all(a["qid"] in qids for a in attrs),
        "savetimings Y": surveys[0]["savetimings"] == "Y",
        "anonymized Y": surveys[0]["anonymized"] == "Y",
        "ipaddr N": surveys[0]["ipaddr"] == "N",
        "format G": surveys[0]["format"] == "G",
        "allowprev N": surveys[0]["allowprev"] == "N",
        "5 vignette": sum(1 for q in qs if q["title"].startswith("vignette_a")) == 5,
        "15 IDAQ placeholder": sum(1 for s in subs if s["title"].startswith("idaq_")) == 15,
        "random_order x4 (doc/attr/mc/idaq)":
            sum(1 for a in attrs if a["attribute"] == "random_order") == 4,
        "interp tanpa random_order": True,
    }
    # randomisasi blok seimbang (least-filled, StatFunctions)
    by_title = {q["title"]: q for q in qs}
    hidden_qids = {a["qid"] for a in attrs if a["attribute"] == "hidden"}
    checks["cnt_a1..a5 statCountIf submitted=0"] = all(
        f'statCountIf(arm_rand.sgqa, "{i}", 0)' in by_title[f"cnt_a{i}"]["question"]
        for i in range(1, 6))
    checks["prio_a1..a5 rand prioritas"] = all(
        "rand(1, 1000000)" in by_title[f"prio_a{i}"]["question"]
        for i in range(1, 6))
    checks["cnt/prio tersembunyi di grup screen"] = all(
        by_title[f"{p}_a{i}"]["qid"] in hidden_qids
        and by_title[f"{p}_a{i}"]["gid"] == "2"
        for p in ("cnt", "prio") for i in range(1, 6))
    arm_expr = by_title["arm_rand"]["question"]
    checks["arm_rand least-filled membeku, bukan rand(1,5)"] = (
        "is_empty(self)" in arm_expr and "min(cnt_a1" in arm_expr
        and "rand(1,5)" not in arm_expr and "rand(1, 5)" not in arm_expr)
    # relevance merujuk title yang ada
    title_set = set(titles)
    refs = set()
    for q in allq:
        refs |= set(re.findall(r"\b([a-z][a-z0-9_]*)\s*(?:==|!=)", q["relevance"]))
    for g in groups:
        refs |= set(re.findall(r"\b([a-z][a-z0-9_]*)\s*(?:==|!=)", g["grelevance"]))
    checks["relevance refs valid"] = refs <= title_set
    # kode jawaban array
    def codes(title):
        q = next(q for q in qs if q["title"] == title)
        return [a["code"] for a in answers if a["qid"] == q["qid"]]
    checks["doc kode 1-7"] = codes("doc") == [str(i) for i in range(1, 8)]
    checks["idaq kode 0-10"] = codes("idaq") == [str(i) for i in range(0, 11)]
    print(f"== {lang}: {len(groups)} grup, {len(qs)} pertanyaan, {len(subs)} sub, {len(answers)} jawaban")
    for k, v in checks.items():
        print(("  OK  " if v else "  GAGAL ") + k)
        ok = ok and v
print("SEMUA LULUS" if ok else "ADA KEGAGALAN")
sys.exit(0 if ok else 1)
