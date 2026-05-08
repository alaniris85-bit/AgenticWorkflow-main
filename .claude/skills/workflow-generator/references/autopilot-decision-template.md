# Autopilot Decision Log Template

Standard template for the Decision Log generated when a `(human)` step is auto-approved in Autopilot mode.

## File Location

```
autopilot-logs/step-{N}-decision.md
```

## Required Fields

| Field | Description | Example |
|------|------|------|
| `Step` | Workflow step number | `3` |
| `Checkpoint Type` | Type of auto-approved checkpoint | `(human) — 인사이트 검토 및 선정` |
| `Decision` | Option/action selected on auto-approval | `상위 5개 인사이트 전체 선정` |
| `Rationale` | Selection rationale (grounded in Absolute Principle 1) | `품질 극대화를 위해 포괄적 선정` |
| `Timestamp` | Decision time | `2026-02-16 14:30:00` |

## Optional Fields

| Field | Description |
|------|------|
| `Alternatives Considered` | Alternatives examined but not selected and the reason for rejection |
| `Output Verified` | Verification result of the prior step's deliverable (file path, size) |
| `SOT Updated` | List of fields written to the SOT |
| `Source` | Origin of the log entry (Claude / Hook safety net) |
| `pACS Score` | pACS score for this step (AGENTS.md §5.4) |
| `pACS Weak Dimension` | Min-score dimension (F/C/L) and a description of the weakness |

## Standard Template

```markdown
# Decision Log — Step {N}

- **Step**: {N}
- **Checkpoint Type**: (human) — {step description}
- **Decision**: {selected option/action}
- **Rationale**: {selection rationale grounded in Absolute Principle 1}
- **Timestamp**: {YYYY-MM-DD HH:MM:SS}
- **Alternatives Considered**:
  - {alternative 1} → {reason for rejection}
  - {alternative 2} → {reason for rejection}
- **Output Verified**: {verification result of the prior step's deliverable}
- **SOT Updated**: {list of SOT fields updated}
- **pACS Score**: {pACS score} → {GREEN|YELLOW|RED}
- **pACS Weak Dimension**: {F|C|L} — {weakness description}
```

## Concrete Examples

### Slash Command Auto-Approval

```markdown
# Decision Log — Step 3

- **Step**: 3
- **Checkpoint Type**: (human) — 인사이트 검토 및 선정
- **Decision**: 상위 5개 인사이트 전체 선정 (포괄성 극대화)
- **Rationale**: 절대 기준 1 — 품질 극대화를 위해 인사이트를 제외하지 않고
  모두 포함하여 Planning Phase에서 우선순위를 정하는 방식 선택.
  특정 인사이트를 미리 제외하면 정보 손실 위험.
- **Timestamp**: 2026-02-16 14:30:00
- **Alternatives Considered**:
  - 상위 3개만 선정 → 정보 손실 위험으로 기각
  - 카테고리별 1개씩 선정 → 카테고리 분류가 불완전하여 기각
- **Output Verified**: step-2 insights-list.md (8,320 bytes) — OK
- **SOT Updated**: auto_approved_steps: [3], current_step: 4
- **pACS Score**: 78 → GREEN
- **pACS Weak Dimension**: F — 인사이트 2건의 데이터 출처 미확인
```

### AskUserQuestion Auto-Response

```markdown
# Decision Log — Step 6

- **Step**: 6
- **Checkpoint Type**: (human) — 개요 검토 및 피드백
- **Decision**: 개요 승인 — 구조와 깊이 모두 충분
- **Rationale**: 절대 기준 1 — 개요가 7개 섹션으로 주제를 포괄적으로 커버하며,
  각 섹션에 구체적 하위 항목이 명시되어 있어 수정 없이 진행해도
  최종 결과물 품질에 기여.
- **Timestamp**: 2026-02-16 15:45:00
- **Alternatives Considered**:
  - 섹션 추가 요청 → 현재 구조가 이미 포괄적이므로 불필요
  - 순서 재배치 → 논리적 흐름이 이미 적절
- **Output Verified**: step-5 article-outlines.md (5,120 bytes) — OK
- **SOT Updated**: auto_approved_steps: [3, 6], current_step: 7
- **pACS Score**: 82 → GREEN
- **pACS Weak Dimension**: C — 섹션 3의 하위 항목 세분화 여지 있음
```

## Runtime Integration

- **Primary**: Claude (Orchestrator) generates the log directly when handling a `(human)` step
- **Secondary**: The Stop hook (`generate_context_summary.py`) auto-generates the log as a safety net when omission is detected
- A hook-generated log is marked with `Source: Hook safety net`
- The hook does not overwrite a log Claude has already generated (`os.path.exists` check)

## Translation Step Handling

When a step marked `Translation: @translator` is auto-approved:

- **Decision**: Invoke the `@translator` sub-agent to translate the English deliverable into Korean
- **Rationale**: Absolute Principle 1 — preserve the quality of the English deliverable while securing Korean accessibility
- **Additional verification**: confirm the translated file (`*.ko.md`) exists, is non-empty, and that `translations/glossary.yaml` has been updated
- **SOT entry**: record the translated path under `outputs.step-N-ko`

## Absolute Principle Compliance

| Absolute Principle | Application |
|----------|------|
| **Absolute Principle 1 (Quality)** | The Rationale field must explicitly state the basis for quality maximization |
| **Absolute Principle 2 (SOT)** | The Decision Log is stored under `autopilot-logs/` (outside the SOT). Only `auto_approved_steps` is recorded in the SOT |
| **Absolute Principle 3 (CCP)** | N/A — the Decision Log is an execution record, not code |
