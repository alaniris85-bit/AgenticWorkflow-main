---
type: context
context-kind: teammate-config
round: round-03
created: 2026-04-27
purpose: 본 라운드 8 teammate에게 부여한 자기소개·임무·산출 형식 원문 보존 (Agent prompt 그대로). 재현성·재실행을 위한 SOT.
preservation-rule: 변경·요약 금지. teammate에게 실제로 전달된 prompt 그대로.
local-execution-conflict: false
---

# Round 03 — Teammate Configuration

본 파일은 8 teammate에게 던진 prompt 원문을 보존한다. 모든 raw 보고서의 `original-prompt-ref` frontmatter가 본 파일의 해당 섹션을 가리킴.

**공통 시스템 맥락 (모든 teammate에 동일 주입)**:
```
대상 시스템: 한국 QA 직무 종사자의 개인 참모 시스템.
- 핵심 요구: 상사·유관부서가 던진 규제·트렌드·방향성 질문에 대해, 원문 페이지 캡쳐 이미지 + 하이퍼링크가
  강제로 포함된 인용을 붙인 답변을 제공.
- 도메인: 의료기기/제약/식품/화학 등 규제산업 추정. 한국 식약처(MFDS), FDA, EMA, ICH, ISO 등
  규제 문서 + 업계 트렌드 처리.
- 로컬 실행 불변(절대): 사용자 개인 컴퓨터(macOS Darwin 25.2.0)에서만 작동.
- 1인 사용자, Claude Code Max 구독 보유, 추가 도구는 로컬 설치 가능.
- 기존 자산: AgenticWorkflow 하네스 (CLAUDE.md, soul.md, hooks/skills/agents 인프라 일부 보유).
```

**공통 출력 형식 강제**:
- 6필드 구조: 실제 구현 패턴 / 전제 / 트레이드오프 / 한계 / 반증 사례 / 🏷️ LOCAL 태그
- LOCAL 3-tier: ✅LOCAL-OK / ⚠️LOCAL-PARTIAL / ❌LOCAL-BLOCKED + 근거
- 의사 코드 또는 구조 예시 필수 (추상적 "더 좋다" 금지)
- 마지막 섹션: Branch X.1 vs X.2 충돌 + 합의 + 🅿️ 파킹 로트 (해당하는 teammate)
- 길이 제한 없음 (절대 기준 ① — 깊이가 절대 기준).

---

## Teammate 1 — Workflow + Orchestration Architect

**Framework Branch 1.1+1.2+2.1+2.2 결합 (4 Branch 통합 책임).**

대상 시스템 + 절대 기준 안내 + 다음 임무:
- Branch 1.1+1.2 — workflow.md **선언적 vs 절차적** 설계 (QA 인용 도메인 적용). ~3 task block 골격 작성. 6필드 + LOCAL 태그.
- Branch 2.1+2.2 — **중앙형 Orchestrator vs 분산 Agent Swarm**. Sub-agent 분배(@retriever, @citer, @drafter, @reviewer, @fact-checker, @translator). Claude Code 실제 sub-agent 모델 한계(isolated context, SendMessage)에서 "분산 오케스트레이션의 실제 천장" 답변 강제.
- Reverse check (~100단어): 본 조사가 틀릴 수 있는 곳.
- Output: 워크플로우 패턴 / 오케스트레이션 패턴 / 로컬 위험 / 역방향 / 파킹로트.

---

## Teammate 2 — Local RAG Specialist (도메인 임계 — framework 외)

대상 시스템 + 절대 기준 + 다음 임무:
- 규제 PDF의 로컬 인입·임베딩·검색을 통한 페이지 정확 인용 인덱스 설계.
- 8 sub-question: PDF 파싱(Docling/PyMuPDF/pdfplumber/unstructured/marker/Docling/MinerU/Adobe API) / 청킹 전략(고정 vs 섹션-aware vs 계층) / 임베딩(BGE-M3/E5/nomic vs OpenAI/Voyage/Cohere) / 벡터DB(LanceDB/Qdrant/Chroma/SQLite-vec/DuckDB+VSS/FAISS vs Pinecone/Weaviate Cloud) / 하이브리드 BM25+vec + 리랭커 / 구조화 메타데이터 / 업데이트·버전 / Claude Code 통합 패턴(Bash CLI vs MCP vs prompt-injected).
- 모든 도구에 LOCAL 3-tier 태그 + 근거.
- 도메인 특화 실패 모드 Top 3.
- 사용자 결정 변수 ≤4.
- Reverse check.

---

## Teammate 3 — Citation & Page-Capture Specialist (도메인 임계 — framework 외)

대상 시스템 + 절대 기준 + 다음 임무:
- 페이지 PNG 캡처 + 하이라이트 + Mac 하이퍼링크 + verbatim 검증.
- 5 sub-area: 캡처(PyMuPDF/pdf2image/Poppler/Quartz/sips, 한국어 글리프/스캔/회전 케이스) / 하이라이트(search_for+quads, bbox 폴백) / Mac `file://#page=N` 호환성(Skim/Chrome/Firefox/Safari/Preview/Acrobat) / 인용 레코드 스키마(SHA-256 동결) / 환각 가드(2-pass: text-on-page + 시각 재독) / KO+EN 정규화(NFC vs NFKC, 스마트 따옴표).
- citation_record JSON 스키마.
- Verifier loop pseudocode.
- 알려진 실패 모드 ≥5.
- LOCAL 태그 모든 도구에.
- Reverse check.

---

## Teammate 4 — Skills/Hooks/Commands Developer

**Framework Branch 3.1+3.2 결합.**

대상 시스템 + 절대 기준 + 다음 임무:
- Step 1 — 기존 AgenticWorkflow 인프라 감사(CLAUDE.md, AGENTS.md, .claude/settings.json, hooks/scripts, skills, agents, commands).
- Step 2 — 재사용 가능 vs 적응 필요 vs 신규 빌드 분류.
- Step 3 — Branch 3.1(범용) vs 3.2(특화) 결정 per component.
- Step 4 — 신규 컴포넌트 제안 (sub-agents, skills, hooks, commands, MCP) + LOCAL 태그.
- Reverse check.

---

## Teammate 5 — Verification & Quality Coder

**Framework Branch 4.1+4.2 결합.**

대상 시스템 + 절대 기준(특히 검증 비용 허용 강조) + 다음 임무:
- Step 1 — 기존 4계층 게이트(L0/L1/L1.5/L2) + validate_*.py 스크립트 매핑.
- Step 2 — Strict vs Selective per task (ingestion/retrieval/drafting/citation insertion/citation verification/trend digest/translation).
- Step 3 — 신규 검증기 설계 (Citation Faithfulness/Source Existence/Quote-in-Context/Self-Consistency/Adversarial Reviewer) + 의사 코드 + LOCAL 태그.
- Step 4 — 비용·지연 현실 (토큰·시간·재시도 발산 처리).
- Step 5 — 규제 환각 패턴 (5+).
- Reverse check.

---

## Teammate 6 — State & Recovery Coder

**Framework Branch 5.1+5.2 결합.**

대상 시스템 + 절대 기준 + 다음 임무:
- Step 1 — 기존 SOT/Context Preservation 메커니즘 read (save/restore_context.py, _context_lib.py, generate_context_summary.py, knowledge-index.jsonl).
- Step 2 — 5 상태 면 (질문/코퍼스/증거/아카이브/트렌드) 각각 file vs state machine 결정 + 스키마 예시.
- Step 3 — 단일 작성자 규율 (Orchestrator only writes SOT).
- Step 4 — 복구 시나리오 (압축/`/clear`/머신 스왑/재현 가능성).
- Step 5 — File vs DB (SQLite/LanceDB/markdown).
- Reverse check.

---

## Teammate 7 — Web Research Integrator (도메인 임계 — framework 외)

대상 시스템 + 절대 기준 + 다음 임무:
- Step 1 — 소스 분류 (FDA/MFDS/EMA/PMDA/ICH/PIC/S/ISPE/peer-company/professional forums/Korean QA blogs).
- Step 2 — Claude Code WebFetch/WebSearch 한계 + Playwright sub-agent 보강 + RSS + Wayback.
- Step 3 — 웹 인용 레코드 스키마 (raw HTML + rendered DOM + screenshot + sha256).
- Step 4 — 트렌드 digest pipeline (스케줄링: loop/schedule/launchd headless).
- Step 5 — 실패 모드 (≥4): 가상 URL, stale pretraining, JS 미렌더링, ToS 위반.
- Reverse check (특히: 한국 규제 뉴스 quality, "trend" vs "fact" 구분).

---

## Teammate 8 — Adversarial Coverage-Gap Auditor (역방향 점검 — framework PHASE 4 별도 teammate화)

대상 시스템 + 절대 기준 + 다음 임무:
- 다른 7 teammate가 다루지 않은 "blind spot" ≥12개 식별.
- Focus 영역: 운영(부트스트랩/업데이트/백업) / 보안·데이터 처리 / 컴플라이언스(GDPR/HIPAA/PIPA) / 자원 천장 / UX 표면(Slack/Telegram 브리지) / 다국어 현실 / 롱테일 엣지 케이스 / 비용·할당량 / 관측성 / 테스트 전략 / 실패 커뮤니케이션 / 규제 lifecycle / 권위 위계.
- 갭별: 이름 / PRD 섹션 매핑 / LOCAL 태그.
- Top 5 가장 빠뜨릴 위험 + 상세 근거.
- Cross-cutting concerns.
- 사용자 답변 필요 질문 ≤6.

---

## 모든 teammate 공통 마지막 섹션 강제

- 의사 코드 또는 구조 예시 (추상 금지)
- LOCAL 3-tier 모든 선택지에 부착 + 근거
- 🅿️ 파킹 로트 (해당 teammate)
- Reverse check (~100 단어)

## Agent ID 매핑 (재현성)

| Teammate | Agent ID | Total tokens | Tool uses | Duration ms |
|---|---|---|---|---|
| 1 Workflow + Orchestration Architect | ab4b9a478250a3b37 | 65,262 | 12 | 141,940 |
| 2 Local RAG Specialist | ae01449c9adf894c1 | 21,834 | 0 | 55,567 |
| 3 Citation & Page-Capture Specialist | ad415d882e0975520 | 41,822 | 13 | 130,494 |
| 4 Skills/Hooks/Commands Developer | (Explore agent — agent ID 미반환) | N/A | N/A | N/A |
| 5 Verification & Quality Coder | a1acd8804ff6518a5 | 45,285 | 8 | 119,269 |
| 6 State & Recovery Coder | (Explore agent — agent ID 미반환) | N/A | N/A | N/A |
| 7 Web Research Integrator | a33f153a3d478a71f | 27,214 | 3 | 78,953 |
| 8 Adversarial Coverage-Gap Auditor | a67c6d97b31cc188e | 34,206 | 10 | 126,858 |

> 참고: T4·T6는 Explore subagent_type을 사용 — agent ID 미반환은 본 라운드 한계로 박제.
