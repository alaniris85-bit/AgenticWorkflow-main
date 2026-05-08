---
type: raw
round: round-04
created: 2026-04-28
teammate-id: 8
teammate-role: adversarial-coverage-auditor
agent-id: a6dbfb6c8387f662c  # 재실행 후 정상 출력 (1차 launch는 a256c873cdbdd4e89, 레이트리밋)
assumption-axis: "외부 연동 — 사각지대 적대적 점검 (framework PHASE 4 별도 teammate화, round-03 동일 패턴)"
original-prompt-ref: 00-context/teammate-config.md#teammate-8
sources-count: 0  # 본 teammate는 갭 식별 — 외부 인용 카운트 부적용
local-execution-conflict: true
local-execution-note: "사각지대 식별 — 일부 항목(SharePoint/iCloud/Apple Family Sharing)은 LOCAL-BLOCKED 가능성 박제. 21 CFR Part 11 / GDPR / HIPAA / KOPIA Art. 28-8 준수 갭 박제."
local-execution-tag-counts: { ok: 0, partial: 0, blocked: 0 }  # 갭 식별 — 카운트 부적용
cli-subscription-compliance: ok-edge-case-survey  # 본 teammate가 사용자 anchor의 *경계 사례*를 식별 (lapse, multi-account, family-sharing, geo, ToS edge)
retry-incident: true
retry-note: "1차 launch (agent a256c873cdbdd4e89, fact-checker subagent) 45599ms·10 tool 사용 후 즉시 레이트리밋 'You've hit your limit'. 2026-04-28 재실행 (agent a6dbfb6c8387f662c, general-purpose subagent로 변경)으로 정상 출력 확보."
---

# Teammate 8: Adversarial Coverage Auditor

**Mandate:** Find what Teammates 1-7 missed in the external-integration axis for vaccine/bio QA AI consulting on local Mac with subscription-CLI constraint.

---

## 1. Missing Axes Table

| # | Axis | Not Covered By | Severity | Recommendation |
|---|------|---------------|----------|----------------|
| 1 | **OCR for scanned MFDS PDFs** | T1-T7 (T5 Reg sources assumes machine-readable) | **HIGH** | macOS Vision framework via `shortcuts run` or `vision-cli`; fallback Tesseract 5.x with `kor+eng` traineddata. Critical: 식약처 older notices (pre-2015) are scanned images. |
| 2 | **Korean MFDS translation pipeline** | T5 (cites sources) + T4 (Gemini CLI) — neither defines bridge | **HIGH** | DeepL Pro web (subscription) via Playwright MCP, OR `deepl-cli` (community wrapper), OR Gemini CLI as translator. Must preserve regulatory clause numbering. |
| 3 | **macOS Keychain for token storage** | T7 Reliability (assumes filesystem) | **HIGH** | `security add-generic-password -s "claude-codex-token" -a $USER -w` — never plaintext. OAuth refresh tokens for Codex/Gemini CLIs live in `~/.codex/auth.json` / `~/.gemini/oauth_creds.json` by default — must audit. |
| 4 | **Citation graph (ICH↔CFR↔EudraLex)** | T5 (lists sources, no graph) | **HIGH** | SQLite + recursive CTE, or DuckDB. ICH Q9(R1) → 21 CFR 211.22 → EudraLex Vol 4 Annex 11 §4 — these chains are the consulting deliverable. |
| 5 | **Multi-version regulation diff** | T5, T6 Data flow | **HIGH** | git-lfs repo of regulation snapshots; `git diff --word-diff` on CFR text. eCFR.gov has historical XML at `/api/versioner/v1/versions/title-21.json`. |
| 6 | **Audit log integrity (tamper-evidence)** | T7 Reliability | **HIGH** | Hash chain (each entry = SHA256(prev_hash + payload)), or sigstore/cosign. PRD likely requires 21 CFR Part 11 §11.10(e) audit trails. |
| 7 | **Calendar — regulatory deadline tracking** | None | **MED** | Apple Calendar via `osascript`/EventKit, Google Calendar MCP. PMTA/IND/BLA submission cycles, FDA inspection 483 response = 15 business days. |
| 8 | **Reference manager (Zotero)** | None | **MED** | Zotero local SQLite at `~/Zotero/zotero.sqlite` + Better BibTeX. Zotero Connector + `zotero://` URL scheme. Mendeley deprecated desktop in 2022 — avoid. |
| 9 | **Pharmacopoeia paywalls (USP-NF, Ph.Eur, JP)** | T5 | **MED** | USP-NF Online subscription is per-seat, no API. Ph.Eur EDQM has subscription-only. Document workaround: organization-licensed PDF library indexed locally. |
| 10 | **Pandoc / WeasyPrint export** | T6 Data flow (assumes Markdown) | **MED** | `pandoc -f markdown -t docx --reference-doc=qa-template.docx`. WeasyPrint for PDF/A-3 (regulated industry archival format). |
| 11 | **Mermaid/PlantUML rendering** | None | MED | `mmdc` (mermaid-cli), `plantuml.jar`. CLAUDE.md says "Mermaid 다이어그램 선호" — need render path for client deliverables. |
| 12 | **macOS TCC permissions** | T7 | **MED** | Full Disk Access for Calendar/Contacts/Reminders databases; Automation permissions for AppleScript. `tccutil reset` only on dev. |
| 13 | **Patent DBs (Espacenet, Google Patents, KIPRIS)** | T5 (regulatory only, not IP) | **MED** | EPO OPS API has free tier (no key needed up to 4 GB/month — but requires registration). Google Patents has no official API; scrape via Playwright MCP. KIPRIS for Korean patents. |
| 14 | **SEC EDGAR biopharma signals** | None | LOW-MED | EDGAR full-text search at `efts.sec.gov/LATEST/search-index` is free, no auth. 10-K "Risk Factors" + 8-K material events for trend mining. |
| 15 | **Conference proceedings (PDA, ISPE, BIO)** | None | **MED** | PDA TR series, ISPE Baseline Guides — paywalled PDFs. Org-licensed local PDF library indexed via SQLite FTS5. |
| 16 | **Clinical trial registries (CT.gov, EU CTR, jRCT)** | T5 | LOW-MED | ClinicalTrials.gov API v2 (`clinicaltrials.gov/api/v2/`) — free, no key. EU CTR (`euclinicaltrials.eu`) replaced EudraCT in 2023. jRCT for Japan. |
| 17 | **Voice dictation for site visits** | None | LOW | `whisper.cpp` with `ggml-large-v3-turbo` local. macOS Speech via Shortcuts. Useful for GMP QA walk-down notes. |
| 18 | **iCloud Drive sync conflicts** | T7 | LOW-MED | `.icloud` placeholder files break batch reads. Audit: `find ~/Library/Mobile\ Documents -name "*.icloud"`. |
| 19 | **DST/timezone in audit logs** | T7 | LOW-MED | Always log UTC + IANA TZ name (`Asia/Seoul`, not `KST`). 21 CFR Part 11 §11.10(e) requires timestamp accuracy. |
| 20 | **1Password/Bitwarden CLI for cred rotation** | T7 | LOW | `op` CLI requires biometric unlock — fits TouchID story. Bitwarden `bw` is open-source alternative. |

---

## 2. Specific Blind Spots Ranked by User-Impact

1. **HIGH — Page-accurate citation requires PDF page mapping.** No teammate addressed `pdfplumber` / `pymupdf` (PyMuPDF/fitz) for `(text → page_number → bbox)` extraction. Consulting deliverables cite "21 CFR 211.22(d), p. 47" — that "p. 47" must be machine-verified. *(Note: T2 and T6 partially cover this; T8's claim is that the integration glue across teammates is incomplete.)*

2. **HIGH — eCFR XML, not HTML.** eCFR.gov publishes structured XML at `/api/versioner/v1/full/{date}/title-21.xml`. Scraping HTML loses hierarchy. T5 likely defaulted to HTML.

3. **HIGH — ICH guidelines are not free-text.** ICH publishes PDFs only on `database.ich.org`. No API. Must local-cache + version-track. Q9(R1) was finalized Jan 2023; many consulting decks still cite Q9 (2005) — version drift is a billable error.

4. **HIGH — MFDS/식약처 site uses session cookies + KISA-specific TLS.** `curl` may fail without `User-Agent` spoofing. Korean sites occasionally require Korean IP — note for if user travels.

5. **HIGH — Subscription-CLI rule + ChatGPT Plus seat limit.** ChatGPT Plus allows ~1 concurrent session per account. Codex CLI sharing the seat with browser ChatGPT can cause auth-bouncing. Mitigation: separate "automation" seat (ChatGPT Team has per-seat).

6. **HIGH — Codex CLI ToS on programmatic invocation.** OpenAI ToS §2(c) prohibits "automated means" without permission *for API*. Codex CLI is a sanctioned client, but Claude Code invoking Codex CLI via Bash is in a gray zone. Recommend explicit user attestation in PRD.

7. **HIGH — Gemini CLI free tier rate limits.** As of late 2025, Gemini CLI free tier is 60 req/min, 1000 req/day on personal Google account. Hits ceiling fast on long doc translation. Workaround: chunking + sleep + Workspace account if available.

8. **MED-HIGH — PII in adverse-event narratives.** FAERS/VAERS data and audit reports contain rare-disease patient identifiers. GDPR Art. 9 (special category data). HIPAA Safe Harbor de-identification has 18 identifiers including dates < 89 yrs. No teammate scrubs.

9. **MED-HIGH — git-lfs for regulation PDFs.** Regulation PDFs are 5-50 MB each. Plain git bloats. `git lfs track "*.pdf"` + `.gitattributes`. But GitHub LFS has 1 GB free quota — corporate scale needs self-hosted (Gitea + lfs-server).

10. **MED — Notion MCP rate limit.** Notion API: 3 req/sec average. Bulk export of QA SOP library will throttle. Use Notion's official export (`.zip` of HTML/MD) for cold start, MCP only for incremental.

11. **MED — Telegram MCP message size cap.** Telegram Bot API caps text at 4096 chars. Long QA reports must chunk. Use document upload (50 MB cap) or Telegraph for longer.

12. **MED — Gmail MCP OAuth scope creep.** Gmail API scopes: `gmail.readonly` vs `gmail.modify`. Consulting agent likely only needs readonly + send. PRD must enumerate scopes — many MCP servers default to broad scopes.

13. **MED — Pandoc DOCX template fidelity for regulated industry.** Client templates have headers/footers with version control fields (`{DOCPROPERTY DocVersion}`). Pandoc strips many. Use `--reference-doc` + post-processing with `python-docx`.

14. **LOW-MED — Mermaid in regulatory deliverables.** Regulators expect static diagrams in submissions. Mermaid renders inconsistently across client viewers. Always render to SVG/PNG before delivery — never ship raw Mermaid in client `.docx`.

15. **LOW-MED — Time Machine restore + git repo state.** TM restores file timestamps but git index can desync. Recommend: store git repo on non-TM volume OR exclude `.git` from TM and rely on remote.

---

## 3. Adversarial Questions to User

A. **License attestation.** "Do you accept that Claude Code invoking OpenAI Codex CLI / Gemini CLI via Bash is consistent with your subscription terms? We will surface this as `LICENSE_ATTESTATION.md` for you to sign."

B. **Multi-account.** "Will the agent ever run under a corporate ChatGPT/Google account? If yes, does corporate IT permit local CLI auth (vs SSO-gated browser only)?"

C. **PII handling.** "Will adverse-event data, patient identifiers, or any GDPR/HIPAA-scoped content enter the agent? If yes, must we add a PII scrubber pre-stage?"

D. **Audit retention.** "How long must audit logs be retained? FDA expects 21 CFR Part 11 records 'as long as the predicate rule requires' — typically batch record + 1 year, or product life + 1 year. Set the number."

E. **Internal source.** "Are client SOPs in Notion, Confluence, SharePoint, or PDF folder? Each has different MCP/auth surface. SharePoint will likely be blocked from local Mac without corporate VPN + ADFS."

F. **Pharmacopoeia access.** "Does the org have USP-NF Online, Ph.Eur EDQM, JP English seat licenses? If no, agent cannot legally cite full text — only public summaries."

G. **Korean source priority.** "MFDS notices are often Korean-only for 30-90 days before English version. Should agent translate via DeepL/Gemini, flag as 'unofficial translation', or wait for official English?"

H. **Citation provenance.** "Must every citation in agent output be traceable to a local PDF + page + bbox, or is URL-based citation acceptable?" (This decides whether you need OCR/PyMuPDF infrastructure or not.)

I. **Output format SOT.** "Markdown for internal, DOCX for client? PDF/A-3 for regulatory submissions? Define the export matrix — pandoc templates depend on it."

J. **Subscription lapse policy.** "If Codex/Gemini subscription lapses mid-session, fail-fast or fallback to Claude-only? PRD silent on this."

K. **Family Sharing.** "Apple Family Sharing of ChatGPT subscription is not a sanctioned channel — confirm seat is individual or business."

---

## 4. Predicted Teammate Conflicts → PRD Resolution

| Conflict | T-A position | T-B position | Resolution |
|----------|--------------|--------------|------------|
| MCP wrapper vs raw Bash for Codex/Gemini | T1 (MCP) prefers wrappers for type-safe args | T2/T3/T4 (CLI) prefers Bash for transparency | **PRD: Bash invocation as default** for Codex/Gemini (preserves user's subscription-CLI mental model). MCP only for stateful services (Notion, Telegram, Gmail). Document in `docs/integration-strategy.md`. |
| Real-time vs batch for regulation delta | T5 (sources) wants real-time fetch | T7 (reliability) wants nightly batch + cache | **PRD: Hybrid.** Daily 03:00 KST batch fetches eCFR/EMA/MFDS RSS. Real-time only on explicit user "refresh" command. Caching layer = SQLite with TTL. |
| Fail-fast vs graceful on source down | T7 prefers graceful degradation | T5 prefers fail-fast (don't cite stale) | **PRD: Fail-fast on cited content, graceful on background refresh.** If user asks "cite 21 CFR 211.22" and eCFR is down → fail with explicit error + last-known-good-date. Background indexer gracefully retries. |
| MCP for everything vs minimal surface | T1 wants MCP-first | T6 (data flow) wants minimum interfaces | **PRD: MCP only when** (a) stateful auth required, (b) bidirectional (notifications), (c) official server exists. CLI/HTTP otherwise. |
| Synchronous Codex/Gemini vs async | T3/T4 sync per session | T7 wants async queue | **PRD: Sync by default.** Async only for translation batch >10 docs. Avoids subscription-seat contention. |
| OCR always-on vs on-demand | T5 wants OCR for completeness | T6 wants on-demand (cost) | **PRD: On-demand,** triggered by `pdfplumber` text-extraction confidence < threshold (empty/garbage chars > 30%). |

---

## 5. PRD Compliance Gaps to Close

1. **21 CFR Part 11 §11.10(e) — Audit Trail.** Add hash-chain log (`audit-log.jsonl` with each line containing `prev_hash`). Tamper-evident.
2. **21 CFR Part 11 §11.300 — Controls for Identification Codes/Passwords.** Define how Keychain entries are managed; rotation cadence; revocation procedure.
3. **EU GDPR Art. 25 — Privacy by Design.** PII scrubber must be **default-on**; user must opt-in to retain PII.
4. **EU GDPR Art. 30 — Records of Processing Activities.** Maintain `data-processing-register.md` listing every external service, data category, lawful basis, retention.
5. **ALCOA+ (Attributable, Legible, Contemporaneous, Original, Accurate + Complete, Consistent, Enduring, Available).** Each agent action must record actor (Claude/Codex/Gemini/user), timestamp UTC, input hash, output hash.
6. **Logging retention period.** PRD silent. Recommend: minimum 7 years (FDA biologics record-retention typical).
7. **Backup & DR.** Where is the SOT backed up? iCloud Drive is not a sanctioned backup for regulated content (Apple does not sign a HIPAA BAA for individual iCloud). Recommend: encrypted local backup + corporate-sanctioned cloud.
8. **Data residency.** If client data is Korean and processed via OpenAI/Google US infrastructure, Korean PIPA Art. 28-8 (cross-border transfer consent) may apply. Flag for legal.
9. **Subprocessor disclosure.** OpenAI, Google, Anthropic are subprocessors. Client contracts may require disclosure list.
10. **Reproducibility.** Pin exact CLI versions (`codex --version`, `gemini --version`) in audit log per session — model/CLI updates change outputs.
11. **Right to Erasure.** Architecture must support delete-by-subject for any indexed PII.
12. **Source watermarking.** Some pharmacopoeia PDFs have per-seat watermarks — re-distributing extracted text may violate license.

---

## 6. Parking Lot — Speculative Discoveries

- **Apple Intelligence on-device LLM** (macOS 15.1+): could serve as zero-cost PII scrubber via Foundation Models framework. Requires M-series chip.
- **macOS Vision framework `VNRecognizeTextRequest`** with `recognitionLanguages = ["ko-KR","en-US"]` is high-quality Korean OCR — competitive with Tesseract+kor traineddata, no install.
- **iCloud Keychain shared with iOS** — could enable iPhone-side approval prompts (FaceID) for sensitive agent actions. Pattern: agent posts to user via Telegram MCP → user replies "approve" → agent proceeds. Two-person rule.
- **Shortcuts as MCP-adjacent** — `shortcuts run "name" -i input.txt -o output.txt` exposes ~600 system actions (Calendar, Reminders, Mail, Files, Vision OCR) with TCC permission already granted. Underused integration layer.
- **launchd vs cron.** macOS deprecates cron; use `launchd` plist in `~/Library/LaunchAgents/` for scheduled regulation diff jobs. Survives reboot.
- **`pmset` and Power Nap.** Long-running indexing jobs need `caffeinate -i -t <seconds>` else laptop sleeps and breaks batch.
- **DocC-style citation indexing** — Apple DocC's symbol-graph format could inspire a regulation-graph schema. Probably overkill, parking.
- **Sigstore/cosign for deliverable signing** — ship signed DOCX bundle to client, verifiable without PKI.
- **Patent → trend signal arbitrage.** EPO Espacenet OPS API + USPTO PatentsView (free, JSON) for vaccine adjuvant filings — leading indicator vs FDA approval lag.
- **WHO PQ (Prequalification) database** for vaccines — public list, often missed in regulatory citation scope (matters for emerging-market consulting).
- **PIC/S GMP Guide alignment** with EU GMP — many APAC regulators (KR, JP, SG) cite PIC/S directly. T5 should not assume EU GMP suffices.
- **ASTM E2500 (verification) and ICH Q12 (lifecycle management)** — newer than typical CFR, often missing from older citation libraries.
- **EMA's PRIME / FDA's Breakthrough Designation** trackers — consulting trend signals.
- **Risk: Notion as SOT for client SOP.** Notion API does not return strict version history programmatically (only via UI). Cannot satisfy 21 CFR Part 11 audit trail. **Conclude: Notion is for working drafts, not final controlled documents.**

---

**Bottom line for orchestrator:** the framework's biggest unaddressed risks are (1) page-accurate citation infrastructure (PyMuPDF + git-lfs + hash chain), (2) Korean-source pipeline (OCR + translation + provenance), (3) auth/credential hygiene (Keychain + TouchID + scope minimization), and (4) Part 11 audit-trail integrity. Teammates 1-7 cover the surface; these are the load-bearing gaps.
