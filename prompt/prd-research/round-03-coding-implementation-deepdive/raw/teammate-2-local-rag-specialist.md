---
type: raw
round: round-03
teammate-id: 2
teammate-role: local-rag-specialist
agent-id: ae01449c9adf894c1
created: 2026-04-27
axis-name: coding-implementation
assumption-axis: "Domain-critical NEW branch — Local RAG / Regulatory Document Ingestion. PDF parsing, chunking, embedding, vector store, hybrid retrieval, reranker, structured metadata, update/versioning, Claude Code integration."
original-prompt-ref: ../00-context/teammate-config.md#teammate-2--local-rag-specialist-도메인-임계--framework-외
sources-count: 0
local-execution-conflict: true
local-execution-note: "OpenAI/Voyage/Cohere embeddings + Pinecone/Weaviate Cloud + Adobe PDF Extract API ❌LOCAL-BLOCKED 식별 — 권고에서 강제 배제. 권장 스택은 모두 ✅LOCAL-OK."
local-execution-tag-counts:
  ok: 12
  partial: 0
  blocked: 4
preservation-rule: 변경 금지. teammate 원문 그대로.
usage:
  total-tokens: 21834
  tool-uses: 0
  duration-ms: 55567
---

# Local RAG / Regulatory Document Ingestion — Investigation Report

## 1. Recommended Local RAG Stack

| Layer | Choice | Justification | Tag |
|---|---|---|---|
| **PDF parsing** | **Docling** (primary) + **PyMuPDF** (fallback for plain text) | Docling preserves reading order, tables (TableFormer), and emits structured JSON with bbox+page; PyMuPDF is fast for clean digital PDFs | LOCAL-OK |
| **OCR (scanned regs)** | **Tesseract 5** + **PaddleOCR** for Korean | Tesseract has acceptable English/Korean (`kor` traineddata); PaddleOCR's `korean_PP-OCRv3` outperforms on dense Hangul | LOCAL-OK |
| **Chunking** | **Hierarchical, structure-aware** (chapter → article → clause), with overlap only at clause boundaries | Regulatory citations require atomic articles to remain whole; cross-references (e.g., "제5조 제2항") must stay in the same chunk as their anchor | LOCAL-OK |
| **Embeddings** | **BGE-M3** (BAAI) via `sentence-transformers` or `llama.cpp` | Multilingual (KO+EN), 8192 ctx, supports dense + sparse + ColBERT-style multi-vector in one model — uniquely suited for regulatory hybrid search | LOCAL-OK |
| **Vector store** | **LanceDB** (primary) or **Qdrant local** | LanceDB: zero-server, columnar on-disk, native hybrid (BM25 via `tantivy` + vector), arbitrary metadata filters, versioned datasets (built on Lance format) | LOCAL-OK |
| **Reranker** | **BGE-reranker-v2-m3** (cross-encoder) | Multilingual cross-encoder, reranks top-50 to top-5 with markedly higher precision; critical when an answer hinges on one clause | LOCAL-OK |
| **Sparse fusion** | **BM25** via LanceDB FTS or `rank_bm25` + RRF | Regulations have many rare exact tokens (article numbers, drug names, act titles) where dense alone underperforms | LOCAL-OK |
| **Structured metadata** | Hand-curated YAML manifest per document + Docling-extracted section tree | `{jurisdiction, doc_id, version, effective_date, supersedes, language}` enforced at ingest | LOCAL-OK |
| **Orchestration** | **Standalone Python CLI** (`rag_query.py`) invoked via Bash from Claude Code, returning JSON of `{quote, page, doc_id, section}` | Cleanest separation: deterministic retrieval outside the LLM loop, Claude reads the JSON and cites | LOCAL-OK |

## 2. Alternatives Matrix

### PDF Parsing
| Option | Layout | Tables | Page# | OCR | Tag | Failure mode |
|---|---|---|---|---|---|---|
| **Docling** (IBM) | Strong | TableFormer | Yes | via Tesseract | LOCAL-OK | Slow on 1000-page PDFs; Korean reading order can break in 2-column |
| **PyMuPDF/fitz** | Basic blocks | Heuristic | Yes | No (needs Tesseract) | LOCAL-OK | Loses table structure; merges multi-column |
| **pdfplumber** | Decent | Good for ruled tables | Yes | No | LOCAL-OK | Slow; brittle on borderless tables |
| **unstructured.io** | OK | OK | Yes | Optional | LOCAL-OK (open source) / LOCAL-PARTIAL (hosted API) | Heavy deps; quality varies wildly by `strategy` |
| **marker** | Strong (LLM-assisted optional) | Good | Yes | Built-in | LOCAL-OK | GPU strongly recommended; LLM-assist mode is LOCAL-PARTIAL |
| **MinerU** | Strong on academic/regulatory | Good | Yes | Built-in | LOCAL-OK | Heavy model downloads; CN/EN tuned, KO secondary |
| **Adobe PDF Extract API** | Excellent | Excellent | Yes | Yes | **LOCAL-BLOCKED** | Cloud-only, ToS forbids regulated/PII content uploads in many cases |

### Embeddings
| Option | KO+EN | Tag | Note |
|---|---|---|---|
| **BGE-M3** | Strong | LOCAL-OK | Recommended; dense+sparse+multi-vector |
| **multilingual-e5-large** | Strong | LOCAL-OK | Smaller, dense only |
| **nomic-embed-text-v1.5** | EN-strong, KO-weak | LOCAL-OK | Not recommended for Korean regs |
| **OpenAI text-embedding-3-large** | Strong | LOCAL-BLOCKED (data leaves machine) | Quality high but violates local invariant |
| **Voyage voyage-3** | Strong | LOCAL-BLOCKED | Same |

### Vector Store
| Option | Hybrid | Metadata filter | Persistence | Tag |
|---|---|---|---|---|
| **LanceDB** | Yes (FTS+vec) | Rich | Columnar files | LOCAL-OK |
| **Qdrant local** | Yes (sparse+dense) | Rich payload filters | RocksDB | LOCAL-OK |
| **Chroma local** | Limited (vector-first) | Basic | DuckDB+Parquet | LOCAL-OK |
| **SQLite-vec** | Manual BM25 join | Via SQL | Single file | LOCAL-OK |
| **DuckDB + VSS** | Yes | SQL native | Single file | LOCAL-OK |
| **FAISS on disk** | No (vec only) | None native | Index files | LOCAL-OK |
| **Pinecone / Weaviate Cloud** | Yes | Yes | Cloud | LOCAL-BLOCKED |

## 3. Top 3 Failure Modes (regulatory-specific)

1. **Cross-reference shattering.** A clause like "제5조의 규정에 따라" only makes sense if Article 5 is co-retrievable. Naive 512-token chunking severs the anchor from the reference, and the agent confidently cites the wrong article. **Mitigation**: hierarchical chunking + parent-document retrieval (return the clause *plus* its referenced article when a citation pattern is detected).
2. **Page-number drift on OCR'd or scanned regulations.** Korean ministry PDFs are frequently scanned, with cover pages, blank pages, and printed page numbers that differ from PDF page indices. Citing "p. 12" when the printed regulation page is 8 is a credibility-destroying error. **Mitigation**: capture *both* `pdf_page` and `printed_page` (parsed from header/footer regex) in metadata; cite the printed one to the supervisor.
3. **Superseded-version contamination.** When a regulation is amended, both versions sit in the corpus and dense retrieval has no time-awareness. The agent quotes a repealed clause. **Mitigation**: enforce `effective_date` + `supersedes` metadata; default query filter `effective_date <= today AND superseded_by IS NULL`; a "frozen snapshot ID" per answer for reproducibility.

## 4. Open Questions (≤4)

1. **Jurisdiction & language mix?** Korean MFDS / KFDA, ICH (English), FDA (English), EMA — the proportion drives OCR config and embedding model sizing. *Assumption to confirm: pharma/medical-device QA, primarily Korean with English ICH overlay.*
2. **Are source PDFs digitally-native or scanned?** Determines whether OCR is core path or fallback. (Korean ministry "정오표" amendments are often scanned reissues.)
3. **Citation granularity required by supervisor?** Document+page is minimum; document+page+article+clause is ideal. Affects chunking + metadata schema depth.
4. **Update cadence and provenance trail?** Manual download vs scheduled crawl of `law.go.kr` / MFDS portals; how strict is the audit trail (do you need to prove "on 2026-04-27 the active version was X")?

## 5. Reverse-Check Findings

- **Login-gated portals** (some KFDA technical guidance) — local RAG cannot bypass; treat as out-of-scope, ingest manually.
- **Hangul OCR** quality drops on mixed-Hanja old regs; PaddleOCR + manual review queue is realistic.
- **KO query → EN doc retrieval** (e.g., asking in Korean about ICH Q9): BGE-M3 handles this; monolingual embeddings will silently fail.
- **Verification of cited page**: add a post-retrieval check — agent re-reads the cited page span via PyMuPDF and confirms the quoted sentence appears verbatim. Cheap, prevents hallucinated quotes.

## 6. Parking Lot

- **MCP server vs Bash-CLI** for Claude Code integration: MCP gives streaming + structured tool calls but adds a process boundary; Bash-CLI is dead-simple and easier to debug. Decide after stack is wired.
- **GraphRAG / structure-aware KG** (Docling section tree → Neo4j or NetworkX): valuable for "list all clauses that reference Article 5" queries, but premature before baseline hybrid RAG is measured.
- **Token budget**: at ~6 retrieved chunks × ~800 tokens + reranker preamble, expect 6-8k tokens per query into Claude Code — fits comfortably in 1M context but watch cumulative cost across multi-turn supervisor sessions.
- **Snapshot reproducibility**: store `{query, retrieved_chunk_ids, doc_versions, model_hashes, timestamp}` per answer in a local SQLite ledger so any past answer can be re-derived.
- **Evaluation harness** (deferred): a small gold set of supervisor questions with known-correct citations, scored automatically — mandatory before declaring the system trustworthy.
