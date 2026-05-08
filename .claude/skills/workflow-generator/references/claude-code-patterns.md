# Claude Code Implementation Patterns

Implementation patterns for executing `workflow.md` on Claude Code.

## Core Components

### 1. Sub-agents

Specialized agents defined as `.md` files in the `.claude/agents/` directory.
Within a single session, work is delegated to them so they can act independently in their own context.

```markdown
# .claude/agents/researcher.md
---
name: researcher
description: 웹 검색 및 자료 조사 전문. 리서치 작업 시 자동 위임.
model: sonnet
tools: Read, Glob, Grep, WebSearch, WebFetch
maxTurns: 30
memory: project
---

당신은 리서치 전문가입니다.
주어진 주제에 대해 체계적으로 자료를 수집하고 요약합니다.

## 작업 원칙
- 모든 정보에 출처(URL) 필수
- 핵심 인사이트를 구조화된 형식으로 정리
- 수집 결과를 마크다운 파일로 저장
```

```markdown
# .claude/agents/writer.md
---
name: writer
description: 컨텐츠 작성 전문
model: opus
tools: Read, Write, Edit, Glob, Grep
skills:
  - writing-style
memory: project
---

당신은 전문 작가입니다.
리서치 자료를 기반으로 고품질 콘텐츠를 작성합니다.
```

```markdown
# .claude/agents/reviewer.md
---
name: reviewer
description: 품질 검토 및 피드백 생성. 코드/문서 변경 후 자동 리뷰.
model: sonnet
tools: Read, Glob, Grep
permissionMode: plan
---

당신은 엄격한 편집자입니다.
다음 기준으로 검토하세요:
- 정확성, 일관성, 완성도
- 출처 검증 여부
- 대상 독자 적합성
```

**Key frontmatter fields:**

| Field | Description | Example |
|-----|------|------|
| `name` | Unique identifier | `researcher` |
| `description` | Auto-delegation trigger description | `"리서치 작업 시 자동 위임"` |
| `model` | Model to use | `opus`, `sonnet`, `haiku` |
| `tools` | Allowed tools (comma-separated) | `Read, Write, Bash` |
| `disallowedTools` | Blocked tools | `Write, Edit` |
| `permissionMode` | Permission mode | `default`, `plan`, `dontAsk` |
| `maxTurns` | Maximum turns | `30` |
| `memory` | Persistent memory scope | `user`, `project`, `local` |
| `skills` | Skills to inject | `[writing-style]` |
| `mcpServers` | MCP servers available | `[slack, github]` |
| `hooks` | Agent-scoped hooks | (see Hooks section below) |

**Design principles:**
- Single responsibility: one role per agent
- Clear I/O: defined per Task
- Minimum tools: assign only what is needed
- Right-size the model: choose opus/sonnet/haiku based on complexity

**Model Selection Protocol (grounded in Absolute Principle 1):**

> The sole criterion for model selection is **the quality bar of the task**. Decide by "is the quality sufficient?", not "is this cheaper?".

| Model | Suitable tasks | Quality profile |
|-----|-----------|----------|
| `opus` | Complex analysis, research, writing — core tasks requiring the highest quality | Top tier |
| `sonnet` | Collection, scanning, structuring — repetitive tasks needing stable quality | High |
| `haiku` | Dashboards, status checks, simple decisions — low-complexity auxiliary tasks | Sufficient |

**Model-selection decision procedure:**

1. What is the **core quality factor** of the task? (Accuracy? Creativity? Analytical depth? Pattern recognition?)
2. Is there a **meaningful quality gap between models** on that factor?
   - **Yes** → choose the higher-tier model (when a gap exists, pick the best)
   - **No** → a lower-tier model is allowed (e.g., exploration quality is model-agnostic — `haiku` permitted)
3. **If uncertain** → choose the higher-tier model (Absolute Principle 1 — guarantee quality)

**Concrete examples:**

| Task | Quality factor | Inter-model gap | Choice | Rationale |
|------|----------|-------------|------|------|
| File exploration / directory layout | Exploration accuracy | None | `haiku` | Exploration results are model-agnostic |
| Synthesizing research findings | Analytical depth & nuance | Significant | `opus` | Depth is the quality core |
| Code review / quality verification | Pattern recognition | Significant | `sonnet`+ | Structural-issue detection is required |
| Data format conversion | Rule adherence | None | `haiku` | Deterministic conversion is model-agnostic |
| Specialized content writing | Creativity & accuracy | Significant | `opus` | Writing quality is the final-deliverable quality |

---

### 2. Agent Teams (Swarm)

A team-based parallel-work system where multiple independent sessions collaborate.
Unlike sub-agents, each member holds a fully independent context.

> **Experimental** — must be enabled in `settings.json`

```json
// settings.json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
  }
}
```

**Architecture:**

```
┌──────────────────────────────────────────────────────┐
│                    Team Lead                          │
│  (TaskCreate → 할당 → SendMessage → 조율)              │
│  ★ SOT 쓰기 권한: state.yaml 갱신은 Team Lead만 수행    │
├──────────┬──────────┬────────────────────────────────┤
│ Teammate │ Teammate │ Teammate                       │
│@researcher│ @writer │ @data-processor                │
│(독립 세션) │(독립 세션)│ (독립 세션)                     │
│ 읽기 전용  │ 읽기 전용 │ 읽기 전용                       │
└──────────┴──────────┴────────────────────────────────┘
     │            │           │
     ├── Shared Task List ────┤  ← 작업 할당/추적 도구
     │  (~/.claude/tasks/)    │
     └── SOT (state.yaml) ───┘  ← 워크플로우 상태 (Team Lead만 쓰기)
```

**Team creation → execution → teardown flow:**

```markdown
## workflow.md 내 Agent Team 정의

### Team: content-pipeline
- **Members**:
  - `@researcher` (sonnet): 자료 수집
  - `@writer` (opus): 콘텐츠 작성
  - `@fact-checker` (opus): 사실 검증
- **Shared Tasks**: `~/.claude/tasks/content-pipeline/`
- **Coordination**: Team Lead가 TaskCreate로 할당, 완료 시 자동 통보
```

**Workflow notation:**

```markdown
### 2. (team) 병렬 리서치
- **Team**: `content-pipeline`
- **Tasks**:
  - `@researcher`: 웹 소스에서 최신 트렌드 수집
  - `@data-processor`: 기존 데이터 정리 및 통계 분석
- **Join**: 모든 팀원 완료 후 Step 3으로
```

**Sub-agent vs. Agent Team — quality-based selection:**

> Choose by **which structure raises the quality of the final deliverable most**, not by speed or cost.

**Quality-judgment matrix (5 factors):**

| Quality factor | Sub-agent advantage | Agent Team advantage | Decision question |
|----------|---------------|----------------|----------|
| **Context depth** | When deep reference to prior-step results matters | When each task demands independent specialism | "Does losing nuance from the prior step degrade quality?" |
| **Cross-verification** | When a single perspective ensures consistency | When multi-perspective analysis removes bias | "Is one analyst sufficient, or are multiple specialists needed?" |
| **Output coherence** | When unified voice/tone matters | When each artifact stands alone | "Will outputs be merged, or remain independent?" |
| **Error isolation** | When errors must be caught in full context | When one task's failure must not propagate | "If one fails, must the whole thing restart?" |
| **Hand-off information loss** | When file-mediated handoff risks losing nuance | When structured data alone is enough | "Is there implicit context that won't fit in the file?" |

**Decision rules:**
1. Sub-agent wins ≥ 3 of the 5 factors → **Sub-agent**
2. Agent Team wins ≥ 3 → **Agent Team**
3. Tie → **Context depth** is the tiebreaker (context loss is irrecoverable)
4. Uncertain → **Sub-agent** (safe default — context preservation is the floor of quality)

**When Agent Team raises quality:**
- Different specialty domains each must be processed independently at top quality
- Multi-perspective analysis / cross-verification yields a richer result than a single agent
- Each specialist must focus 100% in an isolated context to achieve quality

**When Sub-agent raises quality:**
- A single specialist must hold deep context and stay consistent throughout
- Inter-step context-handoff accuracy is the core of quality
- Strong sequential dependency makes the next step's quality depend on the previous

**Teammate-output quality requirements:**

> When using an Agent Team, each Teammate's artifact file must include the structure below, to prevent information loss caused by context isolation.

```markdown
# [산출물 제목]

## 핵심 결과 (Main Output)
[작업 결과 본문 — 절대 기준 1: 완전한 품질, 축약 금지]

## 판단 근거 (Decision Rationale)
- 불확실성이 있는 항목: [명시적 표기]
- 제외한 정보와 제외 이유: [왜 포함하지 않았는가]
- 데이터의 유효 범위/제약: [시간 범위, 소스 한계 등]

## 교차 참조 단서 (Cross-Reference Cues)
- 다른 Teammate가 알아야 할 맥락: [의존성 정보]
- 후속 단계에 영향을 미치는 조건: [전제조건, 주의사항]
```

This structure addresses the **nuance-loss problem of file-mediated handoff**. By carrying not only structured facts but also the context behind judgments, it prevents quality decay even in isolated contexts.

**Team lifecycle patterns:**

> The default recommendation is **Step-scoped Team** (the team is created and torn down per workflow step). It guarantees SOT consistency and error isolation.

| Pattern | Description | SOT consistency | Error isolation | When to use |
|------|------|-----------|----------|----------|
| **Step-scoped** (default) | TeamCreate at the start of a workflow step, TeamDelete at completion | Simple (SOT updated at step boundary) | High (failure does not propagate beyond the step) | Most cases |
| **Multi-step** | Team kept alive across multiple steps | Complex (intermediate state must be managed) | Lower (propagation risk) | Only when teammate cross-reference is core to quality |

```markdown
## Step-scoped Team 흐름

### N. (team) 병렬 리서치
- TeamCreate("research-pipeline") → SOT active_team 기록
- Task 할당 → Teammate 실행 → 산출물 생성
- 모든 Task 완료 → 산출물 검증 (Anti-Skip Guard)
- SOT outputs 기록 + current_step +1
- TeamDelete → SOT active_team 제거, completed_teams에 이동
```

> **See also**: the three patterns for handing context to an agent (Full Delegation, Filtered Delegation, Recursive Decomposition) are detailed in `references/context-injection-patterns.md`.

#### Dense Checkpoint Pattern (DCP)

In `(team)` steps, the default structure — Team Lead verifies only after all Tasks complete — causes full rework when an early direction error occurs. DCP inserts intermediate checkpoints (CPs) to detect direction errors early.

**Existing infrastructure only**: `TaskCreate` + `SendMessage` primitives. No new hook or script required.

**Applicability:**

| Condition | Pattern |
|------|------|
| Task estimated turns ≤ 10 | `standard` (default) |
| Task estimated turns > 10 | `dense` (CP-1/2/3) |
| Task contains direction-decision points | `dense` recommended |
| Rework cost on Task failure is large | `dense` strongly recommended |

**Checkpoint structure (up to 3):**

| CP | Role | Output |
|----|------|--------|
| CP-1 | Discovery/Setup — direction-setting | Target list, data source, methodology report |
| CP-2 | Collection/Draft — intermediate output | Collected-data summary, draft, gap identification |
| CP-3 | Final — final output | Completed analysis + pACS self-rating |

**Embed the CP protocol in TaskCreate Description:**

```markdown
### Checkpoint Protocol (Dense Checkpoint Pattern)
You MUST report at each checkpoint BEFORE proceeding.
Wait for Team Lead acknowledgment before continuing.

**CP-1: [Phase Name]**
- [What to do]
- Report via SendMessage: [what to report]
- STOP and wait for Team Lead response

**CP-2: [Phase Name]** (after CP-1 approval)
- [What to do]
- Report via SendMessage: [what to report]
- STOP and wait for Team Lead response

**CP-3: [Phase Name]** (after CP-2 approval)
- [Final work + output]
- SendMessage: final report + pACS self-rating
- TaskUpdate(completed)
```

**SOT impact**: none. The `active_team` schema is unchanged. CPs are ad-hoc coordination via `SendMessage` and are not recorded in the SOT. The `summary` field of `completed_summaries` may include CP history in natural language (optional).

---

### 3. Hooks

Deterministic automation that runs at specific points of the workflow lifecycle.
Used for code formatting, quality verification, security gating, etc.

#### 3-1. Setup Hooks (infrastructure validation)

A deterministic infrastructure-validation hook that runs **before** session start.
Triggered by the `--init` or `--maintenance` CLI flag, with no access to session context.

> **Quality Impact Path (Absolute Principle 1)**:
> Infrastructure validation → Silent Failure prevention →
> Context Preservation integrity → Session recovery accuracy →
> Infrastructure floor for workflow output quality

**3-Level Progressive Execution:**

| Level | CLI command | Behavior | Use case |
|------|---------|----------|------|
| **Level 1** — Deterministic Only | `claude --init` | Run only Setup Hook scripts (Python) | CI/CD, automated validation |
| **Level 2** — Deterministic + Agentic | `claude --init "/install"` | Setup Hook → agent analyzes/repairs the log | Troubleshooting |
| **Level 3** — Interactive | `claude` (regular session) | Setup + full session | Day-to-day work |

**Setup Hook configuration:**

```json
// .claude/settings.json (Project — 프로젝트별 인프라 검증)
{
  "hooks": {
    "Setup": [
      {
        "matcher": "init",
        "hooks": [{
          "type": "command",
          "command": "python3 \"$CLAUDE_PROJECT_DIR\"/.claude/hooks/scripts/setup_init.py",
          "timeout": 30
        }]
      },
      {
        "matcher": "maintenance",
        "hooks": [{
          "type": "command",
          "command": "python3 \"$CLAUDE_PROJECT_DIR\"/.claude/hooks/scripts/setup_maintenance.py",
          "timeout": 30
        }]
      }
    ]
  }
}
```

**hookSpecificOutput protocol:**

The stdout-JSON output format for a Setup Hook. Claude Code parses it and injects it into the session-start context:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "Setup",
    "additionalContext": "Infrastructure validation: 10/12 passed (1 critical, 1 warning)"
  }
}
```

**Exit-code rules (same as ordinary hooks):**

| Code | Behavior | Meaning in a Setup Hook |
|------|------|---------------------|
| `0` | Success | Infrastructure healthy — session start allowed |
| `2` | Block | Critical issue detected — must be fixed before session start |
| Other | Non-blocking error | Hook itself errored (session still starts) |

**When to include in a workflow:**

| Inclusion condition | Description |
|----------|------|
| ≥ 3 hook scripts | Script-syntax errors can cause Silent Failure |
| External dependencies needed (e.g., PyYAML) | Missing runtime dependencies degrade behavior |
| Runtime directories required | Pre-create runtime infrastructure such as Context Preservation |
| CI/CD pipeline integration | `--init-only` enables headless validation |

| Exclusion condition | Description |
|----------|------|
| Simple workflow without hooks | Nothing to validate |
| No external dependencies | Environment validation unnecessary |

**SOT non-access principle:**

A Setup Hook **does not access** the SOT (`state.yaml`).
Setup is the infrastructure layer; the SOT is the workflow-state layer.
Infrastructure validation operates below the workflow-execution layer.

**Rationale for bypassing context_guard.py:**

A Setup Hook is invoked directly from project settings (`.claude/settings.json`).
Reasons it does not go through the global dispatcher (`context_guard.py`):
1. Setup is project-specific infrastructure validation — not a global concern
2. It runs **before** session start — orthogonal to in-session event routing
3. The `--init`/`--maintenance` triggers are independent of SessionStart/Stop hooks

**Slash Command integration (Level 2):**

Slash commands that analyze a Setup Hook's log file:

| Slash Command | Trigger | Analyzes |
|--------------|--------|----------|
| `/install` | `claude --init "/install"` | `setup.init.log` — diagnose and fix |
| `/maintenance` | `claude --maintenance "/maintenance"` | `setup.maintenance.log` — health check & cleanup |

**Configuration locations:**

| Location | Scope | Shareable |
|------|------|----------|
| `~/.claude/settings.json` | Global (all projects) | No |
| `.claude/settings.json` | Project | Yes (committable) |
| `.claude/settings.local.json` | Project (local) | No |
| Agent frontmatter `hooks:` | Agent scope | Yes |

**Major hook events:**

| Event | When fired | Blockable | Workflow purpose |
|--------|---------|----------|-------------|
| `Setup` | **Before session start** (`--init`/`--maintenance`) | Yes (exit 2) | Infrastructure validation, health check (see §3-1) |
| `SessionStart` | Session start/resume | No | Context restoration, environment-variable setup |
| `PreToolUse` | Before tool execution | Yes | Block dangerous commands, modify input |
| `PostToolUse` | After tool execution | No | Auto-formatting, log recording |
| `Stop` | Claude response complete | Yes | Save context, generate summary |
| `SessionEnd` | Session end (`/clear`) | No | Save full snapshot, Knowledge Archive |
| `UserPromptSubmit` | After user input | Yes | Input validation, pre-processing |
| `SubagentStart` | Sub-agent spawn | No | Environment preparation |
| `SubagentStop` | Sub-agent termination | Yes | Result verification |
| `TeammateIdle` | Teammate transitions to idle | Yes | Assign additional work |
| `TaskCompleted` | Task completion | Yes | Quality gate (block via exit 2) |
| `PreCompact` | Before context compaction | No | Preserve important state |

**Hook types:**

```json
// Type 1: Command — 셸 스크립트 실행
{
  "type": "command",
  "command": "python3 \"$CLAUDE_PROJECT_DIR\"/.claude/hooks/scripts/validate.py",
  "timeout": 30
}

// Type 2: Prompt — LLM 단일턴 판단
{
  "type": "prompt",
  "prompt": "이 변경이 기존 API 호환성을 깨뜨리는지 평가하세요. $ARGUMENTS",
  "model": "haiku"
}

// Type 3: Agent — 서브에이전트 기반 검증 (최대 50턴)
{
  "type": "agent",
  "prompt": "테스트 스위트를 실행하고 결과를 검증하세요. $ARGUMENTS",
  "timeout": 120
}
```

**Workflow application example:**

```json
// .claude/settings.json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "jq -r '.tool_input.file_path' | xargs prettier --write 2>/dev/null || true",
            "statusMessage": "자동 포맷팅 중..."
          }
        ]
      }
    ],
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "test -f \"$CLAUDE_PROJECT_DIR\"/.claude/hooks/scripts/block-destructive.sh && bash \"$CLAUDE_PROJECT_DIR\"/.claude/hooks/scripts/block-destructive.sh || true"
          }
        ]
      }
    ],
    "TaskCompleted": [
      {
        "hooks": [
          {
            "type": "agent",
            "prompt": "완료된 태스크의 산출물 품질을 검증하세요. 기준 미달 시 거부하세요.",
            "timeout": 60
          }
        ]
      }
    ],
    "SessionStart": [
      {
        "matcher": "startup",
        "hooks": [
          {
            "type": "command",
            "command": "test -f \"$CLAUDE_PROJECT_DIR\"/.claude/hooks/scripts/restore_context.py && python3 \"$CLAUDE_PROJECT_DIR\"/.claude/hooks/scripts/restore_context.py || true"
          }
        ]
      }
    ]
  }
}
```

**Exit-code rules:**

| Code | Behavior | When to use |
|------|------|---------|
| `0` | Allow (parse JSON output) | Normal pass |
| `2` | Block (stderr → fed back to Claude) | Prevent unsafe action, fail quality |
| Other | Non-blocking error (logged) | Debug information |

**Agent-embedded hook (frontmatter):**

```markdown
---
name: db-reader
description: 읽기 전용 DB 쿼리 실행
tools: Bash
hooks:
  PreToolUse:
    - matcher: "Bash"
      hooks:
        - type: command
          command: "./scripts/validate-readonly-query.sh"
---
```

---

### 4. Slash Commands

User interaction and workflow control.
Defined as `.md` files in the `.claude/commands/` directory.

```markdown
# .claude/commands/start-workflow.md
---
description: "워크플로우 실행 시작"
---

workflow.md에서 $ARGUMENTS 워크플로우를 읽고
순차적으로 각 단계를 실행합니다.
```

```markdown
# .claude/commands/review-output.md
---
description: "산출물 검토 및 승인/반려"
---

현재 단계의 산출물을 표시하고 사용자의 승인/반려를 대기합니다.
- 승인 시: 다음 단계로 자동 진행
- 반려 시: 피드백을 에이전트에 전달하여 재작업
```

**Command parameter passing:**

A Slash Command can receive user input via `$ARGUMENTS`:

```markdown
# .claude/commands/select-topic.md
---
description: "주제 선택 후 워크플로우 진행"
---

선택된 주제 번호: $ARGUMENTS

이 주제를 기반으로 워크플로우의 다음 단계를 진행합니다.
- state.yaml의 selected_topic 필드를 업데이트
- 해당 주제에 맞는 @deep-researcher에게 리서치 위임
```

---

### 4-1. AskUserQuestion (User Question)

A tool that programmatically delivers structured questions to the user during workflow execution.
While Slash Commands "define" the user-intervention point, AskUserQuestion is the tool the agent uses to "actively" ask the user.

> **Apply rule P4**: at most 4 questions, each with 2–4 options. If there is no ambiguity, proceed without asking.

**Workflow application example:**

```markdown
### 1. (research) 요구사항 수집
- **Agent**: Orchestrator (직접 수행)
- **Tool**: AskUserQuestion
- **Strategy**: 반복적 질문으로 요구사항 구체화

#### 질문 설계:

**Round 1: 목적 파악**
1. "이 워크플로우의 주요 목적은 무엇입니까?"
   - (a) 신규 콘텐츠 생성
   - (b) 기존 콘텐츠 리팩토링
   - (c) 데이터 분석 및 보고서 생성

2. "대상 독자는 누구입니까?"
   - (a) 기술 전문가
   - (b) 비즈니스 의사결정권자
   - (c) 일반 사용자

**Round 2: 제약조건 파악** (Round 1 결과에 따라 동적 질문)
3. "우선순위가 높은 품질 기준은?"
   - (a) 정확성 (출처 검증 필수)
   - (b) 가독성 (쉬운 표현 우선)
   - (c) 포괄성 (모든 측면 커버)

- **Output**: `requirements.md` (구조화된 요구사항 문서)
- **SOT Update**: state.yaml에 수집된 요구사항 요약 기록
```

**Use in Case 1 (idea-only) workflows:**

When the user offers only an idea without concrete requirements, use AskUserQuestion as the core tool of the Research Phase:

```markdown
### Research Phase — 요구사항 구체화
1. AskUserQuestion으로 핵심 방향 2-3개 질문 (P4 규칙 준수)
2. 응답 기반으로 @researcher가 관련 자료 수집
3. 수집 결과를 바탕으로 AskUserQuestion 2차 질문 (옵션 제시)
4. 최종 요구사항 문서 생성 → Planning Phase로 전달
```

**Slash Command vs. AskUserQuestion:**

| Aspect | Slash Command | AskUserQuestion |
|------|-------------|-----------------|
| **Trigger** | Run by the user directly | Invoked actively by the agent |
| **Definition** | `.claude/commands/*.md` | Inside a workflow step |
| **Purpose** | Review/approve/select (predefined intervention) | Requirements gathering / option selection (dynamic question) |
| **Best phase** | Planning (review), Implementation (approval) | Research (requirements), Planning (option selection) |
| **Rule P4** | N/A (user-driven) | Applies (max 4 questions, 2–4 options each) |
| **State management** | Reflects user input in the SOT | Reflects user input in the SOT |

---

### 5. Skills Integration

Reusable knowledge/logic packages. Skills offer two execution contexts.

#### Inline Skill (default)

The skill content is injected directly into the main conversation. Conversation history is accessible.

```markdown
# workflow.md 내 inline skill 참조

### 5. 글 작성
- **Agent**: `@writer`
- **Skills**: `[writing-style]`, `[seo-optimization]`
- **Task**: 개요를 기반으로 최종 글 작성
```

- **Suitable for**: guidelines, conversational workflows, domain-expertise injection
- **SOT**: directly accessible from the main conversation context

#### Forked Skill (`context: fork`)

The skill content becomes the **task prompt of a separate sub-agent**. Runs in an isolated context.

```yaml
# SKILL.md frontmatter
---
name: code-analyzer
description: Analyzes codebase structure and produces reports.
context: fork
agent: general-purpose    # Explore | Plan | general-purpose | <custom-agent>
---
```

- **Suitable for**: independent analysis, bulk processing, codebase exploration, file conversion
- **Conversation history**: none (isolated)
- **SOT access**: indirect — inject SOT state via `!`command`` pre-processing

**Agent-type selection:**

| Agent type | Model | Tools | Purpose |
|-----------|------|------|------|
| `Explore` | Haiku | Read-only | File exploration, code search |
| `Plan` | Inherited | Read-only | Architecture research, implementation planning |
| `general-purpose` | Inherited | Full | Multi-step tasks, file generation |
| Custom agent | Per config | Per config | Specialized role defined in `.claude/agents/` |

#### Fork + SOT Integration Pattern

A forked skill cannot modify the SOT directly. To preserve data integrity:

1. **Inject the SOT via pre-processing**: in the skill content, inject an SOT snapshot using `!`cat state.yaml``
2. **Output to a file**: the fork stores its artifact as a file → the Orchestrator records the path in the SOT's `outputs`
3. **No SOT writes**: a fork is strictly forbidden from writing to the SOT (Absolute Principle 2)

#### Skill Hot-Reload

When a skill file under `~/.claude/skills/` or `.claude/skills/` is edited, **the change applies immediately without restarting the session**. Sub-agents (`.claude/agents/`) require either the `/agents` command or a session restart.

**Inline vs. Fork — selection criteria:**

| Criterion | Inline | Fork |
|------|--------|------|
| Needs user dialogue (Q&A, confirmation) | ✅ | ❌ |
| Works on the conversation context (in-progress writing, discussion) | ✅ | ❌ |
| Independent analysis/transformation | ❌ | ✅ |
| Execution detail would clutter the main conversation | ❌ | ✅ |
| SOT-state access | Direct | Indirect (via `!`cmd`` pre-processing) |

### 6. MCP Server Integration

External-service integration. Defined in `.claude/settings.json` or `.mcp.json`.

```json
// .mcp.json
{
  "mcpServers": {
    "notion": {
      "command": "npx",
      "args": ["-y", "@notionhq/mcp-server"],
      "env": { "NOTION_TOKEN": "${NOTION_TOKEN}" }
    },
    "slack": {
      "command": "npx",
      "args": ["-y", "@anthropic/mcp-slack"],
      "env": { "SLACK_TOKEN": "${SLACK_TOKEN}" }
    }
  }
}
```

---

## Workflow Execution Patterns

### Pattern 1: Sequential Pipeline (Sub-agent)

The default pattern, with steps executed sequentially.

```
@agent-1 → @agent-2 → (human) → @agent-3 → @agent-4
```

**Quality rationale:** holding deep context in a single specialist raises consistency and accuracy.

### Pattern 2: Parallel Branches (Agent Team)

Independent steps run in parallel.

```
               ┌→ @teammate-a ─┐
(team-lead) ──┤                ├→ (human) → @agent-merge
               └→ @teammate-b ─┘
```

**Quality rationale:** independent focus per specialist + multi-perspective combination produces a richer result than a single agent.

### Pattern 3: Conditional Flow

Branches by condition.

```
@agent-1 → Condition? ─┬→ Path A → @agent-3
                        └→ Path B → @agent-3
```

### Pattern 4: Hook-gated Pipeline

A pipeline with automated verification gates.

```
@agent-1 → [Hook: 포맷 검증] → @agent-2 → [Hook: 품질 검증] → (human)
                 ↓ fail                          ↓ fail
            자동 재시도                      Claude에 피드백
```

**When to use:** when code quality, security verification, or output-standard compliance matters.

### Pattern 5: Team + Hook Combined

An advanced pattern that combines team work with quality gates.

```
(team-lead)
  ├→ @researcher [TaskCompleted hook: 출처 검증]
  ├→ @writer [TaskCompleted hook: 품질 검증]
  └→ @fact-checker [SubagentStop hook: 결과 병합]
       ↓ all complete
  (human) → @editor → 최종본
```

---

## Human-in-the-Loop Patterns

### Review-then-proceed

```markdown
### 3. (human) 검토 및 승인
- **Pause**: 자동 일시정지
- **Display**: 이전 단계 결과물 표시
- **Input**: 승인/반려/수정요청
- **Resume**: `/approve` 또는 `/request-revision "피드백"`
```

### Selection input

```markdown
### 3. (human) 옵션 선택
- **Display**: 옵션 목록 표시
- **Input**: 번호 또는 항목 선택
- **Command**: `/select 1,3,5`
```

### Hook-driven automated quality gate

A pattern that verifies quality automatically without human intervention.

```markdown
### 3. (hook) 자동 품질 검증
- **Event**: `TaskCompleted`
- **Type**: `agent`
- **Check**: 산출물이 품질 기준 충족 여부
- **Pass**: 다음 단계로 자동 진행
- **Fail**: exit 2 → 에이전트에 피드백 전달, 재작업
```

## Autopilot Execution Pattern

How the Orchestrator handles `(human)` steps in Autopilot mode.

### Auto-Approve with Full Execution

```markdown
### 3. (human) 인사이트 검토 및 선정
- **Autopilot 동작**:
  1. 이전 단계의 산출물을 **완전히** 생성 (축약 금지)
  2. 산출물을 검토하여 품질 극대화 기본값 결정 (절대 기준 1)
  3. 결정을 `autopilot-logs/step-3-decision.md`에 기록
  4. SOT 갱신: `auto_approved_steps`에 3 추가
  5. 다음 단계로 진행
- **Interactive 동작 (기본값)**:
  - 위와 동일하되, 3단계에서 사용자 입력 대기
```

### Anti-Skip Invariant

```
FOR step IN workflow.steps:
  EXECUTE(step)                    # 모든 단계 실행 — 생략 금지
  ASSERT output_exists(step)       # 산출물 존재 확인
  ASSERT output_not_empty(step)    # 빈 산출물 금지
  IF step.is_human AND autopilot.enabled:
    auto_approve(step)             # 자동 승인
    log_decision(step)             # 결정 로그
  UPDATE_SOT(step)                 # SOT 갱신
```

### Anti-Skip Execution Protocol (concrete pseudocode)

```python
MAX_VERIFICATION_RETRIES = 2

def execute_workflow_step(step, sot):
    """Orchestrator가 각 워크플로우 단계를 실행하는 프로토콜.

    절대 기준 1: 모든 산출물은 완전한 품질로 생성.
    절대 기준 2: SOT만이 상태의 단일 진실 원천.
    Verification Protocol: 기능적 목표 100% 달성 확인 (AGENTS.md §5.3).
    """
    # 1. Pre-validation (이전 단계 산출물 검증)
    if step.number > 1:
        prev_key = f"step-{step.number - 1}"
        prev_path = sot.outputs.get(prev_key)
        assert prev_path, f"Step {step.number - 1} output not in SOT"
        assert file_exists(prev_path), f"Step {step.number - 1} output missing"
        assert file_size(prev_path) >= 100, f"Step {step.number - 1} output too small (< 100 bytes)"

    # 1b. Read Verification Criteria BEFORE execution
    verification_criteria = step.get_verification_criteria()  # None if absent

    # 2. Execute step FULLY (Anti-Abbreviation Rule)
    output = step.execute()  # 완전 실행, 축약 금지

    # 3. Save output to disk
    write_file(step.output_path, output)

    # 4. Handle (human) checkpoint
    if step.is_human and sot.autopilot.enabled:
        decision = auto_approve_with_quality_default(step, output)
        write_decision_log(step.number, decision)
        # Decision Log: autopilot-logs/step-N-decision.md
        sot.autopilot.auto_approved_steps.append(step.number)

    # 5. Handle (hook) — NEVER override exit code 2
    if step.is_hook and result.exit_code == 2:
        handle_hook_failure(step, result.stderr)
        return  # BLOCKED — do NOT advance

    # 6. Verification Gate (AGENTS.md §5.3 — 하위 호환: 기준 없으면 건너뜀)
    if verification_criteria:
        verify_result = self_verify(step.output, verification_criteria)
        retry_count = 0
        while not verify_result.all_pass and retry_count < MAX_VERIFICATION_RETRIES:
            # 실패 기준만 식별하여 해당 부분만 재실행 (전체 재작업 아님)
            remediate(step.output, verify_result.failed_criteria)
            write_file(step.output_path, step.output)  # 갱신된 산출물 저장
            verify_result = self_verify(step.output, verification_criteria)
            retry_count += 1

        if not verify_result.all_pass:
            escalate_to_user(step, verify_result)  # 2회 초과 시 사용자 에스컬레이션
            return  # BLOCKED — do NOT advance

        write_verification_log(step.number, verify_result, retry_count)
        # Verification Log: verification-logs/step-N-verify.md

    # 6b. pACS Self-Rating (AGENTS.md §5.4)
    # ... (기존 pACS 로직 — 생략)

    # 6c. Adversarial Review — Enhanced L2 (AGENTS.md §5.5)
    if step.review_agent:  # Review: @reviewer | @fact-checker | none
        review_output = invoke_subagent(step.review_agent, {
            "artifact": step.output_path,
            "context": step.context_files,
            "generator_pacs": pacs_score,
        })
        write_file(f"review-logs/step-{step.number}-review.md", review_output)

        # P1 Validation (deterministic — validate_review.py)
        validation = run_bash(f"python3 .claude/hooks/scripts/validate_review.py "
                              f"--step {step.number} --project-dir .")
        if not validation.valid:
            escalate_to_user(step, validation.warnings)
            return  # BLOCKED

        if validation.verdict == "FAIL":
            retry_count = 0
            while validation.verdict == "FAIL" and retry_count < MAX_VERIFICATION_RETRIES:
                remediate(step.output, review_output.critical_issues)
                write_file(step.output_path, step.output)
                review_output = invoke_subagent(step.review_agent, {...})
                write_file(f"review-logs/step-{step.number}-review.md", review_output)
                validation = run_bash(f"python3 validate_review.py --step {step.number}")
                retry_count += 1
            if validation.verdict == "FAIL":
                escalate_to_user(step, "Review FAIL after max retries")
                return  # BLOCKED

    # 6d. Translation (Review PASS 후에만 — AGENTS.md §5.5 순서 제약)
    if step.translation_agent and (not step.review_agent or validation.verdict == "PASS"):
        invoke_subagent(step.translation_agent, step.output_path)

    # 7. Update SOT (순차적으로만 +1 증가)
    sot.outputs[f"step-{step.number}"] = step.output_path
    sot.current_step += 1  # NEVER increment by more than 1
```

**Verification Gate design principles:**
- **Placement**: after the Hook (#5) and before the SOT update (#7) — deterministic gate first, then semantic gate
- **Backward compatible**: when `verification_criteria` is `None`, the gate is skipped, preserving existing behavior
- **Partial re-execution**: do not redo the entire step — only fix the parts corresponding to the failed criteria
- **No SOT impact**: verification state is recorded under `verification-logs/`. No SOT-schema change required — `current_step` advancement already implies "verified"

**Adversarial Review design principles:**
- **Placement**: after pACS (#6b) and before Translation (#6d) — translate only after the review passes
- **Backward compatible**: when `step.review_agent` is `None`, the review is skipped, preserving existing behavior
- **P1 validation**: `validate_review.py` deterministically checks the structural integrity of the review report
- **Rework loop**: on Review FAIL, fix only the Critical issues, then re-review (max 10 iterations)

### Anti-Abbreviation Rule

Even in Autopilot mode, the agent must produce a complete deliverable as if a human were reviewing it.
"Brief because it is automated" is a **violation of Absolute Principle 1**.

### Hook Behavior (unchanged)

```
(human) → Autopilot 자동 승인 대상
(hook)  → Autopilot 영향 없음 — 그대로 차단/통과
(team)  → Autopilot: Team Lead가 Task 할당·모델 선택·산출물 검증 자동 수행
```

### Autopilot + Agent Team Checklist

> Additional items to perform when running a `(team)` step under Autopilot.

```
#### (team) 단계 시작 전
- [ ] TeamCreate 후 SOT active_team에 팀 정보 기록
- [ ] 각 Task의 owner 할당 근거를 Decision Log에 기록
- [ ] 모델 선택 근거를 Decision Log에 기록 (모델 선택 프로토콜 참조)

#### (team) 단계 실행 중
- [ ] 각 Teammate는 보고 전 자기 검증 수행 (L1 — AGENTS.md §5.3)
- [ ] 각 Teammate 완료 시 SOT active_team 즉시 갱신
- [ ] Team Lead가 각 Teammate 산출물을 단계 검증 기준 대비 검증 (L2)
- [ ] L2 FAIL 시 SendMessage로 구체적 피드백 + 재실행 지시
- [ ] 실패 시 Team 에러 처리 프로토콜 적용

#### (team) 단계 완료 후
- [ ] 모든 산출물 교차 검증 수행 (품질 게이트)
- [ ] verification-logs/step-N-verify.md 생성 (Verification 기준 있는 경우)
- [ ] SOT outputs에 최종 산출물 경로 기록
- [ ] SOT current_step +1
- [ ] TeamDelete → SOT active_team을 completed_teams로 이동
- [ ] autopilot-logs/step-N-decision.md에 팀 결정 사항 기록
```

### Runtime Reinforcement Mechanism

A hybrid (Hook + prompt) structure that reinforces Autopilot's design intent at runtime:

| Layer | Mechanism | Role |
|------|---------|------|
| **Hook** | `restore_context.py` | Inject AUTOPILOT EXECUTION RULES at SessionStart |
| **Hook** | `generate_context_summary.py` | At Stop, auto-fill missing Decision Logs and detect missing Reviews |
| **Hook** | `_context_lib.py` | Preserve the Autopilot state section (IMMORTAL) in snapshots + Review P1 validation function |
| **Hook** | `update_work_log.py` | Add Autopilot step-tracking fields to `work_log` |
| **Prompt** | `docs/protocols/autopilot-execution.md` | Autopilot Execution Checklist (MANDATORY) |
| **Prompt** | This file | Anti-Skip Execution Protocol + Verification Gate pseudocode |
| **Prompt** | `AGENTS.md §5.3` | Verification Protocol — verification-criterion types, execution protocol, log format |

---

## State Management (SOT Design)

> **Absolute Principle 2 applies**: all shared state in the workflow is concentrated in a **single file (the SOT)**. Only the Orchestrator (or the Team Lead) holds write authority.
>
> **Absolute Principle 1 takes precedence**: when the SOT structure degrades the quality of the final deliverable (e.g., a single write point becomes an information bottleneck and agents work on stale data), structural adjustment for quality is allowed. The SOT is a **means** to guarantee quality, not an **end** that constrains it.

### SOT File Structure

```yaml
# .claude/state.yaml — 단일 SOT 파일
workflow:
  name: "blog-pipeline"
  current_step: 3
  status: "paused"               # running | paused | completed | escalated
  outputs:
    step-1: "raw-contents.md"
    step-2: "insights-list.md"
  pending_input:
    type: "selection"
    options: [...]

  # Agent Team 상태 (team 단계 진행 중일 때만 존재)
  active_team:
    name: "research-pipeline"       # TeamCreate에 전달한 team_name
    status: "partial"               # partial | all_completed
    tasks_completed: ["task-1"]     # 완료된 Task ID 목록
    tasks_pending: ["task-2", "task-3"]  # 미완료 Task ID 목록
    completed_summaries:            # RLM 호환 — 팀원 작업 요약 (세션 복원용)
      task-1:
        agent: "@researcher"
        model: "sonnet"
        output: "research/trends.md"
        summary: "10개 출처에서 5개 핵심 트렌드 도출"
  completed_teams: []               # 종료된 팀 이력 (감사 추적)

  # Autopilot 필드 — workflow 하위 (AGENTS.md §5.1 정본 스키마)
  autopilot:
    enabled: true
    activated_at: "2026-02-16T10:30:00"
    auto_approved_steps: [3, 6]  # 자동 승인된 (human) 단계 목록
```

### SOT State Management Protocol (C-1)

The operating protocol for managing the SOT safely during workflow execution.

#### SOT Access Rules

| Role | Read | Write | Notes |
|------|------|------|------|
| Orchestrator / Team Lead | O | O | The sole writer |
| Sub-agent | O | X | Produces only artifact files |
| Teammate | O | X | Reports results to the Team Lead |
| Hook script | O | X | Writes only to `context-snapshots/` |

#### SOT Lifecycle

```
1. 워크플로우 시작 → SOT 생성 (state.yaml)
2. 각 단계 완료 → outputs에 경로 기록, current_step +1
3. (team) 단계 → active_team 생성 → 팀원 작업 → completed_summaries 갱신
4. (human) + autopilot → auto_approved_steps에 추가
5. 워크플로우 완료 → status: "completed"
```

#### Anti-Skip Guard verification (MIN_OUTPUT_SIZE: 100 bytes)

```python
# 단계 전진 전 반드시 수행
assert os.path.exists(output_path), "산출물 파일 없음"
assert os.path.getsize(output_path) >= 100, "산출물 크기 부족 (최소 100 bytes)"
sot.outputs[f"step-{N}"] = output_path
sot.current_step += 1  # 반드시 +1만
```

### SOT Update Protocol (when using a Team)

> A deterministic protocol for **when** the Team Lead updates the SOT. It prevents state inconsistencies caused by timing ambiguity.

```
SOT 갱신 타이밍 (결정론적):

1. TeamCreate 직후:
   → SOT active_team에 팀 정보 기록 (name, status: "partial", tasks_pending)

2. 각 Teammate 완료 통보 수신 시 (즉시):
   → 산출물 파일 존재 검증 (Anti-Skip Guard)
   → SOT active_team.tasks_completed에 추가
   → SOT active_team.completed_summaries에 요약 기록
   → SOT active_team.tasks_pending에서 제거

3. 해당 단계의 모든 Task 완료 시 (즉시):
   → SOT active_team.status = "all_completed"
   → SOT outputs에 단계 산출물 경로 기록
   → SOT current_step +1 증가

4. TeamDelete 직후:
   → SOT active_team 전체를 completed_teams에 이동
   → SOT active_team 필드 제거

불변량 (Invariant):
  - SOT 갱신 전에 반드시 산출물이 디스크에 존재해야 함
  - current_step 증가 전에 반드시 모든 Task가 completed여야 함
  - active_team은 하나만 존재 가능 (동시 다중 팀 금지 — SOT 단일 쓰기 원칙)
```

> **Relation between the SOT and the Task System**: the Task System (`.claude/tasks/`) is the runtime-execution layer. The SOT (`state.yaml`) is the single source of truth, and the Task System is a coordination tool between agents. Because `active_team` in the SOT mirrors a summary of the Task System's state, reading the SOT alone on session restore is enough to grasp the full team-work context.

> **Schema canon**: the `workflow.autopilot` structure defined in AGENTS.md §5.1 is canonical. `_context_lib.read_autopilot_state()` supports both schemas (`workflow.autopilot` and the top-level `autopilot`) but searches the AGENTS.md location first. In environments without PyYAML, it falls back to regex.

### Write-Authority Rules

| Structure | SOT writer | Other agents |
|------|----------------|-------------|
| Sequential sub-agents | Orchestrator | Return results to the Orchestrator → Orchestrator updates the SOT |
| Agent Team | Team Lead | Members produce only artifact files → Team Lead merges state into the SOT |
| Hook-driven | Hook script | SOT read-only (for verification). State changes not allowed |

> **Absolute Principle 1 override exception**: when the rule above causes a quality bottleneck (e.g., a Team Lead as the sole write point forces members to work on stale data), the structure may be adjusted under these conditions:
> 1. **Direct artifact-file references**: members may read each other's artifact files (`.md`, `.json`, etc.) directly, bypassing the SOT — only the final state is recorded in the SOT
> 2. **Documented rationale**: state explicitly in the workflow why the default SOT pattern would degrade quality
> 3. **Keep the SOT itself**: even with structural adjustment, do not remove the SOT file — the single point that records the final state must be preserved

### Hierarchical Memory Structure

```
전역 메모리 (SOT — 단일 파일)
  └─ .claude/state.yaml
       ├─ workflow 상태 (current_step, status)
       ├─ 단계별 산출물 경로 (outputs)
       └─ 에러/롤백 정보

로컬 메모리 (에이전트별 — 각자의 작업 컨텍스트)
  ├─ Sub-agent: 위임받은 Task + 이전 단계 산출물 (읽기 전용)
  ├─ Teammate: 할당된 Task + 필요 입력 파일 (읽기 전용)
  └─ Hook: 검증 대상 산출물 (읽기 전용)
```

### SOT Flow inside an Agent Team

**Default pattern:**

```
Teammate A → 산출물 파일 생성 (output-a.md)
Teammate B → 산출물 파일 생성 (output-b.md)
     ↓ 완료 통보 (SendMessage)
Team Lead → state.yaml에 상태 병합 (유일한 쓰기 지점)
     ↓
다음 단계로 진행
```

**Quality-first pattern (when applying the Absolute Principle 1 override):**

```
Teammate A → 산출물 파일 생성 (output-a.md)
     ↓ Teammate B가 output-a.md를 직접 참조 (품질을 위한 교차 검증)
Teammate B → 산출물 파일 생성 (output-b.md, output-a.md 참조 반영)
     ↓ 완료 통보 (SendMessage)
Team Lead → state.yaml에 최종 상태 병합 (SOT 단일 기록 지점은 유지)
     ↓
다음 단계로 진행
```

> **Applicability**: direct cross-references between teammates are allowed only when **a quality improvement is demonstrable** (e.g., cross-verification, feedback loops). Direct references for mere convenience are not allowed. The SOT file's single-write point must be preserved in all cases.

> **Note**: Claude Code's Task List (`~/.claude/tasks/{team-name}/`) is a **work-assignment/tracking tool**, not the workflow's state (SOT). The workflow's progress, output paths, and error information must be managed in the SOT file (`state.yaml`).

## Task Management System (TaskCreate/TaskUpdate/TaskList)

Claude Code's built-in task-management tools. Used for assigning, tracking, and coordinating work in an Agent Team.

> **Relation to the SOT**: the Task List (`~/.claude/tasks/{team-name}/`) is a **work-assignment/tracking tool**. Workflow state (`current_step`, `status`, `outputs`) must live in the SOT (`state.yaml`). The Task List does not replace the SOT.

### TaskCreate — task creation

```markdown
## workflow.md 내 Task 설계

### 2. (team) 병렬 리서치
- **Team**: `research-pipeline`
- **Task 정의**:

  #### Task 1: 웹 트렌드 수집
  - **subject**: "최신 AI 트렌드 웹 리서치"
  - **description**: "2024-2025 AI 산업 트렌드를 웹에서 수집. 최소 10개 출처 필요. 결과를 research/trends.md에 저장"
  - **activeForm**: "AI 트렌드 리서치 중"
  - **owner**: `@researcher`
  - **blocks**: [Task 3]  ← Task 3은 이 결과에 의존

  #### Task 2: 기존 데이터 분석
  - **subject**: "내부 데이터 통계 분석"
  - **description**: "data/ 디렉터리의 CSV 파일 분석. 주요 지표 추출. 결과를 research/analysis.md에 저장"
  - **activeForm**: "데이터 분석 중"
  - **owner**: `@data-processor`
  - **blocks**: [Task 3]

  #### Task 3: 종합 인사이트 도출
  - **subject**: "리서치 결과 종합 및 인사이트 도출"
  - **description**: "research/trends.md + research/analysis.md를 종합. 핵심 인사이트 5개 도출"
  - **blockedBy**: [Task 1, Task 2]  ← 의존성 명시
  - **owner**: `@writer`
```

### TaskUpdate — state and dependency management

**State-transition rules:**

```
pending → in_progress → completed
                     → (blocked → pending)  ← blockedBy 해소 시 자동 전환
```

**Team Lead's Task-coordination pattern:**

```markdown
## Orchestrator 역할
1. TaskCreate로 모든 Task 생성 + 의존성(blocks/blockedBy) 설정
2. TaskUpdate로 owner 할당 → 팀원에게 SendMessage로 시작 통보
3. 팀원이 완료 시:
   a. TaskUpdate(status: completed) 호출
   b. Team Lead에게 SendMessage로 완료 통보
   c. Team Lead가 SOT(state.yaml) 갱신
   d. blockedBy가 해소된 Task의 owner에게 시작 통보
4. 모든 Task 완료 시 → 다음 워크플로우 단계로
```

### TaskList — progress monitoring

```markdown
## Orchestrator 점검 패턴
- 주기적으로 TaskList 호출하여 전체 진행 상황 파악
- blocked Task가 있으면 차단 원인 분석
- 완료된 Task의 산출물 품질 검증 후 SOT 갱신
```

---

## Context Memory Integration Patterns

Patterns for leveraging the Context Preservation System during workflow execution.

### Per-step Context Strategy

```markdown
## workflow.md 내 컨텍스트 명시

### Phase 1: Research (컨텍스트 축적 단계)
- **Context Strategy**: 최대 보존 모드
- 모든 리서치 결과와 의사결정 근거를 스냅샷에 포함
- Stop Hook이 매 응답 후 증분 스냅샷 자동 생성

### Phase 2: Planning (컨텍스트 활용 단계)
- **Context Strategy**: 선별적 참조 모드
- Phase 1의 스냅샷을 참조하되, 계획 수립에 필요한 부분만 Read
- SOT에 계획 상태 기록

### Phase 3: Implementation (컨텍스트 분산 단계)
- **Context Strategy**: 에이전트별 최소 컨텍스트
- 각 에이전트는 자신의 Task description + 필요 입력 파일만 참조
- Team Lead만 전체 맥락 유지 (SOT + 스냅샷)
```

### Agent Team / RLM Compatibility Pattern

> Teammates in an Agent Team run in independent sessions and may not be captured by the main session's snapshot. A two-tier RLM pattern resolves this.

```markdown
## 2계층 RLM (Recursive Language Model) 패턴

### 계층 1 (기존): 메인 세션 자동 보존
- Stop hook → latest.md 스냅샷 (자동)
- SessionEnd/PreCompact → 전체 스냅샷 + Knowledge Archive (자동)
- 이 계층은 Team Lead(=Orchestrator)의 세션만 캡처

### 계층 2 (신규): Team Lead의 능동적 팀 맥락 보존
- 각 Teammate 완료 시 → SOT active_team.completed_summaries에 작업 요약 기록
- Team 종료 시 → SOT completed_teams에 팀 이력 보존
- 이 계층은 Team Lead가 SOT 쓰기로 수행 (절대 기준 2 준수)

### 세션 복원 시 흐름:
1. SessionStart hook → latest.md 포인터 출력
2. Claude가 latest.md 읽기 → 메인 세션 맥락 복원
3. latest.md 스냅샷에 Team State 섹션 존재 → 팀 작업 상태 파악
4. SOT active_team 읽기 → 팀 진행 상태 + 각 Teammate 작업 요약 확인
5. **보존적 재개 프로토콜** (아래 상세)

### 보존적 재개 프로토콜 (Preserving Resumption):
> 세션 크래시·/clear·compact 후 팀 작업을 재개할 때, 기존 RLM Layer 2 데이터를 보존하며 재개한다.

**Step 5a — SOT 상태 판별:**
- SOT `active_team`이 존재하는가? → 팀이 진행 중이었음
- `active_team.status`가 `"partial"`인가? → 중단된 팀 작업 재개 필요
- `active_team`이 없거나 `status: "all_completed"`면 → 팀 재개 불필요, 다음 워크플로우 단계로

**Step 5b — 완료 작업 파일 검증 (Anti-Duplicate Guard):**
- `tasks_pending` 목록의 각 Task에 대해:
  - 워크플로우 정의(workflow.md)에서 해당 Task의 expected output 경로 확인
  - 해당 output 파일이 디스크에 이미 존재하는가?
  - 파일이 존재하고 100 bytes 이상인가? (Anti-Skip Guard 기준 동일)
  - **존재하면**: 해당 Task를 `tasks_completed`로 이동, `completed_summaries`에 `"(restored from disk)"` 기록
  - **존재하지 않으면**: 진짜 미완료 Task → 새 Teammate 생성 대상

**Step 5c — 팀 재생성 (Merge, Not Overwrite):**
- `TeamCreate` 호출 시 **기존 SOT의 `completed_summaries`를 반드시 보존**
- 구체적 절차:
  1. SOT에서 기존 `active_team` 전체를 변수에 저장
  2. 새 팀 생성 (TaskCreate로 미완료 Task만 등록)
  3. SOT `active_team` 갱신 시 기존 `completed_summaries`를 merge
  4. 기존 `tasks_completed` 목록도 유지 (Step 5b 결과 반영)
- **절대 금지**: `active_team`을 빈 객체로 초기화하여 `completed_summaries` 유실

**Step 5d — Teammate 생성 및 재개:**
- Step 5b에서 진짜 미완료로 확인된 Task에만 새 Teammate 생성
- 각 Teammate의 Task description에 "이전 세션에서 중단된 작업 재개" 맥락 포함
- 이전에 부분 완료된 산출물이 있으면 해당 경로를 입력으로 전달
```

**Core idea**: although a teammate's independent session is not directly included in an RLM snapshot, the SOT's `completed_summaries` acts as an "external memory object" that persists the team context. This aligns with RLM's "external memory → pointer-based restoration" principle.

### Long-running Workflows: Session Recovery

```markdown
## 세션 복구 패턴 (워크플로우가 여러 세션에 걸칠 때)

### 복구 흐름:
1. SessionStart Hook이 latest.md 포인터 출력
2. Claude가 Read tool로 스냅샷 로드
3. SOT(state.yaml)에서 current_step 확인
4. 해당 단계의 산출물 파일 존재 여부 검증
5. 중단된 지점부터 워크플로우 재개

### 워크플로우 설계 시 고려사항:
- 각 단계의 산출물은 **반드시 파일로 저장** (메모리 내 데이터 금지)
- SOT에 단계별 산출물 경로 기록 (outputs 필드)
- 세션 복구 시 SOT만 읽으면 전체 상태 파악 가능하도록 설계
```

---

## Advanced Orchestrator Patterns

### Retry-with-Feedback Pattern

```markdown
### 3. 콘텐츠 작성 (재시도 포함)
- **Agent**: `@writer`
- **Task**: 리서치 기반 콘텐츠 작성
- **Quality Gate**: TaskCompleted Hook (agent 타입)
- **On Failure**:
  - 시도 1: Hook 피드백을 에이전트에 전달 → 자동 재작업
  - 시도 2: 추가 컨텍스트 제공 후 재시도
  - 시도 3: (human) 수동 개입 요청
- **Max Attempts**: 3
- **SOT Update**: 각 시도의 결과를 state.yaml에 기록
```

### Escalation Pattern

```markdown
### Orchestrator 에스컬레이션 규칙:
1. **자동 해결**: Hook 피드백 기반 재시도 (시도 1-2)
2. **Team Lead 개입**: 에이전트 교체 또는 Task 분할 (시도 3)
3. **Human 에스컬레이션**: AskUserQuestion으로 사용자 판단 요청 (시도 4+)

### 에스컬레이션 시 SOT 기록:
```yaml
workflow:
  current_step: 3
  status: "escalated"
  escalation:
    reason: "3회 품질 검증 실패"
    failed_attempts: 3
    last_feedback: "출처 검증 미흡"
```
```

### Conditional Routing Pattern

```markdown
### 4. 조건부 처리
- **Input**: Step 3의 산출물
- **Condition**: 산출물의 길이/복잡도에 따라 분기
  - **Path A** (간단한 경우): `@quick-editor`로 직접 편집
  - **Path B** (복잡한 경우): Agent Team으로 병렬 처리
- **Condition Evaluator**:
  - Hook (command 타입): 파일 크기/구조 검사 (결정론적)
  - 또는 Hook (prompt 타입): haiku로 복잡도 판단 (의미적)
- **SOT Update**: 선택된 경로를 state.yaml에 기록
```

---

## Error Handling

```yaml
error_handling:
  on_agent_failure:
    action: retry_with_feedback
    max_attempts: 3
    escalation: human  # 3회 초과 시 사용자에게 에스컬레이션

  on_tool_failure:
    action: notify_and_pause
    message: "도구 실행 실패. 수동 개입 필요."
    sot_update: true  # SOT에 에러 상태 기록

  on_validation_failure:
    action: retry_or_rollback
    retry_with_feedback: true  # Hook 피드백을 에이전트에 전달
    rollback_after: 3  # 3회 실패 후 이전 단계로 롤백

  on_hook_failure:
    action: log_and_continue
    message: "Hook 실행 실패. 워크플로우는 계속 진행."

  on_context_overflow:
    action: save_and_recover
    description: "컨텍스트 초과 시 자동 저장 후 세션 복구 패턴 적용"

  # Agent Team 에러 처리 (Gap 6 보완)
  on_teammate_failure:
    action: escalating_retry
    protocol:
      attempt_1: "SendMessage로 피드백 전달 → 같은 Teammate 재작업"
      attempt_2: "Teammate shutdown → 새 Teammate 생성 (동일 또는 상위 모델)"
      attempt_3: "Human 에스컬레이션 (AskUserQuestion)"
    sot_update:
      - "active_team.errors에 실패 정보 기록"
      - "retry_count, last_feedback 포함"
    partial_output: "실패한 Teammate의 부분 산출물은 보존 (다음 시도에서 참조 가능)"
```

### Agent Team Error-Handling Flow

```
Teammate 실패 감지
  ├── 방법 1: TaskCompleted hook exit code 2 (품질 미달)
  ├── 방법 2: SendMessage로 에러 보고
  └── 방법 3: Teammate idle 전환 (작업 미완료 상태)
      ↓
Team Lead 대응 프로토콜:
  1. SOT active_team.errors에 실패 정보 즉시 기록
  2. 시도 1: 같은 Teammate에게 SendMessage로 피드백 + 재작업 지시
     → 성공 시: SOT active_team.tasks_completed에 추가
     → 실패 시: 시도 2로
  3. 시도 2: 실패 Teammate shutdown → 새 Teammate 생성
     → 상위 모델로 교체 고려 (haiku→sonnet, sonnet→opus)
     → 부분 산출물을 새 Teammate에게 전달 (작업 재개, 처음부터 재시작 아님)
  4. 시도 3: Human 에스컬레이션 (AskUserQuestion)
     → SOT status를 "escalated"로 변경
```

---

## Pre/Post-processing Patterns

A pattern that cleans data at the code level before sending it to the AI, raising analytical accuracy and result quality.

### Notation in a workflow step

```markdown
### 2. 컨텐츠 분석
- **Pre-processing**: `scripts/extract_body.py` — HTML에서 본문만 추출, 광고/네비게이션 제거
- **Agent**: `@insight-extractor`
- **Task**: 추출된 본문에서 핵심 인사이트 도출
- **Output**: `insights-list.md`
- **Post-processing**: `scripts/dedup_insights.py` — 중복 인사이트 제거, 유사도 0.9 이상 병합
```

### Pre-processing-script design criterion

| Criterion | Code-level processing | AI-agent processing |
|------|----------------|----------------|
| Data filtering (date, keyword) | O | X |
| Deduplication (hash, similarity) | O | X |
| Format conversion (HTML→text) | O | X |
| Relationship computation (graphs, statistics) | O | X |
| Semantic analysis, judgment, summarization | X | O |
| Creative generation, writing | X | O |

### Hook-driven Auto Pre-processing

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Task",
        "hooks": [{
          "type": "command",
          "command": "python3 \"$CLAUDE_PROJECT_DIR\"/scripts/preprocess_input.py",
          "statusMessage": "데이터 전처리 중..."
        }]
      }
    ]
  }
}
```

---

## Component Comparison Summary

| Aspect | Sub-agent | Agent Team | Hook | Setup Hook | Slash Command | AskUserQuestion | Task System | Skill (inline) | Skill (forked) | MCP Server |
|------|-----------|------------|------|------------|---------------|-----------------|-------------|----------------|----------------|------------|
| **Role** | Delegate to specialist | Parallel collaboration | Automated verification | Infrastructure validation | User intervention point | Dynamic question | Work tracking | Knowledge injection | Independent analysis/transformation | External integration |
| **Session** | Single (delegated) | Multiple (independent) | N/A | Pre-session | N/A | N/A | N/A | N/A | Single (isolated) | N/A |
| **Context** | Separated from parent | Fully independent | None | None (pre-session) | None | Current session | Team-shared | Injected into session | Separated from parent | Injected into session |
| **SOT relation** | Updated by Orchestrator | Updated only by Team Lead | Read-only | No access | Reflects user input | Reflects user input | Separate from SOT | Unrelated | Indirect (pre-processing inject) | Unrelated |
| **Quality contribution** | Specialist focus | Multi-perspective parallel | Deterministic verification | Silent-failure prevention | Human judgment | Structured collection | Dependency management | Verified patterns | Isolated analysis | External data |
| **Definition location** | .claude/agents/*.md | Task tool | settings.json | settings.json (Setup) | .claude/commands/*.md | Inside the workflow | Task tool | .claude/skills/ | .claude/skills/ | .mcp.json |

---

## Absolute-Principle Compliance Guide

When implementing a workflow, **all Absolute Principles apply**.

### Absolute Principle 1 (Quality): component-selection criterion
- Decide Sub-agent vs. Agent Team **purely on quality**
- Choose to raise quality, not to shorten the step count
- Allow repeated verification steps if they improve the result

### Absolute Principle 2 (SOT): state-management principles
- All rules in §State Management apply
- The Task List is a work-assignment tool, not the SOT

### Absolute Principle 3 (CCP): Code Change Protocol

When implementing a workflow, **changing Hook configuration, modifying agent prompts, or modifying MCP configuration** all qualify as code changes.

| Change target | CCP application | Items to analyze |
|----------|---------|----------|
| Add/edit Hook JSON | All 3 steps | Conflicts with existing hooks, exit-code impact, interaction with other events |
| Edit an agent `.md` | All 3 steps | Ripple effects of `tools` changes, quality impact of `model` changes, call relations |
| MCP configuration change | All 3 steps | Environment-variable dependencies, agent access permissions, security impact |
| Slash Command edit | Step 1 only (minor) | Verify the user-interaction path |
| SOT-schema change | All 3 steps + user approval | All agents' SOT-read code, hook-verification logic, rollback impact |

> **Reference**: detailed Absolute Principle 3 protocol is defined in `AGENTS.md §2 절대 기준 3`.
> Every step of the CCP is performed having internalized the **Coding Anchor Points (CAP-1~4)** — think before coding, prefer simplicity, goal-directed execution, surgical change.

---

## pACS Execution Pattern (predicted Agent Confidence Score)

A pattern in which the agent structurally self-rates the confidence of its own output during workflow execution.

> **See**: `AGENTS.md §5.4 pACS — predicted Agent Confidence Score`

### Per-step pACS Execution Flow

```
┌─ Step N 실행 ──────────────────────────────────────────┐
│  @specialist-agent (작업 수행)                          │
│  → output: analysis/report.md                          │
│                                                        │
│  ── L0: Anti-Skip Guard ──                             │
│  파일 존재 + ≥ 100 bytes ✓                             │
│                                                        │
│  ── L1: Verification Gate ──                           │
│  Verification 기준 대비 자기 검증 → PASS               │
│  → verification-logs/step-N-verify.md                  │
│                                                        │
│  ── L1.5: pACS Self-Rating ──                          │
│  Pre-mortem Protocol:                                  │
│    Q1: 가장 불확실한 부분?                              │
│    Q2: 빠뜨렸을 가능성?                                │
│    Q3: 가장 약한 논증 연결?                             │
│  → F: 72, C: 85, L: 78                                │
│  → pACS = min(72, 85, 78) = 72 → GREEN               │
│  → pacs-logs/step-N-pacs.md                           │
│  → SOT pacs 필드 갱신                                  │
│                                                        │
│  [L2: Calibration — 선택적]                             │
│  @verifier가 교차 검증 (고위험 단계만)                   │
├─ Step N+1로 진행 ─────────────────────────────────────┤
│  SOT: current_step += 1                                │
└────────────────────────────────────────────────────────┘
```

### Per-band Action Triggers for pACS

```
pACS ≥ 70 (GREEN):
  → 자동 진행
  → SOT pacs.history.step-N 기록

pACS 50-69 (YELLOW):
  → 진행하되 약점 차원 플래그
  → Decision Log에 weak_dimension 기록
  → SOT pacs.pre_mortem_flag 기록

pACS < 50 (RED):
  → 약점 차원 식별
  → 해당 부분만 재작업 (전체 재작업 아님)
  → 재채점 (최대 10회)
  → 10회 후에도 RED → 사용자 에스컬레이션
```

### Translation pACS Pattern

```
@translator 번역 완료 후:
  Pre-mortem (번역 특화):
    Q1: 의미 왜곡 위험이 가장 높은 부분?
    Q2: 누락 가능성이 있는 섹션?
    Q3: 번역체가 남아있는 문장?
  → Ft: 85, Ct: 90, Nt: 72
  → Translation pACS = min(85, 90, 72) = 72 → GREEN
  → pacs-logs/step-N-translation-pacs.md
```

### SOT `pacs` Field Schema

```yaml
workflow:
  pacs:
    current_step_score: 72
    dimensions: {F: 72, C: 85, L: 78}
    weak_dimension: "F"
    pre_mortem_flag: "데이터 출처 2건 미확인"
    history:
      step-1: {score: 85, weak: "C"}
      step-2: {score: 72, weak: "F"}
```

- An SOT without a `pacs` field still works (backward compatible)
- The hook's `capture_sot()` automatically includes it in the snapshot
- `validate_step_output()` ignores the `pacs` field (preserving existing behavior)

---

## Bilingual Execution Pattern (English-First + Korean Translation)

A pattern in which all agents work in English during workflow execution, and after each step the `@translator` sub-agent produces the Korean translation.

> **Rationale**: AI performs at its highest in English. English-first execution is a direct implementation of Absolute Principle 1 (quality).
> **See**: `AGENTS.md §5.2 English-First 실행 및 번역 프로토콜`

### Translation Sub-agent Definition

```markdown
# .claude/agents/translator.md
---
name: translator
description: English-to-Korean translation specialist with glossary-based terminology consistency
model: opus
tools: Read, Write, Glob, Grep
maxTurns: 20
---
```

**Model-selection rationale**: translation requires deep source-text understanding, cultural adaptation, and terminology consistency — a high-difficulty task. By the §Model Selection Protocol it qualifies as a "core task — directly affects final quality", so the top tier (`opus`) is selected.

**Sub-agent vs. team rationale**: of the 5 factors in §Quality-judgment matrix, three favor a specialist agent — "context depth" (glossary accumulation), "output coherence" (uniform style), "hand-off information loss" (preservation of source nuance) — so a sub-agent is preferred over an agent team.

### Glossary-Management Pattern (RLM external persistent state)

```yaml
# translations/glossary.yaml — 번역 에이전트의 지속적 외부 메모리
terms:
  "Single Source of Truth": "단일 소스 오브 트루스(Single Source of Truth)"
  "Anti-Skip Guard": "Anti-Skip Guard"  # 영어 유지
  "Recursive Language Model": "재귀적 언어 모델(Recursive Language Model)"
  "sub-agent": "서브에이전트"
```

**Architectural alignment**:
- The glossary is the translation agent's **local working file** (not the SOT)
- It belongs to the Local Memory layer of the hierarchical-memory structure: `per-agent working context`
- The Orchestrator does not manage it — the translation agent reads/writes it itself
- No concurrent-write risk — translation is executed sequentially

### SOT Recording Pattern

```yaml
# state.yaml — outputs에 영어 원본 + 한국어 번역 기록
workflow:
  outputs:
    step-1: "research/raw-contents.md"          # 영어 원본
    step-1-ko: "research/raw-contents.ko.md"    # 한국어 번역
    step-2: "data/processed.json"               # 번역 불필요 → -ko 없음
    step-3: "analysis/report.md"
    step-3-ko: "analysis/report.ko.md"
```

**Anti-Skip Guard compatibility**: the `step-N-ko` key is automatically skipped by the `.isdigit()` guard in `restore_context.py`'s sort lambda. `validate_step_output()` only verifies the English original via `f"step-{step_number}"`. No hook-code change required.

### Per-step Execution Flow

```
┌─ Step N 실행 (영어) ──────────────────────────────┐
│  @specialist-agent (English prompt)               │
│  → output: research/raw-contents.md               │
│  → SOT: outputs.step-N = "research/raw-..."       │
│  → Anti-Skip Guard: 파일 존재 + ≥100 bytes ✓     │
├─ 번역 (Translation: @translator인 단계만) ─────────┤
│  @translator (opus)                               │
│  ① Read translations/glossary.yaml                │
│  ② Read research/raw-contents.md (English)        │
│  ③ Translate — 확립된 용어 사용, 축약 금지         │
│  ④ Self-review — 원문 대조, 완전성 확인            │
│  ⑤ Write translations/glossary.yaml (용어 갱신)    │
│  ⑥ Write research/raw-contents.ko.md (Korean)     │
│  → SOT: outputs.step-N-ko = "research/...ko.md"  │
│  → 번역 검증: 파일 존재 + 비어있지 않음 ✓         │
├─ Step N+1로 진행 ──────────────────────────────────┤
│  SOT: current_step += 1                           │
└───────────────────────────────────────────────────┘
```

### Translation in `(team)` Steps

```
Team Lead ──────────────────────────────────────────
  ├→ @teammate-a → output-a.md (영어, 작업 파일)
  ├→ @teammate-b → output-b.md (영어, 작업 파일)
  └→ Team Lead:
       1. 병합 → merged-output.md (공식 산출물)
       2. SOT outputs.step-N = "merged-output.md"
       3. Anti-Skip Guard ✓
       4. @translator → merged-output.ko.md
       5. SOT outputs.step-N-ko = "merged-output.ko.md"
       6. current_step += 1
```

> Per-teammate intermediate artifacts are not recorded in the SOT and are therefore not translated.

### Independent Translation-Verification Pattern (optional)

Apply selectively to steps where quality is especially important (e.g., final deliverables):

```
@translator → output.ko.md
  → @translation-verifier (별도 서브에이전트, model: opus)
    ① Read 영어 원본 + 한국어 번역 동시
    ② 정확성, 완전성, 용어 일관성, 자연스러움 검증
    ③ Pass/Fail + 피드백
  → Fail: @translator에게 피드백 + 재번역 요청
  → Pass: SOT 기록 후 진행
```

Apply this pattern by declaring `Verification: @translation-verifier` on the relevant step in the workflow design.

---

## DNA Inheritance Pattern

A pattern in which every generated workflow structurally embeds the parent's (AgenticWorkflow) genome.

> **Principle**: "Inheritance is not a choice but a structure." A child workflow does not reference the parent's DNA — it embeds it.

### Mandatory Inclusion Items

| Workflow component | Form of DNA embedding | Verification method |
|-------------------|-------------|----------|
| `workflow.md` | Includes a `## Inherited DNA (Parent Genome)` section | Section-existence check |
| `state.yaml` | Includes `parent_genome` metadata | Field-existence check |
| Sub-agent definitions | The parent's quality criteria are reflected in the agent prompt | Quality principles included in Absolute Rules |
| Hook design | The P1 hallucination-blocking pattern is also applied to the child's hooks | Existence of an exit-code-2 blocking pattern |

### Gene Expression

Expression intensity differs by domain, but the genome itself is identical:

```
리서치 자동화  → P1(데이터 정제) 강발현, P2(전문가 위임) 강발현
SW 개발       → CCP(코드 변경 프로토콜) 강발현, Safety Hook 강발현
콘텐츠 생성   → P2(전문가 위임) 강발현, Adversarial Review 강발현
데이터 분석   → P1(데이터 정제) 강발현, SOT(상태 관리) 강발현
```

> **See**: `soul.md §0` — definition of the 12 genome components, `AGENTS.md §1` — rationale and inheritance mechanism.
