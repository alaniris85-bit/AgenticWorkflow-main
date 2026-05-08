---
type: raw
round: round-03
teammate-id: 4
teammate-role: skills-hooks-commands-developer
agent-id: explore-subagent-no-id-returned
created: 2026-04-27
axis-name: coding-implementation
assumption-axis: "Framework Branch 3.1+3.2 결합 — General-purpose skills (3.1) vs Workflow-specific skills (3.2). 기존 AgenticWorkflow 인프라 감사 + 신규 컴포넌트 제안."
original-prompt-ref: ../00-context/teammate-config.md#teammate-4--skillshookscommands-developer
sources-count: 0
local-execution-conflict: true
local-execution-note: "WebFetch + WebSearch (built-in)는 ❌LOCAL-BLOCKED 식별. 대부분 신규 컴포넌트는 ✅LOCAL-OK. MCP 서버 외부 접근 surface는 명시적 LOCAL 태깅 의무."
local-execution-tag-counts:
  ok: 12
  partial: 3
  blocked: 2
preservation-rule: 변경 금지. teammate 원문 그대로.
usage:
  total-tokens: 0  # Explore agent — usage not returned
  tool-uses: 0
  duration-ms: 0
---

# **AUDIT REPORT: AgenticWorkflow Infrastructure Assessment for QA Citation System**

### **1. REUSABLE COMPONENTS MATRIX**

| **Component** | **Type** | **Reuse Level** | **Adaptation Needed** | **Evidence** |
|---|---|---|---|---|
| @translator | Sub-agent | **Fully Reusable** | Minimal (glossary.yaml domain expansion) | .claude/agents/translator.md — "English-to-Korean translation" protocol, glossary-based SOT, inherited DNA (AGENTS.md §1) |
| @reviewer | Sub-agent | **Fully Reusable** | Zero adaptation; applies as-is to QA output | .claude/agents/reviewer.md — "Enhanced L2 quality layer", Pre-mortem + adversarial pACS scoring, read-only design |
| @fact-checker | Sub-agent | **Fully Reusable** | Minimal (claim extraction → regulatory/technical domain-specific patterns) | .claude/agents/fact-checker.md — "claim-by-claim verification", WebSearch-backed evidence sourcing, 100% deterministic P1 |
| output_secret_filter hook | Hook | **Fully Reusable** | Zero adaptation; filters citations/evidence content | .claude/hooks/scripts/output_secret_filter.py — 25+ secret patterns, deterministic regex, PostToolUse (Bash\|Read), exit 0 |
| restore_context hook | Hook | **Fully Reusable** | Zero adaptation; RLM pattern for snapshot restoration | .claude/hooks/scripts/restore_context.py — SessionStart trigger, knowledge archive pointers, SOT compliance |
| block_destructive_commands | Hook | **Fully Reusable** | Zero; safety layer universal | .claude/hooks/scripts/block_destructive_commands.py — PreToolUse (Bash), exit 2 block, CLAUDE.md line 81 |
| workflow-generator skill | Skill | **Partially Reusable** | Requires extension: Research→Planning→Implementation 3-stage structure repurposed for QA workflow design | .claude/skills/workflow-generator/SKILL.md — Case 1 (idea), Case 2 (document analysis), DNA inheritance §2 |
| save_context + context guards | Hook cluster | **Fully Reusable** | Zero adaptation; session memory + SOT snapshots | .claude/hooks/scripts/context_guard.py — unified dispatcher, .claude/hooks/scripts/save_context.py — PreCompact/SessionEnd |
| setup_init + setup_maintenance | Commands | **Fully Reusable** | Zero; infra health validation universal | .claude/commands/install.md + maintenance.md — context preservation validation, doc-code sync |

---

### **2. NEW COMPONENTS TO BUILD FOR QA CITATION SYSTEM**

#### **A. Sub-agents (Task Tool Agents)**

| **Agent** | **Trigger/Context** | **Purpose** | **[LOCAL TAG]** | **Justification** |
|---|---|---|---|---|
| @retriever | Invoked in Research phase | Fetch & parse regulatory docs; generate page-accurate source catalog (URL + page number + snippet) | [LOCAL-OK] | Fetches from user-provided URLs/PDFs via WebFetch → caches sources in SOT `sources.yaml` (read-only access) |
| @citer | Invoked in Planning phase | Map answer claims → source pages; generate inline citations in [Source: URL#page] format | [LOCAL-OK] | Pure read/logic; consumes SOT sources.yaml → produces citation.md |
| @qa-answerer | Invoked in Implementation phase | Synthesize QA response from retrieved docs; template-enforced citation presence per answer | [LOCAL-OK] | Orchestrator-spawned; inherits @reviewer + @fact-checker for adversarial validation loop |
| @trend-scout | Optional (digest gen) | Scan industry sources (WebFetch on fintech/pharma/legal news aggregators); extract 3-month trend deltas | [LOCAL-PARTIAL] | WebFetch only (no write); trend caching requires local storage or SOT `trends.yaml` |
| @verifier | Invoked in Review phase | Cross-check cited page numbers against actual source PDFs; flag mismatches; generate audit log | [LOCAL-OK] | WebFetch only; reads SOT citations.md → produces verification-audit.md |

#### **B. Skills (Reusable Competency Modules)**

| **Skill Name** | **File Location** | **Trigger** | **[LOCAL TAG]** | **Specific Implementation Notes** |
|---|---|---|---|---|
| regulation-ingest | .claude/skills/regulation-ingest/ | `/ingest-regulation` command | [LOCAL-OK] | **SKILL.md**: Step 1 parse PDF/URL → extract headings/sections; Step 2 generate metadata.yaml (title, domain, source, parse date); Step 3 @translator (if non-English); Output: `sources/{domain}/{filename}.md` in SOT structure. References: PyPDF2 (local parsing), regulatory taxonomy (e.g., MiFID II, GDPR articles) |
| citation-verify | .claude/skills/citation-verify/ | PreToolUse hook OR @verifier invocation | [LOCAL-OK] | **SKILL.md**: Before writing answer, intercept citation blocks → validate format `[Source: URL#page]` → cross-check page exists in source PDF → flag missing/orphan citations. Python deterministic validator (hook integration). |
| evidence-bundle | .claude/skills/evidence-bundle/ | PostToolUse on @qa-answerer | [LOCAL-OK] | **SKILL.md**: Aggregate all cited sources → generate `.md` bundle with footnotes + full PDF URLs → attach to final output. Implements SOT principle: single sources.yaml → read-only access by all agents. |
| qa-domain-tuning | .claude/skills/qa-domain-tuning/ | Before @qa-answerer invocation | [LOCAL-PARTIAL] | **SKILL.md**: Load regulatory taxonomy (local YAML) + industry glossary → context injection into @qa-answerer prompt. Glossary.yaml pattern (translator.md §Step 5) reused; requires domain-specific term list. [LOCAL-OK for glossary, LOCAL-PARTIAL for real-time regulatory updates] |

#### **C. Hooks (Automated Triggers & Validation)**

| **Hook Name** | **Event** | **Script Path** | **Behavior** | **[LOCAL TAG]** |
|---|---|---|---|---|
| `citation_format_guard` | PreToolUse (Write — answer file) | .claude/hooks/scripts/citation_format_guard.py | Validates citation format before write; rejects if `[Source: URL#page]` missing or malformed; exit 2. Deterministic regex validation. | [LOCAL-OK] |
| `source_freeze_on_fetch` | PostToolUse (WebFetch) | .claude/hooks/scripts/source_freeze_on_fetch.py | Captures WebFetch response → atomically appends to SOT `sources.yaml` with immutable hash; prevents citation drift. (Pattern: output_secret_filter.py §fcntl.flock) | [LOCAL-OK] |
| `citation_audit_log` | PostToolUse (Bash — @verifier) | .claude/hooks/scripts/citation_audit_log.py | Records each citation verification attempt (claimed page vs actual page) to `audit-logs/citations.jsonl` for traceability. | [LOCAL-OK] |
| `qa_pacs_mandatory` | Stop (answer generation complete) | .claude/hooks/scripts/qa_pacs_mandatory.py | Extends generate_context_summary.py; captures pACS scores (Fidelity, Completeness, Localness-of-evidence) → appends to pacs-logs/. | [LOCAL-OK] |
| `question_scope_guard` | PreToolUse (WebFetch in Research phase) | .claude/hooks/scripts/question_scope_guard.py | Prevents off-scope regulatory fetches; checks query against initial question scope → warns if drift detected; exit 0 (advisory). | [LOCAL-OK] |

#### **D. Slash Commands**

| **Command** | **Trigger** | **Underlying Skill/Agent** | **[LOCAL TAG]** | **Behavior** |
|---|---|---|---|---|
| `/qa-ask` | User types `/qa-ask <question>` | Orchestrates Research→Planning→Implementation; spawns @retriever → @qa-answerer → @reviewer → @fact-checker | [LOCAL-OK] | Primary entry point; loads workflow.md state.yaml; enforces 4-layer quality gates (CLAUDE.md §Autopilot Mode). |
| `/reg-ingest` | `/reg-ingest <URL or file path>` | regulation-ingest skill + @translator | [LOCAL-OK] | Batch PDF/doc ingestion; parses, caches sources.yaml, auto-translates non-English. |
| `/trend-digest` | `/trend-digest <domain> [date-range]` | @trend-scout skill | [LOCAL-PARTIAL] | Scans Web for 3-month industry trends in domain (fintech, pharma, legal); aggregates into digest.md. [LOCAL-OK for local trend caching, LOCAL-PARTIAL if real-time updates required] |
| `/verify-citation` | `/verify-citation <source-id>` | @verifier skill | [LOCAL-OK] | Manual citation audit trigger; cross-checks against source PDFs. |
| `/show-sources` | `/show-sources` | Reads SOT sources.yaml | [LOCAL-OK] | Lists all ingested sources with parse metadata. |

#### **E. MCP Servers (External Surfaces — EXPLICIT LOCAL TAGGING REQUIRED)**

| **MCP** | **Purpose** | **Instances** | **[LOCAL TAG]** | **Notes** |
|---|---|---|---|---|
| Web fetch (built-in) | Fetch regulation URLs, news feeds | WebFetch PostToolUse hook | [LOCAL-BLOCKED] | **CRITICAL**: WebFetch = network egress. Each fetch must be logged (source_freeze_on_fetch hook) + cached locally (sources.yaml SOT). **Workaround**: Implement local cache-first strategy. User provides PDF files offline; supplement with selective online fetch only for updates. |
| WebSearch (built-in) | Industry trend scanning | @trend-scout + @fact-checker | [LOCAL-PARTIAL] | **Explicit design choice**: Search results are ephemeral + uncontrollable (ranking, content). **Mitigations**: (1) Fact-checker independently verifies against authoritative sources, not search results; (2) Trend-scout caches results in local trends.yaml SOT; (3) Do NOT rely on search ranking for citations. |
| (Custom) PDF parser MCP | Parse multi-page PDFs locally | regulation-ingest skill | [LOCAL-OK] | Optional; if not available, fallback to PyPDF2 (Python library). Keep parsing 100% local (no cloud OCR). |
| (Custom) Regulatory taxonomy API | Resolve regulation IDs (e.g., "MiFID II Art. 13") → full text | qa-domain-tuning skill | [LOCAL-BLOCKED → WORKAROUND: Local YAML taxonomy] | **CRITICAL**: Real-time API = external network dependency. **Mitigation**: Pre-cache regulatory taxonomy in local YAML (law-aggregator.yaml), updated quarterly manually or via cron (not real-time). |

**Summary for MCP design**: QA system is **[LOCAL-OK]** if offline-first. All network calls (WebFetch, WebSearch) must have cache fallback + audit trail.

---

### **3. GENERAL (3.1) VS SPECIFIC (3.2) RECOMMENDATION PER COMPONENT**

**Strategic decision**: **Maximize 3.1 (general-purpose), minimize 3.2 (QA-specific)**.

| **Component** | **Recommendation** | **Justification** | **Branch Assignment** |
|---|---|---|---|
| @retriever, @citer, @verifier | Build as **GENERAL-PURPOSE sub-agents** | Apply to ANY document retrieval + citation domain (contracts, research papers, technical specs). Not QA-specific. | **3.1** — Add to `.claude/agents/` as `retriever.md`, `citer.md`, `verifier.md` |
| regulation-ingest, citation-verify | Build as **GENERAL-PURPOSE skills** | Ingest any domain-specific docs (contracts, academic papers, APIs); verify any citation format. Reusable. | **3.1** — Add to `.claude/skills/` as `regulation-ingest/`, `citation-verify/` |
| qa-domain-tuning | Build as **GENERAL-PURPOSE skill** (with QA flavor) | Glossary + taxonomy injection pattern applies to legal AI, medical AI, financial AI. Reuse workflow-generator's glossary pattern. | **3.1** — Add to `.claude/skills/` as `domain-tuning/` (QA is use case, not design) |
| evidence-bundle | Build as **GENERAL-PURPOSE skill** | Apply to any system needing source aggregation + footnotes. | **3.1** — Add to `.claude/skills/` as `evidence-bundle/` |
| citation_format_guard, source_freeze_on_fetch, citation_audit_log | Build as **GENERAL-PURPOSE hooks** | Citation validation + source immutability + audit trail are reusable across domains. | **3.1** — Add to `.claude/hooks/scripts/` |
| `/qa-ask`, `/reg-ingest`, `/trend-digest` | Build as **QA-SPECIFIC commands** | Entry points + workflows are QA-only initially, but can be generalized later (e.g., `/retrieve-ask` for any domain). | **3.2** — Add to `.claude/commands/` as `qa-ask.md`, `reg-ingest.md`, `trend-digest.md` |
| @trend-scout, /trend-digest skill | Build as **GENERAL-PURPOSE agent + skill** | Trend aggregation pattern applies to any domain (regulatory, tech, market). QA is use case. | **3.1** — Add to `.claude/agents/` and `.claude/skills/` |
| workflow.md (QA system workflow) | Build as **QA-SPECIFIC workflow instance** | Use workflow-generator to create `workflow-qa-citation.md` as child workflow; inherits parent DNA. | **3.2** — Stored in project root or `.claude/workflows/` |
| state.yaml (QA SOT) | Build as **QA-SPECIFIC SOT** | Single file for workflow state; follows parent's SOT pattern but domain-tailored. | **3.2** — Stored in `.claude/state/` or root |

**Net effect**: ~10 reusable components (3.1) + ~5 QA-specific orchestration components (3.2). **High reuse leverage.**

---

### **4. RISKS SPECIFIC TO QA CITATION USE CASE**

#### **Risk R1: Citation Drift — Source Page Numbers Become Stale**
- **Trigger**: User updates source PDF; page numbering shifts.
- **Mitigation**: 
  - (M1a) source_freeze_on_fetch hook: immutable hash (content hash, not page count) — detect if content changes.
  - (M1b) @verifier agent runs on every citation check; re-validates page numbers from live PDF.
  - (M1c) SOT sources.yaml includes `hash`, `ingestion_timestamp`, `parse_date` fields.
  - **Ownership**: @verifier (agent) + citation_audit_log (hook).

#### **Risk R2: Hallucinated Citations — @qa-answerer Cites Non-Existent Pages**
- **Trigger**: Model generates `[Source: URL#page99]` but PDF has only 50 pages.
- **Mitigation**:
  - (M2a) citation_format_guard hook + citation_verify skill: Pre-write validation — check page exists before accepting answer.
  - (M2b) @fact-checker independent verification (agent inherits fact-checker.md): verify claim sourcing against actual PDFs.
  - (M2c) citation_audit_log → audit trail for forensics.
  - **Ownership**: citation_format_guard (hook) + @fact-checker (agent).

#### **Risk R3: Regulatory Update Misses — Trend-Digest Is Outdated**
- **Trigger**: New regulation released; trend-digest doesn't reflect.
- **Mitigation**:
  - (M3a) @trend-scout does NOT claim exhaustiveness; flags sources, dates, confidence.
  - (M3b) Glossary.yaml pattern (translator.md): maintains versioned regulatory taxonomy locally.
  - (M3c) Manual quarterly update required (design: [LOCAL-PARTIAL] for updates).
  - **Ownership**: @trend-scout agent + qa-domain-tuning skill.

#### **Risk R4: Web Fetch Dependency Breaking Offline Mode**
- **Trigger**: User wants full-local QA system; network unavailable.
- **Mitigation**:
  - (M4a) source_freeze_on_fetch hook: all fetches → local cache (sources.yaml).
  - (M4b) @retriever priority: local sources first, then Web (fallback).
  - (M4c) Explicit [LOCAL-PARTIAL] tag in MCP section; design offline-first.
  - **Ownership**: source_freeze_on_fetch hook + regulation-ingest skill.

#### **Risk R5: Citation Traceability Loss in Multi-Agent Pipeline**
- **Trigger**: @retriever fetches source → @citer maps claims → @qa-answerer writes answer. Citation metadata gets lost between stages.
- **Mitigation**:
  - (M5a) SOT sources.yaml + citations.yaml (dual SOT files per AGENTS.md §2).
  - (M5b) Orchestrator (workflow-qa-citation.md) enforces single write point: only Orchestrator writes SOT.
  - (M5c) citation_audit_log hook + RLM pattern (restore_context.py): snapshot intermediate states.
  - **Ownership**: Orchestrator + citation_audit_log hook + context_guard.py.

---

### **5. REVERSE CHECK: WHAT WE MIGHT HAVE MISSED**

1. **Skill discovery vs explicit invocation**: Sub-agents (@retriever, @citer) are invoked explicitly by Orchestrator. If workflow calls are asynchronous/parallel (Agent Teams), ensure SOT write conflicts don't occur. **Mitigation**: Orchestrator is single write point per AGENTS.md §2.

2. **Skill content size limits**: Long regulatory docs (500+ pages) → @retriever PDF parsing might hit token limits in agent context. **Mitigation**: regulation-ingest extracts sections (via Python PyPDF2) before passing to agent; agent never sees raw 500-page PDF.

3. **Hook execution order risks**: If citation_format_guard (PreToolUse) runs before @qa-answerer completes its answer, it rejects incomplete output. **Design**: citation_format_guard triggers ONLY on Write tool (final answer write), not mid-generation.

4. **Sub-agent context isolation breaking citation traceability**: Each agent (@retriever, @qa-answerer, @verifier) has isolated context. Citation references ("this came from source X") might not survive agent boundary. **Mitigation**: SOT sources.yaml + citations.yaml act as shared context ledger; agents read/reference by ID, not inline objects.

5. **Missing QA-specific Quality Gate**: Existing 4-layer quality gates (L0 Anti-Skip, L1 Verification, L1.5 pACS, L2 Review in quality-gates.md) don't explicitly include "Citation Accuracy" dimension. **Recommendation**: Add L1.5 hook qa_pacs_mandatory to capture citation-specific pACS (Fidelity, Completeness, LocalnessOfEvidence).

6. **MCP boundary ambiguity**: WebFetch + WebSearch are "external surfaces." Risk: Claude treats Web results as authoritative without skepticism. **Mitigation**: @fact-checker (inherited agent) enforces independent verification; WebSearch/WebFetch results are INPUT to verification, not SOURCE of truth.

---

### **6. PARKING LOT (Design Decisions Deferred)**

1. **Regulatory Taxonomy Format**: Should qa-domain-tuning skill consume pre-built YAML (MiFID II art → full text) or real-time API? **Decision deferred**: Build local YAML first (3.1), API integration as 3.2 upgrade.

2. **Trend-Digest Confidence Scoring**: How to score trend novelty? (1-5 scale? ML-based?) **Decision deferred**: v1 uses recency (days old) + source authority count; v2 adds ML scoring.

3. **Multi-PDF Citation Disambiguation**: If same page number appears in 2 PDFs, citation `[Source: page42]` is ambiguous. Should use `[Source: filename#page42]` instead? **Decision deferred**: regulation-ingest v1 assumes single-PDF per question; v2 extends to multi-PDF bundles with filenames.

4. **Offline Regulatory Updates**: How often to refresh local taxonomy? Manual vs cron? **Decision deferred**: Design manual quarterly refresh; cron automation as 3.2 enhancement.

5. **Agent Swarm vs Sequential Pipeline**: Should @retriever, @citer, @qa-answerer run in parallel (swarm) or sequence? **Decision deferred**: v1 uses sequence (Orchestrator orchestrates); v2 explores parallel + async merging per AGENTS.md §Agent Teams.

---

## **CONCRETE IMPLEMENTATION ROADMAP (PHASE 3.1 + 3.2 CANDIDATES)**

### **Immediate Phase 3.1 Builds (General-Purpose, Reusable)**
1. `.claude/agents/retriever.md` — Document retrieval specialist
2. `.claude/agents/citer.md` — Citation mapper
3. `.claude/agents/verifier.md` — Citation verification
4. `.claude/skills/regulation-ingest/` — Domain doc parsing + metadata
5. `.claude/skills/citation-verify/` — Citation format + page validation
6. `.claude/skills/evidence-bundle/` — Source aggregation + footnote generation
7. `.claude/skills/domain-tuning/` — Glossary + taxonomy injection
8. `.claude/hooks/scripts/citation_format_guard.py` — PreToolUse citation validation
9. `.claude/hooks/scripts/source_freeze_on_fetch.py` — PostToolUse immutable source caching
10. `.claude/hooks/scripts/citation_audit_log.py` — Audit trail for all citations

### **Phase 3.2 Builds (QA-Specific Orchestration)**
1. `.claude/commands/qa-ask.md` — Entry point slash command
2. `.claude/commands/reg-ingest.md` — Batch regulation ingestion
3. `.claude/commands/trend-digest.md` — Trend aggregation
4. `workflow-qa-citation.md` — Full workflow: Research→Planning→Implementation
5. `.claude/state/qa-state.yaml` — QA workflow SOT
6. Extended glossary.yaml with regulatory terms (from translator pattern)

---

**All components inherit CLAUDE.md Absolute Criteria 1-3 (Quality > Speed, SOT, CCP) + DNA inheritance from parent workflow.**
