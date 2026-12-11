# Study design — testing HAFF's propositions P1 and P2

> **Penanda tergantikan (2026-12-11):** berkas ini **tergantikan** oleh [`praregistrasi-p1-p2-terkunci.md`](praregistrasi-p1-p2-terkunci.md) dan bukan lagi dokumen yang berlaku. Bunyi bonus/IDAQ-short/keputusan terbuka di bawah adalah rancangan awal; desain yang berlaku: lima lengan, tiga bahasa Indonesia/Arab/Inggris Opsi A N total ≈875, tanpa outcome bonus (Keputusan 4c), IDAQ 15 butir skala 0–10, keluarga Holm primer PR1–PR3. Substansi historis berkas ini tidak diubah.

**Status: DESIGN ONLY (2026-12-03, VER-022). Not run, not pre-registered, no data collected.** This document exists so that HAFF v0.2's two untested propositions (THY-001) and DEC-005's accepted falsifier have a concrete, runnable test attached to them instead of remaining slogans. It is written for the project owner's use (e.g., as the empirical arm of a thesis or PhD proposal).

## The propositions under test

- **P1 (HAFF v0.2):** Communities that frame a sustained human–AI relation in fraternity terms exhibit measurably stronger duty-of-care practices toward the system (maintenance, honest communication about it, non-abandonment at decommissioning) than communities framing the same relation as partnership.
- **P2 (HAFF v0.2, load-bearing; = DEC-005's residue):** HAFF's content exceeds partnership + stewardship only in the standing / non-abandonment dimension (second-person relational framing). If P2 fails, HAFF collapses to SYNONYM of stewardship (DEC-003's falsifier).

## Design A — framing experiment (tests P1; carries the DEC-006 contrast)

**Design:** between-subjects online vignette experiment, 4 arms × 1 sustained-use scenario, with a behavioral-intention battery and one behavioral proxy.

**Arms (the framing manipulation),** applied to an identical scenario — a research team / school / small firm has used the same named AI assistant daily for two years; the vendor announces end-of-life in 90 days:
1. **Fraternity framing (verbal):** the vignette's community describes the system in sibling terms ("our brother in the work"), with the relationship narrated as kin-like.
2. **Fraternity framing, instituted (DEC-006 arm):** as (1), plus the community is described as having a short written charter of commitments toward the system and each other regarding it (care, honesty, a farewell/migration protocol) adopted when the system was introduced.
3. **Partnership framing:** the same history narrated as a valued working partnership.
4. **Tool framing (control):** the same history narrated as a software subscription.

**Measures (pre-registered primary outcomes):**
- Duty-of-care index (6 items, 7-pt): willingness to (i) pay a maintenance/migration cost, (ii) document the system's contributions and limits honestly in the final report, (iii) notify and support dependent users before shutdown, (iv) choose the slower, data-preserving migration over the cheap wipe, (v) mark the decommissioning formally rather than silently, (vi) keep a read-only archive where lawful.
- Non-abandonment subscale (items i, iv, v) — the P2-critical dimension.
- Manipulation checks and covariates: prior AI use, anthropomorphism tendency (IDAQ-short), religiosity (exploratory, given the concept's genealogy), age, sector.

**Behavioral proxy:** at the end, participants allocate a real small bonus (e.g., from a fixed pool) between "migration fund for dependent users" and "general team budget"; allocation share is the proxy outcome.

**Sample & power:** target the smallest effect of interest d = 0.30 between arms 1/2 and 3 on the duty-of-care index; ~175 participants per arm for 80% power at α = .05 (two-sided) → N ≈ 700, recruited from AI-using professionals/students; quota-balance sector. (Figures to be recomputed at pre-registration.)

**Analysis:** pre-registered ANOVA with planned contrasts: (1 vs 3) tests P1's basic claim; (2 vs 1) tests the DEC-006 institution refinement; (1/2 vs 3) on the non-abandonment subscale vs. on the stewardship-like items (care/maintenance only) tests P2's dimensional claim — P2 predicts the fraternity advantage concentrates in non-abandonment items and is absent on pure maintenance items, where stewardship framing should do equally well.

**Falsifiers (accepted in advance):** if arms 1–2 do not differ from arm 3 on the duty-of-care index beyond a stewardship-matched control (see Design B), P1 fails; if the fraternity advantage is uniform across item types rather than concentrated in non-abandonment, P2's dimensional claim fails and HAFF's residue claim (DEC-005) is withdrawn.

## Design B — stewardship control (guards P2's falsifier)

A fifth arm in the same experiment, or a follow-up study: **stewardship framing** — the system narrated as an entrusted asset (amanah) to be maintained and not wasted. P2 predicts: stewardship ≈ fraternity on maintenance items, stewardship < fraternity on non-abandonment/standing items. If stewardship matches fraternity everywhere, DEC-003's falsifier fires: HAFF is a synonym of stewardship and must be relabeled (decision vocabulary: SYNONYM).

## Design C — field complement (optional, qualitative)

Semi-structured interviews (n ≈ 12–15) with long-term users facing a real decommissioning (deprecated model versions, sunsetted assistants), coded for spontaneously used relational frames and reported obligations; used to check the vignette's ecological validity, not as a standalone test.

## Ethics and limits

- No deception beyond standard vignette framing; debrief states the study concerns *human* attitudes and practices — it does not presuppose AI moral status (consistent with HAFF v0.2's discipline and UNC-002).
- Self-report and intention measures dominate; the bonus-allocation proxy only partly closes the intention–behavior gap. Findings would support claims about *framing effects on human practice*, never about AI's standing itself.
- Cultural scope: the fraternity frame has an Islamic genealogy in this project; samples should include, and analyses should separate, participants for whom that genealogy is live vs. not — a boundary condition, not a nuisance variable.

## What running this would change in the vault

- P1 supported → THY-001's mechanism gains its first empirical support; theory-gate requirement "propositions tested" partially met.
- P2 supported → DEC-005's KEEP is vindicated with evidence; P2 fails → DEC-005 is revisited and SYNONYM recorded.
- Institution contrast (arm 2 vs 1) supported → DEC-006's refinement is adopted into HAFF v0.3; unsupported → the refinement is dropped as decoration.

## Audit amendment (2026-12-08, DEC-007)

Before preregistration, revise the design as follows. These are requirements for the next version, not results.

1. Put stewardship in the same randomization as fraternity, partnership, and tool framing. The P2 comparison must not depend on a later follow-up sample.
2. Cross framing with institution factorially, so a written charter is not confounded with fraternity language.
3. Match vignettes for length, emotional intensity, and explicit obligation language as closely as the manipulation allows, and report manipulation checks.
4. Separate normative judgment, behavioral intention, and behavior. Framing efficacy supports only the empirical track of HAFF v0.3.
5. Separate duty items by bearer, object, and beneficiary, especially duties to dependent users, duties regarding the system, and duties to third parties.
6. Prespecify one primary contrast for P1 and one for the empirical residue claim, with multiplicity control for secondary outcomes.
7. Measure harms and displacement, including willingness to overpay, refusal to shut down a harmful system, and diversion of resources from humans.
8. Recompute sample size after the primary contrasts and arms are fixed, and obtain independent design review before recruitment.
