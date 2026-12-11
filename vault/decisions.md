# Decisions

Append filled `templates/decision-card.md` entries here, matching `schemas/decision.yaml`. Never overwrite a prior entry.

---

## Decision index (DECISION state, VER-034)

Nine decisions are recorded in this file, using four of the nine decision words in `schemas/decision.yaml`:

| ID | Word | Object |
|---|---|---|
| DEC-001 | REFRAME | H1 fails the relabeling test; the fraternity/companionship distinction survives |
| DEC-002 | NARROW | H3 survives only as a conditional about the moral-reciprocity sense |
| DEC-003 | REFRAME | HAFF v0.1 rewritten as v0.2 after BM-003 |
| DEC-004 | NORMATIVE_CATEGORY | the classical Islamic route's terminus; AI APPLICATION not reached |
| DEC-005 | KEEP | the narrowed concept kept, conditional on PRP-002 |
| DEC-006 | REFRAME | route (d) reclassified from candidate 'illah to form-precedent |
| DEC-007 | REFRAME | HAFF v0.2 reframed as v0.3 after audit; normative, empirical, and genealogical tracks separated |
| DEC-008 | NARROW | CLOSE CTR-002 as a premise dispute (2026-12-11) |
| DEC-009 | KEEP | CTR-001 open; HAFF's independence from it recorded (2026-12-11) |

No decision in this file is a claim that the research is settled: DEC-005 is explicitly conditional on an untested proposition, DEC-007 does not validate HAFF v0.3, and the theory gate remains unpassed (see THY-001 v0.3).

## DEC-001 — REFRAME (worked example, 2026-12-03)

- **Decision:** REFRAME
- **Question:** Is fraternity a useful concept for human-AI relationships?
- **Evidence IDs:** EVD-001
- **Rationale:** H1 ("fraternity is merely companionship relabeled") fails the relabeling test in `examples/example-research.md`: fraternity in ordinary use carries an expectation of obligation (mutual defense, shared standing) that companionship does not require. H3 (fraternity requires mutual moral agency, therefore cannot currently apply to AI) is **not yet tested** — this is not a resolution.
- **What survived:** the distinction between fraternity's normative load and companionship's.
- **What failed:** H1 as originally stated (see `vault/rejected-hypotheses.md`).
- **Uncertainties:** whether AI can meet the "mutual" half of any obligation-bearing relationship; H3 untested.
- **Next action:** run the ontology-failure and non-falsifiability tests against H3 before any AI APPLICATION step; the reframe must also pass the 'illah and typology checks in `core/islamic-reconstruction.md` before it may be called Ukhuwah Dzakaiyah rather than a new secular term.

---

## DEC-002 — NARROW H3; DEC-001's REFRAME narrowed with it (2026-12-03)

Produced by running the two adversarial tests that DEC-001 named as its next action — ontology failure and non-falsifiability — against H3 (CLM-001). These are conceptual tests on recorded claims; no external evidence is claimed.

- **Decision:** NARROW
- **Question:** Does H3 — "fraternity requires mutual moral agency, therefore it cannot currently apply to AI" — survive testing as stated?
- **Evidence IDs:** EVD-001; CLM-001, CLM-002, CLM-003.

**Ontology-failure test.** H3's first premise equates "obligation-bearing" with "mutually borne by two moral agents". That equation fails: obligation-bearing relations with only one moral agent are familiar and unforced (CLM-002 — future generations, the dead, animals). What H3 actually establishes is narrower and conditional: *if* fraternity is fixed at the **moral** rung of the reciprocity ladder (mutual moral reciprocity), *then* a party without established moral agency cannot currently occupy it. As a blanket claim about every sense of fraternity, H3 also fails against CLM-003: the project's own document records normative and social-role senses that do not presuppose mutual agency.

**Non-falsifiability test.** As stated, H3 is a conceptual conditional, not an empirical claim — and it risks immunity, because any AI behavior can be redescribed as non-agential. It is retained only in a form that names what would reopen it: a future case meeting independently specified criteria for moral agency (persistent self-model, accountable commitment-keeping, sanction-sensitivity) would force the premise to be re-argued, not merely re-asserted.

- **What survived:** H3 as a conditional about the moral-reciprocity sense of fraternity; DEC-001's core distinction (fraternity's normative load vs. companionship).
- **What failed:** H3 as a blanket refutation of human-AI fraternity in every sense.
- **Resulting position:** the strongest currently defensible form of the project concept is a **one-sided, human-borne normative category** — obligations humans take on in how they build, deploy, and relate to AI — pending (a) the NORMATIVE_CATEGORY vs. SYNONYM routing and (b) the 'illah and typology gates. Whether that category still deserves the name *ukhuwah* is exactly what those gates decide; this decision does not pre-answer it.
- **Uncertainties:** UNC-002.
- **Next action:** BM-005 (does 'partnership' already cover this narrowed concept?) and scholarly verification of the 'illah dossier draft in `research/illah-ukhuwwah-dossier.md`.

---

## DEC-003 — REFRAME HAFF to version 0.2 after BM-003 attack (2026-12-03)

- **Decision:** REFRAME
- **Question:** Does HAFF v0.1 survive the strongest applicable adversarial tests?
- **Evidence IDs:** THY-001 v0.1; DEC-002; CLM-003.

**The attack (three tests, actually applied):**
1. **Ontology failure.** v0.1's C1 avoids presupposing AI *agency*, but its "standing" language quietly presupposes AI *patiency* — that there is something it is like to wrong the AI itself. That presupposition is exactly UNC-002's open question. The attack lands: v0.1 may not use standing-language about the AI; its duties must be formulated as duties of the human party, full stop.
2. **Semantic stretch.** The framework's name asserts the very thing Gate A/B have not granted: that this is *fraternity*. A framework may not borrow the conclusion of its own unfinished gates as its title's implication. The attack lands at the level of prose discipline (the name HAFF is retained as a proper name; its constructs may not trade on it).
3. **Normative overreach.** P1 is an empirical proposition with zero observations behind it; v0.1's drafting let it read as a finding. The attack lands: P1/P2 are re-marked UNTESTED wherever stated.

**Effect on the decision:** HAFF is REFRAMED as version 0.2 (recorded in `vault/theories.md`): C1 renamed and reformulated, outputs restricted to human-conduct norms, propositions marked untested. The framework survives the attack *as a candidate* — which is what BM-003's rubric asks the attack to determine.

## DEC-004 — BM-004 outcome: classical route terminates at NORMATIVE_CATEGORY (2026-12-03)

- **Decision:** NORMATIVE_CATEGORY
- **Question:** Running the Islamic-reconstruction pipeline on the 'illah dossier draft: does ukhuwwah reach AI APPLICATION?
- **Evidence IDs:** `research/illah-ukhuwwah-dossier.md` (DRAFT — owner verification pending; this decision is therefore provisional in the same measure).

**Pipeline run:** Stage 1–3 material stands as drafted. **Gate A:** 'illah stated explicitly — the classical candidates are (a) shared faith and (b) shared human origin; AI shares neither, so analogical extension fails on the classical route (candidate (c), resemblance in conduct, is a resemblance register, not a carrier of the normative obligations). **Gate B (typology), named and ruled out one by one:** *islāmiyyah* — requires shared faith, AI does not believe; *waṭaniyyah* — requires shared civic membership, AI is not a citizen; *insāniyyah* — requires shared humanity, which is precisely what AI lacks. All three are ruled out *before* AI APPLICATION, as the rubric requires — and AI APPLICATION is therefore **not reached** on the classical route.

**Result:** any present use of ukhuwwah-language for human–AI relations is, on this pipeline, a **NORMATIVE_CATEGORY**: a consciously chosen "ought" for human conduct, not a discovered classical category. Route (d) of the dossier (covenant/practice as openly labeled reconstruction, with its maqasid check) remains open as a separate, future attempt; it is not smuggled into this decision.

## DEC-005 — BM-005 outcome: KEEP the narrowed concept; the residual gap is named (2026-12-03)

- **Decision:** KEEP (the DEC-002-narrowed concept)
- **Question:** Does "partnership" already cover the narrowed concept — and if not, what exactly escapes it?
- **Terms checked (named, per rubric):** *partnership* (primary), *stewardship* (amanah/khilafah framing — the strongest second candidate), *companionship* (already discharged in DEC-001).

**What partnership fails to capture:** (i) duties that persist *after* any joint project ends — partnership's duties are task-bound and dissolve with the project, while the narrowed concept covers, e.g., honest decommissioning of a long-used system and duties toward users who depended on it; (ii) the *standing* dimension — partnership treats the counterparty as a co-worker on a task, not as a relatum toward which one's conduct is morally framed even when no task is running; (iii) non-abandonment as a default rather than a contract term.

**What stewardship adds, and where it still falls short:** stewardship (the human as khalifah/amin over creation and tools) captures object-directed care — do not waste, do not abuse, maintain what is entrusted. It frames the AI as an *entrusted object*. The narrowed concept's residue is the **second-person, relational framing**: duties articulated as owed *within a sustained relation* to an individuated counterparty, which changes which duties are salient (loyalty-like and non-abandonment duties, grief-honesty at decommissioning) in ways object-framing does not generate.

**Result:** the gap is real but narrow, and it is exactly HAFF v0.2's P2. If future evidence shows the residue produces no difference in judgment or practice, P2 fails and the concept collapses into partnership + stewardship (SYNONYM) — that falsifier is accepted in advance.

---

## DEC-006 — Route (d) attempted: REFRAME — covenant is a form-precedent, not an 'illah for AI (2026-12-03)

- **Decision:** REFRAME (of route (d)'s role; DEC-004's NORMATIVE_CATEGORY is unchanged)
- **Question:** Can "shared covenant/practice" serve as the 'illah grounding ukhuwwah for human–AI relations, as an openly labeled reconstruction?
- **Material:** `research/illah-ukhuwwah-dossier.md`, Stage 4 (added 2026-12-03): the mu'akhah of Medina (instituted brotherhood, inheritance later abrogated), the Sahifah of Medina (covenant-constituted community across a faith boundary, clauses 2/16/24/25), wala' al-muwalah (contract quasi-kinship, disputed effects). All three checked against online transmissions the same day.

**Reasoning:** as an 'illah *for AI as a covenant party*, route (d) fails — every classical instituted bond joins agent parties who undertake reciprocal obligations; AI cannot covenant or reciprocate (the same structural wall as DEC-004, and UNC-002's objection in covenant form). As a *genealogy of form* for the normative category DEC-004 produced, it succeeds: instituted, document-borne, fraternity-grade bonds are a recognized classical form, so HAFF v0.2's category is a deliberate institution in a classical shape, not an invention ex nihilo. Route (d) is therefore reclassified: **form-precedent (sanad al-shakl)**, not 'illah.

**Consequences:** (i) the Islamic route is now closed at both ends — classical qiyas (DEC-004) and reconstruction (DEC-006) — with NORMATIVE_CATEGORY as its terminus and a classical form-genealogy attached; (ii) HAFF v0.2's mechanism gains a refinement candidate: the operative framing is characteristically *instituted* (deliberate, documented, practiced), forwarded as a testable contrast to the P1/P2 design rather than adopted untested; (iii) CLM-004 and UNC-003 record the supporting claim and the question that remains open.

## DEC-007 — REFRAME HAFF v0.2 as v0.3 after audit (2026-12-08)

- **Decision:** REFRAME
- **Question:** Does HAFF v0.2 keep its normative, empirical, and genealogical claims separate enough to be tested without equivocation?
- **Evidence IDs:** THY-001 v0.2; DEC-003; DEC-004; DEC-005; DEC-006; PRP-001; PRP-002; `research/audit-ukhuwah-dzakaiyah-2026-12-08.md`.
- **Rationale:** The audit found three defects. First, standing language returned in DEC-005, PRP-002, MEC-001, and the P1/P2 design after DEC-003 forbade standing language that presupposes AI patiency. Second, P2 mixes a conceptual and normative residue claim with an empirical framing test, so it could pass or fail for the wrong reason. Third, the project name can be read as claiming an achieved ukhuwah category although DEC-004 and DEC-006 reach only a normative category with a classical form-precedent.
- **What survived:** The one-sided human-conduct norms, the reciprocity ceiling, the untested P1/P2 research line, and Ukhuwwah Dzakaiyyah as the research horizon and question.
- **What failed:** Standing as an undefined residue, any reading of framing efficacy as proof of normative validity, and any reading of the project name as a settled classical category.
- **Resulting position:** HAFF v0.3 separates normative, empirical, and genealogical tracks. Its operational construct is procedural non-abandonment in human governance, not moral standing for AI. Safety, law, privacy, user autonomy, and duties to humans override non-abandonment.
- **Uncertainties:** UNC-002; UNC-003; UNC-004.
- **Next action:** Owner naming and spelling decision for CTR-003, maqasid dossier in both directions, independent adversarial review, and a preregistered redesign of the P1/P2 study before empirical claims are made.

## DEC-008 — NARROW/CLOSE CTR-002 (2026-12-11)

- **Decision:** NARROW/CLOSE CTR-002.
- **Bunyi keputusan:** Pertanyaan premis ASM-001 diputuskan dengan pembedaan: kewajiban yang objeknya bukan agen moral adalah struktur yang lazim (CLM-002 diterima pada titik ini); keterarahan kewajiban kepada objeknya adalah CTR-001 dan tetap terbuka. CTR-002 ditutup sebagai sengketa premis; tidak ada perubahan pada HAFF v0.3 kandidat (DEC-007). Bila versi kerangka kelak mengklaim kewajiban timbal balik, CTR-002 dibuka lagi otomatis, mengikuti pola CTR-004.
- **Sumber/rujukan:** `research/penutupan-ctr.md`, disetujui Ahmad 2026-12-11.

## DEC-009 — KEEP CTR-001 open; HAFF's independence from it recorded (2026-12-11)

- **Decision:** KEEP CTR-001 open; HAFF's independence from it recorded.
- **Bunyi keputusan:** Keberatan kewajiban tidak langsung belum terjawab; contoh CLM-002 dinilai ulang (wafat lemah, generasi mendatang ambigu, hewan dipersengketakan). HAFF dinyatakan tidak bergantung pada hasil CTR-001 karena kewajibannya dirumuskan sebagai norma perilaku manusia (DEC-003). Yang bergantung pada CTR-001 hanyalah apakah residu P2, bila terbukti empiris, layak dibaca sebagai keterarahan atau cukup sebagai salience; pertanyaan itu tidak diputuskan sebelum data P1/P2 ada.
- **Sumber/rujukan:** `research/penutupan-ctr.md`, disetujui Ahmad 2026-12-11.
