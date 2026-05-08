---
type: cross-cutting
analysis-kind: questions
round: round-04
created: 2026-04-28
sources:
  - raw/teammate-1-mcp-server-specialist.md
  - raw/teammate-2-local-tool-integration-expert.md
  - raw/teammate-3-openai-subscription-cli-specialist.md
  - raw/teammate-4-gemini-subscription-cli-specialist.md
  - raw/teammate-5-public-data-source-connector.md
  - raw/teammate-6-data-flow-architect.md
  - raw/teammate-7-reliability-fallback-engineer.md
  - raw/teammate-8-adversarial-coverage-auditor.md
purpose: teammate 간 합의·충돌·미해결 질문
---

# round-04 — Inter-Teammate 합의·충돌·미해결

---

## 1. 합의 영역 (모든 8 teammate 또는 다수 teammate 공통 결론)

| # | 합의 사항 | 동의 teammate |
|---|---|---|
| AL4-01 | **OpenAI/Gemini는 구독 CLI OAuth 경로만**. API 키 어떤 형태도 BLOCKED. 런타임에서 환경변수 unset/scrub. | T3, T4, T7 (직접) + T1, T8 (간접 박제) |
| AL4-02 | **인용 경로는 fail-fast**. 인용 검증 실패 시 답변 거부 (refusal 명시). 보강 경로(트렌드/2차 의견/알림)는 graceful + banner. | T6, T7 (직접) + T1, T2, T5, T8 (지지) |
| AL4-03 | **PyMuPDF (fitz) + Skim deep-link이 인용 인프라 핵심 primitive**. `bbox + page + skim://abs#page=N&search=q`. | T1 (custom MCP), T2 (CLI 코드), T6 (evidence chain DDL) |
| AL4-04 | **Wayback Machine SPN을 인용 시점 동기 호출**로 영구 동결. `manifest.sqlite`에 wayback URL 페어 저장. | T5 (직접), T6, T7 (지지) |
| AL4-05 | **launchd LaunchAgent (NOT cron)** for scheduled jobs on macOS. cron은 deprecated. | T2, T6, T7, T8 (4 합의) |
| AL4-06 | **Atomic write idiom은 `_context_lib.py:2257-2285` 재사용**. 신규 발명 금지. tempfile→fsync→rename→dir fsync. | T6 (직접 인용) + 다수 지지 |
| AL4-07 | **단일 작성자 SOT 규율** (절대 기준 2). Claude Code Orchestrator만 SOT 쓰기. MCP/sub-agent는 read-only. | T6 (직접), T1 (memory MCP 거부 사유) |
| AL4-08 | **eCFR + EUR-Lex CELEX + ICH database + PubMed + Wayback이 인용 deep-link 5대 승자**. | T5 (직접) + 다수 지지 |
| AL4-09 | **NFC 정규화 verifier가 fail-closed 게이트**. 인용 텍스트와 페이지 텍스트 NFC 불일치 시 답변 거부. | T6, T7 (3차 T3·T5 패턴 상속) |
| AL4-10 | **macOS Apple Silicon 환경 가정** (M-series, /opt/homebrew). 사용자 하드웨어 미명시 (Q-γ 미해결)이지만 본 4차는 이 가정 그대로. | T2 (실측 26.2 arm64), T6, T7 |

---

## 2. 충돌 영역 (teammate 간 상이한 권고)

| # | 충돌 항목 | T-A 입장 | T-B 입장 | 해소 방향 (PRD 원칙) |
|---|---|---|---|---|
| CF4-01 | MCP 래퍼 vs raw Bash for Codex/Gemini | T1: MCP 래퍼 (type-safe args) | T2/T3/T4: Bash (transparency, 사용자 멘탈 모델 보존) | **PRD: Bash 기본**. MCP는 stateful (Notion/Telegram/Gmail)만. T8 §4 #1 채택 |
| CF4-02 | 규제 delta real-time vs batch | T5: real-time fetch | T7: 야간 batch + 캐시 | **PRD: 하이브리드**. 매일 03:00 KST batch + 사용자 명시 refresh 시 real-time. T8 §4 #2 채택 |
| CF4-03 | 인용 fail-fast vs graceful | T7: 인용 fail-fast / 보강 graceful | T5: 인용 자체는 fail-fast + 백그라운드는 graceful | **PRD: 양립**. cited content fail-fast / background refresh graceful. T8 §4 #3 채택 |
| CF4-04 | MCP everything vs minimal | T1: MCP-first (where official) | T6: 최소 인터페이스 | **PRD: MCP는 (a)stateful auth (b)bidirectional (c)official server 시만**. T8 §4 #4 채택 |
| CF4-05 | Synchronous vs async LLM 호출 | T3/T4: per-session sync | T7: async queue | **PRD: Sync 기본**. async는 번역 batch >10 docs만. 구독 좌석 contention 회피. T8 §4 #5 채택 |
| CF4-06 | OCR always-on vs on-demand | T5: completeness 위해 always | T6: cost 위해 on-demand | **PRD: on-demand**, pdfplumber 신뢰도 < 임계 또는 garbage > 30% 시 발동. T8 §4 #6 채택 |
| CF4-07 | Audit retention 기간 | T7: 365일 (NDJSON daily rotate) | T8: 7년 (FDA biologics typical) | **사용자 결정 필요 — Q-ω-D**. 둘 다 권고 박제. round-05 답변 후 조정 |
| CF4-08 | Embedding model 위치 | T6: 로컬 (bge-m3) 또는 OpenAI fallback | T1·T7 (간접): OpenAI API 호출은 anchor 위반 — 로컬만 | **PRD: 로컬만**. T6의 "OpenAI fallback" 권고는 anchor 위반 → 본 cross-cutting에서 *수정 권고*. round-05에서 명시 폐기 또는 별도 라운드 |
| CF4-09 | LLM-side 비평 어디서? | T1: Claude Code 내부 sub-agent | T3·T4: Codex/Gemini 구독 CLI 가능 | **PRD: 둘 다**. L2 review는 Claude reviewer + Codex (model diversity) + Gemini (long context). T8 §4 #4 패턴 |
| CF4-10 | 실패 audit log 위치 | T7: `~/.local/state/agentic/failures.ndjson` (XDG-style) | T6: `~/qa/...` (도메인 prefix) | **PRD: 사용자 결정 필요**. naming convention 일관성 위해 한 곳으로 통합. round-05 종합 단계 |

---

## 3. 미해결 (사용자 결정 또는 추가 라운드 필요)

본 라운드에서 식별됐으나 닫지 못한 질문 — `00-context/open-questions-for-user.md` Q-ω-A~K로 박제.

| # | 미해결 | open-questions 코드 | PRD 영향 |
|---|---|---|---|
| UN4-01 | License 확약 (Bash 호출 ToS) | Q-ω-A | §AUTH 합법성 게이트 |
| UN4-02 | Multi-account corp ChatGPT/Google IT 정책 | Q-ω-B | §AUTH 다중 좌석 처리 |
| UN4-03 | PII default-on scrubber | Q-ω-C | §SEC + §AUDIT |
| UN4-04 | Audit retention 기간 (365일 vs 7년) | Q-ω-D | CF4-07 직접 영향 |
| UN4-05 | 내부 SOP 위치 (Notion/Confluence/SharePoint/PDF) | Q-ω-E | §MCP 인벤토리 |
| UN4-06 | 약전 라이선스 좌석 (USP/Ph.Eur/JP) | Q-ω-F | §CITE 약전 인용 가능 여부 |
| UN4-07 | 한국어 우선순위 정책 (DeepL 즉시 / 영문 대기) | Q-ω-G | §I18N |
| UN4-08 | 인용 provenance (local PDF+page+bbox vs URL) | Q-ω-H (Adv §3-H, 신규 추가) | §CITE 아키텍처 깊이 |
| UN4-09 | 출력 매트릭스 (md/DOCX/PDF-A-3) | Q-ω-I | §EXPORT pandoc 템플릿 |
| UN4-10 | 구독 lapse 정책 | Q-ω-J | §FALLBACK 동작 |
| UN4-11 | Apple Family Sharing 좌석 (개인 vs business) | Q-ω-K | §AUTH 합법성 |
| UN4-12 | 도메인 명확화 (의료기기/제약/식품/화학) | round-01 Q-α 부분 미해결 | §DOMAIN COVERAGE 모두 |
| UN4-13 | 사용자 하드웨어 (M-series RAM/디스크) | round-01 Q-γ 미해결 | §LOCAL 일부 흔들림 |
| UN4-14 | EU GMP Annex 22 시점·범위 | round-01 Q-δ 미해결 | §AUDIT |
| UN4-15 | CSV 방향 | round-01 Q-ε 미해결 | §EVIDENCE_CHAIN DDL 형태 |
| UN4-16 | 페르소나 명확화 (P1/P2/P3/P4) | round-01 Q-ζ 미해결 | 모든 시나리오 |
| UN4-17 | 1·2·3차 누적 미해결 (Q-η~ρ + Q-σ~ψ + Q-λ) | round-02·03 박제 | 누적 |

---

## 4. 추가 (T1·T5·T8 재실행 incident 박제)

`framework-deviation.md`에서 더 자세히 다룸. 본 파일은 *질문 형태*로만:

| # | 질문 | 답변 위치 |
|---|---|---|
| Q-INC-1 | 8 teammate 동시 launch가 사용자 Anthropic Claude 계정 rate-limit에 부딪힌 사실은 round-05+ 운영에 어떻게 반영? | self-validation §3-A ("L1 갭"), framework-deviation §재실행-incident |
| Q-INC-2 | T8 1차 launch가 fact-checker subagent로 즉시 limit hit. 재실행 시 general-purpose로 변경. fact-checker subagent는 적대적 점검에 적합한가? round-05+ 재평가 필요 | framework-deviation §재실행-incident |

---

## 5. 메타 점검 — 본 cross-cutting의 자체 미커버

self-validation §3 ("역방향 점검")에서 식별된 추가 갭:
- L2 calibration per-teammate confidence weight (T1 sources-count: 25 low-maturity OpenFDA-MCP vs T6 sources-count: 8 코드베이스 직접) → **inter-teammate-questions에 추가 박제 필요**
- T7 retention 365일 vs T8 7년 → CF4-07로 박제 완료
- T6 evidence chain DDL의 ALCOA+ 만족도 → conflicts-with-rounds-01-02-03.md에서 다룰지 결정 필요

→ round-05 또는 종합 단계에서 메타-점검 추가 라운드.
