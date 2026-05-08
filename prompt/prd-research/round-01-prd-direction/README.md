---
type: index
round: round-01
slug: prd-direction
purpose: 1차 라운드 — PRD.md 제작 방향 결정용 사전 심층조사
created: 2026-04-26
status: completed
framework: prompt/prd_teammate_executable.md (PHASE 1 only)
local-execution-conflict: true
local-execution-note: "4 teammate 모두 Branch A(Claude API) 분석·일부 권고 포함. 절대 기준 ② 사용자 결정 대기."
---

# Round 01 — PRD 제작 방향 결정용 심층조사

## 라운드 정의

- **목적**: PRD.md 본문을 작성하기 **전**에 골격·관점·우선순위를 결정하기 위한 4관점 심층조사.
- **산출물**: PRD.md 자체 아님. PRD를 쓰기 위한 입력 자료.
- **프레임워크**: `prompt/prd_teammate_executable.md`의 PHASE 1(독립 조사)만 실행. PHASE 2(토론)·PHASE 3(수렴)은 미실행.
- **가정 축**: `API-LLM 의존(A) vs 완전 오프라인 로컬 LLM(B)` — 4 teammate 공통.

## 4 Teammate 구성

| ID | Role | 핵심 질문 | Raw | Distilled |
|---|---|---|---|---|
| 1 | Workflow Architect | "어떤 구조가 견고한가" | [원문](raw/teammate-1-workflow-architect.md) | [요약](distilled/teammate-1-summary.md) |
| 2 | Scenario Explorer | "어떤 시나리오를 커버하나" | [원문](raw/teammate-2-scenario-explorer.md) | [요약](distilled/teammate-2-summary.md) |
| 3 | Operator Analyst | "사용자가 실제 쓸 수 있나" | [원문](raw/teammate-3-operator-analyst.md) | [요약](distilled/teammate-3-summary.md) |
| 4 | Sustainability Strategist | "6/12/24개월 후 살아남나" | [원문](raw/teammate-4-sustainability-strategist.md) | [요약](distilled/teammate-4-summary.md) |

## 컨텍스트 (00-context/)

- [original-prompt.md](00-context/original-prompt.md) — 사용자 원본 지시 + 시스템 헤더
- [assumption-axis.md](00-context/assumption-axis.md) — 채택 가정 축의 선정 근거
- [teammate-config.md](00-context/teammate-config.md) — 4 teammate에게 준 자기소개·임무 원문
- [open-questions-for-user.md](00-context/open-questions-for-user.md) — Q-α~ζ 6개 (사용자 결정 대기)

## 횡단 분석 (cross-cutting/)

- [self-validation-3layer.md](cross-cutting/self-validation-3layer.md) — 1·2·3층위 자기 점검
- [parking-lot.md](cross-cutting/parking-lot.md) — 4 teammate 파킹로트 통합 (총 22개 항목)
- [inter-teammate-questions.md](cross-cutting/inter-teammate-questions.md) — teammate 간 미해결 질문 12개

## 라운드 결과의 핵심 (요약 금지·인덱싱만)

- 4 teammate 가정 축 동일 채택 → 결론 비교 가능
- Branch A vs B 권고 충돌 발생 (T1·T4 vs T2 vs T3)
- 사용자 결정 대기 변수 6개 (Q-α~ζ)
- 후속 조사 트리거 후보 6개 (3층위 점검 G3·G4·G6·G9·G10·G14)
- 본 프로젝트 기존 자산 재사용 가능성 4개 검증 스크립트 발견

> ⚠️ **이 README는 색인이지 종합이 아니다**. 종합은 `synthesis/` 단계에서 별도 작성.

## 절대 기준 ② 충돌 박제

본 라운드 4개 raw 파일과 4개 distilled 파일 **모두** Branch A(외부 API) 권고·분석을 포함.
사용자가 절대 기준 ②(로컬 실행)를 "데이터 외부 전송 ZERO"로 정의하면 본 라운드 권고의 상당 부분 폐기 필요.
사용자 결정 변수 **Q-β** 가 닫히기 전에는 권고 적용 보류.

## 다음 단계 (사용자 승인 대기)

1. Q-α~ζ 6개 답변 → synthesis 진행 가능
2. 또는 후속 라운드(round-02 등) 트리거 — 어느 DeepDive를 실행할지 결정
3. 또는 PHASE 2(토론) 추가 실행 — 본 라운드 충돌 해소 시도
