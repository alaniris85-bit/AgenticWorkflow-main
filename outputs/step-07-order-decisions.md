---
type: step-7-order-decisions
generated: 2026-05-07
session_id: 870157353269
agent: orchestrator (Claude Code main session, opus) — orchestrator-direct (Order決定 is orchestrator responsibility per workflow.md Step 7 spec)
dispatch_action: orchestrator-direct
inputs:
  - prompt/workflow.md §6.5 (Order-1~5 dependency graph) + §7 (Step 7 spec lines 619-668)
  - prompt/workflow-idea/workflow-idea.md §5.5 + §3.11 + §3.13.5 + §3.16
  - .claude/state.yaml (assertions_snapshot — Step 2 §3-negation:all = "모두 동의 — 부정 0건")
  - outputs/step-01-estimation-receipt.md (§3 47/49 → 46 user recommendations all adopted)
outputs:
  - outputs/step-07-order-decisions.md (this file)
  - outputs/step-07-order-decisions.ko.md (translator)
star_link: §1.3.3 audit closure + NFR-2 deterministic-formula isolation + V-5~V-8 assertion location + V-9 immediacy + user recommendations ID-1·2·15·16·17 direct application
---

# Step 7 R-Order Round — U-1~5 Decisions + Recommendation Adoption

> **Closure mode**: All 5 U-decisions (U-1, U-2, U-3, U-4, U-5) are **pre-decided** by Step 2 §3 47/49 user assertion `"모두 동의 — 부정 0건"` (assertions.jsonl record 8). This Step 7 round materializes the decisions formally + records ⓡationale + excluded alternatives. No new user input required.
>
> **Number reconciliation**: The receipt §3 has carried 3 different totals across the cycle: **47** (Step 1 BM8-α initial pin) → **49** (Step 2 R2 D-2 RA-CMC 11→13 expansion) → **46** (Step 3 R3 M4Q substantive collapse 13→10). Current canonical = **46** per state.yaml `assertions_snapshot.d2_count_decision = {original_step2: 13, post_step3_substantive: 10}`. The phrase "Step 2 §3 47/49 모두 동의" refers to the *agreement event* (Step 2 R2) which preceded the M4Q collapse — historically accurate, semantically equivalent to "all 46 current substantive defaults".

## §1. U-1~U-5 Decision Table

| U-id | Decision Domain | Adopted | Source recommendation | Excluded alternatives | Rationale |
|---|---|---|---|---|---|
| **U-1** | ★ assertion slot location | **S4-rec-α — red cell inside Estimation Receipt (single position)** | recommendation #2 (S4-rec-α), Step 2 user-asserted | S4-rec-β (separate gate) / S4-rec-γ (just before first question) / multi-position | Single-position preserves ALCOA+ Original (one record) + S-3-α conformance + NFR-7 budget zero (already in receipt). Already implemented in Step 1. |
| **U-2** | BM8 entry mechanism | **BM8-α — receipt + natural-language alias ("이대로 구현해")** | recommendation #1 (BM8-α), Step 2 user-asserted | BM8-β (slash-command primary) / BM8-γ (system self-judgment) / BM8-δ (TUI) / BM8-ε (macOS notification deeplink) | Anchor ④ (user code-illiterate) → natural language wins over slash. Already implemented in Step 1. |
| **U-3** | Sub-agent count (Phase 0) | **leaf only 4 sub-agents (G-4 ≤ 5 conformance)** — enumerated: (1) **T2-A** Q-Comprehension sub-agent (FR-10) + parent-borrowed (2) **@translator** (Korean translation) + (3) **@reviewer** (Enhanced L2 adversarial review) + (4) **@fact-checker** (47 source verification). T1-D Progress Narrator deferred to Phase 1+ per H-2 guardrail (NFR-10.2 risk in Phase 0). | workflow-idea §3.16.3.2 "G-4 sub-agent 수 점검: T2-A + T1-D + 기존 3 = 4 ≤ 5 ✅" (orchestrator clarification: T1-D is Phase 1+ deferred per H-2; the 4 = T2-A + 3 parent-borrowed) | T6-style 6+ sub-agents / single mega-orchestrator | Phase 0 simplicity (G-4) + Q-2-β leaf-only recursion zero. Phase 1+ may grow per R-Phase1-A·B triggers. |
| **U-4** | 3-way agreement Phase 0 entry | **Deferred to Phase 1+ (Phase 0 = Claude-only — anchor ⑤ no-op)** | recommendation #5 (A-2-rec-α γ-3) Phase 0=Claude-only/Phase 1+ entry block, Step 2 user-asserted | O1 serial CLI chain / O2 parallel / O3 Agent Team swarm — all require Codex/Gemini CLI presence | Phase 0 = single-model (Q-ω-A user-acknowledged). Phase 1+ entry triggers 3-way per R-Phase1-A. NFR-2 hallucination containment achieved by **J-1 deterministic formula** (see §2). |
| **U-5** | Appendix size threshold | **≤ 1.5× body (G-3 conformance)** | workflow-idea §3.5 G-3 + §3.16 anchor | 1.0× (too tight — kills traceability) / 1.2× (intermediate) / no limit (M-Map-3 risk) | G-3 keeps body↔appendix balance + anchor 7 (traceability without implementation drift). Round-05+ self-check obligation per M-Map-3. |

## §2. J-1~4 Consensus Arbiter (NFR-2 Hallucination Containment) — Phase 0 Adoption

> Per workflow.md Step 7 §7.0 (lines 623-639) + workflow-idea §3.11.

| Option | Arbiter | NFR-2 formula | Phase 0 fit | Containment | Adopted |
|---|---|---|---|---|---|
| **J-1** | **Deterministic formula (code)** — Levenshtein + enum compare | formula PASS = consensus PASS | Claude-only single model + formula-only verification | ★ strong (formula explicit, no LLM dependency) | **✅ Phase 0** |
| J-2 | Separate reviewer-agreement sub-agent (parent reviewer.md DNA) | sub-agent opinion + formula | violates G-4 ≤5 in Phase 0 | ★★ medium | ❌ deferred to Phase 1+ R-Phase1-B |
| J-3 | Isolated external LLM (Codex / Gemini) | external LLM opinion | violates anchor ⑤ Phase 0 = Claude-only | ★★ medium | ❌ |
| J-4 | 3-way parallel ≥ 2-of-3 | multi-model consensus | requires Codex/Gemini env | ★★★ strong | ❌ deferred to Phase 1+ R-Phase1-A |

**J-2-d recursion depth (Phase 1+ R-Phase1-B activation)**: ≤ 1 single pass (β option of α/β/γ). Avoids infinite recursion + meets NFR-3 5-min budget.

## §3. Sub-Recommendation Adoption (Step 2 §3 47/49 = "모두 동의")

| Sub-rec | Adoption status | Receipt item # | Rationale |
|---|---|---|---|
| **S-3-α** single-position assertion | ✅ adopted | #39 | ALCOA+ Original preservation, multi-position alt rejected |
| **J-1** deterministic formula | ✅ adopted (Phase 0) | #36 | NFR-2 + anchor ⑤ + G-4 simultaneous PASS |
| **A-1-rec-α** NFR-7 session-compress to 1 utterance | ✅ adopted | #4 | Quality-first + ★-keyword threshold preservation; current Step-2/3 actual usage = 3 utterances (≤ 5 budget) so compress-to-1 is upper-bound aspirational |
| **A-2-rec-α γ-3** Phase 0 Claude-only / Phase 1+ CLI required | ✅ adopted | #5 | Anchor ⑤ + Phase 0 entry not blocked |
| **A-2-δ-α** parallel + ≤30s | ✅ adopted (Phase 1+ activation) | recommendation #5 (composite with A-2-rec-α) — ID-17 anchor in workflow-idea §3.13.5.3 | Latency under NFR-3 wall-clock |
| **M-Patch-1-α** V-3 measurement = AC-10.4 user freq | ✅ adopted | #20 | Receipt §2.3 V-3 row already cites AC-10.4 |
| **M-Patch-2-γ** corpus-change slot in receipt red-cell | ✅ adopted | #21 | T1-B receipt pattern; future re-ingestion path |
| **Z-1-α** sequential Order-1 → 2 → 3 → 4 → 5 forced | ✅ adopted | #44 | Combinatorial collapse 540 → 1 (K-3 closure); this Step 7 itself respects this order |
| **All 46 (49→46) recommendations** | ✅ "모두 동의 — 부정 0건" | §3 47/49 | Step 2 R2 user assertion |

## §4. Order Dependency Graph Compliance (workflow.md §6.5)

> Per Step 6.5 anchor: Order-1 → Order-2 → Order-3 → Order-4 → Order-5 sequential.

| Order | U-id | Status | Triggered by |
|---|---|---|---|
| Order-1 | U-2 (BM8 entry) | ✅ COMPLETED at Step 1 (BM8-α adopted) | M-Patch-6-default-α (recommendation #25) |
| Order-2 | U-1 (★ slot location) | ✅ COMPLETED at Step 2 (S4-rec-α red cell filled by user round 1) | After Order-1 (BM8-α determines receipt as carrier) |
| Order-3 | U-4 (3-way Phase 0) | ✅ COMPLETED at Step 7 (deferred to Phase 1+) | After Order-1·2 (Phase 0 sub-agent budget known) |
| Order-4 | U-3 (sub-agent count) | ✅ COMPLETED at Step 7 (4 leaf-only) | After Order-3 (3-way activation status known) |
| Order-5 | U-5 (appendix threshold) | ✅ COMPLETED at Step 7 (≤ 1.5× body) | After Order-4 (workflow.md size estimable) |

**Sequential discipline check**: All 5 Orders closed in dependency order. ✅ Z-1-α PASS.

## §5. Verification Results (per workflow.md Step 7 V-1~V-4)

| Gate | Spec | Result |
|---|---|---|
| V-1 structural completeness | U-1~5 5/5 closed | ✅ PASS |
| V-2 functional goal | All 5 decisions per spec | ✅ PASS (S4-rec-α / BM8-α / leaf-only-4 / Phase 1+ defer / 1.5× body) |
| V-3 data consistency S-3 | single-position adopted | ✅ PASS (S-3-α adopted) |
| V-4 cross-step traceability | J-1 + A-1-rec-α + A-2-rec-α γ-3 + A-2-δ-α all pinned | ✅ PASS (§§2-3 explicit) |

## §6. Honest Limitations & Step 8+ Trigger Candidates

| # | Issue | Severity | Trigger |
|---|---|---|---|
| 1 | A-1-rec-α "NFR-7 ≤ 1 utterance/session" is aspirational; actual Steps 2 + 3 used 3 utterances (still within ≤ 5 budget). Adopted ✅ but target unmet → tension between adoption and measurement. | **Watch** (severity upgrade — adopted but pending measurement) | Step 13 (operational answer cycle) → measure live; if ≥ 5 freq detected, R-Phase1 retrospective trigger |
| 2 | J-2-d depth ≤ 1 deferred to Phase 1+ — Phase 0 has zero recursion which is overly strict but anchor ⑤ + Q-2-β safe | Acceptable | Phase 1+ R-Phase1-B activation |
| 3 | U-4 Phase 1+ defer leaves NFR-2 to J-1 deterministic formula alone; if J-1 misses subtle hallucination type, no second eye | Watch | Step 14 multi-layer gate L1.5 pACS spotting + reviewer agent (when needed) |
| 4 | EMA PV / FDA PV corpus gap (carried from Step 6) — no Step 7 expansion approved (would change D-2 user-assertion 10 → 12, requiring user input) | Watch | Step 8 R-Convergence may surface as user-decision item if Phase 0 build trips on it |

## §7. Anchor Compliance

- **anchor ①** quality-first: All 5 + sub-rec adoptions justified, no shortcut.
- **anchor ②** local-only: Decision tables generated from local sources (workflow.md, workflow-idea, state.yaml, receipt) — 0 bytes egress.
- **anchor ③b** ★ thresholds: No new V-5/6/7/8 numeric assertions — those remain user-asserted in assertions_snapshot.
- **anchor ④** user-code-illiterate: All decisions reference user natural-language assertions (Step 2), no slash/form requirement.
- **anchor ⑤** subscription-CLI-only: Phase 0 = Claude-only confirmed (U-4 defer); Phase 1+ entry = CLI required (A-2-rec-α γ-3).
- **anchor ⑥** V-10 single-user: snapshot pin maintained.
- **anchor ⑦** traceability: Every adoption cites source recommendation # + Step 2 assertion + workflow.md/workflow-idea § anchor.
- **anchor ⑧** adversarial-defense: J-1 deterministic formula prevents single-model hallucination collusion; honest §6 limitations surface remaining gaps.

---

[Generated by]: Claude Opus 4.7 (1M context) — orchestrator (Claude Code main session) — Step 7 R-Order  
[Generation time]: 2026-05-07 (Asia/Seoul)  
[Next step]: Step 8 R-Convergence round — Phase 0 single representative combination 17 areas user confirmation (already pre-pinned in receipt §3.4 items 30–46)
