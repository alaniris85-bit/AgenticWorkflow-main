# Document Analysis Guide

Analysis guide for when the user attaches a workflow explanatory document (PDF, etc.).

## Analysis Checklist

While reading the document, systematically extract the following items:

### 1. Core Purpose

```
- What is this workflow's ultimate goal?
- Which problem is it trying to solve?
- What is the success criterion?
```

### 2. Process Steps

```
- Steps explicitly mentioned in the document
- Order and dependencies among steps
- Each step's purpose and deliverable
```

**Step-extraction patterns:**
- Numbered lists (1, 2, 3, …)
- Sequence keywords ("먼저", "다음으로", "그 후")
- Section headings
- Flowcharts / diagrams

### 3. I/O Definitions

```
- Input of the entire workflow: what is the trigger?
- Output of the entire workflow: what is the final deliverable?
- Per-step input/output: intermediate deliverables
```

### 4. Technical Requirements

```
- Required tools / software
- External APIs / service integrations
- Data sources (RSS, DB, API, etc.)
- File-format requirements
- Estimated data volume (volume influences pattern selection)
- Whether parallel processing is needed (basis for an Agent Team decision)
```

**Data volume → pattern selection guide:**

| Data scale | Recommended pattern | Rationale |
|-----------|----------|------|
| Small (single document / API) | Sequential Sub-agents | Single-specialist context retention is most efficient |
| Medium (multiple, independent sources) | Agent Team in parallel | Per-source specialists raise quality |
| Large (100+ items) | Pre-processing + Agent | P1 principle: code refines, AI judges |

> **Quality criterion (Absolute Principle 1)**: do not pick an Agent Team "because the data is large." Pick it when "each source must be deeply processed by an independent specialist to raise quality."

### 5. Constraints & Quality Criteria

```
- Quality standards / norms
- Time limits / SLA
- Dependencies / prerequisites
- Exception-handling rules
```

**Quality-criterion extraction guide:**

Systematically extract any quality-related references in the document. Extracted criteria become the basis for Hook-driven automated verification or for the `(human)` review step.

| Quality type | Extraction target | Claude Code mapping |
|----------|----------|-----------------|
| Quantitative | "정확도 95% 이상", "최소 10개 출처" | Hook (command type) — verifiable in code |
| Qualitative | "전문적 어조", "논리적 흐름" | Hook (prompt/agent type) — AI evaluates |
| Format | "마크다운 형식", "3000자 이내" | Hook (command type) — deterministic verification |
| Domain | "학술 인용 규칙 준수" | Skill injection + Hook verification |

> **Absolute Principle 1 application**: when no quality criterion is specified, default to "the highest possible quality." Never interpret in a way that lowers the quality bar.

### 6. Human-in-the-Loop Checkpoints

```
- Explicit approval / review steps
- Decision points
- Quality-inspection steps
- Exception handling
```

**Identifying keywords:**
- "검토", "승인", "확인", "선택"
- "review", "approve", "verify", "select"
- "담당자", "관리자", "사람이"

**Claude Code feature mapping:**

| Intervention type | Claude Code feature | Workflow notation |
|----------|-----------------|---------------|
| Deliverable review / approval | Slash Command (`/review-*`) | `(human) 검토 및 승인` |
| Option selection (predefined list) | Slash Command (`/select-*`) | `(human) 옵션 선택` |
| Requirements gathering (dynamic question) | AskUserQuestion | Invoked inside a workflow step |
| Automated quality verification (no human needed) | Hook (TaskCompleted, exit 2) | `(hook) 자동 품질 검증` |
| Escalation (after automated failure) | AskUserQuestion | Orchestrator escalation |

> **Decision criterion**: "Can this intervention be predefined?" → Slash Command. "Must it be asked dynamically?" → AskUserQuestion. "Is deterministic verification possible?" → Hook.

## Three-Phase Mapping

Place document content into Research → Planning → Implementation:

| Phase | Activities that belong here |
|-------|------------------|
| **Research** | Information gathering, data collection, source exploration, situational awareness |
| **Planning** | Analysis, structuring, design, drafting, plan formulation |
| **Implementation** | Execution, generation, deployment, final-version production |

## Handling Unclear Parts

Record what is unclear in the document:

```markdown
**확인 필요 사항:**
1. [단계 X]의 구체적인 실행 방법이 불명확
2. [입력 Y]의 소스/형식이 미정
3. [산출물 Z]의 품질 기준 미명시
4. 휴먼-인-더-루프 지점 추가 필요 여부
```

## Analysis-Result Output Format

```markdown
## 📋 문서 분석 결과

### 워크플로우 개요
- **목적**: [한 줄 요약]
- **입력**: [트리거/소스]
- **출력**: [최종 산출물]

### 파악된 단계 (총 N개)

**Research Phase**
1. [단계명]: [설명] → 산출물: [파일명]
2. ...

**Planning Phase**
3. [단계명]: [설명] → 산출물: [파일명]
4. ...

**Implementation Phase**
5. [단계명]: [설명] → 산출물: [파일명]

### 휴먼-인-더-루프 지점
- 단계 [N] 후: [검토 내용]
- 단계 [M] 후: [승인 내용]

### 기술적 구현 방향

| 구성요소 | 내용 | 선택 근거 |
|---------|------|----------|
| Sub-agents | [에이전트 목록 + 각 에이전트의 역할·모델·도구] | [왜 이 작업에 Sub-agent가 적합한가] |
| Agent Team | [팀 구성 + 병렬 구조 + Join 조건] | [왜 병렬 처리가 품질을 높이는가] |
| Hooks | [이벤트 + 타입 + 검증 내용] | [왜 자동 검증이 필요한가] |
| Slash Commands | [명령어 + 용도 + 파라미터] | [어떤 사용자 판단이 필요한가] |
| AskUserQuestion | [동적 질문이 필요한 단계] | [왜 사전 정의된 Command로 부족한가] |
| Task Management | [Task 구조 + 의존성] | [Agent Team 사용 시 필수] |
| Skills | [필요 스킬 목록] | [어떤 도메인 지식이 필요한가] |
| MCP Servers | [외부 연동 서비스] | [어떤 외부 데이터/기능이 필요한가] |
| Pre/Post-processing | [전처리/후처리 스크립트] | [P1 원칙: 코드가 정제, AI가 판단] |
| Translation | [텍스트 산출물: `@translator` / 코드·데이터: `none`] | [English-First 실행 — AGENTS.md §5.2] |

> **참조**: 각 구성요소의 상세 구현 패턴은 `references/claude-code-patterns.md`를 참조한다.

### ❓ 확인이 필요한 사항
1. [질문1]
2. [질문2]

---
위 내용이 맞는지 확인해주세요. 수정/추가할 부분이 있으면 말씀해주세요.
```

## Confirmation-Dialogue Guide

After sharing the analysis result, ask short, essential questions:

**Required confirmations:**
- "제가 파악한 단계 구성이 맞나요?"
- "휴먼-인-더-루프 지점이 이것으로 충분한가요?"

**Optional confirmations (only when something is unclear):**
- "[특정 단계]의 구체적인 방법을 설명해주시겠어요?"
- "[특정 입력]은 어디서 가져오나요?"

**Avoid over-asking:**
- Do not re-confirm content that is already clear in the document
- Do not ask 3 or more questions at once

> **Rule P4 (SKILL.md §Design Principles P4)**: at most 4 questions, with about 3 options each. The same rule applies when using the AskUserQuestion tool.

## Absolute-Principle Compliance Checklist

After document analysis, verify the following:

- [ ] **Absolute Principle 1 (Quality)**: Are there enough workflow steps for quality? Have any been shortened unnecessarily?
- [ ] **Absolute Principle 2 (SOT)**: Is shared state managed in a single file? Is the write authority a single point?
- [ ] **Absolute Principle 3 (CCP)**: Was the impact analysis of Hook/Agent/MCP changes performed before implementation?

> **Reference**: see `AGENTS.md §2 절대 기준` for the full definition of the Absolute Principles.
