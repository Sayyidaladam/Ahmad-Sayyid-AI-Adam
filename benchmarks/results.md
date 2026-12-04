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

## BM-003 – BM-005 — not yet run

BM-003 (theory-kill against HAFF) cannot be run meaningfully until HAFF has a recorded version in `vault/theories.md`. BM-004's 'illah preparation now exists as a draft (`research/illah-ukhuwwah-dossier.md`) but the benchmark itself has not been run or scored. BM-005 is the recorded next benchmark (see DEC-002).
