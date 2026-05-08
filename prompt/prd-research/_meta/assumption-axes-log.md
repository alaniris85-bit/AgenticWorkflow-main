---
type: meta-log
purpose: 라운드별 채택 가정 축을 append-only로 누적 기록
created: 2026-04-26
---

# Assumption Axes Log

라운드마다 어떤 가정 축을 채택했고, 어떤 후보를 버렸는지 누적 기록.
종합(synthesis) 단계에서 라운드 간 가정 축 충돌·중복·공백을 식별하기 위함.

**기록 원칙**:
- Append-only. 과거 항목 수정·삭제 금지.
- 채택 축뿐 아니라 **버린 축**도 기록 (3층위 점검의 "버려진 선택지" 추적).
- 축이 다음 라운드의 결정 변수가 되는 의존성도 기록.

---

## round-01: PRD 제작 방향 결정용 사전 조사 (2026-04-26)

### 채택된 가정 축
**`API-LLM 의존 (Branch A) vs 완전 오프라인 로컬 LLM (Branch B)`**

**선정 근거**:
- 백신/바이오 QA 도메인의 데이터 민감도(공정 영업비밀·미공개 임상·환자 PHI)가 결정적
- 절대 기준 ②(로컬 실행 불변식)의 정의가 모호 — "오케스트레이션만 로컬"인지 "LLM 추론까지 완전 로컬"인지
- 이 축이 다른 어떤 축보다 PRD 전체(아키텍처·페르소나·시나리오·NFR·범위 외)를 더 강하게 결정

**4 teammate 모두 동일 축 강제 채택** — 결론 비교 가능성 확보.

### 버려진(미채택) 후보 축
prd_teammate_executable.md가 제시한 4개 후보 중 1개만 채택. 나머지 3개는 본 라운드에서 버려짐.
| 후보 축 | 버린 이유 | 후속 라운드 후보? |
|---|---|---|
| Claude Code 단독 완결 vs 외부 도구 연동 전제 | 채택 축에 부분 포함됨 (Branch B는 외부 오케스트레이터 필요) | 부분 흡수, 별도 불요 |
| 단일 사용자 전용 vs 팀 공유 가능 구조 | 본 시스템 정의가 "1인 로컬"로 자기 한정. 팀 확장은 범위 외 | round-N에서 P4 CRO 페르소나 다룰 때 재검토 |
| 단일 프로젝트 집중 vs 멀티 프로젝트 동시 관리 | 1인 컨설턴트 다수 클라이언트 = 멀티 프로젝트 → 채택 축 하위 변수로 흡수 | 별도 불요 |
| 최소 자동화 vs 최대 자동화 | Annex 22가 자동화 깊이 상한을 외부에서 강제 → 본 시스템이 선택 가능한 변수 아님 | 별도 불요 |

### 본 라운드 축 채택의 의존성
- 사용자 결정 변수 **Q-β (로컬 실행의 정의)** 가 닫히면 본 축은 자동 해소될 수 있음
- 사용자 결정 변수 **Q-γ (하드웨어)** 도 Branch B 가능성을 결정

---

## round-02: 기술·이론 축 심층조사 (2026-04-27)

### 채택된 가정 축
**`로컬 실행 가정 하 5축 동시 sub-Branch 분기 심층조사`**

5축: Platform Capability / Configuration / Orchestration / Integration / Theory Foundation
각 축 내부에서 양 극단 sub-Branch 동시 책임:
- 1.1 Maximum Utilization vs 1.2 Limitation-Aware
- 2.1 Minimal Configuration vs 2.2 Precision Configuration
- 3.1 Lightweight Orchestration vs 3.2 Advanced Orchestration
- 4.1 Minimal Integration vs 4.2 Active Integration
- 5.1 Modern Agentic Theory vs 5.2 Established Automation Theory

**선정 근거**:
- 1차 한계 보완: Branch A vs B 단일 축에서 4개 페르소나 비교만 했으므로 기술·이론 깊이 부족
- 1차 Q-β(로컬 실행 정의)가 사용자 새 anchor ②로 사실상 닫힘 → Branch B 가정 위에 5축 분기 진입
- 5축이 직교: Platform/Config/Orch/Integration/Theory가 서로 다른 결정 차원
- `Technology_Development_DeepDive_PRD_Teammate_Executable.md`의 5 Teammate 구성과 정합

**framework**: PHASE 1만 실행. PHASE 2(토론)·3(시나리오)·4(통합) 미실행 (1차와 동일).

### 버려진 후보 축 (본 라운드에서 미실행)

| 후보 | 미실행 이유 | 후속 라운드 후보? |
|---|---|---|
| PHASE 2 — 4가지 가치관 토론 (Branch 2.A-D) | 선택지 식별 후의 단계 | round-03 후보 |
| PHASE 3 — Experimental/Pragmatic/Established 시나리오 | 토론 후의 단계 | round-04 후보 |
| PHASE 4 — 종합 보고서·기술 구성 레퍼런스 | `synthesis/` 단계에서 1차+2차 통합 시 흡수 | synthesis 단계 |
| Coding Implementation DeepDive | 별도 framework | round-N 후보 |
| External Integration DeepDive | 별도 framework | round-N 후보 |
| 사용자 페르소나·도메인 명확화 (의료기기/제약/식품/화학) | 사용자 답변 영역 | 별도 사용자 입력 라운드 |
| 사용자 컴퓨팅 자원·기존 자산 인벤토리 | 사용자 답변 영역 | 별도 사용자 입력 라운드 |

### 의존성

- **상속**: round-01 Branch B 채택을 본 라운드 전제로 진입
- **해소**: round-01 Q-β는 사용자 새 anchor ②로 사실상 닫힘 (데이터 외부 전송 ZERO)
- **미해소**: round-01 Q-α (제1 핵심 목적) 부분 해소 — "QA 참모 시스템" 명시되었으나 도메인(의료기기/제약/식품/화학) 미상
- **충돌**: round-01 일부 raw가 Branch A(API) 권고 포함 → 본 라운드와 부분 충돌 → `round-02-tech-theory-deepdive/cross-cutting/conflicts-with-round-01.md`에 박제

### 충돌·중복 점검

- round-01 채택 축 (API vs 로컬) ⟷ round-02 채택 축 (로컬 가정 하 5축 분기): **종속 관계**. round-02가 round-01 Branch B를 전제로 더 깊게 분기.
- 신규 식별: WebSearch 미국 IP 제약 / Stop hook GitHub #34600 버그 / PostToolUse blocking 불가 / Self-RAG 파인튜닝 전제 / Lost-in-Middle 1M 한계 / LLM 자기 평가 약점 (Huang/Stechly/Tyen 2023) — 1차에서 미언급, `conflicts-with-round-01.md` N-01~N-12에 박제.

### 본 라운드 축이 다음 라운드에 미치는 영향

- **round-03 트리거 후보**: PHASE 2 토론 (4 가치관)을 본 라운드 5 teammate 결과 위에 적용
- **round-04 트리거 후보**: PHASE 3 시나리오 (Experimental/Pragmatic/Established)
- **사용자 입력 라운드 트리거**: open-questions Q-η~ρ 11개 신규 + Q-α/γ/δ/ε/ζ 5개 이월 미해소 → 닫히기 전 PRD 본문 작성 진입 금지

---

## round-03: 코딩·구현 기술 축 심층조사 (2026-04-27)

### 채택된 가정 축
**`QA 참모 시스템 구현 — 코딩 축 5영역 + 도메인 임계 2영역 + 트렌드 통합 1영역 + 역방향 점검 1영역의 8 teammate 동시 분기`**

8 영역:
1. Workflow + Orchestration (framework Branch 1+2 결합)
2. Local RAG (NEW — 도메인 임계)
3. Citation & Page-Capture (NEW — 도메인 임계)
4. Skills/Hooks/Commands (framework Branch 3)
5. Verification & Quality (framework Branch 4)
6. State & Recovery (framework Branch 5)
7. Web Research Integration (NEW — 도메인 임계)
8. Adversarial Coverage-Gap Audit (NEW — framework PHASE 4 별도 teammate화)

**선정 근거**:
- 2차 한계 보완: 2차는 *선택지 식별*, 3차는 *코드 수준 구현 패턴* 추가
- 사용자 anchor ② 유지 (2차 강도 그대로)
- 도메인 임계성: framework 5 teammate만으로는 *페이지 정확 인용 + 산업 트렌드*의 깊이 미확보 → 3개 추가 분기
- 역방향 점검 강도: anchor ① (품질) 강화 위해 별도 teammate화

**framework**: `Coding_Implementation_DeepDive_PRD_Teammate_Executable.md`의 PHASE 1만 실행. PHASE 2/3/4 미실행 (1·2차 패턴 동일). framework 원본 5×2=10 sub-Branch 구조는 부분 채택 — `cross-cutting/framework-deviation.md` 박제.

### 버려진(미채택) 후보 축

| 후보 | 미실행 이유 | 후속 라운드 후보? |
|---|---|---|
| Framework 원본 그대로 5 teammate × Branch X.1+X.2 (10 sub-Branch 분리) | 도메인 임계 분기(RAG/Citation/Web) 부재로 PRD 답변 불가 위험 | round-N에서 framework 원본 재실행 가능 |
| PHASE 2 — 코딩 토론 (Branch 2.A 표현력 / 2.B 안정성 / 2.C 속도 / 2.D 유지보수) | 토론은 선택지 식별 후 단계 | round-04 후보 |
| PHASE 3 — 구현 시나리오 (Full-Defensive / Balanced / Rapid-Prototype) | 토론 후 단계 | round-05 후보 |
| PHASE 4 — 통합 (종합 보고서 + 구현 패턴 레퍼런스) | `synthesis/` 단계에서 흡수 | synthesis 단계 |
| 사용자 페르소나·도메인 명확화 | 본 조사는 코딩 축에 한정 | 별도 사용자 입력 라운드 |
| External Integration DeepDive | 별도 framework | round-N 후보 |

### 의존성

- **상속 (1차)**: Branch B(완전 오프라인) 가정 전제 진입
- **상속 (2차)**: anchor ②(데이터 외부 전송 ZERO) + 5축 기술·이론 결정 위에 코드 수준 패턴 추가
- **해소 (1차 Q-β)**: 2차에서 닫힌 상태 그대로 유지
- **해소 (1차 Q-α 부분)**: "QA 참모 — 인용·페이지캡처·하이퍼링크 + 규제 해석·업계 트렌드·방향성 답변" 명시. 단 도메인 미상.
- **충돌 (1차)**: Branch A(API) 권고 잔재는 r02와 동일하게 본 라운드와도 부분 충돌. `cross-cutting/conflicts-with-round-01-and-02.md` CF3-01~08 박제
- **충돌·갱신 (2차 ⟷ 3차)**: 6건 식별 (`conflicts-with-round-01-and-02.md` CF23-01~06) — 모두 양립 또는 단계 도입 해소
- **신규 (3차에서 처음)**: 17건 식별 (N3-01~17) — G1 API egress / G3 lifecycle / G4 authority / G5 abstention / G6 eval set / G7 bootstrap / G15 inbound channel / Claude Code sub-agent ceiling / NFC 정규화 / 스냅샷 트리플 / Trend≠Fact / 녹색 뱃지 금지 / verifier cost 정량 / 5 상태 면 / 머신 스왑 tar / anchor ② 의미 재확인 등

### 본 라운드 축이 다음 라운드에 미치는 영향

- **round-04 트리거 후보**: PHASE 2 코딩 토론 (4 가치관) — 본 8 teammate 결과 위에 적용
- **round-04 대안 트리거**: framework 원본 5×2 재실행 (8 teammate 변형 검증)
- **round-05 트리거 후보**: PHASE 3 시나리오 (Full-Defensive / Balanced / Rapid-Prototype)
- **round-N 트리거 후보**: External Integration DeepDive / 도메인 입력 라운드 / 로컬 LLM 폴백 라운드 (Q-σ 미승인 시) / Sustainability (TCO·Annex 22)
- **사용자 입력 라운드 트리거**: open-questions Q-σ~ψ 6개 신규 + 이월 미해소 (Q-α/γ/δ/ε/ζ/λ) — 닫히기 전 PRD 본문 작성 진입 금지

### 충돌·중복 점검

- 2차 채택 축 (5축 기술·이론) ⟷ 3차 채택 축 (8영역 코딩): **계층 관계** — 3차가 2차 결정 위에 *코드 수준* 깊이 추가
- 경계 중복: 2차 T2 Configuration Architect ⟷ 3차 T4 Skills/Hooks Developer. 차이: 2차 = *어떤 컴포넌트*, 3차 = *어떻게 코드로 구현*
- 2차 T4 Integration Specialist (60+ 도구) ⟷ 3차 T2 Local RAG / T3 Citation: 2차 = *평가 매트릭스*, 3차 = *통합 패턴*. 충돌 없음 — 3차가 2차 도구 선택 채택
- framework 매핑 부재 영역 (T2/T3/T7/T8): `cross-cutting/framework-deviation.md` 박제

---

## round-04: 외부 연동 기술 축 심층조사 (2026-04-28)

### 채택된 가정 축
**`외부 시스템·도구·서비스 연동 — LLM 구독 CLI 2축 (도메인 고정 제약) + MCP 생태계 1축 + 로컬 CLI 1축 + 공공 데이터 소스 1축 + 데이터 흐름 1축 + 신뢰성·폴백 1축 + 사각지대 점검 1축 = 8 teammate 동시 분기`**

8 영역:
1. MCP 생태계 + 커스텀 MCP 후보 (framework Branch 1.1+1.2 결합)
2. 로컬 CLI 도구 (framework Branch 2.1+2.2 결합)
3. **OpenAI 구독 CLI** (NEW — 도메인 고정 제약, framework Branch 3 분기)
4. **Gemini 구독 CLI** (NEW — 도메인 고정 제약, framework Branch 3 분기)
5. **공공 데이터 소스** (NEW — 도메인 임계: 인용 deep-link)
6. 데이터 흐름 (framework Branch 4.1+4.2 결합)
7. 신뢰성·폴백 (framework Branch 5.1+5.2 결합)
8. 사각지대 적대적 점검 (framework PHASE 4 별도 teammate화 — round-03 동일 패턴)

**선정 근거**:
- 3차 한계 보완: 3차는 *코드 수준 구현*, 4차는 *외부 시스템과의 경계면*. 직교 축
- 사용자 anchor 신규 (4차 turn): **OpenAI/Gemini는 반드시 구독 CLI OAuth 경로만. API 키 절대 BLOCKED**
- 도메인 임계성 (NEW 분기 3개):
  - OpenAI 구독 CLI / Gemini 구독 CLI: framework 원본은 단일 "API & Service Connector" — 사용자 고정 제약은 일반 분기로 흡수 불가
  - Public Data Source: 페이지 정확 인용 deep-link은 별도 깊이 필요
- 역방향 점검: anchor ① (품질) — 별도 teammate화 (round-03 동일)

**framework**: `External_Integration_DeepDive_PRD_Teammate_Executable.md`의 PHASE 1만 실행. PHASE 2(4 토론)·3(3 시나리오)·4(통합) 미실행 (1·2·3차 동일 패턴). framework 원본 5×2=10 sub-Branch 구조는 **부분 채택** — 결합 4 + NEW 4. 변형 사유·매핑·재실행 incident: `cross-cutting/framework-deviation.md`.

### 버려진(미채택) 후보 축

| 후보 | 미실행 이유 | 후속 라운드 후보? |
|---|---|---|
| Framework 원본 그대로 5 teammate × Branch X.1+X.2 (10 sub-Branch 분리) | 도메인 고정 제약(OpenAI/Gemini 구독 CLI)이 일반 Branch 3 안에 들어가지 않음 | round-N에서 framework 원본 재실행 가능 |
| PHASE 2 — 외부 연동 토론 (Branch 2.A 기능 극대화 / 2.B 안정성 / 2.C 단순성 / 2.D 자립성) | 토론은 선택지 식별 후 단계 | round-05 후보 |
| PHASE 3 — 시나리오 (Full Integration / Selective / Self-Contained) | 토론 후 단계 | round-05/06 후보 |
| PHASE 4 — 통합 (종합 보고서 + 연동 구성 레퍼런스) | `synthesis/` 단계에서 흡수 | synthesis 단계 |
| 사용자 페르소나·도메인 명확화 | 본 조사는 외부 연동 축 한정 | 별도 사용자 입력 라운드 |
| 로컬 LLM 폴백 (Q-σ 미승인 시) | 본 4차의 OpenAI/Gemini 구독 경로가 anchor — 폴백은 별도 | round-N 후보 |
| Sustainability (TCO·Annex 22 일정) | 본 라운드 범위 외 | round-N 후보 |

### 의존성

- **상속 (1차)**: Branch B(완전 오프라인) 가정 전제 진입
- **상속 (2차)**: anchor ②(데이터 외부 전송 ZERO) + 5축 기술·이론 결정
- **상속 (3차)**: 8영역 코딩·구현 패턴 위에 외부 경계면 패턴 추가
- **신규 anchor (4차)**: `subscription-cli-only-for-openai-gemini` — 사용자 4차 turn 도입
- **해소**: 이전 라운드 닫힌 항목 (Q-β anchor ②) 그대로 유지
- **미해소**: 1·2·3차 누적 미해결 (Q-α 도메인 / Q-γ 하드웨어 / Q-δ Annex 22 시점 / Q-ε CSV 방향 / Q-ζ 페르소나 / Q-η~ρ 11건 / Q-σ~ψ 6건 + Q-λ)
- **신규 미해결 (4차)**: Q-ω-A·B·C·D·E·F·G·I·J·K (B/H 결번 — 9건). `00-context/open-questions-for-user.md` 박제

### 본 라운드 축이 다음 라운드에 미치는 영향

- **round-05 trigger 후보**: PHASE 2 외부 연동 토론 (4 가치관) — 본 8 teammate 결과 위
- **round-05 대안**: PHASE 3 시나리오 (Full / Selective / Self-Contained)
- **round-05 대안**: 사용자 입력 라운드 (Q-ω 9건 + 이월 일괄 답변) — **닫히기 전 PRD 본문 작성 진입 금지**
- **round-05 대안**: framework 원본 5×2 재실행 (8 변형 검증)
- **round-05 대안**: 누적 종합 (`synthesis/r01-r04-merge.md`)

### 충돌·중복 점검

- 3차 채택 축 (8영역 코딩) ⟷ 4차 채택 축 (8축 외부 연동): **직교 관계** — 3차는 *내부 코드 패턴*, 4차는 *외부 경계면 패턴*
- 경계 중복 5건 (round-04 assumption-axis.md §충돌·중복 박제):
  - 3차 T2 Local RAG ⟷ 4차 T2 Local Tool: 보완 (RAG 코드 vs macOS 도구)
  - 3차 T3 Citation ⟷ 4차 T2/T1: 보완 (PyMuPDF 코드 vs Skim URL + MCP 인터페이스)
  - 3차 T6 State ⟷ 4차 T6 Data Flow: 보완 (5 상태 면 정의 vs real-time/batch + APFS atomic + DDL)
  - 3차 T7 Web ⟷ 4차 T5 Public Data Source: 보완 (4-Tier 적층 vs 29 소스 매트릭스)
  - 3차 T8 Adversarial ⟷ 4차 T8 Adversarial: 영역 다름 (코딩 갭 20 vs 외부 연동 갭 20)
- 신규 anchor (4차의 OpenAI/Gemini 구독 CLI 강제): 1·2·3차 어디에도 명시 박제 없음 → 본 라운드가 도입

### 운영 incident 박제

- T1 (mcp-server) / T5 (public-data-source) / T8 (adversarial) — 1차 launch 시 사용자 Anthropic Claude 계정 레이트리밋(asia/seoul 02:40 reset)으로 부분/실패 출력 → 2026-04-28 reset 후 재실행으로 정상 출력 확보
- T8은 1차 fact-checker subagent → 즉시 limit hit, 2차 general-purpose로 변경
- 상세: `cross-cutting/framework-deviation.md` §재실행-incident
- round-05+ 운영 권고: 8 teammate 동시 launch는 *분할 launch* (4+4, 5-10분 간격) 검토

---

## round-05: (예정 — 미실행)

채택될 후보:
- PHASE 2 외부 연동 토론 (4 가치관: 기능 극대화/안정성/단순성/자립성)
- PHASE 3 외부 연동 시나리오 (Full Integration / Selective / Self-Contained)
- 사용자 입력 라운드 (Q-α 도메인 + Q-ω 9건 + 이월 누적 일괄 답변)
- framework 원본 5×2 재실행 (변형 검증)
- 누적 종합 (`synthesis/r01-r04-merge-{topic}.md`)
- 메타-점검 라운드 (T8이 빠뜨린 사각지대)

→ 사용자 승인 후 결정.

---

## 향후 라운드 추가 시 기재 형식

```markdown
## round-NN: {topic} ({date})

### 채택된 가정 축
**`{axis description}`**

**선정 근거**:
- {bullet}

### 버려진 후보 축
| 후보 | 이유 | 후속 라운드 후보? |
|---|---|---|

### 의존성
- 이전 라운드 어느 결론을 전제로 하는가
- 다음 라운드 어떤 축을 트리거할 가능성

### 충돌·중복 점검
- 이전 라운드 축과의 중복 여부
- 충돌 시 해결 방향
```
