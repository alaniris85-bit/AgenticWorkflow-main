---
type: raw
round: round-04
created: 2026-04-28
teammate-id: 6
teammate-role: data-flow-architect
agent-id: a40b171507e2b3960
assumption-axis: "외부 연동 — 데이터 흐름 (real-time vs batch, SOT 5 surfaces, evidence chain DDL)"
original-prompt-ref: 00-context/teammate-config.md#teammate-6
sources-count: 8
local-execution-conflict: false
local-execution-note: "본 teammate가 권고하는 패턴 모두 LOCAL-OK 또는 LOCAL-PARTIAL. 명시적 LOCAL-BLOCKED 권고 ZERO."
local-execution-tag-counts: { ok: 14, partial: 5, blocked: 0 }
cli-subscription-compliance: ok  # 모델 호출 라우팅을 SOT 단계에서 분리, 구독 CLI 결과를 evidence chain에 기록
retry-incident: false
---

# Teammate 6: Data Flow Architect — Vaccine/Bio QA Consulting Agent

**Axis**: shape of data movement between Claude Code, MCP servers, local CLIs, regulatory data sources, and user output channels.

**Tag legend**: `[LOCAL-OK]` runs entirely on the Mac, `[LOCAL-PARTIAL]` needs occasional outbound network, `[LOCAL-BLOCKED]` cannot be done locally without an external service.

Throughout this document I borrow the existing project's atomic-write idiom (`tempfile.mkstemp` → `os.rename`, `fcntl.flock`) found in `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/hooks/scripts/_context_lib.py` (lines 2257-2285) and the single-writer SOT rule from `AGENTS.md` §75-81. The "five state surfaces" idea is mapped onto the same `state.yaml` SOT discipline already used by the workflow-generator skill (`.claude/skills/workflow-generator/references/state.yaml.example`).

---

## 1. Real-time vs Batch Decision Matrix

| Operation | Mode | Rationale | Tag | Cadence | Failure mode |
|---|---|---|---|---|---|
| User Q&A in Claude Code | **Real-time** | Interactive; latency = UX | `[LOCAL-OK]` (model call partial) | On demand | Retry with backoff in same session |
| Inbound regulatory PDF arrival (drag into folder) | **Real-time (file-watch)** | User expects "drop and ingest"; small N per drop | `[LOCAL-OK]` | fswatch event | Move to `failed/`, write `.error` sidecar |
| Bulk historical PDF import (1000s of files) | **Batch** | Long-running; embedding API rate-limited | `[LOCAL-PARTIAL]` (embeddings) | One-shot via `launchctl` | Resume from `.processed` markers |
| Regulatory delta poll (FDA/EMA/MFDS RSS) | **Batch (cron)** | Sources publish daily; polling >hourly is rude | `[LOCAL-PARTIAL]` | `launchd` 06:00, 18:00 KST | If feed unreachable, keep last-good ETag |
| EMA/FDA RSS push (when feed supports SSE) | **Real-time (SSE)** | Cheaper than polling for live agencies | `[LOCAL-PARTIAL]` | Long-lived | Reconnect with exponential backoff |
| Embedding refresh (corpus rebuild) | **Batch** | Idempotent; should not block QA | `[LOCAL-OK]` if local model, else `[LOCAL-PARTIAL]` | Weekly Sunday 02:00 | Rebuild from `corpus/` snapshot |
| Citation verifier (page text == quoted text) | **Real-time** in Q&A inquiry path | Must run before answer leaves the system | `[LOCAL-OK]` | Per citation | Fail closed: refuse to cite |
| Audit archive write | **Real-time, atomic** | Must be durable before user sees answer | `[LOCAL-OK]` | Per Q&A turn | tmp file leftover, retry on next turn |
| Telegram/Gmail outbound notification | **Real-time** but optional | Best-effort; archive truth precedes notify | `[LOCAL-PARTIAL]` (network egress) | Per answer | Drop with `.notify-failed` sidecar |
| Audit replay (re-derive from evidence chain) | **Batch** | Forensic; runs on demand, not in critical path | `[LOCAL-OK]` | Manual | Retry per row; isolate broken rows |
| Telegram inbound follow-up (MCP) | **Real-time (MCP stdio)** | User expects conversational latency | `[LOCAL-PARTIAL]` (Telegram API) | Per message | Queue in `inbox/` if Claude Code closed |

---

## 2. Three Concrete Flow Diagrams

### 2.1 Inbound: Regulatory PDF arrival → ingest → embed → index `[LOCAL-PARTIAL]`

```mermaid
flowchart LR
    A[User drops PDF<br/>into ~/qa/inbox/] -->|fswatch FSEvents| B[ingest.sh:<br/>flock + sha256sum]
    B -->|atomic mv| C[~/qa/staging/UUID.partial]
    C --> D{pdftotext +<br/>pdftoppm 300dpi}
    D -->|page-N.png + page-N.txt| E[~/qa/corpus/<br/>doc-SHA/]
    D -->|metadata| F[SQLite:<br/>documents table]
    E --> G[embed.py:<br/>chunk + embed]
    G -->|local: bge-m3 / OpenAI fallback| H[SQLite-vss<br/>embeddings table]
    G --> I[mv staging→<br/>archive/SHA.pdf]
    I --> J[touch .processed<br/>marker]
    J --> K[mdimport SHA.pdf<br/>Spotlight index]
    style B fill:#fee
    style I fill:#efe
```

Key invariants:
- The PDF is content-addressed by `sha256sum` immediately on arrival; rename target is `archive/<sha256[:16]>.pdf`. Two identical drops → same target → idempotent.
- `staging/UUID.partial` exists only while extraction runs; final move uses `os.rename` (POSIX atomic on the same APFS volume, see `rename(2)`).
- A `.processed` marker file is touched **after** all derived artifacts (PNG, TXT, embeddings, SQLite row) have hit disk and `fsync`ed — Crash-safe replay.

### 2.2 Inquiry: User question → retrieve → cite → answer → archive `[LOCAL-PARTIAL]`

```mermaid
flowchart TB
    Q[User question in<br/>Claude Code] --> H[hash question +<br/>timestamp]
    H --> R[Retrieval:<br/>SQLite-vss top-K + BM25]
    R --> C[Candidate chunks<br/>w/ doc_sha + page]
    C --> M[Claude Sonnet:<br/>compose answer + cite]
    M -->|tool: cite_lookup| V[Verifier:<br/>NFC-normalize page text<br/>vs quoted text]
    V -->|fail| RT[Retry:<br/>request different chunk]
    V -->|ok| HL[pdftoppm slice +<br/>red-box highlight via Pillow]
    HL --> SK[Build skim://<br/>deep link]
    SK --> A[answer.md w/<br/>image + link]
    A --> AR[atomic_write to<br/>archive/YYYY/MM/<br/>QID.md]
    AR --> EV[INSERT INTO<br/>evidence_chain]
    EV --> NT{Notify enabled?}
    NT -->|yes| TG[Telegram MCP +<br/>Gmail draft]
    NT -->|no| END[Show in Claude<br/>Code transcript]
    style V fill:#fee
    style AR fill:#efe
```

The verifier step is the **fail-closed gate** — no answer leaves the inquiry path until quoted text matches the actual page text after Unicode NFC normalization (matters for FDA/EMA documents that mix smart quotes and ASCII quotes).

### 2.3 Outbound: Archived answer → audit trail → Telegram/Gmail delivery `[LOCAL-PARTIAL]`

```mermaid
flowchart LR
    A[archive/YYYY/MM/QID.md] --> S[SQLite:<br/>SELECT evidence_chain<br/>WHERE qid=?]
    S --> R[Render:<br/>jinja2 template<br/>per channel]
    R --> T1[Telegram payload<br/>≤4096 chars + thumbs]
    R --> G1[Gmail draft<br/>full markdown + attach]
    T1 --> Q[outbox/telegram/<br/>QID.json .partial]
    G1 --> Q2[outbox/gmail/<br/>QID.eml .partial]
    Q -->|atomic rename| QF[outbox/telegram/<br/>QID.json]
    Q2 -->|atomic rename| QF2[outbox/gmail/<br/>QID.eml]
    QF --> D[delivery.py<br/>launchd every 60s]
    QF2 --> D
    D -->|on success| AR[mv to outbox/<br/>delivered/]
    D -->|on fail >5x| DL[mv to outbox/<br/>dead-letter/]
    AR --> L[append delivery.jsonl<br/>append_with_lock]
    DL --> L
    style QF fill:#efe
    style QF2 fill:#efe
    style DL fill:#fee
```

Decoupling **archive write** from **delivery** is critical for auditability: the archive is the source of truth; Telegram/Gmail are projections that may be retried, replayed, or revoked without ever touching evidence.

---

## 3. Atomic Write & Lock Patterns (real macOS APFS code)

The repo already uses these idioms in `_context_lib.py:2257-2285`. Below are bash equivalents you can drop into shell scripts called by `launchd` or fswatch.

### 3.1 Atomic single-file write (POSIX `rename(2)` on same APFS filesystem)

```bash
#!/bin/bash
# atomic_write.sh — content from stdin → $1, atomically.
set -euo pipefail
target="$1"
dir="$(dirname "$target")"
mkdir -p "$dir"
tmp="$(mktemp "${dir}/.$(basename "$target").XXXXXX")"
trap 'rm -f "$tmp"' EXIT
cat > "$tmp"
python3 -c "import os,sys; fd=os.open(sys.argv[1],os.O_RDONLY); os.fsync(fd); os.close(fd)" "$tmp"
mv -f "$tmp" "$target"
python3 -c "import os,sys; fd=os.open(sys.argv[1],os.O_RDONLY); os.fsync(fd); os.close(fd)" "$dir"
trap - EXIT
```

### 3.2 APFS clone-snapshot for cheap evidence freeze (`cp -c`)

```bash
cp -c archive/2026/04/Q-abc123.md archive/.snapshots/$(date +%s)-Q-abc123.md
```

The clone shares blocks until one side is modified — exactly what you want for "freeze the evidence as it was at answer time."

### 3.3 Cross-process advisory lock (`flock(2)` via Python)

```python
# lock_demo.py — same pattern as _context_lib.py:2275-2285
import fcntl, os
def append_with_lock(filepath: str, content: str) -> None:
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "a", encoding="utf-8") as f:
        try:
            fcntl.flock(f.fileno(), fcntl.LOCK_EX)
            f.write(content)
            f.flush()
            os.fsync(f.fileno())
        finally:
            fcntl.flock(f.fileno(), fcntl.LOCK_UN)
```

### 3.4 Bash `flock`-via-`shlock` alternative on Darwin

macOS does not ship `util-linux flock(1)`; install via Homebrew or use `shlock(1)` (BSD legacy):

```bash
LOCK=/tmp/qa-ingest.lock
if shlock -p $$ -f "$LOCK"; then
    trap 'rm -f "$LOCK"' EXIT
    ./ingest.sh
else
    echo "ingest already running (pid in $LOCK)"
    exit 1
fi
```

### 3.5 fswatch + atomic move pattern for inbox

```bash
#!/bin/bash
INBOX="$HOME/qa/inbox"
STAGING="$HOME/qa/staging"
mkdir -p "$INBOX" "$STAGING"

fswatch --event Created --event MovedTo -0 "$INBOX" | while IFS= read -r -d '' path; do
    [[ "$path" == *.pdf ]] || continue
    sha=$(/usr/bin/shasum -a 256 "$path" | cut -d' ' -f1)
    mv -n "$path" "$STAGING/${sha:0:16}.partial.pdf" || continue
    ./ingest.sh "$STAGING/${sha:0:16}.partial.pdf" "$sha" &
done
```

### 3.6 launchd LaunchAgent for periodic regulatory delta poll

Save as `~/Library/LaunchAgents/com.qa.regdelta.plist`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN"
        "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key><string>com.qa.regdelta</string>
    <key>ProgramArguments</key>
    <array>
        <string>/usr/bin/env</string>
        <string>bash</string>
        <string>/Users/alani/qa/bin/poll-deltas.sh</string>
    </array>
    <key>StartCalendarInterval</key>
    <array>
        <dict><key>Hour</key><integer>6</integer><key>Minute</key><integer>0</integer></dict>
        <dict><key>Hour</key><integer>18</integer><key>Minute</key><integer>0</integer></dict>
    </array>
    <key>StandardOutPath</key><string>/Users/alani/qa/logs/regdelta.out.log</string>
    <key>StandardErrorPath</key><string>/Users/alani/qa/logs/regdelta.err.log</string>
    <key>RunAtLoad</key><false/>
</dict>
</plist>
```

---

## 4. SOT Schema — Five State Surfaces (YAML)

Single writer = the orchestrator (Claude Code itself, in this design). Teammate sub-agents and CLIs read only. The five surfaces below are mutually orthogonal; collapsing them caused churn in the previous round.

```yaml
# ~/qa/state.yaml — SOT, single writer = Claude Code orchestrator
schema_version: "2026-04-27"
generated_at: "2026-04-27T09:00:00+09:00"

# ────────────────────────── 1. QUESTION SURFACE ────────────────────
question:
  active_qid: null
  inbox: []
  in_flight: {}
  completed_today: []

# ────────────────────────── 2. CORPUS SURFACE ──────────────────────
corpus:
  index_db: "~/qa/index/corpus.sqlite"
  embedding_model: "bge-m3"
  embedding_dim: 1024
  doc_count: 0
  last_full_rebuild: "2026-04-20T02:00:00+09:00"
  last_incremental_add: "2026-04-27T07:14:22+09:00"
  pending_ingest: []
  failed_ingest: []

# ────────────────────────── 3. EVIDENCE SURFACE ────────────────────
evidence:
  chain_db: "~/qa/index/evidence.sqlite"
  chain_count: 0
  last_appended_at: null
  unverified_qids: []
  reverification_queue: []

# ────────────────────────── 4. ARCHIVE SURFACE ─────────────────────
archive:
  root: "~/qa/archive"
  layout: "YYYY/MM/QID.md"
  total_archived: 0
  outbox:
    telegram_pending: 0
    telegram_delivered: 0
    telegram_dead_letter: 0
    gmail_pending: 0
    gmail_delivered: 0
    gmail_dead_letter: 0
  last_delivery_at: null

# ────────────────────────── 5. TREND SURFACE ───────────────────────
trend:
  feeds:
    fda_drugs:
      url: "https://www.fda.gov/.../rss.xml"
      etag: "W/\"abc...\""
      last_modified: "Sun, 27 Apr 2026 03:14:00 GMT"
      last_polled_at: "2026-04-27T06:00:00+09:00"
      last_seen_guid: "fda-2026-04-26-..."
      consecutive_failures: 0
    ema_human: { ... }
    mfds_notice: { ... }
  delta_queue: []
```

**Why five surfaces and not one big blob**: Different write cadences → if collapsed, you'd have to take an exclusive lock on one giant file every event. Splitting allows the orchestrator to lock surfaces independently.

---

## 5. Evidence-Chain Schema (SQLite DDL)

```sql
-- ~/qa/index/evidence.sqlite
-- Open with: PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;

CREATE TABLE IF NOT EXISTS documents (
    doc_sha256        TEXT PRIMARY KEY,
    original_path     TEXT NOT NULL,
    archive_path      TEXT NOT NULL,
    agency            TEXT,
    doc_title         TEXT,
    doc_version_tag   TEXT,
    publication_date  TEXT,
    page_count        INTEGER,
    ingested_at       TEXT NOT NULL,
    ingest_tool_ver   TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS questions (
    qid               TEXT PRIMARY KEY,
    question_text     TEXT NOT NULL,
    question_nfc      TEXT NOT NULL,
    received_at       TEXT NOT NULL,
    source_channel    TEXT NOT NULL,
    user_identifier   TEXT
);

CREATE TABLE IF NOT EXISTS answers (
    qid               TEXT PRIMARY KEY REFERENCES questions(qid),
    answer_md_path    TEXT NOT NULL,
    answer_sha256     TEXT NOT NULL,
    composed_at       TEXT NOT NULL,
    primary_model     TEXT NOT NULL,
    primary_model_ver TEXT NOT NULL,
    prompt_sha256     TEXT NOT NULL,
    response_sha256   TEXT NOT NULL,
    total_tool_calls  INTEGER NOT NULL DEFAULT 0,
    verifier_status   TEXT NOT NULL CHECK
                      (verifier_status IN ('passed','failed','partial'))
);

CREATE TABLE IF NOT EXISTS citations (
    citation_id          INTEGER PRIMARY KEY AUTOINCREMENT,
    qid                  TEXT NOT NULL REFERENCES questions(qid),
    ordinal              INTEGER NOT NULL,
    doc_sha256           TEXT NOT NULL REFERENCES documents(doc_sha256),
    page_number          INTEGER NOT NULL,
    bbox_x0              REAL,
    bbox_y0              REAL,
    bbox_x1              REAL,
    bbox_y1              REAL,
    quoted_text_nfc      TEXT NOT NULL,
    quoted_text_sha256   TEXT NOT NULL,
    page_image_path      TEXT NOT NULL,
    page_highlighted_path TEXT NOT NULL,
    skim_deep_link       TEXT NOT NULL,
    verifier_status      TEXT NOT NULL CHECK
                         (verifier_status IN ('exact_match','nfc_match','failed')),
    verified_at          TEXT NOT NULL,
    UNIQUE (qid, ordinal)
);

CREATE TABLE IF NOT EXISTS model_invocations (
    invocation_id     INTEGER PRIMARY KEY AUTOINCREMENT,
    qid               TEXT NOT NULL REFERENCES questions(qid),
    seq               INTEGER NOT NULL,
    model_id          TEXT NOT NULL,
    role              TEXT NOT NULL,
    prompt_sha256     TEXT NOT NULL,
    response_sha256   TEXT NOT NULL,
    input_tokens      INTEGER,
    output_tokens     INTEGER,
    tool_calls_json   TEXT,
    invoked_at        TEXT NOT NULL,
    duration_ms       INTEGER,
    UNIQUE (qid, seq)
);

CREATE INDEX IF NOT EXISTS idx_citations_doc   ON citations(doc_sha256);
CREATE INDEX IF NOT EXISTS idx_citations_qid   ON citations(qid);
CREATE INDEX IF NOT EXISTS idx_answers_model   ON answers(primary_model, primary_model_ver);
CREATE INDEX IF NOT EXISTS idx_questions_when  ON questions(received_at);
```

Why **not Parquet/duckdb here**: overkill for the write rate (≤ a few thousand answers/year); SQLite WAL handles concurrent readers + one writer trivially, ships with macOS, and `cp -c` snapshots are O(1).

Alongside SQLite, also write an **`evidence.jsonl`** mirror (NDJSON, append-only with `flock`) so the audit trail survives accidental `evidence.sqlite` corruption.

---

## 6. Failure & Resume Patterns (per flow)

| Flow | Failure point | Detection | Resume strategy |
|---|---|---|---|
| PDF ingest | `pdftoppm` crashes mid-file | `staging/<sha>.partial.pdf` still exists; no `.processed` | On next launchd tick, re-process all `*.partial.pdf` from scratch (idempotent — same SHA → same outputs) |
| PDF ingest | Embedding API 429 | Failed batch in `corpus.failed_ingest[]` | Backoff + retry; cap at 5 attempts; on cap, mark doc `embed_pending=true`, surface in dashboard |
| Q&A retrieval | SQLite locked | `OperationalError: database is locked` | Caller retries with jitter (50–500ms); WAL mode keeps readers unblocked normally |
| Q&A verify | Quoted text fails NFC match | `verifier_status=failed` | Re-prompt model with "your citation does not match — these are the actual top-3 chunks"; up to 3 retries; on 3rd fail, refuse to answer (fail closed) |
| Q&A archive | Crash between `INSERT` and `os.rename` of answer.md | On startup, `evidence.sqlite` has answers row with `answer_md_path` pointing to nonexistent file | Reaper job: rows with missing markdown → mark `verifier_status='partial'`, surface for manual fix |
| Outbound delivery | Telegram API down | Outbox file remains in `outbox/telegram/QID.json`; `consecutive_failures++` in delivery log | launchd retries every 60s with exponential backoff; after 5 fails, move to `dead-letter/` |
| Trend poll | Feed returns 304 Not Modified | Honor ETag; do not modify `last_seen_guid` | No-op |
| Trend poll | Feed unreachable | `consecutive_failures++` | After 10 failures, surface to dashboard; do **not** purge `last_seen_guid` |
| Claude Code restart mid-workflow | Session ends without completing answer | `state.yaml.question.in_flight[QID]` remains | On next start, `restore_context.py` shows in-flight QIDs; orchestrator decides "resume", "abandon", or "restart-from" |
| MCP server stdio dies | Pipe broken | Claude Code surfaces tool error | Reconnect attempt by Claude Code; if stateful (Telegram inbound), inbox queue absorbs missed messages |
| Disk full | `os.rename` fails with ENOSPC | `tempfile.mkstemp` already wrote; cleanup in `except` | `atomic_write` in `_context_lib.py:2267-2271` already does `os.unlink(tmp_path)` on exception |

**Idempotency keys**:
- Ingest: `doc_sha256` (content of PDF)
- Q&A: `qid = "Q-" + iso_date + "-" + sha256(question_nfc + received_at)[:8]`
- Citations: `(qid, ordinal)` unique constraint
- Delivery: outbox filename `QID.json` — if delivery worker sees same filename twice, check `evidence_chain.outbox_log` first

---

## 7. Parking Lot (deferred — not for round 1)

| Item | Why deferred | Trigger to revisit |
|---|---|---|
| **CRDT for concurrent SOT edits** (Yjs/Automerge over file-watching) | Current single-writer rule eliminates the problem | Multi-user concurrent QA on same Mac, or syncing SOT across two Macs |
| **Event sourcing** (every state change as immutable event log) | SQLite WAL + JSONL mirror already gives 80% | Need to time-travel state for compliance ("what did we believe on day X?") |
| **DuckDB / Parquet for analytics** | SQLite handles current scale | When running analytical queries over millions of citations |
| **Watchman vs raw fswatch** | fswatch is enough for small inbox; watchman shines on huge directory trees | Inbox grows to 10k+ files |
| **kqueue directly** | FSEvents/fswatch covers Darwin | Custom file-watcher daemon |
| **Spotlight `mdimport`/`mdfind` for full-text search** | We have our own SQLite-vss + BM25 | Want OS-level search for archived answers from Finder |
| **WebSocket bidirectional MCP for Telegram** | Current Telegram MCP via stdio + polling is enough | If users complain about >5s notification lag |
| **Backpressure with bounded queue** | Inbox is naturally bounded by user behavior | If automated upstream begins dumping 1000s/sec |
| **APFS snapshot via `tmutil localsnapshot`** | `cp -c` clone is per-file and enough | Disaster recovery rehearsal |
| **Cross-machine sync** (iCloud Drive vs syncthing) | Out of scope for "local Mac" constraint | Two-machine workflow |
| **Network-egress firewall integration** (LittleSnitch rules per outbound channel) | Hardening, not architecture | Compliance audit demanding network egress proof |

---

## Summary findings

- **Atomic write idiom is already established in this codebase** at `_context_lib.py:2257-2285`. Reuse `atomic_write()` and `append_with_lock()` verbatim — do not invent new mechanisms.
- **Single-writer SOT discipline is the project's 절대 기준 2** (`AGENTS.md:75-81`); the five-state-surface design respects it by making Claude Code the only writer and partitioning by write cadence.
- **Evidence chain belongs in SQLite (WAL mode) plus a JSONL mirror**. SQLite gives joinable audit replay; JSONL gives crash-survivable append-only ground truth. Parquet/DuckDB is parking-lot.
- **Real-time is justified only where latency is user-visible** (Q&A inquiry, citation verifier, inbox arrival). Everything else (corpus rebuild, RSS poll, delivery retry) is batch via launchd.
- **Local-only viability**: Ingest, retrieval, archive, evidence chain, audit replay are all `[LOCAL-OK]`. Embeddings and notifications and regulatory feeds are `[LOCAL-PARTIAL]` (need egress). Nothing in the design is `[LOCAL-BLOCKED]`.

Relevant files inspected:
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/hooks/scripts/_context_lib.py` (atomic write + flock pattern, lines 2257-2330)
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/AGENTS.md` (SOT 절대 기준 2, lines 75-170)
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/skills/workflow-generator/references/state.yaml.example`
