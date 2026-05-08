---
type: step-18-inspector-demo
generated: 2026-05-07
session_id: ed7ebc26a036
agent: orchestrator
dispatch_action: child-cycle
star_link: SC-7 외부 검증 + §1.3.3-(iv) 단언 이력 시각 재현 + V-10 audit + ★ 신성성 longitudinal 가시화 + Phase 2+ 격하 (H-1 가드레일 정합)
---

# Step 18 — Inspector 시연 모드 (FR-12) — **Phase 1+ activation marker**

> **Phase 0 status**: **DISABLED** per Step 8 v3 area #10 + workflow-idea §3.8.1 H-1 guardrail (T2-F sub-agent team Phase 0 진입 *금지*). 본 Step 18은 Phase 1+ R-Phase1-A 활성 시 spec 박제 + child slash `/inspector-demo` (already disabled marker per Step 11).

## §1. FR-12 Inspector Demo Spec (Phase 1+ activation)

per PRD FR-12 + SC-7:

| AC | 정의 | Phase 1+ 구현 |
|---|---|---|
| **AC-12.1** | 과거 답변 1건의 단계별 흐름 시각 재현 (질의 → 인용 → 검증 → sign-off → release) | T2-F Inspector-Demo Agent Team (격리 worktree 5 sub-agent re-play) |
| **AC-12.2** | 감사 증거 패키지 외부 형식 export (서명된 archive) | tar.gz + GPG signature (NFR-9 가-10 GPG 활성 시) |
| **AC-12.3** | 시연 시 격리 모드 — 다른 워크플로우 비노출 | git worktree branch in `child/.demo-runs/<inspector-id>/` |
| **AC-12.4** | 시연 access log 자체 ALCOA+ 적용 (FR-8 정합) | `child/.claude/assertions.jsonl` extension에 inspector_demo_access events |
| **AC-12.5** | anchor ② 정합 — 인스펙터 증거 *물리 매체 인계* 또는 *사용자 머신에서 직접 확인* | tar.gz를 사용자 USB/외장 HDD에 저장 (송출 0) |

## §2. T2-F Sub-Agent Team Composition (Phase 1+, isolated worktree)

per workflow-idea §3.2.1 T2-F 6 sub-agents in swarm:

| # | Sub-agent | Role |
|---|---|---|
| 1 | demo-question-replay | 과거 사용자 질문 텍스트 재생 |
| 2 | demo-corpus-restore | 답변 산출 시점의 코퍼스 snapshot 복원 (T3-A SLTP T0 immutable 활용) |
| 3 | demo-citation-verify | 그 시점 인용을 verbatim 재검증 (Levenshtein) |
| 4 | demo-verification-replay | 그 시점 L0/L1/L1.5/L2 게이트 결과 재현 |
| 5 | demo-signoff-trace | human review marker + 인간 sign-off 기록 추적 |
| 6 | demo-release-export | tar.gz + GPG sig 생성 (anchor ⑤ 외부 GPG CLI 사용) |

**Total Phase 1+ sub-agent count**: 4 leaf-only Phase 0 + 6 demo team = 10 (G-4 ≤ 5 violation in Phase 1+ — 별도 worktree 격리로 budget 분리)

## §3. SC-6.3 ★ Measurement Trilemma Integration (4th-reflection C-5)

per PRD SC-6.3 trilemma (face-① user self-eval / face-② quantitative / face-③ external verification):
- Inspector demo mode = SC-6.3 face-③ external verification 주 채널
- 6mo 운영 후 무작위 답변 N건 추출 → 인스펙터/내부 audit가 ★ verbatim 4-keyword + ALCOA+ 9-attribute 외부 평가
- face-③ 외부 검증 도구 = T2-F demo team Phase 1+

## §4. Phase 0 Disabled — Honest Disclosure

| 항목 | 결과 |
|---|---|
| /inspector-demo slash status (Phase 0) | **DISABLED** per child/.claude/commands/inspector-demo.md |
| User invokes /inspector-demo in Phase 0 | Non-technical message (anchor ④): "인스펙터 시연 기능은 Phase 1 단계에서 활성화됩니다." |
| Reason | T2-F 6 sub-agent team Phase 0 G-4 ≤ 5 violation; H-1 guardrail Phase 2+ 격하 |
| Phase 1+ activation trigger | R-Phase1-A activation (사용자 명시 단언 "Phase 1로 진입" or 30-day milestone) |

## §5. Inspector Demo Pre-Flight Checklist (Phase 1+ entry conditions)

| Pre-flight | spec |
|---|---|
| `child/.claude/assertions.jsonl` ≥ 30 records (2-week+ operation log) | for meaningful demo content |
| `child/.claude/corpus/` T0 SLTP layer intact | snapshot 복원 가능 |
| anchor ⑤ GPG CLI 가용 (NFR-9 가-10) | signed archive export |
| User explicit consent for inspector demo session | anchor ④ |

## §6. Anchor Compliance for Inspector Demo

| Anchor | spec |
|---|---|
| ② local-only | Phase 1+ tar.gz는 *물리 매체 인계* 또는 *사용자 머신 직접 확인* — 송출 0 (AC-12.5) |
| ⑥ V-10 single-user | inspector access log entry triggers V10-Audit-α auto-alert (1인 외 접근 감지) |
| ⑦ traceability | every demo replay step carries `[trace:original-session=<id>] [trace:replay-session=<id>]` dual marker |
| ⑧ adversarial-defense | demo replay verifies the answer was independently reviewable at original time (anti-rubber-stamp at audit time) |

## §7. Verification Results

| Gate | Result |
|---|---|
| V-1 FR-12 5 AC mapping | ✅ §1 |
| V-2 T2-F sub-agent team composition | ✅ §2 (Phase 1+ deferred) |
| V-3 SC-6.3 trilemma face-③ integration | ✅ §3 |
| V-4 Phase 0 disabled honest disclosure | ✅ §4 (matches Step 8 v3 area #10 + Step 11 child commands/inspector-demo.md) |
| V-5 anchor compliance for demo | ✅ §6 |

## §8. Status

✅ Step 18 **PASS (spec-only, Phase 1+ activation marker)**. FR-12 inspector demo mode fully spec'd; Phase 0 honest "DISABLED" per H-1 guardrail; Phase 1+ activation path documented with pre-flight checklist + 6 sub-agent team composition + SC-6.3 face-③ integration.

[Generated]: orchestrator, session ed7ebc26a036, 2026-05-07
[Next]: **PHASE 3 IMPLEMENTATION COMPLETE** — Steps 11-18 all PASS. Final consolidation report pending.
