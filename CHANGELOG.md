# Changelog

Recorded per `core/versioning.md`: later entries do not erase earlier reasoning.

## VER-001 — Bundled resources were never referenced
- OLD_VERSION: 7.0 / NEW_VERSION: 8.0
- OLD: SKILL.md carried the method in prose; core/, schemas/, templates/, vault/, examples/, benchmarks/ existed but SKILL.md never pointed to them.
- NEW: SKILL.md has a "Bundled resources" map naming every file and the step at which to read it.
- REASON: progressive disclosure only works if the entry point says when to read the rest. Without the pointer, a running session has no way to discover these files.
- TRIGGERING_EVIDENCE: SKILL.md's 147 lines contained zero references to core/, schemas/, templates/, vault/, examples/, or benchmarks/.
- IMPLICATIONS: any prior use of this skill likely never touched these files.
- UNRESOLVED_QUESTIONS: none.

## VER-002 — Decision vocabulary had drifted
- OLD_VERSION: 7.0 / NEW_VERSION: 8.0
- OLD: SKILL.md's "Decision vocabulary" section and `schemas/decision.yaml` used the 9-item list (…EMPIRICALLY_UNSUPPORTED, ONTOLOGICALLY_UNSUPPORTED…); SKILL.md's own Workflow step 14 and `core/adversarial-development.md` still used an 8-item list collapsing both into UNSUPPORTED.
- NEW: all four locations use the 9-item list; `scripts/validate_project.py` now checks this automatically.
- REASON: a file whose purpose is enforcing epistemic rigor should not contradict itself about its own vocabulary. The split matters — failed evidence and an unsupported ontological assumption (e.g. AI consciousness) call for different next steps.
- TRIGGERING_EVIDENCE: direct comparison of the four files.
- IMPLICATIONS: any prior output labeled "UNSUPPORTED" should be re-labeled once the actual reason (empirical vs. ontological) is known.
- UNRESOLVED_QUESTIONS: none.

## VER-003 — Claim and evidence had no schema
- OLD_VERSION: 7.0 / NEW_VERSION: 8.0
- OLD: `concept.yaml`, `decision.yaml`, `theory.yaml` existed; CLAIMS and EVIDENCE — both named stages in the canonical state pipeline, both with ID prefixes in `schemas/ids.yaml` — had none.
- NEW: added `schemas/claim.yaml`, `schemas/evidence.yaml`, and `templates/claim-card.md`.
- REASON: the canonical state pipeline treats claims and evidence as first-class; without a schema they had no required fields, unlike every other stage.
- TRIGGERING_EVIDENCE: schemas/ directory contents vs. the canonical state list in SKILL.md.
- IMPLICATIONS: none yet recorded — vault is still at state QUESTION.
- UNRESOLVED_QUESTIONS: whether SOURCE/PASSAGE/INTERPRETATION/INFERENCE (also named in `core/epistemic-validator.md`) need their own schemas too, or stay prose-only. Left as-is; revisit if this becomes a recurring gap.

## VER-004 — Reciprocity and flourishing taxonomies were not recorded anywhere
- OLD_VERSION: 7.0 / NEW_VERSION: 8.0
- OLD: SKILL.md described the reciprocity ladder and the six-way flourishing distinction in prose; no schema or template field captured either.
- NEW: added `schemas/taxonomies.yaml`; `concept.yaml` gained `reciprocity_level`; SKILL.md instructs tagging flourishing claims by dimension.
- REASON: a distinction that isn't recorded anywhere isn't reliably applied — it becomes a thing mentioned once, not a thing checked every time.
- TRIGGERING_EVIDENCE: no `reciprocity` or `flourishing` field existed in any schema or template.
- IMPLICATIONS: none yet — no concepts recorded so far.
- UNRESOLVED_QUESTIONS: none.

## VER-005 — Islamic Reconstruction had stage labels but no mechanism
- OLD_VERSION: 7.0 / NEW_VERSION: 8.0
- OLD: `core/islamic-reconstruction.md` named five stages with no instruction for how to move between CLASSICAL INTERPRETATION and CONTEMPORARY RECONSTRUCTION.
- NEW: added an 'illah-identification requirement before analogical extension, a required check against the existing typology of ukhuwah (islamiyyah/wataniyyah/insaniyyah) as the Emergent concept rule's "neighboring concepts," and a maqāṣid al-syarī'ah requirement at AI APPLICATION.
- REASON: without an 'illah check, "reconstruction" can default to a word-level match; without the typology check, "Ukhuwah Dzakaiyah" risks being asserted as new without ruling out that it's a special case of an existing category — precisely the failure mode the Emergent concept rule elsewhere guards against.
- TRIGGERING_EVIDENCE: the file's own five-line body had no reference to 'illah, qiyas, existing ukhuwah typology, or maqāṣid anywhere.
- IMPLICATIONS: any future ISLAMIC_RECONSTRUCTION run should be checked against these two gates before reaching AI APPLICATION.
- UNRESOLVED_QUESTIONS: the actual 'illah of ukhuwah in its sources, and whether AI shares it, are substantive scholarly questions this changelog does not answer — that work belongs in vault/decisions.md once the pipeline is actually run, not in this file.

## VER-006 — Two files were both titled "Resume Protocol"
- OLD_VERSION: 7.0 / NEW_VERSION: 8.0
- OLD: `core/resume-protocol.md` (the 7-step procedure) and `vault/resume-protocol.md` (a one-line loading order) had the same title and overlapping-but-different content.
- NEW: `vault/resume-protocol.md` renamed to `vault/README.md`; each file now cross-references the other.
- REASON: same-named files with different content in different folders invite the two drifting apart unnoticed.
- IMPLICATIONS / UNRESOLVED_QUESTIONS: none.

## VER-007 — Benchmarks promised a rubric that did not exist
- OLD_VERSION: 7.0 / NEW_VERSION: 8.0
- OLD: `benchmarks/README.md` said semantic quality needs "evaluation against the benchmark rubric"; no rubric file existed. `benchmark-suite.yaml` listed five tasks with no prompt or pass criteria.
- NEW: added `benchmarks/rubric.md`; each benchmark task gained a concrete prompt and a pass signal.
- REASON: a referenced-but-missing rubric can't be applied by anyone, including a future instance of this skill.
- IMPLICATIONS / UNRESOLVED_QUESTIONS: the rubric is a starting point, not a validated instrument — treat early scoring as provisional.

## VER-008 — README.md and PROJECT-CONTEXT.md duplicated each other
- OLD_VERSION: 7.0 / NEW_VERSION: 8.0
- OLD: both files separately stated the project's purpose and the "does not assume AI consciousness" disclaimer.
- NEW: README.md is now a short pointer to PROJECT-CONTEXT.md, UKHUWAH-DZAKAIYAH.md, and SKILL.md rather than a parallel restatement.
- REASON: parallel restatements are exactly what let the decision-vocabulary drift (VER-002) happen unnoticed; one source of truth per fact.
- IMPLICATIONS / UNRESOLVED_QUESTIONS: none.

## VER-009 — Description lacked trigger cues (documented late)
- OLD_VERSION: 7.0 / NEW_VERSION: 8.0
- OLD: frontmatter description stated what the skill does but not when to reach for it.
- NEW: added explicit trigger conditions (AI-as-friend/sibling questions, AI consciousness/welfare, ukhuwah/maqāṣid/Islamic concepts applied to AI).
- REASON: a description that only states scope under-triggers in conversations where the skill isn't named directly.
- IMPLICATIONS / UNRESOLVED_QUESTIONS: none.
- NOTE: shipped in V8, recorded now — missed from this changelog until the V9 audit caught the gap.

## VER-010 — Validator only checked file existence (documented late)
- OLD_VERSION: 7.0 / NEW_VERSION: 8.0
- OLD: `scripts/validate_project.py` checked existence for 10 of ~30 project files; no YAML parsing, no cross-file consistency check.
- NEW: checks all required files, validates YAML syntax, and runs the decision-vocabulary regression check from VER-002.
- REASON: a validator that can't catch the bug in VER-002 isn't doing much validating.
- IMPLICATIONS / UNRESOLVED_QUESTIONS: none.
- NOTE: shipped in V8, recorded now.

## VER-011 — LICENSE file was missing from the packaged skill
- OLD_VERSION: 7.0 / NEW_VERSION: 8.0
- OLD: the repo declares MIT; the packaged skill mirror had no LICENSE file.
- NEW: added standard MIT LICENSE text.
- IMPLICATIONS / UNRESOLVED_QUESTIONS: none.
- NOTE: shipped in V8, recorded now.

## VER-012 — UKHUWAH-DZAKAIYAH.md didn't name the typology check
- OLD_VERSION: 7.0 / NEW_VERSION: 8.0
- OLD: "Islamic discipline" said to investigate ukhuwah's meanings but didn't name the existing typology or the 'illah as an open question.
- NEW: added explicit reference to ukhuwah islamiyyah/wataniyyah/insaniyyah and a 10th open question on the 'illah.
- REASON: keep this file in sync with the expanded `core/islamic-reconstruction.md` (VER-005) instead of letting the detail live in only one place.
- IMPLICATIONS / UNRESOLVED_QUESTIONS: none.
- NOTE: shipped in V8, recorded now.

## VER-013 — Concepts, claims, and theories had no vault log
- OLD_VERSION: 8.0 / NEW_VERSION: 9.0
- OLD: `vault/` held `decisions.md`, `rejected-hypotheses.md`, `uncertainties.md`. CONCEPTS and CLAIMS are canonical states too, and THEORY has its own schema and template — none had anywhere to be appended once filled in.
- NEW: added `vault/concepts.md`, `vault/claims.md`, `vault/theories.md`. Updated SKILL.md (Bundled resources, State persistence), `vault/README.md`'s load order, and the validator's file list to match.
- REASON: VER-003 gave claims a schema and template but not a home — an incomplete fix at the log layer.
- TRIGGERING_EVIDENCE: SKILL.md said "see State persistence below for where the filled card goes"; State persistence didn't actually say.
- IMPLICATIONS: none yet — vault is still at state QUESTION.
- UNRESOLVED_QUESTIONS: none.

## VER-014 — benchmarks/README.md named the rubric without linking it
- OLD_VERSION: 8.0 / NEW_VERSION: 9.0
- OLD: after VER-007 added `benchmarks/rubric.md`, `README.md` still said "the benchmark rubric" in prose with no link.
- NEW: added a markdown link to `rubric.md`.
- REASON: creating the file a prior entry promised, without linking it from the place that made the promise, leaves the same gap one file over.
- IMPLICATIONS / UNRESOLVED_QUESTIONS: none.

## VER-015 — reciprocity_level used inconsistent schema notation
- OLD_VERSION: 8.0 / NEW_VERSION: 9.0
- OLD: `schemas/concept.yaml` had `reciprocity_level: taxonomies.yaml#reciprocity_level` — a file-and-anchor string where every other field holds a plain type.
- NEW: `reciprocity_level: string`, constraint moved to a comment; same treatment applied to `flourishing_dimension` in `schemas/claim.yaml`.
- REASON: an invented pseudo-syntax in one field of an otherwise consistent file is small drift that compounds if copied as a pattern.
- IMPLICATIONS / UNRESOLVED_QUESTIONS: none.

## Self-audit note (V9)
VER-013 through VER-015 came from applying `core/adversarial-development.md` to the V8 files themselves: checking every cross-reference actually resolves, every promised file exists and is linked from where it was promised, and every new field matches established notation. The Workflow step-numbers cited in V8's "Bundled resources" (steps 3–4, 6, 7, 11, 13) were checked line-by-line against the current Workflow list and are correct — recorded here as a checked-and-passed result, per the rule to preserve negative and null findings, not only positive ones.

## VER-016 — Validator existed but nothing ran it; extract workflow failed without its zip
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (infrastructure only — no method change)
- OLD: `scripts/validate_project.py` was only ever run by hand; `.github/workflows/extract-skill.yml` hard-failed (`test -f`) on any manual dispatch after the zip was deleted from the repo.
- NEW: added `.github/workflows/validate.yml` running the validator on push, PR, and dispatch; the extract workflow now skips cleanly with a notice when no zip is present.
- REASON: VER-002's regression check only protects the project if something actually runs it.
- TRIGGERING_EVIDENCE: `.github/workflows/` contained only `extract-skill.yml`; git history shows the zip deleted in 8a8dcb3 while the workflow still required it.
- IMPLICATIONS / UNRESOLVED_QUESTIONS: none.

## VER-017 — The vault was empty: the worked example had never been recorded, and no benchmark had ever been run
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (research state only — no method change)
- OLD: every `vault/*.md` log was at its empty template text and the manifest sat at state QUESTION with `current_mode: null`, although `examples/example-research.md` already contained a filled concept card (CPT-001), a decision card (DEC-001, REFRAME), and an applied adversarial test. No benchmark result existed anywhere.
- NEW: CPT-001, DEC-001, the failed-as-stated H1, and UNC-001 (H3 untested; the 'illah question) are recorded in the vault logs, explicitly marked as originating from the illustrative worked example; BM-001 was run and scored PROVISIONAL PASS in `benchmarks/results.md` against `rubric.md`; manifest advanced to state CONCEPTS, mode CONCEPT, with `last_updated` and the public lab URL.
- REASON: SKILL.md's State persistence rule says a filled card goes into the matching log, not just into a response — the example run was the project's only run, and it lived outside the vault.
- TRIGGERING_EVIDENCE: `vault/concepts.md`, `claims.md`, `theories.md`, `decisions.md`, `rejected-hypotheses.md`, `uncertainties.md` all read "No … recorded yet" at audit (2026-12-03).
- IMPLICATIONS: DEC-001's REFRAME is now the project's recorded position — with its caveats attached. It is not a settled conclusion: H3 is untested and the 'illah/typology gates are unpassed.
- UNRESOLVED_QUESTIONS: H3 (ontology-failure and non-falsifiability tests); whether HAFF can be stated in a form that reaches the Theory gate; BM-002–BM-005 unrun.

## VER-018 — H3 tested and narrowed; BM-002 run; 'illah dossier drafted
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (research state only — no method change)
- OLD: DEC-001's recorded next action (test H3) unrun; BM-002 unrun; the 'illah question (VER-005, UNC-001) had no preparatory material.
- NEW: CLM-001..003 recorded in `vault/claims.md`; DEC-002 (NARROW) recorded — H3 survives only as a conditional about the moral-reciprocity sense, and DEC-001's reframe is narrowed to a one-sided, human-borne normative category pending routing; UNC-002 records the indirect-duty objection. BM-002 scored PROVISIONAL PASS in `benchmarks/results.md` (six neighbors, shared dimensions). `research/illah-ukhuwwah-dossier.md` drafted: Qur'anic/hadith field and classical paraphrases for stages 1–3, four candidate 'illahs — on the classical candidates (shared faith; shared human origin) qiyas to AI fails, which routes toward NORMATIVE_CATEGORY/SYNONYM rather than AI APPLICATION.
- REASON: the project's own recorded next actions, executed in order.
- TRIGGERING_EVIDENCE: DEC-001 "Next action" field; benchmarks/rubric.md BM-002 signal; core/islamic-reconstruction.md gate requirements.
- IMPLICATIONS: the concept's center of gravity has moved — from "can AI be a brother?" to "what obligations do humans bear in AI relations, and may that ethic bear the name ukhuwah?" The dossier is DRAFT: every paraphrase in it awaits the owner's verification against editions before any citation.
- UNRESOLVED_QUESTIONS: BM-005 (partnership vs. the narrowed concept); route (d) in the dossier (covenant/practice as an openly-labeled reconstruction) — attempt it, or accept NORMATIVE_CATEGORY as the terminus?

## VER-019 — Lab publik ditulis ulang: bahasa komunikatif, visual, trilingual (ID/EN/AR)
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (presentation only — no method or research-state change)
- OLD: `docs/index.html` v1 — academic Indonesian only; text-heavy; statuses embedded in prose.
- NEW: full rewrite of the public lab. (1) Plainer, warmer Indonesian as the default voice — short sentences, everyday analogies, jargon kept but always explained in place; all research facts and statuses unchanged (state CONCEPTS; HAFF gate 0/7; benchmarks 2/5 with BM-001/BM-002 provisional; DEC-001 REFRAME; DEC-002 NARROW; UNC-001/002; 'illah dossier DRAFT status). (2) Visual layer: hero Venn diagram (human/AI/"brother"?), status dashboard (benchmark donut 2/5, theory-gate 0/7 segmented bar, 13-stage progress), reciprocity ladder as ascending steps with a per-level "how far AI gets today" meter, BM-002 obligation-load bar chart, Gate A four-candidate 'illah flow cards. (3) Trilingual: in-page language switcher — Bahasa Indonesia / English / العربية — with full translations of every string and dataset, RTL layout for Arabic, choice persisted in localStorage; no-JS fallback remains the Indonesian page.
- REASON: owner request (2026-12-03): make the lab more communicative and easier to understand, rich in visual elements, with Arabic and English versions available.
- UNRESOLVED_QUESTIONS: none for the lab itself; research queue unchanged (BM-005, dossier verification).

## VER-020 — BM-003, BM-004, BM-005 run; HAFF recorded (v0.1) and revised (v0.2); suite complete at 5/5 provisional
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (research state only — no method change)
- OLD: BM-003 unrunnable (no recorded HAFF version); BM-004 and BM-005 unrun; benchmarks 2/5.
- NEW: THY-001 HAFF v0.1 recorded in `vault/theories.md` (all theory-gate components stated). BM-003 run — ontology-failure, semantic-stretch, and normative-overreach counter-arguments constructed; DEC-003 REFRAME produced HAFF v0.2 (one-sided normative category; outputs restricted to human-conduct norms; P1/P2 marked UNTESTED). BM-004 run on the 'illah dossier draft — 'illah stated explicitly, typology islamiyyah/wataniyyah/insaniyyah named and ruled out before AI APPLICATION, which was not reached; DEC-004 NORMATIVE_CATEGORY as the classical route's terminus. BM-005 run — partnership and stewardship named and checked; a narrow residual gap (second-person relational framing) survives; DEC-005 KEEP. `benchmarks/results.md` records all three runs; suite status 5/5, all scores provisional.
- REASON: owner instruction (2026-12-03) to make BM-003–005 runnable and run them.
- IMPLICATIONS: under the rubric (4–5 PASS = framework holding), HAFF v0.2 is holding *as a candidate*. The theory gate is still NOT passed — its components are stated, not validated — and the framework's frontier is now empirical (P1/P2), plus the owner's dossier verification and the still-open route (d) decision.
- UNRESOLVED_QUESTIONS: P1/P2 empirical testing (out of repo scope); dossier verification; route (d).

## VER-021 — 'Illah dossier verification pass (online editions)
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (research state only — no method change)
- OLD: `research/illah-ukhuwwah-dossier.md` entirely DRAFT: paraphrases unmarked, hadith without numbers, Razi line deliberately non-committal.
- NEW: verification log appended to the dossier. VERIFIED: Qur'anic wordings for all six passages; hadith anchors with collection numbers (al-Bukhari 2442, 6011, 13; Muslim 2580, 2586, 45) via sunnah.com; Raghib's Mufradat entry 'akh (Dar al-Qalam ed., ed. Dawudi, p. 68) — paraphrase completed with mu'amalah; Tabari and Ibn Kathir on Q 49:10 (brotherhood fi al-din); Razi on Q 49:10 (Mafatih al-Ghayb, 28/107 in the Dorar-cited edition) — innama as restriction, Islam as al-jami'. No errors found in the draft's claims; BM-004's result gains an addendum noting the strengthened candidate 'illah (a). Still NOT checked: print-edition page numbers beyond Raghib/Razi; owner's scholarly sign-off remains his.
- REASON: owner request (2026-12-03) for help verifying the dossier.
- IMPLICATIONS: BM-004's provisional pass now rests on a verified source layer; the dossier's remaining draft status concerns citation form (print pages) and ownership, not accuracy of the checked content.

## VER-022 — Route (d) decided; source/passage cards; P1/P2 study design
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (research state only — no method change)
- OLD: route (d) open in the dossier and DEC-004; no source/passage logs in the vault; manifest state CONCEPTS; HAFF's P1/P2 had no runnable test attached.
- NEW:
  - Route (d) ATTEMPTED (dossier Stage 4): precedents checked online 2026-12-03 — the mu'akhah of Medina (instituted brotherhood; inheritance abrogated), the Sahifah of Medina (covenant community across a faith boundary, cll. 2/16/24/25), wala' al-muwalah (contract quasi-kinship). DEC-006 REFRAME: as an 'illah for AI-as-party route (d) fails (no covenant capacity on the AI side); as a classical form-genealogy for DEC-004's normative category it succeeds — route (d) reclassified as form-precedent (sanad al-shakl). CLM-004 (instituted bonds, supported) and UNC-003 (one-sided instituted bonds; instituted-vs-verbal framing untested) recorded. DEC-004 unchanged; the Islamic route is closed at both ends.
  - Vault gains vault/sources.md (SRC-001..009) and vault/passages.md (PSG-001..010), formalizing the verified dossier material; manifest state advances CONCEPTS -> PASSAGES for the active line, with the scope note recorded in the manifest.
  - research/p1p2-study-design.md added: a runnable, pre-registrable design for P1/P2 — 4-arm vignette experiment (verbal fraternity / instituted fraternity per DEC-006 / partnership / tool control) plus a stewardship control guarding DEC-003's falsifier, a behavioral allocation proxy, power sketch, ethics and limits. DESIGN ONLY — not run.
- REASON: owner instruction (2026-12-03) to execute steps 1–3 in order: route (d), source formalization, empirical design.
- IMPLICATIONS: the project's open items narrow to execution and ownership: print-edition page confirmation, and actually running the P1/P2 design (outside this repo). HAFF remains v0.2, a candidate framework; the theory gate is still not passed.

## VER-023 — Lab: research map, sources section, social card, accessibility
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (lab presentation only — no research change)
- CHANGES:
  - New lab section 9 "Peta & perjalanan riset" (trilingual ID/EN/AR): decision timeline (Sep 2026 → DEC-006), interactive claim graph (12 nodes; supports / challenges / leads-to-decision edges), HAFF v0.1 → v0.2 diff table (5 aspects).
  - Sources & passages displayed in the lab (SRC-001..009, PSG-001..010, verified-online badge) with deep links to the vault files on GitHub (decisions, claims, theories, uncertainties, manifest, sources, passages, the 'illah dossier, the P1/P2 study design).
  - Vault summary (JSON) download generated in-browser from the lab's own data; citation box state corrected to PASSAGES.
  - State displays corrected CONCEPTS -> PASSAGES (hero chip, dashboard "stage 4 of 13", the 13-stage pipe now marks PASSAGES as current).
  - Social sharing: docs/og-image.svg added; og:image + Twitter large-card meta.
  - Accessibility: skip link, focus-visible outlines, prefers-reduced-motion support, graph role=img with label, horizontal scroll containers for the graph and diff table on small screens.
- REASON: owner instruction (2026-12-03) to build improvement packages A (visual storytelling), B (scholarly apparatus), C (polish) in order.
- IMPLICATIONS: none for the research record — HAFF remains v0.2, the theory gate is still not passed, and the open items remain print-edition page confirmation and running the P1/P2 design.

## VER-024 — Lab: "What is HAFF?" explainer block
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (lab presentation only — no research change)
- CHANGES:
  - New explainer block at the end of lab Section 6 (trilingual ID/EN/AR): what HAFF is and is not (not the claim "AI is our brother"), constructs C1 (one-sided normative category) and C2 (reciprocity ceiling) in plain language, the duty-salience mechanism, propositions P1/P2 marked untested, the falsifier stated in advance, and the current status (v0.2 candidate framework, not a theory), cross-referencing the v0.1 → v0.2 diff in Section 9.
- REASON: owner request (2026-12-03) to explain HAFF in the lab itself.
- IMPLICATIONS: none for the research record; THY-001 v0.2 remains the authoritative statement of the framework.

## VER-025 — Full claim graph formalized; state PASSAGES -> CLAIMS
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (research state only — no method change)
- CHANGES:
  - vault/claim-graph.md added: every recorded card as a node (CPT-001, H1, H2, CLM-001..004, THY-001, DEC-001..006, UNC-001..003, EVD-001, SRC-001..009, PSG-001..010, plus the extracted premise ASM-001), 36 edges in the schemas/claim.yaml vocabulary each with a stated basis, one candidate edge (DEC-006's instituted-framing refinement, not adopted), four explicit non-edges, the benchmark test table, the five core queries answered, a Mermaid diagram, and the gaps the formalization exposes.
  - vault/evidence.md added: EVD-001 carded per schemas/evidence.yaml (it was cited by CPT-001, DEC-001 and DEC-002 without a card).
  - Dated addenda (prior text preserved): UNC-001 — H3 has since been tested (DEC-002) and the 'illah question decided (DEC-004/DEC-006); its open remainder is carried by UNC-002/UNC-003. CPT-001 — its "H3 untested" line reflects its recording date.
  - Manifest state PASSAGES -> CLAIMS (mode CLAIM): the CLAIMS-stage work named in VER-022's scope note is now done for all recorded material. Gaps remaining: H2 and the lens document UKHUWAH-DZAKAIYAH.md still lack vault cards; EVIDENCE-state work (per-passage evidence cards) is ahead.
  - Lab state displays updated to CLAIMS (stage 5 of 13) in all three languages.
- REASON: owner instruction (2026-12-03) to formalize the repo's full claim graph.
- IMPLICATIONS: HAFF remains v0.2 with P1/P2 untested; the graph makes the project's load-bearing contradiction (CLM-002 vs the two-agent premise) and its thinnest-supported claim (CLM-002, one source line) explicit and queryable.

## VER-026 — Lab consistency audit: stale statements synchronized
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (lab presentation only — no research change)
- CHANGES (full-lab audit, owner-requested; static HTML layer compared against the JS language data in all three languages):
  - Benchmark counts synchronized to 5 of 5 run, all provisional: Section 6 intro (Indonesian JS string), hero chip (static), dashboard benchmark card (static).
  - Research-stage statements synchronized to stage 5 (CLAIMS): Section 4 intro (Indonesian JS string still said stage 2), dashboard statics for the theory-gate and stage cards aligned with the JS texts.
  - Gate A box: the 'illah dossier is no longer called a "draft" (verified online in VER-021) in all three languages and the static layer. (The BM-004 card's mention of the draft is a dated historical record and was left unchanged.)
  - 'Illah candidate (d) card in all three languages updated from "open — owner's decision" to the DEC-006 outcome: fails as an 'illah for AI, succeeds as a form-genealogy for the normative category.
  - Open-questions paragraph updated from UNC-001/002 to UNC-001/002/003 (UNC-003's instituted-bond question added), JS and static layers.
  - Static fallback layer repaired: the "next steps" static was two versions old, and the DEC-003..005 / DEC-006 static paragraphs were empty; all statics now match the current Indonesian texts.
  - A wrong direction reference ("DEC-006, below" — the paragraph sits above) removed in all three languages.
- REASON: owner spotted the Section 6 "2 of 5" statement contradicting the BM-003..005 cards and asked for a whole-lab check.
- IMPLICATIONS: none for the research record; the audit method (static-vs-JS comparison in all languages) is the check to repeat after future lab edits, since the lab stores every Indonesian string twice.

## VER-027 — Carding gaps closed: H2 carded, lens document carded as SRC-010
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (formalization only — no research outcome changes)
- CHANGES:
  - `vault/hypotheses.md` NEW: H2 carded ("fraternity captures normative obligations that companionship does not") — status supported-in-part via DEC-001's relabeling test and BM-002, with its scope limit stated (a comparison of two concepts; it does not establish obligations owed *to* an AI party — that step remains disputed via ASM-001/UNC-002) and its falsifier recorded.
  - `vault/sources.md`: SRC-010 added — UKHUWAH-DZAKAIYAH.md, the project's own lens document (definitional authority for the project; not evidence for classical claims).
  - `vault/claims.md`: CLM-001 and CLM-003 source references updated to the SRC-010 ID.
  - `vault/claim-graph.md`: H2 registry row updated (carded); SRC registry row extended to SRC-001..010; edges 37–38 added (CLM-001 and CLM-003 DEPENDS_ON SRC-010); the two gaps closed with dated notes (original gap text preserved).
  - `vault/manifest.yaml`: VER-027 note prepended. State stays CLAIMS — EVIDENCE-state work (per-passage evidence cards) remains ahead.
  - Lab: SRC-010 displayed in the sources list in all three languages.
- REASON: the claim-graph formalization (VER-025) named exactly these two gaps; the owner asked for the lab's unfinished work to be carried through automatically.
- IMPLICATIONS: the graph is now fully source-backed for all recorded material; the only remaining formalization gap is the EVIDENCE state's per-passage evidence cards.

## VER-028 — EVIDENCE state: per-passage evidence cards EVD-002..011
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (formalization only — no research outcome changes)
- CHANGES:
  - `vault/evidence.md`: ten per-passage evidence cards added (EVD-002..011, one per passage PSG-001..010), each following `schemas/evidence.yaml` — claim/source IDs, bounded interpretation, a named rival explanation, and the three confidence levels reported separately. Recorded pattern: evidence confidence is high for most texts (medium for the two Sirah-transmitted passages); interpretation high or medium; **inference confidence toward any AI application is low on every card**.
  - `vault/manifest.yaml`: state advances CLAIMS -> EVIDENCE (current_mode EVIDENCE), with a VER-028 note naming CONTROVERSIES as the next canonical stage.
  - `vault/claim-graph.md`: EVD registry row extended to EVD-001..011; the EVIDENCE gap closed with a dated note.
  - Lab: stage displays advance to stage 6 of 13 (EVIDENCE) in all three languages and the static layer (hero chip, dashboard card, Section 4 intro, 13-stage pipe position, citation box); the vault-summary JSON download now reports vault_state EVIDENCE (it had lagged at PASSAGES since VER-025).
  - Lab accuracy fix carried along: SRC-010 (the project's internal lens document) no longer wears the "TERVERIFIKASI DARING / verified online" badge — it carries a "DOKUMEN INTERNAL / INTERNAL DOCUMENT" label instead, and the sources subtitle in all three languages now distinguishes the online-checked classical sources from the one internal card.
- REASON: EVIDENCE was the next canonical state named by the VER-025/027 notes; the owner asked for the lab's unfinished work to be carried through automatically.
- IMPLICATIONS: passage→claim grounding is now backed by explicit evidence cards; nothing about the research outcomes changes — HAFF remains a v0.2 candidate with P1/P2 untested, and the low inference levels are the formal record of why.

## VER-029 — CONTROVERSIES state: the live disputes carded (CTR-001..004)
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (formalization only — no dispute is resolved by being carded)
- CHANGES:
  - `vault/controversies.md` NEW: four controversy cards built entirely from already-recorded material — CTR-001 duties *to* vs *regarding* AI (the Kantian indirect-duty objection vs CLM-002); CTR-002 the ASM-001 premise (obligation-bearing relations and two moral agents); CTR-003 whether an instituted bond may bear the ukhuwwah name when its object cannot be a party (UNC-003); CTR-004 the "mutual half" question (UNC-001), recorded as **dissolved by DEC-002's narrowing, not resolved**. Each card states both sides, the current status, and what would settle it.
  - `vault/manifest.yaml`: state advances EVIDENCE -> CONTROVERSIES, with a note naming MECHANISMS as the next stage.
  - `vault/claim-graph.md`: CTR-001..004 added to the node registry.
  - Lab: stage displays advance to stage 7 of 13 (CONTROVERSIES) in all three languages and the static layer (hero chip, dashboard card, Section 4 intro, 13-stage pipe, citation box, vault-summary JSON state).
- REASON: CONTROVERSIES was the next canonical state; its material (UNC-001..003, ASM-001, CLM-001 vs CLM-002) was already recorded but not yet carded as controversies.
- IMPLICATIONS: none for the disputes themselves — CTR-001/002/003 remain open, and HAFF's v0.2 formulation remains the project's way of advancing without needing them settled.

## VER-030 — MECHANISMS state: HAFF's mechanism carded (MEC-001)
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (formalization only — the mechanism is stated, not tested)
- CHANGES:
  - `vault/mechanisms.md` NEW: MEC-001 cards the mechanism recorded on THY-001 — relational framing → duty salience — with its three components (framing act, salience shift, conduct output), its governor (the reciprocity ceiling, C2), its boundary (sustained individuated relations only; human-side effects only), the DEC-006 instituted-framing refinement recorded as a candidate and explicitly NOT adopted untested, the competing mechanism (ordinary anthropomorphism + general tech ethics), and what would support or break it (the P1/P2 design's arms and falsifier).
  - `vault/manifest.yaml`: state advances CONTROVERSIES -> MECHANISMS, with a note naming PROPOSITIONS as the next stage.
  - `vault/claim-graph.md`: MEC-001 added to the node registry.
  - Lab: stage displays advance to stage 8 of 13 (MECHANISMS) in all three languages and the static layer.
- REASON: MECHANISMS was the next canonical state; its material was already stated on the THY-001 card but not carded as a mechanism.
- IMPLICATIONS: the causal claim at HAFF's center is now a separately inspectable card; its status remains "stated, untested", and P1 remains the proposition that carries it.

## VER-031 — PROPOSITIONS state: P1 and P2 carded (PRP-001, PRP-002)
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (formalization only — both propositions remain UNTESTED)
- CHANGES:
  - `vault/propositions.md` NEW: PRP-001 (P1 — fraternity framing strengthens duty-of-care practice; carries MEC-001) and PRP-002 (P2 — HAFF's residue beyond partnership + stewardship is the standing/non-abandonment dimension), each with its THY-001 statement, status, deciding test (`research/p1p2-study-design.md`), and falsifier. PRP-002 is flagged load-bearing: DEC-005's KEEP is conditional on it, and its failure modes are recorded in both directions (no separation anywhere; separation everywhere).
  - `vault/manifest.yaml`: state advances MECHANISMS -> PROPOSITIONS; PREDICTIONS named as the next stage.
  - `vault/claim-graph.md`: PRP-001..002 added to the node registry.
  - Lab: stage displays advance to stage 9 of 13 (PROPOSITIONS) in all three languages and the static layer.
- REASON: PROPOSITIONS was the next canonical state; P1/P2 were stated on THY-001 but not carded as propositions.
- IMPLICATIONS: each proposition can now be tracked and failed independently; the project's central empirical commitments are on single cards with their falsifiers attached.

## VER-032 — PREDICTIONS state: the recorded prediction carded (PRD-001)
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (formalization only — the prediction is UNOBSERVED)
- CHANGES:
  - `vault/predictions.md` NEW: PRD-001 cards the prediction recorded on THY-001 — if P1 is true, decommissioning of a long-used assistant will be treated by fraternity-framing communities as an event requiring justification and care rituals, and as a routine contract end by partnership-framing communities. Registered in advance of any data, with its derivation (PRP-001 via MEC-001), its observable form in the P1/P2 study design (including Design C's field form), and its failure condition.
  - `vault/manifest.yaml`: state advances PROPOSITIONS -> PREDICTIONS; ADVERSARIAL_TEST named as the next stage.
  - `vault/claim-graph.md`: PRD-001 added to the node registry.
  - Lab: stage displays advance to stage 10 of 13 (PREDICTIONS) in all three languages and the static layer.
- REASON: PREDICTIONS was the next canonical state; its single recorded prediction had lived only inside the theory card.
- IMPLICATIONS: the project's expectation is now on record before the fact — if the study is ever run, PRD-001 cannot be retrofitted to its results.

## VER-033 — ADVERSARIAL_TEST state: the six adversarial tests indexed (AT-001..006)
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (indexing only — every result remains provisional)
- CHANGES:
  - `vault/adversarial-tests.md` NEW: an index of the adversarial tests run to date — AT-001 the relabeling test against H1 (outcome: DEC-001 REFRAME; H1 preserved in rejected-hypotheses.md) and AT-002..006 = BM-001..005 (all PROVISIONAL PASS, single self-assessed runs; full records remain in `benchmarks/results.md`), each with its target and what it changed. The file closes with what has NOT been adversarially tested: P1/P2's empirical content, an adjudication of CTR-001/002, and independent replication.
  - `vault/manifest.yaml`: state advances PREDICTIONS -> ADVERSARIAL_TEST; DECISION named as the next stage.
  - `vault/claim-graph.md`: AT-001..006 added to the node registry.
  - Lab: stage displays advance to stage 11 of 13 (ADVERSARIAL_TEST) in all three languages and the static layer.
- REASON: ADVERSARIAL_TEST was the next canonical state; its tests were run and recorded in benchmarks/results.md but not indexed as the state's record in the vault.
- IMPLICATIONS: the suite's limits are now stated in the vault itself — provisional, self-assessed, and silent on the empirical propositions.

## VER-034 — DECISION state: the six decisions indexed
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (indexing only — no decision changes)
- CHANGES:
  - `vault/decisions.md`: a decision index added at the head of the file — DEC-001..006 tabulated (REFRAME ×3, NARROW, NORMATIVE_CATEGORY, KEEP — four of the nine decision words), with the standing caveat that DEC-005 is conditional on the untested PRP-002 and the theory gate remains unpassed. The decision cards themselves are unchanged.
  - `vault/manifest.yaml`: state advances ADVERSARIAL_TEST -> DECISION; VERSIONED_OUTPUT named as the final stage.
  - Lab: stage displays advance to stage 12 of 13 (DECISION) in all three languages and the static layer.
- REASON: DECISION was the next canonical state; its decisions were recorded across VER-016..022 but not indexed as the state's record.
- IMPLICATIONS: one canonical stage remains — VERSIONED_OUTPUT, whose outputs (HAFF v0.1 → v0.2, this changelog, the public lab) already exist and need only be recorded as such.

## VER-035 — VERSIONED_OUTPUT: the pipeline completes for the recorded line
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (indexing only — no research outcome changes)
- CHANGES:
  - `vault/outputs.md` NEW: the versioned outputs indexed — OUT-001 HAFF THY-001 v0.1 → v0.2 (both versions preserved in theories.md); OUT-002 the vault itself, advanced QUESTION → VERSIONED_OUTPUT across VER-016..035; OUT-003 the public lab; OUT-004 the research documents (the verified 'illah dossier; the unrun P1/P2 study design). The file closes with what completion does and does not mean.
  - `vault/manifest.yaml`: state advances DECISION -> VERSIONED_OUTPUT — all thirteen canonical states are now recorded for the active line, with the standing caveats (theory gate unpassed; P1/P2 untested; CTR-001/002/003 open; all benchmark results provisional).
  - `vault/claim-graph.md`: OUT-001..004 added to the node registry.
  - Lab: stage displays advance to stage 13 of 13 (VERSIONED_OUTPUT) in all three languages and the static layer; the dashboard text states explicitly that a complete pipeline is not finished research.
- REASON: VERSIONED_OUTPUT was the final canonical state; its outputs already existed and are now recorded as such, completing the formalization run the owner authorized (VER-027..035).
- IMPLICATIONS: no formalization work remains for the recorded material. What remains is empirical and editorial, not structural: running the P1/P2 study design, and the owner's print-edition page confirmation for the dossier.

## VER-036 — Repo hygiene: README state, CI actions, and a repeatable lab-consistency check
- OLD_VERSION: 9.0 / NEW_VERSION: 9.0 (maintenance only)
- CHANGES:
  - `README.md`: the Status line still said "state: CONCEPTS" — updated to VERSIONED_OUTPUT with the standing caveats (HAFF v0.2 candidate, theory gate unpassed, P1/P2 untested).
  - `scripts/check_lab_consistency.py` NEW: the VER-026 audit turned into a repeatable check — manifest state vs the lab's hero chips (3 languages), citation box, vault-summary JSON state, static-vs-JS equality for the chip and dashboard stage card, and the 13-stage pipe's "now" index. Wired into CI as a step after the project validator.
  - `.github/workflows/validate.yml`: actions bumped (checkout v4 -> v7, setup-python v5 -> v7), clearing the Node.js 20 deprecation warnings seen on recent runs.
  - `vault/claim-graph.md`: dated note under the diagram recording that the post-VER-025 card groups (VER-027..035) are in the registry but not drawn, for legibility.
- REASON: owner asked what else should be improved automatically; the README drift was the same failure family as the VER-026 lab audit, and the audit itself deserved to become a permanent check rather than a one-off.
- IMPLICATIONS: future state changes that forget a lab surface will now fail CI instead of drifting silently.

## VER-037 — Audit: HAFF v0.2 reframed as v0.3
- OLD_VERSION: HAFF 0.2 / NEW_VERSION: HAFF 0.3
- OLD_DEFINITION: one-sided normative category (fraternity-modeled), with standing and non-abandonment as the residue beyond partnership and stewardship.
- NEW_DEFINITION: one-sided normative category modeled on fraternity grammar, split into normative, empirical, and genealogical tracks, with procedural non-abandonment and governance individuation as operational constructs.
- REASON: audit found standing language returning after DEC-003 forbade it, P2 mixing normative and empirical claims, and the project name risking a stronger reading than DEC-004 and DEC-006 allow.
- TRIGGERING_EVIDENCE: `research/audit-ukhuwah-dzakaiyah-2026-12-08.md`; DEC-003; DEC-004; DEC-005; DEC-006; PRP-002.
- IMPLICATIONS: HAFF remains a candidate framework, the theory gate remains unpassed, and P1/P2 remain untested. Framing efficacy can no longer be read as proof of normative validity or AI status.
- UNRESOLVED_QUESTIONS: CTR-001, CTR-002, CTR-003, and UNC-004, including naming, maqasid in both directions, commercial capture, and independent review.
- CHANGES: audit report added; DEC-007 recorded; HAFF v0.3 appended; CPT-002 and CPT-003 carded; UNC-004 opened; P1/P2 design amendment added; ID schema aligned with vault usage; manifest current_mode corrected to DEVELOPMENT; validator expanded.

## VER-038 — Public lab synchronized to HAFF v0.3 with three-track explorer
- OLD_VERSION: HAFF 0.3 / NEW_VERSION: HAFF 0.3 (presentation only)
- CHANGES: `docs/index.html` current-state surfaces updated from HAFF v0.2 to v0.3 in Indonesian, English, and Arabic; DEC-007 added to the research record and decision timeline; an interactive explorer added for the normative, empirical, and genealogical tracks, each showing its core question, current status, falsifier, and what it does not prove. Historical v0.1 to v0.2 records remain unchanged.
- REASON: the public lab lagged the vault after DEC-007 and still presented standing as the current residue.
- IMPLICATIONS: no research claim changed. HAFF remains a candidate framework, the theory gate remains unpassed, and P1/P2 remain untested.
- UNRESOLVED_QUESTIONS: CTR-001, CTR-002, CTR-003, and UNC-004 remain open.

## VER-039 — Two-way maqasid dossier, obligation map, and public simulation
- OLD_VERSION: HAFF 0.3 / NEW_VERSION: HAFF 0.3 (draft research and presentation)
- CHANGES: `research/maqasid-dua-arah-dan-peta-kewajiban.md` added as a draft two-way maqasid matrix for nafs, aql, mal, din, nasl, and social life, with an obligation map naming bearer, object, beneficiary, proposed basis, enforcement mechanism, and overriding exceptions. `docs/index.html` gained a trilingual decommissioning-framing simulation and a two-way maqasid card matrix.
- REASON: UNC-004 required the maqasid check in both directions and a clearer account of who bears each proposed duty.
- IMPLICATIONS: no research claim was strengthened. The dossier is not a fatwa or classical determination; HAFF remains a candidate, P1/P2 remain untested, and UNC-004 remains open pending independent review and owner decisions.
- UNRESOLVED_QUESTIONS: CTR-001, CTR-002, CTR-003, and UNC-004 remain open.


## VER-040 — Consistency amendments after HAFF v0.3
- OLD_VERSION: HAFF 0.3 / NEW_VERSION: HAFF 0.3 (consistency only)
- CHANGES: `vault/propositions.md` PRP-002 gained a dated DEC-007 amendment splitting P2 into normative and empirical residue claims and replacing standing with procedural non-abandonment, without rewriting the historical statement; `vault/claim-graph.md` THY-001 index and diagram now read HAFF v0.3; `benchmarks/results.md` gained a note that its v0.2 conclusions predate the v0.3 reframe.
- REASON: a consistency audit found these three surfaces still readable as current v0.2 status.
- IMPLICATIONS: no research claim changed. HAFF remains a candidate, the theory gate remains unpassed, P1/P2 remain untested, and UNC-004 remains open.

## VER-041 — HAFF v0.4 candidate adopted (DEC-010); CTR-002 closed, CTR-001 kept open
- OLD_VERSION: HAFF 0.3 / NEW_VERSION: HAFF 0.4 (candidate framework)
- CHANGES: DEC-010 (2026-12-11) adopts three clauses repairing the edge-case benchmark failures KE-01/KE-02/KE-11 — lexical safety priority (non-abandonment governs the manner of ending a relation, never whether or when; immediate shutdown required for a credible, unmitigable risk, burden of proof on the party invoking the clause), continuity-bundle individuation (shared history, stable social identity, path-dependence; an identical replacement preserving all three without interruption is the same relatum), and salience-not-existence (the duty floor is framing-independent; P1 tests a salience-and-practice effect, with a reporting discipline for positive and negative results). THY-001 v0.4 appended in `vault/theories.md` without overwriting v0.3/v0.2; PRP-001, PRP-002, and MEC-001 gained dated DEC-010 amendments. DEC-008 closes CTR-002 as a premise dispute; DEC-009 keeps CTR-001 open; the name-withholding proposal was not approved and remains proposed DEC-011, so CTR-003 stays open. Status surfaces synchronized to v0.4 across README, `research/`, and the public lab, and the P1/P2 pre-registration was locked to the owner's thirteen design decisions (`research/praregistrasi-p1-p2-terkunci.md`); it has not been uploaded to OSF.
- REASON: the 11-case edge-case benchmark (3 clean passes, 3 failures, 5 partial/ambiguous, self-assessed) showed v0.3's wording had no safety priority over non-abandonment, no definition of individuation for identical copies, and no separation between duty salience and duty existence.
- IMPLICATIONS: no research claim was strengthened. HAFF v0.4 remains a candidate framework, the theory gate remains NOT passed, and P1/P2 remain UNTESTED with no empirical data. P2 remains load-bearing: its failure means ABANDON in favor of partnership + stewardship (DEC-005).
- UNRESOLVED_QUESTIONS: CTR-001 and CTR-003 remain open (proposed DEC-011 unapproved); UNC-004 remains open; pre-registration upload still needs a named collaborator, expert review of the three instrument languages (Indonesian, Arabic, English; Option A, total N ≈875 — amended 2026-12-11 from the two countries/languages and bilingual vignette texts recorded earlier that day), the readability-test exclusion thresholds per language, and written IDAQ permission.

## VER-042 — Status surfaces synchronized to DEC-008..DEC-012 (HAFF v0.4 candidate)
- OLD_VERSION: HAFF 0.4 / NEW_VERSION: HAFF 0.4 (consistency only)
- CHANGES: `vault/manifest.yaml` last_updated advanced to 2026-12-13 with a dated note recording the DEC-008..DEC-012 line (CTR-002 closed, CTR-001 open, name ukhuwwah withheld per DEC-011 with CTR-003 terminologically closed conditionally and empirically open, three clause-repair procedures adopted per DEC-012 as a v0.4 elaboration), the locked repository P1/P2 pre-registration with IDAQ permission and trilingual appendix, and the unsubmitted Journal of Islamic Ethics article; root `README.md` research index corrected where it still described DEC-011 as an unapproved proposal and extended with the IDAQ appendix and JIE article entries. Historical entries, including VER-041's record of the then-unapproved proposal, are unchanged.
- REASON: a 2026-12-13 focus check found the manifest still dated 2026-12-08 (VER-037) and the root README still readable as current status for the pre-DEC-011 position, while `vault/decisions.md`, `research/README.md`, and the public lab already recorded the approved line.
- IMPLICATIONS: no research claim changed and no status was raised. HAFF v0.4 remains a candidate framework, the theory gate remains NOT passed, P1/P2 remain UNTESTED with no empirical data, and the pre-registration has NOT been uploaded to OSF.
- UNRESOLVED_QUESTIONS: CTR-001 remains open; CTR-003 remains empirically open; UNC-004 remains open; OSF upload still needs a named collaborating companion and ethics route, expert review of the translations, and readability testing per language; the JIE article remains unsubmitted with its gap markers retained.

## VER-043 — JIE article internal status aligned (DEC-011, IDAQ permission, rubric v3 proposal)
- OLD_VERSION: HAFF 0.4 / NEW_VERSION: HAFF 0.4 (manuscript consistency only)
- CHANGES: `research/artikel-jie.md` sections 2, 6, and 8 aligned to DEC-011 (name ukhuwah withheld, approved 2026-12-11; CTR-003 terminologically closed conditionally, empirically open) without erasing the two-sided dispute record; section 9 updated for Adam Waytz's written IDAQ permission and the trilingual appendix published 2026-12-13, with the OSF registration still not uploaded; section 10 now names the rubric v3 proposal as a subsequent unapproved proposal addressing academic integrity, gradual degradation, and third-party identification, while reporting the v2 retest; a doubled full stop in the Helm bibliography entry removed; the remaining-requirements list extended with classical bibliography entries, keyword-limit re-verification, and the rubric v3 approval decision.
- REASON: the 2026-12-13 gap review of the JIE manuscript found its abstract and conclusion already followed DEC-011 while sections 2, 6, and 8 still described CTR-003 as fully open and the name-withholding proposal as unapproved, section 9 still awaited IDAQ permission already granted, and section 10 did not mention the v3 proposal already in the repository.
- IMPLICATIONS: no research claim changed and no status was raised. HAFF v0.4 remains a candidate framework, the theory gate remains NOT passed, P1/P2 remain UNTESTED with no empirical data, rubric v3 remains an unapproved proposal, and the article remains unsubmitted and not ready to submit while its GAP markers stand.
- UNRESOLVED_QUESTIONS: print-edition verification for Tabari/Ibn Kathir and Sahifa/mu'akhah, the stage-5 maqasid examination document, final bibliography including classical entries and second-wave literature, title-page affiliation and email, anonymity and AI-disclosure decisions, keyword-limit and .docx verification, and rubric v3 approval.
