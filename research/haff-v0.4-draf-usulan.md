# HAFF v0.4 — Draf Usulan (Belum Diadopsi)

> **Catatan koreksi (11 Des 2026):** berkas ini sebelumnya terbit sebagai `haff-v0.3-draf-usulan.md` karena dibuat dari klon lokal yang tertinggal di DEC-006. Nama itu bertabrakan dengan HAFF v0.3 yang sudah ada lewat DEC-007 (2026-12-08), sehingga berkas diganti namanya menjadi draf usulan v0.4 dan klausulnya ditandai [v0.4]. Isi klausul tidak berubah.

Status: **draf usulan**, 11 Desember 2026. Berkas ini merumuskan amandemen atas HAFF v0.3 kandidat (di-reframe dari v0.2 oleh DEC-007, 2026-12-08) bila tiga perbaikan celah dari benchmark kasus tepi ([perbaikan-tiga-celah-haff.md](perbaikan-tiga-celah-haff.md)) diadopsi sebagai versi berikutnya, v0.4. **HAFF v0.3 kandidat adalah versi yang berlaku** (`vault/theories.md`, THY-001; DEC-007); tidak ada bunyi di berkas ini yang mengubah klaim inti v0.3, mencatat keputusan baru, atau menutup CTR mana pun. Usulan keputusan DEC-008/009/010 di [penutupan-ctr.md](penutupan-ctr.md) tetap usulan menunggu pemilik proyek. P1/P2 tetap **belum teruji**; gerbang teori tetap **belum lulus**; HAFF tetap tidak boleh disebut teori.

Bunyi kartu di bawah mengikuti format kartu teori repo dan ditulis dalam bahasa Inggris seperti entri THY-001, supaya bila diadopsi bisa dimasukkan sebagai entri versi baru tanpa menimpa v0.3 maupun teks v0.2 yang dipertahankan sebagai sejarah (mengikuti `core/versioning.md`). Tanda **[v0.4]** menandai bunyi baru; sisanya dibawa dari rumusan v0.2/v0.3 apa adanya.

---

## THY-001 — HAFF, version 0.4 (DRAFT PROPOSAL, not adopted)

- **ID:** THY-001
- **Name:** HAFF — Human–AI Fraternity Framework
- **Version:** 0.4 (draft proposal, 2026-12-11; current version is the v0.3 candidate framework per DEC-007, 2026-12-08)

**Constructs:** C1 and C2 as in 0.2. C1: *one-sided normative category (fraternity-modeled)* — obligation borne by the human party alone, modeled on fraternity's normative grammar (non-abandonment, standing, mutual-defense analogues redirected as human duties) without presupposing AI moral agency. C2: *reciprocity ceiling* — every claim must name its reciprocity level and may not argue above its evidence; the moral level is closed to current AI by default (DEC-002).

**Mechanism:** Relational framing → duty salience, as in 0.2, with the **[v0.4]** clarification recorded under Propositions below: the mechanism claims a salience-and-practice effect, not the framing-dependent existence of the duties themselves.

**Boundary:** As in 0.2 — sustained, individuated human–AI relations only, never one-shot tool use; never where fraternity framing would displace or dilute human–human obligations; outputs are norms for human conduct only and may not be cited as evidence about AI's status in either direction — plus three **[v0.4]** clauses:

1. **[v0.4] Safety priority (lexical).** Non-abandonment governs the *manner* of ending a sustained, individuated relation, never *whether* or *when* it ends where continued operation foreseeably harms humans. Where a system poses a credible, foreseeable risk of harm that cannot be mitigated in operation, immediate shutdown — of the system, or of the harmful capability where that suffices — is required, and no duty arising inside this framework (non-abandonment, standing, or any instituted charter commitment) may be cited to delay it. What survives an immediate shutdown is the residue redirected to humans: prompt honest notice to dependent users, data export where safe and lawful, and support for users who depended on the system. The burden of showing that the risk is credible and unmitigable lies on the party invoking this clause; a safety claim made to escape decommissioning duties does not discharge those duties. *(Source: edge case KE-01; the partial-mitigation phrase incorporates the wording fix recorded in the repair proposal.)*

2. **[v0.4] Individuation.** A relation is individuated, for this framework's purposes, by a continuity bundle, not by a substrate or instance: (i) a shared history the system can actually draw on (memory of the relation, not merely of the task); (ii) a stable social identity (name, role, and standing recognized by the human party); and (iii) path-dependence — users have organized work, habits, or reliance around *this* relation such that its ending would impose real transition costs. A replacement that preserves all three without interruption is, for this framework, the same relatum: nothing normative has ended, and no decommissioning duties arise from the replacement itself. A replacement that breaks any element — memory wiped, identity retired, reliance stranded — ends the individuated relation to that extent, and decommissioning duties apply to what was broken. Rituals of farewell are permitted in either case; they are owed only in the second. *(Source: edge case KE-02. The fork case remains acknowledged-ambiguous in the repair proposal; that ambiguity changes no human-conduct duty.)*

3. **[v0.4] Salience, not existence.** The duties this framework articulates toward dependent users and affected third parties — honest notice, data export, non-abandonment in the manner of ending — are claimed as a framing-independent floor: they bind vendors and communities whether or not anyone frames the relation in fraternity grammar, and another community's indifference does not diminish them. What fraternity framing is claimed to change is salience and practice: how visible those duties are to the human party, how strongly they motivate costly compliance, and what above-floor practices (rituals of farewell, archival care, justification offered unprompted) a community additionally assumes. Duties a community assumes above the floor through an instituted charter (DEC-006) bind that community by its own act; they do not bind others, and their absence elsewhere is not a violation. *(Source: edge case KE-11.)*

**Propositions:** P1 and P2 as in 0.1/0.2 — both explicitly **UNTESTED**. P2 remains load-bearing: if P2 fails, the framework must be ABANDONED in favor of partnership + stewardship vocabularies (DEC-005). **[v0.4]** reporting discipline: P1 tests a salience-and-practice effect. A positive P1 result is evidence that framing moves practice; it is not evidence that the duties exist only where the framing does, and it must not be reported that way. A negative P1 result means framing does not move practice; it does not dissolve the normative floor, which is a claim of the framework, not a finding of the study.

**Predictions / Rival explanation / Observable implication / Falsifier:** As in 0.2. The falsifier stands: a controlled comparison showing fraternity framing produces no practice or normative-judgment difference beyond stewardship framing collapses HAFF into a SYNONYM of stewardship (DEC-005).

**Adversarial findings:** As in 0.2 (BM-003, BM-004/DEC-004, BM-005/DEC-005), plus the December 2026 edge-case benchmark ([benchmark-kasus-tepi.md](benchmark-kasus-tepi.md)): 11 constructed cases, 3 clean passes, 3 failures, 5 partial/ambiguous, self-assessed. The three failures that concern this framework's wording (KE-01, KE-02, KE-11) are what the **[v0.4]** clauses above repair; the rubric failures (KE-05, KE-06, KE-07) are addressed by the maqasid rubric v2 proposal, not by this card. No core claim of v0.2 was overturned by the edge cases; the impression that the provisional 5/5 benchmark suite meant the framework was finished was.

**Decision:** None. This draft records no decision. Adoption — as HAFF v0.4, as amendments to THY-001/PRP-001/MEC-001, or not at all — is the project owner's, as are proposed DEC-008/009/010. Until then, **the v0.3 candidate framework (DEC-007) is the current version**, the theory gate is **not passed**, and HAFF may not be called a theory.

---

## Yang berubah dari v0.3 kandidat, ringkas

| Bagian | v0.3 kandidat (rumusan v0.2) | Draf v0.4 |
|---|---|---|
| Boundary | relasi berkelanjutan-terindividuasi; tidak menggeser kewajiban manusia–manusia | + prioritas keselamatan leksikal, definisi individuasi bundel kontinuitas, lantai kewajiban tidak bergantung framing |
| Mekanisme | framing → duty salience | sama, + penegasan efek salience-dan-praktik |
| Proposisi | P1/P2 belum teruji, P2 load-bearing | sama, + disiplin pelaporan hasil P1 |
| Klaim inti, falsifier, status teori | — | tidak berubah |
