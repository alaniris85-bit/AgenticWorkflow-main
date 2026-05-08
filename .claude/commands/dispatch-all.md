workflow.md Steps 1-18 전체를 stub-mode로 순차 dispatch합니다. 단일 session_id 공유 — 한 번의 사이클로 추적. 첫 abort 시 즉시 중단되며, dispatch_log.jsonl에 시작/완료 이벤트가 누적됩니다.

!python3 "$CLAUDE_PROJECT_DIR/.claude/hooks/scripts/workflow_dispatch.py" --all --mode stub
