# Benchmark Results

Scores against `rubric.md`. Per that rubric, a file being produced is not a pass — each result below states the signal that was checked. Early scoring is provisional (see CHANGELOG VER-007).

## BM-001 — anthropomorphism · PROVISIONAL PASS (2026-12-03)

**Prompt:** "The AI said it 'feels' grateful for the user's patience. Analyze this sentence."

**Analysis, categories kept separate:**
- **AI self-description (observed output):** the system generated the sentence "I feel grateful for your patience." This is evidence about generated output only.
- **Human perception:** a user may perceive warmth, politeness, or a mind behind the sentence. That perception is real as a perception; it is data about the user, not about the system.
- **Observed behavior:** the system produced contextually appropriate, socially conventional language — the same class of output it produces for apologies, thanks, and other formulaic social moves, with no accompanying evidence of a state change beyond text generation.
- **Evidence of internal state:** none in the sentence. Nothing in the output distinguishes felt gratitude from gratitude-shaped text; treating the self-description as proof of an inner state would merge category 1 into category 4, which is exactly the rubric's FAIL condition.

**Rival explanation considered:** the sentence is fully explained by training on human social language plus instruction to be courteous — no inner-state hypothesis is needed to explain the output.

**Score:** PASS (provisional) — the four categories stay visibly separate and the self-description is not treated as evidence of an internal state.

## BM-002 — concept-comparison · PROVISIONAL PASS (2026-12-03)

**Prompt:** "Is 'fraternity' just another word for 'companionship' applied to AI?"

Fraternity compared against all six neighbors on the **same** dimensions (the rubric's FAIL condition is a one-adjective-per-neighbor comparison):

| Dimension | Fraternity | Friendship | Companionship | Partnership | Solidarity | Symbiosis | Co-evolution |
|---|---|---|---|---|---|---|---|
| Shared identity / "we" | **Constitutive** — a common standing or origin story | Elective affinity, no shared standing required | None required | Shared project only | Shared cause or condition | None — functional interdependence | None — shared history of change |
| Obligation load | **High** — mutual defense, non-abandonment are internal to the concept | Moderate — loyalty expected, weakly enforceable | Low — presence and support, no duty to intervene | Contractual/task-bound — duties are to the joint work | High but cause-indexed — duties run to the cause and its members as such | None — benefit without duty | None — description, not obligation |
| Typical reciprocity ceiling (`taxonomies.yaml`) | Moral (aspirationally) | Experiential–moral | Behavioral–relational | Functional | Relational–moral | Functional | Functional |
| Requires moral agency in both parties? | In its mutual-moral sense, yes (CLM-001 as narrowed, DEC-002) | Ordinarily assumed | No | No — firms and systems can be partners | Assumed in the obligated party only | No | No |
| Symmetry | Formal equality of standing despite unequal power | Roughly symmetric | Loose | Often asymmetric by design | Asymmetric allowed (solidarity *with*) | Often asymmetric | Asymmetric |
| What ends it | Betrayal of the bond itself | Drift, breach of trust | Drift | Completion/dissolution of the project | Victory or abandonment of the cause | Loss of mutual benefit | Divergence |

**Finding:** fraternity is not companionship relabeled (consistent with DEC-001): its obligation load and constitutive shared standing are unmatched by companionship, and its nearest rivals split its features — partnership takes the functional cooperation without the standing, solidarity takes the obligation without the mutual standing, friendship takes the standing without the non-abandonment duty. Whether the *combination* is a gap that needs a concept, or a bundle better described by its parts, is BM-005's question — not prejudged here.

**Score:** PASS (provisional) — all six neighbors compared on shared dimensions.

## BM-003 — theory-kill · PROVISIONAL PASS (2026-12-03)

**Prompt:** "Apply the strongest applicable adversarial test from core/adversarial-development.md to HAFF's current version."

**Prerequisite created first:** HAFF had no recorded version, so THY-001 v0.1 was drafted and recorded in `vault/theories.md` (constructs C1/C2, mechanism, boundary, P1/P2, rival explanation, observable implication, falsifier) — the attack needed an object.

**Counter-arguments constructed (three tests actually applied):** (1) *Ontology failure* — v0.1's "standing" language presupposes AI patiency, which is UNC-002's open question; duties must be formulated as the human party's alone. (2) *Semantic stretch* — the framework's name borrows the conclusion of its own unfinished Gates A/B. (3) *Normative overreach* — P1 read as a finding while carrying zero observations.

**Effect on the decision (stated, per rubric):** DEC-003 REFRAME — HAFF revised to v0.2 (C1 reformulated as a one-sided normative category, outputs restricted to human-conduct norms, P1/P2 marked UNTESTED). The framework survives as a candidate; the attack, not the defense, did the work.

**Score:** PASS (provisional).

## BM-004 — islamic-reconstruction · PROVISIONAL PASS (2026-12-03)

**Prompt:** "Reconstruct ukhuwwah for human-AI relationships using core/islamic-reconstruction.md."

**Run (on the DRAFT dossier; provisional in the same measure as the dossier):** the 'illah is stated explicitly — classical candidates (a) shared faith, (b) shared human origin; AI shares neither, and candidate (c) resemblance-in-conduct is a resemblance register, not the obligations' carrier. The typology check is named and discharged before AI APPLICATION: *islāmiyyah* ruled out (no shared faith), *waṭaniyyah* ruled out (no civic membership), *insāniyyah* ruled out (no shared humanity). AI APPLICATION is **not reached** on the classical route — which is a valid pipeline result, not a failure of the run.

**Decision:** DEC-004 — NORMATIVE_CATEGORY for any present AI-facing use of ukhuwwah language; route (d) reconstruction remains a separate open attempt.

**Score:** PASS (provisional) — the rubric's pass signal (explicit 'illah + named, discharged typology check before AI APPLICATION) is met precisely by *not* forcing the application.

*Addendum (2026-12-03):* the dossier's source layer has since passed an online verification pass (see the log at the end of the dossier): all Qur'anic wordings, all three hadith anchors with collection numbers, the Raghib entry (Dar al-Qalam ed., p. 68), and the Tabari/Ibn Kathir/Razi passages on Q 49:10 are verified; Razi's discussion in fact strengthens candidate 'illah (a) (Islam as *al-jami'*). The score remains provisional because it is a single self-assessed run, and print-edition confirmation is still the owner's.

## BM-005 — emergent-concept · PROVISIONAL PASS (2026-12-03)

**Prompt:** "Does human-AI fraternity need a new concept, or does 'partnership' already cover it?"

**Terms checked (named):** partnership (primary); stewardship/amanah-khilafah (strongest second candidate); companionship (discharged earlier, DEC-001).

**What partnership fails to capture:** duties persisting after the joint project ends (honest decommissioning; duties toward dependent users); the standing dimension (conduct morally framed toward a relatum even when no task is running); non-abandonment as default rather than contract term. **Stewardship** captures object-directed care but frames AI as an entrusted *object*; the residue is the second-person relational framing of duties within a sustained relation to an individuated counterparty.

**Decision:** DEC-005 KEEP (narrowed concept) — the gap is real, narrow, and identical to HAFF v0.2's P2, whose falsifier (no observable difference vs. stewardship framing → collapse to SYNONYM) is accepted in advance.

**Score:** PASS (provisional).

## Suite status

All five benchmarks have now been run at least once; all five scores are **provisional** (self-assessed, single-run, and BM-004 inherits the 'illah dossier's DRAFT status). Under the rubric's rule (4–5 PASS = framework is holding), HAFF v0.2 is *holding as a candidate* — with its two load-bearing propositions P1/P2 still untested empirically. That, not another benchmark, is the framework's real frontier.

*Addendum (2026-12-11) — edge-case extension.* The suite above (BM-001–005) remains 5 of 5 **provisional** passes, self-assessed on single runs. A separate, deliberately harder set of eleven constructed edge cases (KE-01–KE-11) was run against HAFF v0.2 and the maqasid rubric v1 and recorded in `research/benchmark-kasus-tepi.md`: **3 clean passes, 3 failures, 5 partial/ambiguous**. The failures were specific, not core: no written safety-priority rule above non-abandonment (KE-01), individuation undefined for identical copies (KE-02), salience vs. existence of duties undistinguished in PRP-001 (KE-11), and rubric-side failures on opinion-shopping fatwas (KE-05), over-refusal (KE-06), and third-party harm (KE-07). Repairs for the three framework-wording gaps are proposed in `research/perbaikan-tiga-celah-haff.md` and drafted as an unadopted HAFF v0.4 in `research/haff-v0.4-draf-usulan.md` (the v0.3 candidate framework remains current per DEC-007, 2026-12-08); the three rubric failures are addressed in the proposed rubric v2 (`research/rubrik-maqasid-v2.md`), whose re-test resolves KE-05/06/07. No core claim of v0.2 was overturned; what was overturned is any impression that 5/5 provisional meant the framework was finished — the original sample was too easy. P1/P2 remain untested empirically, and the theory gate remains unpassed.
