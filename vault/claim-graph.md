# Claim Graph — full formalization (2026-12-03, VER-025)

The project's claim graph, formalized over **all** cards recorded in the vault to date, following `core/claim-graph.md` and the relation vocabulary of `schemas/claim.yaml` (SUPPORTS, CONTRADICTS, QUALIFIES, DEPENDS_ON, REFINES, REFRAMES, CHALLENGES).

**Conventions.** (1) An edge is recorded only where a vault card, a passage card's "Used by" field, or a decision's Evidence/Material fields actually state the relation; the basis is cited per edge. (2) Textual grounding (a decision or claim resting on a passage) is expressed as DEPENDS_ON. (3) Benchmarks are *tests*, not claims: they are listed in their own table, since TESTS is not a schema relation. (4) Relations a card explicitly *denies* are recorded as non-edges — in this project they carry as much information as the edges. (5) One premise that CLM-001 depends on but no card names is extracted and labeled ASM-001; it is a graph artifact, not a vault card.

## Node registry

| ID | Type | Statement (short) | Status | Recorded in |
|---|---|---|---|---|
| CPT-001 | concept | companionship: sustained mutual presence/support, no required normative obligation | candidate | vault/concepts.md |
| H1 | hypothesis | fraternity is merely companionship relabeled | **rejected** (relabeling test) | vault/rejected-hypotheses.md |
| H2 | hypothesis | fraternity captures normative obligations companionship does not | supported-in-part via DEC-001; carded VER-027 | vault/hypotheses.md |
| ASM-001 | premise (extracted) | obligation-bearing relations require two moral agents | disputed (by CLM-002) | extracted from CLM-001, vault/claims.md |
| CLM-001 | claim | H3: fraternity requires mutual moral agency, so it cannot currently apply to AI | contested — narrowed by DEC-002 | vault/claims.md |
| CLM-002 | claim | obligation can be one-sided (future generations, the dead, animals) | candidate; objected to in UNC-002 | vault/claims.md |
| CLM-003 | claim | "fraternity" in this project is polysemous (six senses) | supported (internal) | vault/claims.md |
| CLM-004 | claim | the tradition contains instituted bonds with fraternity-grade obligations (mu'akhah, Sahifah) | supported (textual) | vault/claims.md |
| THY-001 | theory card | HAFF v0.3 — one-sided normative category (fraternity-modeled), split into normative, empirical, and genealogical tracks (DEC-007) | candidate framework; gate NOT passed; P1/P2 UNTESTED | vault/theories.md |
| DEC-001 | decision | REFRAME — fraternity ≠ companionship relabeled | recorded | vault/decisions.md |
| DEC-002 | decision | NARROW — H3 survives only as a moral-rung conditional | recorded | vault/decisions.md |
| DEC-003 | decision | REFRAME — HAFF v0.1 → v0.2 after BM-003 | recorded | vault/decisions.md |
| DEC-004 | decision | NORMATIVE_CATEGORY — classical route's terminus; AI APPLICATION not reached | recorded | vault/decisions.md |
| DEC-005 | decision | KEEP — narrowed concept; residue = second-person framing (= P2) | recorded | vault/decisions.md |
| DEC-006 | decision | REFRAME — route (d) is form-precedent, not 'illah | recorded | vault/decisions.md |
| UNC-001 | uncertainty | can AI meet the "mutual" half of an obligation-bearing relation? | open, partially superseded (see addendum) | vault/uncertainties.md |
| UNC-002 | uncertainty | duties *to* vs *regarding* a non-agent; the name "ukhuwah" | open | vault/uncertainties.md |
| UNC-003 | uncertainty | instituted bonds whose object cannot be a party; instituted vs verbal framing | open | vault/uncertainties.md |
| OUT-001..004 | versioned outputs | HAFF v0.1 -> v0.2; the vault (QUESTION -> VERSIONED_OUTPUT); the public lab; the research documents | indexed VER-035 | vault/outputs.md |
| AT-001..006 | adversarial tests | relabeling test (H1) + BM-001..005 suite | all run; all provisional | vault/adversarial-tests.md; benchmarks/results.md |
| PRD-001 | prediction | decommissioning treated as a care event (fraternity framing) vs routine contract end (partnership framing) | registered in advance; UNOBSERVED | vault/predictions.md |
| PRP-001..002 | propositions | P1: fraternity framing strengthens duty-of-care practice; P2: HAFF's residue beyond partnership+stewardship is standing/non-abandonment | both UNTESTED; PRP-002 load-bearing | vault/propositions.md |
| MEC-001 | mechanism | relational framing -> duty salience (HAFF's mechanism; governor: reciprocity ceiling) | stated, untested | vault/mechanisms.md |
| CTR-001..004 | controversies | duties to vs regarding AI; the ASM-001 premise; the ukhuwwah name for non-party instituted bonds; the "mutual half" question (dissolved) | CTR-001/002/003 open; CTR-004 dissolved by narrowing | vault/controversies.md |
| EVD-001..011 | evidence | EVD-001: users report companionship-like value (self-report); EVD-002..011: per-passage evidence cards for PSG-001..010, three confidence levels separated | carded VER-025 (EVD-001) and VER-028 (EVD-002..011) | vault/evidence.md |
| SRC-001..010 | sources | Qur'an; Bukhari; Muslim; Raghib; Tabari; Ibn Kathir (Tafsir); Razi; Ibn Hisham; Ibn Kathir (al-Bidayah); the project's lens document | SRC-001..009 verified online 2026-12-03; SRC-010 internal | vault/sources.md |
| PSG-001..010 | passages | Q 49:10; 3:103; 9:11; 59:10; 49:13; 17:27; Raghib on أخ; Razi on 49:10; Sahifah; mu'akhah | verified online 2026-12-03 | vault/passages.md |

## Edges

| # | Source | Relation | Target | Basis |
|---|---|---|---|---|
| 1 | H1 | CONTRADICTS | CPT-001 (its distinguishing feature: fraternity's extra normative load) | rejected-hypotheses.md; DEC-001 rationale |
| 2 | H2 | SUPPORTS | DEC-001 | example-research.md; DEC-001 "what survived" is H2's content |
| 3 | DEC-001 | REFRAMES | H1 | decisions.md DEC-001 (outcome REFRAME, not ABANDON) |
| 4 | DEC-001 | DEPENDS_ON | CPT-001 | DEC-001 rationale rests on the fraternity/companionship distinction |
| 5 | DEC-001 | DEPENDS_ON | EVD-001 | DEC-001 Evidence IDs |
| 6 | EVD-001 | SUPPORTS | CPT-001 | concepts.md, CPT-001 Evidence line |
| 7 | CLM-001 | DEPENDS_ON | ASM-001 | claims.md: "DEPENDS_ON the premise that obligation-bearing relations require two moral agents" |
| 8 | CLM-001 | DEPENDS_ON | CPT-001 | claims.md, CLM-001 Source IDs |
| 9 | CLM-002 | CHALLENGES | CLM-001 | claims.md, CLM-002 Relations |
| 10 | CLM-002 | CONTRADICTS | ASM-001 | claims.md: CLM-002 challenges CLM-001's first premise, which is ASM-001 |
| 11 | CLM-002 | SUPPORTS | DEC-002 | uncertainties.md UNC-002: "DEC-002's narrowing leans on CLM-002" |
| 12 | CLM-003 | QUALIFIES | CLM-001 | claims.md, CLM-003 Relations |
| 13 | CLM-003 | QUALIFIES | DEC-001 | claims.md, CLM-003 Relations |
| 14 | CLM-003 | DEPENDS_ON | PSG-007 | passages.md: PSG-007 "Used by: CLM-003 (polysemy)" |
| 15 | PSG-004 | SUPPORTS | CLM-002 | passages.md: PSG-004 "supports CLM-002's one-sided-obligation discussion" |
| 16 | DEC-002 | REFINES | CLM-001 | decisions.md DEC-002: H3 survives only narrowed |
| 17 | DEC-002 | REFINES | DEC-001 | decisions.md DEC-002 title: "DEC-001's REFRAME narrowed with it" |
| 18 | DEC-002 | DEPENDS_ON | CLM-001, CLM-002, CLM-003; EVD-001 | DEC-002 Evidence IDs |
| 19 | THY-001 | DEPENDS_ON | DEC-002 | theories.md: C2's moral-rung closure cites DEC-002 |
| 20 | DEC-003 | REFRAMES | THY-001 | decisions.md DEC-003 (v0.1 → v0.2) |
| 21 | DEC-004 | DEPENDS_ON | PSG-001..008 | DEC-004 pipeline run: "Stage 1–3 material stands as drafted" (dossier stages 1–3 = PSG-001..008) |
| 22 | THY-001 | DEPENDS_ON | DEC-004 | theories.md: "BM-004 outcome (DEC-004) fixes the framework's Islamic-side status" |
| 23 | DEC-005 | SUPPORTS | THY-001 | decisions.md DEC-005: the surviving residue "is exactly HAFF v0.2's P2"; outcome KEEP |
| 24 | CLM-004 | SUPPORTS | DEC-006 | claims.md, CLM-004 Relations |
| 25 | DEC-006 | DEPENDS_ON | PSG-009, PSG-010 | passages.md "Used by: CLM-004; DEC-006"; DEC-006 Material |
| 26 | DEC-006 | SUPPORTS | DEC-004 | decisions.md DEC-006: DEC-004 unchanged; a form-genealogy is attached to its terminus |
| 27 | UNC-001 | QUALIFIES | DEC-001 | decisions.md DEC-001 Uncertainties |
| 28 | UNC-002 | QUALIFIES | CLM-002 | claims.md, CLM-002 Status |
| 29 | UNC-002 | QUALIFIES | DEC-002 | decisions.md DEC-002 Uncertainties |
| 30 | UNC-003 | QUALIFIES | CLM-004 | claims.md, CLM-004 Relations (the agent-party limit) |
| 31 | UNC-003 | QUALIFIES | DEC-006 | uncertainties.md UNC-003, opened by DEC-006 |
| 32 | PSG-001..006 | DEPENDS_ON | SRC-001 | passages.md, Source fields |
| 33 | PSG-007 | DEPENDS_ON | SRC-004 | passages.md |
| 34 | PSG-008 | DEPENDS_ON | SRC-007 | passages.md |
| 35 | PSG-009 | DEPENDS_ON | SRC-008, SRC-009 | passages.md |
| 36 | PSG-010 | DEPENDS_ON | SRC-008, SRC-002 | passages.md |
| 37 | CLM-001 | DEPENDS_ON | SRC-010 | claims.md, CLM-001 Source IDs |
| 38 | CLM-003 | DEPENDS_ON | SRC-010 | claims.md, CLM-003 Status (internal document check) |

**Candidate edge (recorded, not adopted):** DEC-006 → REFINES → THY-001's mechanism ("the operative framing is characteristically *instituted*") — forwarded by DEC-006 as a testable contrast inside the P1/P2 design, explicitly *not* adopted untested; it enters the graph as an edge only if the study or a later decision adopts it.

## Explicit non-edges

| Non-edge | Reason | Basis |
|---|---|---|
| CLM-004 ↛ AI APPLICATION | both precedents join agent parties; the claim supports a form-genealogy only | claims.md, CLM-004 Relations |
| Route (d) ↛ 'illah for AI | AI cannot covenant or reciprocate; reclassified as form-precedent (sanad al-shakl) | DEC-006 |
| THY-001 ↛ AI patiency/consciousness | v0.2 boundary: outputs are human-conduct norms only, no evidence about AI's status in either direction | theories.md THY-001 v0.2 |
| DEC-004 ↛ AI APPLICATION | all three typologies ruled out before the application step | DEC-004 |

## Tests applied (benchmarks — not schema relations)

| Test | Applied to | Produced / informed |
|---|---|---|
| BM-001 (anthropomorphism / relabeling) | H1, CPT-001 via the worked example | vault seeding; DEC-001's recording |
| BM-002 (six-neighbor comparison) | the narrowed concept vs friendship, companionship, partnership, solidarity, symbiosis, co-evolution | supports DEC-002's resulting position |
| BM-003 (kill the theory) | THY-001 v0.1 | DEC-003 (REFRAME → v0.2) |
| BM-004 (Islamic reconstruction) | 'illah dossier, stages 1–3 | DEC-004 (NORMATIVE_CATEGORY) |
| BM-005 (does partnership cover it?) | DEC-002's narrowed concept | DEC-005 (KEEP; residue = P2) |

All benchmark scores remain **provisional** (single, self-assessed runs — `benchmarks/results.md`).

## The core queries, answered (per `core/claim-graph.md`)

1. **Claims with only one supporting source:** CLM-002 — no SRC/PSG card of its own; it rests on stated examples (future generations, the dead, animals) plus PSG-004's discussion support (edge 15). CLM-001 rests on one internal document (`UKHUWAH-DZAKAIYAH.md`, uncarded as a source) plus CPT-001.
2. **Strongest contradictions:** CLM-002 vs ASM-001 (edges 9–10) — the graph's load-bearing contradiction; it is what forced DEC-002's narrowing. Second: UNC-002's indirect-duty objection vs the "duties *to*" reading of CLM-002.
3. **Unsupported conclusions:** none asserted. The two claims that would be unsupported if asserted — P1 and P2 — are carried inside THY-001 explicitly marked UNTESTED, with a written study design (`research/p1p2-study-design.md`).
4. **Claims dependent on disputed assumptions:** CLM-001 on ASM-001 (disputed); THY-001's P2 on the second-person residue being real (its rival explanation — ordinary anthropomorphism + general tech ethics — is recorded on the theory card).
5. **Evidence that could falsify a proposition:** for P1/P2, the controlled comparison specified in the study design (fraternity vs instituted-fraternity vs partnership vs stewardship vs tool framing; non-abandonment subscale decisive for P2). No other proposition in the graph currently has a specified falsifier — H3's reopening condition (independently specified criteria for moral agency) is recorded in DEC-002.

## Gaps this formalization exposes

- **H2 has no vault card.** It lives only in `examples/example-research.md`, yet CPT-001's objection and DEC-001's outcome both turn on it. A hypothesis card is owed.
  - *Closed 2026-12-03 (VER-027): H2 is carded in `vault/hypotheses.md`, with its scope limit stated (concept comparison only; the AI-directed extension remains disputed via ASM-001/UNC-002).*
- **UKHUWAH-DZAKAIYAH.md is an uncarded source** for CLM-001 and CLM-003 (the project's own lens document). An SRC card is owed if the graph is to be fully source-backed.
  - *Closed 2026-12-03 (VER-027): carded as SRC-010 in `vault/sources.md`; edges 37–38 record the grounding; CLM-001/CLM-003 source references updated to the SRC-010 ID.*
- **EVD-001 was uncarded until this version** — now recorded in `vault/evidence.md` per `schemas/evidence.yaml`.
- **EVIDENCE-state work remains ahead:** passage→claim grounding is recorded here as DEPENDS_ON edges, but per-passage evidence cards (with the three confidence levels separated) have not been written; that is the next state's work, not this one's.
  - *Closed 2026-12-03 (VER-028): per-passage evidence cards EVD-002..011 are written in `vault/evidence.md`; the manifest advances to EVIDENCE. Pattern recorded on the cards: inference confidence toward AI is low on every card, including where evidence confidence is high.*
- Two stale lines were corrected by dated addenda in this version (prior text preserved, per `core/versioning.md`): CPT-001's "H3 untested" and UNC-001's "H3 is untested" — H3 was tested in DEC-002, and the 'illah question was decided in DEC-004/DEC-006.

## Diagram (core graph; SRC/PSG grounding edges omitted for legibility)

*Update (VER-036): the diagram below is the VER-025 core graph. Card groups formalized after VER-025 — H2's card and SRC-010 (VER-027), EVD-002..011 (VER-028), CTR-001..004 (VER-029), MEC-001 (VER-030), PRP-001..002 (VER-031), PRD-001 (VER-032), AT-001..006 (VER-033), OUT-001..004 (VER-035) — are in the node registry above but are not drawn here, for the same legibility reason.*

```mermaid
graph LR
  H1 -->|CONTRADICTS| CPT001[CPT-001]
  H2 -->|SUPPORTS| DEC001[DEC-001 REFRAME]
  DEC001 -->|REFRAMES| H1
  DEC001 -->|DEPENDS_ON| CPT001
  EVD001[EVD-001] -->|SUPPORTS| CPT001
  DEC001 -->|DEPENDS_ON| EVD001
  CLM001[CLM-001 H3] -->|DEPENDS_ON| ASM001[ASM-001 premise]
  CLM001 -->|DEPENDS_ON| CPT001
  CLM002[CLM-002] -->|CHALLENGES| CLM001
  CLM002 -->|CONTRADICTS| ASM001
  CLM002 -->|SUPPORTS| DEC002[DEC-002 NARROW]
  CLM003[CLM-003] -->|QUALIFIES| CLM001
  CLM003 -->|QUALIFIES| DEC001
  DEC002 -->|REFINES| CLM001
  DEC002 -->|REFINES| DEC001
  THY001[THY-001 HAFF v0.3] -->|DEPENDS_ON| DEC002
  DEC003[DEC-003] -->|REFRAMES| THY001
  THY001 -->|DEPENDS_ON| DEC004[DEC-004 NORMATIVE_CATEGORY]
  DEC005[DEC-005 KEEP] -->|SUPPORTS| THY001
  CLM004[CLM-004] -->|SUPPORTS| DEC006[DEC-006]
  DEC006 -->|SUPPORTS| DEC004
  UNC002[UNC-002] -.->|QUALIFIES| CLM002
  UNC003[UNC-003] -.->|QUALIFIES| DEC006
```
