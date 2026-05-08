workflow.md Step N을 stub-mode로 dispatch합니다. 실 sub-agent 호출 0회. dispatch_log.jsonl에 시작/완료 이벤트만 append됩니다. Real-mode dispatch는 본 사이클에서 차단되어 있습니다.

!python3 "$CLAUDE_PROJECT_DIR/.claude/hooks/scripts/workflow_dispatch.py" --step "$ARGUMENTS" --mode stub
