# DECISION-LOG — Child Vaccine/Bio QA AI Staff System (`child/`)

> Architectural Decision Records for the child snapshot. Mirrors the parent
> `DECISION-LOG.md` pattern (DNA inheritance per `soul.md §0`) but scoped to
> child-specific decisions made post-Step-11 build.
>
> Decisions are append-only. Supersession requires an explicit superseding ADR,
> never silent edit. Verbatim status: every entry is `accepted` unless explicitly
> marked `superseded` with a forward pointer.

---

## ADR-TDC-1 — Tiered Discriminative Criteria (TDC) Adoption

| Field | Value |
|---|---|
| **Status** | accepted |
| **Date** | 2026-05-08 |
| **Cycle** | 6 ("Difficulty Evolution") |
| **Authors** | parent orchestrator (proposed); user (asserted) |
| **Supersedes** | none |
| **Superseded by** | none |
| **Related** | parent `prompt/workflow.md` §Step 14 (4-layer verification stack), `code-quality-guide.md §5` (pACS), `code-quality-guide.md §13` (Quality-Extended Mode), child `workflow.md` Step C-5b/C-5c/C-5d |

### Decision

Adopt a 4-tier discriminative evaluation overlay (TDC — Tiered Discriminative Criteria) on top of the existing 5 scoring mechanisms (pACS · semantic-judge · L0 · L2 · PPC). Level 0 is the existing pass/fail floor. Level 1 (Excellent) and Level 2 (Master) are user-assertable upgrades that introduce strict-superset criteria to distinguish *excellent from merely passing* and *master from merely excellent*. Level 3 (Asymptote) is a structurally unreachable theoretical perfection target reserved as a perfectionism incentive.

### Context

Cycles 2–5 (pCFS design → self-trust adversarial review → score-raising strategy → reward-learning evaluation) cumulatively identified that the existing 5 scoring mechanisms are pass/fail-centred. Concrete evidence:

- `state.yaml.outputs.step-12.v3_l2_dual_pacs`: reviewer = 55, fact_checker = 88, but `post_fix_converged: true`. The 33-point gap and the 55<70 threshold breach are absorbed under a single "PASS" verdict — distinguishing excellent from passing is structurally impossible in Level 0.
- `state.yaml.adversarial_round.v1_to_v3_trajectory`: reviewer pACS 58→66→75, fact-checker 86→90→92. v3 plateaus; further iteration has no measurable target.
- `code-quality-guide.md:73`: `min(F, C, L) ≥ 0.7` collapses 0.71 and 0.99 into the same PASS class — a 28-point spread invisible to the gate.

The user's proposal ("난이도 진화" — difficulty evolution: criteria escalate from "Does the code work?" to "Does it work fast and efficiently in edge cases?") directly addresses the plateau by making criteria a moving target. Cycle 6 evaluation concluded this is the most structurally significant single proposal across Cycles 1–6 because it simultaneously *partially* addresses 5 cumulative defects:

1. **F1 Self-circularity** (Cycle 3 §3) — moving criteria are harder to game by self-rate inflation alone.
2. **F3 SOT internal contradiction** (Cycle 3 §3) — multi-level scoring distinguishes the 33-point reviewer/fact-checker gap.
3. **F5 pCFS_min censorship incentive** (Cycle 3 §3) — Level criteria reward additional content rather than truncation.
4. **Tier 3 SRCS 4-axis ceiling 0.95** (Cycle 4 §4) — Level 2 criteria push past the Level 0 ceiling.
5. **Goodhart 5 failure modes** (Cycle 5 §2) — moving target is structurally Goodhart-resistant.

### Alternatives Considered

| Alternative | Rationale for rejection |
|---|---|
| **Static threshold raise** (0.7 → 0.85 fixed) | Solves Tier 3 ceiling but not the plateau (still pass/fail above the new threshold). Does not address F1·F3·F5. |
| **RL fine-tuning on score signals** (Cycle 5 I-1/I-2) | Hard-violates anchor ② (egress) + ③b (V-N auto-estimation) + ④ (user code) + ⑤ (subscription-CLI). Permanently rejected by ADR-TDC-2 below. |
| **3-tier (Level 0/1/2 only)** | Loses the perfectionism asymptote (Level 3). Anchor ③ guard is weakened — the ceiling is reachable, which invites self-asserted "perfect" claims. |
| **Auto-promotion based on plateau detection** | Violates anchor ④ (user-code-illiterate) spirit and anchor ③b spirit (system-inferred thresholds). Application must be user-only. |

### Consequences

#### Positive

1. Plateau above pass threshold (cycles 2–5 identified this is universal across pACS, judge, L0, L2, PPC) is broken by tiered criteria.
2. Goodhart counter-measures (5 invariants) become enforceable runtime invariants, not mere recommendations.
3. v1→v3 iteration trajectory now has measurable next-step targets (v4 → v5 → ... reach Level 1 → Level 2).
4. AlphaFold pLDDT 4-zone discrimination pattern is structurally mirrored locally without requiring external ground truth (ground truth absence is acknowledged as the Phase 0 ceiling at Level 2).

#### Negative / Risks

1. Level 1+ requires Quality-Extended Mode (NFR-3 watchdog disabled) — increases per-answer compute time. Mitigated by sole user-assertion activation.
2. Level threshold values (0.85 / 0.95 / asymptote) are themselves new assertions. Mitigated by ADR-TDC-1.A (immediately below) which scopes them out of anchor ③b's V-N protection.
3. Plateau detection at N=100 is statistically thin for the rare events at Level 2. Mitigated by `external_anchor_correlation_min ≥ 0.6` requirement before Level 2+ may operate.

### Constraints (immutable invariants — see ADR-TDC-1.A)

1. **anchor ③b strict** — V-5 / V-6 / V-7 / V-8 thresholds are PERMANENTLY out of TDC scope. Plateau detection on these mechanisms is a no-op. Schema field `tdc_levels.forbidden_evolution_scope.v_n_thresholds` enumerates all four. Hook + agent + workflow text all enforce.
2. **W1 verbatim invariant** — the ★ verbatim sanctity definition is permanent across all Levels. Levels 1+ may add SURROUNDING precision (page accuracy / section accuracy / line accuracy / D-4 hierarchy compliance) but never redefine "verbatim 100%".
3. **Phase 0 ceiling = Level 2** — Level 3 (theoretical asymptote) is structurally unreachable in Phase 0 by anchor ③ guard. Self-asserted F=100 / C=100 / L=100 trigger `tdc-evolution-protocol-violation`. Cap at 99 in Phase 0.
4. **User-only application** — system PROPOSES Level promotion (E-2). User APPLIES it (E-3). Promotion never occurs without an `assertions.jsonl` `tdc_level_assertion` event with `asserted_by_user: true`.
5. **Quality-Extended pre-condition** — Level 1+ requires Quality-Extended Mode already active. Level 1+ + Default Mode is a `tdc-evolution-protocol-violation`.
6. **Goodhart counter-measures (5 invariants, all TRUE)** — moving-target / diversity-axis / V-N-excluded / adversarial-blind-compare / external-anchor-correlation ≥ 0.6. Any one false → fall back to Level 0.

### Validation Path

1. `child/state-schema.yaml.tdc_levels` defines the schema with field-level invariants.
2. `child/workflow.md` Step C-5b/C-5c/C-5d defines runtime activation, the 3-step evolution protocol (E-1 plateau → E-2 proposal → E-3 user assertion), and the Phase 0 Level 2 ceiling.
3. `child/.claude/agents/tdc-evaluator.md` is the proposal-only evaluator that hard-refuses V-N or W1 touches with `tdc-evolution-protocol-violation`.
4. `child/.claude/agents/{reviewer, fact-checker}.md` are extended with Level-aware pACS scoring; Phase 0 score caps at 99 to preserve anchor ③.
5. `child/CLAUDE.md` "TDC 정책" surfaces the policy in Korean for user-facing natural-language assertion (anchor ④).

### V-N Isolation Proof (anchor ③b strict)

The mathematical separation between TDC-controlled evaluation Levels and V-N user-asserted thresholds is enforced structurally, not by filter:

- **Schema separation**: `tdc_levels.forbidden_evolution_scope.v_n_thresholds` lists V-5 / V-6 / V-7 / V-8 as permanently excluded mechanisms. The five TDC-evaluable mechanisms (pacs / semantic_judge / l0_anti_skip / l2_divergence / ppc) are *disjoint* from the four V-N mechanisms — no shared field, no shared threshold. The schema disjointness can be verified by AST-scanning both lists.
- **Read-side enforcement**: `tdc-evaluator.md` Step 1 verifies `forbidden_evolution_scope.v_n_thresholds` lists all four V-N entries before any evaluation. If missing, the evaluator refuses.
- **Write-side enforcement**: `assertions_snapshot.{v5_threshold, v6_dpi, v7_media, v8_answer_types}` is the *only* source of truth for V-N. TDC's `tdc_level_assertion` events use a different schema and a different source field — no overlap.
- **Runtime test** (Phase 1+ TODO): an automated test will iterate over all `tdc_level_assertion` events recorded in `assertions.jsonl` and confirm zero references to `assertions_snapshot.v5_threshold / v6_dpi / v7_media / v8_answer_types`. Until that test exists, the schema disjointness above is the operational guarantee.

### Audit Surface

The following audit event types extend `audit.jsonl`:

- `tdc-level-promotion-proposed` (E-2 output)
- `tdc-level-promotion-asserted` (E-3 output — written by orchestrator after user assertion)
- `tdc-level-evaluation` (per-artifact Level evaluation result)
- `tdc-plateau-detected` (E-1 output)
- `tdc-evolution-protocol-violation` (any of the 6 invariants violated)
- `tdc-v_n-isolation-verified` (Step 1 of tdc-evaluator's pre-condition check)

---

## ADR-TDC-2 — Permanent Rejection of RL Fine-Tuning / RLHF on Quality Scores

| Field | Value |
|---|---|
| **Status** | accepted (permanent — supersession requires anchor revision) |
| **Date** | 2026-05-08 |
| **Cycle** | 5 ("Reward-Based Learning Evaluation") |
| **Authors** | parent orchestrator (analysed); user (asserted via Cycle 6 implementation approval, which presupposes Cycle 5 conclusion) |

### Decision

Direct reinforcement-learning fine-tuning of model weights against the workflow's quality scores (pACS / semantic-judge / SRCS / PPC etc.) is permanently rejected. RLHF / RLAIF on self-trajectory data is also rejected. Inference-time alternatives (test-time best-of-N with reward selection; in-context scored iteration v1→vN; process-reward pruning) remain available and are subsumed under TDC's Level-aware evaluation.

### Rationale

Hard-violates 4 anchors:

1. **anchor ② local-execution-zero-egress** — fine-tuning requires an API-side training surface; subscription-CLI access does not expose one. RLHF data egress contradicts anchor ②.
2. **anchor ③b ★ 4-keyword threshold NO-ESTIMATION** — including V-5 / V-6 / V-7 / V-8 in the reward signal would auto-adjust those thresholds, which is the exact pattern anchor ③b prohibits.
3. **anchor ④ user-code-illiterate** — the user cannot author training code or training data pipelines.
4. **anchor ⑤ subscription-CLI-only** — Anthropic Claude subscription-CLI does not expose fine-tuning. Other vendor APIs are forbidden by anchor ⑤.

Additionally amplifies F1 (Cycle 3 §3) — self-rated reward on self-trajectory data is a self-circular optimisation loop whose attractor is "appears confident" rather than "is correct". AlphaFold pLDDT succeeded only because external lDDT-Cα ground truth exists; this workflow has no equivalent.

### Constraint

Future cycles MAY revisit this decision IF and ONLY IF (a) anchor ② / ③b / ④ / ⑤ are formally revised by user assertion via assertions.jsonl, AND (b) an external ground-truth signal (e.g., human-validated regulatory citation correctness over ≥ 6 months longitudinal data) is available to anchor the reward, AND (c) F1 self-circularity is structurally addressed. Until all three hold, this ADR remains in force.

---

## ADR-ROUTER-LANG — Smart-Router Forbidden-Options Bilingual Pinning + Three-Axis Self-Check

| Field | Value |
|---|---|
| **Status** | accepted |
| **Date** | 2026-05-08 |
| **Cycle** | post-Cycle-6 audit (5-master scorecard §4.4 W-1 / Parnas P2 weakness closure) |
| **Authors** | parent orchestrator (proposed); user (asserted, "승인한다") |
| **Supersedes** | none |
| **Superseded by** | none |
| **Related** | `child/state-schema.yaml.guidance_mode.forbidden_options`, `child/.claude/agents/smart-router.md` Step 2, parent ADR-054 (SOT/spec drift), Parnas (1972) "Information Hiding" §Module Secrets, Donald Norman (1988) Forcing Function |

### Decision

The SOT-pinned `forbidden_options` denylist (consulted by the Smart Router to refuse build-territory entries from the user-guidance menu) is extended with four bilingual variants of the canonical "Infrastructure Build re-execution" expression:

1. `Infrastructure rebuild`            *(English — rebuild verb form)*
2. `Infrastructure Build 재실행`       *(Korean of the canonical English — matches the user's verbatim assertion)*
3. `인프라 빌드 재실행`                 *(Korean fully-Hangul form)*
4. `인프라 재빌드`                      *(Korean short form)*

Concurrently, `smart-router.md` Step 2 self-check is upgraded from exact-string equality to a three-axis match:

- **Axis 1 — Casefold normalization** (English variant collapse).
- **Axis 2 — Substring containment** (paraphrased-leak detection).
- **Axis 3 — Bilingual cross-field scan** (Korean forbidden in `label_en` is still a leak, and vice versa).

### Context

Cycle 1 (Smart-Router build, 2026-05-08) pinned 12 forbidden options as exact English strings. The user's natural-language assertion of the absolute rule was given in Korean: *"Infrastructure Build 재실행 옵션은 절대로 나타나지 않도록"*. This Korean string did not match the English-only pin under exact-equality comparison.

The post-Cycle-6 5-master scorecard (Parnas / Norman / Evans / Dijkstra / Hoare) flagged this as W-1 in §4.4: a *language-asymmetric Module Secret* leak. The canonical English secret was hidden, but its Korean translation was not. A malicious or accidental `execution_modes` entry with `label_ko: "Infrastructure Build 재실행"` would have passed Cycle-1's self-check — defeating the structural-separation invariant the user explicitly asserted.

This is a real-world instance of Parnas (1972) §3 — *"the secret must remain hidden under all surface forms."* Surface form here = natural-language locale.

### Alternatives Considered

| Alternative | Rationale for rejection |
|---|---|
| **Translate at runtime via LLM (Claude call inside router)** | LLM call inside the router introduces non-determinism into a structural invariant. Anchor ② (no external egress) and Anchor ④ (deterministic routing) violations. Would also re-introduce the very LLM dependency we are trying to *bound* with SOT pinning. |
| **Regex pattern (e.g., `/Infrastructure.*Build|인프라.*빌드/i`)** | Regex is filter-style. The user explicitly forbade filter-style hiding for routing decisions ("권한 분기 은닉이 아닌 모드 경계 분리"). SOT-pinned literals preserve audit clarity — a leak-event log can name the exact matched string and field. |
| **Skip Korean variants — rely on MB-1/MB-3 structural separation only** | Single-layer defense. Anchor 8 (adversarial-defense) spirit is defense-in-depth. A bilingual self-check is *redundant* relative to MB-1/MB-3, but redundancy is the point — Hoare H3 *"Audit on Failure"* requires the leak to be visibly and audibly logged, not silently absorbed by a structural layer two steps away. |
| **Add every conceivable Korean/English variant exhaustively** | Combinatorial explosion + over-match risk. The four added entries each carry a ≥2-token discriminating prefix; this scope is sufficient for the canonical phrase and stops there. Append-only protocol absorbs future discovered variants. |

### Consequences

#### Positive

1. **Module Secret symmetry restored** (Parnas P2 expected 88 → 100). Korean and English forms of the canonical build-territory secret are equally hidden.
2. **Three-axis self-check** catches: (a) case variants ("RE-EXECUTION"), (b) embedded leaks ("Mode X — Infrastructure Build 재실행 (admin)"), (c) cross-field bilingual leaks (Korean string mistakenly placed in `label_en`).
3. **Audit-log forensic clarity** — every leak event records the exact matched forbidden string and the match axis (substring/casefold/bilingual) and field. Post-hoc analysis of any leak is deterministic.
4. **Anchor 8 adversarial-defense reinforced** — prior to this ADR, a Korean-variant leak would have been *silent* (absent from the audit log). Now any leak is audibly logged, satisfying Hoare H3.
5. **5-master scorecard improvement (projected)** — Parnas P2 88→100, Hoare H1 91→96, Hoare H3 97→99. Composite score 91.4 → ~93 (∆ +1.6).

#### Negative / Risks

1. **Substring matching may over-match** — a legitimate `execution_modes` entry whose `label_ko` legitimately contains "재실행" (e.g., "재실행 가이드" — re-execution guide for *answer types*, not infrastructure) could be falsely blocked if the entry were ever added. **Mitigated** by the *discriminating-prefix rule*: every entry in `forbidden_options` MUST carry a ≥2-token prefix ("Infrastructure Build" or "인프라 빌드"). Single-token entries are forbidden by the rule itself.
2. **Future natural-language variants not covered** — e.g., "빌드 다시", "rebuild infra", "다시 빌드" are not in the current denylist. **Mitigated** by the *append-only* protocol of `forbidden_options`: discovered variants are appended (under the discriminating-prefix rule), never silently substituted.
3. **Schema and agent file are now coupled to the discriminating-prefix rule** — adding a new entry without the prefix would silently weaken the invariant. **Mitigated** by ADR-ROUTER-LANG itself documenting the rule, plus the schema comment block at the entry site (`state-schema.yaml.guidance_mode.forbidden_options` head comment).

### Constraints (immutable invariants)

1. **SOT remains single source** — the canonical denylist is `state-schema.yaml.guidance_mode.forbidden_options`. `smart-router.md` Step 2 *cites* this list as fallback when runtime `state.yaml.guidance_mode.forbidden_options` is absent. Any future variant is appended to the SOT *first*, before being usable at runtime.
2. **Append-only entries** — existing 12 entries unchanged. Four new entries appended with `# … variant — … (ADR-ROUTER-LANG)` comment markers.
3. **Discriminating-prefix rule** — every entry in `forbidden_options` MUST contain at least a 2-token discriminating prefix (e.g., "Infrastructure Build", "인프라 빌드", "/dispatch-step"). Single-token entries are forbidden because they would over-match legitimate menu labels.
4. **Anchor ③b strict — V-N untouched** — this ADR does not touch V-5 / V-6 / V-7 / V-8 thresholds, W1 verbatim definition, or `assertions_snapshot`. The fix is *strictly* in the routing self-check layer.
5. **Anchor ② local — no egress added** — substring + casefold + bilingual are all local string operations. Zero external API call introduced.
6. **Anchor ④ user-code-illiterate preserved** — leak audit notice is human-readable Korean/English; no code surfacing.

### V-N Isolation Proof

The four added entries match patterns "Infrastructure Build…", "Infrastructure rebuild…", "인프라 빌드…", "인프라 재빌드". None of these substrings appear in V-5 / V-6 / V-7 / V-8 threshold names, in W1 verbatim definition text, or in `assertions_snapshot.{v5_threshold, v6_dpi, v7_media, v8_answer_types}` field names. Disjointness is preserved by construction (build-territory vocabulary vs. answer-quality threshold vocabulary share no tokens).

### Validation Path

1. **T1 — Parent SOT/RLM mtime baseline before/after** = 0 delta (verified by `stat -f "%m %N"` on 8 parent authority assets).
2. **T2 — Schema YAML shape unchanged** — `state-schema.yaml` remains pseudo-YAML (type-annotation parse failure expected on map<…>; line 28 pattern preserved). New lines added under `forbidden_options` only.
3. **T3 — `forbidden_options` entry count** — `grep -c '^        - ' state-schema.yaml` within the `forbidden_options` block: 12 (existing) + 4 (new) = **16 entries**.
4. **T4 — Leak-detection simulation** — synthetic `execution_modes[i].label_ko = "Infrastructure Build 재실행"` triggers `[routing-leak detected]` audit notice via the three-axis Step 2 protocol. The match path is named in the notice (`substring` axis, `label_ko` field, forbidden string `"Infrastructure Build 재실행"`).

### Audit Surface

The following audit event is emitted by smart-router on any leak (already covered by Cycle-1's `routing-leak` event type; this ADR enriches the payload schema):

```
{
  "event_type": "routing-leak-detected",
  "ts_iso8601": "<UTC>",
  "entry_id": "<id from execution_modes>",
  "entry_field": "<label_en | label_ko | target | id>",
  "matched_forbidden_string": "<exact string from forbidden_options>",
  "match_axis": "<substring | casefold | bilingual>",
  "router_action": "refused-render",
  "remediation": "orchestrator-must-reconcile-SOT"
}
```

### Cross-references

- `child/state-schema.yaml.guidance_mode.forbidden_options` — canonical SOT-pinned set (16 entries).
- `child/.claude/agents/smart-router.md` Step 2 — three-axis self-check protocol.
- 5-master scorecard §4.2 (P2 Variation Isolation 88, H1 Illegal States Unrepresentable 91, H3 Audit on Failure 97 — pre-ADR baseline).
- Parent ADR-054 — analogous "documented spec ≠ runtime instance" pattern; this ADR closes the language-locale variant.

---

## Index

| ADR | Title | Status | Date |
|---|---|---|---|
| ADR-TDC-1 | Tiered Discriminative Criteria (TDC) Adoption | accepted | 2026-05-08 |
| ADR-TDC-2 | Permanent Rejection of RL Fine-Tuning / RLHF on Quality Scores | accepted | 2026-05-08 |
| ADR-ROUTER-LANG | Smart-Router Forbidden-Options Bilingual Pinning + Three-Axis Self-Check | accepted | 2026-05-08 |

---

> **Append-only invariant**: Future ADRs append below this line. Existing ADRs are never edited; supersession is recorded by adding a new ADR with a forward pointer to the superseded one and editing the superseded ADR's `Superseded by` field only.
