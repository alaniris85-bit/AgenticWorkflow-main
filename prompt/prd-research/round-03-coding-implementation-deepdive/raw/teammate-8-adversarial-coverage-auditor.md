---
type: raw
round: round-03
teammate-id: 8
teammate-role: adversarial-coverage-auditor
agent-id: a67c6d97b31cc188e
created: 2026-04-27
axis-name: coding-implementation
assumption-axis: "Reverse-check NEW branch — Adversarial coverage gap audit. 다른 7 teammate가 다루지 않은 영역 식별 (운영/보안/컴플라이언스/예산/관측성 등)."
original-prompt-ref: ../00-context/teammate-config.md#teammate-8--adversarial-coverage-gap-auditor-역방향-점검--framework-phase-4-별도-teammate화
sources-count: 0
local-execution-conflict: true
local-execution-note: "G1 (API egress) + G17 (PIPA/약사법) 2개 갭이 anchor ② 직접 충돌 — Q-σ/Q-λ 사용자 답변 필수. G2 (PDF 라이선싱) + G18 (pip 공급망) + G16 (백업)는 LOCAL-OK 영역의 갭."
local-execution-tag-counts:
  ok: 0  # adversarial 갭 식별이라 LOCAL 태그 카운트 부적용
  partial: 0
  blocked: 0
preservation-rule: 변경 금지. teammate 원문 그대로.
usage:
  total-tokens: 34206
  tool-uses: 10
  duration-ms: 126858
---

# Adversarial Coverage-Gap Audit — QA-Domain Personal Staff Agentic Workflow

**Audit basis**: Repo has zero existing RAG/PDF/citation/regulation infra. `output_secret_filter.py` covers cloud/VCS tokens only — no PII/PHI/regulation-IP patterns. No `.claude/skills/telegram*` in-repo (only harness-level `telegram:configure`); the supervisor-Slack/Telegram path is therefore unbuilt. `settings.json` denies a handful of bash patterns; nothing prevents `pip install` of malicious wheels, nothing audits outbound Anthropic API payloads.

## 1. Identified Gaps (ranked)

### HIGH severity

**G1. Confidential-question egress to Anthropic API** [LOCAL-PARTIAL]
The supervisor's question itself ("does our unannounced product X meet 21 CFR 211.166?") is the leak surface, not just the answer. Every Claude tool call ships question text + retrieved regulation excerpt + internal SOP context to api.anthropic.com. `output_secret_filter.py` is post-hoc and runs on tool *output*, not on what we *send*. PRD must spec a **pre-API egress redactor** + a documented data-processing posture (Anthropic ZDR/PII flags, no-train assertions, log retention).
*PRD section*: §Security/Data-Handling — "API egress contract."

**G2. Regulation PDF licensing & redistribution** [LOCAL-OK]
KFDA, ICH, FDA-public docs are usually OK; ISO/IEC, USP, ASTM, AAMI, PIC/S guides are **paid and per-seat**. Embedding them into a vector DB is arguably a derivative work. If the user later hands the system to a colleague, that's redistribution. PRD must define "ingestible vs reference-only" tiers and a per-doc license registry.
*PRD section*: §Corpus Governance.

**G3. Regulation lifecycle & effective-date arithmetic**
A regulation can be "issued but not yet effective," "effective with transition period," "amended," "repealed but still applies to pre-amendment events." A naive RAG returns the latest text and silently drops the old one — wrong for audits of past events. PRD must require **temporal corpus** (each chunk tagged `valid_from`/`valid_to`/`supersedes`) and the query must carry an "as-of date."
*PRD section*: §Knowledge-Base Schema.

**G4. Authority hierarchy & conflict resolution**
Statute > regulation > guidance > FAQ > industry interpretation. RAG by cosine similarity ignores this. If the FAQ is more verbose, it wins retrieval but loses authority. PRD must encode an **authority rank field** and the answer composer must prefer higher rank, then surface lower-rank as "supporting/non-binding."
*PRD section*: §Answer Composition Rules.

**G5. "I don't know" UX & abstention contract**
The biggest failure mode is a confident wrong cite. PRD must define a **refusal protocol**: explicit thresholds (citation confidence < X, retrieval coverage < Y), a templated "out-of-corpus" reply, and a logged abstention so the user can decide to escalate to web/legal. Without this, the system will bluff.
*PRD section*: §Failure Communication.

**G6. Eval set / regression suite for citations**
The user has no way to know the system is safe to rely on. Need a **golden set** of past supervisor questions with known-good page citations, plus a CI-style nightly run that fails on citation drift after corpus updates. `query_workflow.py` is workflow observability, not answer-quality eval.
*PRD section*: §Quality Assurance & Eval.

**G7. Bootstrap on a fresh Mac (Apple Silicon vs Intel)** [LOCAL-OK]
No installer documented. Local embeddings (e.g., bge-m3, multilingual-e5) need MPS/Metal on M-series, fall back to CPU on Intel — 10× slower. PDF page rendering needs `poppler` via Homebrew. Vector DB choice (Chroma/LanceDB/Qdrant) has different `pip` vs Rust toolchain demands. PRD must spec **single-command bootstrap** (`uv` lockfile, `brew bundle`, model pre-download with checksum), Python pin (3.11/3.12), and Rosetta caveat.
*PRD section*: §Operations / Bootstrap.

### MEDIUM severity

**G8. Resource ceiling on the user's Mac** [LOCAL-PARTIAL]
A 5,000-page regulatory corpus with a 1024-dim embedding ≈ 20–80 MB index, but **page-image cache** (for visual citation verification) explodes to multi-GB. Embedding model (bge-m3 ~2.3 GB) + reranker (~600 MB) + Claude Code's own RAM + Chrome = 16 GB Macs choke. PRD needs explicit RAM/disk budgets, headroom checks at boot, and a "lite mode" toggle.
*PRD section*: §Performance Budget.

**G9. Multilingual roundtrip drift (KO ↔ EN)**
KFDA regulation in KO + ICH in EN + supervisor question in KO + answer in KO with EN citation. Translator subagent introduces semantic drift on terms like 적합성/유효성/검증 vs validity/verification/validation. PRD needs a **frozen QA-domain glossary** (extending `translations/glossary.yaml`), a back-translation check, and a rule: **never translate the cited quote — keep verbatim in source language with translation footnote.**
*PRD section*: §Multilingual Protocol.

**G10. Stale-cache detection**
Regulations get amended without RSS. PRD must spec a **freshness probe** (per-source heuristic: KFDA 알림마당 RSS, FDA Federal Register API, ICH workplan page) with a "last-checked" badge on every answer. Without this, the user cites a repealed clause.
*PRD section*: §Corpus Freshness.

**G11. Per-query trace & post-hoc forensics**
"Why did the system cite §211.166 instead of §211.165 three weeks ago?" needs a frozen artifact: question, retrieval candidates with scores, reranker output, prompt sent to Claude, raw response, post-filters. `query_workflow.py` doesn't capture this. PRD must spec **immutable Q&A trace records** (one JSONL per Q&A, content-hashed).
*PRD section*: §Observability.

**G12. Cost & quota under verifier loops**
L0–L2 quality gates + reviewer + fact-checker + retry budget = a single Q&A can cost 10–30× a naive call. At Claude Opus pricing, 50 questions/day = real money. PRD must spec **per-Q&A token cap, daily $ cap, graceful-degradation tier** (Opus → Sonnet on cap), and a transparent cost line in every answer.
*PRD section*: §Cost Governance.

**G13. Two regulations conflict / interpretation question**
"21 CFR vs EU GMP Annex 1 disagree on viable monitoring frequency." The system must not pick one; it must **surface the conflict explicitly with both citations** and flag "interpretation needed." PRD needs a conflict-detection step in the answer composer.
*PRD section*: §Answer Composition Rules.

**G14. Supervisor disagreement & feedback loop**
When the supervisor pushes back, that signal is gold. PRD must spec a **feedback capture path** ("mark answer wrong with reason") that flows into the eval set + reranker fine-tune candidate pool. Without it, the system never learns from its real users.
*PRD section*: §Feedback Loop.

**G15. Inbound channel — Slack/Telegram/email bridge**
The supervisor doesn't open Claude Code; they DM. The harness has `telegram:configure` skill; **no in-repo bridge from Telegram → workflow → answer → Telegram** exists. PRD must decide: is the channel Claude Code only (then the user manually relays), or do we build a forwarder? If forwarder: who authenticates the supervisor on Telegram?
*PRD section*: §UX Surface / Channels.

### LOW severity

**G16. Backup, machine swap, multi-Mac sync** [LOCAL-OK]
Index + cache + glossary + eval set + trace logs need a documented backup target (Time Machine? iCloud? Encrypted external?). Multi-Mac sync via iCloud breaks vector DB file-locks (LanceDB, SQLite-WAL). PRD must say: single-Mac primary, manual export bundle for swap.
*PRD section*: §Operations / Backup.

**G17. Privacy/compliance posture (PIPA/GDPR/HIPAA)** [LOCAL-PARTIAL]
If the user's company is pharma in KR, **PIPA + 약사법** apply to internal data; sending SOPs to Anthropic without a DPA may be a violation. PRD must include a written **company-policy gate**: explicit list of data classes allowed to leave the laptop, signed off by InfoSec.
*PRD section*: §Compliance.

**G18. Hook coverage gap — `pip install` & MCP server install**
`block_destructive_commands.py` doesn't block `pip install` of typo-squatted packages or arbitrary MCP servers fetching from npm. A QA staff system pulling a malicious embedding model is plausible. PRD: pinned hashes in `uv.lock`, MCP allow-list.
*PRD section*: §Supply-Chain Security.

**G19. Output integrity for audit (PDF/print)** [LOCAL-OK]
QA answers may need to be **filed**. A markdown chat reply isn't a record. PRD must spec a **PDF export with content-hash, timestamp, citation appendix** so the answer can survive an audit.
*PRD section*: §Output Artifacts.

**G20. Time/clock & timezone correctness**
"Effective on 2026-04-15 KST" vs the laptop's timezone vs the corpus's UTC stamps. Off-by-one on transition periods is a real legal risk. PRD: explicit timezone discipline, all dates stored as ISO-8601 with TZ.
*PRD section*: §Knowledge-Base Schema.

## 2. Top 5 Most-Likely-to-Be-Missed (rationale)

1. **G1 (API egress of confidential questions)** — RAG-focused teammates think about *retrieval* security; nobody owns *prompt egress*. Yet the question itself is often the most sensitive artifact. Will be embarrassing the first time IT audits outbound traffic.
2. **G3 (regulation lifecycle / as-of date)** — RAG stacks default to "latest text" semantics. QA work is often **retrospective** ("was our 2024 batch compliant under 2024 rules?"). A system that silently uses 2026 text to judge 2024 events is dangerously wrong while looking right.
3. **G4 (authority hierarchy)** — Cosine similarity has no concept of "binding force." This is the single hardest gap to detect from inside the build because answers will *look* correct.
4. **G5 ("I don't know" UX)** — Hallucination guards focus on detecting bad cites; almost nobody writes the *abstention contract*. Without it, the verifier loop will retry until it manufactures a plausible cite rather than refuse.
5. **G6 (eval set & golden citations)** — Teams ship and trust vibes. Without a golden set tied to past supervisor questions, no one can quantify drift after a corpus update or model swap. This is the gap that turns "it worked yesterday" into "we don't know when it broke."

## 3. Cross-Cutting Concerns

- **Compliance × RAG × State × Observability**: G1 + G2 + G11 + G17. A single coherent "data classification + retention + egress + audit" spine must run through every branch — not bolted on per-component.
- **Temporal correctness × RAG × Citation × Verifier**: G3 + G10 + G20. As-of dates, lifecycle tags, freshness probes, and TZ discipline must all agree, or the citation is misleading even when textually correct.
- **Quality gates × Cost × Abstention**: G5 + G12. Verifier retry budgets and "I don't know" thresholds are the same dial under different names. Treat them as one mechanism.
- **Multilingual × Citation × Authority**: G4 + G9. Translating a binding KO clause into EN for the supervisor's confirmation can flip authority rank if the EN paraphrase reads like guidance.

## 4. Questions the User Must Answer Before PRD Finalizes

1. **Industry domain?** (pharma GMP / medical device / cosmetics / food / semicon) — drives corpus, authority hierarchy, language mix.
2. **Is sending question text + SOP excerpts to Anthropic API approved by your company's InfoSec?** If no, we must architect a redactor or local-only LLM fallback.
3. **Channel reality**: do you talk to Claude Code directly, or does the supervisor reach you via Telegram/Slack/KakaoTalk/email and you relay? Should the system auto-respond on those channels?
4. **Retrospective queries (as-of date)**: do you ever need answers under historical rule versions? If yes, lifecycle tagging is a hard requirement, not nice-to-have.
5. **Daily/monthly token budget cap** in USD?
6. **Output format obligation**: do answers need to become filed records (PDF + hash + signature)?

## 5. Parking Lot (likely out-of-scope for v1)

- Fine-tuning the embedding model on QA-domain Korean/English bilingual corpus (G9 deep-fix).
- Auto-detecting regulation amendments via official RSS/API watchers (G10 active version).
- Multi-Mac sync via CRDT-aware vector DB (G16 deep-fix).
- Voice input from the supervisor (channel × multilingual × privacy stack — too many open ends).
- Anthropic batch API for nightly regression eval at lower cost (G6 + G12 optimization).
- Local-LLM fallback (Ollama + Qwen/Llama) as a privacy escape valve if G1/G17 force it (significant scope, defer to v2 unless InfoSec mandates).

---

**Files referenced**:
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/settings.json` (egress posture, deny rules)
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/hooks/scripts/output_secret_filter.py` (covers cloud tokens only — no PII/PHI/regulation-IP patterns; post-hoc not pre-egress)
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/hooks/scripts/query_workflow.py` (workflow observability, not per-Q&A trace)
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/translations/glossary.yaml` (extension target for QA-domain glossary)
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/skills/` (only `workflow-generator` and `doctoral-writing` — no RAG, no PDF, no telegram bridge in-repo)
