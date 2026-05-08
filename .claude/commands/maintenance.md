---
description: "Hook 시스템 주기적 건강 검진 및 정리"
---

## Analysis: Setup Maintenance Inspection Result

Analyze `.claude/hooks/setup.maintenance.log` and perform any required cleanup.

### Analysis Protocol

**Step 1 — Read the log:**
Use the Read tool on `.claude/hooks/setup.maintenance.log`.
If the file is missing, instruct the user (Korean output): "`claude --maintenance`로 Maintenance Hook을 먼저 실행해야 합니다."

**Step 2 — Per-item analysis:**

| Item | Action on WARN/FAIL |
|---|---|
| **Session archives** | List archives older than 30 days → confirm deletion via AskUserQuestion |
| **Knowledge index** | Identify malformed JSON line numbers → propose line removal |
| **Work log** | If it exceeds 1MB, propose cleanup of older entries (back up first, then delete) |
| **Script syntax** | Read scripts with errors → fix |
| **Doc-code sync** | Mismatch between code constants and doc values — locate the file/value flagged in the WARN message, then align doc or code |
| **verification-logs/** | Propose cleanup of verification logs older than 30 days |
| **pacs-logs/** | Propose cleanup of pACS logs older than 30 days |
| **autopilot-logs/** | Propose cleanup of Decision Logs older than 30 days |

**Step 3 — Cleanup (user approval mandatory):**

⚠️ **NEVER delete:**
- `knowledge-index.jsonl` — RLM Knowledge Archive (cross-session knowledge)
- `latest.md` — most-recent snapshot (basis for session restoration)

Deletable (after user confirmation):
- `sessions/*.md` — session archives older than 30 days
- `work_log.jsonl` — abnormally large work log (after backup)

**Step 4 — Final report (Korean output template):**

```
## Maintenance 결과

### 건강 상태 요약
- 전체: N개 항목
- 정상: N개
- 이슈: N개

### 수행한 정리 작업
- [작업 내용] → [결과]

### 시스템 상태
- Context Preservation System: [정상 / 주의 필요]
- Knowledge Archive: [N entries, NKB]
- Session Archives: [N files, NKB]
```

### Recommended cadence
- **Weekly**: typical usage frequency
- **Ad-hoc**: after hook-script modification, or upon any session-restore anomaly
