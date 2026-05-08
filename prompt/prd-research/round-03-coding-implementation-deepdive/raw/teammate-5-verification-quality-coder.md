---
type: raw
round: round-03
teammate-id: 5
teammate-role: verification-quality-coder
agent-id: a1acd8804ff6518a5
created: 2026-04-27
axis-name: coding-implementation
assumption-axis: "Framework Branch 4.1+4.2 결합 — Strict (4.1) vs Selective (4.2) verification. 5개 신규 검증기(Citation Faithfulness/Source Existence/Quote-in-Context/Self-Consistency/Adversarial Reviewer) 설계."
original-prompt-ref: ../00-context/teammate-config.md#teammate-5--verification--quality-coder
sources-count: 5  # Nature, PMC, arXiv 등 환각 인용 연구
local-execution-conflict: true
local-execution-note: "Quote-in-Context Verifier (다른 모델 패밀리 권장 — Ollama 옵션 LOCAL-OK)는 LOCAL-PARTIAL. 결정적 Python 검증기 LOCAL-OK. fact-checker 기존 web 접근은 본 도메인에서는 로컬 PDF 캐시로 repoint 권장."
local-execution-tag-counts:
  ok: 5
  partial: 1
  blocked: 0
preservation-rule: 변경 금지. teammate 원문 그대로.
usage:
  total-tokens: 45285
  tool-uses: 8
  duration-ms: 119269
---

# Verification & Quality Coder — Branch 4.1+4.2 Analysis

## 1. Existing validators reuse map

The repo has a mature P1/L0-L2 stack. Mapping to QA-citation needs:

| Existing asset | Path | Reuse for QA citation? |
|---|---|---|
| **L0 Anti-Skip** (`validate_step_output`) | `_context_lib.py` via `validate_pacs.py --check-l0` | **Direct reuse** — confirms drafted answer file exists, ≥100B, non-blank. |
| **L1 Verification Gate** (semantic self-check) | `verification-logs/step-N-verify.md` pattern | **Direct reuse** — the answerer's self-check that every claim in its draft has a `[trace:...]` marker. |
| **L1.5 pACS** (`validate_pacs.py`, PA1-PA7) | `.claude/hooks/scripts/validate_pacs.py` | **Direct reuse** — F/C/L scoring on draft answer; PA7 RED<50 forces rework. |
| **L2 @reviewer** (adversarial) | `.claude/agents/reviewer.md` | **Extend** — already does Pre-mortem + min-1-issue + independent pACS. Add a citation-flaws lens. |
| **@fact-checker** | `.claude/agents/fact-checker.md` | **Extend** — already claim-by-claim with WebSearch. Repoint to the local PDF cache for QA, since web is **[LOCAL-BLOCKED]** for confidential regs. |
| **Cross-Step Traceability** (`validate_traceability.py`, CT1-CT5) | `.claude/hooks/scripts/validate_traceability.py` | **Direct reuse** — `[trace:source-pdf:page-N:bbox-id]` markers, CT5 forward-ref ban. |
| **Translation P1** (`validate_translation.py`, T1-T9) | `.claude/hooks/scripts/validate_translation.py` | **Direct reuse** for KO output; already requires Review verdict=PASS upstream. |
| **Retry Budget** (`validate_retry_budget.py`, RB1-RB3) | `.claude/hooks/scripts/validate_retry_budget.py` | **Direct reuse** — bounds verifier-loop divergence. |
| **Domain Knowledge** (`validate_domain_knowledge.py`, DK1-DK7) | `.claude/hooks/scripts/validate_domain_knowledge.py` | **Reuse** — model regulation taxonomy (CFR titles, ICH sections) as `domain-knowledge.yaml`. |
| **Output Secret Filter** | `.claude/hooks/scripts/output_secret_filter.py` | Reuse for accidental PHI/PII leaks. |

**New validators required**: Citation Faithfulness (bbox-OCR equality), Source Existence (SHA-256 cache), Quote-in-Context (semantic), Self-Consistency (N-draft overlap).

## 2. Strict (4.1) vs Selective (4.2) per task

| Task | Mode | Justification — failure mode prevented |
|---|---|---|
| Regulation ingestion (parse+chunk+embed) | **Strict** (one-shot, then cached) | Wrong page numbers in chunk metadata silently corrupt every downstream citation. Verify once, hard. SHA-256 + page-image roundtrip + chunk-bbox sanity. |
| Retrieval (top-k) | **Selective** | Wrong chunk only causes a bad draft, which downstream citation verifiers catch. Sample 1-in-N with recall@k spot checks. |
| Answer drafting | **Selective** (pACS only) | Drafts are intermediate; the binding artifact is the cited answer. PA7 RED<50 already forces rework. |
| Citation insertion | **Strict** | The user's career risk lives here. Every `[cite:doc:page:bbox]` must be machine-verifiable. |
| Citation verification (bbox→quote) | **Strict, deterministic** | This **is** the dominant quality metric. No LLM judgment — OCR + normalized equality. |
| Trend digest (web research) | **Selective**, downgraded | Lower stakes; mark `Unable-to-Verify` aggressively. Web is **[LOCAL-PARTIAL]**. |
| Translation to KO | **Strict** structurally (T1-T9 already), **selective** semantically | T6/T7 (heading + code-block parity) are deterministic. Semantic equivalence sampled. |

## 3. New verifier designs

### A. Citation Faithfulness Verifier — **[LOCAL-OK]**
**Pattern**: Deterministic Python hook. **Premise**: A citation `[cite:doc.pdf:p.42:bbox=(x1,y1,x2,y2)]` is faithful iff OCR(crop(page_image, bbox)) ≈ quoted_text after normalization.
```python
def verify_citation(cite, evidence_cache):
    pdf_path = evidence_cache[cite.doc_sha256]
    img = render_page(pdf_path, cite.page_num, dpi=300)
    crop = img.crop(cite.bbox)
    ocr_text = tesseract(crop)              # local Tesseract
    return normalize(ocr_text) == normalize(cite.quote) \
        or levenshtein_ratio(...) >= 0.97
```
**Tradeoff**: OCR errors on poor scans → false FAIL. **Limitation**: Cannot judge whether quote is in-context. **Counter-evidence handling**: <0.97 → FAIL, log diff. Stored in `citation-logs/step-N-cite.md`, validated by new `validate_citations.py` (CF1 bbox parses, CF2 page exists, CF3 OCR ≥ threshold, CF4 quote nonempty, CF5 SHA matches cache).

### B. Source Existence Verifier — **[LOCAL-OK]**
Hash the cited PDF, compare to `evidence-cache/manifest.json`. Trivial, deterministic, prevents the **"correct citation to a wrong-version document"** failure (e.g., 21 CFR 211 1998 vs 2024 revision).

### C. Quote-in-Context Verifier — **[LOCAL-PARTIAL]**
**Pattern**: Sub-agent (extend `fact-checker.md`) reads `crop ± 2 paragraphs` and the answer's claim, asks: *"Does this passage support claim X under regulatory-reading conventions (no negation flip, no scope-narrowing word dropped)?"* **Premise**: Verbatim quotes can be true-but-misleading. **Tradeoff**: LLM judgment, so stochastic. Mitigated by N=3 majority. **Limitation**: Same model family blind spots (correlated errors). Run on a different model when possible — **[LOCAL-PARTIAL]** since local Llama/Qwen reduces but doesn't eliminate correlation.

### D. Self-Consistency Verifier — **[LOCAL-OK]**
Draft the answer N=3 times at temperature ≥ 0.5 against the same retrieval set. Compute Jaccard over `(doc_sha, page, section_id)` tuples. **Premise**: Stable citations are more likely correct. Threshold: overlap ≥ 0.7. **Limitation**: Punishes legitimately diverse-but-correct citations; correlated hallucination still passes. Best as a **soft** signal feeding pACS C-dimension, not a hard gate.

### E. Adversarial Reviewer for Citations — **[LOCAL-OK]**
Extend `reviewer.md` Step 4 with a **Citation Adversary lens**: "If one citation is fabricated, which is it?" "If a section number is plausible-but-wrong, where?" Score adds dimension **A (Attestability)** alongside F/C/L. Reuse `validate_review.py` R1-R5; add R6 (citation-issue table ≥ 1 row).

## 4. Cost / latency realism

Per answer, with full stack:
- Draft: ~3K in / 1.5K out tokens.
- Self-consistency × 3: ~4.5K out × 3.
- Reviewer (Opus, isolated worktree): ~10K in / 3K out.
- Quote-in-context (per citation, ~5 cites/answer): 5 × ~2K = 10K in / 2.5K out.
- Citation Faithfulness + Source Existence: deterministic Python, **0 tokens**, ~1-2s/citation locally.

Order-of-magnitude: **40-60K tokens, ~60-120s wall-clock**. Acceptable for async staff work.

**Verifier-loop divergence**: When @reviewer FAIL → answerer rewrites → @reviewer FAILs differently. Existing `validate_retry_budget.py` (RB3, max 10 default / 15 ULW) bounds it. After exhaustion: surface the disagreement as a typed error to the human, never auto-PASS — the user's supervisor risk demands explicit escalation.

## 5. Hallucination failure modes specific to regulations (≥5)

1. **Fabricated section numbers** — plausible-format but nonexistent (e.g., "21 CFR §211.196" doesn't exist; §211.194 does). Caught by **Source Existence + Citation Faithfulness**.
2. **Right document, wrong section** — Mata v. Avianca pattern transposed: real CFR title, invented subsection. Caught by **bbox-OCR equality**.
3. **Right section, superseded version** — citing 1998 text of a 2024-revised regulation. Caught by **SHA-256 manifest** (Verifier B).
4. **Verbatim-but-out-of-context** — quote is exact but precedes a "shall not" clause two lines down. Caught only by **Quote-in-Context Verifier (C)**, not B or A.
5. **Negation flip in paraphrase** — answer paraphrases "permitted unless X" as "permitted if X". Caught by Quote-in-Context + Adversarial Reviewer.
6. **Cross-jurisdiction confusion** — citing FDA cGMP wording when the question is about EU GMP Annex 1. Caught by domain-knowledge.yaml (DK4 reference integrity).
7. **Composite citation** — quote stitched from two non-adjacent paragraphs presented as one. Caught by **bbox singularity** check (CF1 bbox count == 1).
8. **Plausible-but-fictional guideline** ("ICH Q14 §3.2.1.7" when Q14 has no such depth). Caught by **DK domain taxonomy** + Source Existence.

Per [Nature's analysis](https://www.nature.com/articles/d41586-026-00969-z) and [the topic-familiarity study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12658395/), 19.9% of GPT-4o-generated citations in some regimes are fully fabricated — partial-attribute matching is insufficient; only **comprehensive cross-verification** (doc + page + bbox + quote together) reliably catches it.

## 6. Reverse check (~100 words)

The biggest blind spot is **correlated error**: Quote-in-Context Verifier (C) and the answerer share architecture/training data, so they fail together on the same regulatory misreading. Mitigate with a different local model family for verifier C. Second risk: **verbatim-but-misleading** passes Verifier A trivially — this is exactly the failure C is meant to catch, but if C has low recall, the system gives a "verified" badge to a misleading answer, which is **worse than no badge** (false confidence harms the supervisor-facing user more than uncertainty would). Third: Self-Consistency rewards **shared prior**, not truth. Recommend never showing a green check; show citation-by-citation evidence and a quantified confidence with explicit limitations.

## 7. Parking lot

- **Different-model-family verifier**: route Quote-in-Context to local Qwen/Llama vs Claude answerer to break correlated errors. **[LOCAL-OK]** with Ollama.
- **Counterfactual verifier**: ask "what would this regulation say if X were prohibited?" and check the cited passage doesn't match — guards negation flips.
- **PDF integrity hook** at ingestion: detect digital vs scanned, route scans through OCR-with-confidence and tag low-confidence chunks as non-citable.
- **Audit trail SOT**: every answer carries a JSON sidecar (`answer.audit.json`) with all verifier outputs, hashes, retry counts — required for QA defensibility under audit.
- **No-green-badge UI principle**: surface verification *evidence*, not a binary stamp. Document this in user manual.
- New scripts: `validate_citations.py` (CF1-CF5), `validate_self_consistency.py`, `validate_source_cache.py` — follow `validate_traceability.py` shape (deterministic, JSON to stdout, exit 0/1).

**Key file paths**:
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/agents/reviewer.md` (extend with citation lens)
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/agents/fact-checker.md` (extend, repoint to local cache)
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/hooks/scripts/validate_traceability.py` (template for new validators)
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/hooks/scripts/validate_retry_budget.py` (already bounds divergence)
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/docs/protocols/quality-gates.md` (4-layer architecture spec)

Sources:
- [Hallucinated citations are polluting the scientific literature — Nature](https://www.nature.com/articles/d41586-026-00969-z)
- [Influence of Topic Familiarity and Prompt Specificity on Citation Fabrication — PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12658395/)
- [Where Fake Citations Are Made: Tracing Field-Level Hallucination — arXiv](https://arxiv.org/html/2604.18880)
- [Why Ghost References Still Haunt Us in 2025](https://aarontay.substack.com/p/why-ghost-references-still-haunt)
- [Do Deployment Constraints Make LLMs Hallucinate Citations?](https://arxiv.org/html/2603.07287v1)
