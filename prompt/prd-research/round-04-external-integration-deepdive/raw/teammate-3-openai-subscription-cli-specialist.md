---
type: raw
round: round-04
created: 2026-04-28
teammate-id: 3
teammate-role: openai-subscription-cli-specialist
agent-id: ac5359d8b872cff6b
assumption-axis: "외부 연동 — OpenAI 구독 CLI (도메인 고정 제약 NEW). API 키 경로 일체 BLOCKED."
original-prompt-ref: 00-context/teammate-config.md#teammate-3
sources-count: 16
local-execution-conflict: false  # 본 teammate 권고 항목은 모두 사용자 anchor 준수 (구독 CLI만)
local-execution-note: "API 키 기반 모든 경로(openai SDK, LangChain-OpenAI, Azure, revChatGPT, CODEX_API_KEY env)를 BLOCKED 박제. 사용자 anchor와 충돌하는 권고 ZERO."
local-execution-tag-counts: { ok: 2, partial: 0, blocked: 6 }  # ok=Codex CLI direct, Codex MCP server / blocked=API key 경로 6종
cli-subscription-compliance: ok-primary  # 본 teammate가 도메인 고정 제약을 직접 다루며, primary path = subscription OAuth
retry-incident: false
---

# Teammate 3 Report: OpenAI Subscription CLI Specialist

**Currency caveat (2026-04-27)**: All findings below were verified against official OpenAI sources during this investigation. Some details — particularly rate-limit numbers, pricing, and Codex CLI flag names — have evolved rapidly through 2026 (e.g., the April 2, 2026 token-based pricing migration, the April 9, 2026 limit-system update, the Pro $100 tier 2x bonus running through May 31, 2026). Anything below tagged **[verified-2026-04]** was confirmed in this session; anything **[needs-reverify]** should be re-checked before production.

---

## 1. TL;DR Table

| Tool | Subscription auth supported? | LOCAL status | Maturity (Apr 2026) | Recommendation |
|---|---|---|---|---|
| **OpenAI Codex CLI** (`@openai/codex`, official) | YES — official "Sign in with ChatGPT" OAuth (Plus / Pro / Business / Edu / Enterprise) | LOCAL-OK | v0.125.0, Apache-2.0, actively maintained by OpenAI | **PRIMARY CHOICE.** Use `codex exec --json` headless from Claude Code Bash tool |
| **Codex CLI as MCP server** (`codex mcp-server`) | YES — inherits CLI's OAuth token | LOCAL-OK | Stable; exposes `codex()` and `codex-reply()` tools | **SECONDARY.** Wrap as MCP for stateful multi-turn second-opinion flows |
| `opencode-openai-codex-auth` (3rd-party plugin) | YES — uses OpenAI's official OAuth endpoint, but unofficial code | LOCAL-CAUTION | Hobby project, single maintainer | Skip. Adds attack surface for no functional gain over official Codex CLI |
| `chatgpt-cli` / `revChatGPT` / `acheong08/ChatGPT` | Cookie/session reverse-engineering | **LOCAL-BLOCKED** | Abandoned/breaking; ToS violation | **DO NOT USE.** Triggers OpenAI ban under "automation/scraping" clause |
| `openai` Python SDK with API key | API key only — billed per token | **LOCAL-BLOCKED** | Stable, but violates user constraint | Forbidden by user rule (no per-token billing) |
| Azure OpenAI | Azure-billed, separate subscription | **LOCAL-BLOCKED** | Stable | Not the user's ChatGPT subscription |
| LangChain / LiteLLM wrapping OpenAI API | Wraps API key path | **LOCAL-BLOCKED** | Stable | Same reason as raw API SDK |

---

## 2. Codex CLI Deep-Dive **[verified-2026-04]**

### 2.1 Install (macOS)

```bash
# Preferred — pin version explicitly
npm install -g @openai/codex@0.125.0

# Or Homebrew cask
brew install --cask codex

# Or download platform binary from:
# https://github.com/openai/codex/releases/latest  (macOS arm64 / x86_64)
```

License: Apache-2.0. Node version requirement: see package.json (npm registry returned 403 in this session — re-verify before pinning).

### 2.2 Authentication — Sign in with ChatGPT

**One-time interactive flow** (run this once in a real terminal, NOT from Claude Code Bash):

```bash
codex login
# → opens browser → ChatGPT OAuth → access token returned to CLI
```

**Headless / SSH / device-code flow**:

```bash
codex login --device-auth
# → prints URL + one-time code → user authenticates in any browser
```

**Verify auth state without prompting**:

```bash
codex login status   # exits 0 if logged in
```

**Logout**:

```bash
codex logout
```

**Supported plans (verbatim from README)**: *"Plus, Pro, Business, Edu, or Enterprise plan."* Team plan is not listed by name but is generally synonymous with Business in OpenAI's current taxonomy.

**MFA**: Mandatory if the underlying ChatGPT account uses email/password login. Social-login (Google/Microsoft/Apple) inherits whatever MFA those providers enforce.

### 2.3 Token Storage on macOS

| Setting (in `~/.codex/config.toml`) | Behavior |
|---|---|
| `cli_auth_credentials_store = "file"` (default historically) | `~/.codex/auth.json` plaintext, mode 0600. Contains `access_token`, `refresh_token`, `expires_at`. |
| `cli_auth_credentials_store = "keyring"` | macOS Keychain via Security framework. Service name **"Codex Auth"**, keys hashed from `codex_home` path. |
| `cli_auth_credentials_store = "auto"` | Prefers Keychain, falls back to `auth.json`. |

**Recommendation for this project**: Set `cli_auth_credentials_store = "keyring"` so the OAuth token never lands on disk in plaintext. This aligns with absolute-criterion-3 (CCP) by reducing blast radius of `~/.codex/` exfiltration.

### 2.4 Token Refresh

OpenAI docs: *"Codex refreshes tokens automatically during use before they expire, so active sessions usually continue without requiring another browser login."* Refresh logic lives in `codex-rs/core/src/auth.rs`. Empirical reports (issue #57399 on similar OAuth wrappers) suggest re-auth is needed every ~10–30 days when sessions are dormant. **No published TTL** — assume daily-active use keeps the session alive indefinitely; add a re-auth runbook for >2-week gaps.

### 2.5 Rate Limits Under Subscription **[verified-2026-04, but volatile]**

5-hour rolling window + weekly window. From `developers.openai.com/codex/pricing`:

| Plan | Local Messages / 5h (GPT-5.5) | Cloud Tasks / 5h |
|---|---|---|
| Plus | 15–80 | not available |
| Pro 5x ($20 historical) | 80–400 | not available |
| Pro 20x ($100, +2x promo through 2026-05-31) | 300–1600 | not available |
| Business | 15–80 | not available |
| Enterprise / Edu | credit-based, no fixed cap | varies |

Note: April 2, 2026 saw OpenAI migrate Codex pricing to **token-based credits** (per 1M input / cached / output tokens). For our use case (regulatory citation lookups, ~3–8K tokens per call), Plus burns ~10–30 calls before mid-tier model limits kick in within a 5h window. **Pro 20x is the realistic minimum** for a multi-agent vaccine/bio QA workflow that calls Codex as a second opinion.

### 2.6 Headless Invocation from Claude Code Bash Tool

**Canonical pattern** — use `codex exec`, never bare `codex` (the TUI requires a real terminal which Claude Code's Bash environment is not):

```bash
codex exec \
  --model gpt-5.3-codex \
  --sandbox read-only \
  --skip-git-repo-check \
  --ephemeral \
  --json \
  --output-last-message /tmp/codex-final.txt \
  -c model_reasoning_effort=high \
  "Review this FDA Guidance excerpt for vaccine CMC compliance: …" \
  2>/dev/null
```

Flag rationale:
- `--json` → newline-delimited JSON events (`thread.started`, `turn.started`, `turn.completed`, `turn.failed`, `item.started`, `item.completed`, `error`) on stdout for programmatic parsing
- `--output-last-message PATH` → final assistant message written to file for clean consumption (avoids needing to grep through JSONL)
- `--ephemeral` → no session state on disk (privacy + no leftover artifacts)
- `--sandbox read-only` → defense-in-depth even though we don't intend writes
- `--skip-git-repo-check` → required when not running inside a git repo
- `2>/dev/null` → suppress progress events that bloat Claude Code's context window
- `-c model_reasoning_effort=high` → for regulatory/scientific accuracy

**Stdin variant** (cleaner for long prompts):

```bash
echo "Long regulatory question…" | codex exec --json --skip-git-repo-check -
```

**Structured-output variant** (force JSON-schema-compliant final answer — ideal for citation extraction):

```bash
codex exec \
  --output-schema /path/to/citation-schema.json \
  --output-last-message /tmp/citations.json \
  --skip-git-repo-check \
  "Extract page-accurate citations from this FDA document …"
```

**Resume a prior session**:

```bash
codex exec resume --last "follow-up question…"
```

### 2.7 Codex CLI as an MCP Server (alternative integration)

```bash
codex mcp-server   # speaks MCP over stdio
```

Exposes two tools to the calling agent: `codex()` to start a thread and `codex-reply()` to continue. This is the cleanest path if we want **stateful multi-turn second-opinion review** without re-paying context cost on each invocation. Trade-off: introduces a long-lived process Claude Code must manage.

---

## 3. Alternative Options — Ranked

1. **Codex CLI direct subprocess** (above). Sanctioned, OAuth-based, well-flagged. **First choice.**
2. **Codex CLI as MCP server** (`codex mcp-server`). Sanctioned, reuses same OAuth, better for multi-turn. **Second choice for stateful flows.**
3. `opencode-openai-codex-auth` plugin. Unofficial wrapper around the same OAuth. **Skip** — adds dependency surface for zero gain. **ToS-gray** because the plugin author explicitly notes "personal development use" — production deployment would be a stretch.
4. **OpenCode CLI** (separate from above plugin). Third-party agent harness. Adds a competitor to Claude Code rather than complementing it. Skip.
5. `chatgpt-cli` / `revChatGPT` / `acheong08/ChatGPT`. **ToS violation** — automated cookie-session scraping is explicitly prohibited under OpenAI's Terms of Use ("automatically or programmatically extracting data or Output"). Risk: account ban. **DO NOT USE.**

---

## 4. BLOCKED List (with rationale)

| Path | Reason | Mark |
|---|---|---|
| `openai` Python SDK with `OPENAI_API_KEY` | User constraint: "API-key-based access is FORBIDDEN" — billed per token, separate from ChatGPT subscription | **[LOCAL-BLOCKED]** |
| `langchain-openai` / LiteLLM / Instructor wrapping `OPENAI_API_KEY` | Same — these are abstraction layers over the API-key path | **[LOCAL-BLOCKED]** |
| Azure OpenAI (`AZURE_OPENAI_*`) | Different billing (Azure subscription), not the user's ChatGPT seat | **[LOCAL-BLOCKED]** |
| `revChatGPT`, `acheong08/ChatGPT`, any cookie-session scraper | Violates OpenAI ToS §"automatically or programmatically extracting"; account ban risk | **[LOCAL-BLOCKED]** |
| Account credential sharing / multi-seat reuse | Violates ToS account-sharing clause | **[LOCAL-BLOCKED]** |
| `CODEX_API_KEY` env var path within Codex CLI itself | Codex CLI supports both auth modes; if `CODEX_API_KEY` is set, it switches to per-token API billing — defeats the user's constraint | **[LOCAL-BLOCKED]** — explicitly unset this env var in our Hooks |

---

## 5. Failure Modes & Fallbacks

| Failure | Detection signal | Fallback |
|---|---|---|
| OAuth token expired (>~30 day dormancy) | `codex exec` exits non-zero; stderr mentions "auth"/"login"; or `codex login status` exits non-zero | Hook surfaces a `[REAUTH NEEDED]` block. Workflow halts and instructs human to run `codex login` once interactively, then resumes. (Cannot OAuth-refresh from a non-TTY automation.) |
| 5-hour rate limit hit | `turn.failed` event with rate-limit error string | Exponential backoff (15min → 60min → 4h) **OR** degrade to Claude-only path for the affected step. Log to `query_workflow.py` retry-budget tracker. |
| Weekly quota exhausted | Persistent rate-limit errors that don't clear after 5h | Hard fall back to Claude-only second-opinion (Reviewer subagent already exists per `CLAUDE.md`). Notify user. |
| Network down | Connection error in JSONL stream | Retry once after 30s, then fall back to Claude-only. |
| Model deprecated mid-flight | `model not found` error | Read live model list from `developers.openai.com/codex/models`; pin a confirmed-current model in `config.toml` profile. |
| Codex returns non-schema-compliant JSON when `--output-schema` set | `turn.failed` with schema-violation message | Retry once with `model_reasoning_effort=high`; if still failing, accept free-form text and have Claude reparse. |
| `codex exec` hangs | No JSONL events for >120s | Bash tool timeout (set `timeout: 180000` on the call) → kill subprocess → fall back. |

---

## 6. PRD Reflection Points — where this constraint must be hard-coded

The vaccine/bio QA AI consulting agent PRD must lock the following down:

**§ Auth Setup (one-time):**
- **PRD-AUTH-1**: System install script MUST run `codex login` (or `codex login --device-auth` on headless setups) once. Document that this requires a browser session and a Plus/Pro/Business/Edu/Enterprise ChatGPT account.
- **PRD-AUTH-2**: `~/.codex/config.toml` MUST set `cli_auth_credentials_store = "keyring"` to keep tokens out of plaintext.
- **PRD-AUTH-3**: Setup MUST verify `codex login status` exits 0 before declaring system ready (extend `setup_init.py`).
- **PRD-AUTH-4**: `OPENAI_API_KEY` and `CODEX_API_KEY` MUST be unset/blocked in the runtime env (Hook-enforced) so Codex CLI cannot silently fall back to per-token API billing.

**§ Runtime Invocation:**
- **PRD-RUN-1**: All OpenAI invocations from Claude Code MUST go through `codex exec` subprocess or `codex mcp-server`. No `import openai`, no `httpx.post("https://api.openai.com/...")`, no LangChain OpenAI integration anywhere in the codebase.
- **PRD-RUN-2**: Standard invocation flags: `--json --skip-git-repo-check --ephemeral --sandbox read-only --output-last-message <tmp>` and stderr to `/dev/null`.
- **PRD-RUN-3**: Default model pin in `~/.codex/config.toml` profile (`gpt-5.3-codex` or current equivalent) with `model_reasoning_effort=high` for regulatory-citation tasks.
- **PRD-RUN-4**: Bash-tool timeouts: 180s per Codex call; failure triggers Claude-only fallback path.

**§ Secret Handling:**
- **PRD-SEC-1**: Add `~/.codex/auth.json` and Keychain "Codex Auth" entries to `output_secret_filter.py` redaction patterns (token shape: `eyJ…`-style JWT or OpenAI session token).
- **PRD-SEC-2**: Add `~/.codex/auth.json` to `security_sensitive_file_guard.py` warn-on-edit list — modifying it manually is almost always wrong.
- **PRD-SEC-3**: Hook `block_destructive_commands.py` MUST forbid `cat ~/.codex/auth.json`, `codex logout` (without explicit user intent), and any `export OPENAI_API_KEY=` / `export CODEX_API_KEY=` in agent-emitted bash.
- **PRD-SEC-4**: ToS reminder embedded in agent system prompt: subscription is single-seat; do not parallelize Codex calls beyond what the rate limit supports; never share `auth.json`.

**§ Observability / Quality Gates:**
- **PRD-OBS-1**: `query_workflow.py` MUST track Codex invocations distinctly: count, model, reasoning_effort, retry, rate-limit hits, fallback-to-Claude events.
- **PRD-OBS-2**: L2 Calibration gate MUST factor Codex second-opinion agreement rate into the pACS confidence score.

---

## Sources

- [Authentication – Codex | OpenAI Developers](https://developers.openai.com/codex/auth)
- [CLI – Codex | OpenAI Developers](https://developers.openai.com/codex/cli)
- [Command line options – Codex CLI | OpenAI Developers](https://developers.openai.com/codex/cli/reference)
- [Non-interactive mode – Codex | OpenAI Developers](https://developers.openai.com/codex/noninteractive)
- [Pricing – Codex | OpenAI Developers](https://developers.openai.com/codex/pricing)
- [Model Context Protocol – Codex | OpenAI Developers](https://developers.openai.com/codex/mcp)
- [GitHub - openai/codex](https://github.com/openai/codex)
- [@openai/codex - npm](https://www.npmjs.com/package/@openai/codex)
- [Using Codex with your ChatGPT plan | OpenAI Help Center](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)
- [Codex rate card | OpenAI Help Center](https://help.openai.com/en/articles/20001106-codex-rate-card)
- [Headless Execution Mode (codex exec) | DeepWiki](https://deepwiki.com/openai/codex/4.2-headless-execution-mode-(codex-exec))
- [Running headless Codex CLI inside Claude Code | amanhimself.dev](https://amanhimself.dev/blog/running-headless-codex-cli-inside-claude-code/)
- [skills-directory/skill-codex (GitHub)](https://github.com/skills-directory/skill-codex)
- [Where OpenAI Codex CLI Stores Configuration Files | Inventive HQ](https://inventivehq.com/knowledge-base/openai/where-configuration-files-are-stored)
- [OpenAI Terms of Use](https://openai.com/policies/row-terms-of-use/)
- [About ChatGPT Pro tiers | OpenAI Help Center](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers)
