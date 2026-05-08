---
type: raw
round: round-04
created: 2026-04-28
teammate-id: 7
teammate-role: reliability-fallback-engineer
agent-id: a8c4f3219d5858ed7
assumption-axis: "외부 연동 — 신뢰성·폴백 (인용 fail-fast / 보강 graceful, 구독 CLI lapse 시 API 키 폴백 차단)"
original-prompt-ref: 00-context/teammate-config.md#teammate-7
sources-count: 8  # AWS Builders Lib, Hystrix, Nygard Release It, Google SRE, Stripe Idempotency, launchd man, caffeinate man, AWS WAF
local-execution-conflict: false
local-execution-note: "본 teammate는 사용자 anchor를 *런타임 강제*하는 패턴 제시 — safe_codex.sh / safe_gemini.sh 가 OPENAI_API_KEY/GEMINI_API_KEY 발견 시 exit 2 거부."
local-execution-tag-counts: { ok: 17, partial: 6, blocked: 0 }
cli-subscription-compliance: ok-enforcement  # 본 teammate가 사용자 anchor의 *런타임 enforcement* 메커니즘 정의
retry-incident: false
---

# Teammate 7: Reliability & Fallback Engineer
## Vaccine/Bio QA AI Consulting Agent — Reliability Specification

**Axis**: External integration failure handling. Fail-fast (citation correctness) vs graceful-degradation (trend/notification) decisions per integration.

**Operating posture**: In a vaccine/bio regulatory QA context, **a wrong answer is worse than no answer**. The system must default to refusal under uncertainty for any output that touches a citation, a CFR section number, a guidance ID, or a numeric specification. Latency, UX smoothness, and "always-on" availability are explicitly subordinate to correctness — a direct application of *절대 기준 1 (품질 최우선)*.

---

## 0. Reliability Posture & Tagging Convention

| Tag | Meaning | Used for |
|---|---|---|
| `[LOCAL-OK]` | Runs entirely on Mac, no network | PDF parsing, local mirror, cached snapshot, embedding inference |
| `[LOCAL-PARTIAL]` | Runs locally but invokes network | eCFR live fetch, PubMed eutils, Gemini CLI subscription |
| `[LOCAL-BLOCKED]` | Cannot run without network/cloud and has no fallback | (none acceptable in steady state — anything tagged this must have a `[LOCAL-OK]` or `[LOCAL-PARTIAL]` companion or be removed from the citation path) |

**Severity scale for QA correctness**:
- **HIGH** = could corrupt a citation, regulation text, numeric spec, or batch reference. **Must fail-fast**.
- **MED** = degraded UX or stale-but-directionally-correct trend data. **May degrade gracefully with explicit staleness banner**.
- **LOW** = cosmetic (formatting, link decoration, notification timing). **Always graceful**.

**Subscription-CLI rule (Hard Constraint 3) restated as a kill-switch**: any code path that on failure of `codex` / `gemini` subscription auth attempts an `OPENAI_API_KEY=` or `GEMINI_API_KEY=` re-invocation **MUST be rejected at code review** and **MUST be runtime-blocked** (see `block_destructive_commands.py` extension in §6).

---

## 1. Failure Mode Catalog

### 1.1 Citation pipeline (HIGH severity throughout)

| Integration | Failure mode | Detection signal | Severity | Notes |
|---|---|---|---|---|
| `pdftotext` / `pdfplumber` / `pymupdf` | binary not found | `which pdftotext` empty; `ImportError` | HIGH | Pre-flight required |
| `pdftotext` | malformed PDF, segfault | exit code 139, partial stdout | HIGH | Must not emit partial citation |
| `pdfplumber` page extract | page index out of range | `IndexError` | HIGH | Page number was hallucinated upstream |
| bbox coordinate extraction | bbox = (0,0,0,0) or negative | shape check on tuple | HIGH | Image crop would be empty/garbage |
| OCR fallback (`tesseract`) | low-confidence (<60) | `tesseract` `tsv` confidence column | HIGH | Refuse to cite OCR'd text below threshold |
| Image crop (`PIL.Image.crop`) | crop region exceeds page | `ValueError`, or output dim 0 | HIGH | |
| SHA-256 of source PDF mismatch | hash differs from manifest | hex compare | HIGH | Source was tampered or replaced |

### 1.2 Regulatory source fetch

| Integration | Failure mode | Detection signal | Severity | Notes |
|---|---|---|---|---|
| eCFR.gov (`ecfr.gov/api/...`) | 5xx | HTTP code | HIGH (if used as primary) | Fall back to local mirror |
| eCFR.gov | 4xx (404 on section) | HTTP 404 | HIGH | Section may have been renumbered |
| eCFR.gov | timeout | curl exit 28 | MED (cache exists) | |
| eCFR.gov | freshness check fails (last-amended > local mirror date) | header `X-Updated` vs local manifest | HIGH | Must surface staleness, not silently serve old |
| FDA guidance fetch | TLS handshake fail | curl exit 35 | MED | Certificate / network pinning |
| FDA guidance | redirect loop (301 → 301) | curl exit 47 | MED | |
| FDA guidance | content-type ≠ `application/pdf` | header parse | HIGH | Could be HTML error page rendered as "PDF" |
| EMA / ICH | 403 region block | HTTP 403 | MED | Use Wayback or manual mirror |
| Wayback Machine | snapshot date drift > N days from request | `Memento-Datetime` header | MED | Surface as staleness flag |
| PubMed eutils | rate-limit 429 | HTTP 429 + `Retry-After` | LOW | Backoff + retry |
| ClinicalTrials.gov v2 API | schema change | JSON shape validation | MED | Schema-pinned client |

### 1.3 LLM CLI integrations (subscription-mode)

| Integration | Failure mode | Detection signal | Severity | Subscription rule action |
|---|---|---|---|---|
| `codex` CLI | not installed | `command -v codex` empty | MED | Skip Codex stage, run Claude-only with notice |
| `codex` CLI | OAuth token expired | stderr `unauthorized` / `token expired` | MED | **Surface to user, do NOT prompt for API key** |
| `codex` CLI | rate-limited | stderr `rate limit` | MED | Cooldown + skip |
| `codex` CLI | OAuth revoked | stderr `revoked` / `403` | MED | Surface, do NOT switch mode |
| `codex` CLI | hung (>timeout) | wall-clock | MED | SIGTERM; skip stage |
| `gemini` CLI | not installed | `command -v gemini` empty | MED | Skip; Claude-only |
| `gemini` CLI | quota exceeded | stderr `quota` | MED | Skip; surface |
| `gemini` CLI | model deprecated | stderr `model not found` | HIGH (if doing long-context review of citation) | Refuse second-opinion; surface |
| `gemini` CLI | content blocked (safety) | stderr `safety filter` | LOW | Note in audit log; continue |

### 1.4 Auxiliary integrations

| Integration | Failure mode | Severity |
|---|---|---|
| Local embedding (sentence-transformers / Ollama) | model file missing | HIGH (no retrieval) |
| Local embedding | OOM | HIGH |
| FAISS index | corrupt / mmap fail | HIGH |
| Telegram bot send | network/4xx/5xx | LOW |
| Gmail SMTP | auth fail | LOW |
| `ripgrep` / `fd` | not installed | MED (search degraded) |
| File lock on SOT | stale lock from crashed prior run | MED |
| Disk full | `ENOSPC` on write | HIGH (state corruption risk) |

---

## 2. Strategy Decision Matrix

| Integration | Strategy | Rationale | Severity | Expected MTBF (local Mac, observed-class) |
|---|---|---|---|---|
| `pdftotext` / `pymupdf` | **fail-fast** | corrupt extraction → wrong CFR snippet | HIGH | weeks (binary stable) |
| bbox / image crop | **fail-fast** | empty image misleads reviewer | HIGH | days (depends on PDF zoo) |
| Source SHA-256 verification | **fail-fast** | tamper detection is the entire point | HIGH | rare; if it fires, never bypass |
| OCR (low confidence) | **fail-fast** | false text citation > no citation | HIGH | per-document |
| eCFR live fetch | **graceful** (fail-fast on freshness) | cached mirror is canonical; live is freshness check only | HIGH | months (eCFR uptime historically high) |
| FDA/EMA/ICH live fetch | **graceful** (degrade to local mirror with `[stale: <date>]` banner) | trend/context use; if used for primary citation, escalate to fail-fast | MED→HIGH | weeks |
| Wayback Machine | **graceful** (last-resort) | only invoked when primary down | MED | weeks |
| Codex CLI | **graceful → Claude-only** | second opinion is supplementary | MED | days–weeks (token expiry) |
| Gemini CLI | **graceful → Claude-only** | long-context review is supplementary | MED | days–weeks |
| PubMed/CT.gov | **graceful** | trend data, MED severity | MED | months |
| Telegram/Gmail | **graceful** (queue+retry) | notification, LOW severity | LOW | weeks |
| Local embedding | **fail-fast** | no retrieval = no grounded answer | HIGH | months |
| FAISS index | **fail-fast** + auto-rebuild offer | corrupt index = silent wrong neighbors | HIGH | months |
| Disk space | **fail-fast pre-flight** + periodic | partial writes corrupt SOT | HIGH | per-user-disk |
| SOT file lock | **fail-fast with operator prompt** | silent stale-lock removal hides crashes | MED | per-crash |

**Rule of thumb baked in**: anything in the **citation path** is fail-fast. Anything in the **enrichment path** (trend, second-opinion, notification) is graceful with explicit user-visible degradation banner. There is no third category.

---

## 3. Patterns Library

### 3.1 Pre-flight health probe `[LOCAL-OK]`

```bash
#!/usr/bin/env bash
# .claude/hooks/scripts/preflight_health.sh
set -uo pipefail

FAIL_HIGH=0
FAIL_MED=0
REPORT=$(mktemp)

check() {
  local name="$1" sev="$2" cmd="$3"
  if eval "$cmd" >/dev/null 2>&1; then
    echo "OK   [$sev] $name" >> "$REPORT"
  else
    echo "FAIL [$sev] $name" >> "$REPORT"
    [[ "$sev" == "HIGH" ]] && FAIL_HIGH=$((FAIL_HIGH+1))
    [[ "$sev" == "MED"  ]] && FAIL_MED=$((FAIL_MED+1))
  fi
}

# HIGH — citation path
check "pdftotext binary"        HIGH "command -v pdftotext"
check "pymupdf import"          HIGH "python3 -c 'import fitz'"
check "pdfplumber import"       HIGH "python3 -c 'import pdfplumber'"
check "tesseract binary"        HIGH "command -v tesseract"
check "local eCFR mirror"       HIGH "test -d \"$HOME/.cache/agentic/ecfr/title-21\""
check "FAISS index readable"    HIGH "python3 -c 'import faiss; faiss.read_index(\"$HOME/.cache/agentic/index.faiss\")'"
check "embedding model"         HIGH "test -f \"$HOME/.cache/agentic/models/all-MiniLM-L6-v2.bin\""
check "disk free >5GB"          HIGH "[ $(df -k \"$HOME\" | awk 'NR==2{print $4}') -gt 5242880 ]"

# MED — enrichment path
check "codex CLI present"       MED  "command -v codex"
check "gemini CLI present"      MED  "command -v gemini"
check "eCFR.gov reachable"      MED  "curl -sSf --max-time 5 -I https://www.ecfr.gov/ -o /dev/null"
check "PubMed eutils reachable" MED  "curl -sSf --max-time 5 -I https://eutils.ncbi.nlm.nih.gov/ -o /dev/null"
check "ripgrep"                 MED  "command -v rg"

cat "$REPORT"
echo "---"
echo "HIGH failures: $FAIL_HIGH | MED failures: $FAIL_MED"

if [[ "$FAIL_HIGH" -gt 0 ]]; then
  echo "BLOCKED: HIGH-severity integration unavailable. Refuse to start workflow." >&2
  exit 2
fi
exit 0
```

### 3.2 Retry with exponential backoff + decorrelated jitter `[LOCAL-OK]`

Reference: Marc Brooker, *Exponential Backoff and Jitter* (AWS Architecture Blog, 2015) — **decorrelated jitter** formula:

```
sleep_n = min(cap, random_between(base, sleep_{n-1} * 3))
```

```python
# .claude/hooks/scripts/_retry.py
import random, time, subprocess, sys
from typing import Callable, Tuple

def decorrelated_jitter(base: float = 1.0, cap: float = 60.0, attempts: int = 5):
    sleep = base
    for n in range(attempts):
        yield n, sleep
        sleep = min(cap, random.uniform(base, sleep * 3))

def retry(
    fn: Callable[[], Tuple[bool, str]],
    *,
    classify_retryable: Callable[[str], bool],
    base: float = 1.0,
    cap: float = 60.0,
    attempts: int = 5,
    integration: str = "unknown",
):
    last_err = ""
    for n, sleep in decorrelated_jitter(base, cap, attempts):
        ok, payload = fn()
        if ok:
            return payload
        last_err = payload
        if not classify_retryable(payload):
            raise RuntimeError(f"[{integration}] non-retryable: {payload}")
        time.sleep(sleep)
    raise RuntimeError(f"[{integration}] exhausted after {attempts} attempts: {last_err}")
```

### 3.3 Circuit breaker (Hystrix-style, three states) `[LOCAL-OK]`

```python
# .claude/hooks/scripts/_circuit_breaker.py
import json, time, fcntl, os
from pathlib import Path
from enum import Enum

STATE_DIR = Path.home() / ".cache" / "agentic" / "breakers"
STATE_DIR.mkdir(parents=True, exist_ok=True)

class State(str, Enum):
    CLOSED = "closed"
    OPEN = "open"
    HALF_OPEN = "half_open"

class Breaker:
    def __init__(self, name: str, fail_threshold=5, window_s=60, cooldown_s=120):
        self.name = name
        self.path = STATE_DIR / f"{name}.json"
        self.fail_threshold = fail_threshold
        self.window_s = window_s
        self.cooldown_s = cooldown_s

    def _load(self):
        if not self.path.exists():
            return {"state": State.CLOSED, "failures": [], "opened_at": 0}
        with open(self.path) as f:
            fcntl.flock(f, fcntl.LOCK_SH)
            return json.load(f)

    def _save(self, s):
        with open(self.path, "w") as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            json.dump(s, f)

    def allow(self) -> bool:
        s = self._load(); now = time.time()
        if s["state"] == State.OPEN:
            if now - s["opened_at"] >= self.cooldown_s:
                s["state"] = State.HALF_OPEN; self._save(s); return True
            return False
        return True

    def record_success(self):
        s = self._load()
        s["state"] = State.CLOSED; s["failures"] = []; s["opened_at"] = 0
        self._save(s)

    def record_failure(self):
        s = self._load(); now = time.time()
        s["failures"] = [t for t in s["failures"] if now - t <= self.window_s] + [now]
        if s["state"] == State.HALF_OPEN or len(s["failures"]) >= self.fail_threshold:
            s["state"] = State.OPEN; s["opened_at"] = now
        self._save(s)
```

### 3.4 Timeout budgeting per workflow step `[LOCAL-OK]`

```python
STEP_BUDGETS = {
    "research":      300,
    "planning":      120,
    "implementation":900,
}
INTEGRATION_BUDGETS = {
    "ecfr_live":      8,
    "fda_pdf_fetch":  20,
    "pubmed_eutils":  10,
    "wayback":        15,
    "codex_cli":      120,
    "gemini_cli":     180,
}
```

```bash
# Bash deadline wrapper
with_deadline() {
  local secs="$1"; shift
  ( "$@" ) & pid=$!
  ( sleep "$secs"; kill -TERM "$pid" 2>/dev/null ) & killer=$!
  wait "$pid"; rc=$?
  kill "$killer" 2>/dev/null
  return $rc
}
with_deadline 8 curl -sSf https://www.ecfr.gov/api/...
```

### 3.5 Idempotency keys `[LOCAL-OK]`

```python
import hashlib, json
from pathlib import Path

CACHE = Path.home() / ".cache" / "agentic" / "idem"
CACHE.mkdir(parents=True, exist_ok=True)

def idem_key(integration: str, params: dict) -> str:
    blob = json.dumps({"i": integration, "p": params}, sort_keys=True).encode()
    return hashlib.sha256(blob).hexdigest()[:32]

def memoize(integration: str, params: dict, fn):
    k = idem_key(integration, params)
    p = CACHE / f"{k}.json"
    if p.exists():
        return json.loads(p.read_text())
    out = fn()
    p.write_text(json.dumps(out))
    return out
```

### 3.6 Bulkhead `[LOCAL-OK]`

```python
import threading
SEMAPHORES = {
    "ecfr_live":     threading.Semaphore(2),
    "pubmed":        threading.Semaphore(3),
    "codex_cli":     threading.Semaphore(1),
    "gemini_cli":    threading.Semaphore(1),
    "pdf_extract":   threading.Semaphore(4),
}
def call(integration, fn, *a, **kw):
    sem = SEMAPHORES[integration]
    if not sem.acquire(timeout=30):
        raise RuntimeError(f"{integration} bulkhead full")
    try: return fn(*a, **kw)
    finally: sem.release()
```

### 3.7 Subscription-CLI wrapper that refuses API-key fallback (Hard Constraint 3) `[LOCAL-PARTIAL]`

```bash
# .claude/hooks/scripts/safe_codex.sh
#!/usr/bin/env bash
set -uo pipefail
if [[ -n "${OPENAI_API_KEY:-}" ]]; then
  echo "REFUSE: OPENAI_API_KEY set — subscription-CLI mode required (constraint 3)." >&2
  exit 2
fi
if ! command -v codex >/dev/null; then
  echo "DEGRADE: codex CLI not installed — falling back to Claude-only." >&2
  exit 10
fi
out=$(codex "$@" 2>&1); rc=$?
if [[ $rc -ne 0 ]]; then
  case "$out" in
    *"unauthorized"*|*"token expired"*|*"revoked"*)
      echo "DEGRADE: codex auth issue — DO NOT switch to API-key mode." >&2
      exit 10 ;;
    *"rate limit"*) echo "DEGRADE: codex rate-limited." >&2; exit 10 ;;
    *) echo "ERROR: codex failed: $out" >&2; exit 1 ;;
  esac
fi
echo "$out"
```

A symmetric `safe_gemini.sh` exists with `GEMINI_API_KEY` / `GOOGLE_API_KEY` checks. The orchestrator interprets exit 10 as "skip stage, surface degradation banner, continue with Claude-only".

---

## 4. Fallback Chain Ranked Lists — Top 10 Domain Operations

### Op 1: "Find regulation 21 CFR 211.84 text" (HIGH)
1. Local mirror `~/.cache/agentic/ecfr/title-21/part-211/section-211.84.html` `[LOCAL-OK]`
2. Live fetch `https://www.ecfr.gov/api/versioner/v1/full/.../title-21.xml?part=211&section=211.84` with freshness validation `[LOCAL-PARTIAL]`
3. Wayback `web.archive.org` snapshot ≤ 90 days old `[LOCAL-PARTIAL]`
4. Manually downloaded PDF in `~/Documents/regulatory-archive/` with SHA-256 verified `[LOCAL-OK]`
5. **ABORT** — refuse, surface "could not verify section 211.84 text from a trusted local or live source"

### Op 2: "Find ICH Q7 §5.40 wording" (HIGH)
1. Local ICH PDF mirror with SHA-256 manifest match `[LOCAL-OK]`
2. ICH official PDF live fetch `[LOCAL-PARTIAL]`
3. Wayback snapshot of same ICH URL `[LOCAL-PARTIAL]`
4. **ABORT**

### Op 3: "Recent FDA warning letters mentioning data integrity" (MED — trend)
1. Local cached FDA WL index (rebuilt nightly via launchd) `[LOCAL-OK]`
2. Live `fda.gov/inspections-compliance-enforcement` scrape `[LOCAL-PARTIAL]`
3. Wayback snapshot of WL index `[LOCAL-PARTIAL]`
4. Cached snapshot with `[stale: 2026-04-10]` banner `[LOCAL-OK]`
5. Surface "trend data unavailable" — do NOT fabricate

### Op 4: "Extract text+bbox+image of cited paragraph from a guidance PDF" (HIGH)
1. `pymupdf` `page.get_text("dict")` + bbox + `page.get_pixmap(clip=bbox)` `[LOCAL-OK]`
2. `pdfplumber` text + chars + crop image `[LOCAL-OK]`
3. `pdftotext -layout` + heuristic bbox `[LOCAL-OK]`
4. Tesseract OCR over rendered page, **min confidence 80** `[LOCAL-OK]`
5. **ABORT** — never return citation without bbox

### Op 5: "Verify a CFR section number still exists" (HIGH)
1. eCFR live `versioner` API freshness check `[LOCAL-PARTIAL]`
2. Local mirror `last_updated` field within 30 days `[LOCAL-OK]`
3. Wayback snapshot showing section header `[LOCAL-PARTIAL]`
4. **ABORT** — flag answer as "section existence not verified within 30-day freshness window"

### Op 6: "Second-opinion review using Gemini long context" (MED)
1. Gemini CLI subscription mode (`safe_gemini.sh`) `[LOCAL-PARTIAL]`
2. **ABORT to Claude-only with notice**. Do **not** fall back to API key (Hard Constraint 3).

### Op 7: "Third-party adversarial critique using Codex" (MED)
1. Codex CLI subscription mode (`safe_codex.sh`) `[LOCAL-PARTIAL]`
2. Internal `@reviewer` subagent (Claude-only) `[LOCAL-OK]`
3. Skip critique stage with banner

### Op 8: "Industry trend search — mRNA stability platforms 2024–2026" (MED)
1. PubMed eutils + ClinicalTrials.gov v2 + WebSearch (parallel, bulkheaded) `[LOCAL-PARTIAL]`
2. Wayback for any source returning 5xx `[LOCAL-PARTIAL]`
3. Local cached prior trend snapshot with staleness flag `[LOCAL-OK]`
4. Surface "trend sources unavailable; answering from training data only — flag for human review"

### Op 9: "Embedding-based retrieval of internal SOPs" (HIGH)
1. Local FAISS index + sentence-transformers `[LOCAL-OK]`
2. If index corrupt → offer rebuild from source corpus `[LOCAL-OK]`
3. **ABORT** — without grounded retrieval, do not answer SOP questions

### Op 10: "Notify user via Telegram/Gmail of long-running result" (LOW)
1. Telegram bot `[LOCAL-PARTIAL]`
2. Gmail SMTP `[LOCAL-PARTIAL]`
3. macOS `osascript -e 'display notification ...'` `[LOCAL-OK]`
4. Append to `~/.cache/agentic/notifications.ndjson`; user reads on next session

---

## 5. Disaster Recovery Playbooks

### DR-1: macOS reboot mid-workflow

```python
# .claude/hooks/scripts/_checkpoint.py
import json, os, tempfile
from pathlib import Path
SOT = Path("workflow.sot.md")
CKPT = Path(".claude/context-snapshots/checkpoint.json")

def write_checkpoint(step: str, completed: list[str], pending: list[str]):
    CKPT.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=CKPT.parent)
    with os.fdopen(fd, "w") as f:
        json.dump({"step": step, "done": completed, "pending": pending}, f)
    os.replace(tmp, CKPT)

def resume():
    if not CKPT.exists(): return None
    return json.loads(CKPT.read_text())
```

### DR-2: APFS corruption / disk full
- Pre-flight checks free space ≥ 5 GB.
- Periodic mid-flight check every 60 s — on `ENOSPC`, fail-fast.
- Recovery: `diskutil verifyVolume /`, restore from time machine.

### DR-3: macOS sleep during long-running task
```bash
caffeinate -i -s -t 7200 ./run_workflow.sh
```
For scheduled runs, prefer `launchd` with `LaunchOnlyOnce=false` + `RunAtLoad=true` + `WatchPaths`; do NOT use `cron`.

### DR-4: Network change (Wi-Fi switch, VPN reconnect)
- Detect via `route -n get default | grep interface` snapshot at start vs mid-flight.
- On change: open all live-fetch breakers preemptively for 30 s, drain in-flight requests, force re-resolution.
- Do NOT auto-retry the in-flight request until breaker half-opens.

### DR-5: Claude Code crashes / context overflow
- Existing `Context Preservation System` covers this (`save_context.py`, `restore_context.py`).
- On `SessionStart`, read `checkpoint.json` and emit `[CHECKPOINT FOUND: step=X, pending=[...]]`.
- Hard rule: do NOT redo any HIGH-severity step that already has a SOT-recorded `verified_sha256`.

### DR-6: Stale lock on SOT
```python
import os, psutil, json, sys
def acquire_sot_lock(path):
    lk = path.with_suffix(".lock")
    if lk.exists():
        d = json.loads(lk.read_text())
        if psutil.pid_exists(d["pid"]):
            print(f"SOT in use by PID {d['pid']} since {d['started']}", file=sys.stderr); sys.exit(2)
        else:
            print(f"Stale SOT lock from dead PID {d['pid']}. Run with --force-unlock to reclaim.", file=sys.stderr); sys.exit(2)
    lk.write_text(json.dumps({"pid": os.getpid(), "started": __import__("datetime").datetime.utcnow().isoformat()}))
```

---

## 6. Auditability Requirements (failure events)

**Format**: NDJSON, append-only, `~/.local/state/agentic/failures.ndjson`. Rotation: daily; retention 365 days.

**Required fields per event**:
- `ts` (UTC ISO-8601), `workflow_id`, `step`, `integration`, `severity`, `failure_mode`, `detection_signal`, `attempt`, `breaker_state_before/_after`, `fallback_taken`, `staleness_days`, `user_visible` (bool), `outcome` ("answered_with_banner" | "refused" | "recovered"), `request_idem_key`, `source_sha256`, `operator_action`

**Hook integration**:
- **PostToolUse** (Bash, WebFetch, Edit, Write): new `failure_audit.py` hook parses tool exit + stderr; non-zero/match patterns → emit NDJSON line.
- **Stop**: `generate_context_summary.py` extended to render Failure Summary section + tripwire flag.
- **Refuse-to-answer events** must be emitted with `outcome: "refused"` and SOT entry must contain `refusal_reason` field.

**Tripwire** (must alert): `severity == "HIGH"` AND `outcome == "answered_with_banner"`. Impossible by construction — if appears, treat as reliability bug.

---

## 7. Parking Lot

1. **SLO definition** — once observed MTBF data accumulates (~30 days), define explicit SLOs.
2. **Chaos-engineering harness** — periodic injection of `pdftotext` segfault, eCFR 503, codex `unauthorized`, FAISS corruption.
3. **Differential-citation verification** — render bbox image with `pymupdf` AND `pdfplumber`, compare pixel-hash.
4. **Cross-CLI agreement gate** — when both Codex and Gemini available, require ≥2-of-3 agreement (Claude+Codex+Gemini) on regulatory interpretation.
5. **Wayback freshness window policy** — currently 90 days for Op 1; should be per-source (CFR vs FDA WLs).
6. **Lockfile across multiple Claude Code sessions** — per-user advisory lock daemon.
7. **Encryption-at-rest of audit log** — `failures.ndjson` may contain query content; FileVault-only + per-line redaction.
8. **Notification de-duplication** — current §4 Op 10 may produce duplicate user notifications.
9. **Embedding model upgrade path** — automated detection of model-version mismatch.
10. **Subscription-CLI auth-renewal automation** — UserPromptSubmit hook detects "Codex auth issue" pattern, surfaces `codex login` reminder *without* offering API-key fallback.

---

## Key references cited

- Marc Brooker, *Exponential Backoff and Jitter* (AWS Architecture Blog, 2015)
- Netflix Hystrix wiki — circuit breaker three-state machine
- Michael T. Nygard, *Release It!* 2nd ed. — Bulkhead, Circuit Breaker, Timeout, Steady State
- Google SRE Book ch. 22 — Addressing Cascading Failures
- Google SRE Workbook — Non-Abstract Large System Design
- Stripe Engineering — *Designing Robust and Predictable APIs with Idempotency* (2017)
- Apple Developer — `launchd.plist(5)`, `caffeinate(8)`
- AWS Well-Architected Framework — Reliability Pillar REL11
