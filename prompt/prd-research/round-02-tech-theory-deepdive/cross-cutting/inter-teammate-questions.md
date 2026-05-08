---
type: cross-cutting
analysis-kind: questions
round: round-02
sources:
  - ../raw/teammate-1-platform-capability-researcher.md
  - ../raw/teammate-2-configuration-architect.md
  - ../raw/teammate-3-orchestration-engineer.md
  - ../raw/teammate-4-integration-specialist.md
  - ../raw/teammate-5-theory-foundation-expert.md
created: 2026-04-27
purpose: teammate 간 합의·충돌·미해결 질문 박제. PHASE 2(토론) 진입 시 입력 자료.
local-execution-conflict: false
total-questions: 15  # 합의 10 + 충돌 8 + 미해결 5 (일부 중복)
---

# Round 02 — Inter-Teammate Questions

## 합의 (양 진영 모두 인정)

| # | 합의 사항 | 합의한 teammate |
|---|---|---|
| A-01 | **인용 강제는 Hook + MCP 결합 없이 불가능** — 내장 기능만으로 70% 충족, 30%는 Playwright/PyMuPDF/검증 hook 보조 필수 | T1 + T2 |
| A-02 | **PDF 페이지 PNG 캡처 + 페이지 번호·좌표 보존은 로컬 Python(PyMuPDF/pdfplumber)이 가장 결정론적** | T1 + T4 |
| A-03 | **CLAUDE.md는 짧게 (200줄), Skill로 도메인 지식 분리** — 토큰 비용·정확성 모두에 유리 (공식 권고 + Branch 1.2 검증) | T1 + T2 |
| A-04 | **Subagent 병렬 10개**는 충분 — QA 4축 ×3국 = 12 시간차 큐잉 실용적 | T1 + T3 |
| A-05 | **하이퍼링크 환각 방지 3중 검증** — WebFetch citations + Stop hook curl 검증 + sha256 페이지 캡처 동시 사용 | T1 + T2 + T5 |
| A-06 | **단일 SOT 파일 (절대 기준 2)** — 메인 세션만 쓰기. 자식 직접 수정 금지 | T2 + T3 + T5 |
| A-07 | **결정론적 검증 게이트 L0 강제** — 인용 파일 존재, 페이지 캡쳐 이미지 존재, 하이퍼링크 well-formed는 LLM 판단 영역 아니라 Python 결정론. P1 할루시네이션 봉쇄 | T2 + T3 + T5 |
| A-08 | **Adversarial Review (@fact-checker) 활용** — 답변 외부 노출 시 양 진영 권장. 단 web 접근 시 ⚠️ 로컬 제약 | T2 + T3 + T5 |
| A-09 | **AgenticWorkflow 패턴 직접 재사용** (translator, fact-checker, reviewer, output_secret_filter, block_destructive_commands) | T1 + T2 + T3 |
| A-10 | **Hybrid Retrieval 표준** — BM25 + Dense + HyDE + 수작업 메타 그래프 (Wang 2024 survey 권고와 일치) | T4 + T5 |

## 충돌 (1층위 점검과 동일)

| # | 충돌 지점 | 충돌하는 teammate |
|---|---|---|
| C-01 | WebSearch 가용성 (미국 IP만 vs 자유 사용 가정) | T1 vs T3·T5 |
| C-02 | Subagent 컨텍스트 격리 평가 (검증 위임 어려움 vs 강점) | T1 vs T3 |
| C-03 | 1M 컨텍스트 활용 vs Lost-in-Middle | T3 vs T5 |
| C-04 | Hook 인용 강제력 (~85-90% best-effort vs ~98%) | T2 vs T3 |
| C-05 | 자기 평가 신뢰성 (pACS 자기 채점 권장 vs LLM 자기 평가 약함) | T3 vs T5 |
| C-06 | 로컬 LLM 도입 시점 (Phase 3 실측 후 vs 처음부터 비대칭) | T4 vs T5 |
| C-07 | CRAG 폴백 web search (원논문 의존 vs ❌LOCAL-BLOCKED) | T5 vs T4 |
| C-08 | GraphRAG 자동 인덱싱 (LLM 자동 추출 환각 위험 vs 비용 폭발) | T5 vs T4 |

## 미해결 질문 (사용자 또는 다음 라운드 결정 필요)

| # | 질문 | 의존 teammate | open-questions-for-user 매핑 |
|---|---|---|---|
| Q-1 | EXAONE 라이선스 1인 개인 비상용 사용이 부합하는가? 안 부합 시 Qwen2.5/Solar로 대체 | T4 | Q-ο |
| Q-2 | Playwright MCP는 페이지 콘텐츠를 Anthropic API로 송신 — 사용 정책은? | T1 + T2 | Q-π |
| Q-3 | 자동 메모리(v2.1.59+) vs 수동 SOT 분리 어느 것이 1차? | T2 + T3 | (Q-π 보조) |
| Q-4 | Wayback Machine 활용 정책 (공개 자료 ⚠️ 예외 vs ❌ 금지) | T4 | Q-μ |
| Q-5 | 자식 시스템 DNA 유전 검증 W1-W8 스크립트 어느 라운드에서 설계? | T5 | Q-ρ |

## 핵심 종합 통찰 (모든 teammate 보고서가 수렴하는 결론)

**"결정적 골격 + LLM 윤활"**:
- T2: PostToolUse blocking 불가 → 결정적 검증 필수
- T3: SOT 단일 쓰기 + L0 결정적 게이트
- T4: 결정적 매칭 우선, 로컬 LLM judge 보조
- T5: Huang(2023) / Stechly(2023) / Tyen(2023) — LLM 자기 평가 약점. 외부 진실 신호로 평가 강화

**근거**: 검색·검증·인덱스·audit는 결정적 코드. LLM은 의미·생성·번역·비판에 한정. "위치 식별"과 "수정"은 분리 (Tyen 2023).
