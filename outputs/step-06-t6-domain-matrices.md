---
type: step-6-t6-domain-matrices
generated: 2026-05-07
session_id: ef4421fcd1cb
agent: orchestrator (Claude Code main session, opus) — `@domain-architect` sub-agent NOT registered, orchestrator-direct fallback applied
dispatch_action: orchestrator-direct
inputs:
  - prompt/prd.md §3.1~§3.4 (18 scenarios across R&D, Pilot, GMP, RA-CMC)
  - prompt/workflow.md §6.0 (D-1~D-5 matrix anchor + 18-scenario seed-corpus mapping table)
  - .claude/corpus/index.yaml (10 records post-Step 3 substantive)
  - .claude/state.yaml (assertions_snapshot — D-3 primary per area, D-4 hierarchy)
outputs:
  - outputs/step-06-t6-domain-matrices.md (this file — 4 separated matrices per D-1-(b))
  - outputs/step-06-t6-domain-matrices.ko.md (translator)
star_link: 사용자 목적 1 verbatim "4영역 모두" 직접 + V-1·V-8 4영역 공통 본질 + C-1·C-4 ★ 확정 훼손 닫음
---

# Step 6 R-T6 Round — 4-Area Separated FR Mapping Matrices (D-1-(b))

> **Purpose**: Per workflow.md Step 6 + user recommendation ID-3 (D-1-(b) 4-area separated, NOT unified), this round materializes one matrix per area (R&D / Pilot / GMP / RA-CMC), each scenario × FR-1~15. Output is 4 separate tables. Authority hierarchy (D-4) and answer-type priority (D-3) pinned per assertions_snapshot.

## §0. D-1 ~ D-5 Decision Anchors (Phase 0 adoption)

| ID | Decision | Phase 0 adopted |
|---|---|---|
| **D-1** | Area separation policy | **(b) 4-area separated matrix (4 tables)** — user recommendation ID-3 |
| **D-2** | Seed corpus count | **10 substantive** (Step 3 round 3 M4Q collapse) — R&D 3 + Pilot 4 + GMP 2 + RA-CMC 1. ⚠ **Anchor-vs-runtime delta**: workflow.md §6.0 line 533 pins `D-2 = 11 (R&D 3 + Pilot 3 + GMP 2 + RA-CMC 3)` (pre-Step-3 anchor); current state = 10 after Step 3 substantive collapse + Step 2 Pilot Q11 addition. Source of truth = state.yaml `assertions_snapshot.d2_count_decision = {original_step2: 13, post_step3_substantive: 10}` (snapshot_ts_iso8601 = 2026-05-07T11:54:39Z). |
| **D-3** | Answer-type priority per area | R&D=interp / Pilot=direction / GMP=interp / RA-CMC=[interp, direction] (assertions_snapshot v8_primary_per_area) |
| **D-4** | Authority hierarchy | ICH > FDA > EMA > user SOP (default — overridable) |
| **D-5** | Domain meaning split layer | Step 6 = 2nd layer (scenario branch) / Step 14 = 3rd layer (`@fact-checker` Phase 1+) |

## §1. R&D Area Matrix (5 scenarios × FR-1~15)

> **Primary answer type (D-3)**: `interp` (regulatory interpretation)  
> **Seed corpus**: ICH-Q5E, ICH-Q5A, ICH-Q6B (3 PDFs, .claude/corpus/RnD/)

| Scenario ID | Scenario | Answer Type | FR invoked (primary) | FR invoked (secondary) | Seed corpus | Trace |
|---|---|---|---|---|---|---|
| **R&D-1** | Comparability assessment (batch/process change) | interp | FR-4 (regulatory interp) + FR-1·2·3 (citation·page·deeplink) | FR-10 (Q-comprehension), FR-13 (recipient: 상사·유관부서) | ICH-Q5E | `[trace:step-3 corpus-id=ICH-Q5E]` |
| **R&D-2** | Viral safety study design | interp | FR-4 + FR-1·2·3 | FR-10, FR-13, FR-15 (active estimation for PRD/risk variables) | ICH-Q5A | `[trace:step-3 corpus-id=ICH-Q5A]` |
| **R&D-3** | Biological product specification setting | interp | FR-4 + FR-1·2·3 | FR-10, FR-14 (longitudinal — spec drift across batches) | ICH-Q6B | `[trace:step-3 corpus-id=ICH-Q6B]` |
| **R&D-4** | Raw material change impact assessment | interp + direction | FR-4 + FR-6 (direction) + FR-1·2·3 | FR-10, FR-13, FR-15 | ICH-Q5E + ICH-Q6B | `[trace:step-3 corpus-id=ICH-Q5E,ICH-Q6B]` |
| **R&D-5** | Stability study design | direction | FR-6 (direction primary) + FR-1·2·3 + FR-4 (interp secondary) | FR-10, FR-14 | ICH-Q5A + ICH-Q6B | `[trace:step-3 corpus-id=ICH-Q5A,ICH-Q6B]` |

**Coverage**: 5/5 ✅. Every scenario maps to ≥ 1 seed-corpus record.

## §2. Pilot Area Matrix (4 scenarios × FR-1~15)

> **Primary answer type (D-3)**: `direction`  
> **Seed corpus**: ICH-Q8, ICH-Q9, ICH-Q10, ICH-Q11 (4 PDFs, .claude/corpus/Pilot/)

| Scenario ID | Scenario | Answer Type | FR invoked (primary) | FR invoked (secondary) | Seed corpus | Trace |
|---|---|---|---|---|---|---|
| **Pilot-1** | Scale-up design | direction | FR-6 + FR-1·2·3 | FR-10, FR-13 (수신자=유관부서) | ICH-Q8 | `[trace:step-3 corpus-id=ICH-Q8]` |
| **Pilot-2** | Risk analysis (FMEA/FTA) | direction | FR-6 + FR-1·2·3 + FR-4 | FR-10, FR-15 (risk model active estimation) | ICH-Q9 | `[trace:step-3 corpus-id=ICH-Q9]` |
| **Pilot-3** | Quality management system (PQS) | direction | FR-6 + FR-1·2·3 + FR-4 | FR-10, FR-13, FR-14 | ICH-Q10 | `[trace:step-3 corpus-id=ICH-Q10]` |
| **Pilot-4** | Process change management | interp + direction | FR-4 + FR-6 + FR-1·2·3 | FR-10, FR-13, FR-15 | ICH-Q8 + ICH-Q10 | `[trace:step-3 corpus-id=ICH-Q8,ICH-Q10]` |

**Coverage**: 4/4 ✅. ICH-Q11 (Drug Substance Development) is corpus-resident but not directly tied to a Pilot scenario in PRD §3.2; reserved for cross-area citation in R&D-3 (specification setting) and RA-1 (CTD M3) overlap.

## §3. GMP Area Matrix (5 scenarios × FR-1~15)

> **Primary answer type (D-3)**: `interp`  
> **Seed corpus**: 21 CFR Part 211/600 (FDA-21CFR-Part211-600.xml) + EU GMP Annex 1/2/15 (3 PDFs, .claude/corpus/GMP/)

| Scenario ID | Scenario | Answer Type | FR invoked (primary) | FR invoked (secondary) | Seed corpus | Trace |
|---|---|---|---|---|---|---|
| **GMP-1** | US manufacturing GMP compliance | interp | FR-4 + FR-1·2·3 | FR-10, FR-13 (수신자=상사) | 21 CFR Part 211 | `[trace:step-3 corpus-id=FDA-21CFR-Part211-600]` |
| **GMP-2** | EU sterile medicinal products GMP | interp | FR-4 + FR-1·2·3 | FR-10, FR-13 | EU GMP Annex 1 | `[trace:step-3 corpus-id=EU-GMP-Annex-1-2-15 → Annex-1.pdf]` |
| **GMP-3** | Batch processing record (BPR) authoring | interp | FR-4 + FR-1·2·3 + FR-7 (human sign-off) | FR-10, FR-13, FR-8 (audit) | 21 CFR Part 211 | `[trace:step-3 corpus-id=FDA-21CFR-Part211-600]` |
| **GMP-4** | Deviation / CAPA handling | interp + direction | FR-4 + FR-6 + FR-1·2·3 + FR-7 | FR-10, FR-13, FR-8, FR-15 | 21 CFR Part 211 + EU GMP Annex 1 | `[trace:step-3 corpus-id=FDA-21CFR-Part211-600,EU-GMP-Annex-1-2-15]` |
| **GMP-5** | Cleanroom grade management | interp | FR-4 + FR-1·2·3 | FR-10, FR-13, FR-14 (longitudinal — environmental monitoring trend) | EU GMP Annex 1 | `[trace:step-3 corpus-id=EU-GMP-Annex-1-2-15 → Annex-1.pdf]` |

**Coverage**: 5/5 ✅. EU GMP Annex 2 (biological products) and Annex 15 (qualification & validation) are corpus-resident; reserved for cross-area citations in R&D-2 (viral safety, Annex 2) and Pilot-3 (PQS validation, Annex 15) when invoked.

## §4. RA-CMC Area Matrix (4 scenarios × FR-1~15)

> **Primary answer type (D-3)**: `[interp, direction]` (tied — both primary)  
> **Seed corpus**: ICH M4Q overall (covers Module 3.2.S, 3.2.P, 3.2.R via internal headings — Step 3 substantive, .claude/corpus/RA-CMC/)

| Scenario ID | Scenario | Answer Type | FR invoked (primary) | FR invoked (secondary) | Seed corpus | Trace |
|---|---|---|---|---|---|---|
| **RA-1** | CTD M3 authoring (3.2.S / 3.2.P) | interp | FR-4 + FR-1·2·3 + FR-7 | FR-10, FR-13 (수신자=규제기관 → Phase 2+ per workflow-idea §3.7 layer-B) | ICH-M4Q (sections 3.2.S + 3.2.P) | `[trace:step-3 corpus-id=ICH-M4Q section_anchor=3.2.S/3.2.P]` |
| **RA-2** | EMA process validation review response | interp | FR-4 + FR-1·2·3 + FR-7 | FR-10, FR-13 (Phase 2+ recipient), FR-15 (deferred — EMA PV Guideline NOT in current corpus) | ICH-M4Q (overall) ⚠ EMA PV Guideline corpus-absent — abstain or fallback to overall M4Q | `[trace:step-3 corpus-id=ICH-M4Q]` + `[trace:GAP corpus-id=NONE; deferred=EMA-PV-Guideline]` |
| **RA-3** | FDA process validation (3-batch validation) | interp + direction | FR-4 + FR-6 + FR-1·2·3 + FR-7 | FR-10, FR-13, FR-15 (deferred — FDA PV Guidance NOT in current corpus) | 21 CFR Part 211 (cross-area from GMP) ⚠ FDA PV Guidance corpus-absent — abstain or fallback | `[trace:step-3 corpus-id=FDA-21CFR-Part211-600]` + `[trace:GAP corpus-id=NONE; deferred=FDA-PV-Guidance]` |
| **RA-4** | Change management (post-approval) | interp + direction | FR-4 + FR-6 + FR-1·2·3 + FR-7 + FR-15 | FR-10, FR-13, FR-14 (longitudinal — change history) | ICH-M4Q (section_anchor 3.2.R Regional Information) ⚠ EMA PV Guideline corpus-absent — abstain | `[trace:step-3 corpus-id=ICH-M4Q section_anchor=3.2.R]` + `[trace:GAP corpus-id=NONE; deferred=EMA-PV-Guideline]` |

> **`[trace:GAP corpus-id=NONE; deferred=...]` semantics**: a non-resolvable trace marker signaling that PRD scenarios reference an authoritative source NOT in the current corpus. Anchor ⑦ (traceability) is preserved by *honest gap surfacing* rather than fabrication or silent omission. Step 7 R-Order may decide to expand D-2 with these guidelines (user input required since they were not on the Step 2 user-asserted seed matrix).

**Coverage**: 4/4 with 2 ⚠ flags. RA-2 and RA-4 cite "EMA PV Guideline" + RA-3 cites "FDA PV Guidance" — these were enumerated in workflow.md §6.0 anchor table but NOT downloaded by Step 3 (D-2 user-asserted seed list collapsed M4Q sub-sections to 1 PDF; PV-specific guidelines were never on the Step 2 user-asserted matrix).

**Honest disclosure (anchor ① quality + ⑦ traceability)**: Section §6 below documents this corpus-absence as a Step 7+ trigger candidate.

## §5. Cross-Area Citation Map (D-5 layer-2 scenario branch)

When a scenario in one area requires evidence from another area's corpus:

| Originating area | Originating scenario | Cross-cited area | Cross-cited corpus | Reason |
|---|---|---|---|---|
| Pilot | Pilot-3 (PQS) | GMP | EU GMP Annex 15 (Qualification & Validation) | PQS validation requirements |
| RA-CMC | RA-1 (CTD M3) | R&D | ICH Q6B (specifications) | M3.2.S.4 specifications cross-reference |
| RA-CMC | RA-3 (FDA PV) | GMP | 21 CFR Part 211 §§211.100 (written procedures) + §211.110 (in-process sampling/testing) + §211.166 (stability testing) collectively | FDA PV statutory anchors (PV is regulated by these subparts collectively, not a single section) |
| R&D | R&D-3 (specifications) | Pilot | ICH Q11 (drug substance development) | Specification rationale derives from Q11 |

**Step 13/14 obligation** (recorded for downstream): every answer must declare which area(s) of corpus it draws from. Cross-area citations require *both* corpus IDs in the trace.

## §6. Honest Limitations & Step 7+ Trigger Candidates

| # | Issue | Severity | Step 7+ trigger |
|---|---|---|---|
| 1 | EMA PV Guideline + FDA PV Guidance NOT in Step 3 corpus (RA-2 / RA-3 / RA-4 partial) | Warning | Step 7 R-Order may negotiate D-2 expansion to 12 seeds (add 2 PV guidelines) — user input required since Step 2 user-asserted matrix did not include them |
| 2 | ICH-Q11 corpus-resident but no direct Pilot scenario | Suggestion | D-5 cross-area citation map (§5) covers it; no immediate fix needed |
| 3 | EU GMP Annex 2 (biological) + Annex 15 (validation) corpus-resident but secondary use only | Suggestion | Same as #2 — D-5 §5 handles cross-area |
| 4 | `@domain-architect` sub-agent NOT registered (workflow.md spec assumes it) | Warning | Same pattern as Step 3·4 (corpus-loader/health-check unregistered): orchestrator-direct fallback applied; for Phase 2+ heavy domain reasoning, consider session restart or maintain general-purpose fallback |

## §7. Verification Results (per workflow.md Step 6 V-1~V-5)

| Gate | Spec | Result |
|---|---|---|
| V-1 structural completeness | 4 areas × FR mapping, 18 scenarios | ✅ PASS (R&D 5 + Pilot 4 + GMP 5 + RA-CMC 4 = 18) |
| V-2 functional goal | D-1-(b) 4-area separated matrix (4 tables) | ✅ PASS (4 distinct §1·§2·§3·§4 tables, NOT one unified) |
| V-3 data consistency (D-3) | R&D=interp / Pilot=direction / GMP=interp / RA-CMC=interp+direction | ✅ PASS (per assertions_snapshot.v8_primary_per_area) |
| V-4 cross-step traceability | Each scenario carries `[trace:step-3 corpus-id=...]` | ✅ PASS (18/18 traces, with 3 ⚠ DEFERRED markers honestly flagged) |
| V-5 user recommendation ID-3 (D-1-(b)) | direct application | ✅ PASS (header + §0 D-1 row) |

## §8. Anchor Compliance

- **anchor ①** quality-first: 4 separate full-content matrices (no abbreviation), DEFERRED markers honestly disclosed.
- **anchor ②** local-only: input from `.claude/corpus/index.yaml` and PRD only — 0 bytes external egress.
- **anchor ③b** ★-keyword thresholds NOT estimated: no V-5/6/7/8 threshold assertions in this matrix.
- **anchor ④** user-code-illiterate: no installation, no slash-command requirement.
- **anchor ⑥** V-10 single-user: matrix is for one user's QA staff role.
- **anchor ⑦** traceability: every scenario carries a `[trace:...]` marker tied to corpus IDs from Step 3.
- **anchor ⑧** adversarial-defense: corpus-absence (RA-2/3/4 ⚠) honestly surfaced rather than fabricated.

---

[Generated by]: Claude Opus 4.7 (1M context) — orchestrator (Claude Code main session) — Step 6 R-T6 (orchestrator-direct fallback for unregistered `@domain-architect`)  
[Generation time]: 2026-05-07 (Asia/Seoul)  
[Next step]: Step 6.5 Order-1~5 dependency graph (already in workflow.md spec — no separate output file) → Step 7 R-Order round (U-1~5 decisions + recommendation adoption)
