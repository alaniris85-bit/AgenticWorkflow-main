---
type: distilled
round: round-02
teammate-id: 4
teammate-role: integration-specialist
source-raw: ../raw/teammate-4-integration-specialist.md
distillation-method: "원문의 결론·핵심 표·Top-N·파킹로트만 추출. 새로운 종합·해석 없음."
distilled-by: claude-opus-4-7
created: 2026-04-27
axis-name: tech-theory
local-execution-conflict: true
local-execution-note: "10+개 ❌LOCAL-BLOCKED 도구 명시 (Naver Clova OCR / Pinecone / Voyage / Cohere / HyperCLOVA / Perma.cc / Google Vision / AWS Textract / OpenAI Embeddings / archive.org). 모두 권고에서 강제 배제."
local-execution-tag-counts:
  ok: 25
  partial: 12
  blocked: 10
---

# Teammate 4 — Integration Specialist (Distilled)

> ⚠️ **요약 한정**: 원문은 [raw/teammate-4-integration-specialist.md](../raw/teammate-4-integration-specialist.md).

## 핵심 결론

**Phase 1 → 2 → 3 단계 도입.** Phase 1: Branch 4.1 (Poppler+ripgrep+BM25+Playwright+pyhwp+Claude Code Max). Phase 2: PyMuPDF+Marker+Tesseract→Surya+ChromaDB+BGE-M3+monolith+lychee 선별. Phase 3: Ollama+Qwen2.5-7B (또는 EXAONE 라이선스 검토 후) 보조 LLM. **모든 ❌ 도구 절대 배제** — 매력적이라도 데이터 송출 = 시스템 정체성 위반.

## 양 진영 합의 — Top 10 필수 도구 (모두 ✅로컬OK)

1. **Poppler** (pdftotext, pdftoppm) — 텍스트·페이지 이미지
2. **PyMuPDF** — 텍스트+이미지+좌표 (페이지 캡쳐 강제 충족)
3. **ripgrep** — 1차 검색·디버깅
4. **BM25** (rank_bm25 / Tantivy) — Hybrid retrieval sparse 축
5. **Playwright** — 페이지 스크린샷·JS 렌더 사이트
6. **trafilatura** — HTML 본문 추출 (정확도 1위)
7. **pyhwp + hwpx** — MFDS HWP 처리 필수
8. **Tesseract** — 1차 OCR 기준선
9. **lychee** — 인용 링크 무결성 주기 검증
10. **monolith / SingleFile** — 인용 시점 페이지 영구 보존 (로컬)

## 도메인별 도구 정리 (원문 §A-G)

### A. PDF/문서 처리
- ✅로컬: PyMuPDF, pdfplumber, pdf2image, pyhwp/hwpx, GROBID(Docker)
- ⚠️부분로컬: Marker(LayoutLM 모델 다운로드), Docling(IBM), MinerU(macOS 까다로움), unstructured.io(hi-res)

### B. OCR
- ✅로컬: Tesseract 5, EasyOCR
- ⚠️부분로컬: Surya, PaddleOCR(macOS 빌드 이슈), PP-OCRv4 한글
- ❌클라우드: Naver Clova OCR (한글 SOTA지만 송출), Google Vision, AWS Textract

### C. Vector DB & 임베딩
- ✅로컬 DB: ChromaDB, Qdrant local, LanceDB, FAISS, Milvus standalone(Docker), Weaviate(Docker), pgvector
- ⚠️부분로컬 임베딩: BGE-M3 (다국어 8192 SOTA), multilingual-e5-large, KoE5, KoSimCSE, Nomic-embed
- ❌클라우드: Pinecone, Voyage AI, Cohere Embed

### D. 로컬 LLM (보조용)
- 런타임: Ollama(쉬움), MLX(Apple Silicon 최적화), llama.cpp, LM Studio, mlc-llm. vLLM은 macOS 부적합
- 모델: Qwen2.5-7B/14B(다국어 강), Llama 3.x, Gemma 3, Phi-4, EXAONE 3.5(한국어 SOTA, 라이선스 ⚠️), KULLM, Solar-mini
- ❌클라우드: HyperCLOVA X API
- **분업 패턴**: Claude=추론·합성·CCP / 로컬=임베딩·재랭크·OCR 후처리·태깅

### E. 웹 크롤링·스크린샷
- ✅로컬: Playwright, Puppeteer, Selenium, httpx+trafilatura, readability-lxml, wget/curl
- ⚠️부분로컬: browser-use (LLM 호출)
- MFDS·FDA·EMA: User-Agent 명시 + 1초 딜레이 + 캐시 + openFDA API 활용

### F. MCP 서버
- ✅로컬: filesystem, fetch, memory, sequential-thinking, git, sqlite, puppeteer→playwright
- ⚠️부분로컬: brave-search (API 호출, 사용자 데이터 송출 없음)
- **승격 임계점**: 주 5회 이상 호출되는 도메인 도구는 셸 스크립트 → MCP 서버로 승격

### G. 하이퍼링크 무결성
- ✅로컬: lychee, markdown-link-check, httpx, monolith, SingleFile
- ❌클라우드: archive.org Wayback (공개 자료 ⚠️ 예외 검토 필요), Perma.cc

## ❌ 배제 도구 (매력적이지만 송출 위험)

| 도구 | 매력 포인트 | 배제 이유 |
|------|------------|----------|
| Naver Clova OCR | 한글 OCR 국내 SOTA | 데이터 송출 |
| Google Vision OCR | 정확도 최상위 | 송출 |
| AWS Textract | 표 추출 강력 | 송출 |
| Pinecone | 운영 부담 0 | 임베딩 = 의미 송출 |
| Voyage AI Embeddings | MTEB 상위 | 송출 |
| Cohere Embed | 다국어 강함 | 송출 |
| Perma.cc | 학술 인용 표준 | 클라우드 저장 |
| HyperCLOVA X API | 한국어 LLM | 클라우드 |
| OpenAI Embeddings | 강력 | 송출 |
| archive.org Wayback | 영구 링크 | ⚠️ 공개 자료 한정 정책 결정 필요 |

## Branch 4.1 vs 4.2 충돌 5건

| # | 충돌 | 해소 방향 |
|---|------|---------|
| 1 | 페이지 캡쳐 도구 | 4.1 pdftoppm 1차, 4.2 PyMuPDF 좌표 필요 시 승격 |
| 2 | 의미 검색 vs BM25 | Hybrid retrieval (BM25 + dense, RRF 융합) |
| 3 | 로컬 LLM 도입 시점 | Phase 1 Claude 단독 → 측정 → Phase 3 Ollama |
| 4 | MCP 서버 vs 셸 | 재사용 빈도 임계점에서 승격 |
| 5 | HWP 처리 | pyhwp → libreoffice headless → PyMuPDF 3단 폴백 |

## 파킹 로트 10건

1. EXAONE 라이선스 검토 (1인 비상용)
2. macOS PaddleOCR 설치 안정성 실측
3. MinerU macOS MPS 지원
4. MTEB-ko 임베딩 벤치마크 최신성
5. HWPX 라이브러리 성숙도 (libreoffice 폴백 안전)
6. MFDS rate limit 실측 (야간 + 1초 딜레이 보수 운영)
7. archive.org Wayback 활용 정책 결정
8. vector dimension 폭발 (125만 벡터, ChromaDB 한계)
9. 하이브리드 RRF 가중치 도메인별 튜닝
10. Marker vs Docling vs PyMuPDF 한글 PDF 정확도 100p 샘플 실측
