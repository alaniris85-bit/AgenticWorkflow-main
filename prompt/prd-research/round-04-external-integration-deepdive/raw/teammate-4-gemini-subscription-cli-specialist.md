---
type: raw
round: round-04
created: 2026-04-28
teammate-id: 4
teammate-role: gemini-subscription-cli-specialist
agent-id: ac099aab7c4300dc5
assumption-axis: "외부 연동 — Gemini 구독 CLI (도메인 고정 제약 NEW). API 키 경로 일체 BLOCKED."
original-prompt-ref: 00-context/teammate-config.md#teammate-4
sources-count: 12
local-execution-conflict: false
local-execution-note: "API 키 / Vertex / 제3자 OAuth 토큰 프록시 모든 경로 BLOCKED 박제. Google ToS 명시 위반 케이스(OpenClaw 등)도 박제."
local-execution-tag-counts: { ok: 1, partial: 1, blocked: 6 }  # ok=Gemini CLI direct / partial=subprocess via Bash / blocked=API key 경로 6종
cli-subscription-compliance: ok-primary
retry-incident: false
---

# Teammate 4 Report — Gemini Subscription CLI Specialist

**Currency note (2026-04-27):** Knowledge cutoff is January 2026; sources below were re-fetched live. The "Gemini 3 Pro" model name and the Pro/Ultra-tier auto-detection feature were both rolled out in the second half of 2025 and have stabilized. Quota numbers verified against `geminicli.com/docs/resources/quota-and-pricing/` as of the search date.

---

## 1. TL;DR Table

| Tool / Path | Subscription-OAuth supported? | LOCAL-* | Recommendation |
|---|---|---|---|
| **`@google/gemini-cli` — "Sign in with Google" (OAuth)** | YES — official, free Code Assist for Individuals tier; auto-upgrades when the same Google account holds Google AI Pro / Ultra | **LOCAL-OK** | **PRIMARY PATH.** Use this from Claude Code via headless `gemini -p`. |
| `@google/gemini-cli` — "Gemini API Key" mode (`GEMINI_API_KEY`) | NO — bypasses subscription, bills the Gemini API | **LOCAL-BLOCKED** | Forbidden by user rule. |
| `@google/gemini-cli` — "Vertex AI" mode (`GOOGLE_API_KEY` + `GOOGLE_GENAI_USE_VERTEXAI=true`) | NO — separate Vertex billing, not the consumer subscription | **LOCAL-BLOCKED** | Forbidden by user rule. |
| `google-genai` Python SDK with `GOOGLE_API_KEY` | NO — direct Gemini API | **LOCAL-BLOCKED** | Forbidden. |
| Vertex AI service-account / REST | NO — different billing surface | **LOCAL-BLOCKED** | Forbidden. |
| Third-party wrappers around Gemini CLI OAuth (e.g., "OpenClaw") | NO — **explicitly prohibited by Google ToS** ("violation … may be grounds for suspension or termination") | **LOCAL-BLOCKED** | Do NOT proxy the OAuth token. Always invoke the official `gemini` binary as a subprocess. |

---

## 2. Gemini CLI Deep-Dive (Subscription Path)

### 2.1 Install
```bash
# Requires Node.js (the repo ships an .nvmrc; Node 20+ is the de-facto floor in 2025/2026)
npm install -g @google/gemini-cli
gemini --version
```
Alternatives: `npx @google/gemini-cli`, Homebrew, MacPorts. Source: [github.com/google-gemini/gemini-cli README](https://github.com/google-gemini/gemini-cli).

### 2.2 Auth — "Sign in with Google" (the only allowed mode)
On first launch, run `gemini` with **no env vars set** and pick "Login with Google" from the auth menu. A browser window opens for Google OAuth; on success, the CLI says *"Your credentials will be cached locally for future sessions."*

**Token storage on macOS** (verified-but-mixed evidence — flag as imperfectly documented):
- Primary modern path: macOS Keychain (libsecret on Linux, Credential Manager on Windows) when `OAuthCredentialStorage` is used.
- Fallback / legacy file: `~/.gemini/tokens.json` (the source's `initOauthClient` checks here first per third-party code-readers; not officially documented in the CLI README).
- Settings file (NOT secrets): `~/.gemini/settings.json`. Optional env file: `~/.gemini/.env`.

The official authentication doc (`geminicli.com/docs/get-started/authentication/`) does **not** disclose the exact token file path — treat the path as an implementation detail subject to change. Do not parse or copy the token; let the CLI manage it.

**To force-reauth or switch accounts:** delete `~/.gemini/tokens.json` (and clear the Keychain entry "Gemini CLI" / "Google OAuth Gemini") then re-run `gemini`. There is no officially documented `gemini auth logout` subcommand as of the current docs.

**Paid Code Assist users (Workspace Standard/Enterprise):** must additionally export `GOOGLE_CLOUD_PROJECT="your-project-id"` before running `gemini`. **Google AI Pro / Ultra individual subscribers do NOT need this**; the CLI auto-detects the higher entitlement from the Google account itself (per the Google blog post "Google AI Pro and Ultra subscribers now get Gemini CLI and Gemini Code Assist with higher limits").

### 2.3 Quota table per subscription tier (verified)

Source: [geminicli.com/docs/resources/quota-and-pricing/](https://geminicli.com/docs/resources/quota-and-pricing/)

| Auth | Tier | Daily req limit | Per-minute (README) | Note |
|---|---|---|---|---|
| Google account | Code Assist for Individuals (free) | **1,000 / day** | **60 / min** | Default after OAuth login, no subscription needed |
| Google account | **Google AI Pro** (subscription) | **1,500 / day** | (unstated, ≥60/min) | Auto-detected on same Google account |
| Google account | **Google AI Ultra** (subscription) | **2,000 / day** | (unstated) | Auto-detected on same Google account |
| Google Workspace | Code Assist Standard | 1,500 / day | — | Requires `GOOGLE_CLOUD_PROJECT` |
| Google Workspace | Code Assist Enterprise | 2,000 / day | — | Requires `GOOGLE_CLOUD_PROJECT` |

The docs state: *"Model requests will be made across the Gemini model family as determined by Gemini CLI."* No explicit Pro→Flash auto-fallback is documented; on quota exhaustion the API returns **HTTP 429 "Resource exhausted"** (per FAQ). GitHub issue #13222 reports the Pro daily quota can be hit in 20–30 min of heavy CLI use even on Code Assist Standard — plan for fallback.

### 2.4 Headless / non-interactive invocation (the way Claude Code calls it)

Source: [docs/cli/headless.md](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/headless.md)

Headless mode triggers when (a) `-p`/`--prompt` is supplied, OR (b) the CLI runs in a non-TTY environment.

**Flags relevant to Claude Code orchestration:**

| Flag | Purpose |
|---|---|
| `-p, --prompt "<text>"` | Run one query, print result, exit |
| `--output-format json` | Single JSON object: `{response, stats, error?}` |
| `--output-format stream-json` | NDJSON events: `init`, `message`, `tool_use`, `tool_result`, `error`, `result` |
| `-m, --model gemini-2.5-pro` \| `gemini-2.5-flash` | Model selection (Gemini 3 Pro available on supported tiers) |
| `--include-directories src,docs` | Add directory context to the request |
| `--yolo` | Auto-approve all tool actions (use with care) |
| `--approval-mode auto_edit` | Granular approval policy |
| `--sandbox` | Run tool execution inside Docker/Podman (Linux) or **Seatbelt** (macOS). Customize with `SANDBOX_FLAGS` env. |
| stdin pipe | `cat README.md \| gemini --prompt "Summarize this"` works |

**Exit codes:** `0` success · `1` general/API failure · `42` input error · `53` turn-limit exceeded.

### 2.5 Exact bash example for Claude Code to invoke (vaccine/bio QA)

```bash
# Long-context regulatory PDF analysis with subscription auth (no API key set)
unset GEMINI_API_KEY GOOGLE_API_KEY GOOGLE_GENAI_USE_VERTEXAI

# Single-shot, JSON output, Pro model, with PDF on stdin
RESPONSE_JSON="$(cat /path/to/21CFR-part211.pdf | gemini \
  --model gemini-2.5-pro \
  --output-format json \
  --sandbox \
  -p "You are a cGMP regulatory analyst. Identify every section of 21 CFR Part 211 that pertains to vaccine bulk-substance stability testing. For each, return: section number, exact-quote citation (≤80 words), and page number. Output strictly as JSON array.")"

# Parse with jq
echo "$RESPONSE_JSON" | jq -r '.response'
echo "$RESPONSE_JSON" | jq '.stats'   # token usage + latency
```

Streaming variant for long PDFs (lets Claude Code progressively forward chunks):
```bash
gemini -p "..." --output-format stream-json | jq -c 'select(.type=="message")'
```

**Critical:** Run with `unset GEMINI_API_KEY GOOGLE_API_KEY` so the CLI uses the cached OAuth credential, not an API key. If either env var is set, the CLI silently switches auth mode and the user's subscription is bypassed.

---

## 3. Domain Value Proposition (Gemini vs Claude for vaccine/bio QA)

| Capability | Gemini (via subscription CLI) | Claude (already in Claude Code) | Verdict |
|---|---|---|---|
| **1M-token context window** (Gemini 2.5 Pro / 3 Pro both ≥1M) | YES — load entire 21 CFR 200/600/610, ICH Q1A–Q14, EU GMP Annex 1, USP <1207> in one shot | Claude Opus 4.7 [1m] also offers 1M tokens, but per-call/concurrency budgets differ | **Tie on raw window;** use Gemini when Claude's effective output budget is exhausted on the same call, or for a true single-shot whole-corpus pass |
| **Google Search grounding** (built-in tool, citations to live web) | YES — native `google_web_search` tool, no MCP needed | Claude has WebSearch but its grounding is provider-side text snippets | **Gemini wins** for industry-trend / live regulatory-news questions where freshly-indexed sources matter (e.g., "what did EMA publish last week on mRNA platform changes?") |
| **PDF multimodal (page images + tables)** | YES — Gemini reads PDF bytes directly, including tables and figures | Claude Code can read PDFs natively too, including page images | **Tie**, slight edge to Gemini for very large multi-hundred-page PDFs where Claude's session would compress earlier |
| **Second-opinion / adversarial review** | YES — different model family, useful for L2 calibration | Claude reviewer.md sub-agent already exists | **Gemini adds genuine model-diversity value** for the AGENTS.md L2 review gate |
| **Translation (en↔ko)** | Strong, especially for bio/pharma terminology | Claude is also strong; project already uses `@translator` sub-agent | **Use Claude as primary; Gemini as fallback** when glossary needs verification |
| Cost (subscription mode) | **Free up to daily quota** under user's existing Google AI Pro / Ultra. No metered billing on this path. | Already paid (Claude subscription) | Net-zero incremental cost — that's the whole point |

**Honest overlap call:** For pure long-context PDF reading, Claude Opus 4.7 [1m] handles most of the day-to-day load. Gemini's three differentiators that justify wiring it in:
1. **Google Search grounding** is the single biggest non-overlap (industry-trend questions).
2. **Model diversity for L2 review** improves calibration.
3. **Free quota headroom** when Claude budget is tight on a particular workflow run.

---

## 4. BLOCKED List (with rationale)

| Path | Why blocked |
|---|---|
| `google-genai` Python SDK with `GOOGLE_API_KEY` | Direct Gemini API billing; bypasses user subscription. **LOCAL-BLOCKED.** |
| Vertex AI Python SDK / `aiplatform` with service account | Vertex billing, separate from Google AI Pro/Ultra. **LOCAL-BLOCKED.** |
| Direct REST to `generativelanguage.googleapis.com` with API key | Same — API-key billing. **LOCAL-BLOCKED.** |
| `GEMINI_API_KEY=...` exported in any shell that invokes `gemini` | Switches CLI to API-key mode silently. Must be `unset` before invocation. **LOCAL-BLOCKED env var.** |
| Third-party CLI wrappers around the OAuth token (e.g., "OpenClaw", forks that read `~/.gemini/tokens.json`) | **Explicitly prohibited by Google ToS** — verbatim: *"Directly accessing the services powering Gemini CLI … using third-party software, tools, or services (for example, using OpenClaw with Gemini CLI OAuth) is a violation of applicable terms and policies."* Account suspension risk. **LOCAL-BLOCKED.** |
| Re-using the cached OAuth token from another binary | Same ToS clause. Always shell out to the official `gemini` binary. |

**Borderline (call it out in the PRD):** Calling the official `gemini` binary as a subprocess from Claude Code is **not** equivalent to "third-party software accessing the OAuth token." Claude Code is launching the official client, which then performs auth on its own. This is the standard scripted/headless pattern Google itself documents (`docs/cli/headless.md`, "Automate tasks with headless mode"). This pattern appears sanctioned. The ToS prohibition targets reverse-engineered token reuse, not subprocess invocation of the official binary. *Source documents do not explicitly bless either reading — flag as residual ToS interpretation risk in the PRD.*

---

## 5. Failure Modes & Fallbacks

| Failure | Symptom | Mitigation |
|---|---|---|
| Daily quota exhausted | HTTP 429, `error.code=RESOURCE_EXHAUSTED` in JSON output, exit 1 | Catch in Claude Code; retry with `--model gemini-2.5-flash` (separate quota pool); fall back to Claude for the same task |
| OAuth token expired / revoked | Auth prompt re-appears; in headless mode, exits 1 with auth error | Surface to user: "run `gemini` interactively once to re-auth"; do NOT script a re-auth flow |
| Network down | Connection error, exit 1 | Fall back to Claude (which has its own network path) |
| `GEMINI_API_KEY` accidentally set in shell | CLI silently uses API key, billing leak | Wrapper script: `env -i HOME=$HOME PATH=$PATH gemini …` to scrub all `GEMINI_*` and `GOOGLE_*` vars except `GOOGLE_CLOUD_PROJECT` if needed |
| Pro model not granted on this account | Falls back to Flash silently | Verify with `gemini --model gemini-2.5-pro -p "model check" --output-format json` and inspect `stats.model` |
| ToS suspension (e.g., user installed a third-party wrapper earlier) | 403 on auth | Documented as recoverable via Google appeal; non-recoverable from CLI side |
| Sandbox flag fails on macOS without Docker | Falls back to Seatbelt or errors | Document that `--sandbox` on Mac uses Seatbelt; do not require Docker |
| Multi-account confusion | CLI uses last-logged-in account | Document the single-account assumption; pin via Keychain entry |

---

## 6. PRD Reflection Points

The PRD must call this out in **at least three sections**:

1. **§ Auth & Setup** — A "Subscription-only Auth" callout block:
   - One-time: `npm install -g @google/gemini-cli && gemini` → choose "Sign in with Google" → browser OAuth.
   - All scripted invocations must `unset GEMINI_API_KEY GOOGLE_API_KEY GOOGLE_GENAI_USE_VERTEXAI` before calling `gemini`.
   - Verification check (run on `/install`): `gemini -p "ping" --output-format json` should succeed without any of those env vars set.

2. **§ Model Router / Capability Matrix** — Define explicit routing rules:
   - **Long-context regulatory PDF (>500 pages or whole-CFR scan):** primary Gemini 2.5 Pro via subscription CLI, fallback Claude Opus 4.7 [1m].
   - **Industry-trend / live-web questions:** primary Gemini (Google Search grounding), no Claude fallback for grounding (Claude does not ground identically).
   - **L2 adversarial review:** Gemini as second model alongside `@reviewer.md` Claude sub-agent.
   - **All other tasks:** Claude.

3. **§ Fallback Chain** — Document the cascade:
   `Gemini Pro (subscription) → Gemini Flash (subscription, separate quota) → Claude Opus 4.7 [1m] → human escalation`. Trigger conditions: 429, network, ToS error.

4. **§ Compliance / ToS** — Add a non-negotiable note:
   - Only invoke the official `@google/gemini-cli` binary; never extract `~/.gemini/tokens.json`, never proxy the OAuth token.
   - Subscription auth (no API key) is the only sanctioned path.
   - Forbid any third-party Gemini wrapper that reads the cached OAuth credential.

5. **§ Observability** — Capture `stats.model`, `stats.tokens`, and `stats.latency` from each Gemini JSON response into the SOT (per AgenticWorkflow's `query_workflow.py` schema) so quota burn-down is visible.

---

## Sources

- [google-gemini/gemini-cli (GitHub README)](https://github.com/google-gemini/gemini-cli)
- [Headless Mode reference (official docs)](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/headless.md)
- [Gemini CLI Headless Mode (geminicli.com)](https://geminicli.com/docs/cli/headless/)
- [Sandboxing in Gemini CLI](https://google-gemini.github.io/gemini-cli/docs/cli/sandbox.html)
- [Gemini CLI Authentication Setup](https://geminicli.com/docs/get-started/authentication/)
- [Gemini CLI: Quotas and pricing](https://geminicli.com/docs/resources/quota-and-pricing/)
- [Google blog: AI Pro/Ultra get higher Gemini CLI limits](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-cli-code-assist-higher-limits/)
- [Gemini CLI: License, Terms of Service, and Privacy Notices](https://geminicli.com/docs/resources/tos-privacy/)
- [Gemini Code Assist FAQs (Google for Developers)](https://developers.google.com/gemini-code-assist/resources/faqs)
- [Gemini CLI on Gemini Code Assist (Google for Developers)](https://developers.google.com/gemini-code-assist/docs/gemini-cli)
- [GitHub issue #13222 — Pro daily quota exhausted quickly](https://github.com/google-gemini/gemini-cli/issues/13222)
- [Where Gemini CLI Stores Configuration Files (Inventive HQ)](https://inventivehq.com/knowledge-base/gemini/where-configuration-files-are-stored)
