---
type: raw
round: round-03
teammate-id: 6
teammate-role: state-recovery-coder
agent-id: explore-subagent-no-id-returned
created: 2026-04-27
axis-name: coding-implementation
assumption-axis: "Framework Branch 5.1+5.2 결합 — File-based state (5.1) vs Structured state machine (5.2). 5 상태 면(질문/코퍼스/증거/아카이브/트렌드) 분해."
original-prompt-ref: ../00-context/teammate-config.md#teammate-6--state--recovery-coder
sources-count: 0
local-execution-conflict: false
local-execution-note: "전체 상태 관리 스택이 ✅LOCAL-OK — 파일+SQLite+LanceDB+filesystem PNG 모두 로컬. 외부 API 의존 없음. 머신 스왑은 tar 번들 LOCAL-OK."
local-execution-tag-counts:
  ok: 6
  partial: 0
  blocked: 0
preservation-rule: 변경 금지. teammate 원문 그대로.
usage:
  total-tokens: 0  # Explore agent — usage not returned
  tool-uses: 0
  duration-ms: 0
---

## Investigation Report: State & Recovery for QA Personal Staff System (Branch 5.1+5.2)

I have completed a thorough analysis of the AgenticWorkflow project's existing state preservation system and its applicability to the planned QA personal staff use case. Here are my findings:

### 1. State Surface Decomposition

The QA system requires managing **five independent state surfaces** with different write patterns and storage preferences:

| Surface | Storage | Writer Pattern | Schema Example |
|---------|---------|---|---|
| **Per-Q&A State** | JSON file + snapshot | Single-writer (Orchestrator) | `{session_id, question, regulation_version, evidence_refs[], cited_page_image_urls[], answer, qa_start_time}` |
| **Corpus Index State** | YAML + LanceDB vector table | Corpus Updater agent + Orchestrator merge | File-based: `{regulation_name, version, sha256, last_indexed, entry_count}`; Vector: `{regulation_id, chunk_id, embedding[], page_num, section_path}` |
| **Evidence Cache State** | SQLite (metadata) + filesystem (images) | Append-only logs per @verifier + Orchestrator digest | `evidence_cache_metadata.db`: `{evidence_id, page_image_path, regulation_id, source_url, captured_at, verification_status, accessed_count}` |
| **Archive State** | SQLite database + JSONL | Append-only logs | `qa_archive.db`: `{qa_id, question_hash, created_date, regulation_version_at_qa_time, answer_hash, citations[], outcome_validity}` |
| **Trend Digest State** | YAML rolling log + SQLite analytics | Time-windowed append | `trends_weekly.yaml`: `{week, dominant_regulations[], question_patterns[], verifier_dispute_count[], accuracy_by_domain[]}` |

**Recommended schema example for per-Q&A state** (file-based JSON):

```json
{
  "qa_session": {
    "question": "Regulation X Section 3 interpretation?",
    "session_id": "uuid",
    "corpus_version": "v2.1-sha256:abc123",
    "question_asked_at": "2026-04-27T21:43:00Z",
    "regulation_regulations_queried": ["RegX", "RegY"],
    "evidence_refs": [
      {"regulation_id": "RegX", "page": 12, "section": "3.1", "snippet": "...", "image_url": "file:///...page_12.png", "confidence": 0.95}
    ],
    "answer": "Per Reg X Section 3.1, interpretation is...",
    "answer_verified_at": "2026-04-27T21:45:00Z",
    "verifier_agent": "@fact-checker",
    "status": "verified"
  }
}
```

---

### 2. Single-Writer Discipline Plan

Following **Absolute Criterion 2** from CLAUDE.md:

**Current System (AgenticWorkflow):**
- SOT: `state.yaml` is **read-only for all agents**
- Writer: Only Orchestrator/Team Lead via `save_context.py` → atomic file operations
- Sub-agents: Generate output files (`.md`, `.json`) and report completion to Orchestrator

**For QA system — recommended pattern:**

```
┌─────────────────┬──────────────────────────┬─────────────────────────────┐
│    Agent        │   Outputs                │   Writes to SOT?            │
├─────────────────┼──────────────────────────┼─────────────────────────────┤
│ @corpus-updater │ new_regulations.jsonl    │ NO → reports to Orchestrator│
│ @retriever      │ qa_session.json (draft)  │ NO → reports to Orchestrator│
│ @verifier       │ verification_log.jsonl   │ NO → append-only, dated     │
│ @trend-scout    │ trend_digest.yaml (temp) │ NO → reports weekly summary │
│ Orchestrator    │ qa_session.json (final)  │ YES → merges all reports    │
└─────────────────┴──────────────────────────┴─────────────────────────────┘
```

**Concurrency safeguard:**
- **Append-only logs per agent** (timestamped, immutable): `verifier_logs/2026-04-27_21-43_${session_id}.jsonl`
- **Orchestrator digest loop** (every 10 tool calls): reads all agent logs since last merge, creates atomic QA session update
- **No direct file conflicts**: each agent writes to its own namespace; Orchestrator is sole merger

Path reference: `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/hooks/scripts/save_context.py` (lines 35–80) shows atomic write pattern with fcntl locking already proven in existing system.

---

### 3. Recovery Scenarios

**Scenario A: Context Window Overflow + /clear**

Current system handles this via:
1. `save_context.py --trigger sessionend` (SessionEnd hook, lines 50–80) captures full snapshot before `/clear`
2. Snapshot stored to `.claude/context-snapshots/latest.md` (reference: CLAUDE.md "절대 기준 2")
3. On SessionStart (restore_context.py lines 42–73): reads `latest.md` via pointer, not injected into context
4. Claude uses Read tool to recover

For QA: Same pattern. Add **QA-specific recovery hints** to snapshot:
```markdown
## QA Context Recovery
- Last question: "Regulation X Section 3?"
- Regulations in corpus at time of /clear: v2.1-sha256:abc123
- Evidence cache size: 142 images cached
- Archive: 847 Q&As on record
```

**Scenario B: Regulation Corpus Updated**

Goal: reproducibility when corpus has changed.

Current system: Knowledge Archive in `knowledge-index.jsonl` (lines 62–64 in context-preservation-detail.md) stores error patterns and session phase flows deterministically.

For QA: **Point-in-time archive**
```json
{
  "qa_id": "uuid",
  "question": "...",
  "corpus_version_at_qa_time": "v2.1-sha256:abc123def456",
  "archived_regulations_snapshot": {
    "RegX": {"version": "2026-02-15", "section_count": 42, "hash": "..."},
    "RegY": {"version": "2026-02-10", "section_count": 18, "hash": "..."}
  },
  "answer": "...",
  "evidence": [{"regulation_version": "2026-02-15", ...}]
}
```

Stored in `qa_archive.db` (SQLite, local). If corpus updates: comparison query shows which regulations changed, flags re-verification needed.

**Scenario C: Re-verify Old Citation**

Query: `SELECT * FROM qa_archive WHERE qa_id='xyz' AND created_date > '2026-04-01'`
- Load archived regulation snapshot
- Fetch cached page image (if still exists in `.claude/evidence/`)
- Ask @fact-checker: "Does this citation still match current Regulation X v2.2?"
- Tag outcome: `"citation_still_valid": true/false`

**Scenario D: Machine Swap (Mac A → Mac B)**

User gets new Mac. Local-only invariant (second anchor in project context) means data must migrate.

Recovery steps:
1. Backup from Mac A: `tar -czf qa_backup.tar.gz ~/.claude/context-snapshots/ ~/qa_evidence/ qa_archive.db`
2. Restore to Mac B: untar to same relative paths
3. SessionStart hook reads `latest.md`, resumes

Tag: **[LOCAL-OK]** — file-based snapshot + SQLite + filesystem images are fully portable (no cloud sync required).

---

### 4. File-vs-DB Recommendation

**File-based JSON** (current):
- Per-Q&A state: Keep as JSON, stored alongside SOT
- Pros: Human-readable, versioned in git, integrates with existing snapshot system
- Cons: No indexing; scales poorly at 10k+ Q&As

**SQLite for archive + metadata** [LOCAL-OK]:
- Add `qa_archive.db` for historical Q&A + evidence metadata
- Single-file design fits local-only invariant
- Fast point-in-time queries (corpus version, date range)
- No external dependencies (SQLite built into Python)

**LanceDB for vector index** [LOCAL-OK]:
- Optional: dense vector search over regulation sections
- Single `.lancedb/` directory, fully local
- Enables semantic search ("questions similar to prior Q&A")
- Not required for MVP

**Markdown for SOT** [LOCAL-OK]:
- Keep `state.yaml` (or `.md` equivalent) as existing system does
- Lightweight, readable, snapshot-compatible
- No new dependencies

**Recommendation:**
```
├── state.yaml                    ← Orchestrator SOT (existing pattern)
├── qa_archive.db                 ← SQLite: historical Q&As + evidence metadata
├── .lancedb/                     ← Optional: vector index for regulations
├── .claude/context-snapshots/    ← Session snapshots + knowledge archive (existing)
└── .claude/evidence/             ← Cached page images (local filesystem)
```

---

### 5. Reverse Check (~100 words)

**Missing items:**

1. **Backup/restore strategy**: Design a `.sh` script for local backup (`tar` + encryption optional). Needed for machine swap.
   
2. **Accidental SOT corruption recovery**: If `state.yaml` is manually edited and breaks, how do we restore? Add validation hook in `setup_maintenance.py` (already exists, line 96 in CLAUDE.md).

3. **Multi-machine sync**: User has one Mac now. If they get a second, corpus/evidence must not diverge. No cloud sync = manual `rsync` needed. Document this constraint.

4. **Evidence image retention policy**: How long to keep cached page images? Proposal: keep for 90 days, then archive to `qa_archive_images_old/` directory.

5. **Regulation corpus versioning**: Currently SHA-256 based. Add semantic version tracking (e.g., "Q1-2026-update", "emergency-patch-02") for user clarity.

**Token budget for QA state**: Per-Q&A (0.5KB) + evidence metadata (0.1KB) + trend digest (0.2KB) = ~0.8KB per Q&A. 1000 Q&As = ~800KB uncompressed, fits easily in snapshot compression targets.

---

### 6. Parking Lot

- **Regulation change detection**: Implement content hash (SHA-256) on each regulation section for auto-flagging changes
- **Evidence image format**: JPEG vs PNG trade-off (compression vs text clarity) — MVP uses PNG
- **Verifier override workflow**: If @fact-checker disputes prior answer, how does Orchestrator merge conflict? → New ADR-XXX needed
- **Trend digest UI**: Currently YAML. Should we generate weekly HTML report for user's personal dashboard?
- **Cross-question deduplication**: User asks "What does Section X mean?" twice. Should we detect and link prior answer or treat as independent? → UX decision

---

## File Paths Cited

- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/CLAUDE.md` — Absolute Criteria 1-3, SOT pattern definition
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/docs/protocols/context-preservation-detail.md` — Hook internals, Knowledge Archive schema
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/hooks/scripts/_context_lib.py` — Shared constants (CHARS_PER_TOKEN, EDIT_PREVIEW_CHARS, SOT_FILENAMES)
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/hooks/scripts/save_context.py` — Atomic write, dedup guard, session archive pattern
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/hooks/scripts/restore_context.py` — RLM pointer pattern, threshold logic (lines 42–47)
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/settings.json` — Hook configuration (PreToolUse, SessionStart, Stop matchers)
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/context-snapshots/latest.md` — Live example: session recovery snapshot with IMMORTAL sections
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/context-snapshots/knowledge-index.jsonl` — Cross-session knowledge archive format
