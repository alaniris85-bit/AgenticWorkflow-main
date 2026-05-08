---
type: raw
round: round-04
created: 2026-04-28
teammate-id: 1
teammate-role: mcp-server-specialist
agent-id: a0614aa34f7213192  # 재실행 후 정상 출력 (1차 launch는 ac947f0ba5820d157, 레이트리밋으로 부분 출력)
assumption-axis: "외부 연동 — MCP 생태계 (Branch 1.1 Rich + 1.2 Minimal+Custom 결합)"
original-prompt-ref: 00-context/teammate-config.md#teammate-1
sources-count: 25
local-execution-conflict: true
local-execution-note: "Brave Search MCP는 paid API key 필요 (LOCAL-BLOCKED 분류). 다수의 community OpenAI/Gemini 래핑 MCP는 API 키 사용 → 사용자 anchor 위반. 본 raw에서 모두 BLOCKED 박제됨."
local-execution-tag-counts: { ok: 11, partial: 5, blocked: 4 }
cli-subscription-compliance: ok  # 본 teammate는 LLM 직접 호출 안함, MCP만. 단, OpenAI/Gemini 래핑 MCP는 BLOCKED로 판정
retry-incident: true
retry-note: "1차 launch (agent ac947f0ba5820d157) 632373ms 동안 14 tool 사용 후 사용자 계정 레이트리밋(asia/seoul 02:40 reset)으로 'You've hit your limit' 출력. 2026-04-28 재실행 (agent a0614aa34f7213192)으로 정상 출력 확보. raw에는 재실행 결과 저장."
---

# Teammate 1 Report — MCP Server Specialist for Vaccine/Bio QA Consulting Agent

**Knowledge cutoff:** Jan 2026. **Validation:** Where statements are sourced from official Anthropic / modelcontextprotocol.io / GitHub repos, marked **[documented]**. Where derived from community guides / issue trackers, marked **[community-reported]**. I have not run any of these servers on this Mac (Darwin 25.2.0).

---

## 0. Executive findings (read this first)

1. **Most "official" MCP reference servers got archived May 29, 2025.** Postgres, SQLite, GitHub, Slack, Brave Search, Puppeteer, Google Drive, Redis, GitLab, Sentry — all moved to `modelcontextprotocol/servers-archived` and explicitly marked "no security guarantees." Only 7 reference servers remain actively maintained: **Filesystem, Fetch, Git, Memory, Time, Sequential Thinking, Everything**. [documented: https://github.com/modelcontextprotocol/servers-archived]
2. **The OpenAI/Gemini subscription rule is largely a non-issue here** — there are essentially no reputable MCP servers that wrap OpenAI/Gemini *subscription* CLIs today. The market built API-key wrappers (which violate your rule) or skipped both providers entirely. For LLM-side reasoning/critique you should not introduce a second-LLM MCP server at all; route to subagents within Claude Code instead.
3. **Page-accurate citation is NOT solved off-the-shelf.** Existing PDF MCP servers (`xraywu/mcp-pdf-extraction-server`, `pdf-reader-mcp`) extract text but don't reliably emit `(page, bbox)` provenance per chunk. **A custom MCP server is required** for the QA-citation use case.
4. **Skim.app's `skim://` URL scheme is a clean pivot point** for citation deep links — `skim:///abs/path.pdf#page=N&search=term` opens Skim at a specific page with optional search highlight. This is the single most valuable Mac-local primitive for your domain. [documented: https://sourceforge.net/p/skim-app/wiki/Interaction_with_Skim/]
5. **Stdio MCP servers have known hang/SIGTERM/zombie issues on Claude Code** as of issues #15945, #35287, #40207, #44006. Mitigation: prefer servers with explicit per-tool timeouts; build custom servers with hard internal timeouts rather than relying on Claude Code to enforce them. [community-reported, all anthropics/claude-code GitHub issues]

---

## 1. Domain-fit MCP Server Table

Scope tags: **[LOCAL-OK]** = runs entirely on Mac, no external network required for primary function. **[LOCAL-PARTIAL]** = local process but reaches out to public regulatory APIs (still acceptable). **[LOCAL-BLOCKED]** = requires API key for paid SaaS, OR wraps OpenAI/Gemini API key (violates subscription rule).

| # | Server | Source | Tag | Use in QA-citation domain | Maturity | Known issues |
|---|--------|--------|-----|---------------------------|----------|-------------|
| 1 | **filesystem** (`@modelcontextprotocol/server-filesystem`) | Anthropic reference, active | LOCAL-OK | Read regulatory PDFs from a vetted directory (e.g. `~/regulatory/FDA/`, `~/regulatory/ICH/`). Configurable allowlist. | Active, TS, npx-installable | Largely redundant with Claude Code's built-in Read/Edit; mainly useful when an MCP-only client (e.g. Claude Desktop) consumes the same servers. **Not required if you only use Claude Code.** |
| 2 | **fetch** (`mcp-server-fetch`) | Anthropic reference, active | LOCAL-PARTIAL | Pull HTML pages of EMA/FDA/MFDS/ICH guidance, convert to markdown. Useful for fetching guidance HTML *not* available as PDF. | Active, Python, `uvx mcp-server-fetch` | Strips formatting; not great for tables. No JS execution. Returns flat markdown — no page anchors (since HTML). Prompt-injection risk on untrusted pages — Anthropic explicitly warns. [documented] |
| 3 | **git** (`mcp-server-git`) | Anthropic reference, active | LOCAL-OK | Track regulatory PDF corpus changes, version-control Q&A logs, commit citation databases. | Active, Python | Mostly redundant with Bash `git` calls; only useful if you'd rather have a typed tool surface. Skip unless workflow requires it. |
| 4 | **memory** (`@modelcontextprotocol/server-memory`) | Anthropic reference, active | LOCAL-OK | Knowledge-graph persistence: "Sponsor X's BLA cites ICH Q5A R2 §3.4 → Module 3.2.A.2." | Active, TS | Stores in JSON file at `MEMORY_FILE_PATH`; not concurrency-safe. **Conflicts with your project's SOT-write rule (절대 기준 2)** — only Orchestrator should write. Use only if scoped to a single agent's read-only memory cache. |
| 5 | **sequential-thinking** | Anthropic reference, active | LOCAL-OK | Chain-of-thought scaffolding for complex regulatory interpretation. | Active, TS | Adds a "think" tool that just re-prompts. Largely superseded by extended thinking and your own ULW mode. **Skip.** |
| 6 | **time** | Anthropic reference, active | LOCAL-OK | Timezone conversion (FDA EST vs MFDS KST). | Active, Python | Trivial — Bash `date` covers it. Skip. |
| 7 | **playwright** (`@playwright/mcp`) | Microsoft, official integration | LOCAL-OK (Chromium runs locally) | Render JS-heavy regulatory portals (e.g. EMA's Clinical Data publication portal, MFDS NEDRUG search) and harvest links. Accessibility-tree mode keeps token cost low (~27k vs 114k for full screenshots, per Microsoft's @playwright/cli benchmark). | Mature, actively maintained | Replaces archived Anthropic Puppeteer server. Per Anthropic docs, Anthropic explicitly warns about prompt-injection from page content. Uses local Chromium binaries; first install ~300 MB. |
| 8 | **postgres / sqlite** | Archived by Anthropic May 2025 | LOCAL-OK if used at all | Local citation database, regulatory cross-reference table. | **Archived**; community fork `jparkerweb/mcp-sqlite` recommended. Or `@bytebase/dbhub` (multi-DB). | Archived versions have no security maintenance. If you want SQL access, prefer `@bytebase/dbhub` (referenced in Claude Code official docs example) or just call sqlite3 via Bash. |
| 9 | **github** | Archived by Anthropic; replaced by GitHub-hosted remote MCP | LOCAL-PARTIAL | Pull issues/PRs if regulatory submissions are tracked on GitHub. | Active remote MCP at `https://api.githubcopilot.com/mcp/`, OAuth or PAT | Out-of-scope for vaccine/bio QA unless you also keep code/SOPs in GitHub. |
| 10 | **slack / gmail / notion / telegram** | Archived (slack); active Anthropic integrations exist for gmail/notion/telegram via claude.ai connectors | LOCAL-PARTIAL → LOCAL-BLOCKED | Out-of-scope for *citation*; relevant only as output channels (e.g. send draft response to Slack). | Mixed | Authentication is OAuth via claude.ai — not pure local. Defer until needed. |
| 11 | **brave-search** | Brave (taken over from Anthropic archive) | **LOCAL-BLOCKED** (per your rule, if treated as a paid API key) | Web search to discover regulatory guidance URLs. **Brave killed free tier in 2025**; now $5/mo metered (~1,000 queries). | Active | Requires `BRAVE_API_KEY`. Counts as paid-API-key under strict reading of your rule. **Alternative: Exa MCP** (1,000 free/mo no key) — but still an API key when keyed up. **For pure local-only:** rely on Claude Code's built-in `WebSearch` tool, which uses a managed Anthropic-side path and doesn't violate the rule. |
| 12 | **OpenFDA-MCP-Server** (`Augmented-Nature/OpenFDA-MCP-Server`) | Community, TS | LOCAL-PARTIAL | **Highly relevant.** 10 tools: drug labels, adverse events (FAERS), recalls, NDC, Drugs@FDA, shortages, device 510(k), classifications, MDR, device recalls. | Low (15 stars, 4 commits, 1 contributor — single maintainer risk) | FDA API key optional but pushes rate limit from 1,000/hr to 120,000/hr. Auth: API-key-as-env-var, **does not violate your rule** (FDA, not LLM). Single-maintainer = audit before deployment. |
| 13 | **federal-register-mcp** (`aml25/federal-register-mcp`) | Community | LOCAL-PARTIAL | Search executive orders, FDA rule promulgations, agency guidance docs. Useful for tracking *new* regulatory actions. | Low maturity, community | No auth required (Federal Register API is public). |
| 14 | **us-gov-open-data-mcp** (`lzinga/us-gov-open-data-mcp`) | Community, TS | LOCAL-PARTIAL | 250+ tools across 40+ US gov APIs incl. FDA, CDC. Possibly overweight — pulls in Treasury/FRED/etc. | Active | Massive surface area = high context cost; tool-search will mitigate but tool name pollution may distract Claude. Prefer narrower OpenFDA-MCP. |
| 15 | **us-legal-tools** (`beshkenadze/us-legal-tools`) / **ecfr-mcp** (`1102tools`) | Community, TS | LOCAL-PARTIAL | eCFR access — 21 CFR Parts 210, 211, 600, 610, 820. Direct access to US drug/biologic GMP & device QSR text. **Critical for GMP QA.** | Active | No auth required (eCFR API is public). Verify which one is current; some are nested in monorepos. |
| 16 | **paper-search-mcp** (`openags/paper-search-mcp`) | Community | LOCAL-PARTIAL | Search PubMed/bioRxiv/arXiv for vaccine literature backing regulatory positions. | Active | Useful adjunct for R&D QA citing scientific basis (e.g. a stability claim citing peer-reviewed potency assay literature). |
| 17 | **zotero-mcp** (`54yyyu/zotero-mcp` or `ccam80/deep-zotero`) | Community | LOCAL-OK (Zotero is local) | If you maintain a regulatory PDF library in Zotero, these expose collections, attachments, annotations. `deep-zotero` does PDF chunk + ChromaDB embedding. | Multiple actively maintained forks | Requires Zotero installed locally; if you don't already use Zotero, not worth introducing it just for this. |
| 18 | **citecheck** | arXiv preprint, TS MCP | LOCAL-PARTIAL | Validates `.bib`/`.tex`/`.md` citations against PubMed/Crossref/arXiv/Semantic Scholar — useful if your QA outputs include scientific literature citations. | Research-grade | Doesn't validate *regulatory* citations (no eCFR/ICH validation). |
| 19 | **PDF extraction servers** (`xraywu/mcp-pdf-extraction-server`, `pdf-reader-mcp`) | Community | LOCAL-OK | Text + OCR extraction. **None reliably preserve `(page, bbox)` per chunk** in their public APIs — Branch B custom server is required. | xraywu: 8 commits, low maturity. pdf-reader-mcp: more active. | Multi-column / complex tables remain a known gap across the entire ecosystem [community-reported, ChatForest 2026 review]. |

---

## 2. Authentication Models — by Server

| Auth model | Servers | Subscription-CLI rule compliance |
|------------|---------|----------------------------------|
| **None / file-system only** | filesystem, git, memory, sqlite (local), sequential-thinking, time, federal-register-mcp, ecfr-mcp, custom PDF servers, Skim deep-link server | OK — fully local |
| **Public-API key (non-LLM)** | OpenFDA-MCP (FDA key, optional), Brave/Exa/Tavily (search), GitHub PAT | **OK** — your rule targets LLM provider keys, not regulator/search keys. Brave's metered model is a budget question, not a rule violation |
| **OAuth via Claude Code `/mcp`** | Sentry, Notion (claude.ai connector), Asana, Linear, GitHub remote, Stripe | OK — credentials stored in macOS keychain per Anthropic docs |
| **Subscription-CLI wrapper (preferred under your rule)** | Claude Code itself (`claude mcp serve`) | OK — you can use Claude Code as an MCP server inside another harness |
| **VIOLATES rule (do NOT install)** | Any MCP server that takes `OPENAI_API_KEY` or `GEMINI_API_KEY` as an env var to call those APIs (e.g. various community "ask-gpt" or "gemini-search" MCPs) | **BLOCKED** |
| **Headers-helper / Kerberos / SSO** | `headersHelper` config field — runs a script per-connection to mint headers (10s timeout). Useful if you ever need to wrap an internal LIMS or eCTD validator. | OK — configured via `.mcp.json` |

[All documented at https://code.claude.com/docs/en/mcp]

---

## 3. Custom MCP Server Candidates (Branch B — what to build)

### 3.1 `regulatory-pdf-citation` server (Python, FastMCP) — HIGHEST PRIORITY

**Rationale:** No off-the-shelf MCP server emits page-accurate citation tokens that survive into the agent's response. This is the *core* trust primitive for the entire consulting agent.

**Tools:**

```python
@mcp.tool()
def list_regulatory_corpus() -> list[CorpusEntry]:
    """List indexed regulatory PDFs.
    Returns: [{doc_id, source (FDA|EMA|MFDS|ICH), title, version, path, sha256, page_count}, ...]"""

@mcp.tool()
def get_pdf_pages(doc_id: str, page_start: int, page_end: int) -> PageRange:
    """Return text of a specific page range. Each page chunk has (doc_id, page, text, bbox_extents).
    Output schema:
      pages: [{page: int, text: str, blocks: [{bbox: [x0,y0,x1,y1], text: str, font: str}]}]
    """

@mcp.tool()
def search_regulatory_text(
    query: str,
    sources: list[str] | None = None,
    doc_ids: list[str] | None = None,
    top_k: int = 10,
) -> list[Citation]:
    """Hybrid BM25 + dense retrieval over corpus. Each hit returns (doc_id, page, snippet, score, bbox).
    Output schema:
      hits: [{doc_id, source, title, page, snippet, score, bbox, skim_url, citation_string}]
    citation_string format: 'FDA Guidance for Industry "Q5A(R2)" §3.4 (2024), p.18'
    """

@mcp.tool()
def cite(doc_id: str, page: int, quote: str | None = None) -> CitationCard:
    """Verifies the quote actually appears on the page (anti-hallucination guard) and emits
    a citation card with skim:// deep link, exact page text, and verification status."""

@mcp.resource("regdoc://{doc_id}/page/{page}")
def get_page_resource(doc_id: str, page: str) -> Resource:
    """Expose page as MCP resource so it's @-mentionable in Claude Code."""
```

**Key design points (CCP §2 impact):**
- Chunking strategy: **page-level + paragraph-level dual index**. Page-level keeps citations stable (NVIDIA 2024 benchmark showed page chunking beats other strategies for accuracy).
- Use `pymupdf` (fitz) — preserves `bbox` per text block.
- For scanned PDFs (older MFDS guidance), fallback to `pytesseract` with Korean+English language packs; mark `ocr_confidence` so the agent can flag low-confidence cites.
- `cite()` tool runs anti-hallucination check: fuzzy-match `quote` against page text with edit-distance threshold; refuse to issue citation if match score < 0.85. This **complements your L0 Anti-Skip Guard**.
- All outputs include `skim_url`: `skim:///{abs_path}#page={page}&search={url_encoded_quote}`.

**Why Python over TypeScript:** PyMuPDF, pdfplumber, pytesseract, Korean OCR (Tesseract `kor` traineddata) are mature in Python. TypeScript pdf-parse equivalents lack OCR + bbox. Per MCP Python SDK docs, install via `uv add "mcp[cli]"`. [documented]

### 3.2 `skim-deeplink` server (Python, very small) — MEDIUM PRIORITY

**Rationale:** A pure-tool wrapper that takes a citation and opens it in Skim. Saves the user from copy-pasting URLs.

```python
@mcp.tool()
def open_in_skim(doc_id: str, page: int, search: str | None = None) -> dict:
    """Open the regulatory PDF at exact page in Skim.app via skim:// URL.
    Uses macOS `open` command. Returns {opened: bool, skim_url: str}."""

@mcp.tool()
def build_skim_url(abs_path: str, page: int, search: str | None = None) -> str:
    """Pure URL constructor (no side effect). Useful when emitting clickable links in markdown
    output without spawning Skim."""
```

Implementation: ~40 lines. Skim's URL scheme is documented (page=N, search=term, point=x,y). Uses `subprocess.run(["open", url])`.

### 3.3 `regulatory-update-watcher` server — LOW PRIORITY

**Rationale:** Polls FDA Guidance Documents RSS, EMA's QWP/PRAC pages, ICH new releases, MFDS notices. Emits `claude/channel` push messages so the agent can react to new guidance without polling.

Mostly replaceable by a Python cron + Hook that writes to SOT — only justify as MCP if you want push-into-session behavior (Claude Code supports `--channels`).

### 3.4 What NOT to build as MCP

- **Translation** — your `@translator` subagent already covers this; an MCP wrapper adds no value.
- **PDF rendering / screenshot of cited page** — better as a Bash subagent that uses `mutool draw` or `sips`.
- **Citation log / audit trail** — that's SOT territory (절대 기준 2). Don't fragment state across MCP servers.

---

## 4. Configuration Mechanics

[All documented at https://code.claude.com/docs/en/mcp]

### 4.1 Scope hierarchy
| Scope | File | Shared via VCS | Use for |
|-------|------|----------------|---------|
| **local** (default) | `~/.claude.json` (per-project entry) | No | Personal development, secrets |
| **project** | `.mcp.json` at project root | Yes | Team-shared servers |
| **user** | `~/.claude.json` (global) | No | Cross-project utility servers |
| **plugin** | `.mcp.json` inside plugin dir | Bundled with plugin | Distribution |
| **claude.ai connectors** | claude.ai/customize/connectors | No | Auto-imported when logged in |

**Precedence:** local > project > user > plugin > claude.ai. Same name = single connection from highest-precedence source.

### 4.2 Recommended scope choices for this project
- **Custom `regulatory-pdf-citation` server**: `project` scope in `.mcp.json` so the team uses identical paths. Use env var expansion: `${REGULATORY_CORPUS_PATH:-/Users/alani/regulatory}`.
- **`skim-deeplink`**: `user` scope — Mac-only utility, every project benefits.
- **`fetch`, `playwright`**: `local` scope — install per-project to keep `.mcp.json` minimal for teammates not on Mac.
- **OpenFDA**: `project` scope, FDA key via env-var expansion `${OPENFDA_API_KEY}`.

### 4.3 Version pinning
- **No first-class version pin field exists** — `.mcp.json` does not expose an MCP-server SemVer.
- **Practical pinning:**
  - For npm packages: replace `npx -y package` with `npx -y package@1.2.3`.
  - For Python (`uvx`): `uvx mcp-server-fetch==0.3.1`.
  - For local custom servers: pin via `command: "/abs/path/to/.venv/bin/python"` + lock requirements with `uv.lock`.
- **For team consistency:** check `.mcp.json` into VCS *and* check in `requirements.lock` or `package-lock.json` for each custom server.

### 4.4 Lifecycle
- **Startup:** auto-start at session begin. `MCP_TIMEOUT=10000` env var configures startup timeout (default unspecified, ~30s in practice).
- **Reconnection:** HTTP/SSE servers auto-reconnect with exponential backoff (1s → 2s → 4s → 8s → 16s, max 5 attempts). Initial connection retries 3 times on transient errors (v2.1.121+). **Stdio servers are NOT auto-reconnected.**
- **Tool refresh:** Claude Code respects MCP `list_changed` notifications — servers can hot-update their tool surface.
- **Output cap:** warn at 10,000 tokens, hard default 25,000 tokens, override via `MAX_MCP_OUTPUT_TOKENS=50000`. Per-tool override via `_meta["anthropic/maxResultSizeChars"]` up to 500,000 chars.
- **Tool search:** enabled by default — only tool *names* loaded at session start; full schemas loaded on demand. Use `alwaysLoad: true` for the citation server's hot tools (`search_regulatory_text`, `cite`) so they're always visible.

### 4.5 Environment variable expansion
`.mcp.json` supports `${VAR}` and `${VAR:-default}` in `command`, `args`, `env`, `url`, `headers`. Unset required vars cause parse failure.

---

## 5. Failure Modes (operational risks for this Mac)

[Sourced from anthropics/claude-code GitHub issues — community-reported but corroborated]

| Failure | Mechanism | Mitigation for this project |
|---------|-----------|------------------------------|
| **Stdio init hang** (#35287) | Server fails to emit MCP handshake; Claude Code waits forever, no timeout | Custom servers MUST emit valid MCP `initialize` response within 5s, even if heavy work is deferred. Add internal `MCP_BOOT_TIMEOUT`. |
| **Indefinite tool-call hang** (#44006) | Tool calls cannot be cancelled by user | Custom tools MUST set per-call internal timeout (e.g. PDF extraction capped at 30s; return partial + flag). Never await unbounded I/O. |
| **Spurious SIGTERM 10–60s after handshake** (#40207) | Claude Code kills healthy stdio servers under load | If observed, fall back to HTTP transport (run server with `uvicorn` on `127.0.0.1:PORT` and register via `--transport http`). Local HTTP is still LOCAL-OK. |
| **False "N MCP servers failed" on `/exit`** (#31646) | Cosmetic — clean shutdown still flagged failed | Ignore in monitoring; rely on actual exit codes via process-level health check. |
| **16+ hour system-wide hang** (#15945) | Zombie process accumulation | Add `setup_init.py` health check that kills stale `mcp-*` processes on session start. Wrap servers in `timeout 600` via shell when possible. |
| **mcp-remote stale session** | Bridge to remote HTTP loses session ID after backend restart | If you adopt any remote MCP, prefer direct `--transport http` over `mcp-remote` proxy. |
| **MCP server prompt injection** | Untrusted page/PDF content executes as instructions | For `fetch`/`playwright`/`regulatory-pdf-citation`: wrap untrusted text in clear delimiters like `<untrusted-source>...</untrusted-source>`; document this in tool descriptions so Claude doesn't follow embedded instructions. Anthropic explicitly warns. [documented] |
| **Output token overflow** | A 200-page PDF dump exceeds 25k tokens | Custom server uses pagination tools (`get_pdf_pages` with explicit ranges) instead of "dump full PDF" tool. Set `_meta["anthropic/maxResultSizeChars"]` only on tools known to need it. |
| **Concurrent SOT writes** (your 절대 기준 2) | Multiple MCP servers writing same file race | Custom servers MUST be **read-only** w.r.t. SOT. Citation log writes go through Orchestrator subagent only, never the MCP server. |
| **Brave free tier removal** | Search API costs $5/mo for ~1k queries | Use Claude Code built-in `WebSearch` (Anthropic-side) or Exa free tier (1k/mo) instead. |

---

## 6. Concrete `.mcp.json` Recommendation (project scope)

```json
{
  "mcpServers": {
    "regulatory-pdf-citation": {
      "type": "stdio",
      "command": "${PROJECT_ROOT}/.venv/bin/python",
      "args": ["-m", "regulatory_pdf_citation.server"],
      "env": {
        "REGULATORY_CORPUS_PATH": "${REGULATORY_CORPUS_PATH:-/Users/alani/regulatory}",
        "OCR_LANGUAGES": "eng+kor"
      },
      "alwaysLoad": true
    },
    "skim-deeplink": {
      "type": "stdio",
      "command": "${PROJECT_ROOT}/.venv/bin/python",
      "args": ["-m", "skim_deeplink.server"]
    },
    "fetch": {
      "type": "stdio",
      "command": "uvx",
      "args": ["mcp-server-fetch==<pin>"]
    },
    "playwright": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@playwright/mcp@<pin>"]
    },
    "openfda": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "openfda-mcp-server@<pin>"],
      "env": { "OPENFDA_API_KEY": "${OPENFDA_API_KEY:-}" }
    },
    "ecfr": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "ecfr-mcp@<pin>"]
    }
  }
}
```

**Deliberately omitted**: filesystem (built-in Read/Edit suffices), memory (conflicts with SOT rule), sequential-thinking (ULW already covers), brave-search (cost + free tier killed), all archived servers (no security maintenance).

---

## 7. Parking Lot — out-of-scope but worth noting

- **Claude Code as an MCP server (`claude mcp serve`)**: enables nesting Claude Code inside another MCP client. Possibly useful if you ever build a Claude.ai-side connector that delegates to this local agent. Not needed now.
- **`headersHelper`** dynamic auth: opens door to wrapping internal pharma-company LIMS / eCTD validators if those ever need integration.
- **MCP Channels** (`--channels` flag): push notifications into session. Could feed regulatory update RSS into the agent — but a Hook + SOT update is simpler and conforms to 절대 기준 2.
- **Managed MCP** (`/Library/Application Support/ClaudeCode/managed-mcp.json`): IT-administrator lockdown. Relevant only if this agent is deployed on a regulated company workstation under IT policy — not for your personal Mac.
- **MCP Registry** (`https://registry.modelcontextprotocol.io/v0/servers`): launched Sep 2025, programmatic discovery API. Not yet a polished end-user search; future direction.
- **RAGFlow with MCP** and **`pulsemcp.com`** server directory (~13,500 listings): browse for new domain-specific servers periodically.
- **eCTD validators / regulatory submission MCP servers**: I found nothing public. May be a custom-build opportunity if your scope expands beyond Q&A consultancy.
- **`@playwright/cli`** (early 2026): non-MCP, claims 4× token reduction vs MCP for the same tasks. If browser automation becomes a bottleneck, evaluate switching from `@playwright/mcp` to `@playwright/cli` invoked via Bash. [community-reported]
- **Tool description budget**: 2KB cap per tool description and per server-instructions field. For the custom citation server, write *terse* descriptions emphasizing *when* to call each tool (Claude Code's tool-search heavily relies on this).
- **The user CLAUDE.md mentions `query_workflow.py` SOT schema validation** — when integrating the citation server, make sure its outputs (citation card JSON) are also schema-validatable so they can flow into SOT through the Orchestrator without ad-hoc parsing.

---

## Sources

- [Claude Code MCP documentation](https://code.claude.com/docs/en/mcp)
- [MCP Example Servers](https://modelcontextprotocol.io/examples)
- [modelcontextprotocol/servers (active reference)](https://github.com/modelcontextprotocol/servers)
- [modelcontextprotocol/servers-archived](https://github.com/modelcontextprotocol/servers-archived)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Skim URL scheme wiki](https://sourceforge.net/p/skim-app/wiki/Interaction_with_Skim/)
- [xraywu/mcp-pdf-extraction-server](https://github.com/xraywu/mcp-pdf-extraction-server)
- [Augmented-Nature/OpenFDA-MCP-Server](https://github.com/Augmented-Nature/OpenFDA-MCP-Server)
- [aml25/federal-register-mcp](https://github.com/aml25/federal-register-mcp)
- [beshkenadze/us-legal-tools](https://github.com/beshkenadze/us-legal-tools)
- [1102tools/federal-contracting-mcps (ecfr-mcp)](https://glama.ai/mcp/servers/1102tools/federal-contracting-mcps)
- [54yyyu/zotero-mcp](https://github.com/54yyyu/zotero-mcp)
- [ccam80/deep-zotero](https://github.com/ccam80/deep-zotero)
- [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp)
- [MCP Registry - About](https://modelcontextprotocol.io/registry/about)
- [Claude Code issue #35287 — stdio init hang](https://github.com/anthropics/claude-code/issues/35287)
- [Claude Code issue #44006 — tool calls hang indefinitely](https://github.com/anthropics/claude-code/issues/44006)
- [Claude Code issue #40207 — SIGTERM to healthy stdio servers](https://github.com/anthropics/claude-code/issues/40207)
- [Claude Code issue #15945 — 16+ hour hang](https://github.com/anthropics/claude-code/issues/15945)
- [Claude Code issue #31646 — false "failed" on clean shutdown](https://github.com/anthropics/claude-code/issues/31646)
- [Brave Kills Free Search API Tier](https://www.implicator.ai/brave-drops-free-search-api-tier-puts-all-developers-on-metered-billing/)
- [Best PDF & Document Processing MCP Servers in 2026 — ChatForest](https://chatforest.com/guides/best-pdf-document-processing-mcp-servers/)
- [arXiv: citecheck](https://arxiv.org/html/2603.17339)
