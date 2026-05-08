---
type: estimation-receipt
step: 1
phase: 0
title: "PRD·workflow-idea Loading + Estimation Receipt (BM8-α)"
generated: 2026-05-06
agent: orchestrator (Claude Code main session, opus)
session_id: 5fc1fed2730e
inputs:
  - prompt/prd.md (1457 lines, 4-reflection revision)
  - prompt/workflow-idea/workflow-idea.md (2137 lines, 5th-audit reflection)
output: outputs/step-01-estimation-receipt.md
star-link: V-1·V-3·V-4 매개 + FR-15 능동 추정 박제 + AC-9.1 자연어 1회 빌드 진입 + §0.5 단계 (a) PRD 입력 임계
absolute-anchors-applied:
  - 1-quality-first
  - 2-local-execution-zero-egress
  - 3-no-conclusion-assertion-EXTERNAL-ONLY
  - 3b-star-keyword-thresholds-NO-ESTIMATION
  - 4-user-code-illiterate
  - 5-subscription-cli-only-for-openai-gemini
  - 6-V10-individual-only
  - 7-traceability-without-implementation-detail
  - 8-adversarial-defense-priority-over-traceability
constraints:
  - one-screen-threshold: ≤ 30 items per screen (NFR-10.1)
  - red-cells-blank: V-5·V-6·V-7·V-8·V-10 user direct assertion required (anchor ③b)
  - star-verbatim-immutable: zero character change (W1 release-block absolute)
verification:
  - W1: ★ verbatim change == 0
  - W2: 6 sections pinned + every estimation carries source: <prd.md §N> tag
  - W3: red-cell V-5·V-6·V-7·V-8·V-10 slots present + default blank
entry: BM8-α (natural-language alias "이대로 구현해" / `/build-prd` slash)
negation-protocol:
  - mode: §1.3.2 active-estimation pinning + user-negation-trigger
  - threshold: ≤ 5 negations (PRD §0.5 (b))
  - recursive-depth-cap: ≤ 3 cycles per variable / ≤ 5 cascading variables (FR-15 AC-15.4 / §1.3.2)
---

# Estimation Receipt — Step 1 (BM8-α)

> **Purpose**: Per `prompt/workflow.md` Step 1, this receipt pins (i) the ★ verbatim, (ii) system active estimations for 5 P0 + 4 §0.7 decisions + 12 V variables — each with a source citation, (iii) system default selections for **49 user recommendations** (47 originally; 47 → 49 after Step 2 D-2 RA CMC user assertion), and (iv) the ★ 4-keyword user-assertion **red cells** (filled by Step 2 user direct natural-language assertion — anchor ③b: system never estimated).
>
> **User negation contract** (anchor ④, FR-15): Anything the user does not negate proceeds as estimated. Negation is natural-language only — no code, no slash command, no form filling.
>
> **One-screen budget (NFR-10.1)**: ≤ 30 items per logical screen. Tables are sectioned; each section is one screen.

---

## §1. ★ verbatim — IMMUTABLE (W1 absolute release-block, zero character change)

> **"QA 업무 중 상사,유관부서의 질문을 충분히 이해하고 답할 수 있도록 정확한 인용 (원문 페이지 캡쳐 + 하이퍼링크 포함)이 붙은 규제 해석, 업계 트렌드, 방향성 답변을 받는 개인 참모 시스템"**
>
> *source: prd.md §0.1 (verbatim) + workflow-idea.md §1*
>
> **W1 enforcement**: Any single-character change → release block + abstain + restore-from-original prompt to user (PRD §0.1, FR-1, NFR-1).

---

## §2. System Active Estimations

> **Mode**: §1.3.2 active-estimation pinning. System pins defaults, user negation triggers update + cascade recompute (background, NFR-10.3 (d)). ★ 4-keyword thresholds (V-5·V-6·V-7·V-8) are EXEMPT from estimation — see §4.

### §2.1 — 5 P0 Active Estimations *(prd.md §9.1)*

| ID | Variable | System Pin | Source | Negation impact |
|---|---|---|---|---|
| **Q-α** | Domain + business model | **Vaccine/bio** (user verbatim) + (① own-consulting + ② client-delivery) hybrid | *prd.md §0.4 + §9.1 + final-research §0.6.1* | §3 / §4 / §1 update obligation |
| **Q-λ** | anchor ② meaning | *Data·corpus local-only* — Claude API inference 1-shot transmit allowed (NOT data egress) | *prd.md §1.2 + §9.1 + CON-4 + r02·r04 anchor* | If negated → Phase 3 v2 (local LLM fallback) |
| **Q-ω-A** | License acknowledgement | *User-acknowledged* (anchor ⑤ verbatim user assertion is the source) | *prd.md §1.5 + §9.1 + r04 user anchor* | Codex/Gemini call BLOCKED if negated |
| **Q-ω-J** | Subscription-lapse policy | *Fail-fast + Claude-only auto-fallback hybrid* (lapse → user notice → Claude-only) | *prd.md §9.1 + §10 R-3 + final-research §0.6.3 ω-J-3* | Alternative branches admissible |
| **Q-σ** | Anthropic API egress consent | *Granted* (Claude Code Max usage = implicit grant) | *prd.md §9.1 + CON-4 + user-held Max subscription* | If negated → Phase 3 v2 entry |

### §2.2 — 4 §0.7 Decisions *(prd.md §9.2 — final-research §0.7 pending)*

| ID | Variable | System Pin | Source |
|---|---|---|---|
| **§9.2-①** | LOCAL-ANCHOR-EXEMPT 4th tag | (a) Status quo retained (anchor ⑤ verbatim consistent) | *prd.md §9.2-① + final-research §0.7* |
| **§9.2-②** | r01 Q-α meaning restoration | (b) Status quo + §0.4 verbatim pin (partial closure) | *prd.md §9.2-② + §0.4* |
| **§9.2-③** | Q-λ priority (P0 vs Critical) | (b) Status quo (P0 4 items) — Q-λ identity decision | *prd.md §9.2-③* |
| **§9.2-④** | §5.2 16-section PRD skeleton | This PRD: 12 sections + Appendix A·B·C·D adopted (synthesizer absorption) | *prd.md §9.2-④* |

### §2.3 — 12 V Variables *(prd.md Appendix C.6.1 V-1~V-10 + §9.1.5 V-Reflect-1·2)*

> **★ verbatim decomposition** (V-1~V-10 standard, established in 2nd reflection Q-1~Q-8). V-5·V-6·V-7·V-8·V-10 ★-direct slots: **Step 2 user-asserted ✅** (most-conservative defaults relaxed per user NL utterance).

| V-ID | verbatim unit | Essence | Pin Status (system or user-asserted) | Source |
|---|---|---|---|---|
| **V-1** | "QA 업무 중" | adverbial — daily/longitudinal stage | system-pinned: NFR-3 + NFR-10 + FR-14 longitudinal partnership active | *prd.md §C.6.1 + NFR-3 + NFR-10* |
| **V-2** | "상사·유관부서" | question source — *2 origins only* | system-pinned: FR-13 layer-A supervisor + adjacent-dept Phase 0 build | *prd.md §C.6.1 + FR-13 + §3.7* |
| **V-3** | "질문을 충분히 이해" | comprehension (user-side measurement) | system-pinned: FR-10 AC-10.4·10.5 user "sufficient/insufficient/re-interpret" NL response | *prd.md §C.6.1 (line 1131) + FR-10 + SC-6.1·6.2* |
| **V-4** | "답할 수 있도록" | enable user to answer (mediated by V-3 + V-5~V-8) | system-pinned: no standalone metric; mediated through V-3 + answer quality | *prd.md §C.6.1 + Appendix A.1 V-4 row* |
| **V-5** | "정확한 인용" | citation — ★-direct sanctity | **✅ user-asserted: verbatim 95% (Levenshtein ≥0.97) — final §2.3.5 정합** | *Step 2 user assertion (Round 1) + prd.md §C.6.1 + §1.3.1 + NFR-1 + final-research §2.3.5* |
| **V-6** | "원문 페이지 캡쳐" | page capture — ★-direct sanctity | **✅ user-asserted: 200 dpi (PyMuPDF default, final §2.3.3 정합)** | *Step 2 user assertion (Round 1) + prd.md §C.6.1 + FR-2 + final-research §2.3.3* |
| **V-7** | "하이퍼링크 포함" | hyperlink — *reach* essence (★-direct) | **✅ user-asserted: L-1-δ (`file://...pdf#page=N` anchor URL) + L-1-ε (frozen PNG) fallback integrated (Phase 0 권장)** | *Step 2 user assertion (Round 1) + prd.md §C.6.1 + FR-3 AC-3.4·3.5 + workflow-idea.md §3.10.1·§3.16.3.1* |
| **V-8** | "규제 해석/트렌드/방향성" | answer types — *3 types only* (★-direct) | **✅ user-asserted: 3-type all (regulatory + trend + direction; ★ verbatim 정합) — Phase 0 build obligation** | *Step 2 user assertion (Round 1) + prd.md §C.6.1 + FR-4·5·6 + §3.6* |
| **V-9** | "받는" | receipt — single-shot reception (immediacy) | system-pinned: NFR-3 first-response Phase 0 ≤ 5 min / Phase 1 ≤ 2 min | *prd.md §C.6.1 + NFR-3 + final-research §2.3.5 (60-120s)* |
| **V-10** | "개인 참모 시스템" | personal-staff identity — *single-user only* | **✅ user-asserted: single-user only (pure V-10) — V10-Audit-α + NFR-9 가-6 active** | *Step 2 user assertion (Round 2) + prd.md §C.6.1 + NFR-9 가-6 + CON-8 가-6 + §11-⑦ + workflow-idea.md §3.17.1* |
| **V-Reflect-1** | round-05 trigger decider | system auto-trigger when BLOCKER 8 self-diagnosis + Phase-entry block detected | (a) Pre-Phase-0 close B-Map-8 (Bridging) / (b) Pre-Phase-1 close B-Map-1·2·6 / (c) Phase-2+ close B-Map-3·4·5·7 | *prd.md §9.1.5 + final-research §6.5 candidate rounds* |
| **V-Reflect-2** | round-05 closure threshold | 1 round-05 per BLOCKER gap; closure = final-research know-how pin + Appendix D update | Anchor 7 retained through 4th reflection | *prd.md §9.1.5 + final-research §6.9.2 V-Reflect* |

---

## §3. System Default Selections — 46 User Recommendations *(workflow-idea.md §3 — Step 2 + Step 3 user-asserted)*

> **Default pin only** (this column). Detailed trade-offs are in workflow-idea.md §3.x and PRD Appendix D. **All 46 items: user-asserted ✅ "모두 동의 — 부정 0건" (Step 2 round 2) + M4Q substantive 해석 (Step 3 round 3)**.
>
> **Counting (46 = 7 + 10 + 12 + 17)** — *updated 47 → 49 (Step 2 D-2 RA CMC 11→13) → 46 (Step 3 M4Q substantive 13→10)*:
> - §3.1 ~ §3.4 anchors (7) — entry/team-distribution/storage/verification core picks
> - **D-2 10 seed corpus items (10)** — 4-area authoritative guidelines (R&D 3 + Pilot 4 + GMP 2 + RA-CMC 1, M4Q substantive: ICH-M4Q.pdf covers 3.2.S/3.2.P/3.2.R as internal headings)
> - §3.13 + §3.14 + §3.15 + §3.17 recommended items (12) — NFR-7 / M-Patches / Q-recovery / 5th-audit closures
> - §3.16.3.1 Phase 0 single representative combination (17) — convergence-pin areas

### §3.1 Entry / Team / Storage / Verification anchors (7) *(workflow-idea.md §3.1·§3.2·§3.3·§3.4·§3.16)*

| # | ID | Default | Source |
|---|---|---|---|
| 1 | **BM8-α** | PRD load → auto receipt → user 1× NL alias ("이대로 구현해") → build | *workflow-idea.md §3.1.2 + anchor ④* |
| 2 | **S4-rec-α** | ★ 4-keyword assertion slot = red cell inside the receipt (single position, BM8-α integrated) | *workflow-idea.md §3.17.4 + §3.16.3.1* |
| 3 | **D-1-(b)** | 4-area separation matrix (R&D × Pilot × GMP × RA CMC) — separated, not unified | *workflow-idea.md §3.9.1 D-1 + 3rd reflection C-1·C-4* |
| 4 | **A-1-rec-α** | NFR-7 natural-language input compressed to 1 per session | *workflow-idea.md §3.13.5.1 + anchor ① quality* |
| 5 | **A-2-rec-α** | Phase 0 = Claude-only; CLI arrival enforced at Phase 1+ entry | *workflow-idea.md §3.13.5.2 + anchor ⑤* |
| 6 | **N3-Math-α** | T4-B conditional-shortcut + T2-D O2 parallel + T3-F RCS priority (Phase 1 wall-clock fix) | *workflow-idea.md §3.17.5 + B.2.5* |
| 7 | **V10-Audit-α** | macOS access log + audit isolated area + ALCOA+ Attributable append-only + auto-alert on non-1-user access | *workflow-idea.md §3.17.1 + B.2.1 + anchor 6* |

### §3.2 D-2 — 10 Seed Corpus Items (4-area authoritative guidelines) *(workflow-idea.md §3.9.1 D-2 — Step 2 + Step 3 user-asserted: M4Q substantive interpretation)*

> **✅ User assertions (Step 2 round 2 + Step 3 round 3)**:
> - Step 2: D-2 RA CMC = 4 items (M4Q + 3.2.S + 3.2.P + 3.2.R), total 13.
> - Step 3 (M4Q decision): **substantive interpretation** — ICH publishes M4Q as a **single 24-page PDF** containing the overall guideline + all three sub-sections (3.2.S/3.2.P/3.2.R) as headings. RA CMC physical seed = **1** (ICH-M4Q.pdf), substantive coverage = 4 sections via internal headings. Total seed corpus = **10** (R&D 3 + Pilot 4 + GMP 2 + RA-CMC 1).

| # | Area | Default Seed | LOCAL Tag | Source / Status (post-Step 3 download) |
|---|---|---|---|---|
| 8 | **R&D** | ICH Q5E (manufacturing-change comparability) | [LOCAL-PARTIAL — public download] | *workflow-idea.md §3.9.1 D-2 — DOWNLOADED ✅ (`.claude/corpus/RnD/ICH-Q5E.pdf`, 16p, sha256:7217aacb…78c)* |
| 9 | **R&D** | ICH Q5A (viral safety, R2) | [LOCAL-PARTIAL] | *workflow-idea.md §3.9.1 D-2 — DOWNLOADED ✅ (`.claude/corpus/RnD/ICH-Q5A.pdf`, 52p, sha256:438f9f22…d49)* |
| 10 | **R&D** | ICH Q6B (biological-product specifications) | [LOCAL-PARTIAL] | *workflow-idea.md §3.9.1 D-2 — DOWNLOADED ✅ (`.claude/corpus/RnD/ICH-Q6B.pdf`, 20p, sha256:7d07865f…718)* |
| 11 | **Pilot** | ICH Q8 (Pharmaceutical Development, R2) | [LOCAL-PARTIAL] | *workflow-idea.md §3.9.1 D-2 — DOWNLOADED ✅ (`.claude/corpus/Pilot/ICH-Q8.pdf`, 28p, sha256:28aa1456…23a)* |
| 12 | **Pilot** | ICH Q9 (Risk Management, R1) | [LOCAL-PARTIAL] | *workflow-idea.md §3.9.1 D-2 — DOWNLOADED ✅ (`.claude/corpus/Pilot/ICH-Q9.pdf`, 29p, sha256:3bbc8603…3fb)* |
| 13 | **Pilot** | ICH Q10 (PQS) | [LOCAL-PARTIAL] | *workflow-idea.md §3.9.1 D-2 — DOWNLOADED ✅ (`.claude/corpus/Pilot/ICH-Q10.pdf`, 21p, sha256:396b9919…292)* |
| 14 | **Pilot** | ICH Q11 (Drug Substance Development) | [LOCAL-PARTIAL] | *workflow-idea.md §3.9.1 D-2 — DOWNLOADED ✅ (`.claude/corpus/Pilot/ICH-Q11.pdf`, 30p, sha256:7a1b2842…299)* |
| 15 | **GMP** | 21 CFR Part 211·600 (eCFR XML, combined) | [LOCAL-PARTIAL] | *workflow-idea.md §3.9.1 D-2 — DOWNLOADED ✅ (`.claude/corpus/GMP/FDA-21CFR-Part211-600.xml`, sha256:d601cfcd…af8)* |
| 16 | **GMP** | EU GMP Annex 1 + 2 + 15 (3 separate EMA PDFs) | [LOCAL-PARTIAL] | *workflow-idea.md §3.9.1 D-2 — DOWNLOADED ✅ (`.claude/corpus/GMP/EU-GMP-Annex-{1,2,15}.pdf`, total 100p)* |
| 17 | **RA-CMC** | ICH M4Q (CTD Module 3 overall — covers 3.2.S/3.2.P/3.2.R via internal headings, Step 3 substantive) | [LOCAL-PARTIAL] | *workflow-idea.md §3.9.1 D-2 — DOWNLOADED ✅ (`.claude/corpus/RA-CMC/ICH-M4Q.pdf`, 24p, sha256:c3edcf44…f58)* |

### §3.3 Patches / Recovery / 5th-audit closures (12) *(workflow-idea.md §3.13·§3.14·§3.15·§3.17)*

| # | ID | Default | Source |
|---|---|---|---|
| 18 | **P1-Patch-α** + **Q-1-β** integrated dispatcher absorption | PreToolUse hook payload sanitization (corpus verbatim 0 egress / metadata + prompt only) | *workflow-idea.md §3.17.2* |
| 19 | **P4-Patch-rec** = α + γ | Receipt enforces ≤ 4 questions, ≤ 3 options each; 0 questions when unambiguous | *workflow-idea.md §3.17.3* |
| 20 | **M-Patch-1-α** | V-3 measurement = AC-10.4 user "insufficient / re-interpret" frequency | *workflow-idea.md §3.14.1 + §3.16.3.1* |
| 21 | **M-Patch-2-γ** | Corpus-change slot embedded in receipt red-cell (T1-B pattern) | *workflow-idea.md §3.14.2 + §3.16.3.1* |
| 22 | **M-Patch-3-γ + β** | Safe-fallback mode for 가-2 abstain + digital-PDF-only seed (auto-reject OCR-required) | *workflow-idea.md §3.14.3 + §3.16.3.1* |
| 23 | **M-Patch-4-γ** | Hypothesis separation for §3.5.5 vs §3.0.2 contradiction (forbidden-conformant) | *workflow-idea.md §3.14.4 + §3.16.3.1* |
| 24 | **M-Patch-5-α** | V-10 inspector mode = read-only view isolation + access log | *workflow-idea.md §3.14.5 + §3.16.3.1* |
| 25 | **M-Patch-6-default-α** | Order-1 (U-2 BM8 adoption) starting-point default = system | *workflow-idea.md §3.14.6 + §3.16.3.1* |
| 26 | **Q-1-β** SOT serialization | Integrated dispatcher absorbs single-write contention | *workflow-idea.md §3.15.1 + §3.16.3.1* |
| 27 | **Q-2-β** sub-agent recursion | Leaf-only — Phase 0 sub-agents do not spawn child sub-agents | *workflow-idea.md §3.15.2 + §3.16.3.1* |
| 28 | **Q-3** 1-model fallback / J-1 split | Deterministic-formula split when 3-way → 1-model fallback (R-9 (g)) | *workflow-idea.md §3.15.3* |
| 29 | **Q-5** D-2 partial download recovery | Resume at item granularity; abstain on permanent fail (FR-11 AC-11.3) | *workflow-idea.md §3.15.5 + 4th K-6/A-6* |

### §3.4 Phase 0 Representative Combination + Adjacent D / L / G / H / Z / EV Closures (17) *(workflow-idea.md §3.16.3.1 anchor + §3.9·§3.10·§3.0·§3.16·§3.8·§3.10.3 cross-section)*

> **Cross-section sourcing note**: §3.16.3.1 itself contains 17 rows (BM8/AD/O/L-1/L-2/J/S-1/S-2/S-3/M-Patch-1~5/Q-1/Q-2/J-2-d). For this receipt, items 30–46 are the 17 representative anchors **across §3.16.3.1 + adjacent closures** (D-3·D-4·D-5 from §3.9.1, L-3·L-4 from §3.10.1, G-1 from §3.0.5.1, Z-1-α from §3.16.1, H-1·2·3 from §3.8, EV-1 from §3.10.3.1). Each row's `source:` tag is authoritative; the section header is a logical grouping, not a single-source claim.

| # | Area | Default | Source |
|---|---|---|---|
| 30 | **AD auto-diagnosis** | AD-1 (decorrelated jitter retry) | *workflow-idea.md §3.16.3.1 + N4-23·24·25* |
| 31 | **3-way agreement (Phase 0)** | O4 — Claude-only fallback | *workflow-idea.md §3.16.3.1 + anchor ⑤* |
| 32 | **L-1 deep-link tech** | L-1-δ (`file://...pdf#page=N` anchor URL) + L-1-ε (frozen PNG) fallback | *workflow-idea.md §3.16.3.1 + §3.10.1 L-1* |
| 33 | **L-2 link-break detection** | L-2-α (periodic hash check + auto frozen-PNG fallback) | *workflow-idea.md §3.16.3.1 + §3.10.1 L-2* |
| 34 | **L-3 frozen-fallback** | (i) PDF copy T0-immutable + (ii) PNG 200dpi T2-demotable, auto sequential fallback | *workflow-idea.md §3.10.1 L-3 + FR-3 AC-3.4.1* |
| 35 | **L-4 deep-link migration** | Auto path migration on guideline update; abstain on permanent loss | *workflow-idea.md §3.10.1 L-4 + R-10 (d)* |
| 36 | **J consensus arbiter** | J-1 (deterministic formula) + J-3 (validate_verification.py hook) integrated | *workflow-idea.md §3.16.3.1 + §3.11* |
| 37 | **S-1 absent-assertion** | S-1-β (provisional conservative threshold + abstain default) | *workflow-idea.md §3.16.3.1 + §3.12.1* |
| 38 | **S-2 multilingual vs verbatim** | S-2-α (English original verbatim + Korean translation banner separate) | *workflow-idea.md §3.16.3.1 + §3.12.2* |
| 39 | **S-3 multi-position ALCOA+** | S-3-α (single-position only — Original record preserved) | *workflow-idea.md §3.16.3.1 + §3.12.3* |
| 40 | **D-3** answer-type priority per area | R&D = regulatory primary / Pilot = direction primary / GMP = regulatory primary / RA CMC = regulatory + direction tied | *workflow-idea.md §3.9.1 D-3* |
| 41 | **D-4** authority hierarchy | ICH > FDA > EMA > user SOP (single hierarchy) | *workflow-idea.md §3.9.1 D-4* |
| 42 | **D-5** 4-area meaning split | Single T2-A Q-Comprehension sub-agent with intra-step area branch (G-4 ≤ 5 conformant) | *workflow-idea.md §3.9.1 D-5* |
| 43 | **G-1 Phase 0 6-FR core** | FR-1·2·3·10·11·15 = 80% star-value coverage hypothesis | *workflow-idea.md §3.0.5.1 G-1 + §3.5.1* |
| 44 | **Z-1-α Order discipline** | Order-1 → 2 → 3 → 4 → 5 sequential mandatory (combinatorial collapse 540→1) | *workflow-idea.md §3.16.1 Z-1* |
| 45 | **H-1·2·3 guardrails** | Phase-2+ demotion (T2-F·T4-D), workflow.md form-decision, background-only longitudinal | *workflow-idea.md §3.8 + 2nd reflection rec-5* |
| 46 | **EV-1 deep-link survival** | Frozen PNG (L-1-ε) T0-immutable permanent — environment-change agnostic (V-1 longitudinal 6mo–7yr) | *workflow-idea.md §3.10.3.1 + 4th K-11* |

---

## §4. ★ 4-Keyword User Assertion Slots — RED CELLS *(S4-rec-α visual separation — Step 2 ✅ FILLED)*

> **anchor ③b compliance**: System never estimated; values below are **direct user natural-language assertions** captured in Step 2 (Round 1: V-5/V-6/V-7/V-8 / Round 2: V-10). Each is an ALCOA+ 5-tuple in `.claude/pending-assertions.tmp.jsonl`, to be hash-chained into `.claude/state.yaml + assertions.jsonl` at Step 5 SOT bootstrap.
>
> **ALCOA+ Attributable** (FR-8 audit-isolated area, §1.3.3): every assertion is `(asserter=user, time_iso=2026-05-06T14:52:55Z [Round 1] / 2026-05-06T15:[Round 2]Z, V-N, value, source-NL-verbatim, session_id=b7922b58f72d)` — append-only preserved.

<!-- RED-CELL -->
| V-N | Item | **[★ 빨간 칸] User-Asserted Value (Step 2)** | Round | source-NL-verbatim |
|---|---|---|---|---|
| **V-5** | Citation Faithfulness threshold | ✅ **verbatim 95% (Levenshtein ≥0.97)** | Round 1 | `verbatim 95% (Levenshtein ≥0.97)` |
| **V-6** | Page Capture resolution (dpi) | ✅ **200 dpi (PyMuPDF default)** | Round 1 | `200 dpi (PyMuPDF 기본)` |
| **V-7** | Hyperlink reach mechanism | ✅ **L-1-δ + L-1-ε fallback integrated (Phase 0 권장)** | Round 1 | `L-1-δ + L-1-ε fallback 통합 (Phase 0 권장)` |
| **V-8** | 3 Answer types × 4 areas | ✅ **3-type all (regulatory + trend + direction; ★ verbatim 정합)** | Round 1 | `3 type 모두 (★ verbatim 정합)` |
| **V-10** | 1-user-only assertion | ✅ **single-user only (pure V-10) — V10-Audit-α + NFR-9 가-6 build-block active** | Round 2 | `본인 단독 사용 (순수 V-10)` |
<!-- /RED-CELL -->

> **Visual separation (S4-rec-α)**: The HTML comment `<!-- RED-CELL -->` and the `**[★ 빨간 칸]**` prefix mark this section for renderer differentiation; user-facing output MUST visually highlight these rows (S4-rec-α requires this).
>
> **Auxiliary Step 2 assertions** (not red cells but captured in same queue):
> - **가-5** (English readability): ✅ `보통 이상 — 영문 인용 verbatim 가능` — PRD 가-5 default confirmed.
> - **D-2 RA CMC count**: ✅ `13건 (M4Q + 3.2.S + 3.2.P + 3.2.R)` — receipt §3.2 updated 11→13 items, §3 total 47→49.
> - **§3 47/49 negations**: ✅ `모두 동의 — 부정 0건` — all defaults adopted.
>
> **Round 2 asserted at**: 2026-05-06T14:5[6-9]Z (within Step 2 ≤ 5 NL utterances budget — used 2 of 5).

---

## §5. self-disclose

- **Anchor compliance**:
  - ① quality-first: 49 recommendations exhaustively pinned with sources; tokens/length not minimized (anchor ① priority).
  - ② local-execution: every default carries a LOCAL tag; D-2 seeds (13 items) tagged [LOCAL-PARTIAL] (public-domain auto-download requires anchor ② metadata-only egress check, deferred to Step 3 corpus-loader).
  - ③ + ③b: external-conclusion-assertion confined to PRD external outputs; ★ 4-keyword thresholds NEVER estimated by system — Step 2 user direct assertion captured in `.claude/pending-assertions.tmp.jsonl` (V-5/V-6/V-7/V-8/V-10 all ✅ asserted).
  - ④ user-code-illiterate: every assertion path was natural-language-only (no slash, no form, no code) — used 2 NL utterances (rounds) within ≤ 5 budget.
  - ⑤ subscription-CLI-only: Phase 0 = Claude-only (Q-ω-A user-acknowledged pinned).
  - 6 V-10 single-user: NFR-9 가-6 build-block + V10-Audit-α active (user-asserted Round 2).
  - 7 traceability-without-implementation-detail: every pin carries a `*source: prd.md §N*` or `*workflow-idea.md §N*` tag — implementation algorithms remain in workflow.md.
  - 8 adversarial-defense-priority: ★-confirmation-damage 3 items (A-1·A-7 disk / C-1 user-assertion governance / C-5 SC-6.3 evaluation fairness) covered via NFR-9 가-7 + §1.3.3 + SC-6.3 trilemma references in §2.3.
- **W1 ★ verbatim immutability**: byte-identical to prd.md §0.1 — verified by inline check (PASS).
- **W2 source-tag completeness**: every estimation row in §2.1, §2.2, §2.3, §3.1–§3.4 carries an explicit source tag (PRD § or workflow-idea.md §); user-asserted V-N rows additionally cite Step 2 assertion source. Zero estimation without source.
- **W3 red-cell preservation**: V-5·V-6·V-7·V-8·V-10 slots all present with `<!-- RED-CELL -->` HTML comment + `**[★ 빨간 칸]**` prefix preserved; defaults filled by user direct assertion (NOT system estimation — anchor ③b compliant).
- **One-screen budget**: each section ≤ 30 items (NFR-10.1). §3.2 now 13 rows (within budget); §3.4 17 rows (within budget).
- **Step 2 closure**: ✅ COMPLETE. Round 1 (4 ★ red cells V-5/V-6/V-7/V-8) + Round 2 (V-10 + 가-5 + D-2 + §3 negation) → 2 NL utterances total, ≤ 5 budget (40% utilization). All 5 red cells + 3 auxiliary assertions queued. Q-α final-research §0.6.1 cross-ref retained as-is — user did not flag for deeper traceability.
- **Recovery contract**: if PRD/workflow-idea parsing fails → 3 retries with decorrelated jitter (N4-23) + non-technical user notice; if W1 verbatim-change detected → immediate abstain + user prompt to restore PRD original; if any of the 49 recommendations missing → ID reported + auto re-extract once.

---

## §6. Cross-references (Appendix D)

> Detailed trade-offs and round-05+ trigger candidates for items 1–46 are pinned in workflow-idea.md §3 and PRD Appendix D (B-Map-1~11 BLOCKER / C-Map-1~8 Critical / M-Map-1~3 Major). This receipt is *defaults-only*; deep-dive belongs to subsequent rounds (V-Reflect-1·V-Reflect-2 trigger).

| Cross-ref | Location |
|---|---|
| 5 P0 active estimations detail | *prd.md §9.1 + §9.4 operating box* |
| 4 §0.7 decisions | *prd.md §9.2* |
| 12 V variables full table | *prd.md Appendix C.6.1 + §9.1.5* |
| 46 recommendations detailed trade-offs | *workflow-idea.md §3.1–§3.17* |
| ★ 4-keyword threshold rationale | *prd.md §1.3.1 + NFR-1 (Q-3 retraction) + §1.3.3 governance* |
| BLOCKER 11 / Critical 8 / Major 3 (round-05+ triggers) | *prd.md Appendix D + §9.1.5* |

---

[Generated by]: Claude Opus 4.7 (1M context) — orchestrator (Claude Code main session) — Step 1 BM8-α  
[Generation time]: 2026-05-06 (Asia/Seoul)  
[Input data]: prompt/prd.md (1457 lines, 4-reflection revision) + prompt/workflow-idea/workflow-idea.md (2137 lines, 5th-audit reflection)  
[Next step]: Step 2 (human) — user fills V-5·V-6·V-7·V-8·V-10 red cells + negates any §3 defaults disagreed with (≤ 5 NL utterances per BM8-α §0.5 (b))
