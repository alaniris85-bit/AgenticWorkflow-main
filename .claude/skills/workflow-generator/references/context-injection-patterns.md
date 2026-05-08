# Context Injection Patterns for Sub-Agents

Three patterns for handing context off to a sub-agent or an Agent Team in a workflow.
Choose the pattern that best fits the input's size and information density.

> **The selection criterion is quality.** Choose the pattern that maximizes the quality of the final deliverable, not speed or token cost.

---

## Pattern A: Full Delegation (default)

Pass only the file path to the agent and let the agent read and process it directly.

```markdown
### 2. 자료 분석
- **Agent**: `@analyzer`
- **Input**: `research/collected-data.md` (파일 경로 전달)
- **Task**: 파일을 직접 읽고 핵심 인사이트 도출
- **Output**: `analysis/insights.md`
```

**When to use:**
- 1–3 input files, each small (< 50KB)
- The agent needs the full context
- Information density: O(1) — the core information is independent of input size

**Sub-agent vs. Agent Team:**
- **Sub-agent**: when a single specialist must hold context and analyze in depth
- **Agent Team**: not applicable (over-engineered for small inputs)

---

## Pattern B: Filtered Delegation (RLM Code-based Filtering)

A pre-processing script extracts only the relevant portion of the input and hands it to the agent.

```markdown
### 2. 타겟 섹션 분석
- **Pre-processing**: `scripts/extract_sections.py`
  - 입력: `raw-document.md` (200KB)
  - 처리: 정규식으로 "## Results" ~ "## Discussion" 섹션만 추출
  - 출력: `temp/filtered-sections.md` (15KB)
- **Agent**: `@deep-analyzer`
- **Input**: `temp/filtered-sections.md` (정제된 입력)
- **Task**: 추출된 섹션에서 심층 분석 수행
- **Output**: `analysis/section-analysis.md`
- **Post-processing**: `scripts/validate_references.py`
  - 분석 결과의 참조가 원본과 일치하는지 검증
```

**When to use:**
- Large input (> 50KB), of which only a portion is relevant
- The agent must focus on a specific pattern/section
- Information density: O(N) — core information scales with input size

**Pre-processing script design (P1 compliance):**

| Filtering type | Handle in Python | Handle in agent |
|-----------|---------------|----------------|
| Date / keyword filtering | O | X |
| Section extraction (regex) | O | X |
| Deduplication (hash) | O | X |
| Format conversion (HTML→MD) | O | X |
| Semantic relevance judgment | X | O |
| Quality / importance assessment | X | O |

**Sub-agent vs. Agent Team:**
- **Sub-agent**: when deep contextual continuity over the filtered data matters
- **Agent Team**: when different filtering outputs are each analyzed by a different specialist

---

## Pattern C: Recursive Decomposition (RLM Recursive Sub-call)

The Orchestrator splits the input into N chunks, delegates each to a parallel agent, and merges the results.

```markdown
### 2. (team) 대규모 문서 분석
- **Pre-processing**: `scripts/chunk_document.py`
  - 입력: `corpus/full-dataset.md` (500KB)
  - 처리: 논리적 단위로 N개 청크 분할 (섹션/챕터 경계 존중)
  - 출력: `temp/chunk-001.md` ~ `temp/chunk-010.md`
- **Team**: `analysis-pipeline`
- **Tasks**:
  - `@analyst-1`: `temp/chunk-001.md` ~ `temp/chunk-003.md` 분석
  - `@analyst-2`: `temp/chunk-004.md` ~ `temp/chunk-006.md` 분석
  - `@analyst-3`: `temp/chunk-007.md` ~ `temp/chunk-010.md` 분석
- **Join**: 모든 분석 완료 후 Team Lead가 결과 병합
- **Post-processing**: `scripts/merge_analyses.py`
  - 청크별 분석 결과를 종합
  - 중복 발견 제거, 교차 참조 연결
- **Output**: `analysis/comprehensive-report.md`
```

**When to use:**
- Very large input (> 200KB), beyond what a single agent can handle
- A splittable structure (chapters, sections, records)
- Information density: O(N²) — high-density data requiring cross-references

**Chunk-splitting strategy (P1 compliance):**

```python
# scripts/chunk_document.py — design principles
#
# 1. Respect logical boundaries: never cut mid-sentence/mid-paragraph
# 2. Allow overlap: 1–2 paragraphs of overlap at chunk boundaries → prevents context loss
# 3. Preserve metadata: each chunk carries its origin position
# 4. Balance size: minimize size variance across chunks
```

**Sub-agent vs. Agent Team:**
- **Sub-agent**: when chunks have strong cross-dependencies, process sequentially (context-handoff accuracy first)
- **Agent Team**: when chunks are independent, process in parallel (each specialist focuses 100% on their slice)

**SOT requirements (when using Agent Team):**
- Only the Team Lead writes to the SOT (`state.yaml`)
- Each member emits its analysis as an artifact file
- The Team Lead synthesizes the artifacts and updates the SOT

---

## Pattern Selection Guide

```
Input < 50KB                                       → Pattern A (Full Delegation)
Input 50–200KB and the relevant portion is locatable → Pattern B (Filtered)
Input > 200KB or splitting required                → Pattern C (Recursive)
```

> **Absolute Principle 1 takes precedence**: the guide above is a default recommendation. Even for small inputs, if Pattern B's filtering raises the agent's analytical accuracy, use Pattern B. The selection criterion is always the **quality of the final deliverable**.

---

## Translation Considerations (English-First Execution)

Per AGENTS.md §5.2, workflow execution runs in English and text deliverables are translated to Korean by the `@translator` sub-agent. The handling of translation differs by pattern.

### Translation Mapping per Pattern

| Pattern | Translation timing | Glossary management | Notes |
|------|-----------------|--------------|------|
| **Pattern A** | Single `@translator` call after the step completes | Single file — no contention | Simplest |
| **Pattern B** | Call `@translator` on the filtered deliverable | Single file — no contention | Pre-processing artifacts need not be translated |
| **Pattern C** | Call `@translator` on the merged final deliverable **after Join** | Sharing `translations/glossary.yaml` is mandatory | See detail below |

### Pattern C: Cross-Chunk Term Consistency

When parallel agents process independent chunks, if each agent translates the same domain term differently, the final deliverable loses consistency.

**Strategy: Join-then-Translate**

```markdown
### N. (team) 대규모 문서 분석
- **Team**: `analysis-pipeline`
- **Tasks**: (각 analyst가 영어로 분석 수행)
- **Join**: Team Lead가 영어 결과를 병합 → `analysis/report.md`
- **Translation**: `@translator`
  - Input: `analysis/report.md` (병합된 영어 최종본)
  - Glossary: `translations/glossary.yaml` (도메인 용어 일관성)
  - Output: `analysis/report.ko.md`
```

**Core rules:**
1. Do not translate individual chunks separately — a single post-merge translation guarantees terminology consistency
2. Pre-define core domain terms in `translations/glossary.yaml` and pass them to `@translator`
3. Exclude intermediate artifacts (the `temp/` directory) from translation — translate only the final deliverable

**Exception: when per-chunk translation is required**

In rare cases where each chunk's intermediate output is itself delivered to the user (e.g., chapter-by-chapter independent distribution), pass the shared glossary to each agent to keep consistency:

```markdown
- **Tasks**:
  - `@analyst-1`: chunk-001~003 분석 + `@translator` (glossary 참조)
  - `@analyst-2`: chunk-004~006 분석 + `@translator` (glossary 참조)
- **Glossary**: `translations/glossary.yaml` (모든 에이전트가 동일 glossary 읽기 전용 참조)
```

---

## RLM Theoretical Basis

These three patterns map to the core patterns in *Recursive Language Models* (MIT CSAIL, 2025):

| RLM pattern | Context-injection counterpart | Core principle |
|---------|----------------------|----------|
| Direct context access | Pattern A: Full Delegation | Process small inputs directly |
| Code-based Filtering | Pattern B: Filtered Delegation | Filter to the relevant portion in code, then hand to the LM |
| Recursive Sub-call + Chunking | Pattern C: Recursive Decomposition | Split the input and process via recursive sub-LM calls |

> **Core principle**: "Do not feed the prompt directly into the neural network — treat it as an object in the external environment and explore it programmatically."
> Across all three patterns, Python (deterministic) cleans the data and AI (probabilistic) focuses judgment on the cleaned data (P1 principle).
