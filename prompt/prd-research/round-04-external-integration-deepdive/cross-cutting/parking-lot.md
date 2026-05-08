---
type: cross-cutting
analysis-kind: parking-lot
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
total-raw: 70  # 8 teammate raw parking lot 합산
total-categorized: 52  # 카테고리 통합 후 (중복 제거)
purpose: "본 라운드 범위 외이지만 발견된 사항. 종합·후속 라운드 입력."
---

# round-04 — Parking Lot (8 teammate 통합)

본 라운드는 PHASE 1만 실행 (10 sub-Branch 변형 8). PHASE 2(토론)·PHASE 3(시나리오)·PHASE 4(통합) 미실행. 이하는 *현재 Branch 범위를 넘어선* 발견.

---

## A. MCP 생태계 확장 (T1 §7)

| # | 항목 | 후속 검토 트리거 |
|---|---|---|
| A-1 | Claude Code as MCP server (`claude mcp serve`) — claude.ai connector에 위임 | 별도 클라우드 배포 결정 시 |
| A-2 | `headersHelper` 동적 인증 — 회사 LIMS / eCTD validator 래핑 | 회사 내부 시스템 통합 결정 시 (Q-ω-E 답변 후) |
| A-3 | MCP Channels (`--channels`) push 알림 — 규제 update RSS → 세션 inject | Hook + SOT 패턴이 부족할 때 |
| A-4 | Managed MCP (`/Library/Application Support/ClaudeCode/managed-mcp.json`) IT-admin lockdown | 회사 워크스테이션 배포 결정 시 |
| A-5 | MCP Registry (registry.modelcontextprotocol.io v0) 프로그램 검색 | 새 도메인 MCP 주기적 발견 |
| A-6 | RAGFlow + MCP, pulsemcp.com 디렉터리 (~13,500 listings) | 정기 brain-storm |
| A-7 | eCTD validator MCP — 공개 없음, 커스텀 빌드 기회 | scope 확장 시 |
| A-8 | `@playwright/cli` (early 2026) 비-MCP 4× 토큰 절감 | 브라우저 자동화 bottleneck 시 |
| A-9 | MCP 도구 description 2KB 한도 — 커스텀 인용 서버 *terse* 작성 | 커스텀 MCP 개발 시 |
| A-10 | `query_workflow.py` SOT schema validation 통합 — 인용 카드 JSON schema-validatable | 커스텀 MCP 통합 시 |

## B. macOS 깊이 활용 (T2 §5)

| # | 항목 | 후속 검토 트리거 |
|---|---|---|
| B-1 | Spotlight metadata as corpus index (`.mdimporter` plugin) — 무료 인덱싱 | 별도 vector store 부담 시 |
| B-2 | Apple Vision OCR via Shortcuts CLI — 80ms/page on M-series | OCR 성능 bottleneck 시 |
| B-3 | `vision-cli` Swift wrapper — per-character bbox | 인용 정확도 추가 강화 시 |
| B-4 | `sqlite-vec` 단일 파일 임베딩 — 별도 vector DB 프로세스 회피 | 임베딩 인프라 단순화 시 |
| B-5 | Skim `displayline` line-level deep-link | 페이지보다 정밀한 인용 필요 시 |
| B-6 | `pdfgrep` Hook-side verbatim quote 검증 | 인용 환각 추가 가드 |
| B-7 | `mdls` Spotlight attribute dump → 인용 카드 UI 메타 | 메타 풍부화 |
| B-8 | launchd `LaunchEvents` (FSEvents trigger) — fswatch 데몬 대체 | CPU footprint 절감 |
| B-9 | MCP vs CLI decision: 5+ calls/turn 시 PyMuPDF MCP 래핑이 120ms cold-start 절감 | 인용 호출 빈도 측정 후 |

## C. 구독 CLI 확장 (T3·T4)

| # | 항목 | 후속 검토 트리거 |
|---|---|---|
| C-1 | OAuth 토큰 30일 dormant 후 자동 알림 — UserPromptSubmit hook detect "Codex auth issue" pattern, surface `codex login` reminder *without* offering API-key fallback | 운영 30일+ |
| C-2 | Codex MCP server (`codex mcp-server`) stateful multi-turn — second-opinion review 컨텍스트 비용 절감 | review 단계 성능 측정 후 |
| C-3 | Gemini sandbox `SANDBOX_FLAGS` env 커스터마이즈 — Seatbelt 규칙 추가 | macOS 보안 강화 결정 시 |
| C-4 | `codex exec resume --last "..."` — 이전 세션 follow-up | multi-turn workflow 도입 시 |
| C-5 | `--output-schema` JSON-schema-compliant 출력 — citation 추출 강제 | 인용 자동 추출 자동화 시 |
| C-6 | Pro 20x $100 promo (~2026-05-31) — 2x 보너스 — 라이선스 결정 영향 | 라이선스 갱신 시점 |

## D. 공공 데이터 소스 확장 (T5·T8)

| # | 항목 | 후속 검토 트리거 |
|---|---|---|
| D-1 | EPO Espacenet OPS — 무료 4 GB/month, 등록 필요 — 특허 트렌드 신호 | IP/특허 컨설팅 scope 확장 |
| D-2 | USPTO PatentsView — 무료 JSON, 키 불필요 — vaccine adjuvant 필링 leading indicator | IP scope |
| D-3 | KIPRIS — 한국 특허 — 한국어 인터페이스 | Korean IP scope |
| D-4 | SEC EDGAR full-text (`efts.sec.gov/LATEST/search-index`) — 무료, 키 불필요 | biopharma trend signals 강화 |
| D-5 | EU CTR (euclinicaltrials.eu) 2023 EudraCT 대체 / Japan jRCT | 임상시험 글로벌 스코프 |
| D-6 | WHO PQ (Prequalification) database — 신흥시장 vaccine | 신흥시장 컨설팅 시 |
| D-7 | PIC/S GMP Guide alignment with EU GMP — 많은 APAC regulators (KR/JP/SG) PIC/S 직접 인용 | APAC scope |
| D-8 | ASTM E2500 (verification) + ICH Q12 (lifecycle management) — 신규, 종종 누락 | 최신 규제 추적 |
| D-9 | EMA PRIME / FDA Breakthrough Designation 트래커 — consulting trend signals | 트렌드 강화 |
| D-10 | Conference proceedings (PDA TR / ISPE Baseline / BIO) — paywalled — org-licensed 라이브러리 + SQLite FTS5 | 라이선스 좌석 답변 후 |
| D-11 | Pharmacopoeia user-supplied PDF 라이브러리 indexed locally — 워터마크 위반 검증 절차 | 약전 좌석 답변 후 |

## E. 데이터 흐름·SOT 확장 (T6 §7)

| # | 항목 | 후속 검토 트리거 |
|---|---|---|
| E-1 | CRDT (Yjs/Automerge) over file-watching — multi-user concurrent SOT | 다중 사용자 / 다중 Mac sync 결정 시 |
| E-2 | Event sourcing (immutable event log → SOT projection) | "what did we believe on day X?" compliance 요구 시 |
| E-3 | DuckDB / Parquet 분석 — 수백만 인용 query | 누적 deliverable 5+ 년 후 |
| E-4 | watchman vs raw fswatch — 10k+ 파일 인박스 | 코퍼스 규모 폭증 시 |
| E-5 | kqueue 직접 — 커스텀 file-watcher 데몬 | 특수 monitoring 요구 |
| E-6 | Spotlight `mdimport`/`mdfind` FTS — Finder 내 검색 | OS-level 검색 요구 |
| E-7 | WebSocket bidirectional MCP for Telegram — >5s 지연 회피 | 사용자 알림 latency 불만 시 |
| E-8 | Bounded queue backpressure — 자동 upstream 1000s/sec dump 대비 | 자동화 upstream 도입 시 |
| E-9 | APFS `tmutil localsnapshot` — 전 볼륨 스냅샷 | DR 리허설 |
| E-10 | Cross-machine sync (iCloud Drive vs syncthing) | 2-Mac workflow |
| E-11 | LittleSnitch network-egress firewall 규칙 per-channel | compliance audit egress proof |

## F. 신뢰성·폴백 확장 (T7 §7)

| # | 항목 | 후속 검토 트리거 |
|---|---|---|
| F-1 | SLO 정의 — 30일 MTBF 데이터 후 | 운영 30일+ |
| F-2 | Chaos 엔지니어링 harness — 주기적 실패 주입 (pdftotext segfault, eCFR 503, codex unauthorized, FAISS 손상) | reliability 검증 강화 |
| F-3 | Differential citation 검증 — pymupdf vs pdfplumber pixel-hash 비교 | 인용 정확도 추가 가드 |
| F-4 | 3-way model agreement (Claude+Codex+Gemini) HIGH 인용에 ≥2-of-3 동의 강제 | 라이선스 좌석 모두 보유 시 |
| F-5 | Wayback freshness window 정책 per-source — CFR vs FDA WLs 다른 갱신 cadence | 운영 데이터 축적 후 |
| F-6 | Multi-session lockfile daemon — 여러 Claude Code 세션 어드바이저리 | 동시 세션 사용 시 |
| F-7 | FileVault-only `failures.ndjson` + per-line PII redaction | 보안 강화 |
| F-8 | 알림 dedup — Telegram 성공-after-retry + Gmail 동시 발송 시 중복 방지 | 알림 운영 30일+ |
| F-9 | Embedding model upgrade detection — 모델 버전 mismatch silent wrong neighbors | 임베딩 모델 교체 시 |

## G. 사각지대·미커버 (T8 §6 + cross-cutting/self-validation-3layer §역방향)

| # | 항목 | 후속 검토 트리거 |
|---|---|---|
| G-1 | Apple Intelligence on-device LLM (macOS 15.1+) — PII scrubber zero-cost. M-series 필요 | OS 15.1+ 설치 후 |
| G-2 | macOS Vision `VNRecognizeTextRequest` Korean OCR — 경쟁력 있음 | OCR 품질 비교 후 |
| G-3 | iCloud Keychain iOS 공유 — FaceID 두-사람 룰 (agent → Telegram → user FaceID approve → proceed) | 보안 강화 결정 시 |
| G-4 | Shortcuts as MCP-adjacent — ~600 system actions (Calendar/Reminders/Mail/Files/Vision) TCC 사전 승인 | OS 통합 강화 |
| G-5 | launchd vs cron — macOS deprecated cron | LaunchAgent 채택 (이미 권고됨) |
| G-6 | `pmset` Power Nap + `caffeinate -i -t <s>` | long-running 작업 시 |
| G-7 | DocC-style citation indexing (Apple symbol-graph format) | 추후 citation graph 강화 |
| G-8 | Sigstore/cosign deliverable signing — 클라이언트 서명 DOCX bundle | 클라이언트 deliverable 보안 |
| G-9 | Patent → trend signal arbitrage (EPO + USPTO) | trend 깊이 강화 |
| G-10 | WHO PQ vaccines | 신흥시장 |
| G-11 | PIC/S APAC alignment | APAC scope |
| G-12 | ASTM E2500 + ICH Q12 | 최신 규제 |
| G-13 | EMA PRIME / FDA Breakthrough trackers | trend |
| G-14 | **Notion as SOT 결론**: Part 11 audit 불가 → working drafts only, controlled documents NO | 클라이언트 SOP scope 결정 |
| G-15 | Voice dictation (whisper.cpp `ggml-large-v3-turbo` / macOS Speech) — GMP walk-down notes | 사이트 방문 컨설팅 |
| G-16 | 1Password (`op` CLI biometric) / Bitwarden (`bw` open-source) — credential rotation | 보안 강화 |
| G-17 | Time Machine + git lfs 통합 — 인덱스 desync — `.git` 제외 + remote 의존 | 백업 전략 결정 |
| G-18 | iCloud Drive sync conflicts (`.icloud` placeholder) | iCloud Drive 사용 시 |

## H. self-validation-3층위에서 식별된 미커버 (총 10 카테고리)

| # | 항목 |
|---|---|
| H-1 | Claude Code → Anthropic API 자체의 retry/quota 패턴 (round-04는 OpenAI/Gemini만 다룸) |
| H-2 | Claude Opus 4.7 [1m] 컨텍스트 한도 — corpus 1M 초과 시 split 전략 |
| H-3 | Telegram MCP **inbound** — 사용자 follow-up 질문 어떻게 세션 inject |
| H-4 | Email **inbound** (Gmail MCP, 자동 답변) — 컨설팅 use case |
| H-5 | iMessage / SMS 통합 |
| H-6 | Microsoft 365 (SharePoint/Teams/OneDrive) |
| H-7 | Google Workspace 직접 (Docs/Sheets/Drive — Gmail/Calendar 제외) |
| H-8 | Confluence |
| H-9 | LIMS / eCTD validator / ERP / VPN/SSO (Okta/ADFS/Azure AD) |
| H-10 | Zapier / Make.com / n8n / Apple Shortcuts as integration channel |
| H-11 | Sentry MCP / macOS Notification Center / Screen Time |
| H-12 | 비용 추적 dashboard 구현 (Codex 5h burn-down, Gemini daily) |
| H-13 | 모델 판올림 자동화 (Codex `gpt-5.x` / Gemini 2.5/3.x 추적) |
| H-14 | CI/CD — Hooks git sync, two-machine 사용자 |
| H-15 | DR — Time Machine + git lfs / 클라우드 backup BAA / cross-region |

---

## 우선순위 — 후속 라운드 트리거 후보

| 우선 | 카테고리 | 라운드 후보 |
|---|---|---|
| **P0** | C, F, G-14 (Codex 30일 dormant alert / 3-way agreement / Notion 결론) | round-05 PHASE 2 토론 또는 사용자 입력 (Q-ω) |
| **P1** | D-1~D-11 (공공 데이터 소스 확장 — 특허/SEC/임상/약전/conference) | round-N 도메인 입력 (Q-α 답변 후) |
| **P1** | H-3~H-5 (양방향 inbound 채널) | round-N inbound 입력 라운드 |
| **P2** | A, B, E (MCP / macOS / 데이터 흐름 깊이) | round-N+ 인프라 강화 |
| **P3** | F-1~F-9 (운영 30일+ 후 SLO·chaos·dedup) | 운영 데이터 축적 후 |
