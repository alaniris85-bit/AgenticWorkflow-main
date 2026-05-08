---
type: context
context-kind: assumption-axis
round: round-04
created: 2026-04-28
parent-rounds: [round-01, round-02, round-03]
new-anchor-introduced: subscription-cli-only-for-openai-gemini
---

# round-04 — 채택 가정 축

## 채택된 가정 축

**`외부 시스템·도구·서비스 연동 — LLM 구독 CLI 2축 (도메인 고정 제약) + MCP 생태계 1축 + 로컬 CLI 1축 + 공공 데이터 소스 1축 + 데이터 흐름 1축 + 신뢰성·폴백 1축 + 사각지대 점검 1축 = 8 teammate 동시 분기`**

### 8 분기 영역

| # | 영역 | framework 매핑 | 도메인 임계 사유 |
|---|---|---|---|
| 1 | MCP 생태계 + 커스텀 MCP 후보 | Branch 1.1 (Rich) + 1.2 (Minimal) **결합** | — |
| 2 | 로컬 CLI 도구 (PDF·OCR·browser·watch·data) | Branch 2.1 (Heavy) + 2.2 (Light) **결합** | — |
| 3 | **OpenAI 구독 CLI** | Branch 3 분기 **NEW (도메인 고정 제약)** | 사용자 anchor: API 키 금지 → 별도 teammate 필수 |
| 4 | **Gemini 구독 CLI** | Branch 3 분기 **NEW (도메인 고정 제약)** | 동일 |
| 5 | 공공 데이터 소스 (FDA/EMA/MFDS/ICH/PIC-S/PubMed/Wayback) | Branch 3 외 추가 **NEW (도메인 임계)** | 페이지 정확 인용은 시스템 #1 목적 — 별도 |
| 6 | 데이터 흐름 (real-time vs batch + SOT + evidence chain) | Branch 4.1 (Real-Time) + 4.2 (Batch) **결합** | — |
| 7 | 신뢰성·폴백 (fail-fast vs graceful) | Branch 5.1 (Fail-Fast) + 5.2 (Graceful) **결합** | — |
| 8 | 사각지대 적대적 점검 | framework PHASE 4 별도 teammate화 **NEW** | round-03 동일 패턴 — anchor ① 품질 강화 |

## 선정 근거

- **3차 한계 보완**: 3차는 *코드 수준 구현*, 4차는 *외부 시스템과의 경계면*. 직교 축.
- **사용자 anchor 신규**: OpenAI/Gemini 구독 CLI 경로 강제 — 4차 turn의 새 고정 제약.
- **도메인 임계성 (3개 NEW 분기)**:
  - OpenAI 구독 CLI / Gemini 구독 CLI: framework 원본은 단일 "API & Service Connector" — 사용자 고정 제약은 일반 분기로 흡수 불가
  - Public Data Source: framework 원본은 일반 외부 API/SaaS — 규제 인용 deep-link은 별도 깊이 필요
- **역방향 점검 강도**: anchor ① (품질) — 별도 teammate화 (round-03 동일)

## framework

`/prompt/External_Integration_DeepDive_PRD_Teammate_Executable.md`의 PHASE 1만 실행. PHASE 2(토론)·3(시나리오)·4(통합) 미실행 (1·2·3차 동일 패턴).

framework 원본 5×2=10 sub-Branch 구조는 **부분 채택** — 결합 4 + NEW 4. 변형 사유·매핑·영향은 `cross-cutting/framework-deviation.md` 박제.

## 버려진(미채택) 후보 축

| 후보 | 미실행 이유 | 후속 라운드 후보? |
|---|---|---|
| Framework 원본 그대로 5 teammate × Branch X.1+X.2 (10 sub-Branch 분리) | 도메인 고정 제약(OpenAI/Gemini 구독 CLI)이 일반 Branch 3 안에 들어가지 않음 | round-N에서 framework 원본 재실행 가능 |
| PHASE 2 — 외부 연동 토론 (Branch 2.A 기능 극대화 / 2.B 안정성 / 2.C 단순성 / 2.D 자립성) | 토론은 선택지 식별 후 단계 | round-05 후보 |
| PHASE 3 — 시나리오 (Full Integration / Selective / Self-Contained) | 토론 후 단계 | round-05/06 후보 |
| PHASE 4 — 통합 (종합 보고서 + 연동 구성 레퍼런스) | `synthesis/` 단계에서 흡수 | synthesis 단계 |
| 사용자 페르소나·도메인 명확화 | 본 조사는 외부 연동 축 한정 | 별도 사용자 입력 라운드 |
| 로컬 LLM 폴백 (Q-σ 미승인 시) | 본 4차의 OpenAI/Gemini 구독 경로가 anchor — 폴백은 별도 | round-N 후보 |
| Sustainability (TCO·Annex 22 일정) | 본 라운드 범위 외 | round-N 후보 |

## 의존성

- **상속 (1차)**: Branch B(완전 오프라인) 가정 전제 진입
- **상속 (2차)**: anchor ②(데이터 외부 전송 ZERO) + 5축 기술·이론 결정
- **상속 (3차)**: 8영역 코딩·구현 패턴 위에 외부 경계면 패턴 추가
- **신규 anchor (4차)**: OpenAI/Gemini 구독 CLI 경로 강제 — `subscription-cli-only-for-openai-gemini`
- **해소**: 이전 라운드 닫힌 항목 (Q-β anchor ②) 그대로 유지
- **미해소**: 1·2·3차 누적 미해결 (Q-α 도메인 / Q-γ 하드웨어 / Q-δ Annex 22 시점 / Q-ε CSV 방향 / Q-ζ 페르소나 / Q-η~ρ 11건 / Q-σ~ψ 6건)
- **신규 미해결 (4차)**: Q-ω-A~J 8건 (`open-questions-for-user.md` 참조)

## 본 라운드 축이 다음 라운드에 미치는 영향

- **round-05 trigger 후보**: PHASE 2 외부 연동 토론 (4 가치관) — 본 8 teammate 결과 위
- **round-05 대안 trigger**: PHASE 3 시나리오 (Full / Selective / Self-Contained)
- **round-05 대안 trigger**: 사용자 입력 라운드 (Q-ω 8건 + 이월 일괄 답변) — **닫히기 전 PRD 본문 작성 진입 금지**
- **round-05 대안 trigger**: framework 원본 5×2 재실행 (8 변형 검증)
- **round-05 대안 trigger**: 누적 종합 (`synthesis/r01-r04-merge.md`) 시도

## 충돌·중복 점검

- 3차 채택 축 (8영역 코딩) ⟷ 4차 채택 축 (8축 외부 연동): **직교 관계** — 3차는 *내부 코드 패턴*, 4차는 *외부 경계면 패턴*. 중복 없음.
- 경계 중복 1: 3차 T2 Local RAG ⟷ 4차 T2 Local Tool (PDF/OCR). 차이: 3차 = *RAG 파이프라인 코드*, 4차 = *macOS CLI 도구·버전·Gatekeeper·TCC*. 보완.
- 경계 중복 2: 3차 T3 Citation & Page-Capture ⟷ 4차 T2 (Skim deep-link) + 4차 T1 (custom regulatory-pdf-citation MCP). 차이: 3차 = *PyMuPDF·NFC 검증 코드*, 4차 = *Skim URL scheme·MCP 서버 인터페이스*. 보완.
- 경계 중복 3: 3차 T6 State & Recovery ⟷ 4차 T6 Data Flow. 차이: 3차 = *5 상태 면 정의*, 4차 = *real-time/batch 분류 + APFS atomic write 코드 + evidence chain SQLite DDL*. 보완.
- 경계 중복 4: 3차 T7 Web Research ⟷ 4차 T5 Public Data Source. 차이: 3차 = *4-Tier 적층 패턴*, 4차 = *29개 소스별 endpoint·auth·rate-limit·deep-link·license 매트릭스*. 보완.
- 경계 중복 5: 3차 T8 Adversarial ⟷ 4차 T8 Adversarial. 차이: 3차 = *코딩 갭 20개*, 4차 = *외부 연동 갭 20개*. 영역 다름.
- 신규 anchor (4차의 OpenAI/Gemini 구독 CLI 강제): 1·2·3차 어디에도 명시적 박제 없음 → 본 라운드가 도입.
