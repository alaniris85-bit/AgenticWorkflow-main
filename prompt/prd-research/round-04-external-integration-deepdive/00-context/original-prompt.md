---
type: context
context-kind: original-prompt
round: round-04
created: 2026-04-28
purpose: 사용자 4차 원본 지시 박제 (변형·요약 금지)
---

# 사용자 4차 원본 지시 (verbatim)

```
[ABSOLUTE ANCHOR]
① 품질 절대우선 — 조사의 깊이·폭·정확도가 절대 기준.
   외부 연동 축은 "공식 문서 근거 + 실제 연동 방법 + 제약·한계"까지 제시해야 품질로 인정.
   속도/토큰/편의는 이유가 될 수 없다.

② 로컬 실행 불변 — 이 시스템은 사용자의 로컬 컴퓨터에서만 작동한다.
   외부 연동 선택지는 모두 [LOCAL-OK / LOCAL-PARTIAL / LOCAL-BLOCKED] 태그 필수.

   ★ 추가 고정 제약 (OpenAI·Gemini 연동 전용):
     사용자는 이미 OpenAI·Gemini "구독 계정"을 보유하고 있다.
     따라서 OpenAI·Gemini를 사용해야 할 경우 절대 API 연결방식을 쓰지 않는다.
     반드시 "Claude Code CLI가 사용자의 OpenAI·Gemini 구독 계정을 CLI 안에서 연결·호출"
     하는 방식으로 기술·코드가 설계되어야 한다.
     이 제약을 흔드는 선택지가 나타나면 즉시 BLOCKED 태그 후 보고하라.

③ 승인 후 산출 — 이번 턴에서 PRD.md·종합 문서 작성 금지.
   출력물은 "외부 연동 축의 PRD 방향 조언"뿐이다.
   대안은 배제 근거와 함께 BLOCKED로 표기.
4. 사용자는 코드를 전혀 모른다. 선택지는 "무엇·왜·포기할 것"을 함께 제시.

[작업 대상]
만들 시스템: [백신/바이오 QA AI 컨설팅 Agent. R&D QA, Pilot, GMP QA, RA CMC를 모두 포함]을
사용자의 로컬 컴퓨터에서 자동으로 구현하는 AI agentic workflow automation system.

[★ 제1 핵심 목적 — 절대 목표]
QA 업무 중 상사,유관부서의 질문을 충분히 이해하고 답할 수 있도록 정확한 인용
(원문 페이지 캡쳐 + 하이퍼링크 포함)이 붙은 규제 해석, 업계 트렌드, 방향성 답변을 받는 개인 참모 시스템.

이번 턴의 초점: 외부 연동 기술, 관련 공식 문서, 구체적 구현 방법.
이번 턴의 최종 산출물: "외부 연동 축의 PRD.md 제작 방향 조언".

[작업 지시]
1. /prompt/External_Integration_DeepDive_PRD_Teammate_Executable.md 를 먼저 읽고,
   그 안의 teammate 구성·실행 지침을 그대로 따른다.
2. 지침대로 agent-team(teammate)을 구성해 외부 연동 축을 심층조사한다.

[조사 품질 검증 — 출력 전 자기 점검]
1층위 (사실 확인): 외부 연동 축 범위와 일치하는가. 공식 문서 근거가 있는가.
2층위 (구조 분석): PRD 연동 섹션 구성 시 어느 지점이 먼저 무너지는가.
                   (예: 인증 모델 미검토, rate limit 누락, OpenAI/Gemini 방식 오설정)
3층위 (역방향 점검): 이 조사가 "다루지 않은" 연동 축은 무엇인가. 없는 것을 찾는 점검.

[출력 형식 — 이 턴의 출력물]
A. teammate 구성·실행 요약.
B. 연동 대상별 (공식 문서 / 인증 / 호출 / 한계 / LOCAL-* / CLI-구독 준수 여부) 발견.
C. PRD.md 제작 방향 조언 — 연동 축이 PRD에 어떻게 반영돼야 하는가.
```

# 후속 (저장 단계) 사용자 지시 (verbatim)

```
[ABSOLUTE ANCHOR]
① 품질 절대우선 — 저장 구조의 명확성·재사용성·추적 가능성이 절대 기준.
   기존 확장 규칙을 임의 수정하지 말고 그대로 준수한다.

② 로컬 실행 불변 — 저장되는 4차 조사 결과(외부 연동 축) 안의 모든 선택지에
   LOCAL-OK/PARTIAL/BLOCKED 태그 + 근거가 있어야 한다.

③ 승인 후 최종 산출 — 이번 턴에서 허용된 산출물은 "4차 조사 결과 저장 파일"뿐이다.
   PRD.md·종합 문서·결론은 작성 금지.
   확장 규칙 수용이 어려운 케이스가 있으면 임의 변경 금지, 먼저 보고하라.

[저장 품질 검증]
1층위 (사실 확인): 4차 산출물이 전부 저장되었는가. 태그·출처 누락 여부.
                   OpenAI·Gemini 항목에 CLI-구독 준수 필드가 전부 채워졌는가.
2층위 (구조 분석): 1~4차 상태에서 확장 규칙이 어디부터 흔들리는가.
3층위 (역방향 점검): 종합 단계에 필요한데 이번 저장에서 빠뜨린 것은 무엇인가.

[출력 형식]
A. 저장 후 /prompt/prd-research/ 전체 트리.
B. 이번 턴 생성·변경 파일과 역할.
C. 규칙 적용 결과 — 수용 / 경계 / 수정 제안.
```

# 핵심 참조

- Framework: `/prompt/External_Integration_DeepDive_PRD_Teammate_Executable.md`
  - 원본 5 Teammate × Branch X.1+X.2 = 10 sub-Branch (PHASE 1) + 4 토론 (PHASE 2) + 3 시나리오 (PHASE 3) + 1 통합 (PHASE 4)
  - 본 라운드는 PHASE 1만 + 8 teammate 변형 (사유는 `cross-cutting/framework-deviation.md` 박제)

- 도메인 고정 제약 (4차 신규 추가): OpenAI/Gemini = 구독 CLI 경로만. API 키 = 즉시 BLOCKED 태그 + 보고.

- 누적 라운드: round-01(PRD 방향) + round-02(기술·이론 5축) + round-03(코딩·구현 8영역) → round-04(외부 연동 8축)
