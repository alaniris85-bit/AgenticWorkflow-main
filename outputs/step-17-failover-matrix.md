---
type: step-17-failover-matrix
generated: 2026-05-07
session_id: 643dc4206f47
agent: orchestrator
dispatch_action: child-cycle
star_link: R-9 (f)·(g) + R-10 + FR-9 AC-9.4 자율 자가복구 + V-1·V-9 연속성 + FR-11 가이드라인 갱신 시 deep-link 자동 마이그레이션 (L-4)
---

# Step 17 — 운영 실패 복구 Failover Matrix 5-Scenario (Q-3·4·5 + L-4 통합)

> **Phase 0 status per Step 8 v3 area #16**: **listed-only**, implementation defer to Phase 1+ R-Phase1-A activation. 본 Step 17은 5-시나리오 spec 박제 + 자식 운영 시 발현 트리거 명시.

## §1. 5-Scenario Failover Matrix

| # | 시나리오 | Trigger | Phase 0 응답 | Phase 1+ 응답 | 출처 |
|---|---|---|---|---|---|
| **F-1** | Anthropic API outage (R-9 (f)) | NFR-3 timeout >5min | 비기술 안내 ("Anthropic 서비스 일시 장애 — N분 후 재시도") | Phase 3 local LLM 폴백 + outage marker | PRD R-9 (f) + Step 8 v3 area #16 |
| **F-2** | Subscription lapse (R-9 (g)) | Claude/Codex/Gemini CLI 인증 실패 | Claude-only 유지 (anchor ⑤ Phase 0 정합) | 3-way → 1-model 폴백 + `single-model unverified` 마킹 + 재검증 큐 자동 등록 | PRD R-9 (g) + workflow-idea Q-3 |
| **F-3** | Disk full (R-10 storage) | NFR-9 가-7 watermark RED | 신규 적재 차단, 답변 산출만 유지 + 사용자 비기술 안내 | T3-A SLTP 4-tier 강등 (T2 손실 압축, T3 정리) + R-10 (e) 외부 storage 옵션 사용자 제시 | PRD R-10 + workflow-idea Q-4·Q-7 |
| **F-4** | Corpus PDF deprecation (L-4 deep-link migration) | 정기 link health check FAIL | `unsupported` 마킹 또는 abstain + 사용자 알림 | 자동 path migration + 동결본 PNG fallback (L-1-ε) 활성 | workflow-idea §3.10.1 L-4 + R-10 (d) |
| **F-5** | Hash chain genesis corruption (Step 9 v3 reviewer A2) | assertions.jsonl line 1 corrupt/delete | abstain + 사용자 안내 ("audit log 손상 — 백업 복원 또는 새 chain 시작 결정 필요") | (Step 5 spec edit pending) genesis re-anchoring procedure | Step 9 v3 carry-forward #4 |

## §2. Q-3·4·5 통합 (workflow-idea §3.15.3·4·5)

| Q-N | Topic | Step 17 적용 |
|---|---|---|
| **Q-3** 1-model 폴백 시 J-1 산식 분기 | Single-model fallback에서 J-1 결정적 산식 partial PASS 허용 (3-way에서는 ≥2-of-3 동의 필요) | F-2 시나리오 |
| **Q-4** NAS·외장 매체 부분 unmount 중 PDF 스트리밍 atomic guard | external storage 사용 시 atomic guard | F-3 시나리오 (R-10 (e) 외부 storage 옵션) |
| **Q-5** D-2 시드 코퍼스 부분 다운로드 복구 | per-PDF retry with decorrelated jitter (N4-23) | F-4 시나리오 (corpus PDF deprecation 시 재다운로드 시도) |

## §3. FR-9 AC-9.4 Auto-Diagnosis Pattern

per PRD FR-9 AC-9.4 + workflow-idea §3.1.3 AD-1·2·3:
- **AD-1** (Phase 0 채택): decorrelated jitter retry × 3 (N4-23) → exhausted then surface
- **AD-2** (Phase 1+): Hystrix 3-state circuit breaker
- **AD-3** (탈락): 자동 재시도 0 — anchor ④ 부담 ↑ 위험

## §4. Anchor Compliance per Failover

각 F-N 시나리오는 다음 anchor 정합:
- **F-1·F-2 (외부 서비스 실패)**: anchor ⑤ Claude-only Phase 0 + Phase 1+ 3-way 보강
- **F-3 (디스크)**: anchor 8 adversarial-defense (★ 확정 훼손 영역 본문 박제 정당화) + R-10 본문 박제
- **F-4 (deep-link)**: anchor ⑦ traceability (link 단절도 *도달 가능* 시 V-7 PASS)
- **F-5 (audit)**: anchor ① quality-first (chain integrity 손상 시 abstain) + anchor 8 adversarial-defense

## §5. NFR-3 Latency Constraints during Failover

| 시나리오 | NFR-3 Phase 0 ≤5min impact |
|---|---|
| F-1 | retry × 3 (decorrelated jitter ~5+15+45s = ~65s budget) → 미달 시 abstain |
| F-2 | immediate Claude-only continuation (∼0s 추가) |
| F-3 | RED watermark는 적재만 차단 (답변 산출 즉답성 유지) |
| F-4 | link check 비동기 (background) — 답변 차단 0 |
| F-5 | audit log 검증은 적재 시점 1회 (∼1s 추가) |

## §6. Phase 0 Listed-Only — Phase 1+ Implementation Path

per Step 8 v3 area #16 honest scope downgrade:
- Phase 0 self-test: 본 spec 박제 + non-technical user notice template 박제 (`outputs/notices/<ts>-<event>.md` 패턴 — 부모 PR-2 채널 차용)
- Phase 1+ activation: F-1·F-2·F-3·F-4·F-5 각각의 executable hook 추가 (RB1-RB3 retry budget 박제와 함께 — Step 9 v3 carry-forward #5)

## §7. Verification Results

| Gate | Result |
|---|---|
| V-1 5 시나리오 spec | ✅ §1 |
| V-2 Q-3·4·5 통합 | ✅ §2 |
| V-3 FR-9 AC-9.4 매핑 | ✅ §3 |
| V-4 anchor compliance per F-N | ✅ §4 |
| V-5 NFR-3 latency analysis | ✅ §5 |
| V-6 Phase 0 listed-only honest | ✅ §6 + Step 8 v3 area #16 정합 |

## §8. Status

✅ Step 17 **PASS** (spec-only Phase 0 per Step 8 v3 area #16). 5-scenario matrix + Q-3·4·5 통합 + FR-9 AC-9.4 mapping + anchor compliance + Phase 1+ activation path 모두 박제.

[Generated]: orchestrator, session 643dc4206f47, 2026-05-07
[Next]: Step 18 — Inspector demo mode (FR-12, Phase 1+ activation)
