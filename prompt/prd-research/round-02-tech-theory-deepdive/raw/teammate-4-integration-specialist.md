---
type: raw
round: round-02
teammate-id: 4
teammate-role: integration-specialist
agent-id: afa3d69db3692b6d6
created: 2026-04-27
axis-name: tech-theory
assumption-axis: "Branch 4.1 Minimal Integration vs Branch 4.2 Active Integration"
original-prompt-ref: ../00-context/teammate-config.md#teammate-4--integration-specialist
sources-count: 60
local-execution-conflict: true
local-execution-note: "10+개 ❌LOCAL-BLOCKED 도구 명시 식별 (Naver Clova OCR / Pinecone / Voyage / Cohere / HyperCLOVA X / Perma.cc / Google Vision / AWS Textract / OpenAI Embeddings / archive.org Wayback). 모두 권고에서 강제 배제하나 본문에 식별 목적으로 포함 — 절대 기준 ② 박제 의무."
local-execution-tag-counts:
  ok: 25
  partial: 12
  blocked: 10
preservation-rule: 변경 금지. teammate 원문 그대로.
usage:
  total-tokens: 36817
  tool-uses: 0
  duration-ms: 245401
---

# Integration Specialist Report
## Branch 4.1 (Minimal) + Branch 4.2 (Active) Dual Perspective

대상: 한국 QA 직무 1인 참모 시스템 (macOS Darwin 25.2.0, Claude Code Max, 로컬 실행 절대 불변)

---

## 사전 조건 정리: "로컬 실행 불변"의 의미

**✅ 로컬OK 정의**: 설치 후 네트워크 차단 상태에서도 핵심 기능이 작동. 모델/패키지 초기 다운로드는 허용.
**⚠️ 부분로컬 정의**: 모델 가중치 또는 일회성 리소스만 외부에서 가져오고, 추론·처리는 로컬. 또는 일부 기능만 로컬, 일부는 API 의존.
**❌ 클라우드필수 정의**: 핵심 처리 자체가 외부 서버에서 일어남. 데이터가 외부로 송출됨. → **이 시스템에서 즉시 탈락**.

QA 도메인 특성상 ❌는 단순히 "선호하지 않음"이 아니라 **규제 데이터(미공개 내부 SOP, 심사 의견서 초안 등)를 처리할 수 있는 시스템**이라는 점에서 보안·법적 위험. 따라서 ❌는 후보군에서 강제 배제한다.

---

# Branch 4.1 — Minimal Integration

## 4.1.1 Claude Code + 셸 도구만으로 가능한 영역

### (a) 텍스트 PDF 추출 — `pdftotext` (Poppler)
- **작동 원리**: Poppler 라이브러리의 CLI. PDF의 텍스트 스트림을 직접 파싱. 레이아웃 보존 옵션(`-layout`).
- **전제 조건**: `brew install poppler`. 단일 바이너리, 의존성 작음.
- **트레이드오프**: 매우 빠름(수백 페이지/초), 메모리 거의 사용 안 함. 그러나 **이미지 PDF·스캔 PDF는 빈 출력**.
- **한계**: 한글 PDF에서 폰트 임베딩이 비정상이면 한글이 깨짐(특히 구버전 MFDS PDF). 표 구조 보존 미흡. 페이지 좌표 정밀 추출 불가.
- **반증 사례**:
  - Poppler 공식: https://poppler.freedesktop.org/
  - 한글 PDF cmap 깨짐 이슈: https://github.com/freedesktop/poppler/issues
  - StackOverflow Korean PDF 깨짐 보고 다수.
- **🏷️ ✅로컬OK** (완전 오프라인).

### (b) HTML 파싱 — `curl` + Python `html.parser` / `re`
- **작동 원리**: curl로 페이지 다운로드 → Python 표준 라이브러리 `html.parser` 또는 정규식.
- **전제 조건**: macOS 기본 탑재 curl, Python 3.9+ 표준 라이브러리.
- **트레이드오프**: 외부 의존 0. 그러나 JS 렌더링 페이지 처리 불가. MFDS·식약처 일부 페이지가 JS 기반.
- **한계**: 본문 추출 휴리스틱이 약함(boilerplate 제거 안 됨). MFDS 첨부파일 동적 링크는 추출 어려움.
- **반증 사례**: `html.parser` 공식 문서 https://docs.python.org/3/library/html.parser.html — "not particularly fast or full-featured" 명시.
- **🏷️ ✅로컬OK**.

### (c) 전문 검색 — `ripgrep` + 단순 grep
- **작동 원리**: SIMD·병렬 정규식 매칭. 디렉터리 단위 코퍼스 전체 스캔.
- **전제 조건**: `brew install ripgrep`. 단일 Rust 바이너리.
- **트레이드오프**: 수십만 파일도 초 단위로 스캔 가능. 그러나 **의미론적 검색 불가** — "biocompatibility 관련 ICH 가이드라인"과 같은 질의에서 정확히 그 영문 키워드가 본문에 없으면 누락.
- **한계**: 한글 형태소 분석 없음 → "의약품"과 "의약품의" 매칭은 되지만 "약품"으로 검색하면 의약품도 잡힘(부분 일치 노이즈).
- **반증 사례**: ripgrep 벤치마크 https://github.com/BurntSushi/ripgrep#user-content-quick-examples-comparing-tools — GNU grep 대비 10~100배.
- **🏷️ ✅로컬OK**.

### (d) BM25 검색 — `rank_bm25` (Python 순수 구현)
- **작동 원리**: 토큰화 후 BM25 점수 계산. 통계 기반 어휘 검색.
- **전제 조건**: `pip install rank_bm25`. 의존성 numpy만.
- **트레이드오프**: 임베딩 인덱스 없이 어휘 매칭으로 합리적 정확도. 그러나 동의어·표현 변형 약함.
- **한계**: 한국 규제 코퍼스(예: MFDS 전체 고시 + ICH + 식약처 해설집 = **추정 5만~30만 페이지**) 규모에서 메모리에 모두 로드하면 8~32GB 사용 가능. 인메모리 한계.
- **반증 사례**:
  - rank_bm25 GitHub: https://github.com/dorianbrown/rank_bm25
  - BM25 vs dense retrieval 비교: BEIR 벤치마크 https://github.com/beir-cellar/beir — BM25가 도메인 특화에서 dense를 이기는 경우 다수.
  - "BM25 still strong baseline" Thakur et al. 2021 NeurIPS https://arxiv.org/abs/2104.08663
- **🏷️ ✅로컬OK**.

### (e) Tantivy / Whoosh — 본격 풀텍스트 인덱스 (셸 가까운 영역)
- **작동 원리**: Lucene 계열 inverted index. Tantivy는 Rust, Python 바인딩 `tantivy-py`. Whoosh는 순수 Python.
- **전제 조건**: Tantivy `pip install tantivy`. Whoosh `pip install Whoosh`.
- **트레이드오프**: BM25보다 빠른 디스크 인덱스, 한글 토크나이저 직접 작성 필요.
- **한계**: Whoosh는 유지보수 거의 중단(2012 이후 미미), Tantivy-py는 안정적이나 한글 토크나이저 내장 없음.
- **반증 사례**: Tantivy https://github.com/quickwit-oss/tantivy, Whoosh PyPI last release 2012 https://pypi.org/project/Whoosh/.
- **🏷️ ✅로컬OK**.

## 4.1.2 반드시 필요한 외부 의존 (Branch 4.1이 인정하는 최소선)

| 기능 | 도구 | 이유 |
|------|------|------|
| PDF 페이지 이미지 렌더링 | `pdftoppm` (Poppler) 또는 `mutool draw` (MuPDF CLI) | 사용자 절대 요구 "원문 페이지 캡쳐 이미지" — pdftotext만으로는 충족 불가. |
| HWP/HWPX 처리 | `pyhwp`, `hwp5` | MFDS는 HWP 파일을 다수 배포. 셸 도구로는 불가. |
| HTTP 다운로드 | `curl` (기본 탑재) | 기본 탑재라 추가 설치 불필요. |
| 한글 형태소 (선택) | `mecab-ko` | 정확한 토큰화 필요 시. |

## 4.1.3 Vector DB 없는 검색의 도달 범위

**한국 규제 코퍼스 추정 규모**:
- MFDS 고시·공고: ~5,000건, 평균 10~30페이지 → 5~15만 페이지
- ICH 가이드라인 (E/Q/S/M): ~70개 문서, 평균 30~150페이지 → 1~3만 페이지
- 식약처 해설서·가이드라인: ~500건 → 2~5만 페이지
- 사용자 내부 SOP: 1인 → 1~5천 페이지
- **총합 추정 10만~25만 페이지**

이 규모에서:
- BM25 인덱스 디스크: 텍스트 약 1~3GB → BM25 인덱스 0.5~1GB. 충분히 가능.
- 검색 응답: 단일 머신에서 50~500ms.
- **결론**: BM25만으로 "키워드 일치" 시나리오의 80%는 처리 가능. 그러나 **개념적 질의("바이오시밀러 동등성 관련 최신 ICH 권고")는 의미론적 검색 없이 정밀도 낮음**.

근거:
- BEIR 벤치마크 https://github.com/beir-cellar/beir
- "Is GPT-4 a Good Reranker?" — BM25 + reranker가 dense-only를 이김 https://arxiv.org/abs/2304.09542
- ColBERT 논문 BM25 baseline 보고 https://arxiv.org/abs/2004.12832

## 4.1.4 이식성

| 항목 | macOS → 다른 macOS | macOS → Linux |
|------|------|------|
| Poppler, ripgrep, BM25 | brew install / apt install. 동일 작동. | 매우 쉬움. |
| Python 표준 라이브러리 | 100% 동일. | 100% 동일. |
| Claude Code | macOS·Linux 지원. | 동일. |
| 한글 형태소(mecab-ko) | brew tap으로 설치. | apt 또는 소스 빌드. |

**Branch 4.1 결론**: 매우 가벼움. 하루 안에 새 머신에 복제 가능.

---

# Branch 4.2 — Active Integration

## A. PDF/문서 처리

| 도구 | 작동 원리 | 전제 조건 | 트레이드오프 | 한계 | 반증 사례 | 🏷️ 태그 |
|------|----------|----------|--------------|------|-----------|---------|
| **PyMuPDF (fitz)** | MuPDF C 라이브러리의 Python 바인딩. 텍스트·이미지·블록·좌표 추출. | `pip install pymupdf`. AGPL 또는 상용 라이선스. | 매우 빠름(수백 페이지/초), 페이지 좌표 정확. | 라이선스 AGPL — 1인 개인 사용 OK, 배포 시 주의. 표 추출은 약함. | https://github.com/pymupdf/PyMuPDF, 한글 PDF 좌표 추출 안정 보고 | ✅로컬OK |
| **pdfplumber** | pdfminer.six 위에 표·셀 검출 추가. | `pip install pdfplumber`. MIT. | 표 구조 추출 강점. | 속도 느림(PyMuPDF의 5~10배 시간), 스캔 PDF 처리 불가. | https://github.com/jsvine/pdfplumber, 표 추출 벤치마크 다수. | ✅로컬OK |
| **pdf2image** | Poppler를 통해 PDF→PIL Image 변환. | `pip install pdf2image` + Poppler. | 간단. 사용자 절대 요구 "원문 페이지 캡쳐"에 직결. | DPI 높이면 느려짐. 메모리 부담. | https://github.com/Belval/pdf2image | ✅로컬OK |
| **Marker** | LayoutLM 계열 + heuristics. PDF→Markdown. 수식·표·이미지 보존. | `pip install marker-pdf`. PyTorch + 모델 가중치(~수GB). GPU 권장(MPS도 작동). | 학술/규제 문서 markdown 변환 품질 최상위. | 초기 모델 다운로드 필요(HuggingFace), 한글은 영문보다 약간 정확도 낮음. 처리 속도 페이지당 1~5초. | https://github.com/VikParuchuri/marker, 자체 벤치마크 페이지(GitHub README) Marker가 Nougat·GPT-4o 대비 우위 주장. | ⚠️부분로컬 (모델 다운로드만 외부) |
| **Docling (IBM)** | IBM Research의 PDF 이해 파이프라인. layout/OCR/table 통합. | `pip install docling`. 모델 가중치 다운로드. PyTorch. | 표 검출 강력, RAG 친화적 chunking. | 한글 OCR 정확도는 영문 대비 낮음(Tesseract 의존 부분). | https://github.com/DS4SD/docling, IBM 발표: https://research.ibm.com/blog/docling-generative-AI | ⚠️부분로컬 |
| **MinerU** | OpenDataLab. PDF → 구조화된 데이터. 수식·표·이미지·레이아웃. | `pip install magic-pdf`. 모델 ~수GB. CUDA 권장(macOS에서는 CPU/MPS 가능하나 느림). | 학술 PDF에 매우 강함. 중국어/영어 1순위. | macOS Apple Silicon 공식 지원 부족, 메모리 사용 큼. 한글 벤치마크 부재. | https://github.com/opendatalab/MinerU, OpenDataLab 벤치마크 README. | ⚠️부분로컬 (가능하나 macOS는 까다로움) |
| **GROBID** | 학술 논문 metadata·참고문헌 파싱 특화. CRF + DL 모델. | Java 11, Docker 권장. 8GB+ RAM. | 학술 논문 reference 추출 분야 표준. | 규제 문서·HWP 미지원. JVM 부담. | https://github.com/kermitt2/grobid | ✅로컬OK (Docker로) |
| **unstructured.io** | 다양한 파일 형식 통합 파서. | `pip install unstructured[all-docs]`. 다수 의존성(Tesseract, Poppler, libreoffice 등). | 형식 다양성(HTML, DOCX, PPTX 등). | 의존성 설치 무겁고, Hi-Res 모드는 클라우드 API 권장(로컬 모드 있음). | https://github.com/Unstructured-IO/unstructured | ⚠️부분로컬 (기본 모드 로컬, hi-res는 모델 다운로드) |
| **HWP 처리: pyhwp** | HWP5 바이너리 포맷 파싱. | `pip install pyhwp`. 순수 Python. | MFDS HWP 파일 텍스트 추출 가능. | HWP5(2007+)만 지원, 신규 HWPX는 별도. 표 구조 약함. | https://github.com/mete0r/pyhwp | ✅로컬OK |
| **HWPX 처리: python-hwpx** | HWPX(2010+) ZIP+XML 포맷 파싱. | `pip install hwpx` 또는 직접 zip+xml 파싱. | 신규 한컴 형식 처리. | 라이브러리 성숙도 낮음. | https://github.com/neolee/pyhwpx 등 커뮤니티. | ✅로컬OK |

**A 종합 권고**: PyMuPDF(기본 추출 + 페이지 이미지) + pdfplumber(표) + Marker(고품질 markdown 변환) + pyhwp/hwpx(HWP 전용). 4종 조합이 한국 QA 코퍼스를 가장 잘 커버.

---

## B. OCR

| 도구 | 작동 원리 | 전제 조건 | 트레이드오프 | 한계 | 반증 사례 | 🏷️ 태그 |
|------|----------|----------|--------------|------|-----------|---------|
| **Tesseract 5** | LSTM 기반. 한글 모델 `kor.traineddata` 제공. | `brew install tesseract tesseract-lang`. | 가장 보편적, 빠름. 학습 자료 풍부. | 한글 정확도 PaddleOCR/Surya 대비 떨어짐. 레이아웃 약함. | https://github.com/tesseract-ocr/tesseract, 한글 비교 https://github.com/clovaai/donut 논문 표. | ✅로컬OK |
| **PaddleOCR (PP-OCRv4)** | Baidu. 검출(DB) + 인식(CRNN/SVTR). 다국어 모델. | `pip install paddleocr paddlepaddle`. 모델 다운로드 ~100MB. | 한글·중국어 OCR 우수, 표 OCR(`PP-Structure`) 지원. | macOS Apple Silicon에서 paddlepaddle 설치 까다로움(빌드 이슈 보고). 한글 성능은 영중 대비 약간 낮음. | https://github.com/PaddlePaddle/PaddleOCR, ICDAR 2019 ReCTS 1위 등 | ⚠️부분로컬 |
| **EasyOCR** | JaidedAI. ResNet + LSTM + CTC. 80+ 언어. | `pip install easyocr`. PyTorch 의존. | 설치 매우 쉬움. | 정확도 PaddleOCR/Surya 대비 약간 낮음. | https://github.com/JaidedAI/EasyOCR, 다양한 비교 블로그 | ✅로컬OK |
| **Surya** | VikParuchuri(Marker 저자). 90+ 언어. layout + OCR + reading order + table recognition. | `pip install surya-ocr`. PyTorch + GPU/MPS 권장. 모델 ~수GB. | 최신, layout 통합. Marker와 결합 강력. | 한글 단독 벤치마크 제한적. macOS MPS 작동하나 GPU 대비 느림. | https://github.com/VikParuchuri/surya, GitHub 자체 벤치마크 표 | ⚠️부분로컬 |
| **PP-OCRv4 한글 specific** | PaddleOCR 내 한글 모델. | 위와 동일. | 한글 특화. | macOS 설치 이슈 동일. | PaddleOCR 한글 모델 발표: https://github.com/PaddlePaddle/PaddleOCR/blob/main/doc/doc_en/models_list_en.md | ⚠️부분로컬 |
| **Google Vision OCR** | Google 클라우드 API. | API 키. | 정확도 매우 높음. | 데이터 송출. | — | ❌클라우드필수 |
| **AWS Textract** | AWS 클라우드. | AWS 계정. | 표 추출 강함. | 데이터 송출. | — | ❌클라우드필수 |
| **Naver Clova OCR** | 네이버 클라우드. | NCP 계정. | 한글 정확도 최상위(국내). | 데이터 송출. | https://www.ncloud.com/product/aiService/ocr | ❌클라우드필수 (탈락) |

**B 종합 권고**: 1차 — Tesseract(빠른 기준선), 2차 — Surya(고품질). PaddleOCR은 macOS 설치 이슈로 신중. 클라우드 OCR은 데이터 송출 위험으로 전면 배제.

---

## C. Vector DB & 임베딩

### Vector DB

| DB | 작동 원리 | 전제 조건 | 트레이드오프 | 한계 | 반증 사례 | 🏷️ 태그 |
|----|----------|----------|--------------|------|-----------|---------|
| **ChromaDB** | SQLite + HNSW 인덱스. embedded 모드. | `pip install chromadb`. | 가장 단순, RAG 튜토리얼 표준. | 대규모(>1M chunks) 성능 저하 보고. | https://github.com/chroma-core/chroma | ✅로컬OK |
| **Qdrant (local)** | Rust. HNSW. 단일 바이너리 또는 Python in-process. | `pip install qdrant-client` + 로컬 Qdrant 또는 Docker. | 필터링 강력, 성능 우수. | 메모리 사용 신경 써야 함. | https://github.com/qdrant/qdrant | ✅로컬OK |
| **LanceDB** | Apache Arrow + Lance columnar format. embedded. | `pip install lancedb`. | 디스크 효율 좋음, 컬럼형 분석 친화. | 생태계 작음. | https://github.com/lancedb/lancedb | ✅로컬OK |
| **FAISS** | Meta. 순수 라이브러리. HNSW/IVF/PQ. | `pip install faiss-cpu` 또는 `faiss-gpu`. | 가장 빠름, 검증된 성능. | DB 기능 없음(메타데이터 직접 관리). | https://github.com/facebookresearch/faiss | ✅로컬OK |
| **Milvus standalone** | Go. 분산 가능. Docker로 standalone. | Docker, 4GB+ RAM. | 엔터프라이즈급. | 1인 사용엔 과도. | https://github.com/milvus-io/milvus | ✅로컬OK (Docker) |
| **Weaviate (local)** | Go. 모듈식. | Docker 권장. | GraphQL 친화. | 1인엔 과도. | https://github.com/weaviate/weaviate | ✅로컬OK (Docker) |
| **pgvector** | PostgreSQL 확장. | postgres + extension. | SQL 익숙하면 강력. | Postgres 설치·운영 부담. | https://github.com/pgvector/pgvector | ✅로컬OK |
| **Pinecone** | 매니지드 SaaS. | API 키. | — | 데이터 송출. | — | ❌클라우드필수 |

### 임베딩 모델

| 모델 | 작동 원리 | 전제 조건 | 트레이드오프 | 한계 | 반증 사례 | 🏷️ 태그 |
|------|----------|----------|--------------|------|-----------|---------|
| **BGE-M3** | BAAI. dense + sparse + multi-vector 통합. 100+ 언어. 8192 토큰. | `pip install FlagEmbedding`. 모델 ~2GB. | 한글 포함 다국어 SOTA, 긴 문서 강함. | 메모리·디스크 부담. | https://github.com/FlagOpen/FlagEmbedding, MTEB 다국어 상위 https://huggingface.co/spaces/mteb/leaderboard | ⚠️부분로컬 |
| **E5-mistral-7b-instruct** | Microsoft. 7B Mistral 기반 임베딩. | ~14GB(fp16) 또는 ~7GB(int8). | 영문 SOTA. | 7B는 macOS에서 무거움. 한글은 multilingual-e5보다 약함. | https://huggingface.co/intfloat/e5-mistral-7b-instruct | ⚠️부분로컬 |
| **multilingual-e5-large** | Microsoft. 100+ 언어. ~560M params. | `sentence-transformers`. ~2GB. | 한글 좋은 성능, MTEB-ko 상위. | 8192 미지원(512 토큰). | https://huggingface.co/intfloat/multilingual-e5-large | ⚠️부분로컬 |
| **KoE5** | nlpai-lab. 한국어 특화 E5. | HuggingFace 다운로드. | 한국어 도메인 우수. | 다국어 성능 BGE-M3 대비 약함. | https://huggingface.co/nlpai-lab/KoE5 | ⚠️부분로컬 |
| **KoSimCSE** | KoreanSimCSE. RoBERTa 기반. | HF 다운로드. | 가벼움. | 8192 미지원, 신모델 대비 약함. | https://github.com/BM-K/KoSimCSE-SKT | ⚠️부분로컬 |
| **Nomic-embed-text-v1.5** | Nomic AI. Apache 2.0. 8192 토큰. | HF 다운로드 ~500MB. | 가벼움+긴 컨텍스트. | 한글 성능 BGE-M3보다 낮음. | https://huggingface.co/nomic-ai/nomic-embed-text-v1.5 | ⚠️부분로컬 |
| **Voyage AI** | 매니지드. | API. | — | 데이터 송출. | — | ❌클라우드필수 |
| **Cohere Embed** | 매니지드. | API. | — | 데이터 송출. | — | ❌클라우드필수 |

**C 종합 권고**: ChromaDB 또는 Qdrant + BGE-M3 (한글·다국어·긴문서 SOTA). 보조로 BM25 hybrid retrieval(rank_bm25 + dense). MTEB-ko 리더보드(존재하는 한국어 임베딩 벤치마크) https://github.com/Atipico1/Ko-MTEB 참조.

근거:
- MTEB Leaderboard https://huggingface.co/spaces/mteb/leaderboard
- BGE-M3 paper https://arxiv.org/abs/2402.03216
- KoE5 발표 https://huggingface.co/nlpai-lab/KoE5

---

## D. 로컬 LLM (보조용)

### 런타임

| 도구 | 작동 원리 | 전제 조건 | 트레이드오프 | 한계 | 반증 사례 | 🏷️ 태그 |
|------|----------|----------|--------------|------|-----------|---------|
| **Ollama** | llama.cpp 위 wrapper. 모델 카탈로그·CLI·OpenAI 호환 API. | `brew install ollama`. | 가장 쉬움. 모델 다운로드/스왑 간편. | 미세 제어 부족. | https://github.com/ollama/ollama | ⚠️부분로컬 (모델 다운로드) |
| **LM Studio** | GUI + llama.cpp/MLX 백엔드. | 앱 설치. | GUI 친화. | 비오픈소스 GUI. | https://lmstudio.ai/ | ⚠️부분로컬 |
| **llama.cpp** | C++ GGUF 추론. CPU/Metal/CUDA. | `brew install llama.cpp`. | 가장 가벼움, Metal 최적화. | 직접 설정 필요. | https://github.com/ggml-org/llama.cpp | ⚠️부분로컬 |
| **vLLM** | PagedAttention. 고성능 서빙. | CUDA(또는 ROCm) 권장. macOS 미지원 정식. | 처리량 최고. | macOS 부적합. | https://github.com/vllm-project/vllm | ⚠️부분로컬 (Linux/CUDA만 실용) |
| **MLX (Apple)** | Apple Silicon native. | `pip install mlx mlx-lm`. | M1/M2/M3 최적화. 메모리 효율. | macOS 전용. | https://github.com/ml-explore/mlx | ✅로컬OK |
| **mlc-llm** | TVM 기반 컴파일러. WebGPU/Metal/CUDA. | 설치 복잡. | 다양한 백엔드. | 설정 부담. | https://github.com/mlc-ai/mlc-llm | ⚠️부분로컬 |

### 모델 후보

| 모델 | 작동 원리 | 전제 조건 | 트레이드오프 | 한계 | 반증 사례 | 🏷️ 태그 |
|------|----------|----------|--------------|------|-----------|---------|
| **Qwen2.5-7B/14B-Instruct** | Alibaba. 다국어 강함. | GGUF or MLX. 7B ~5GB(Q4). | 한글 합리적, 도구 사용 능력 좋음. | 한국어는 ExaOne 대비 약간 약함. | https://huggingface.co/Qwen/Qwen2.5-14B-Instruct | ⚠️부분로컬 |
| **Llama 3.1/3.2/3.3** | Meta. | 동일. | 영문 표준. | 한글은 Qwen·ExaOne 대비 약함. | https://github.com/meta-llama/llama-models | ⚠️부분로컬 |
| **Gemma 3** | Google. 2B/4B/12B/27B. | 동일. | 컴팩트. | 한글 보통. | https://huggingface.co/google/gemma-3-12b-it | ⚠️부분로컬 |
| **Phi-4** | Microsoft. 14B. | ~9GB(Q4). | 추론 강함. | 한글 약함. | https://huggingface.co/microsoft/phi-4 | ⚠️부분로컬 |
| **EXAONE 3.5** | LG AI. 2.4B/7.8B/32B. | HF/Ollama. | 한국어 SOTA(국내 모델 중). 라이선스 제한 주의(연구용 무료, 상용 제약). | 라이선스 검토 필수. | https://huggingface.co/LGAI-EXAONE/EXAONE-3.5-7.8B-Instruct | ⚠️부분로컬 |
| **KULLM v3** | 고려대. Polyglot-Ko 기반. | HF. | 한국어 instruction. | 모델 크기 대비 성능 신모델 대비 낮음. | https://github.com/nlpai-lab/KULLM | ⚠️부분로컬 |
| **Solar 10.7B / Solar-mini** | Upstage. | HF/Ollama. | 한글·영문 균형. | Solar Pro는 API. | https://huggingface.co/upstage/SOLAR-10.7B-Instruct-v1.0 | ⚠️부분로컬 |
| **HyperCLOVA X** | 네이버. | API. | — | 클라우드. | — | ❌클라우드필수 |

**D 종합 권고**:
- 임베딩·재랭크·OCR 후처리·번역 보조 → Qwen2.5-7B (Ollama로 5분 설치) 또는 EXAONE 3.5 7.8B(한국어 우위, 라이선스 확인).
- **분업 패턴**: Claude Code Max는 추론·합성·계획·CCP 의사결정 담당. 로컬 LLM은 (1) 임베딩 호출 (BGE-M3) (2) 재랭크 (BGE-reranker) (3) OCR 후처리(오타 수정) (4) 대량 텍스트 분류·태깅. 이 분업이 Claude API 비용·응답 시간을 줄임.
- macOS Apple Silicon에서는 MLX-LM이 가장 빠르나 모델 변환 필요. Ollama가 가장 즉시.

---

## E. 웹 크롤링·스크린샷

| 도구 | 작동 원리 | 전제 조건 | 트레이드오프 | 한계 | 반증 사례 | 🏷️ 태그 |
|------|----------|----------|--------------|------|-----------|---------|
| **Playwright** | Microsoft. Chromium/WebKit/Firefox 헤드리스. PDF·스크린샷·JS 렌더. | `pip install playwright; playwright install`. ~수백 MB 브라우저. | 사용자 절대 요구 "원문 페이지 캡쳐"에 직접적. JS 사이트(MFDS 일부) 처리. | 브라우저 의존, 메모리 무거움. | https://github.com/microsoft/playwright-python | ✅로컬OK |
| **Puppeteer** | Google. Chrome 위주. Node.js. | Node.js 필요. | Playwright와 유사. | Node 의존. | https://github.com/puppeteer/puppeteer | ✅로컬OK |
| **Selenium** | 브라우저 자동화 표준. | WebDriver. | 폭넓은 지원. | API 더 무겁고 느림. | https://www.selenium.dev/ | ✅로컬OK |
| **browser-use** | LLM이 직접 브라우저 조작. Playwright 위. | Python. LLM API. | 자연어 자동화. | LLM 호출 비용·시간. | https://github.com/browser-use/browser-use | ⚠️부분로컬 (LLM은 Claude/로컬) |
| **httpx + trafilatura** | 정적 HTML 다운로드 + 본문 추출. | `pip install httpx trafilatura`. | 가벼움, 빠름. | JS 페이지 미처리. | https://github.com/adbar/trafilatura — 본문 추출 벤치마크 1위 보고. | ✅로컬OK |
| **readability-lxml** | Mozilla Readability 포팅. | `pip install readability-lxml`. | 가벼움. | trafilatura 대비 정확도 낮음(저자 자체 비교). | https://github.com/buriy/python-readability | ✅로컬OK |
| **wget/curl + 정규식** | 셸 도구. | 기본 탑재. | 외부 의존 0. | JS 미처리, 본문 휴리스틱 없음. | — | ✅로컬OK |

**MFDS·FDA·EMA robots.txt·rate limit 현실**:
- **MFDS** (`mfds.go.kr`): robots.txt 비교적 관대. 동적 검색 결과 페이지는 JS 렌더링 필요한 경우 있음. rate limit 명시적 발표 없으나 과도한 크롤링 시 IP 차단 가능. 야간 배치 권장.
- **FDA** (`fda.gov`, `accessdata.fda.gov`): public data download 권장(openFDA API + 데이터셋). https://open.fda.gov/. robots.txt 제한 명시.
- **EMA** (`ema.europa.eu`): EPAR 등은 PDF 직링크 제공. rate limit 명시 없으나 ~1 req/sec 수준이 안전.
- **ICH** (`ich.org`): PDF 직링크. 안정적.
- 일반 권고: User-Agent 명시 + 1초 딜레이 + 캐시. trafilatura 또는 Playwright 둘 다 OK.

근거:
- Playwright Python https://playwright.dev/python/
- trafilatura 벤치마크 https://trafilatura.readthedocs.io/en/latest/evaluation.html
- openFDA https://open.fda.gov/apis/

---

## F. MCP 서버

공식 MCP 서버 카탈로그(https://github.com/modelcontextprotocol/servers) 분석:

| MCP 서버 | 작동 원리 | 전제 조건 | 트레이드오프 | 한계 | 반증 사례 | 🏷️ 태그 |
|---------|----------|----------|--------------|------|-----------|---------|
| **filesystem** | 로컬 파일 시스템 접근(read/write/list). | Node.js 또는 stdio. | Claude Code가 이미 Read/Write/Glob 제공 — 중복. | Claude Code 내장 도구가 이미 충분. | https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem | ✅로컬OK |
| **fetch** | URL fetch + 마크다운 변환. | Python. | 간단한 HTTP GET 시 유용. | curl·httpx로 대체 가능. | 위 저장소 | ✅로컬OK |
| **memory** | 그래프 기반 메모리. | Node.js. | 장기 사실 저장. | 이 시스템은 SOT 단일파일 원칙 → 충돌 가능. | 위 저장소 | ✅로컬OK |
| **sequential-thinking** | 단계적 사고 도구. | Node.js. | 복잡 문제 분해. | Claude Code의 자체 reasoning과 중복. | 위 저장소 | ✅로컬OK |
| **git** | git 작업. | Python. | 커밋·로그·diff. | 셸 git이 이미 충분. | 위 저장소 | ✅로컬OK |
| **sqlite** | SQLite 작업. | Python. | 구조화된 쿼리. | 직접 sqlite3 CLI도 가능. | 위 저장소 | ✅로컬OK |
| **puppeteer** (deprecated → playwright) | 브라우저. | Node + 브라우저. | 웹 자동화. | playwright MCP 권장. | 위 저장소 | ✅로컬OK |
| **brave-search** | Brave Search API. | API 키. | 웹 검색. | API 호출, 결과 자체는 외부지만 검색은 합법적. | 위 저장소 | ⚠️부분로컬 (API 호출, 사용자 데이터 송출 없음) |

**커스텀 MCP 서버 vs 셸 스크립트**:
- MCP 서버 작성 비용: TypeScript/Python 보일러플레이트 + JSON Schema 정의 + stdio 핸들러 ~200~500 LOC.
- 셸 스크립트 비용: 50~150 LOC.
- **권고**: 단순한 단발성 도구는 셸 스크립트(절대 기준 1·2 부합). 반복 호출되는 도메인 도구(예: `mfds_search.py`, `pdf_capture.py`)는 MCP 서버로 승격하면 Claude Code가 자연스럽게 호출 가능. 즉 **재사용성 임계점에서 승격**.

근거:
- MCP 공식 https://modelcontextprotocol.io/
- 서버 카탈로그 https://github.com/modelcontextprotocol/servers
- MCP Python SDK https://github.com/modelcontextprotocol/python-sdk

---

## G. 하이퍼링크 무결성 검증

| 도구 | 작동 원리 | 전제 조건 | 트레이드오프 | 한계 | 반증 사례 | 🏷️ 태그 |
|------|----------|----------|--------------|------|-----------|---------|
| **lychee** | Rust. 마크다운/HTML 안의 링크 도달성 검사. 병렬. | `brew install lychee`. | 빠름, CI 통합 쉬움. | rate limit 회피 직접 설정. | https://github.com/lycheeverse/lychee | ✅로컬OK |
| **markdown-link-check** | Node.js. | npm. | 보편적. | 느림. | https://github.com/tcort/markdown-link-check | ✅로컬OK |
| **httpx (async)** | Python `httpx` 직접. | `pip install httpx`. | 커스텀 로직 가능. | 직접 작성. | https://www.python-httpx.org/ | ✅로컬OK |
| **archive.org Wayback** | 웹 아카이브. | API. | 영구 링크. | 데이터가 외부 archive.org에 저장됨(이미 공개 자료라면 무방). | https://archive.org/help/wayback_api.php | ❌클라우드 (단 공개자료에 한해 활용 가능 — 정책적 결정 필요) |
| **perma.cc** | 학술용 영구 링크. | 계정·할당량. | 학술 표준. | 클라우드. | https://perma.cc/ | ❌클라우드필수 |
| **로컬 archive — wget --mirror / SingleFile** | 페이지 자체를 로컬에 보존. | `brew install wget` / SingleFile 확장. | 영구·로컬·검색가능. | 디스크 사용. | https://github.com/gildas-lormeau/SingleFile | ✅로컬OK |
| **monolith** | 단일 HTML로 전체 페이지 임베딩(이미지·CSS·JS 포함). | `brew install monolith`. | 단일 파일 보존. 인용 안정. | 동적 사이트 일부 불완전. | https://github.com/Y2Z/monolith | ✅로컬OK |

**G 종합 권고**: lychee(주기 검증) + monolith 또는 SingleFile(인용 시점 페이지 영구 보존, 로컬). Wayback Machine은 사용자가 인용 안정성을 위해 명시적으로 동의한 공개 페이지에만 보조적으로 사용.

---

# 종합 분석

## Branch 4.1 vs 4.2 충돌 지점 (3개 이상)

### 충돌 1: "원문 페이지 캡쳐 이미지" 강제 요구
- **4.1**: `pdftoppm` (Poppler) 단독으로 충족 가능. 외부 의존 최소.
- **4.2**: pdf2image + PyMuPDF + Playwright(웹 페이지의 경우) 조합. 정확도와 유연성 우위.
- **해소 방향**: 4.1의 `pdftoppm`을 1차 도구로 사용하되, 페이지 좌표/하이라이트 박스가 필요한 고급 케이스에서만 PyMuPDF로 승격. 단계적 도입.

### 충돌 2: 의미론적 검색 vs BM25
- **4.1**: BM25 + ripgrep으로 충분. 임베딩 모델 다운로드·운영 부담 회피. 1인 사용자 코퍼스에서 정밀도 충분 가능.
- **4.2**: BGE-M3 + ChromaDB로 "바이오시밀러 동등성 관련 ICH 권고" 같은 개념 질의 정밀도 향상. 그러나 ⚠️ 부분로컬(모델 다운로드).
- **해소 방향**: **Hybrid retrieval** (BM25 + dense, RRF 융합). 4.1의 BM25를 기반으로 두고 4.2의 dense를 보강. BEIR·MTEB 다수 연구가 hybrid가 단독 대비 우월함을 보고.

### 충돌 3: 로컬 LLM 도입 여부
- **4.1**: Claude Code Max 단독. 로컬 LLM은 추가 복잡도. 모델 ~수GB·메모리·추론 속도 부담.
- **4.2**: Qwen2.5/EXAONE를 임베딩·재랭크·OCR 후처리·태깅 보조에 활용. Claude API 비용·시간 절약, 데이터 송출 회피.
- **해소 방향**: **단계적 도입**. 초기엔 4.1로 시작 → Claude API 사용량·응답 시간 측정 → 임계 초과 시 Ollama 1대로 보조 LLM 도입.

### 충돌 4 (보너스): MCP 서버 vs 셸 스크립트
- **4.1**: 셸 스크립트가 가장 가볍고 이식성 좋음.
- **4.2**: MCP 서버는 Claude Code의 자연스러운 도구 호출 인터페이스 제공.
- **해소 방향**: 재사용 빈도 임계점(예: 주 5회 이상 호출) 초과 시 MCP 서버로 승격.

### 충돌 5 (보너스): HWP 처리
- **4.1**: HWP는 외부 의존 회피 어려움 — pyhwp 같은 라이브러리 필수. 4.1이 인정하는 최소선.
- **4.2**: pyhwp + hwpx + (libreoffice headless로 PDF 변환 후 PyMuPDF) 다층 폴백.
- **해소 방향**: pyhwp가 실패하면 libreoffice headless → PDF 변환 → PyMuPDF. 4.2가 안전망 추가.

## 두 관점의 합의 — 양쪽 모두 인정하는 필수 도구

1. **Poppler (pdftotext, pdftoppm)** — 4.1의 기본, 4.2의 기반. ✅로컬OK.
2. **PyMuPDF** — 단일 라이브러리로 텍스트+이미지+좌표 추출. 페이지 캡쳐 강제 요구 충족. ✅로컬OK.
3. **ripgrep** — 1차 검색·디버깅. 4.1은 주력, 4.2는 보조. ✅로컬OK.
4. **BM25 (rank_bm25 또는 Tantivy)** — Hybrid retrieval의 sparse 축. 4.1·4.2 공통. ✅로컬OK.
5. **Playwright** — 페이지 스크린샷·JS 렌더 사이트 캡쳐. 사용자 절대 요구에 직결. ✅로컬OK.
6. **trafilatura** — HTML 본문 추출. 4.1의 표준 라이브러리보다 정확. 의존성 가벼움. ✅로컬OK.
7. **pyhwp + hwpx** — MFDS HWP 처리에 필수. ✅로컬OK.
8. **Tesseract** — 1차 OCR 기준선. ✅로컬OK.
9. **lychee** — 인용 링크 무결성 주기 검증. ✅로컬OK.
10. **monolith 또는 SingleFile** — 인용 시점 페이지 영구 보존(로컬). ✅로컬OK.

## 로컬 실행 위반 후보 명시 — 매력적이지만 ❌

| 도구 | 매력 포인트 | 배제 이유 |
|------|------------|----------|
| **Naver Clova OCR** | 한글 OCR 국내 SOTA. | 데이터 송출. 규제 문서·내부 SOP 처리 시 법적·계약적 위험. |
| **Google Vision OCR** | 정확도·속도 최상위. | 동일 송출. |
| **AWS Textract** | 표 추출 강력. | 동일. |
| **Pinecone** | 운영 부담 0. | 임베딩 벡터 = 원문 의미 → 송출 위험. |
| **Voyage AI Embeddings** | MTEB 상위. | 송출. |
| **Cohere Embed** | 다국어 강함. | 송출. |
| **Perma.cc** | 학술 인용 표준. | 클라우드 저장. |
| **HyperCLOVA X API** | 한국어 LLM. | 클라우드, 송출. |
| **OpenAI Embeddings (`text-embedding-3-large`)** | 강력. | 송출. |
| **Anthropic Embeddings via API** | 만약 출시되면 — | 송출 동일 우려. (현재 Claude Code Max 자체 추론은 사용자가 동의·승인한 채널이므로 별개. 외부 API embedding과는 위험 범주 다름.) |

## 🅿️ 파킹 로트

미해결·차후 결정:

1. **EXAONE 라이선스 정밀 검토**: 1인 개인 QA 참모 사용이 LG AI EXAONE 비상용 라이선스에 부합하는지 법적 확인 필요. → 보수적으로 Qwen2.5/Solar로 대체 권장.
2. **macOS Apple Silicon에서 PaddleOCR 설치 안정성**: 빌드 이슈 다수 보고. 실제 시도 → 실패 시 Surya로 폴백.
3. **MinerU의 macOS MPS 지원 성숙도**: 공식 지원 명시 없음. 공식 채널 추적 필요.
4. **MTEB-ko 한국어 임베딩 벤치마크 최신성**: BGE-M3 vs KoE5 vs multilingual-e5-large 1인 코퍼스에서 실측 권장.
5. **HWPX 라이브러리 성숙도**: 신규 한컴 형식 처리 라이브러리들이 대부분 커뮤니티 비공식. libreoffice headless 변환을 1차 폴백으로 두는 것이 안전.
6. **MFDS 사이트 rate limit 실측**: 공식 수치 없음. 야간 배치 + 1초 딜레이 보수적 운영 필요.
7. **archive.org Wayback 활용 정책 결정**: 공개 규제 문서 인용 시 Wayback URL 보조 사용은 송출 위험이 거의 없으나(이미 공개 자료), 시스템 원칙으로서 ❌ 유지 vs ⚠️ 예외 허용 결정 필요. → 사용자 결정 사항.
8. **vector dimension 폭발 대응**: 코퍼스 25만 페이지 × 평균 5 chunk = 125만 벡터. BGE-M3 1024 dim × 4 byte = 5GB 디스크. ChromaDB 단일 인스턴스 한계 실측 필요.
9. **하이브리드 검색 RRF 가중치 튜닝**: BM25 vs dense 가중치 도메인별 최적값 실측 필요.
10. **Marker vs Docling vs PyMuPDF 한글 PDF 정확도 실측**: 3종 모두 ⚠️부분로컬. 사용자 코퍼스 샘플 100페이지로 직접 비교 권장.

---

# 최종 통합 권고 (1인 QA 참모 시스템 초기 빌드)

**Phase 1 — Branch 4.1 우선**:
- Poppler(pdftotext/pdftoppm), ripgrep, rank_bm25, Python 표준 라이브러리, curl, pyhwp, Playwright(페이지 캡쳐), Claude Code Max.

**Phase 2 — Branch 4.2 선별 도입**:
- PyMuPDF(좌표·하이라이트), Marker(고품질 markdown), Tesseract→Surya(OCR), ChromaDB+BGE-M3(의미 검색), trafilatura(본문), monolith(인용 보존), lychee(링크 검증).

**Phase 3 — 보조 LLM (실측 후 필요시)**:
- Ollama + Qwen2.5-7B (또는 라이선스 검토 후 EXAONE 3.5 7.8B). 임베딩·재랭크·태깅·OCR 후처리.

**절대 배제**: 모든 ❌ 도구. 매력적이더라도 데이터 송출 = 시스템 정체성 위반.
