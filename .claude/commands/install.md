---
description: "Hook 인프라 검증 결과 분석 및 문제 해결"
---

## Analysis: Setup Init Verification Result

Analyze `.claude/hooks/setup.init.log` and resolve issues.

### Analysis Protocol

**Step 1 — Read the log:**
Use the Read tool on `.claude/hooks/setup.init.log`.
If the file is missing, instruct the user (Korean output): "`claude --init`으로 Setup Hook을 먼저 실행해야 합니다."

**Step 2 — Classify by severity:**
- **CRITICAL**: Context Preservation System is broken. Resolve immediately.
- **WARNING**: Operational but degraded. Resolution recommended.
- **INFO**: Healthy item. Report only.

**Step 3 — Resolve CRITICAL issues:**

| Issue | Resolution |
|---|---|
| Script syntax error | Read the script → locate the syntax error → propose a fix |
| Script not found | Investigate the missing-file cause. Check `git status` |
| `context-snapshots/` creation failure | Check permissions (`ls -la .claude/`) |
| Python version < 3 | Guide the user through Python 3 installation |
| `verification-logs/` missing | Propose directory creation (required during workflow execution) |
| `pacs-logs/` missing | Propose directory creation (required for pACS-active workflows) |
| `autopilot-logs/` missing | Propose directory creation (required for Autopilot mode) |

**Step 4 — Resolve WARNING issues:**

| Issue | Resolution |
|---|---|
| PyYAML not installed | Propose `pip install pyyaml` (after user confirmation) |
| `.gitignore` missing entry | Propose adding `.claude/context-snapshots/` to `.gitignore` |
| `sessions/` creation failure | Check parent-directory permissions |
| SOT write-safety warning | Hook script co-locates an SOT filename and a write pattern. Pinpoint script:line → analyze whether Absolute Rule 2 (SOT read-only) is violated |

**Step 5 — Final report (Korean output template):**
Render the result in the following structure:

```
## Setup Init 결과

### 검증 요약
- 전체: N개 항목
- 통과: N개
- 실패: N개 (CRITICAL: N, WARNING: N)

### 해결한 문제
- [문제 내용] → [해결 방법] → [결과]

### 남은 문제 및 권장 조치
- [문제 내용] → [권장 조치]

### Context Preservation System 상태
- [정상 / 성능 저하 / 작동 불가]
```
