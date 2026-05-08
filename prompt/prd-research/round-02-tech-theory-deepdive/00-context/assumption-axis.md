---
type: context
context-kind: assumption-axis
round: round-02
axis-name: tech-theory
created: 2026-04-27
purpose: 본 라운드 채택 가정 축의 선정 근거·버린 후보·1차와의 의존성 명시
local-execution-conflict: false
---

# Round 02 — Assumption Axis

## 채택된 가정 축 (라운드 공통)

**`로컬 실행 가정 하의 5축 동시 sub-Branch 분기 심층조사`**

5축:
1. **Platform Capability** — Claude Code 내장 기능의 활용 깊이
2. **Configuration** — CLAUDE.md·Subagent·Skills·Hooks 설정 아키텍처
3. **Orchestration** — 멀티에이전트 워크플로우 조율
4. **Integration** — 외부 도구·라이브러리·MCP 연동
5. **Theory Foundation** — 에이전틱·RAG·자동화 이론 기반

각 축 내부에서 teammate가 **양 극단의 sub-Branch를 동시 책임**:
- Platform: Branch 1.1 Maximum Utilization vs 1.2 Limitation-Aware
- Configuration: Branch 2.1 Minimal vs 2.2 Precision
- Orchestration: Branch 3.1 Lightweight vs 3.2 Advanced
- Integration: Branch 4.1 Minimal vs 4.2 Active
- Theory: Branch 5.1 Modern Agentic vs 5.2 Established Automation

## 선정 근거

1. **1차 라운드의 한계 보완**: 1차는 "Branch A(API) vs Branch B(완전 로컬)" 단일 축에서 4개 페르소나 관점 비교. 기술·이론 깊이가 부족 → "기술 구성을 어떻게 설계할 것인가"의 구체적 선택지 미확보.
2. **사용자 새 ABSOLUTE ANCHOR ②** 가 1차 Q-β(로컬 실행의 정의)를 사실상 닫음 — Branch B 가정을 강제. 본 라운드는 그 가정 위에서 진행.
3. **5축이 직교**: Platform·Configuration·Orchestration·Integration·Theory가 서로 다른 결정 차원. 통합 시 충돌 식별이 의미 있음.
4. **`Technology_Development_DeepDive_PRD_Teammate_Executable.md`의 5 Teammate 구성**과 정확히 일치 — 프레임워크 호환성.

## 버려진(미채택) 후보 축

본 라운드는 `Technology_Development_DeepDive_PRD_Teammate_Executable.md` 원본의 PHASE 1만 실행. 다음은 본 라운드에서 의도적으로 미실행:

| 후보 | 미실행 이유 | 후속 라운드 후보? |
|---|---|---|
| PHASE 2 — 기술 토론 (Branch 2.A 플랫폼 극대화 / 2.B 안정성 / 2.C 속도 / 2.D 유지보수) | 토론은 선택지가 모두 식별된 후의 단계. 본 라운드는 선택지 식별 자체에 집중 | round-03 후보 |
| PHASE 3 — 시나리오 (Experimental / Pragmatic / Established 3가지 구현 경로) | 시나리오는 토론 후. 사용자 결정 변수가 닫히지 않은 상태에서 시나리오 작성은 시기상조 | round-04 후보 |
| PHASE 4 — 통합 (종합 보고서 + 기술 구성 레퍼런스) | 본 라운드 산출물에 한정 — `synthesis/` 단계에서 1차+2차 통합 시 흡수 | synthesis 단계 |
| Coding Implementation DeepDive 축 | 다른 framework 파일 (`Coding_Implementation_DeepDive_PRD_Teammate_Executable.md`) — 별도 라운드 | round-N 후보 |
| External Integration DeepDive 축 | 다른 framework 파일 (`External_Integration_DeepDive_PRD_Teammate_Executable.md`) — 별도 라운드 | round-N 후보 |
| 사용자 페르소나·도메인 명확화 축 (의료기기 vs 제약 vs 식품 vs 화학) | 본 조사는 기술·이론 축에 한정. 사용자 답변 필요 | 별도 사용자 입력 라운드 |
| 사용자 컴퓨팅 자원·기존 자산 인벤토리 | 기술 결정에 필수이나 사용자 답변 영역 | 별도 사용자 입력 라운드 |

## 1차 라운드와의 의존성

- **상속**: 1차 가정 축 중 Branch B(완전 로컬) 채택을 본 라운드의 전제로 진입.
- **해소**: 1차 Q-β(로컬 실행 정의)는 사용자 새 anchor ②로 사실상 닫힘 → "데이터 외부 전송 ZERO + 로컬 도구 우선"이 본 라운드의 작업 가정.
- **미해소**: 1차 Q-α(제1 핵심 목적 placeholder)는 일부 본 라운드 새 시스템 정의("QA 참모 — 인용·페이지캡처·하이퍼링크")로 채워졌으나, 도메인 (의료기기/제약/식품/화학) 미상.
- **충돌**: 1차 일부 raw가 Branch A(API) 권고를 포함한 부분은 본 라운드와 부분 충돌. `cross-cutting/conflicts-with-round-01.md`에 박제.

## 본 라운드 축이 다음 라운드에 미치는 영향

- **round-03 트리거 후보**: PHASE 2 토론 (4가지 가치관)을 본 라운드 5 teammate 결과 위에 적용 → 우선순위 결정.
- **round-04 트리거 후보**: PHASE 3 시나리오 (Experimental/Pragmatic/Established) — 토론 결과 위에서 구현 경로 분기.
- **사용자 입력 라운드 트리거**: `open-questions-for-user.md`의 결정 변수가 닫히기 전에는 PRD.md 본문 작성 진입 금지 (절대 기준 ③).

## 절대 기준 ② 영향

본 라운드는 사용자 anchor가 강제한 로컬 실행 전제를 모든 teammate에게 공유했고, 5 teammate 모두 ❌LOCAL-BLOCKED 후보를 명시 식별 후 권고에서 배제. 그러나 라운드 raw에는 식별 목적으로 명시 보존 → frontmatter `local-execution-conflict: true` 박제 (raw 본문에 클라우드 도구 이름이 등장하는 것 자체).

## 절대 기준 ③ 영향

본 라운드 산출물은 "조사 결과 저장 파일"만. 종합·결론·PRD 본문은 별도 승인 후 `synthesis/`에서 작성. 본 라운드 README의 "라운드 결과의 핵심"도 색인 수준으로만 작성.
