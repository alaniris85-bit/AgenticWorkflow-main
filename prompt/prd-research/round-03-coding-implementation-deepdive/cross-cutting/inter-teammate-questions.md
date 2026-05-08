---
type: cross-cutting
analysis-kind: questions
round: round-03
sources:
  - ../raw/teammate-1-workflow-orchestration-architect.md
  - ../raw/teammate-2-local-rag-specialist.md
  - ../raw/teammate-3-citation-page-capture-specialist.md
  - ../raw/teammate-4-skills-hooks-commands-developer.md
  - ../raw/teammate-5-verification-quality-coder.md
  - ../raw/teammate-6-state-recovery-coder.md
  - ../raw/teammate-7-web-research-integrator.md
  - ../raw/teammate-8-adversarial-coverage-auditor.md
created: 2026-04-27
purpose: 8 teammate 결론 간 합의·충돌·미해결 박제. 종합 단계에서 통합 시 핵심 입력
local-execution-conflict: false
---

# Round 03 — Inter-Teammate Questions

## 1. 합의 (8 teammate 동일 방향)

| # | 합의 사항 | 출처 |
|---|---|---|
| AG-01 | **단일 작성자 SOT** — Orchestrator만 SOT 작성 (절대 기준 2) | T1, T4, T6 |
| AG-02 | **인용 verbatim 비번역 원칙** — KO 질문에 EN 원문 인용 시 인용은 verbatim 보존, 번역은 footnote | T3, T5, T8 |
| AG-03 | **녹색 뱃지 금지 원칙** — 검증 ✅ 단일 토큰 출력 금지, 증거 자체 노출 | T5, T8 (T3 verifier loop도 정합) |
| AG-04 | **시점 인식 코퍼스 (effective_date / supersedes / valid_from-to)** | T2, T6, T8 |
| AG-05 | **결정적 검증기 우선 + LLM 검증기 보조** — Citation Faithfulness(결정적) + Source Existence(SHA-256) 우선, Quote-in-Context(LLM) 보조 | T5 (T3 verifier loop 정합) |
| AG-06 | **기존 4계층 게이트 재사용** — L0/L1/L1.5/L2 + validate_*.py | T4, T5 |
| AG-07 | **kept verbatim with NFC normalization** — 인용 텍스트 NFC + 스마트 따옴표/리가처/NBSP 통일 | T3, T5 |
| AG-08 | **Bash CLI > MCP** for RAG 통합 (디버그 단순) | T2, T4 |
| AG-09 | **Page-image evidence as primary** — 답변 공유 시 PNG 번들 동봉 (cross-machine `file://` 깨짐 회피) | T1, T3 |
| AG-10 | **Trend ≠ Fact** — `claim_type` 필드 + 트렌드는 ≥3 corroborating | T7, T8 (G13 정합) |

## 2. 충돌 (8 teammate 다른 방향)

| # | 충돌 지점 | 입장 A | 입장 B | 해소 방향 |
|---|---|---|---|---|
| CF-01 | **Orchestration 중심 vs 분산** | T1: 답변 경로는 중앙형 강제 (인용 출처 단일 진실) | T4: v2 Agent Swarm parallel 탐색 | **CF-01 해소**: T1 우선. T4의 Swarm은 *배치 인입*에만 적용 — T1과 정합 (T1 §2D). |
| CF-02 | **신규 sub-agent 명명 — @drafter vs @qa-answerer** | T1: @drafter | T4: @qa-answerer | 명칭 통일 필요 — synthesis 단계에서 결정. 본 라운드에서는 양립 박제. |
| CF-03 | **Skill 구분 — domain-tuning 범용성** | T4: domain-tuning을 범용(3.1)로 빌드 (legal/medical/financial 적용 가능) | T2/T8: QA-도메인 glossary는 매우 특화적 (적합성/유효성/검증 vs validity/verification/validation) | **CF-03 해소**: T4의 *프레임워크는 범용*, T8의 *컨텐츠는 특화*. domain-tuning 스킬 구조는 범용 + glossary.yaml은 도메인별 분리. |
| CF-04 | **fact-checker web 접근 vs 로컬 PDF 캐시 repoint** | 기존 fact-checker.md: WebSearch 기반 | T5: 로컬 PDF 캐시 repoint (web은 confidential 충돌) | **CF-04 해소**: T5 우선. fact-checker 확장 시 web → local-cache 우선, web은 옵션. |
| CF-05 | **Self-Consistency Verifier hard gate vs soft 신호** | T5 §3D: Best as soft signal, not hard gate | (잠재 충돌) Strict 기조 강조 | T5 본인이 명시: "punishes legitimately diverse-but-correct citations; correlated hallucination still passes." → soft 결정. |
| CF-06 | **Verifier 루프 cost — 답변당 40-60K 토큰 허용 vs 비용 cap** | T5: 비동기 참모 업무 허용 | T8 G12: per-Q&A token cap, daily $ cap, Opus→Sonnet graceful | **CF-06 해소**: 양립. T5 cost 현실 + T8 cap 의무 = "허용 범위 내에서 cap 정의 필수". Q-φ 사용자 답변 필요. |
| CF-07 | **Trend digest 스케줄링 — `loop` skill vs `launchd headless`** | T7: dev iteration은 loop, production은 launchd | (T1 파킹: cron은 Bash+Python 우선) | **CF-07 해소**: T7+T1 정합 — `launchd` → `claude --headless` 권고. loop은 dev. |
| CF-08 | **Skim install vs PyMuPDF 페이지 PNG 임베드 단독** | T3: Skim install + AppleScript 헬퍼 | (잠재 대안) PNG 임베드만으로 충분 | **CF-08 해소**: 양쪽 다 함 — Skim 링크 + PNG 둘 다 동봉. supervisor 환경 다양성 대응. |

## 3. 미해결 (8 teammate 누구도 답하지 않음 또는 사용자 답변 필요)

| # | 미해결 질문 | 영향 | 해소 경로 |
|---|---|---|---|
| OQ-01 | 사용자 도메인 (의료기기/제약/식품/화학/백신/바이오) | RAG 코퍼스·권위 위계·언어 비율·glossary 결정 | Q-α (사용자 답변) |
| OQ-02 | InfoSec API egress 승인 여부 | v1 vs v2 아키텍처 결정 | Q-σ (사용자 답변) |
| OQ-03 | 회고적 질의 필요 (as-of date) | RAG schema lifecycle 태깅 hard requirement 결정 | Q-τ (사용자 답변) |
| OQ-04 | 인바운드 채널 자동 응답 필요 | Telegram 브리지 v1 범위 결정 | Q-υ (사용자 답변) |
| OQ-05 | 토큰·USD 예산 cap | verifier 루프 깊이 결정 | Q-φ (사용자 답변) |
| OQ-06 | 답변 정식 기록물 (PDF + hash) 의무 | 출력 산출물 형식 결정 | Q-χ (사용자 답변) |
| OQ-07 | 인용 verbatim vs 번역 정책 (T3·T5·T8 합의 권고를 사용자 확인) | 인용 검증 알고리즘 결정 | Q-ψ (사용자 답변) |
| OQ-08 | 한국어 PDF (회전 stamp / 2단 / 표) PyMuPDF·Docling 처리 정확도 (probe 필요) | @pdf-ingestor 설계 | T1 reverse check 명시 — 별도 측정 필요 |
| OQ-09 | workflow.md 25-30 task 한계 (실제 측정) | 절차적 vs 혼합 결정 | T1 reverse check — 별도 측정 |
| OQ-10 | 다른 모델 패밀리 verifier (Ollama Qwen/Llama) 실효성 | Quote-in-Context 상관 오류 회피 | T5 파킹 — 별도 라운드 |
| OQ-11 | Playwright MCP 본 하네스 설치 가능성 | Web Tier B 실현 | T7 — 설치 검증 |
| OQ-12 | FDA RSS Warning Letters 커버리지 (RSS만으로 충분 vs Playwright 필수) | Trend digest 도구 결정 | T7 — 측정 |
| OQ-13 | Korean OCR (Apple Vision vs Tesseract+kor vs PaddleOCR) 실측 비교 | 인입 도구 결정 | T2/T3 — probe |
| OQ-14 | 워크플로우 25+ task 시 query_workflow.py + validate_workflow.py 스트레스 테스트 | 절차적 한계 측정 | T1 reverse check |
| OQ-15 | 다중 PDF 인용 모호성 (`[Source: page42]` vs `[Source: filename#page42]`) | citation 형식 결정 | T4 파킹 — v2 결정 |

## 통계

- 합의: 10
- 충돌: 8 (모두 해소 방향 제시 — 모호성 잔존: CF-02만)
- 미해결: 15 (사용자 답변 6 + 측정·검증 9)
