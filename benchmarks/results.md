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

## BM-002 – BM-005 — not yet run

No results recorded. BM-003 (theory-kill against HAFF) cannot be run meaningfully until HAFF has a recorded version in `vault/theories.md`; BM-004 requires the 'illah work in UNC-001.
