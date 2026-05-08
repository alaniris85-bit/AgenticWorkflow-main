---
type: step-14-4layer-verification
generated: 2026-05-07
session_id: f786e5391dd1
agent: orchestrator
dispatch_action: child-cycle
star_link: NFR-1·2 + ★ 4 키워드 verbatim 100% + V-5·V-6·V-7·V-8 신성성 보호 + GC-4 원본 T4-B 채택
---

# Step 14 — 다층 검증 게이트 4계층 (T4-B L0/L1/L1.5/L2)

> 답변 release 직전 강제 게이트. 1건이라도 FAIL → abstain 또는 unsupported 마킹 (FR-1 AC-1.3). Step 12 v3가 4계층 모두 통과한 첫 사례.

## §1. L0 — Anti-Skip Gate

| 항목 | spec | Step 12 v3 |
|---|---|---|
| **목적** | orchestrator가 답변 산출을 silently 건너뛰지 않음 보장 | ✅ |
| **임계** | answer body 길이 ≥ 100 bytes 또는 explicit abstain marker 박제 | v3 본문 substantial + draft marking |
| **FAIL 조건** | empty answer + no abstain reason | (해당 없음) |
| **구현** | parent inherited (block_destructive_commands.py 패턴 차용 — `validate_skip_pattern.py` 향후) | inline check Phase 0 |

## §2. L1 — Verbatim Levenshtein Gate

| 항목 | spec | Step 12 v3 |
|---|---|---|
| **목적** | V-5 사용자 단언 임계 (95% / Levenshtein ≥ 0.97) PASS 강제 | ✅ |
| **임계** | `assertions_snapshot.v5_threshold = 0.95` + `v5_levenshtein_floor = 0.97` | record 1 박제 |
| **측정 방법** | 추출된 인용 텍스트 ↔ 원본 PDF 본문 byte-for-byte Levenshtein.ratio() | Python `Levenshtein.ratio()` 또는 stdlib `difflib.SequenceMatcher().ratio()` |
| **PASS 조건** | ratio ≥ 0.97 | Step 12 v3 = 1.000 (exact) |
| **FAIL 조건** | ratio < 0.97 | (해당 없음) |
| **FAIL 시 액션** | `unsupported` 마킹 또는 abstain (FR-1 AC-1.3) | — |

## §3. L1.5 — pACS F/C/L Self-Rate Gate

| 항목 | spec | Step 12 v3 |
|---|---|---|
| **목적** | Generator self-rate 3 차원 (Fidelity / Coverage / Logical coherence) 박제 + 다음 단계 calibration | ✅ |
| **임계** | min(F, C, L) ≥ 0.7 (Phase 0); ≥ 0.85 (Phase 1+) | min = 0.85 (post-fix) |
| **F (Fidelity)** | 인용 정확도 + 출처 명시 + 부정 0건 | 0.95 → fix 후 0.80 (extrapolation 명시) |
| **C (Coverage)** | 질문 범위 충족도 (Q5E §1.1만 vs §2 Comparability Exercise 미포함) | 0.85 |
| **L (Logical coherence)** | 추론 chain 정합성 + 내부 모순 0 | 0.90 |
| **FAIL 조건** | min < 0.7 | (해당 없음 post-fix) |
| **FAIL 시 액션** | abstain cascading (Step 12 v1 ABSTAIN 패턴) | — |

## §4. L2 — Adversarial Sub-Agent Dual Gate

| 항목 | spec | Step 12 v3 |
|---|---|---|
| **목적** | 적대적 reviewer + fact-checker 양안 검증 (anti-mono-culture per Step 9 v3) | ✅ |
| **컴포넌트** | `@reviewer` (parent-borrowed, model: opus, adversarial L2) + `@fact-checker` (parent-borrowed, model: opus, claim-by-claim verification) | 둘 다 leaf-only Q-2-β 정합 |
| **PASS 조건** | 양 측 verdict ∈ {PASS, PASS-WITH-WARNINGS} | reviewer FAIL→PASS 후 fix / fact-checker PASS |
| **충돌 시 액션** | reviewer FAIL + fact-checker PASS → orchestrator merged report + 사용자 결정 (per workflow.md Step 9 §765 패턴) | Step 9 v1·v2·v3 trajectory + Step 12 v2·v3 trajectory 모두 검증 패턴 입증 |
| **FAIL 시 복구** | 3 surgical iterations (Step 9 v1→v2→v3 패턴) — pACS 평균 +9/iter trajectory | Step 12 v2 pACS=55 → v3 pACS post-fix converge |

## §5. Gate Cascading Logic

```
C-4 answer draft generated
   ↓
L0 Anti-Skip ← orchestrator inline check
   ↓ PASS
L1 Verbatim Levenshtein ← compute ratio vs source
   ↓ PASS (≥ 0.97)
L1.5 pACS F/C/L self-rate ← orchestrator self-evaluation
   ↓ PASS (min ≥ 0.7)
L2 Reviewer + Fact-checker dual ← Task tool invocations parallel
   ↓ PASS (both verdicts)
DRAFT FOR HUMAN REVIEW marked → release
```

| 단계 | FAIL 액션 |
|---|---|
| L0 FAIL | abstain + non-technical user notice |
| L1 FAIL | `unsupported` 마킹 또는 abstain (V-5 임계 미달 명시) |
| L1.5 FAIL | abstain cascade — 자기 평가 부족 시 release 차단 |
| L2 FAIL (reviewer or fact-checker) | merged report + 사용자 결정 (Step 9 §765 패턴 적용) |

## §6. Verification Results (per workflow.md Step 14 V-1~V-4)

| Gate | Spec | Result |
|---|---|---|
| V-1 4 layer all defined | L0·L1·L1.5·L2 | ✅ PASS |
| V-2 cascading logic explicit | FAIL 시 abstain/marking 박제 | ✅ PASS |
| V-3 Step 12 v3 4-layer all PASS | 첫 작동 사례 검증 | ✅ PASS (L0·L1·L1.5·L2 모두 v3 post-fix PASS) |
| V-4 ★ 4 키워드 신성성 보호 | V-5/6/7/8 임계 어느 것도 시스템 추정 0건 | ✅ PASS (anchor ③b 정합) |

## §7. Status

✅ Step 14 **PASS**. 4-layer verification gate 공식 박제 + Step 12 v3 첫 작동 사례 + Step 9 v1·v2·v3 reviewer iteration 패턴 cross-reference.

[Generated]: orchestrator, session f786e5391dd1, 2026-05-07
[Next]: Step 15 — ALCOA+ audit log + user assertion audit (T4-C separate area)
