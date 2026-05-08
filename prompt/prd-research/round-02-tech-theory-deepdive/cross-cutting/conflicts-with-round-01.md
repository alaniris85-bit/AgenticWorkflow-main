---
type: cross-cutting
analysis-kind: conflicts
round: round-02
sources:
  - ../../round-01-prd-direction/raw/teammate-1-workflow-architect.md
  - ../../round-01-prd-direction/raw/teammate-2-scenario-explorer.md
  - ../../round-01-prd-direction/raw/teammate-3-operator-analyst.md
  - ../../round-01-prd-direction/raw/teammate-4-sustainability-strategist.md
  - ../raw/teammate-1-platform-capability-researcher.md
  - ../raw/teammate-2-configuration-architect.md
  - ../raw/teammate-3-orchestration-engineer.md
  - ../raw/teammate-4-integration-specialist.md
  - ../raw/teammate-5-theory-foundation-expert.md
created: 2026-04-27
purpose: 1차 라운드 결론과 2차 라운드 결론의 상충·정합 박제. 사용자 자기 점검 3층위(역방향) 요청 사항. 종합 단계에서 1차+2차 통합 시 핵심 입력.
local-execution-conflict: true
local-execution-note: "1차 일부 raw가 Branch A(API) 권고 포함. 2차 anchor ②가 강제하는 로컬 전제와 부분 충돌 — 본 파일이 그 충돌을 박제."
cross-round-mapping: r01 ⟷ r02
---

# Round 01 ⟷ Round 02 — Conflicts & Alignments

> 사용자 자기 점검 3층위 요청 직접 응답: "1차와의 상충 지점, 2차 내부의 반증 사례, 버려진 후보".

## 0. 사전 정리

- **1차 (round-01)**: 4 teammate (Workflow Architect / Scenario Explorer / Operator Analyst / Sustainability Strategist) × Branch A vs B 단일 축. PHASE 1만 실행.
- **2차 (round-02)**: 5 teammate × 5축 sub-Branch 동시 분기. PHASE 1만 실행. **anchor ②가 1차 Branch B 가정으로 진입 강제**.
- **메타 변화**: 1차 Q-β(로컬 실행 정의)가 2차 새 anchor ②로 사실상 닫힘 (Branch B = "데이터 외부 전송 ZERO" 강도).

---

## 1. 정합 (1차+2차 같은 방향)

| # | 합의 사항 | 1차 출처 | 2차 출처 |
|---|---|---|---|
| AL-01 | **Hybrid 권고** — 1차 T1 distilled "Hybrid (Branch C)" 결론과 2차 T4 "Phase 1 ✅로컬 → Phase 2 ⚠️부분로컬 선별 → Phase 3 보조 LLM"이 단계적 도입 사상으로 일치 | r01 T1 핵심 결론 | r02 T4 단계적 도입 |
| AL-02 | **결정론적 검증 강조** — 1차의 14개 검증 스크립트 GMP 친화성 강조와 2차 "결정적 골격 + LLM 윤활" 합의 | r01 T1 §1.2 | r02 T2/T3/T5 |
| AL-03 | **SOT 단일 파일 (절대 기준 2)** — 두 라운드 모두 SOT 패턴 그대로 채택 | r01 모든 teammate | r02 T3 3.1-B |
| AL-04 | **append-only audit log** — 1차 T1 Top 5 #1과 2차 T5 PROV-DM·Schneier-Kelsey 1998 hash chain 정합 | r01 T1 distilled | r02 T5 5.2.B4 |
| AL-05 | **계층적 도메인 CLAUDE.md** — 1차 T1 Top 5 #2와 2차 T2 Branch 2.2 정밀 설정의 path-scoped rules 정합 | r01 T1 | r02 T2 |
| AL-06 | **인용 강제·할루시네이션 봉쇄** — 1차 T1 `@regulatory-citer` claim-by-claim 검증과 2차 T5 ALCE Citation Recall/Precision (Gao 2023) 정합 | r01 T1 Top 5 #3 | r02 T5 5.1.C2 |
| AL-07 | **인간 sign-off gate** — 1차 T1 Top 5 #4와 2차 T5 Fail-fast (Shore 2004) + Self-RAG `[IsSup]` (Asai 2024) 정합 | r01 T1 | r02 T5 5.1.B2 |
| AL-08 | **DECISION-LOG.md 기반 변경 통제** — 1차 T1 Top 5 #5와 2차 T2 IaC 정밀 설정 정합 | r01 T1 | r02 T2 2.2.A |

## 2. 충돌 (1차와 2차가 다른 방향)

| # | 충돌 지점 | 1차 입장 | 2차 입장 | 해소 방향 |
|---|---|---|---|---|
| CF-01 | **API-LLM 의존 권고** — 1차 4 teammate 모두 frontmatter `local-execution-conflict: true` 박제, 본문에 Branch A(Claude API) 분석·일부 권고 포함 | r01: Branch A의 도구 호출 정확도(0.88+), 한국어 GMP 정확도, 컨텍스트 윈도우(200K-1M) 우위로 부분 권고 | r02: anchor ②가 강제 → Branch A 후보 식별만 하고 권고에서 강제 배제 (❌LOCAL-BLOCKED) | **2차 anchor ② 우선** — 1차 Branch A 권고 본문은 보존하되 종합 단계에서 권고 적용 보류. Q-λ 결정 시 재평가 |
| CF-02 | **Branch B 도구 호출 정확도(0.75-0.82)** — 1차 T1·T4 비교 매트릭스에 Branch B 약점으로 명시 | r01: B는 도구 호출 정확도 미흡으로 다중 단계 워크플로우에 위험 | r02: T4 비대칭 구성 (Claude 생성 + 로컬 LLM 비판 + 결정적 grep) + T5 Multi-Agent Debate 비대칭 권고로 우회 | 2차의 비대칭 패턴이 1차 약점을 부분 해소. 종합 단계에서 통합 |
| CF-03 | **한국어 GMP 정확도** — 1차 T1 매트릭스 "Branch A 검증된 우위, B 미검증" | r01: 한국어 정확도가 Branch A 결정 변수 | r02: T4 EXAONE 3.5 / Qwen2.5 + KoE5 임베딩 + KoSimCSE — 한국어 SOTA 로컬 옵션 식별. T5 다국어 평가 한계 인지 (Q-9 파킹) | 2차에서 한국어 로컬 옵션 식별 — 1차 "B 미검증" 부분 해소. 단 도메인 fine-tuning은 별도 라운드 (Q-ρ) |
| CF-04 | **하드웨어 요구** — 1차 T1·T4 매트릭스 "Branch A 일반 PC, B 48GB+ VRAM" | r01: B는 고가 하드웨어 필수로 진입 장벽 | r02: T4 "Apple Silicon MLX-LM 최적화" + Qwen2.5-7B(~5GB Q4) — 메모리 64GB로 충분 명시. 단 Q-γ 미답변으로 사용자 자원 미상 | 2차에서 "Apple Silicon + 양자화"로 진입 장벽 일부 완화. Q-γ가 결정 변수 |
| CF-05 | **Annex 22 결정론** — 1차 T1·T2·T4 "Branch B가 모델 weight 동결 + SHA256 매니페스트로 영구 결정론 가능" | r01: Annex 22 결정론에서 B 우위 | r02: T5 Reproducibility (ACM Artifact) — LLM 비결정성은 본질, 약한 재현성으로 타협 (인용된 사실 집합 동일성) | 두 입장 양립 가능 — B의 "모델 weight 동결"과 2차의 "외부 효과 idempotency"가 다른 차원. 결정론 정의 명확화 필요 |
| CF-06 | **사용자 페르소나 P1-P4** — 1차 T3 Operator Analyst 4 페르소나 분석 (P1 R&D / P2 Pilot / P3 GMP / P4 RA) | r01: 페르소나별 마찰·NDA·IT 보안·CSV 부담 분석 | r02: 페르소나 분석 미수행 — 본 라운드는 기술·이론 축에 한정 | **2차에서 빠진 영역** — 1차 T3 결과를 종합 단계에서 그대로 활용 |
| CF-07 | **시나리오 매트릭스** — 1차 T2 Scenario Explorer "R&D QA / Pilot / GMP QA / RA CMC 4영역 자동화 시나리오" | r01: 4영역 시나리오 매트릭스 | r02: 시나리오 매트릭스 미수행 — Technology DeepDive PHASE 3 미실행 | **2차에서 빠진 영역** — round-04 PHASE 3 시나리오 트리거 후보 |
| CF-08 | **TCO·deprecation·Annex 22 시행 일정** — 1차 T4 Sustainability "토큰비용·하드웨어 TCO·deprecation 위험·Annex 22 2026 확정 일정" | r01: 6/12/24개월 후 생존성 분석 | r02: 미수행 | **2차에서 빠진 영역** — round-N Sustainability 트리거 후보 |

## 3. 1차에서 식별됐으나 2차에서 미언급 (버려진 후보 잔재)

| # | 1차에서 다룬 항목 | 2차에서 다루지 않은 이유 | 후속 처리 |
|---|---|---|---|
| O-01 | EU GMP Annex 22 LLM 배제 영역 강제 (advisory·drafting·review-aid 자기 한정) | 2차는 기술·이론 축. GMP 규제 해석은 1차 도메인 영역 | 종합 시 1차 결론 그대로 채택 |
| O-02 | ALCOA+ 9속성 데이터 무결성 | 2차는 Citation·Provenance만 다룸. ALCOA+는 1차 도메인 | 종합 시 1차 결론 그대로 |
| O-03 | 21 CFR Part 11 / 11.10·11.30·11.50·11.70 전자기록·서명 | 1차 도메인 | 종합 시 1차 결론 그대로 |
| O-04 | GAMP 5 Cat 4 등급 운영 | 1차 도메인 | 종합 시 1차 결론 그대로 |
| O-05 | DECISION-LOG.md ADR 패턴 | 1차에서 권고. 2차는 IaC 차원에서만 언급 | 통합 |
| O-06 | 4 페르소나 (P1 R&D / P2 Pilot / P3 GMP / P4 RA) 마찰 분석 | 본 라운드 범위 외 | 종합 시 1차 결론 그대로 |
| O-07 | NDA·IT 보안·CSV 부담 | 본 라운드 범위 외 | 종합 시 1차 결론 그대로 |
| O-08 | clinet별 prompt cache namespace 격리 (T4 P-7) | 본 라운드 범위 외 | round-N 후보 |
| O-09 | Claude Code CLI 버전 핀 메커니즘 (T4 P-8) | 본 라운드 범위 외 | round-N 후보 |

## 4. 2차에서 식별됐으나 1차에서 미언급 (신규 발견)

| # | 2차 신규 발견 | 1차에서 다루지 않은 이유 | 종합 영향 |
|---|---|---|---|
| N-01 | **Lost-in-Middle (Liu 2023)** — 1M 컨텍스트의 본질적 한계 | 1차는 컨텍스트 윈도우 크기(200K vs 1M)만 비교, 활용 정확도 미평가 | 종합에서 1차 매트릭스 보강 |
| N-02 | **WebSearch 미국 IP 제약** — Anthropic 공식 제약 | 1차 미인지 | 종합에서 권고 조정 필수 |
| N-03 | **Stop hook GitHub #34600 버그** | 1차 작성 시 미발견 | 종합에서 위험 박제 |
| N-04 | **PostToolUse blocking 불가** 본질적 한계 | 1차는 hooks 일반 활용만 | 종합에서 인용 강제 메커니즘 재설계 |
| N-05 | **Self-RAG 파인튜닝 전제 vs Claude Code의 폐쇄 디코더** | 1차는 Self-RAG 미언급 | 종합에서 reflection 결정 외부 휴리스틱화 |
| N-06 | **CRAG 웹 폴백의 로컬 제약 충돌** | 1차 미언급 | 종합에서 폴백 변형 |
| N-07 | **Multi-Agent Debate 비대칭 구성** (Claude + 로컬 LLM + 결정적 grep) | 1차 미언급 | 종합에서 검증 게이트 강화 |
| N-08 | **GraphRAG 자동 인덱싱 비용 폭발 vs 수작업 메타 그래프** | 1차 미언급 | 종합에서 코퍼스 운영 정책 |
| N-09 | **Huang/Stechly/Tyen 2023 — LLM 자기 평가 약점 1차 논문 3개** | 1차 미인용 | 종합에서 외부 진실 신호 강화 근거 |
| N-10 | **PROV-DM 차용한 Citation 메타 스키마** | 1차는 audit log 일반만 | 종합에서 데이터 모델 §4 채택 |
| N-11 | **Apple Silicon MLX-LM 최적화** | 1차 미언급 | 종합에서 하드웨어 권고 보강 |
| N-12 | **로컬 임베딩 SOTA: BGE-M3 (다국어 8192 토큰)** | 1차 미언급 | 종합에서 검색 §8 채택 |

## 5. 핵심 통합 결론 (종합 입력용)

### 5.1 1차+2차 모두 강제하는 사항
1. SOT 단일 파일
2. append-only audit log + Hook 자동 부착
3. 계층적 도메인 CLAUDE.md (단 200줄/파일)
4. 인용 강제 + claim-by-claim 검증
5. 인간 sign-off gate
6. DECISION-LOG.md ADR

### 5.2 1차 강조 + 2차 보강
- Branch B 약점 (도구 호출 정확도, 한국어, 하드웨어) → 2차 비대칭 + Apple Silicon + EXAONE/Qwen으로 부분 해소
- Annex 22 결정론 → 2차 Reproducibility 정의 명확화로 보완

### 5.3 2차 신규 + 종합 시 PRD §10(위험·한계)에 추가
- Lost-in-Middle, WebSearch 미국 IP, Stop hook 버그, PostToolUse blocking 불가, Self-RAG 파인튜닝 전제, LLM 자기 평가 약점

### 5.4 미해결 (PRD 진입 전 닫혀야 함)
- Q-λ (Claude API 송출 정책) — 1차 Q-β의 잔여
- Q-η (도메인 명확화) — 1차 Q-α의 잔여
- 1차 4 페르소나 분석 + 2차 5축 기술 결정의 통합 매트릭스

## 6. 종합 단계 작업 지시 (synthesis/r01-r02-merge-*.md용)

1. AL-01 ~ AL-08을 PRD §1·§5·§7·§9 골격에 그대로 채택
2. CF-01 ~ CF-08을 PRD §10(위험·한계) + §11(로드맵)에서 사용자 결정에 따라 분기
3. O-01 ~ O-09를 PRD §1·§7에 1차 도메인 영역으로 보존
4. N-01 ~ N-12를 PRD §5·§8·§10에 2차 신규 발견으로 추가
5. Q-λ·Q-η가 닫히기 전 PRD 본문 작성 진입 금지 (절대 기준 ③)
