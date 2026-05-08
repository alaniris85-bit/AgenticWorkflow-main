# Workflow Template

Standard structure of a `workflow.md` file. The body of `workflow.md` is the **workflow execution surface** (CLAUDE.md "Language Hierarchy" → English) that LLMs read to drive Tasks, Verification, Review, and prompts. All placeholders, comments, and examples below are written in English so the generated child workflow inherits the parent's language hierarchy.

## Basic Template

```markdown
# [Workflow Name]

[One-line description of the workflow's purpose]

## Overview

- **Input**: [Input data / trigger]
- **Output**: [Final deliverable]
- **Frequency**: [Execution cadence — daily / weekly / on-demand]
- **Autopilot**: [disabled|enabled] — Auto-approval mode for human-intervention checkpoints (default: disabled)
- **pACS**: [enabled|disabled] — Self-confidence assessment protocol (default: enabled, AGENTS.md §5.4)

---

## Inherited DNA (Parent Genome)

> This workflow inherits the complete genome of AgenticWorkflow.
> Purpose varies by domain; the genome is identical. See `soul.md §0`.

**Constitutional Principles** (adapted to this workflow's domain):

1. **Quality Absolutism** — [Concretize what quality means in this workflow's domain]
2. **Single-File SOT** — All shared state concentrated in `.claude/state.yaml`
3. **Code Change Protocol** — During implementation, perform Intent → Impact → Design 3-step CCP for any code change. Internalize the Coding Anchor Points (CAP-1 ~ CAP-4)

**Inherited Patterns**:

| DNA Component | Inherited Form |
|--------------|---------------|
| 3-Phase Structure | Research → Planning → Implementation |
| SOT Pattern | `.claude/state.yaml` — single writer (Orchestrator/Team Lead) |
| 4-Layer QA | L0 Anti-Skip → L1 Verification → L1.5 pACS → L2 Adversarial Review |
| P1 Hallucination Prevention | Deterministic validation scripts (`validate_*.py`) |
| P2 Expert Delegation | Specialized sub-agents for each task |
| Safety Hooks | `block_destructive_commands.py` — dangerous command blocking |
| Adversarial Review | `@reviewer` + `@fact-checker` — Enhanced L2 independent quality critique |
| Decision Log | `autopilot-logs/` — transparent decision tracking |
| Context Preservation | Snapshot + Knowledge Archive + RLM restoration |

**Domain-Specific Gene Expression**:
[Describe which DNA components are most strongly expressed in this workflow. Example: a research workflow strongly expresses the P1 (data sanitization) gene]

---

## Research

### 1. [Step Name]
- **Pre-processing**: [Data sanitization via Python script — optional]
- **Agent**: `@[agent-name]`
- **Verification**:
  - [ ] [Concrete, measurable criterion — structural completeness / functional goal / data consistency / pipeline linkage / cross-step traceability]
  - [ ] [Concrete, measurable criterion]
- **Task**: [Action to perform]
- **Output**: [Step deliverable]
- **Translation**: `@translator` → [output].ko.md | none
- **Post-processing**: [Output sanitization — optional]

### 2. [Step Name]
- **Pre-processing**: [Data preprocessing]
- **Agent**: `@[agent-name]`
- **Verification**:
  - [ ] [Concrete, measurable criterion]
  - [ ] [Concrete, measurable criterion]
- **Task**: [Action to perform]
- **Output**: [Step deliverable]
- **Translation**: `@translator` → [output].ko.md | none

### 3. (human) [Review Step Name]
- **Action**: [Human action]
- **Command**: `/[command-name]`

---

## Planning

### 4. [Step Name]
- **Pre-processing**: [Data preprocessing]
- **Agent**: `@[agent-name]`
- **Verification**:
  - [ ] [Concrete, measurable criterion]
  - [ ] [Pipeline linkage: references core data from prior step output]
- **Task**: [Action to perform]
- **Output**: [Step deliverable]
- **Translation**: `@translator` → [output].ko.md | none
- **Post-processing**: [Output sanitization]

### 5. [Step Name]
- **Agent**: `@[agent-name]`
- **Verification**:
  - [ ] [Concrete, measurable criterion]
  - [ ] [Concrete, measurable criterion]
- **Task**: [Action to perform]
- **Output**: [Step deliverable]
- **Translation**: `@translator` → [output].ko.md | none

### 6. (human) [Review Step Name]
- **Action**: [Human action]
- **Command**: `/[command-name]`

---

## Implementation

### 7. [Step Name]
- **Pre-processing**: [Data preprocessing]
- **Agent**: `@[agent-name]`
- **Verification**:
  - [ ] [Concrete, measurable criterion]
  - [ ] [Core insights from prior steps are reflected in the final deliverable]
- **Task**: [Action to perform]
- **Output**: [Final deliverable]
- **Translation**: `@translator` → [output].ko.md | none

---

## Claude Code Configuration

### Sub-agents

```yaml
# .claude/agents/[agent-name].md frontmatter format
---
name: [unique-identifier]
description: "[Auto-delegation trigger description]"
model: [opus|sonnet|haiku]        # Selected by quality criterion (Absolute Rule 1)
tools: [allowed tools — comma-separated]
disallowedTools: [blocked tools]   # Optional
permissionMode: [default|plan|dontAsk]
maxTurns: [maximum turn count]
memory: [user|project|local]      # C-3: scope definitions below
skills: [list of skills to inject]    # Optional
mcpServers: [available MCP servers]   # Optional
---

[Agent system prompt]
```

> **Model Selection Criterion (Absolute Rule 1)**: opus = highest-quality core work; sonnet = stable repetitive work; haiku = simple auxiliary work. Decide by "is the quality sufficient?" — never by "it is cheaper".

#### Sub-agent Memory Scope Definitions (C-3)

| Scope | Access Range | SOT | Parent Session Context | Knowledge Index | Use Case |
|-------|-------------|-----|------------------------|-----------------|----------|
| `user` | Agents across all projects | read-only | none | available | Global utility agents |
| `project` | Agents within current project | read-only | passed via Task prompt | available | Project-specialist agents (default) |
| `local` | Single agent session | read-only | passed via Task prompt | none | One-shot analysis / processing |

> **Relation to Context Preservation**: A `project`-scoped agent can read session context if the parent's `latest.md` path is included in the Task prompt. A `local`-scoped agent uses only what is passed in the prompt and has no cross-session memory.

### Agent Team (when parallel collaboration is required)

```markdown
### [N]. (team) [Step Name]
- **Team**: `[team-name]`
- **Checkpoint Pattern**: [standard|dense] — selection criterion: `references/claude-code-patterns.md §DCP`
- **Tasks**:
  - `@[teammate-1]` ([model]): [task description]
    - **Checkpoints** (when using dense pattern):
      - CP-1: [direction-setting deliverable]
      - CP-2: [intermediate deliverable]
      - CP-3: [final deliverable]
  - `@[teammate-2]` ([model]): [task description]
- **Join**: [join condition — e.g., proceed to next step after all teammates complete]
- **SOT Writes**: Only the Team Lead updates `state.yaml` (teammates only produce deliverable files)
```

> **Selection Criterion**: Use Agent Team only when parallel work by independent specialists or multi-perspective cross-verification **raises quality** — never because it is faster. Details: `references/claude-code-patterns.md §2`

**Team Lifecycle Patterns:**

| Pattern | Description | SOT Consistency | When to Use |
|---------|-------------|-----------------|-------------|
| **Step-scoped** (default) | TeamCreate at step start → TeamDelete at step end | Simple — track only one active_team | Most cases |
| **Multi-step** | Team is preserved across multiple steps | Complex — must track teammate replacement / addition | When the same expert group must execute consecutive steps |

> **The default is Step-scoped.** Use Multi-step only when a quality improvement is unmistakable, and document the rationale in the SOT section's "quality-first adjustment" field.

### SOT (State Management)
- **SOT File**: `.claude/state.yaml`
- **Write Permission**: [Orchestrator or Team Lead — single write point]
- **Agent Access**: [Read-only — agents only produce deliverable files; direct SOT modification forbidden]
- **Quality-first Adjustment**: [If the default SOT pattern creates a quality bottleneck (e.g., teammates working on stale data), document the structural adjustment rationale here, such as direct teammate-to-teammate output references. If none applies, write "Default pattern applied". Details: `references/claude-code-patterns.md §State Management`]

#### SOT Schema with Agent Team (active_team)

A workflow that contains an Agent Team `(team)` step adds the `active_team` field to the SOT:

```yaml
# state.yaml — additional fields when an Agent Team is active
workflow:
  # ... existing fields (name, current_step, status, outputs, autopilot) ...
  active_team:
    name: "[team-name]"
    status: "partial"               # partial | all_completed
    tasks_completed: ["task-1"]
    tasks_pending: ["task-2", "task-3"]
    completed_summaries:            # RLM Layer 2 — preserves team-work context across session restoration
      task-1:
        agent: "@[agent-name]"
        model: "[opus|sonnet|haiku]"
        output: "[output path]"
        summary: "[task summary — 1–2 sentences]"
  completed_teams: []               # History of completed teams (audit trail)
```

**SOT Update Points (Team Lead only):**
1. Right after `TeamCreate` → record `active_team`
2. As each teammate completes (immediately) → append to `tasks_completed`, record in `completed_summaries`
3. When all tasks complete (immediately) → record `outputs`, increment `current_step`
4. Right after `TeamDelete` → move `active_team` → `completed_teams`

> **Detailed Protocol**: `references/claude-code-patterns.md §SOT Update Protocol`

### Task Management

```markdown
# Task design within a workflow (when an Agent Team is used)
#### Task [N]: [Task Name]
- **subject**: "[short title]"
- **description**: "[what to do + output path]"
- **activeForm**: "[in-progress display string]"
- **owner**: `@[agent-name]`
- **blocks**: [list of Tasks that depend on this one]
- **blockedBy**: [list of Tasks this one depends on]
```

> **Note**: The Task List (`~/.claude/tasks/`) is a work assignment / tracking tool — not the SOT. Workflow state must be managed in the SOT (`state.yaml`).

#### Task Lifecycle (standard flow)

Standard task-management flow performed by the Orchestrator (= Team Lead) inside a `(team)` step:

```
1. TeamCreate(team_name="step-N-team")
   → SOT active_team.name = "step-N-team", status = "partial"

2. TaskCreate(subject, description, activeForm, owner=@teammate-name)
   → Task ID generated (e.g., #1, #2, ...)
   → Append ID to SOT active_team.tasks_pending

3. Task(subagent_type, team_name, name=@teammate-name)
   → Spawns the teammate + auto-receives the task assignment

4. Teammate executes:
   a. TaskUpdate(taskId, status="in_progress")
   b. Produces deliverable (writes file to disk)
   c. L1 self-verification (against the Verification criteria)
   d. L1.5 pACS self-scoring (Pre-mortem → F/C/L)
   e. SendMessage(content="report + pACS score", recipient="team-lead")
   f. TaskUpdate(taskId, status="completed")

5. Team Lead receives and updates SOT:
   a. Receive report → L2 holistic verification
   b. Move ID into SOT active_team.tasks_completed
   c. Record summary into SOT active_team.completed_summaries
   d. On L2 FAIL → SendMessage(feedback) → teammate reworks

6. All tasks complete:
   a. Record SOT outputs.step-N
   b. Increment SOT current_step
   c. SOT active_team.status = "all_completed"
   d. TeamDelete → move SOT active_team → completed_teams
```

> **Task ID ↔ SOT Mapping**: Task IDs are auto-generated by `TaskCreate`. Record the Task subject in SOT `active_team.tasks_completed`, and `{task_subject: {agent, output_path, pacs_score, summary}}` in `completed_summaries`.

### Hooks

```json
// .claude/settings.json format
{
  "hooks": {
    "[event-name]": [
      {
        "matcher": "[target tools — e.g., Edit|Write]",  // Optional
        "hooks": [
          {
            "type": "command",                      // command | prompt | agent
            "command": "[command to execute]",
            "timeout": 30                            // Seconds
          }
        ]
      }
    ]
  }
}
```

**Exit Code Convention**: `0` = pass, `2` = block (stderr → fed back to Claude), other = non-blocking error
**Detailed Patterns**: `references/claude-code-patterns.md §3. Hooks`

### Setup Hooks (optional — when infrastructure verification is needed)

Include this when the workflow depends on Hook scripts, external dependencies, runtime directories, or similar infrastructure.

```json
// .claude/settings.json (Setup event)
{
  "hooks": {
    "Setup": [
      {
        "matcher": "init",
        "hooks": [{
          "type": "command",
          "command": "python3 \"$CLAUDE_PROJECT_DIR\"/.claude/hooks/scripts/[setup_script].py",
          "timeout": 30
        }]
      }
    ]
  }
}
```

| Include When | Exclude When |
|--------------|--------------|
| 3 or more Hook scripts | Simple workflow with no hooks |
| External dependencies (PyYAML, npm, ...) | Standard library only |
| Runtime directories must be pre-created | No infrastructure needed |
| CI/CD pipeline integration (`--init-only`) | Local-only workflow |

> **No SOT Access**: Setup Hooks operate at the infrastructure layer and must not access the SOT (`state.yaml`).
> **Detailed Patterns**: `references/claude-code-patterns.md §3-1. Setup Hooks`

### Slash Commands

```markdown
# .claude/commands/[command-name].md format
---
description: "[command description]"
---

[Prompt sent to Claude when the command is invoked]
$ARGUMENTS  ← user input parameters
```

### Required Skills
[List of required skills — `.claude/skills/[name]/SKILL.md`]

### MCP Servers
[External integration servers — defined in `.mcp.json` or `.claude/settings.json`]

### Runtime Directories

Directories that must be auto-created at workflow execution time. The Setup Hook (`--init`) verifies them in advance.

```yaml
runtime_directories:
  # Required — Verification Gate outputs
  verification-logs/:        # step-N-verify.md (L1 verification result)

  # Conditional — when the corresponding feature is enabled
  autopilot-logs/:           # step-N-decision.md (Autopilot auto-approval decision logs)
  pacs-logs/:                # step-N-pacs.md (pACS self-confidence assessment results)
  review-logs/:              # step-N-review.md (Adversarial Review — Enhanced L2 results)
  translations/:             # glossary.yaml + *.ko.md (@translator translation outputs)
```

> **Initialization Point**: Either create with `mkdir -p` before the workflow's first run, or include verification logic in the Setup Hook.
> **gitignore Considerations**: Recommended to add `verification-logs/`, `autopilot-logs/`, `pacs-logs/` to the project `.gitignore` (runtime artifacts).

### Error Handling

```yaml
error_handling:
  on_agent_failure:
    action: retry_with_feedback
    max_attempts: 3
    escalation: human    # Escalate to user after 3 failures

  on_validation_failure:
    action: retry_or_rollback
    retry_with_feedback: true
    rollback_after: 3    # Roll back to prior step after 3 failures

  on_hook_failure:
    action: log_and_continue   # Hook failures must not block the workflow

  on_context_overflow:
    action: save_and_recover   # Context Preservation System auto-applies

  on_teammate_failure:              # When using an Agent Team
    attempt_1: retry_same_agent     # SendMessage feedback → same teammate retries
    attempt_2: replace_with_upgrade # Shut down teammate → spawn new teammate (upgraded model)
    attempt_3: human_escalation     # AskUserQuestion to request user judgment
```

> **Detailed Patterns**: `references/claude-code-patterns.md §Error Handling`

### Autopilot Logs (when Autopilot mode is used)

```yaml
autopilot_logging:
  log_directory: "autopilot-logs/"
  log_format: "step-{N}-decision.md"
  required_fields:
    - step_number
    - checkpoint_type        # slash_command | ask_user_question
    - decision
    - rationale              # Grounded in Absolute Rule 1
    - timestamp
  template: "references/autopilot-decision-template.md"
```

### pACS Logs (when pACS is enabled — default: enabled)

```yaml
pacs_logging:
  log_directory: "pacs-logs/"
  log_format: "step-{N}-pacs.md"
  translation_log_format: "step-{N}-translation-pacs.md"
  dimensions: [F, C, L]                  # Factual Grounding, Completeness, Logical Coherence
  translation_dimensions: [Ft, Ct, Nt]   # Fidelity, Translation Completeness, Naturalness
  scoring: "min-score"                    # pACS = min(F, C, L)
  triggers:
    GREEN: "≥ 70 → auto-proceed"
    YELLOW: "50-69 → proceed with flag"
    RED: "< 50 → rework or escalate"
  protocol: "AGENTS.md §5.4"
```

**Decision Log Example** (`autopilot-logs/step-3-decision.md`):

```markdown
# Decision Log — Step 3

- **Step**: 3
- **Checkpoint Type**: (human) — Insight review and selection
- **Decision**: Select all top-5 insights (maximize comprehensiveness)
- **Rationale**: Absolute Rule 1 — to maximize quality, include every insight
  rather than excluding any, and let the Planning Phase prioritize. Excluding
  any insight in advance risks information loss.
- **Timestamp**: 2026-02-16 14:30:00
- **Alternatives Considered**:
  - Select only top-3 → rejected for risk of information loss
  - Select 1 per category → rejected because category taxonomy is incomplete
```

> **Runtime Safety Net**: The Stop hook (`generate_context_summary.py`) detects missing Decision Logs and auto-generates them as a safety net. Logs produced directly by Claude always take precedence.

```

## Notation Conventions

| Notation | Meaning |
|----------|---------|
| `(human)` | Human intervention / review required |
| `(team)` | Agent Team parallel execution segment |
| `(hook)` | Automated verification / quality gate |
| `@agent-name` | Sub-agent invocation |
| `@translator` | Translation sub-agent — invoked via the `Translation` field |
| `/command-name` | Slash command execution |
| `[skill-name]` | Skill reference |
| `Review: @reviewer \| @fact-checker \| none` | Whether per-step adversarial review applies (Enhanced L2 — AGENTS.md §5.5) |
| `Translation: ... \| none` | Whether per-step translation applies (text deliverables only) |

## Example: Blog Content Generation Workflow

```markdown
# Blog Content Pipeline

A workflow that systematically researches, plans, and writes blog content.

## Overview

- **Input**: Content channels (RSS, Newsletter, SNS)
- **Output**: Publish-ready blog posts
- **Frequency**: Weekly
- **Autopilot**: disabled

---

## Inherited DNA (Parent Genome)

> This workflow inherits the complete genome of AgenticWorkflow.

- **Quality Gene**: Content quality at each step is the sole criterion (ignore speed and length)
- **SOT Gene**: Centralize pipeline state in `.claude/state.yaml`
- **QA Gene**: L0 (file presence) → L1 (Verification criteria) → L1.5 (pACS self-assessment) → L2 (Adversarial Review) verification stack
- **Strongly Expressed**: P1 (data sanitization — RSS noise removal), P2 (expert delegation — separate collection / analysis / writing)

---

## Research

### 1. Resource Collection
- **Agent**: `@content-collector`
- **Verification**:
  - [ ] Collection completed across every defined channel (RSS, Newsletter, SNS)
  - [ ] Each collected item includes source URL + collection date
  - [ ] At least 10 items collected
- **Task**: Collect the latest content from defined channels
- **Output**: `raw-contents.md`
- **Translation**: none

### 2. Insight Extraction
- **Agent**: `@insight-extractor`
- **Verification**:
  - [ ] Each insight includes its grounding source (reference to an entry in step-1 raw-contents.md)
  - [ ] At least 5 insights, each structured as title + summary + grounding
  - [ ] Structured (title, importance, category) so the step-3 review agent can adjudicate
- **Task**: Derive core insights from the collected content
- **Output**: `insights-list.md`
- **Translation**: `@translator` → `insights-list.ko.md`

### 3. (human) Insight review and selection
- **Action**: Choose insights to develop into articles
- **Command**: `/review-insights`

---

## Planning

### 4. Deep Research
- **Agent**: `@deep-researcher`
- **Verification**:
  - [ ] At least 3 expert sources per topic selected in step 3
  - [ ] Each source includes URL + publication date + a key quotation
  - [ ] Background data / trend figures required for the step-5 outline are present
- **Task**: Research expert sources and trends for the selected topics
- **Output**: `research-notes.md`
- **Translation**: `@translator` → `research-notes.ko.md`

### 5. Outline Authoring
- **Agent**: `@outline-writer`
- **Verification**:
  - [ ] Each article outline contains an intro–body–conclusion structure
  - [ ] Key data from step 4 research is positioned in the outline
  - [ ] Expected length (word count) and target audience are stated
- **Task**: Author article outlines based on the research
- **Output**: `article-outlines.md`
- **Translation**: `@translator` → `article-outlines.ko.md`

### 6. (human) Outline review and feedback
- **Action**: Review the outlines and provide revision direction
- **Command**: `/review-outline`

---

## Implementation

### 7. Final Drafting
- **Agent**: `@article-writer`
- **Verification**:
  - [ ] All revisions from step-6 feedback are reflected
  - [ ] Key insights from step-4 research data are quoted in the body
  - [ ] Intro–body–conclusion structure + SEO meta info (title, description, keywords) included
- **Task**: Write the final articles incorporating the feedback
- **Output**: `final-article.md`

---

## Claude Code Configuration

### Sub-agents

\`\`\`yaml
agents:
  content-collector:
    description: "Collect content from RSS / Newsletter sources"
    tools: [web-fetch, rss-reader]

  insight-extractor:
    description: "Extract core insights from collected content"
    prompt: "From the following content, extract insights suitable as blog topics..."

  deep-researcher:
    description: "Conduct deep research on a topic"
    tools: [web-search, scholar-search]

  outline-writer:
    description: "Author article outlines"
    skills: [writing-style]

  article-writer:
    description: "Write final articles"
    skills: [writing-style, seo-optimization]
\`\`\`

### Slash Commands

\`\`\`yaml
commands:
  /review-insights:
    description: "Display extracted insights and await selection"

  /review-outline:
    description: "Display authored outlines and await feedback input"

  /run-pipeline:
    description: "Execute the full workflow"
\`\`\`

### Agent Team (parallelize Research Phase)

When parallelizing steps 1–2:
- Team name: `blog-research`
- `@content-collector`: collect RSS / Newsletter → produce `raw-contents.md`
- `@trend-analyzer`: analyze trend data → produce `trend-data.md`
- **Join**: Team Lead receives both teammates' outputs → merges state into `state.yaml` → proceeds to Step 3
- **SOT Writes**: Only the Team Lead updates `state.yaml` (teammates only produce deliverable files)

### Hooks

\`\`\`json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write",
        "hooks": [{
          "type": "command",
          "command": "prettier --write \"$(jq -r '.tool_input.file_path')\" 2>/dev/null || true"
        }]
      }
    ],
    "TaskCompleted": [
      {
        "hooks": [{
          "type": "prompt",
          "prompt": "Verify that every source citation is present in the deliverable.",
          "model": "haiku"
        }]
      }
    ]
  }
}
\`\`\`

### Required Skills
- writing-style
- seo-optimization
- content-formatting

### MCP Servers
- rss-reader-mcp
- notion-mcp (optional)
```
