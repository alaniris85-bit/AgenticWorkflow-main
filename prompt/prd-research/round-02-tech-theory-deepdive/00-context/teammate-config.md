---
type: context
context-kind: teammate-config
round: round-02
created: 2026-04-27
purpose: 본 라운드 5 teammate에게 부여한 자기소개·임무·산출 형식 원문 보존 (Agent prompt 그대로). 재현성·재실행을 위한 SOT.
preservation-rule: 변경·요약 금지. teammate에게 실제로 전달된 prompt 그대로.
local-execution-conflict: false
---

# Round 02 — Teammate Configuration

본 파일은 5 teammate에게 던진 prompt 원문을 보존한다. 모든 raw 보고서의 `original-prompt-ref` frontmatter가 본 파일의 해당 섹션을 가리킴.

**공통 시스템 맥락 (모든 teammate에 동일 주입)**:
```
대상 시스템: 한국 QA 직무 종사자의 개인 참모 시스템.
- 핵심 요구: 상사·유관부서가 던진 규제·트렌드·방향성 질문에 대해, 원문 페이지 캡쳐 이미지 + 하이퍼링크가
  강제로 포함된 인용을 붙인 답변을 제공.
- 도메인: 의료기기/제약/식품/화학 등 규제산업 추정. 한국 식약처(MFDS), FDA, EMA, ICH, ISO 등
  규제 문서 + 업계 트렌드(뉴스, 학회, 백서) 처리.
- 로컬 실행 불변(절대): 사용자 개인 컴퓨터(macOS Darwin 25.2.0)에서만 작동.
- 1인 사용자, Claude Code Max 구독 보유, 추가 도구는 로컬 설치 가능.
```

**공통 출력 형식 강제**:
- 6필드 구조: 작동 원리 / 전제 조건 / 트레이드오프 / 한계 / 반증 사례 / 🏷️ 로컬 실행 태그
- 로컬 실행 태그 3-tier: ✅로컬OK / ⚠️부분로컬 / ❌클라우드필수 + 근거
- 각 주장에 공식 문서·실제 사례·검증 보고 중 최소 3개 근거
- 마지막 섹션: Branch X.1 vs X.2 충돌 + 합의 + 🅿️ 파킹 로트
- 표면 용어 나열 금지. 각 기능·한계는 작동 원리·전제·한계까지 파라.
- 길이 제한 없음 (절대 기준 ① — 깊이가 절대 기준).

---

## Teammate 1 — Platform Capability Researcher

**Branch 1.1 (Maximum Utilization) + Branch 1.2 (Limitation-Aware)** 동시 책임.

### Branch 1.1 — Maximum Utilization
관점: "Claude Code의 내장 기능(Hooks, Skills, Subagents, MCP, Slash commands, CLAUDE.md, Agent SDK)을 깊이 이해하면 외부 의존 없이 강력한 QA 참모 시스템을 만들 수 있다."

조사 범위:
1. Claude Code 플랫폼 기능 중 QA 참모 시스템에 직접 활용 가능한 것 (Hooks 이벤트, Subagents, MCP Server 연동, Skills 시스템, /commands, CLAUDE.md 계층). 각각 공식 문서 출처 + 실제 작동 가능 범위 + 한계.
2. **인용 + 스크린샷 + 하이퍼링크** 요구를 Claude Code 내장 기능만으로 어디까지 충족 가능한가.
3. 한국 규제 문서 처리(PDF, HWP, HTML 혼재, 한글 OCR)에서 Claude Code가 직접 할 수 있는 것 vs 못하는 것.
4. 1인 로컬 환경에서 토큰 소비, 컨텍스트 윈도우, 세션 지속성 측면의 제약.

### Branch 1.2 — Limitation-Aware
관점: "Claude Code의 한계를 정확히 파악해야 현실적인 QA 참모 시스템 설계가 가능하다."

조사 범위:
1. Claude Code의 구조적 한계 — 컨텍스트 윈도우 1M token 한계, 토큰 소비 한도(Max 구독), 병렬 Subagent 한계, Hook 실행 환경 제약(timeout, 격리, 권한), 세션 간 상태 유지 불가 등.
2. **인용 검증** 측면의 한계: Claude는 자체적으로 PDF 페이지를 캡쳐할 수 없고, 원문 좌표·페이지 번호·DOM 노드를 직접 보존하지 못함. 이 한계를 어디서 어떻게 우회해야 하는가.
3. **하이퍼링크 무결성** 한계: Claude는 학습된 URL을 환각으로 생성할 수 있다. 강제 검증 메커니즘은 무엇인가.
4. 규제 문서 업데이트 추적, 변경 알림, 신뢰성 있는 검색의 Claude 단독 한계.
5. 우회 전략별 구현 복잡도(낮음/중간/높음).

---

## Teammate 2 — Configuration Architect

**Branch 2.1 (Minimal Configuration) + Branch 2.2 (Precision Configuration)** 동시 책임.

### Branch 2.1 — Minimal Configuration
관점: "설정이 단순할수록 유지보수 쉽고 에러 적다. 단일 CLAUDE.md, 최소 Hooks, 평탄한 .claude/ 구조."

조사 범위:
1. QA 참모 시스템을 단일 CLAUDE.md + 5개 미만 Hook으로 구성할 때 무엇을 넣고 무엇을 빼는가. 인용 강제·환각 방지·로컬 제약·번역 등을 어디에 어떻게 녹이는가.
2. Skills를 사용하지 않거나 1개만 사용하는 미니멀 구성으로 어디까지 가능한가.
3. **인용·스크린샷·하이퍼링크** 강제 정책을 단순 설정으로 보장 가능한가? 어떻게?
4. 단순 설정의 컨텍스트 소비량 예측 (CLAUDE.md 크기, Hook 출력 누적).
5. 단순 설정의 한계 — 어떤 워크플로우 추가 시 무너지는가.

### Branch 2.2 — Precision Configuration
관점: "정밀한 계층적 설정이 워크플로우 정확도와 토큰 효율을 극대화한다. 다층 CLAUDE.md, Skills 다수, Subagent 다수, Hook 다수."

조사 범위:
1. CLAUDE.md 계층(루트 + 워크플로우별 + 도메인별)을 활용한 정밀 설정의 실제 구조. 상속·오버라이드 패턴이 Claude Code에서 가능한가? (공식 문서 확인)
2. Subagent 분리(retriever, verifier, citer, fact-checker, translator, synthesizer 등)의 권한·도구·컨텍스트 격리 설계.
3. Skills 다수 운영 시 충돌·중복·우선순위 관리.
4. Hook 정밀 설계 — PreToolUse/PostToolUse/SessionStart/Stop/PreCompact 9개 이벤트별로 무엇을 검증·차단·기록할 것인가.
5. 정밀 설정의 유지보수 부담.
6. 정밀 설정의 토큰 비용.

---

## Teammate 3 — Orchestration Engineer

**Branch 3.1 (Lightweight) + Branch 3.2 (Advanced)** 동시 책임.

### Branch 3.1 — Lightweight Orchestration
관점: "단순한 순차 파이프라인이 가장 안정적이다. 단일 세션 내 sequential subagent 호출 + 파일 기반 상태 + 수동 재시도."

조사 범위:
1. QA 참모 워크플로우(질문→검색→캡쳐→인용→답변)를 단일 Claude Code 세션 내 순차 실행으로 구현할 때의 패턴.
2. 파일 기반 상태(JSON/YAML SOT)로 단계 간 데이터 전달. AgenticWorkflow 절대 기준 2(SOT)와 일치 여부.
3. 실패 감지·수동 재시도·에러 로깅의 단순 패턴.
4. 컨텍스트 윈도우 1M의 효율적 활용.
5. 경량 구성의 한계 — 어떤 질문 유형에서 무너지는가.

### Branch 3.2 — Advanced Orchestration
관점: "복잡한 멀티에이전트 워크플로우 자동 관리. ReAct 루프, 자동 재시도+폴백, 분기·병합, 검증 게이트, 카나리아 실행."

조사 범위:
1. 멀티 Subagent 병렬 실행 패턴 — Claude Code Subagent의 실제 동시 실행 한계, context isolation 수준, 결과 통합 방법.
2. ReAct, Self-RAG, CRAG, Reflexion 등 에이전틱 패턴이 Claude Code에서 실제 구현 가능한 형태.
3. 인용 검증 게이트(L0/L1/L2 quality gate 패턴) — AgenticWorkflow의 기존 4계층 게이트 참조 가능. QA 참모에 어떻게 적용?
4. 자동 재시도 + 폴백 체인의 Hook 기반 구현.
5. 카나리아 실행, 검색 결과 자기검증, 인용 정확도 자기 점수.
6. 고도 오케스트레이션의 디버깅 난이도, 비결정성, 재현 가능성 문제.

---

## Teammate 4 — Integration Specialist

**Branch 4.1 (Minimal Integration) + Branch 4.2 (Active Integration)** 동시 책임.

### Branch 4.1 — Minimal Integration
관점: "외부 의존 최소화 = 안정성·이식성·자립성. Claude Code + 표준 셸 도구 + Python 표준 라이브러리만으로 어디까지 가능한가."

조사 범위:
1. Claude Code 단독 + 셸 도구로 대체 가능한 외부 기능. PDF 텍스트 추출, HTML 파싱, 파일 시스템 검색 등.
2. 반드시 필요한 외부 의존 후보군과 각각의 안정성. 예: PDF 페이지 렌더링, 한글 OCR, 웹 다운로드.
3. Vector DB 없이 BM25 / 단순 grep 기반 검색의 도달 범위.
4. 최소 연동 구성의 이식성.

### Branch 4.2 — Active Integration
관점: "적절한 외부 도구 연동이 QA 참모의 정확도·속도를 극대화한다."

조사 범위 (각각 **로컬 실행 가능성 명시 필수**):
A. PDF/문서 처리 (PyMuPDF, pdfplumber, pdf2image, Marker, Docling, MinerU, GROBID, unstructured.io)
B. OCR (Tesseract, PaddleOCR, EasyOCR, Surya, PP-OCRv4)
C. Vector DB & 임베딩 (ChromaDB, Qdrant, LanceDB, FAISS, Milvus, Weaviate, pgvector / BGE-M3, E5-mistral, KoE5, KoSimCSE, Nomic-embed)
D. 로컬 LLM (Ollama, LM Studio, llama.cpp, vLLM, MLX, mlc-llm / Qwen2.5, Llama 3.x, Gemma 3, Phi-4, EXAONE, KULLM, Solar-mini)
E. 웹 크롤링·스크린샷 (Playwright, Puppeteer, Selenium, browser-use, httpx/requests + trafilatura/readability)
F. MCP 서버 (filesystem, fetch, sequential-thinking, memory 등)
G. 하이퍼링크 무결성 검증

---

## Teammate 5 — Theory Foundation Expert

**Branch 5.1 (Modern Agentic Theory) + Branch 5.2 (Established Automation Theory)** 동시 책임.

### Branch 5.1 — Modern Agentic Theory
관점: "최신 에이전틱·RAG 이론이 인용 정확도와 환각 억제의 미래를 결정한다."

조사 범위 (각각 **원저자/논문/발표년도/URL** 명시 필수):

A. **Agentic 추론 패턴**: ReAct (Yao et al., 2022) / Reflexion (Shinn et al., 2023) / Tree-of-Thoughts (Yao et al., 2023) / Plan-and-Solve / Multi-Agent Debate (Du et al., 2023) / Self-Refine (Madaan et al., 2023)

B. **RAG 발전사**: Vanilla RAG (Lewis et al., 2020) / Self-RAG (Asai et al., 2023) / CRAG (Yan et al., 2024) / GraphRAG (Microsoft, 2024) / HyDE (Gao et al., 2022) / Adaptive RAG (Jeong et al., 2024) / RAPTOR (Sarthi et al., 2024) / LongRAG (Jiang et al., 2024)

C. **인용·환각 억제 이론**: Citation-aware generation, attributed QA (e.g., AGREE, ALCE benchmark) / RAGAS, TruLens, ARES / Faithfulness vs Answer Relevance vs Context Precision 메트릭 / Verifiable generation (Bohnet et al.) / "Lost in the middle" (Liu et al., 2023)

### Branch 5.2 — Established Automation Theory
관점: "수십 년 검증된 원칙이 가장 신뢰할 기초다."

조사 범위:

A. **자동화 고전 원칙**: Unix philosophy (McIlroy, Kernighan & Plauger 1976) / Idempotency (REST 표준) / Bulkhead pattern, Circuit Breaker (Nygard, "Release It!" 2007) / Finite State Machines, Statecharts (Harel, 1987) / Separation of Concerns (Dijkstra, 1974) / DRY, Single Source of Truth / Infrastructure as Code

B. **정보 검색·문서 처리 고전**: Boolean retrieval, BM25 (Robertson & Zaragoza, 2009) / TF-IDF, vector space model (Salton) / Inverted index 구조 / Provenance / data lineage (W3C PROV) / Citation theory (Garfield, 1955)

C. **검증·신뢰성 원칙**: Defense in depth / Fail-fast vs fail-soft / Audit log immutability / Reproducibility — LLM 비결정성과의 충돌

### 핵심 통합 질문 (Theory teammate에게 강제 응답 요구)
1. Modern과 Classical의 상보성
2. 이론과 Claude Code 현실의 갭 (5+ 구체적 예)
3. 로컬 실행 제약이 이론 선택에 미치는 영향

---

## 모든 teammate 공통 마지막 섹션 강제

- **Branch X.1 vs X.2 충돌 지점**: 두 관점이 직접 충돌하는 항목 3개 이상.
- **두 관점의 합의**: 양쪽 모두 인정하는 사실.
- **🅿️ 파킹 로트**: 조사 중 발견했지만 자기 축 범위 밖인 사항 (외부 연동, 도메인 지식, 사용자 행동 등 카테고리별 분류).

## Agent ID 매핑 (재현성)

| Teammate | Agent ID | Total tokens | Tool uses | Duration ms |
|---|---|---|---|---|
| 1 Platform Capability | aec0bef00c458f80a | 107,856 | 38 | 488,457 |
| 2 Configuration Architect | acbd3163d4be7e756 | 108,617 | 25 | 445,929 |
| 3 Orchestration Engineer | ab0bb5baebc79402c | 76,461 | 15 | 337,822 |
| 4 Integration Specialist | afa3d69db3692b6d6 | 36,817 | 0 | 245,401 |
| 5 Theory Foundation Expert | abfb3bc54159602bc | 53,865 | 0 | 526,243 |
