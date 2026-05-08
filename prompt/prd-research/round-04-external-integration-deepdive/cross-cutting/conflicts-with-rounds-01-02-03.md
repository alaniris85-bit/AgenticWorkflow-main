---
type: cross-cutting
analysis-kind: conflicts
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
  - round-01-prd-direction/raw/*
  - round-02-tech-theory-deepdive/raw/*
  - round-03-coding-implementation-deepdive/raw/*
  - round-03-coding-implementation-deepdive/cross-cutting/conflicts-with-round-01-and-02.md
purpose: 4차와 1·2·3차 라운드 간 정합·충돌·신규 박제
---

# round-04 — 1·2·3차와의 정합·충돌·신규

---

## 0. 요약

- 정합 (AL4): **15건**
- 충돌 (CF4): **6건** — 모두 anchor 강화 또는 단계 도입으로 해소
- 신규 (N4): **18건** — 4차에서 처음 식별

---

## 1. 정합 영역 (AL4-XX)

### 1-1. round-01 (PRD 방향) ⟷ round-04 정합

| # | 정합 항목 | 1차 결론 | 4차 강화 |
|---|---|---|---|
| AL4-01 | Branch B(완전 오프라인 로컬)이 1·4차 모두 채택 | round-01: "API-LLM 의존 vs 완전 오프라인" 축에서 Branch B 다수 권고 | round-04 anchor: 모든 LOCAL-* 태그 박제. 새 anchor (subscription-cli-only) 추가로 *오프라인성 보강* (구독 CLI는 LOCAL-PARTIAL but 사용자 anchor 준수) |
| AL4-02 | P1 페르소나 (1인 컨설턴트 다수 클라이언트) 상속 | round-01: 멀티 프로젝트는 채택 축 하위 변수로 흡수 | round-04 T6 5 surfaces SOT가 *per-project SOT 분기* 가능 |
| AL4-03 | "Annex 22가 자동화 깊이 상한 외부 강제" → 사용자 변수 아님 | round-01 결론 | round-04 T8 §5 6번 (audit 7년 권고)은 Annex 22 시점에 따라 조정 가능. Q-δ 미해결 영향 |

### 1-2. round-02 (기술·이론) ⟷ round-04 정합

| # | 정합 항목 | 2차 결론 | 4차 강화 |
|---|---|---|---|
| AL4-04 | Anchor ② (데이터 외부 전송 ZERO) 유지 | round-02: 채택 축 전제 | round-04 LOCAL-PARTIAL 항목 (Codex/Gemini 구독 CLI, eCFR live, Wayback)이 외부 *호출*은 하지만 사용자 데이터 외부 *저장*은 하지 않음 — anchor 만족 |
| AL4-05 | 2차 T1 Platform Capability — Hooks 14 events, Subagent 6 토폴로지, Skill 5종 — 4차 T2 macOS CLI를 그 위에 결합 | 2차: 도구 평가 매트릭스 | 4차: Hooks 확장 (preflight_health.sh, safe_codex.sh, safe_gemini.sh, failure_audit.py) |
| AL4-06 | 2차 T4 Integration Specialist 60+ 도구 — 4차 T2가 macOS 26.2에서 선택 도구 실측 검증 | 2차: ✅/⚠️/❌ 분류 | 4차: PyMuPDF/mutool/poppler/Skim/fswatch/launchd ✅ 동일 그룹 검증 |
| AL4-07 | 2차 T3 Orchestration L0/L1/L1.5/L2 4계층 게이트 — 4차 T7이 *L2 calibration에 외부 통합 confidence* 추가 권고 | 2차: 4계층 정의 | 4차 T3·T4 §PRD reflection: L2 Calibration이 Codex 동의율 + Gemini long-context 검증 결과 반영 |
| AL4-08 | 2차 T5 Theory — Self-RAG/CRAG/RAGAS — 4차는 *외부 접점*만, 2차의 *이론*과 보완 | 2차: agentic theory | 4차 T6 evidence chain은 RAGAS *answer faithfulness* 검증의 SOT 기록 형태 |

### 1-3. round-03 (코딩·구현) ⟷ round-04 정합

| # | 정합 항목 | 3차 결론 | 4차 강화 |
|---|---|---|---|
| AL4-09 | 3차 T2 Local RAG — PyMuPDF + Tesseract + BGE-M3 + LanceDB + BGE-reranker — 4차 T2가 *macOS-specific 함정* (PyMuPDF AGPL, mutool subprocess 우회) 추가 | 3차: 코드 패턴 | 4차: 라이선스 영향 + Apple Silicon 검증 |
| AL4-10 | 3차 T3 Citation & Page-Capture — PyMuPDF 캡처+하이라이트, Skim/Chrome Mac 하이퍼링크, NFC verbatim — 4차 T2가 동일 idiom + skimnotes 사이드카 (원본 PDF 불변) | 3차: 코드 + 18 sources | 4차: 코드 + macOS Skim 1.7.14 + skimnotes CLI 검증 |
| AL4-11 | 3차 T4 Skills/Hooks — 5 신규 sub-agent + 4 skill + 5 hook + 5 command — 4차 T7이 *3 신규 hook* (preflight_health, safe_codex, safe_gemini, failure_audit) 추가 | 3차: 컴포넌트 | 4차: 운영 강제 메커니즘 |
| AL4-12 | 3차 T5 Verification — 4계층 게이트 + 5 신규 검증기 — 4차 T7이 *circuit breaker / decorrelated jitter / bulkhead* 신뢰성 layer 추가 | 3차: 검증 비용 40-60K 토큰/60-120s | 4차: 신뢰성 patterns |
| AL4-13 | 3차 T6 State & Recovery — 5 상태 면 — 4차 T6이 *YAML 분할 SOT + SQLite WAL evidence chain DDL + JSONL mirror* 구체화 | 3차: 5 상태 면 정의 | 4차: 코드 형태 + DDL + atomic write 코드 인용 |
| AL4-14 | 3차 T7 Web Research — 4-Tier 적층 + 스냅샷 트리플 + Trend≠Fact — 4차 T5이 *29개 소스 매트릭스 + Wayback SPN 페어*로 구체화 | 3차: 패턴 | 4차: 매트릭스 + 라이선스 |
| AL4-15 | 3차 T8 Adversarial — 20 갭 + Top 5 위험 — 4차 T8이 *외부 연동 축 20 갭 + 11 사용자 결정 질문 + 12 Compliance gap* 추가 | 3차: 코딩 갭 | 4차: 외부 연동 갭 + Compliance |

---

## 2. 충돌 영역 (CF4-XX) — 모두 anchor 강화 또는 단계 도입으로 해소

| # | 충돌 항목 | 이전 라운드 입장 | 4차 입장 | 해소 |
|---|---|---|---|---|
| CF4-01 | LLM 외부 호출 경로 | round-01 일부 raw가 Branch A(API) 권고 잔재 (CF3-01~08과 동일 패턴) | 4차: API 키 경로 *모두* BLOCKED. 구독 CLI만 | **anchor 강화** — 1차 Branch A 잔재는 *사용자 새 anchor(구독 CLI)*가 사실상 폐기. round-05+ Branch A 권고는 BLOCKED |
| CF4-02 | Embedding 호출 위치 | 3차 T2 Local RAG: 로컬 BGE-M3 우선, OpenAI fallback 가능 | 4차: 로컬만. OpenAI fallback은 anchor 위반 | **anchor 강화** — 3차 T2 "OpenAI fallback" 권고 폐기. round-05에서 명시 close |
| CF4-03 | Web Research API key | 3차 T7 Web Research: WebSearch + Playwright + Wayback (LOCAL-PARTIAL 태그 일부 있음) | 4차 T1: brave-search MCP는 paid API key 사유로 BLOCKED. Exa는 free 1k/mo. WebSearch (Anthropic-side managed) 우선 | **단계 도입** — 사용 패턴별 분기. WebSearch 기본, Playwright 동적 사이트 한정, Wayback 보험 |
| CF4-04 | 검증기 비용 | 3차 T5: 답변당 40-60K 토큰 / 60-120s | 4차 T7: per-step timeout budget 명시 (research 300s / planning 120s / implementation 900s) | **단계 도입** — 3차의 raw 비용 + 4차의 timeout budget이 *step-level guardrail*로 작동 |
| CF4-05 | 인용 verifier 위치 | 3차 T3 Citation: NFC verbatim + 시각 재독 sub-agent | 4차 T6 evidence chain DDL이 verifier_status를 *citation row 자체에 박제* | **deepening** — 3차의 *verifier 절차* + 4차의 *상태 박제 컬럼* |
| CF4-06 | SOT 분리도 | 3차 T6: 5 상태 면 분해 | 4차 T6: YAML 5 파일로 *물리적 분리* + SQLite WAL evidence chain 별도 | **deepening** — 3차의 *논리적 분리* + 4차의 *물리적 분리* (쓰기 cadence별 lock 독립) |

---

## 3. 신규 식별 (N4-XX) — 4차에서 처음

| # | 신규 항목 | 식별 teammate | 영향 |
|---|---|---|---|
| N4-01 | **OpenAI Codex CLI Sign in with ChatGPT OAuth** — 사용자 anchor 운영 가능성 검증 | T3 | 핵심 — anchor 실현 가능 입증 |
| N4-02 | **Gemini CLI "Login with Google"** — 사용자 anchor 운영 가능성 검증 | T4 | 핵심 |
| N4-03 | **macOS Keychain `cli_auth_credentials_store="keyring"`** — Codex 토큰 plaintext 회피 | T3 | 보안 강화 |
| N4-04 | **`OPENAI_API_KEY` / `CODEX_API_KEY` / `GEMINI_API_KEY` / `GOOGLE_API_KEY` / `GOOGLE_GENAI_USE_VERTEXAI` 환경변수 unset 의무** — silent API 키 폴백 차단 | T3, T4, T7 | 런타임 강제 |
| N4-05 | **`safe_codex.sh` / `safe_gemini.sh` 래퍼** — exit 2 (env 발견) / exit 10 (graceful skip → Claude-only). Hook 레벨 강제 | T7 | 런타임 강제 |
| N4-06 | **`block_destructive_commands.py`에 `export *_API_KEY=` 패턴 차단 추가** — agent emit 시 차단 | T3, T7 | Hook 확장 |
| N4-07 | **MCP archived 7개 (postgres/sqlite/github/slack/brave-search/puppeteer/gdrive 등) 보안 보증 없음 → 직접 사용 금지** | T1 | 채택 매트릭스 변경 |
| N4-08 | **stdio MCP 운영 위험** (#15945 16h hang / #35287 init hang / #40207 SIGTERM / #44006 무한 hang) — 커스텀 서버 5s init + 30s tool timeout | T1 | 운영 메커니즘 |
| N4-09 | **`regulatory-pdf-citation` 커스텀 MCP 신규 개발 필수** — off-the-shelf MCP 모두 (page, bbox) provenance 미보존 | T1 | 신규 개발 |
| N4-10 | **`skim-deeplink` 커스텀 MCP** (~40 lines) — `skim:///abs#page=N&search=q` builder | T1 | 신규 개발 |
| N4-11 | **Skim.app `skim://` URL scheme이 macOS 유일 안정 per-page deep-link** — Preview 미지원 | T1, T2 | 인용 인프라 |
| N4-12 | **PyMuPDF 1.26 AGPL-3.0** — 상업 배포 시 라이선스 영향. mutool subprocess 패턴 우회 | T2 | 라이선스 박제 |
| N4-13 | **Apple Vision OCR via Shortcuts CLI** — Korean 80ms/page on M-series, Tesseract 우위 | T2, T8 | OCR 옵션 |
| N4-14 | **launchd `LimitLoadToSessionType: Aqua`** — AppleScript GUI 자동화 필수, 데몬은 errAEEventNotPermitted -1743 | T2 | 운영 함정 |
| N4-15 | **Wayback Machine SPN 동기 호출 = 인용 보험 정책** — 모든 cited live URL을 retrieval 시점 영구 동결 | T5 | 인용 보험 |
| N4-16 | **USP-NF / Ph.Eur EDQM은 LOCAL-BLOCKED** (online-only 구독, redistribution 금지). user-supplied PDF first-class input | T5, T8 | 약전 입력 채널 |
| N4-17 | **eCFR XML > HTML** — 구조화 hierarchical paragraph 단위 deep-link. `versioner/v1/versions/title-21.json` 역사 XML | T5, T8 | 인용 deep-link 강화 |
| N4-18 | **MFDS data.mfds.go.kr OpenAPI** (KOGL Type 1, 10k req/day) — Korean session/encoding 우회 (정형 데이터) | T5, T8 | 한국 데이터 채널 |
| N4-19 | **Apple Silicon 함정**: pdftk-java(Temurin arm64 ✓), legacy pdftk C++ ✗, pdf2htmlEX 비호환 | T2 | 환경 구축 |
| N4-20 | **macOS TCC 권한 (Accessibility/Automation)** — AppleScript GUI 자동화 사전 승인 의무 | T2, T8 | 환경 구축 |
| N4-21 | **5 state surfaces YAML 물리적 분리** (question/corpus/evidence/archive/trend) — 쓰기 cadence별 독립 lock | T6 | SOT 아키텍처 |
| N4-22 | **Evidence chain SQLite WAL + JSONL mirror** — joinable replay + crash-survivable ground truth | T6 | audit 인프라 |
| N4-23 | **Decorrelated jitter retry 공식** `min(cap, U(base, prev*3))` (AWS Brooker 2015) | T7 | 신뢰성 patterns |
| N4-24 | **Hystrix 3-state circuit breaker** (CLOSED/OPEN/HALF_OPEN) 파일 기반 + flock | T7 | 신뢰성 patterns |
| N4-25 | **per-step timeout budget** (Google SRE ch.22) | T7 | 신뢰성 patterns |
| N4-26 | **Tripwire `severity=HIGH AND outcome=answered_with_banner`** — 구조상 불가능 조합 = reliability bug 신호 | T7 | audit 알람 |
| N4-27 | **21 CFR Part 11 §11.10(e) hash chain audit** — `prev_hash + payload` SHA256 또는 sigstore/cosign | T8 | Compliance 의무 |
| N4-28 | **GDPR Art. 25 Privacy by Design** PII scrubber default-on + Art. 30 records of processing | T8 | Compliance 의무 |
| N4-29 | **ALCOA+ (Attributable/Legible/Contemporaneous/Original/Accurate + Complete/Consistent/Enduring/Available)** | T8 | Compliance 의무 |
| N4-30 | **PIPA Art. 28-8** (Korean cross-border consent) — 한국 client data + OpenAI/Google US infra 조합 시 적용 | T8 | Compliance 영향 |
| N4-31 | **Notion as SOT for client SOP** 결론: API version history 비공개 → Part 11 audit 불가 → working drafts only | T8 | 채택 매트릭스 |
| N4-32 | **Google ToS 명시 위반 케이스**: 제3자 OAuth 토큰 프록시 (OpenClaw 등) | T4 | BLOCKED 박제 |
| N4-33 | **OpenAI ToS gray zone**: Claude Code → Codex CLI Bash 호출. Bash subprocess 형태는 ToS 명시 금지 *외*이지만 사용자 License 확약 필요 (Q-ω-A) | T3, T8 | 사용자 결정 |
| N4-34 | **Gemini Code Assist 1k/day free, AI Pro 1.5k/day, Ultra 2k/day** — 자동 감지 (구독 좌석) | T4 | 쿼터 운영 |
| N4-35 | **Codex CLI 가격 모델 2026-04-02 token-based migration** — Pro 20x ($100, 2x 프로모 ~2026-05-31) | T3 | 라이선스 박제 |

---

## 4. 충돌 해소 패턴

본 4차의 충돌(CF4-01 ~ CF4-06) 6건 *모두* 다음 두 패턴 중 하나로 해소:

**패턴 A — Anchor 강화** (CF4-01, CF4-02): 이전 라운드의 *대안 권고*가 사용자 새 anchor에 의해 폐기. round-05+에서는 anchor만 적용.

**패턴 B — 단계 도입 / Deepening** (CF4-03, CF4-04, CF4-05, CF4-06): 이전 라운드는 *논리적/추상적*, 4차는 *물리적/구체적*. 둘 다 보존하며 4차가 enrichment.

→ round-03 conflicts-with-round-01-and-02.md의 패턴(양립 또는 단계 도입)과 동일.

---

## 5. 1·2·3차 누적 미해결 + 4차 신규 미해결 누적

이전 라운드 미해결 그대로 보존 (round-01·02·03 README 참조):
- round-01 Q-α(부분), Q-γ, Q-δ, Q-ε, Q-ζ — 5건
- round-02 Q-η ~ Q-ρ — 11건
- round-03 Q-σ ~ Q-ψ + Q-λ — 7건

4차 신규: Q-ω-A ~ Q-ω-K (B/H 결번 → A/C/D/E/F/G/I/J/K = 9건). 본 cross-cutting에서 Q-ω-H "인용 provenance"는 self-validation §역방향에서 식별, open-questions에 추가됨.

**누적 미해결 총 30+건** — PRD 본문 작성 전 *최소 P0 3건 (Q-α / Q-ω-A / Q-ω-J)* 닫혀야 함.
