---
type: raw
round: round-03
teammate-id: 1
teammate-role: workflow-orchestration-architect
agent-id: ab4b9a478250a3b37
created: 2026-04-27
axis-name: coding-implementation
assumption-axis: "Framework Branch 1.1+1.2+2.1+2.2 결합 — 선언적 vs 절차적 workflow.md + 중앙형 vs 분산 오케스트레이션 (QA 인용 도메인)"
original-prompt-ref: ../00-context/teammate-config.md#teammate-1--workflow--orchestration-architect
sources-count: 0  # 코드베이스 12개 도구 호출 — claude-code-patterns.md, CLAUDE.md, soul.md, workflow-template.md, agents/* 등
local-execution-conflict: true
local-execution-note: "@web-researcher LOCAL-PARTIAL, Anthropic API 호출 자체 LOCAL-PARTIAL, 인용 PDF 문서·인덱스는 LOCAL-OK. ❌LOCAL-BLOCKED 후보 명시 식별 (질문 텍스트 API 송출은 추후 별도 검증 필요)."
local-execution-tag-counts:
  ok: 10
  partial: 3
  blocked: 0
preservation-rule: 변경 금지. teammate 원문 그대로.
usage:
  total-tokens: 65262
  tool-uses: 12
  duration-ms: 141940
---

# Branch 1+2 Findings — QA Citation Personal Staff (workflow.md + Orchestration)

## 1. Findings — workflow.md structure

### 1A. Declarative style (data-driven, schema-shaped)
**Skeleton (3 task blocks, QA citation domain):**
```yaml
# workflow.md (declarative excerpt)
tasks:
  ingest_regulation:
    trigger: { on_file_drop: "./regulations/inbox/*.pdf" }
    inputs: { pdf_path: $event.path }
    agent: "@pdf-ingestor"
    pre: "scripts/render_pages_to_png.py"   # P1 cleanup
    output: "indices/{doc_id}/pages.parquet + page_*.png"
    verification: ["page_count == pdf_page_count", "every page has hash"]
    review: "@reviewer"
  answer_question:
    trigger: { on_command: "/qa-answer" }
    inputs: { question: $arg }
    agent: "@retriever -> @citer -> @drafter"
    output: "answers/{ts}.md (citations: [{doc, page, bbox, png_link}])"
    verification: ["every claim has >=1 citation", "page_png exists on disk"]
  monthly_trend_digest:
    trigger: { on_cron: "0 9 1 * *" }
    agent: "@web-researcher -> @synthesizer"
    output: "digests/YYYY-MM.md"
```
- **Pattern**: tasks as records; an interpreter walks them. Maps cleanly onto Claude Code hooks (PostToolUse, cron via skills/loop) and the existing `validate_workflow.py` schema gates.
- **Premise**: tasks are *independent units triggered by events*, not a long narrative chain.
- **Tradeoff**: clean to validate (W1-W8 + SOT scheme already exist), trivially observable, but **expressive ceiling is low** — anything requiring "if retriever returned <3 citations AND question contains regulatory cross-reference, re-route to deep-dive sub-agent" balloons into nested `when:` clauses that nobody can read.
- **Failure mode (counter-evidence)**: a question like *"compare Article 23 of MFDS Notification 2024-12 against the prior 2021-08 version, and tell me which clauses my supervisor's team needs to re-train on"* requires multi-doc reasoning, conditional branching, and re-planning mid-flight. A pure declarative file forces you to express that as a state machine — it loses fidelity vs. just letting a planning agent write a plan.
- **[LOCAL-OK]** — pure file-walk + Python validators + Claude Code harness. No cloud beyond Anthropic API for the agent calls themselves.

### 1B. Procedural style (narrative, prose-as-spec — current AgenticWorkflow default)
**Skeleton:**
```markdown
## Research
### 1. Ingest regulation PDF
- Pre-processing: `pdfplumber + pymupdf` → page PNGs + text/bbox JSON
- Agent: @pdf-ingestor   Verification: …   Output: indices/{doc_id}/
- Translation: none

## Implementation
### 7. Answer supervisor question with citation
- Agent: @retriever (BM25 + embedding hybrid over local FAISS) →
         @citer (resolves page+bbox, fetches PNG) →
         @drafter (composes answer with [page link, screenshot])
- Verification: every claim → cite ID; every cite ID → file://… page_NNN.png exists
- Review: @fact-checker (claim-by-claim) + @reviewer

### 8. Monthly trend digest
- Agent: @web-researcher (only LOCAL-PARTIAL step — flagged) → @synthesizer
```
- **Pattern**: ordered Research → Planning → Implementation phases; humans/Claude both read it as prose. This is what `workflow-template.md` already enforces.
- **Premise**: workflows have a *narrative spine* and depend on phase-level state (SOT `outputs.step-N`).
- **Tradeoff**: human-readable, naturally expresses `(human)` checkpoints and Verification fields, integrates with the existing 4-layer QA. **Cost: hard to machine-introspect at runtime** — `query_workflow.py` already has to do regex+context-aware extraction. Procedural drifts toward documentation-as-code rot.
- **Failure mode**: 30+ task workflows blow context. By task 25, the agent reading workflow.md has already lost the intent of task 3, and pACS self-rating becomes optimistic. Empirically the existing Dense Checkpoint Pattern (>10 turns) is the canary that procedural is hitting its ceiling.
- **[LOCAL-OK]** for the spec itself. Execution depends on which agents you bind in.

### 1C. Hybrid recommendation
**Procedural outer shell + declarative inner triggers.** Specifically:
- **Procedural**: the *answer-a-question* path (Research→Planning→Implementation per question) — this benefits from narrative + Verification + Review fields verbatim.
- **Declarative**: *ingestion* (PDF dropped → run pipeline) and *digest* (cron) — these are event-shaped, fit `Setup Hook` / `loop` / scheduled triggers cleanly.

Concretely: keep `workflow.md` as the procedural spec for the QA path, add a sibling `triggers.yaml` (declarative) for ingestion and cron jobs, both referenced from `state.yaml`. The DNA inheritance section stays in `workflow.md`. This matches how the repo already separates `settings.json` hooks (declarative) from `workflow.md` (procedural).

---

## 2. Findings — orchestration

### 2A. Centralized Orchestrator (recommended for QA citation staff)
**Sub-agent layout (each owns a verifiable artifact):**
| Agent | Owns | Read | Write |
|---|---|---|---|
| `@orchestrator` (the main session) | SOT `state.yaml`, routing | all | SOT (single writer) |
| `@pdf-ingestor` | `indices/{doc_id}/pages.parquet`, `page_*.png` | inbox PDFs | its own dir |
| `@retriever` | top-k passages with `(doc_id, page, bbox, score)` | local FAISS/BM25 | `retrievals/{q_id}.json` |
| `@citer` | turns retrievals into resolved citations: page screenshot path + `file://` link + bbox-cropped image | retrievals + index | `citations/{q_id}.json` |
| `@drafter` | the answer.md weaving citations | citations | `answers/{q_id}.md` |
| `@web-researcher` | industry trend snippets (LOCAL-PARTIAL) | web | `trends/YYYY-MM/*.md` |
| `@reviewer` | adversarial check of completeness/structure | answer + citations | review report |
| `@fact-checker` | every claim ↔ citation match | answer + index | fact report |
| `@translator` | KO pair | answer.md | answer.ko.md |

- **Pattern**: P2 expert delegation; Orchestrator is the *only* SOT writer (matches absolute anchor 2 already in CLAUDE.md).
- **Premise**: citation provenance is sacred — there must be one source of truth for what was cited and from which page.
- **Tradeoff**: Orchestrator becomes a context bottleneck for very long answer threads. Pre/post-processing scripts (P1) buy back most of it.
- **Failure mode**: when `@retriever` is wrong about page numbers, the centralized orchestrator can't catch it without explicit cross-check — that's why `@fact-checker` matched against page PNGs is non-negotiable here.
- **[LOCAL-OK]** for the whole pipeline if FAISS/BM25 indices are local. **[LOCAL-PARTIAL]** only for `@web-researcher` (web fetch) and the LLM API calls themselves.

### 2B. Distributed Agent Swarm
**Pattern**: `TeamCreate("citation-team")` with `@retriever`, `@citer`, `@verifier` as parallel teammates.
- **Premise**: independent retrieval over multiple regulations + cross-validation of citations in parallel.
- **Tradeoff**: each teammate runs in **isolated context** (confirmed in `claude-code-patterns.md` line 117-150). They cannot mid-task whisper to each other except via the shared task list / SendMessage primitive + files. So "consensus on a citation" must be implemented as: each writes a candidate citation file → Team Lead reads all → resolves conflict → SOT write. That's not really distributed reasoning, it's centralized vote-counting with parallel execution.
- **Failure mode (citation-specific)**: if two retrievers disagree on which page contains §3.2, a swarm cannot resolve it without a tiebreaker that has full visual access to both pages. That tiebreaker is by definition centralized. So distributed orchestration of citation work degenerates into "centralized arbitration with parallel compute."
- **[LOCAL-OK]** in principle (the swarm primitives are local Claude Code).

### 2C. **Claude Code's actual ceiling on "true" distributed orchestration**
Per `claude-code-patterns.md`: Agent Teams are *experimental*, each teammate has an **isolated** Task-tool sub-session, communication is asynchronous via `SendMessage` and the shared `~/.claude/tasks/{team}/` directory, and the Team Lead retains exclusive SOT write authority. This means:
- **No mid-task peer-to-peer messaging during agent thinking** — only at checkpoint boundaries the Team Lead choreographs.
- **No shared working memory** — only file-level handoff.
- **Real ceiling**: distributed = "parallel execution with centralized join." Anything that looks like emergent multi-agent consensus is staged at join boundaries by the lead. For QA citation, this is a feature (single source of provenance), not a bug.

### 2D. Hybrid recommendation (the right answer for this use case)
- **Default**: centralized Orchestrator with linear sub-agent chain `@retriever → @citer → @drafter`. This is what supervisor questions need — fast, traceable, cited.
- **Burst to swarm**: only when ingesting a *batch of regulations at once* (`TeamCreate("ingest-batch")` with N parallel `@pdf-ingestor` instances, one per PDF). Pure independent work, no cross-citation, perfect fit for swarm.
- **Never use swarm** for: answering a single supervisor question. The provenance integrity loss is not recoverable at quality scale.

---

## 3. Local-execution risks
- **`@web-researcher` is [LOCAL-PARTIAL]** — needs WebFetch/WebSearch. Cannot be made LOCAL-OK without giving up real industry trend data. Flag explicitly to user; consider a "local-only mode" toggle that disables this agent and clearly degrades digest output rather than silently returning stale data.
- **PDF OCR for scanned regulations**: pure-text PDFs are fine with `pdfplumber`. **Scanned PDFs require OCR** — Tesseract (LOCAL-OK) is the only path; cloud OCR APIs would break the local invariant.
- **Embedding model for retrieval**: must be a local model (BGE-M3, E5, multilingual-e5 via `sentence-transformers`) — calling OpenAI/Voyage embedding APIs would silently shift the answer pipeline to LOCAL-PARTIAL on *every query*, not just trend research. Flag this as a Setup Hook validation.
- **Anthropic API itself is LOCAL-PARTIAL** — acceptable per anchor, but every agent call is a remote inference. If the supervisor asks about regulations marked SECRET/internal, the question text leaves the Mac. The existing `output_secret_filter.py` covers tool-output secrets but does NOT redact prompts going *to* Anthropic. **Gap.**
- **Page screenshot hyperlinks**: `file://` links work on the user's Mac but break the moment the answer.md is shared via Slack/email. Plan for a "package answer" step that bundles cited PNGs into a zip or copies them to a relative `./citations/` folder.

---

## 4. Reverse check (what we might be wrong about)
- **Sub-agent communication ceiling**: I asserted teammates can't mid-task peer-message. The repo's `claude-code-patterns.md` confirms this for the current implementation, but `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` is explicitly experimental — Anthropic could ship richer primitives that flip this. Don't bake architectural assumptions into hooks.
- **workflow.md scaling**: I claimed it breaks past ~25-30 tasks. That's anecdotal; the repo's existing `query_workflow.py` and `validate_workflow.py` haven't been stress-tested on a 50-task QA workflow. Worth measuring before committing to procedural-only.
- **Citation accuracy is the load-bearing claim of the whole product** — but I've not verified that current PDF→bbox tools (`pdfplumber`, `pymupdf`) handle Korean regulatory PDFs (which often have rotated stamps, two-column layouts, embedded tables) reliably. This needs a probe before freezing the @pdf-ingestor design.
- **What I didn't consider**: (a) **revision tracking** — when the regulation is republished, all old citations may now be wrong; need a doc-version SOT layer. (b) **Caching** — repeat questions from different supervisors should hit a query cache, not re-run the pipeline. (c) **Audit log for compliance** — QA staff in regulated industries are often themselves audited; every answer + its citations + the question should be archived immutably.

---

## 5. Parking lot (out of scope, surfaced)
- **MCP for the PDF index**: a `pdf-index` MCP server would let *other* Claude sessions on the user's Mac query the same index without re-running ingestion. Out of scope for Branch 1+2, but obvious next step.
- **`/qa-answer` slash command** with `AskUserQuestion` for ambiguity disambiguation when retriever returns conflicting hits.
- **Telegram channel skill** (saw it in available skills) — could route supervisor questions in via Telegram bot DM rather than CLI. LOCAL-PARTIAL.
- **Predictive Debug Guard** is currently tuned for code edit risk; could be extended with a `predictive_citation_guard.py` that flags answers whose citations point to pages that have been re-ingested since indexing.
- **DKS (Domain Knowledge Structure)** — explicitly mentioned in SKILL.md for medical/legal domains. QA regulatory work is exactly this; should be wired in for Research phase.

---

**Relevant repo paths examined** (absolute):
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/CLAUDE.md`
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/soul.md`
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/skills/workflow-generator/SKILL.md`
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/skills/workflow-generator/references/workflow-template.md`
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/skills/workflow-generator/references/claude-code-patterns.md` (lines 117-300, agent team semantics)
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/agents/{translator,reviewer,fact-checker}.md` (existing sub-agents to reuse)
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/docs/protocols/{autopilot-execution,quality-gates,ulw-mode}.md`
