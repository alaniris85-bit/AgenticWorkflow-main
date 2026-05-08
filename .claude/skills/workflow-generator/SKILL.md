---
name: workflow-generator
description: Claude Code용 워크플로우(workflow.md) 자동 생성 스킬. 사용자가 "워크플로우 만들어줘", "workflow 생성", "자동화 파이프라인 설계", "작업 흐름 정의" 등을 요청할 때 사용. Conducts a dialogue to capture user intent and produces a workflow.md structured as Research → Planning → Implementation. Includes implementation design using Claude Code sub-agents, agent teams (swarm), hooks, skills, slash commands, and MCP servers.
---

# Workflow Generator

A skill that designs and generates workflow definition files (`workflow.md`) for Claude Code.

> **Language policy**: Internal instructions, principles, mappings, and procedures in this SKILL.md are in **English** (for token efficiency, accuracy, and interpretive consistency in LLM processing). User-facing prompt strings (questions posed back to the user during dialogue) are kept in **Korean** because the user dialogue itself is conducted in Korean. See CLAUDE.md "언어 및 스타일 규칙" for the governing hierarchy.

## Use Case Detection

**First, identify the user's situation:**

| Condition | Case | Procedure |
|---|---|---|
| PDF / explanatory document attached | Case 2 | Document analysis first → confirmation dialogue |
| Idea only mentioned | Case 1 | Conversational questioning to gather requirements |

---

## Case 1: Idea Only

When the user has only a vague idea.

### Step 1: Capture the Purpose

Ask the following questions (kept in Korean — user-facing) to derive the workflow's purpose:

1. "어떤 결과물(output)을 만들고 싶으신가요?"
2. "이 워크플로우가 해결해야 할 문제는 무엇인가요?"
3. "주요 입력(input) 소스는 무엇인가요?"

### Step 2: Define the Stages

Ask concrete questions per phase (Korean — user-facing):

1. "Research 단계에서 어떤 정보를 수집해야 하나요?"
2. "Planning 단계에서 어떤 검토/승인이 필요한가요?"
3. "최종 산출물의 형태와 품질 기준은 무엇인가요?"

### Step 3: Identify Human-in-the-Loop Points

Ask (Korean — user-facing):

1. "어느 단계에서 사람의 검토/승인이 필요한가요?"
2. "자동화해도 되는 단계와 반드시 확인이 필요한 단계를 구분해주세요."

### Step 4: Implementation Design → Generation

Once requirements are captured, generate `workflow.md`.

---

## Case 2: Document Provided

When the user has attached a concrete explanatory document (PDF, etc.).

### Step 1: In-depth Document Analysis

**Read the document carefully first and extract the following:**

```
1. Core purpose: the ultimate goal the workflow must achieve
2. Major stages: processes/steps mentioned in the document
3. I/O definitions: input/output of each stage
4. Technical requirements: tools, APIs, data sources required
5. Constraints: quality standards, time limits, dependencies
6. Human-in-the-Loop: points where human intervention is needed
```

### Step 2: Share Analysis Results

After analysis, summarize what was understood and present it to the user (rendered output is user-facing — Korean):

```markdown
## 문서 분석 결과

**워크플로우 목적**: [추출한 목적]

**파악된 주요 단계**:
1. [단계1]: [설명]
2. [단계2]: [설명]
...

**식별된 휴먼-인-더-루프 지점**:
- [지점1]: [이유]

**기술적 구현 방향**:
- Sub-agents: [에이전트 목록 — 단일 세션 내 위임]
- Agent Team: [팀 구성 — 독립 세션 간 병렬 협업이 필요한 경우]
- Hooks: [자동화 트리거 — 품질 게이트, 포맷팅, 검증]
- 필요 도구: [도구/MCP 목록]

**확인이 필요한 사항**:
1. [질문1]
2. [질문2]
```

### Step 3: Confirmation Dialogue

Based on the analysis, ask short confirmation questions (Korean — user-facing):

- "제가 파악한 내용이 맞나요?"
- "추가하거나 수정할 부분이 있으신가요?"
- "[불명확한 부분]에 대해 좀 더 설명해주시겠어요?"

### Step 4: Generation

Once confirmed, generate `workflow.md`.

---

## Absolute Principles

### Absolute Principle 1: Quality of the Final Deliverable

> **Speed and token cost are completely ignored.**
> The sole criterion for every design decision is the **quality and the highest qualitative standard of the final deliverable**.
> Choose the path that increases stages to raise quality, rather than reducing stages for speed.
> Even if added quality stages increase SOT state complexity, accept that cost (Absolute Principle 1 > Absolute Principle 2).

### Absolute Principle 2: Single-File SOT + Hierarchical Memory

> **Under a single-file SOT (Single Source of Truth) + hierarchical memory design, dozens of agents can operate concurrently without data inconsistency.**

Design implications:
- **State management**: All shared workflow state is centralized in a **single file** (e.g., `state.json`). Do not distribute state across multiple files.
- **Memory hierarchy**: Cleanly separate per-agent local memory (work context) from global memory (shared state).
- **Write authority**: Write access to the SOT file is held only by the Orchestrator (or a single designated agent). Other agents access read-only or hand results back to the Orchestrator for merging.
- **Conflict prevention**: Do not design structures where parallel agents (Agent Team / Swarm) modify the same data concurrently.

```
Bad:  Agent A → directly modifies state.json
      Agent B → directly modifies state.json   → data conflict / inconsistency
Good: Agent A → reports result to Orchestrator
      Agent B → reports result to Orchestrator
      Orchestrator → merges into state.json    → single write point, no inconsistency
```

### Absolute Principle 3: Code Change Protocol (CCP)

> **When writing or modifying code in workflow implementation (Phase 2), perform Intent → Impact-scope → Change-design (3 steps) without exception.**

Workflow components (sub-agents, hooks, SOT, slash commands, MCP servers) are interdependent. A change in one component can ripple to others, so impact scope must be analyzed before code changes.

- **Step 1 — Intent**: Identify the precise purpose and constraints of the change.
- **Step 2 — Impact scope**: Inspect directly dependent modules, call relations, SOT files, configuration/environment, test code, and documentation.
- **Step 3 — Change design**: Design the change order, build a modification plan covering every affected file, then execute.

> Proportionality rule: Phase 1 (workflow design) doc edits are classified as minor changes (Step 1 only). Phase 2 (implementation) code changes are classified as standard/large changes (full 3-step protocol).

### Priority Among Absolute Principles

> **Absolute Principle 1 (Quality) is supreme. Absolute Principles 2 (SOT) and 3 (CCP) are coequal means in service of guaranteeing quality.**
> A design that degrades final-deliverable quality in order to preserve SOT structure is not allowed.
> A design that degrades final-deliverable quality in order to comply with CCP is not allowed.

All Absolute Principles take precedence over the Design Principles below. When Design Principles conflict, Absolute Principles always win. When Absolute Principles conflict, the order is **Principle 1 > (Principle 2, Principle 3)**.

---

## Genome Inheritance Protocol

> **When generating a child, the entire parent genome is inherited structurally. Generating a child without inheritance is forbidden.**

AgenticWorkflow is a parent organism that generates child workflows. The `workflow-generator` skill is the production line, and every child born from this line embeds the entire parent genome as an `Inherited DNA` section.

### Inheritance Mechanism

| Parent Genome (DNA) | Embedded form in the child |
|---|---|
| 3 Absolute Principles | `Inherited DNA` section — contextualized per domain |
| SOT pattern | Configuration's `state.yaml` + single write point |
| 3-stage structure | Research → Planning → Implementation workflow structure |
| 4-layer verification | `Verification` + `pACS` fields |
| P1 containment | Hook-based deterministic verification |
| Safety hooks | PreToolUse blocking patterns |
| Adversarial Review | `Review:` field — `@reviewer` / `@fact-checker` |
| Decision Log | `autopilot-logs/` pattern |
| Context Preservation | Cross-session memory preservation pattern |

### Expression vs Inheritance

Just as cells with the same genome perform different functions, child systems **express** the same DNA differently per domain. For example, in a research-automation system the Research-stage genes express strongly; in a software-development automation system the CCP genes express strongly. The purpose differs but the genome is identical.

### Mandatory at Generation Time

1. Every `workflow.md` must include an `Inherited DNA (Parent Genome)` section (see template).
2. Every `state.yaml` must include `parent_genome` metadata (see SOT template).
3. The child's agent definitions must reflect the parent's quality bar (Absolute Principle 1).
4. **Generation is not complete until `validate_workflow.py` returns PASS on all W1–W8 checks.** If any of W1–W8 fails, correct the generated `workflow.md` and re-run validation; do not deliver the workflow to the user until W1–W8 all pass. This is the deterministic gate that prevents a child from being born with a corrupted genome (Absolute Principle 1 + soul.md §0).

Detail: `soul.md §0`, `AGENTS.md §1 (Reason for Existence)`.

---

## Design Principles (Mandatory)

Principles to apply when designing workflows. All Design Principles are subordinate to **all Absolute Principles (1. Quality, 2. Single-File SOT, 3. CCP)**.

### P1. Data Refinement for Accuracy

Passing large raw data to an AI introduces noise and **degrades accuracy**. Refine the data so the agent can focus on the essence.

- Specify **pre-processing** at each stage: clean noise with Python (or similar) before handing to the AI → **higher analysis accuracy**.
- Specify **post-processing** at each stage: refine outputs before passing to the next stage → **higher next-stage quality**.
- Pre-compute relational structure at the code level when possible → **the AI focuses on judgment and analysis**.

```
Bad:  "Pass all collected web HTML to the agent" → noise degrades analysis quality
Good: "Use a Python script to extract main text → pass only the core text to the agent" → higher analysis accuracy
```

### P2. Expertise-based Delegation

Delegate each task to the **specialist agent** best able to perform it, maximizing quality. The Orchestrator coordinates overall quality; specialist agents go deep within their domains.

```
Orchestrator (quality coordination + overall flow)
  ├→ Sub-agent A: domain-expert research (optimized per domain)
  ├→ Sub-agent B: deep analysis (focused solely on analysis)
  └→ Skill C: validated patterns (quality-guaranteed reusable logic)
```

### P3. Image / Resource Accuracy

For stages that need image or other resources, specify **exact download paths**. Every placeholder must be extracted; none may be left missing.

### P4. Question Design Rules

When asking the user:
- At most 4 questions.
- Provide ~3 options per question (sub-agent / skill / recommendation, etc.).
- If nothing is ambiguous, proceed without asking.

---

## Workflow Basic Structure

Every workflow comprises 3 phases:

1. **Research**: Information gathering and analysis.
2. **Planning**: Plan formation and structuring.
3. **Implementation**: Actual execution and deliverable production.

**Each stage must include:**
- Task to perform
- Responsible agent (`@agent`)
- **Pre-processing** — noise removal for accuracy (P1)
- **Output** (deliverable)
- **Adversarial Review** — `@reviewer`, `@fact-checker`, or `none` (AGENTS.md §5.5)
- **Translation** — `@translator` or `none` (text artifacts only)
- **Post-processing** — refinement to guarantee next-stage quality (P1)

## Claude Code Component Mapping

| Workflow element | Claude Code implementation | Selection criterion |
|---|---|---|
| Single-task delegation | Sub-agent (`.claude/agents/*.md`) | Deep focus in a specialist domain → maximize quality |
| Large-scale parallel collaboration | Agent Team / Swarm (`TeamCreate`) | Independent work running concurrently across sessions |
| Human-in-the-loop step | Slash command (`.claude/commands/`) | Review / approval / selection — user interaction |
| Automated check / trigger | Hook (`settings.json`) | Formatting, quality gate, security checks |
| Reusable logic | Skill (`.claude/skills/`) | Domain knowledge, repeated patterns |
| External integration | MCP Server | API, DB, external service integration |

### Sub-agent vs Agent Team — Selection Criterion

> **The sole criterion is "which structure maximizes the quality of the final deliverable."**
> Do not pick Agent Team because parallelism is faster.
> Do not pick Sub-agent because it uses fewer tokens.

| Situation | Choice | Quality rationale |
|---|---|---|
| One specialist must maintain deep context for highest quality | **Sub-agent** | Single context maintains consistent depth |
| Distinct specialist domains each need their own peak quality | **Agent Team** | Each specialist focuses 100% in an independent context |
| Multi-perspective analysis / cross-verification raises quality | **Agent Team** | Independent perspectives combine into richer output than a single agent |
| Accuracy of cross-stage context handoff is the quality core | **Sub-agent (sequential calls)** | Stage-by-stage outputs are precisely passed to the next stage |

> **Mandatory companion to Absolute Principle 2**: Whenever Agent Team is chosen, the SOT design must be defined together — SOT file location, the Team Lead's single write authority, and rules for member-produced artifact files. Agent Team without an SOT design is in principle disallowed. Detail: `references/claude-code-patterns.md` (state-management section).
>
> **Absolute Principle 1 priority exception**: For fully independent parallel work (no shared state between agents, no referencing each other's outputs), the SOT design may be lightened — but only when it is explicitly documented that SOT design does not contribute to quality in this case. Document this judgment in the workflow design.

---

## Reference Documents

- `workflow.md` template: `references/workflow-template.md`
- Claude Code implementation patterns (Sub-agents, Teams, Hooks): `references/claude-code-patterns.md`
  - Anti-Skip Guard Protocol: §Anti-Skip Execution Protocol (artifact verification — 100-byte minimum size)
  - Autopilot Execution Checklist: §Autopilot + Agent Team integrated checklist
  - SOT state management: §SOT State Management Protocol
- Document analysis guide (Case 2): `references/document-analysis-guide.md`
- Context-injection patterns (sub-agent / team input handoff): `references/context-injection-patterns.md`
- SOT template (`state.yaml` bootstrap): `references/state.yaml.example`
- Autopilot Decision Log template: `references/autopilot-decision-template.md`

---

## Final Generation Procedure

1. Detect the case (document presence).
2. Case 1: gather requirements via dialogue / Case 2: analyze document → confirmation dialogue.
3. **Genome Inheritance**: include the `Inherited DNA (Parent Genome)` section in `workflow.md` (Genome Inheritance Protocol — see `references/workflow-template.md`). Set `parent_genome.version` to the workflow generation date (YYYY-MM-DD). When contextualizing CCP, include the Coding Anchor Points (CAP-1 through CAP-4).
4. Apply Design Principles P1–P4 and define tasks in the 3-stage structure.
   - Evaluate the need for a Domain Knowledge Structure (DKS): for workflows requiring domain-specific reasoning (medical, legal, competitive analysis), include a DKS construction step in the Research stage. Workflows that use a DKS must include `python3 .claude/hooks/scripts/validate_domain_knowledge.py --project-dir . --check-output --step N` in the Post-processing of the relevant steps. Detail: `AGENTS.md §5.3 DKS`.
5. Specify Pre-processing / Post-processing at every stage (P1).
6. Mark Human-in-the-Loop points.
7. **Define a `Verification` field for every stage** (AGENTS.md §5.3 — mandatory):
   - Place the `Verification` field **before** the `Task` field (so the agent sees it first).
   - **Mandatory for every agent-execution stage** — Research / Planning / Implementation alike (Research stages also need completeness verification, e.g., "all 5 competitors analyzed").
   - `(human)` stages are exempt — the human is the verifier.
   - Each criterion must be a **concrete sentence a third party can judge true/false**.
   - Combine these 5 criterion types:
     - **Structural completeness**: internal structure of the artifact → "all 5 sections present", "each item has ≥3 sub-items".
     - **Functional goal**: task-goal achievement → "pricing data from ≥3 competitors", "all API endpoints implemented".
     - **Data integrity**: data accuracy → "all URLs valid, no placeholders", "numerical data has source citation".
     - **Pipeline connection**: next-stage input compatibility → "contains the fields Step N requires", "output format matches Step N+1 input".
     - **Cross-stage traceability**: logical derivation from prior stages → "≥80% of analytical claims have a `[trace:step-N]` marker for source tracing".
   - **Tip**: When writing criteria, use a `(source: Step N)` annotation so the criterion itself explicitly references upstream stages — this automates upstream-impact analysis at diagnosis time. Example: "competitor analysis data reflects Step 2 research findings (source: Step 2)".
8. Set the **Review field** per stage (AGENTS.md §5.5 — optional):
   - Research / analysis artifacts (fact verification needed) → `@fact-checker`
   - Code / technical artifacts (logic / completeness needed) → `@reviewer`
   - High-risk stages (both) → `@reviewer + @fact-checker`
   - Low-risk or intermediate stages → `none` (only L1.5 applies)
   - **Execution order**: Review PASS → Translation (translation forbidden when Review = FAIL).
9. Set the **Translation field** per stage — text artifacts (`.md`, `.txt`) → `@translator`; code / data / configuration → `none`.
10. Add Claude Code implementation design (Sub-agents, Teams, Hooks, Commands, Skills, MCP).
    - **Choose a Context Injection pattern** for each agent stage:
      - Input < 50KB → Pattern A (Full Delegation — pass file paths)
      - Input 50–200KB + partial relevance → Pattern B (Filtered — refine via Pre-processing script before passing)
      - Input > 200KB or splitting required → Pattern C (Recursive Decomposition — chunked parallel processing)
      - Absolute Principle 1 priority: regardless of size, if filtering raises quality, choose Pattern B.
      - Detail: `references/context-injection-patterns.md`.
    - **Mandatory SOT design when using Agent Team** (Absolute Principle 2):
      - SOT file location (`.claude/state.yaml`), Team Lead's single write authority, member artifact rules.
      - `active_team` schema: name, status, tasks_completed/pending, completed_summaries.
      - Four SOT update points: immediately after TeamCreate → on each teammate completion → at full completion → immediately after TeamDelete.
      - Detail: `references/workflow-template.md §SOT schema for Agent Team`.
    - **Checkpoint Pattern**: estimate the expected turn count of each Task and select `standard` (≤ 10 turns) or `dense` (> 10 turns). Detail: `references/claude-code-patterns.md §DCP`.
11. **Apply the English-First execution principle** (AGENTS.md §5.2):
    - All agent Task descriptions and prompts are written in **English** (maximize AI performance — Absolute Principle 1).
    - User dialogue (workflow design) is in Korean; agent execution is in English.
    - The `@translator` sub-agent handles English → Korean translation (declared in the Translation field).
12. Generate the `workflow.md` file.
13. **DNA Inheritance Validation (MANDATORY — generation gate)**:
    - Run `python3 .claude/hooks/scripts/validate_workflow.py --workflow-path ./workflow.md` and confirm **all W1–W8 checks pass**.
    - **If any check fails**: do not deliver the workflow. Correct the offending sections (most often: missing `Inherited DNA (Parent Genome)` section, missing `parent_genome` metadata in `state.yaml`, or insufficient Absolute Principle contextualization) and re-validate. Repeat until W1–W8 all pass.
    - **Rationale**: W1–W8 is the deterministic guarantee that the child inherits the parent's full genome. A child generated without this gate may carry a corrupted genome — violating soul.md §0 (the project's reason for existence) and Absolute Principle 1 (final-deliverable quality).
14. **(Optional) Distill verification**: a quality-maximization audit of the generated workflow.
    - "Does this stage contribute to final quality?" — remove only stages irrelevant to quality.
    - "Would automating this stage stabilize quality?" — surface automation opportunities.
    - "Are there stages we should add to raise quality?" — add verification / reinforcement stages.
    - "Does each `Verification` criterion include a **pipeline-connection** clause?" — verify cross-stage data flow.
    - Reference: `prompt/distill-partner.md`.

---

## Autopilot Mode Support

Include an Autopilot Mode field in every generated `workflow.md`.

- Add `- **Autopilot**: [disabled|enabled]` to the Overview section (default: disabled).
- If the user requests "auto execute", "non-stop run", etc., set to `enabled`.
- The design of `(human)` stages is unchanged — Autopilot is an execution mode, not a design change.
- Optional: add an `Autopilot Default` field per `(human)` stage to specify default behavior under auto-approval.

## pACS Support

Include a pACS (self-confidence assessment) field in every generated `workflow.md`.

- Add `- **pACS**: [enabled|disabled]` to the Overview section (default: enabled, AGENTS.md §5.4).
- pACS operates independently of Autopilot — applies even in manual execution.
- `(human)` stages do not require pACS (the human is the evaluator — same principle as Verification).
- If the user explicitly requests "no pACS", set to `disabled`.
