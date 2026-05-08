---
type: context
context-kind: assumption-axis
round: round-03
axis-name: coding-implementation
created: 2026-04-27
purpose: 본 라운드 채택 가정 축의 선정 근거·버린 후보·1·2차와의 의존성 명시
local-execution-conflict: false
---

# Round 03 — Assumption Axis

## 채택된 가정 축 (라운드 공통)

**`QA 참모 시스템 구현을 위한 코딩 축 5영역 + 도메인 임계 2영역 + 역방향 1영역의 8 teammate 동시 분기 — 1·2차 결정(Branch B + anchor ② + 5축 기술·이론) 위에 진입`**

8 영역:
1. **Workflow + Orchestration** — workflow.md 구조 + 에이전트 오케스트레이션 (framework Branch 1+2 결합)
2. **Local RAG** — 규제 PDF 인입·임베딩·검색 (framework 외 — 도메인 임계)
3. **Citation & Page-Capture** — 페이지 PNG·하이라이트·하이퍼링크·verbatim (framework 외 — 도메인 임계)
4. **Skills/Hooks/Commands** — Claude Code 컴포넌트 설계 (framework Branch 3)
5. **Verification & Quality** — 인용 정확성·환각 가드 (framework Branch 4)
6. **State & Recovery** — SOT·아카이브·복구 (framework Branch 5)
7. **Web Research Integration** — 산업 트렌드 통합 (framework 외 — 도메인 임계)
8. **Adversarial Coverage-Gap Audit** — 역방향 점검 (framework PHASE 4 역할 별도 teammate화)

각 teammate는 자기 영역 내부에서 **양 극단 sub-Branch를 동시 책임** (framework 패턴 준수 — 단 도메인 추가 분기 4개는 양극단이 아닌 단일 영역 깊이 조사):
- T1 — Branch 1.1 Declarative + 1.2 Procedural + 2.1 Centralized + 2.2 Distributed (4 Branch 결합)
- T2 — Local RAG 단일 영역 깊이 (framework 외)
- T3 — Citation 단일 영역 깊이 (framework 외)
- T4 — Branch 3.1 General-Purpose + 3.2 Workflow-Specific
- T5 — Branch 4.1 Strict + 4.2 Selective
- T6 — Branch 5.1 File-Based + 5.2 State Machine
- T7 — Web Research 단일 영역 깊이 (framework 외)
- T8 — Adversarial 단일 역방향 깊이 (framework PHASE 4 내장)

## 선정 근거

1. **2차 라운드의 한계 보완**: 2차는 기술·이론 축의 *선택지 식별*에 집중. *코드 수준 구현 패턴*은 부족 → "어떻게 코드로 묶을 것인가"의 구체적 패턴 미확보.
2. **사용자 anchor ② 유지**: 2차의 "데이터 외부 전송 ZERO" 강도를 본 라운드도 그대로 적용. 모든 선택지에 LOCAL 3-tier 태깅 의무.
3. **도메인 임계성**: framework 원본 5 teammate 만으로는 QA 참모 시스템의 핵심 차별점(*페이지 정확 인용 + 하이퍼링크 + 산업 트렌드*)을 깊이 조사할 수 없음. RAG/Citation/Web을 별도 teammate로 분리 — 이 분기 없이는 PRD가 "구현 패턴은 있으나 도메인 답이 없는" 상태가 됨.
4. **역방향 점검 강도**: framework 원본은 PHASE 4 통합에서 역방향 점검을 내포하나, 1·2차 자기 점검 3층위 패턴과 정합성 유지 위해 별도 teammate화. anchor ①(품질) 강화.

## 버려진(미채택) 후보 축

본 라운드는 `Coding_Implementation_DeepDive_PRD_Teammate_Executable.md` 원본의 PHASE 1만 실행. framework 원본의 5×2=10 sub-Branch 구성 그대로는 미실행. 다음은 본 라운드에서 의도적으로 미실행:

| 후보 | 미실행 이유 | 후속 라운드 후보? |
|---|---|---|
| Framework 원본 그대로 5 teammate × Branch X.1+X.2 (10 sub-Branch 분리 실행) | 도메인 임계 분기(RAG/Citation/Web) 부재로 인한 PRD 답변 불가 위험. 8 teammate 변형으로 도메인 깊이 우선 | round-N에서 framework 원본 그대로 재실행 가능 |
| PHASE 2 — 코딩 토론 (Branch 2.A 표현력 / 2.B 안정성 / 2.C 속도 / 2.D 유지보수) | 토론은 선택지 식별 후 단계. 본 라운드는 식별에 집중 | round-04 후보 |
| PHASE 3 — 구현 시나리오 (Full-Defensive / Balanced / Rapid-Prototype) | 토론 후 단계 | round-05 후보 |
| PHASE 4 — 통합 (종합 보고서 + 구현 패턴 레퍼런스) | `synthesis/` 단계에서 1·2·3차 통합 시 흡수 | synthesis 단계 |
| 사용자 페르소나·도메인 명확화 (의료기기/제약/식품/화학/백신/바이오) | 본 조사는 코딩 축에 한정. 사용자 답변 영역 | 별도 사용자 입력 라운드 |
| 사용자 컴퓨팅 자원·기존 자산 인벤토리 | 코딩 결정에 영향이나 사용자 답변 영역 | 별도 사용자 입력 라운드 |
| 프로덕트 출시·운영 계획 | PRD 본문 영역 | PRD 단계 |

## 1·2차 라운드와의 의존성

- **상속 (1차)**: Branch B(완전 오프라인) 가정을 본 라운드 전제로 진입.
- **상속 (2차)**: anchor ②(데이터 외부 전송 ZERO) + 5축 기술·이론 결정(Platform/Configuration/Orchestration/Integration/Theory) 위에 *코드 수준 구현 패턴* 추가.
- **해소 (1차 Q-β)**: 2차에서 닫힌 상태 그대로 유지.
- **해소 (1차 Q-α 부분)**: "QA 참모 시스템 — 인용·페이지캡처·하이퍼링크" + 본 라운드에서 *"규제 해석·업계 트렌드·방향성 답변"* 추가 명시. 단 도메인 미상.
- **충돌 (1차 일부 raw)**: Branch A(API) 권고 잔재는 2차와 마찬가지로 본 라운드와 부분 충돌. `cross-cutting/conflicts-with-round-01-and-02.md`에 박제.
- **충돌 (2차 도구 평가와의 갱신)**: 2차에서 식별된 도구 평가(60+개)에 본 라운드는 *코드 수준 통합 패턴*을 추가. 도구 자체는 2차 결과 그대로 채택.

## 본 라운드 축이 다음 라운드에 미치는 영향

- **round-04 트리거 후보**: PHASE 2 코딩 토론 (4 가치관)을 본 라운드 8 teammate 결과 위에 적용. 또는 framework 원본 5×2 재실행으로 8 teammate 변형 검증.
- **round-05 트리거 후보**: PHASE 3 시나리오 (Full-Defensive/Balanced/Rapid-Prototype).
- **사용자 입력 라운드 트리거**: open-questions 신규 6개 + 1·2차 이월 미해소 → 닫히기 전 PRD 본문 작성 진입 금지 (절대 기준 ③).
- **External Integration DeepDive 트리거 후보**: `External_Integration_DeepDive_PRD_Teammate_Executable.md` framework 별도 라운드.

## 충돌·중복 점검

- **2차 채택 축 (5축 기술·이론) ⟷ 3차 채택 축 (8영역 코딩)**: **계층 관계** — 3차가 2차 결정 위에 *코드 수준* 깊이 추가. 영역 명시적 구분: 2차 = "어떤 기술/이론?", 3차 = "어떤 코드 패턴으로?".
- **경계 중복 가능성**: 2차 T2 Configuration Architect (CLAUDE.md·Subagent·Skills·Hook 매핑) ⟷ 3차 T4 Skills/Hooks/Commands Developer. 차이: 2차는 *어떤 컴포넌트가 필요한가*, 3차는 *그 컴포넌트를 QA 도메인에 어떻게 코드로 구현하는가*. `conflicts-with-round-01-and-02.md` 참조.
- **2차 T4 Integration Specialist (60+ 도구 ✅/⚠️/❌) ⟷ 3차 T2 Local RAG / T3 Citation**: 차이: 2차는 *도구 평가 매트릭스*, 3차는 *그 도구를 어떤 코드 스택으로 결합할 것인가*. 충돌 없음 — 3차가 2차의 도구 선택을 그대로 채택하고 통합 패턴만 추가.
- **신규 식별 (3차에서 추가)**: ① Anthropic API egress of confidential question text(2차 T1 부분 언급 → 3차 T8 Top-priority 갭) ② 시점 산술(effective_date·supersedes·as-of date) ③ 권위 위계(statute > reg > guidance > FAQ) ④ "I don't know" 추상 계약 ⑤ Golden eval set ⑥ 부트스트랩(Apple Silicon vs Intel) ⑦ verifier 루프 비용 거버넌스 — 모두 1·2차에서 미언급 또는 부분 언급. `conflicts-with-round-01-and-02.md` N-01~N-07에 박제.
