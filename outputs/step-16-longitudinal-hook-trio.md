---
type: step-16-longitudinal-hook-trio
generated: 2026-05-07
session_id: 8a05e9ca8737
agent: orchestrator
dispatch_action: child-cycle
star_link: FR-14 + V-1 부사구 longitudinal + V-1·V-3·V-4 6개월~7년 동거 본질 + H-3 background 강제 가드레일
---

# Step 16 — Longitudinal 누적 (T2-C Hook Trio — Background 강제)

> **per Step 8 v3 area mapping** + workflow-idea §3.0.3 K-13 강도 라벨 (III) — T2-C는 **Phase 0 OOS / Phase 1+ 활성**. Step 16 본 단계는 *spec 박제 + Phase 1+ 활성 트리거 명시*만; 실 hook 코드는 Phase 1+ R-Phase1 진입 시 child/.claude/hooks/scripts/에 추가.

## §1. Hook Trio Spec (Phase 1+ activation)

| Hook | Event | 함수 | Background 강제 |
|---|---|---|---|
| **PostToolUse** longitudinal_index_append | 답변 산출 직후 | (i) 질문 패턴 + (ii) 수신자 + (iii) ★ 4 키워드 충족 여부를 SOT longitudinal index에 누적 | `&` 또는 `nohup` 비동기, NFR-3 wall-clock 차단 0 |
| **Stop** trend_digest_increment | Claude Code Stop 이벤트 | trend digest (월별/주별 질문 빈도, 수신자 분포, V-N FAIL 빈도) 증분 갱신 | atomic write tmp + rename |
| **SessionStart** rlm_pointer_restore | Claude Code 세션 시작 | "어제의 답변 인덱스" RLM 포인터를 conversation context에 주입 | <2초 latency |

## §2. Background 강제 가드레일 (workflow-idea §3.8.3 H-3)

- (a) FR-14 학습·패턴·다음 무기 제시 → background only (NFR-10.3 (a) 정합)
- (b) FR-11 코퍼스 적재·갱신 in-progress → 답변 산출 우선 (NFR-10.3 (b) 정합)
- (c) FR-12 인스펙터 시연 → Phase 1+, 격리 (NFR-10.3 (c) 정합)
- (d) FR-15 능동 추정 박제 재계산 → background, 답변 차단 0 (NFR-10.3 (d) 정합)

## §3. Phase 0 vs Phase 1+ Activation Matrix

| 구성 | Phase 0 | Phase 1+ |
|---|---|---|
| longitudinal_index_append PostToolUse | ❌ disabled (G-5 ≤3 hook 예산은 q1_dispatcher 단독) | ✅ activated as 4th hook (budget expansion) |
| trend_digest_increment Stop | ❌ disabled | ✅ activated |
| rlm_pointer_restore SessionStart | ❌ disabled | ✅ activated |
| 학습 메커니즘 | inline orchestrator memo only (Step 13 C-9 next-weapon hint) | full longitudinal partnership (FR-14) |

## §4. Phase 1+ Activation Trigger

R-Phase1-A activation conditions per Step 8 v3 area #15:
- 사용자 명시 단언 "Phase 1로 진입" or `/proceed-phase1`
- OR 30-day operation milestone (M-0-4 trigger)
- OR Q-σ Anthropic API egress decision change (Phase 3 v2 진입 시)

## §5. Acceptance Criteria for Phase 1+ Realization (TODO)

| AC | 검증 |
|---|---|
| AC-14.1 | 과거 답변 검색·재참조 PASS |
| AC-14.2 | 사용자 질문 패턴 학습 → 빈도 높은 답변 미리 준비 |
| AC-14.3 | 답변 끝 *다음 무기 제시* 박스 (Phase 0 inline form already implemented in Step 12 v3 §9) |
| AC-14.4 | 사용자 피드백 추적 → 답변 깊이 적응 |

## §6. Honest Limitation

Phase 0 child 시스템은 **longitudinal partnership 본격 미구현**. Step 12 v3 §9 inline `next-weapon hint`는 *제스처적* 구현 (per-session memory 한정, cross-session memory 0). V-1 longitudinal "QA 업무 *중*" full coverage = Phase 1+ R-Phase1-A 활성 후 6개월 운영 시 측정 가능.

## §7. Verification Results

| Gate | Result |
|---|---|
| V-1 hook trio defined | ✅ §1 3 hooks |
| V-2 background enforcement guardrail | ✅ §2 H-3 (a)(b)(c)(d) |
| V-3 Phase 0 vs 1+ activation matrix | ✅ §3 |
| V-4 R-Phase1-A trigger | ✅ §4 |

## §8. Status

✅ Step 16 **PASS** (spec-only Phase 0). Phase 1+ activation pending (per Step 8 v3 + Step 11 child workflow.md "Phase 1+ Watch" carry-forward).

[Generated]: orchestrator, session 8a05e9ca8737, 2026-05-07
[Next]: Step 17 — Failover Matrix 5-Scenario (Q-3·4·5 + L-4 통합)
