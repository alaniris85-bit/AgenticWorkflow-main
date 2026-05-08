---
type: distilled
round: round-03
teammate-id: 2
teammate-role: local-rag-specialist
source-raw: ../raw/teammate-2-local-rag-specialist.md
distillation-method: "원문의 결론·핵심 표·Top-N·파킹로트만 추출. 새로운 종합·해석 없음."
distilled-by: claude-opus-4-7
created: 2026-04-27
axis-name: coding-implementation
local-execution-conflict: true
local-execution-note: "권장 스택 100% LOCAL-OK. Adobe API + OpenAI/Voyage embeddings + Pinecone/Weaviate Cloud는 ❌LOCAL-BLOCKED 식별만 (권고에서 강제 배제). raw에서 상속."
local-execution-tag-counts:
  ok: 12
  partial: 0
  blocked: 4
---

# Teammate 2 — Local RAG Specialist (Distilled)

> ⚠️ **요약 한정**: 원문은 [raw/teammate-2-local-rag-specialist.md](../raw/teammate-2-local-rag-specialist.md).

## 핵심 결론

**100% 로컬 RAG 스택 권고**: Docling+PyMuPDF / Tesseract+PaddleOCR(korean) / 계층형 청킹 / BGE-M3 / LanceDB / BGE-reranker-v2-m3. Bash CLI 호출이 Claude Code 통합으로 가장 깨끗 (MCP는 보류).

## 권장 스택 (원문 §1)

| 레이어 | 선택 | 🏷️ |
|---|---|---|
| PDF 파싱 | **Docling** (주) + **PyMuPDF** (보조) | LOCAL-OK |
| OCR | **Tesseract 5** + **PaddleOCR korean_PP-OCRv3** | LOCAL-OK |
| 청킹 | **계층형 (장→조→항)** + 교차참조 anchor 보존 | LOCAL-OK |
| 임베딩 | **BGE-M3** (KO+EN, dense+sparse+ColBERT) | LOCAL-OK |
| 벡터DB | **LanceDB** (주) 또는 **Qdrant local** | LOCAL-OK |
| 리랭커 | **BGE-reranker-v2-m3** | LOCAL-OK |
| 스파스 융합 | BM25 (LanceDB FTS) + RRF | LOCAL-OK |
| 메타데이터 | YAML manifest `{jurisdiction, doc_id, version, effective_date, supersedes, language}` | LOCAL-OK |
| Claude 통합 | **Bash CLI** (`rag_query.py`) → JSON 반환 | LOCAL-OK |

## 대안 비교 (원문 §2 — 핵심)

**PDF 파싱 ❌**: Adobe PDF Extract API
**임베딩 ❌**: OpenAI text-embedding-3-large, Voyage voyage-3
**벡터DB ❌**: Pinecone, Weaviate Cloud

## 도메인 특화 Top 3 실패 모드 (원문 §3)

1. **Cross-reference shattering** — "제5조의 규정에 따라" anchor 분리. Mitigation: 계층 청킹 + parent-document retrieval.
2. **Page-number drift** — 한국 부처 PDF 인쇄 페이지 vs PDF 페이지 인덱스 불일치. Mitigation: `pdf_page` + `printed_page` 둘 다 메타데이터; 인용 시 printed.
3. **Superseded-version contamination** — 개정 양쪽이 코퍼스에 공존. Mitigation: `effective_date` 필터 + 답변별 frozen snapshot ID.

## 사용자 결정 변수 (원문 §4 — 4개)

1. 관할·언어 비율 (KO MFDS / EN ICH 등)
2. 디지털 vs 스캔 PDF 비율
3. 인용 정밀도 (doc+page 최소 / +article+clause 이상적)
4. 업데이트 cadence + 감사 trail 강도

## Reverse Check (원문 §5)

- 로그인 게이트 포털 — 우회 불가, 수동 인입 처리
- Hangul OCR 한자 혼용 옛 규정 정확도 ↓
- KO 질의 → EN 문서 retrieval — BGE-M3가 처리, monolingual 모델은 silent fail
- 인용 페이지 검증: agent가 PyMuPDF로 cited page 재독해 verbatim 확인 (저비용)

## 파킹 로트 (원문 §6)

- MCP 서버 vs Bash CLI (디버그 단순성으로 후자 권고)
- GraphRAG / 구조 인식 KG (baseline 측정 후 결정)
- 토큰 예산 6 청크 × ~800 토큰 + 리랭커 → 6-8K/질의
- Snapshot 재현성: SQLite 원장(`{query, retrieved_chunk_ids, doc_versions, model_hashes, timestamp}`)
- 평가 harness (deferred) — 골든 supervisor 질문 + 자동 채점, 신뢰성 선언 전 필수
