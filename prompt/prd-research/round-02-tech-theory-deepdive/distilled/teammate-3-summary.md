---
type: distilled
round: round-02
teammate-id: 3
teammate-role: orchestration-engineer
source-raw: ../raw/teammate-3-orchestration-engineer.md
distillation-method: "원문의 결론·핵심 표·Top-N·파킹로트만 추출. 새로운 종합·해석 없음."
distilled-by: claude-opus-4-7
created: 2026-04-27
axis-name: tech-theory
local-execution-conflict: true
local-execution-note: "1M 컨텍스트는 Anthropic 서버 추론. CRAG web search fallback ❌LOCAL 변형 필요. fact-checker web 접근 시 ⚠️."
local-execution-tag-counts:
  ok: 9
  partial: 4
  blocked: 0
---

# Teammate 3 — Orchestration Engineer (Distilled)

> ⚠️ **요약 한정**: 원문은 [raw/teammate-3-orchestration-engineer.md](../raw/teammate-3-orchestration-engineer.md).

## 핵심 결론

**단순 인용 질의는 직렬, 다중 규제 비교/시계열/트렌드는 병렬+ReAct+L0/L1/L1.5/L2.** 워크플로우 첫 단계에 **질문 분류기** 필수 (simple/comparative/temporal/trend 4종 라우팅). 모든 답변에 **결정론적 게이트 L0 강제**, 외부 노출 답변에 **fact-checker subagent + adversarial review** 강제.

## 13개 패턴 핵심 (원문 §3.1, §3.2)

### Branch 3.1 — Lightweight (단순 직렬)
| 패턴 | 핵심 | 한계 |
|------|------|------|
| 3.1-A 단일 세션 직렬 | 디버깅·재현성·예측 가능성 | 다중 규제 비교/시계열/트렌드에서 무너짐 |
| 3.1-B 파일 기반 SOT | AgenticWorkflow 절대 기준 2 정합 | 단일 쓰기 = 정보 병목 가능 |
| 3.1-C 수동 재시도 + Hook 로깅 | 비결정성 표면화 | 1인 인지 부담, RB1-RB3 안전장치 포기 |
| 3.1-D 1M 컨텍스트 예산 | 다중 규제 1회 추론 가능 | 200K 초과 premium 단가, MRCR 78.3% |
| 3.1-E 임계점 | 단순 인용 질의에 적합 | 비교/시계열/트렌드/모호 질문에 무너짐 |

### Branch 3.2 — Advanced (병렬·ReAct·게이트)
| 패턴 | 핵심 | 한계·반증 |
|------|------|----------|
| 3.2-A 멀티 subagent 병렬 (10) | 시간 단축, verbose isolation | race condition, cascading degradation |
| 3.2-B ReAct loop | 동적 라우팅 | 무한 루프 (RB1-RB3 차단), trajectory drift |
| 3.2-C Self-RAG / CRAG | 인용 정확도 직접 향상 (Bio +14.9%) | Self-RAG 파인튜닝 전제, CRAG web fallback ❌LOCAL |
| 3.2-D L0/L1/L1.5/L2 4계층 게이트 | AgenticWorkflow 패턴 직접 재사용 | L1·L1.5는 LLM 자기 평가, L2 web 접근 ⚠️ |
| 3.2-E 자동 재시도 RB1-RB3 + Abductive Diagnosis | 컨텍스트 복구 자동화 | 동일 가설 3회 연속 금지 |
| 3.2-F Canary + 자기 점수 (pACS) | 비용 절감 + 품질 가시성 | 5% long-tail이 critical일 위험 |
| 3.2-G 비결정성·디버깅·재현성 | 외부 SOT + 결정 게이트 + 재시도 카운터 결합 | 50%+ 실패가 agent-to-agent 통신 |

## L0/L1/L1.5/L2 게이트 매핑 (원문 §3.2-D)

- **L0 (결정론적)**: 인용 파일 존재 + 페이지 PNG sha256 + 하이퍼링크 well-formed
- **L1 (의미론)**: 답변 각 주장이 인용 페이지 본문에 존재 (LLM 자기 검증)
- **L1.5 (pACS)**: F(Factual) / C(Citation) / L(Link) 3차원 min(), RED(<50) 차단
- **L2 (Adversarial)**: @fact-checker (claim-by-claim, isolation worktree) + @reviewer

## Branch 3.1 vs 3.2 충돌 5건 (원문)

| # | 충돌 | 결정 기준 |
|---|------|---------|
| 1 | 비결정성 처리 철학 | SLA 압박이 있으면 3.2, 정확성 최우선이면 3.1 |
| 2 | Subagent 깊이 | 후보 ≤ 3이면 3.1, ≥ 5면 3.2 |
| 3 | 검증 게이트 깊이 | 외부 노출 답변 = 4계층 강제, 본인용 = L0+L1만 |
| 4 | Fallback 정책 | 코퍼스 자주 갱신이면 3.1, 정적이면 3.2 |
| 5 | ReAct 루프 깊이 | 질문 명확 = 3.1, 모호 = 3.2 |

## 두 관점 합의 6건

1. SOT 단일 파일 (절대 기준 2)
2. 결정론적 검증 게이트 L0는 모든 답변에 강제
3. 부모 세션이 인용 합성·검증 최종 판단자
4. Adversarial Review (@fact-checker) — 외부 노출 답변에
5. ULW Mode 활성 권장 (RB1-RB3 3회로 확장)
6. 절대 기준 1 (품질) — 토큰·시간 무시

## 파킹 로트 7건

1. 로컬 실행 불변 정확한 정의 (a 데이터만 vs b 추론까지)
2. CRAG evaluator (T5-large 0.77B) 한국어 fine-tuning
3. fact-checker web 접근 정책 (코퍼스 외 검증)
4. 답변 캐싱 — semantic cache 73% 비용 절감 vs stale
5. 시계열·트렌드 분기 워크플로우 (메타 분류기)
6. MRCR 78.3% / 90% 정확도 한도와 100% 요구의 모순
7. QA 참모 skill `qa-staff-officer` 자식 시스템 생성 (DNA 유전)
