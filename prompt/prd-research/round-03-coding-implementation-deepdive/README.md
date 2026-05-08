---
type: index
round: round-03
slug: coding-implementation-deepdive
axis-name: coding-implementation
purpose: 3차 라운드 — 코딩·구현 기술 축 심층조사 (8 teammate 변형 — framework 5×2 대비 도메인 추가 분기 + 역방향 점검 분기)
created: 2026-04-27
status: completed
framework: prompt/Coding_Implementation_DeepDive_PRD_Teammate_Executable.md (PHASE 1 only — PHASE 2-3-4 미실행). framework 원본은 5 teammate × Branch X.1+X.2 = 10 sub-Branch 구성을 명시하나, 본 라운드는 도메인 임계성을 이유로 8 teammate 변형으로 실행됨. 상세: cross-cutting/framework-deviation.md
parent-assumption-from-rounds: "round-01 Branch B(완전 오프라인) 가정 + round-02 anchor ② 강제(데이터 외부 전송 ZERO) + round-02 식별된 5축 기술·이론 결정 위에 진입"
local-execution-conflict: true
local-execution-note: "8 teammate 모두 ❌LOCAL-BLOCKED 또는 ⚠️LOCAL-PARTIAL 후보를 식별. 권고에서는 강제 배제하되 식별 목적 명시 — anchor ② 박제 의무로 frontmatter true."
local-execution-tag-counts:
  ok: 60+
  partial: 22+
  blocked: 11+
---

# Round 03 — 코딩·구현 기술 축 심층조사

## 라운드 정의

- **목적**: PRD.md 본문 작성 **전**, 1차(PRD 방향)·2차(기술·이론) 산출 위에 **코딩·구현 기술 축 깊이**를 추가 확보. QA 참모 시스템을 *코드 수준에서 어떻게 구현하는가*에 답하기 위한 입력 자료.
- **산출물**: PRD.md 자체 아님. 코딩·구현 결정을 위한 입력 자료.
- **프레임워크**: `prompt/Coding_Implementation_DeepDive_PRD_Teammate_Executable.md`의 PHASE 1만 실행. PHASE 2(토론)·PHASE 3(시나리오)·PHASE 4(통합) 미실행.
- **가정 축**: 라운드 전체 — "QA 참모 시스템(인용·페이지캡처·하이퍼링크) 구현을 위한 코딩 축 5영역 + 도메인 임계 2영역 + 역방향 1영역의 8 teammate 동시 분기".
- **1·2차와의 관계**: 1차의 Branch B(완전 로컬) + 2차의 anchor ②(데이터 외부 전송 ZERO) + 2차의 5축 기술·이론 결정을 전제로 진입. 본 라운드는 그 전제 위에 *코드 수준 구현 패턴*을 추가.

## 8 Teammate 구성 (framework 5×2 대비 변형)

| ID | Role | Framework Branch 매핑 | 핵심 질문 | Raw | Distilled |
|---|---|---|---|---|---|
| 1 | Workflow + Orchestration Architect | Branch 1.1+1.2+2.1+2.2 (4개 Branch 결합) | "선언적 vs 절차적 workflow.md + 중앙 vs 분산 오케스트레이션 — QA 인용 도메인 적용" | [원문](raw/teammate-1-workflow-orchestration-architect.md) | [요약](distilled/teammate-1-summary.md) |
| 2 | Local RAG Specialist | **NEW (도메인 임계 — framework 외)** | "규제 PDF의 로컬 인입·임베딩·검색·리랭킹 — 페이지 정확 인용을 위한 인덱스 설계" | [원문](raw/teammate-2-local-rag-specialist.md) | [요약](distilled/teammate-2-summary.md) |
| 3 | Citation & Page-Capture Specialist | **NEW (도메인 임계 — framework 외)** | "페이지 PNG 캡처 + 하이라이트 + Mac 하이퍼링크 + verbatim 검증" | [원문](raw/teammate-3-citation-page-capture-specialist.md) | [요약](distilled/teammate-3-summary.md) |
| 4 | Skills/Hooks/Commands Developer | Branch 3.1+3.2 | "범용 vs 특화 스킬·훅·커맨드 — QA 도메인에 적용. 기존 하네스 재사용 감사" | [원문](raw/teammate-4-skills-hooks-commands-developer.md) | [요약](distilled/teammate-4-summary.md) |
| 5 | Verification & Quality Coder | Branch 4.1+4.2 | "엄격 vs 선택 검증 — 인용 정확성·환각 가드. 기존 4계층 게이트 매핑" | [원문](raw/teammate-5-verification-quality-coder.md) | [요약](distilled/teammate-5-summary.md) |
| 6 | State & Recovery Coder | Branch 5.1+5.2 | "파일 기반 vs 상태 머신 — QA 대화 상태·코퍼스·증거·아카이브·트렌드 5면" | [원문](raw/teammate-6-state-recovery-coder.md) | [요약](distilled/teammate-6-summary.md) |
| 7 | Web Research Integrator | **NEW (도메인 임계 — framework 외)** | "산업 트렌드 — WebFetch/WebSearch + Playwright + RSS + Wayback 적층, 사실 vs 트렌드 구분" | [원문](raw/teammate-7-web-research-integrator.md) | [요약](distilled/teammate-7-summary.md) |
| 8 | Adversarial Coverage-Gap Auditor | **NEW (역방향 점검 — framework PHASE 4 내장 역할 별도 teammate화)** | "다른 7명이 다루지 않은 영역 — 컴플라이언스·예산·관측성·부트스트랩 등 20개 갭" | [원문](raw/teammate-8-adversarial-coverage-auditor.md) | [요약](distilled/teammate-8-summary.md) |

## 컨텍스트 (00-context/)

- [original-prompt.md](00-context/original-prompt.md) — 사용자 원본 지시 (조사 트리거 + 저장 트리거 + 자기 점검 + 출력 형식)
- [assumption-axis.md](00-context/assumption-axis.md) — 채택 축 + 버린 후보 + 1·2차와의 의존성
- [teammate-config.md](00-context/teammate-config.md) — 8 teammate 자기소개·임무 원문 (Agent prompt 그대로)
- [open-questions-for-user.md](00-context/open-questions-for-user.md) — 사용자 결정 대기 (이월 + 신규)

## 횡단 분석 (cross-cutting/)

- [self-validation-3layer.md](cross-cutting/self-validation-3layer.md) — 1·2·3층위 자기 점검
- [parking-lot.md](cross-cutting/parking-lot.md) — 8 teammate 파킹로트 통합
- [inter-teammate-questions.md](cross-cutting/inter-teammate-questions.md) — teammate 간 합의·충돌·미해결
- [conflicts-with-round-01-and-02.md](cross-cutting/conflicts-with-round-01-and-02.md) — 1·2차 결론과의 정합·충돌
- [framework-deviation.md](cross-cutting/framework-deviation.md) — framework 5×2 → 8 teammate 변형 사유·영향 박제

## 라운드 결과의 핵심 (요약 금지·인덱싱만)

- 8 teammate 모두 LOCAL 3-tier 태그 부여 (✅LOCAL-OK / ⚠️LOCAL-PARTIAL / ❌LOCAL-BLOCKED)
- 도메인 임계 분기 3개(RAG/Citation/Web) — 페이지 정확 인용 요구 충족을 위한 구현 스택 명세
- 역방향 점검 분기 1개(Adversarial Auditor) — 20개 갭 식별, Top 5 위험 추출
- 1·2차와의 정합·충돌 박제 (`conflicts-with-round-01-and-02.md`)
- framework 변형 사유·영향 박제 (`framework-deviation.md`)

> ⚠️ **이 README는 색인이지 종합이 아니다**. 종합은 `synthesis/` 단계에서 `r01-r03-merge-*.md`로 별도 작성.

## 절대 기준 ② 박제

8 teammate 권고에서 ❌LOCAL-BLOCKED 후보 도구는 강제 배제했으나, **본 라운드 raw에는 식별 목적으로 명시 포함**. 종합 단계에서 grep으로 자동 탐지 가능하도록 frontmatter `local-execution-conflict: true` 박제.

배제 목록(매력적이지만 ❌): Adobe PDF Extract API · Pinecone Cloud · Weaviate Cloud · OpenAI Embeddings · Voyage Embeddings · Cohere Embed · Perplexity API · Tavily · Exa · LinkedIn Scraper · 클라우드 OCR(Naver Clova/Google Vision/AWS Textract — round-02 식별 그대로 적용).

## 다음 단계 (사용자 승인 대기)

1. 1·2차 이월 사용자 결정 변수 + 본 라운드 신규 6개 변수 답변 → synthesis 진행 가능
2. 또는 round-04 트리거 — Coding Implementation framework PHASE 2(토론) 또는 External Integration DeepDive 또는 사용자 입력 라운드
3. PRD.md 본문 작성은 사용자 명시 승인 시까지 금지 (절대 기준 ③)
