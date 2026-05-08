workflow.md를 파싱·검증하고 step-registry.yaml(READ-ONLY METADATA)을 갱신합니다. dispatch는 차단된 dry-run 전용입니다 — 실제 Step 실행은 별도 사이클에서 추가됩니다.

!python3 "$CLAUDE_PROJECT_DIR/.claude/hooks/scripts/workflow_parser.py" --emit-registry
