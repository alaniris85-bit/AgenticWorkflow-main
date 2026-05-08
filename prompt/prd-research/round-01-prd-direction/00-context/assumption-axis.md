---
type: context
context-kind: assumption-axis
round: round-01
created: 2026-04-26
purpose: 본 라운드에서 채택한 가정 축의 정의·근거·기각 후보
---

# Round 01 — Assumption Axis

## 채택된 축

**`API-LLM 의존 (Branch A) vs 완전 오프라인 로컬 LLM (Branch B)`**

## 정의

### Branch A — API-LLM 의존 (Claude API + 로컬 오케스트레이션)
- LLM 추론은 외부 API(Anthropic Claude API)에서 수행
- 오케스트레이션·Hooks·검증·SOT·audit log는 사용자 로컬 컴퓨터에서 실행
- Claude Code CLI 그대로 사용 가능
- 본 프로젝트의 기존 자산(14 검증 스크립트, 3 sub-agent, 11 Hooks, workflow-generator skill) 100% 재사용 가능
- **절대 기준 ② 잠재 위반**: API 호출 시 입력 텍스트가 Anthropic 서버 경유 → "원격 실행 전제" 해석 가능

### Branch B — 완전 오프라인 로컬 LLM (Ollama/llama.cpp/MLX/vLLM)
- LLM 추론까지 사용자 하드웨어(GPU/Apple Silicon)에서 수행
- Claude Code 자체 사용 불가 → 오케스트레이터 교체 필요 (LangGraph + Ollama 등)
- 본 프로젝트 기존 자산 0% 직접 재사용, 패턴만 재구현
- 70B 클래스 모델: Llama 3.3 70B, Qwen 2.5 72B, DeepSeek-R1 등
- 데이터 외부 전송 ZERO → 절대 기준 ② 완전 충족

## 선정 근거

이 축이 다른 어떤 축보다 PRD 전체 골격을 더 강하게 결정하기 때문:

1. **데이터 민감도가 도메인 특성**: 백신/바이오 QA는 GMP·CMC 영업비밀, 미공개 임상 데이터, 환자 PHI를 다룸. 데이터 처리 위치가 1차 결정 변수.
2. **절대 기준 ②의 정의 모호**: "로컬 컴퓨터에서만 작동"이 LLM 추론까지 포함인지 미확정 → 본 축이 그 모호성을 전면 가시화.
3. **규제 환경 직접 영향**: EU GMP Annex 22(2025-07 초안), FDA 2026-04 Purolea Warning Letter, 식약처 디지털 GMP 가이드라인이 모두 데이터 처리·model governance를 핵심으로 다룸.
4. **다른 축들이 이 축의 하위 변수**: "단독 완결 vs 외부 도구 연동"·"최소 vs 최대 자동화" 모두 본 축이 결정되면 종속적으로 정해짐.

## 기각된 후보 축

`prompt/prd_teammate_executable.md`가 제시한 4개 후보 중 1개만 채택:

| 후보 | 기각 이유 | 후속 라운드 후보? |
|---|---|---|
| Claude Code 단독 완결 vs 외부 도구 연동 | 채택 축에 부분 포함 (Branch B는 외부 오케스트레이터 필요) | 부분 흡수, 별도 불요 |
| 단일 사용자 전용 vs 팀 공유 가능 구조 | 시스템 정의가 "1인 로컬"로 자기 한정. 팀 확장은 범위 외 | round-N에서 P4 CRO 페르소나 다룰 때 재검토 |
| 단일 프로젝트 집중 vs 멀티 프로젝트 동시 관리 | 1인 컨설턴트 다수 클라이언트 = 멀티 프로젝트 → 채택 축 하위 변수로 흡수 | 별도 불요 |
| 최소 자동화 vs 최대 자동화 | Annex 22가 자동화 깊이 상한을 외부에서 강제 → 본 시스템이 선택 가능한 변수 아님 | 별도 불요 |

## 4 Teammate 강제 적용

본 라운드 4 teammate 모두 동일 축으로 Branch A·B 양쪽 분석.
- T1 Workflow Architect: 워크플로우 구조·Hooks·sub-agent·SOT 단일 파일
- T2 Scenario Explorer: R&D QA·Pilot·GMP QA·RA CMC 4영역 시나리오
- T3 Operator Analyst: P1-P4 페르소나 마찰
- T4 Sustainability Strategist: 토큰비용·하드웨어 TCO·deprecation·규제 시행

이 강제 적용으로 결론 비교 가능성 확보 — 각 teammate가 다른 축을 채택했다면 결론 통합 불가.

## 의존성

- **사용자 결정 변수 Q-β** (로컬 실행의 정의)가 닫히면 본 축은 자동 해소될 수 있음
- **Q-γ** (하드웨어)도 Branch B 가능성을 결정
- 두 변수가 닫히기 전에는 본 축의 권고 적용 보류

## 한계 (3층위 점검 발견)

본 축은 다음을 다루지 못함:
- **Hybrid (Branch C)** — 비민감 메타작업은 A, 민감 데이터는 B로 라우팅. T1·T2가 권고하나 본 축은 이항 대립으로 한정 → 후속 라운드에서 별도 축으로 다룰 필요.
- **Liability axis** — 법적 책임 분배는 본 축과 직교. 별도 라운드 필요.
- **사용자 비즈니스 모델** — 1인 본인용 vs 클라이언트 납품 vs 인하우스 도구 — Q-α 답에 따라 달라짐.
