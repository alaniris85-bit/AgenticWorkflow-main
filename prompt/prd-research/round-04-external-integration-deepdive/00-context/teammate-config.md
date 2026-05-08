---
type: context
context-kind: teammate-config
round: round-04
created: 2026-04-28
purpose: 8 teammate에게 부여한 Agent prompt 원문 박제 (재현성)
---

# round-04 — 8 Teammate Agent Prompt 원문

각 teammate는 Claude Agent tool로 별도 컨텍스트에서 병렬 실행. 본 파일은 **각 teammate에게 전달된 prompt 원문**을 박제하여 재현성을 보장한다.

공통 hard constraints (모든 teammate prompt에 포함):
1. **Quality first**: depth/breadth/accuracy over speed/tokens. Real implementation patterns, official docs.
2. **Local-only**: tag every option [LOCAL-OK / LOCAL-PARTIAL / LOCAL-BLOCKED] with rationale.
3. **OpenAI/Gemini fixed rule (NEW)**: User has *subscriptions*. API-key-based access = BLOCKED. CLI subscription auth (Sign in with ChatGPT / Login with Google) = preferred path.

---

## Teammate 1 — MCP Server Specialist

**Domain**: vaccine/bio QA AI consulting agent (R&D QA, GMP QA, RA CMC), local Mac (Darwin), regulatory PDF citation system.

**Investigation**:
- Branch A — Rich ecosystem: existing MCP servers (filesystem/fetch/brave-search/sqlite/postgres/git/playwright/github/slack/gmail/notion/telegram). Maturity, Claude Code compatibility, real connection method, conflict patterns, auth model. Use WebFetch on docs.anthropic.com/claude-code/mcp + modelcontextprotocol.io.
- Branch B — Minimal + custom: which MCP servers are *truly* necessary (not replaceable by Bash/Hooks/built-ins)? Custom MCP candidates (regulatory PDF citation server, eCFR fetch server, Skim deep-link server). MCP SDK Python vs TypeScript trade-offs.

**Output sections**: domain-fit MCP table, auth models, custom MCP candidates with JSON schemas, configuration mechanics, failure modes, parking lot.

---

## Teammate 2 — Local Tool Integration Expert

**Domain**: macOS local CLI tools that Claude Code invokes (via Bash/Hooks) for vaccine/bio QA citation system. macOS-specific (M-series vs Intel), Apple Silicon vs Rosetta.

**Investigation** (combine Branch 2.1 heavy + 2.2 light):
- Domain-critical: PyMuPDF/pdftk-java/qpdf/mupdf/poppler/ImageMagick, Skim.app + skimnotes + skim:// URL scheme, Preview.app AppleScript, mdfind, Playwright/Puppeteer, fswatch/watchman/launchd, jq/yq/miller/csvkit/pandoc, sqlite3/duckdb/ripgrep/fd
- Claude Code integration paths: Bash subprocess, Hooks (PreToolUse/PostToolUse/Stop), file-watch + Hook trigger pattern

**Output**: tool inventory, 3 concrete pipeline patterns (PDF→PNG+bbox+Skim deep-link / fswatch→reindex / AppleScript→Preview capture), heavy vs light decision matrix, macOS-specific gotchas (notarization, SIP, TCC, Apple Silicon), parking lot.

---

## Teammate 3 — OpenAI Subscription CLI Specialist (DOMAIN CRITICAL)

**Hard Rule (verbatim)**: API-key-based access is FORBIDDEN. Claude Code CLI must invoke OpenAI through user's subscription account, authenticated inside CLI (OAuth/login flow).

**Investigation** (use WebSearch + WebFetch on official sources):
- OpenAI Codex CLI (`@openai/codex`, openai/codex) — Sign in with ChatGPT (subscription OAuth), supported plans, auth flow (device-code OAuth/PKCE), token storage (~/.codex/auth.json or Keychain), rate limits/usage quotas under subscription, headless mode flags, JSON output mode
- Alternative subscription-CLI tools (chatgpt-cli, revChatGPT, openai-chat-api) — assess legitimacy and ToS risk
- BLOCKED list: openai Python SDK, LangChain/LiteLLM, Azure OpenAI
- Concrete invocation patterns from Claude Code
- Constraints/limits/ToS, audit logging
- 2026-04-27 currency check

**Output**: TL;DR table, Codex CLI deep-dive, alternatives ranked, BLOCKED list, failure modes & fallbacks, PRD reflection points.

---

## Teammate 4 — Gemini Subscription CLI Specialist (DOMAIN CRITICAL)

**Hard Rule (verbatim)**: API-key-based access is FORBIDDEN. Must use subscription auth (Google OAuth login).

**Investigation** (use WebSearch + WebFetch):
- Google Gemini CLI (github.com/google-gemini/gemini-cli) — auth modes (Login with Google free Code Assist for Individuals / API key / Vertex AI), confirm Login with Google = subscription path, paid Google AI Pro/Ultra detection, OAuth flow, token storage, Node version requirement
- Headless invocation: `-p`/`--prompt`, `--output-format json`/`stream-json`, `--model`, `--include-directories`, `--yolo`, `--approval-mode`, `--sandbox`, stdin pipe, exit codes
- Domain value: 1M+ context, Google Search grounding, multimodal — vs Claude
- BLOCKED list: google-genai SDK, GOOGLE_API_KEY, Vertex AI, GOOGLE_GENAI_USE_VERTEXAI, third-party token proxies (explicitly prohibited by Google ToS)
- Failure modes: quota, OAuth, network, ToS edge

**Output**: TL;DR table, Gemini CLI deep-dive, domain value vs Claude, BLOCKED list, failure modes, PRD reflection points.

---

## Teammate 5 — Public Data Source Connector

**Domain**: regulatory + industry-trend public data sources with **page-accurate citation hyperlinks**.

**Investigation** (WebSearch + WebFetch on official portals):
- A. Regulatory primary US: openFDA API, eCFR.gov, regulations.gov v4, FDA Guidance Documents portal, Drugs@FDA
- B. Regulatory primary EU: EMA EPARs, EUR-Lex CELEX, EudraLex Vol 4 (GMP), EMA Open Data
- C. Korea MFDS: data.mfds.go.kr OpenAPI, nedrug 의약품안전나라, MFDS notices
- D. International: ICH Q/E/S/M-series, PIC/S, WHO TRS/Prequalification
- E. Pharmacopoeias paywalled: USP-NF Online, Ph.Eur EDQM, JP English
- F. Industry trend: PubMed E-utilities, ClinicalTrials.gov v2, Endpoints/STAT/Fierce, PubChem/ChEMBL/DrugBank, Wayback Machine
- G. Korean industry: BRIC, BioSpectator, HitNews

**Per-source schema**: official endpoint, auth model (none/key/OAuth/paid/scrape), rate limits, citation deep-link pattern, LOCAL-* tag + reason, caching strategy + legality, failure mode.

**Critical sub-investigation**: citation deep-linking — `#page=N` anchor support per PDF source.

**Output**: master source table (~25), Top 5 deep-link winners, Top 5 pain points, recommended local-cache architecture, ToS/legality notes per source, PRD reflection points.

---

## Teammate 6 — Data Flow Architect

**Domain context**: local Mac, Claude Code host. Inputs: regulatory PDFs, user questions, industry feeds. Processing: PDF parse, embed, RAG retrieve, citation verify, model invoke. Outputs: answer markdown w/ page-image embeds + Skim deep-link, Telegram/Gmail notification, audit archive.

**Hard constraints**: quality first, local-only tagging, **auditability** — every output reproducible, evidence chain preserved.

**Investigation**:
- Real-time patterns: MCP stdio streaming, file watch, stdin/stdout pipe, WebSocket/SSE, push notifications
- Batch patterns: input→process→output folder atomic move, state files, daily/weekly cron via launchd, replay from checkpoint, idempotency
- Data formats: JSONL, YAML, Markdown, SQLite (queryable), Parquet/duckdb, PNG (lossless), PDF + sha256
- Reliability primitives: atomic write (tmp→fsync→rename), file locks (flock cross-process on macOS APFS), idempotency, backpressure, order, checkpointing
- SOT discipline: project's "single-writer" rule (Orchestrator writes, parallel agents read), 5 state surfaces (question/corpus/evidence/archive/trend)
- macOS gotchas: APFS clone (cp -c), Spotlight, kqueue vs FSEvents, sandbox/permissions
- Evidence chain (DOMAIN CRITICAL): per-output schema (regulation_doc_path, sha256, version_tag, page_number, bbox, quoted_text_NFC, page_image_path, page_image_highlighted_path, deep_link_url, verifier_status, model invocation log, prompt_hash, response_hash, tool calls)

**Output**: real-time vs batch decision matrix per operation, 3 mermaid flow diagrams, atomic write & lock patterns (POSIX bash for macOS APFS), SOT schema sketch (YAML), evidence-chain schema (SQLite DDL), failure & resume patterns, parking lot.

---

## Teammate 7 — Reliability & Fallback Engineer

**Domain context**: vaccine/bio QA — wrong citation can mislead regulatory submissions. Citation accuracy non-negotiable. Fail-fast for citation. Graceful for trend.

**Hard constraints**: quality first, local-only, **OpenAI/Gemini subscription-CLI rule** (failure of those CLIs must NOT silently fall back to API-key mode).

**Investigation**:
- Per-integration failure mode catalog (failure mode, detection signal, severity for QA correctness HIGH/MED/LOW)
- Strategy assignment per integration (fail-fast vs graceful, rationale)
- Concrete patterns: circuit breaker (3-state Hystrix), retry with exponential backoff + decorrelated jitter, timeout budgeting, idempotency on retry, bulkhead, health probe
- Audit/notification on failure: PostToolUse failure hook, NDJSON logging, replay from checkpoint
- Fallback chains (concrete, ranked) for top 10 domain operations
- Disaster scenarios: macOS reboot, APFS corruption, sleep, network change, Claude Code crash

**Output**: failure mode catalog, strategy decision matrix, patterns library (shell+Python), fallback chain ranked lists, disaster recovery playbooks, auditability requirements (NDJSON schema), parking lot.

---

## Teammate 8 — Adversarial Coverage Auditor

**Mandate**: find what other 7 teammates miss in external-integration axis.

**Investigation areas**:
1. Integration axes nobody covers: notification & inbound (Telegram/Gmail/iMessage/Slack), Calendar, document collaboration (Notion/Google Docs/M365/iCloud), reference managers (Zotero/Mendeley/EndNote), internal corporate systems, voice/dictation (macOS Speech, Whisper.cpp), print/export (pandoc/weasyprint/Word), diagram tools (Mermaid/PlantUML/draw.io), version control archive (git/git-lfs), OCR (macOS Vision/Tesseract/PDFKit), translation (DeepL/Google Translate)
2. Authentication models: macOS Keychain via security CLI, 1Password/Bitwarden CLI, TouchID/FaceID, sandbox & TCC permissions, OAuth refresh token storage location
3. Subscription-CLI rule edge cases: subscription lapse mid-session, multi-account, family-sharing, geographic rate-limit differences, ToS edge for programmatic CLI
4. Citation/regulatory blind spots: multi-version regulation tracking, cross-reference chains (ICH→CFR→EudraLex graph DB), Korean MFDS translation, internal company SOPs, Pharmacopoeia paywall paths, Patent databases (Espacenet, Google Patents)
5. Industry trend blind spots: conference proceedings (BIO/ISPE/PDA), SEC EDGAR, patent filings, EU CTR/jRCT
6. Failure modes Reliability teammate may miss: Apple ID lockout, Time Machine restore, iCloud sync conflict, time-zone drift, DST boundary
7. PRD compliance gaps: logging retention, PII in regulatory text, GDPR/HIPAA, audit log integrity (hash chain)
8. Cross-teammate conflicts to anticipate

**Output**: missing axes table, specific blind spots ranked, adversarial questions to user, predicted teammate conflicts with PRD resolution, PRD compliance gaps, parking lot.

---

# 실행 메모

- 8 teammate 모두 Claude `Agent` tool로 단일 메시지 multi-tool-use 병렬 launch
- Subagent type: 7개는 `general-purpose`, T8은 `fact-checker` (1차 시도 실패 후 재실행 시 `general-purpose`로 변경)
- Teammate 1·5·8: 1차 launch 시 사용자 계정 레이트리밋으로 부분/실패 출력 → 재실행으로 정상 출력 확보. 사실 박제: `cross-cutting/framework-deviation.md` §재실행-incident.
- Knowledge cutoff 명시 (Claude Opus 4.7 [1m] = 2026-01) — 2026-04-28 시점 일부 정보(Codex CLI 가격 모델, Gemini 쿼터)는 변동성 표기됨.
