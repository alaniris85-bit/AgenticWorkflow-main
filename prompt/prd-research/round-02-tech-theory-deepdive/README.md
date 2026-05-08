---
type: index
round: round-02
slug: tech-theory-deepdive
axis-name: tech-theory
purpose: 2차 라운드 — 기술·이론 축 심층조사 (5 teammate × Branch X.1+X.2)
created: 2026-04-27
status: completed
framework: prompt/Technology_Development_DeepDive_PRD_Teammate_Executable.md (PHASE 1 only — PHASE 2-3 미실행)
parent-assumption-from-round-01: "Branch B(완전 오프라인 로컬) 가정 하에 진행. 1차 Q-β(로컬 실행 정의)에 대한 사용자의 본 라운드 새 ABSOLUTE ANCHOR ②가 사실상 답변."
local-execution-conflict: true
local-execution-note: "5 teammate 모두 ❌LOCAL-BLOCKED 후보 도구·기법을 명시 식별. 후보군에서 강제 배제됐으나, 절대 기준 ② 충돌 박제 의무로 frontmatter true."
local-execution-tag-counts:
  ok: 50+
  partial: 25+
  blocked: 12+
---

# Round 02 — 기술·이론 축 심층조사

## 라운드 정의

- **목적**: PRD.md 본문 작성 **전**, 1차(PRD 방향) 산출 위에 **기술·이론 축 깊이**를 추가 확보.
- **산출물**: PRD.md 자체 아님. 기술·이론 결정을 위한 입력 자료.
- **프레임워크**: `prompt/Technology_Development_DeepDive_PRD_Teammate_Executable.md`의 PHASE 1(독립 조사)만 실행. PHASE 2(토론)·PHASE 3(시나리오)·PHASE 4(통합) 미실행.
- **가정 축**: 라운드 전체 — "로컬 실행 가정 하 5축 동시 심층조사 (Platform Capability / Configuration / Orchestration / Integration / Theory)". 각 teammate가 자기 축 안에서 Branch X.1(최대 활용/단순) vs Branch X.2(한계 인식/정밀)을 동시 책임.
- **1차와의 관계**: 1차 가정 축(Branch A API vs Branch B 완전 오프라인) 중 **Branch B 가정**으로 진입. 사용자 새 anchor가 ②(로컬 실행 불변) 강제했으므로 1차 Q-β가 본 anchor로 사실상 닫힘.

## 5 Teammate 구성

| ID | Role | Branch | 핵심 질문 | Raw | Distilled |
|---|---|---|---|---|---|
| 1 | Platform Capability Researcher | 1.1 Maximum Utilization + 1.2 Limitation-Aware | "Claude Code 내장 기능으로 어디까지? 어디서 막히는가?" | [원문](raw/teammate-1-platform-capability-researcher.md) | [요약](distilled/teammate-1-summary.md) |
| 2 | Configuration Architect | 2.1 Minimal + 2.2 Precision | "단일 CLAUDE.md vs 6계층 + Skill·Subagent·Hook 정밀 — 어느 지점이 임계?" | [원문](raw/teammate-2-configuration-architect.md) | [요약](distilled/teammate-2-summary.md) |
| 3 | Orchestration Engineer | 3.1 Lightweight + 3.2 Advanced | "직렬 vs 멀티 subagent 병렬·ReAct·Self-RAG·CRAG·4계층 게이트" | [원문](raw/teammate-3-orchestration-engineer.md) | [요약](distilled/teammate-3-summary.md) |
| 4 | Integration Specialist | 4.1 Minimal + 4.2 Active | "PDF/OCR/벡터DB/임베딩/로컬LLM/웹·MCP — 모든 도구 ✅/⚠️/❌ 태그" | [원문](raw/teammate-4-integration-specialist.md) | [요약](distilled/teammate-4-summary.md) |
| 5 | Theory Foundation Expert | 5.1 Modern Agentic + 5.2 Established Automation | "ReAct/Self-RAG/CRAG/GraphRAG/HyDE/RAPTOR/LongRAG/ALCE/RAGAS vs Unix/BM25/PROV/Bulkhead/SOT — 25+ 1차 논문 인용" | [원문](raw/teammate-5-theory-foundation-expert.md) | [요약](distilled/teammate-5-summary.md) |

## 컨텍스트 (00-context/)

- [original-prompt.md](00-context/original-prompt.md) — 사용자 원본 지시 (조사 트리거 + 저장 트리거 + 자기 점검 지시)
- [assumption-axis.md](00-context/assumption-axis.md) — 채택 축 + 버린 후보 + 의존성
- [teammate-config.md](00-context/teammate-config.md) — 5 teammate 자기소개·임무 원문 (Agent prompt 그대로)
- [open-questions-for-user.md](00-context/open-questions-for-user.md) — 사용자 결정 대기 질문 (역방향 점검 정리)

## 횡단 분석 (cross-cutting/)

- [self-validation-3layer.md](cross-cutting/self-validation-3layer.md) — 1·2·3층위 자기 점검 결과
- [parking-lot.md](cross-cutting/parking-lot.md) — 5 teammate 파킹 로트 통합
- [inter-teammate-questions.md](cross-cutting/inter-teammate-questions.md) — teammate 간 합의·충돌·미해결 질문
- [conflicts-with-round-01.md](cross-cutting/conflicts-with-round-01.md) — 1차 결론과의 상충·정합 박제 (3층위 점검 요청 사항)

## 라운드 결과의 핵심 (요약 금지·인덱싱만)

- 5 teammate 모두 (작동 원리 / 전제 / 트레이드오프 / 한계 / 반증 / 로컬 실행 태그) 6필드 준수
- 충돌 8건, 합의 10건 식별 (cross-cutting 참조)
- 모든 도구·기법에 ✅LOCAL-OK / ⚠️LOCAL-PARTIAL / ❌LOCAL-BLOCKED 3-tier 태그 부여
- ❌LOCAL-BLOCKED 도구 12+개 명시 식별 (Naver Clova OCR / Pinecone / Voyage / Cohere / HyperCLOVA / RAGAS SaaS 등)
- 25+ 1차 논문 인용(arXiv URL 포함) — Theory teammate
- 1차와의 정합·충돌 8지점 박제 (`conflicts-with-round-01.md`)

> ⚠️ **이 README는 색인이지 종합이 아니다**. 종합은 `synthesis/` 단계에서 `r01-r02-merge-*.md`로 별도 작성.

## 절대 기준 ② 박제

5 teammate 모두 ❌LOCAL-BLOCKED 후보 도구를 권고에서 강제 배제했으나, **본 라운드 raw에는 식별 목적으로 명시 포함**. 종합 단계에서 grep으로 자동 탐지 가능하도록 frontmatter `local-execution-conflict: true` 박제.

배제 목록(매력적이지만 ❌): Naver Clova OCR · Google Vision · AWS Textract · Pinecone · Voyage AI · Cohere Embed · HyperCLOVA X API · Perma.cc · RAGAS SaaS · TruLens SaaS · OpenAI Embeddings · WebSearch(미국 IP 제약 + Anthropic 서버 도구).

## 다음 단계 (사용자 승인 대기)

1. 1차 Q-α~ζ 6개 + 본 라운드 신규 사용자 결정 변수 답변 → synthesis 진행 가능
2. 또는 round-03 트리거 — Coding Implementation DeepDive 또는 External Integration DeepDive
3. PRD.md 본문 작성은 사용자 명시 승인 시까지 금지 (절대 기준 ③)
