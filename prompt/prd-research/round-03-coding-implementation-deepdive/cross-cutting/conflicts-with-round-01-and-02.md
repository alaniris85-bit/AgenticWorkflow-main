---
type: cross-cutting
analysis-kind: conflicts
round: round-03
sources:
  - ../../round-01-prd-direction/raw/teammate-1-workflow-architect.md
  - ../../round-01-prd-direction/raw/teammate-2-scenario-explorer.md
  - ../../round-01-prd-direction/raw/teammate-3-operator-analyst.md
  - ../../round-01-prd-direction/raw/teammate-4-sustainability-strategist.md
  - ../../round-02-tech-theory-deepdive/raw/teammate-1-platform-capability-researcher.md
  - ../../round-02-tech-theory-deepdive/raw/teammate-2-configuration-architect.md
  - ../../round-02-tech-theory-deepdive/raw/teammate-3-orchestration-engineer.md
  - ../../round-02-tech-theory-deepdive/raw/teammate-4-integration-specialist.md
  - ../../round-02-tech-theory-deepdive/raw/teammate-5-theory-foundation-expert.md
  - ../raw/teammate-1-workflow-orchestration-architect.md
  - ../raw/teammate-2-local-rag-specialist.md
  - ../raw/teammate-3-citation-page-capture-specialist.md
  - ../raw/teammate-4-skills-hooks-commands-developer.md
  - ../raw/teammate-5-verification-quality-coder.md
  - ../raw/teammate-6-state-recovery-coder.md
  - ../raw/teammate-7-web-research-integrator.md
  - ../raw/teammate-8-adversarial-coverage-auditor.md
created: 2026-04-27
purpose: 1차+2차+3차 결론 간 정합·상충·신규 식별 박제. 종합 단계 핵심 입력. 사용자 자기 점검 3층위(역방향) 직접 응답
local-execution-conflict: true
local-execution-note: "1차 일부 raw가 Branch A(API) 권고 포함 — 2차 anchor ②와 부분 충돌, 3차 본 라운드도 동일 anchor 유지. 본 파일이 그 충돌을 누적 박제."
cross-round-mapping: r01 ⟷ r02 ⟷ r03
---

# Round 01 ⟷ Round 02 ⟷ Round 03 — Conflicts, Alignments, New Findings

> 사용자 자기 점검 3층위(역방향) 요청 직접 응답: "2차·3차 간 상충, 버려진 후보, 재현 가능한 근거".

## 0. 사전 정리

- **1차 (round-01)**: 4 teammate × Branch A vs B 단일 축. PHASE 1만 실행.
- **2차 (round-02)**: 5 teammate × 5축 sub-Branch 동시 분기. PHASE 1만 실행. anchor ②가 Branch B 가정 강제.
- **3차 (round-03)**: 8 teammate (framework 5×2 변형 — 도메인 임계 +3 + 역방향 +1). PHASE 1만 실행. 1·2차 결정 위에 *코드 수준 구현 패턴* 추가.

---

## 1. 정합 (1차+2차+3차 같은 방향)

| # | 합의 | 1차 | 2차 | 3차 |
|---|---|---|---|---|
| AL3-01 | **Hybrid 권고** — 1차 T1 "Hybrid (Branch C)" + 2차 T4 "Phase 1→2→3 단계 도입" + 3차 T1 workflow.md 혼합 / T4 단계 빌드 로드맵 | r01 T1 | r02 T4 | r03 T1, T4 |
| AL3-02 | **결정론적 골격 + LLM 윤활** — 1차 14개 검증 스크립트 GMP 친화 + 2차 "결정적 + LLM" + 3차 5개 신규 검증기 (결정적 우선) | r01 T1 | r02 T2/T3/T5 | r03 T5 |
| AL3-03 | **단일 작성자 SOT (절대 기준 2)** | r01 모두 | r02 T3 3.1-B | r03 T1, T6 |
| AL3-04 | **Append-only audit log** — 1차 + 2차 PROV-DM/Schneier-Kelsey hash chain + 3차 verifier_log.jsonl + answer.audit.json | r01 T1 | r02 T5 5.2.B4 | r03 T5, T6 |
| AL3-05 | **계층 도메인 CLAUDE.md** — 1차 + 2차 path-scoped + 3차 일부 (T4 범용/특화 결정) | r01 T1 | r02 T2 | r03 T4 |
| AL3-06 | **인용 강제·할루시네이션 봉쇄** — 1차 @regulatory-citer + 2차 ALCE Citation Recall/Precision + 3차 5개 신규 검증기 + bbox 시각 검증 | r01 T1 Top 5 #3 | r02 T5 5.1.C2 | r03 T3, T5 |
| AL3-07 | **인간 sign-off gate** — 1차 + 2차 Self-RAG `[IsSup]` + 3차 verifier 루프 소진 후 자동 PASS 금지 | r01 T1 | r02 T5 5.1.B2 | r03 T5 §4 |
| AL3-08 | **DECISION-LOG 기반 변경 통제** | r01 T1 | r02 T2 2.2.A | r03 (간접 — framework-deviation.md) |
| AL3-09 | **Local-first 도구** — 1차 Branch B + 2차 60+ 도구 ✅/⚠️/❌ + 3차 Docling/PyMuPDF/Tesseract/PaddleOCR/BGE-M3/LanceDB 모두 ✅ | r01 (Branch B) | r02 T4 | r03 T2 |
| AL3-10 | **WebFetch/WebSearch ❌LOCAL-BLOCKED** | (1차 Q-β 가정) | r02 T1 | r03 T1, T4, T7, T8 |

## 2. 충돌 (라운드 간 다른 방향)

### 2.1. 1차 ⟷ 2차 (이미 r02에서 박제 — 본 파일은 변경 없음 + 3차에서 갱신)

| # | 충돌 | 1차 입장 | 2차 입장 | 3차 영향 |
|---|---|---|---|---|
| CF3-01 | **API-LLM 의존 권고** | r01 4 teammate 모두 Branch A 부분 권고 | r02 anchor ② 강제 → ❌LOCAL-BLOCKED | 3차 동일 anchor 유지. 단 G1 (질문 텍스트 API egress) 식별 — Q-σ 사용자 답변 필수 |
| CF3-02 | **Branch B 도구 호출 정확도** | r01: B 약점 (0.75-0.82) | r02: 비대칭 패턴(Claude 생성 + 로컬 비판)으로 우회 | 3차: T5 신규 검증기 5종이 비대칭 패턴 구체화 |
| CF3-03 | **한국어 GMP 정확도** | r01: B 미검증 | r02: EXAONE/Qwen2.5 + KoE5 + KoSimCSE | 3차 T2: BGE-M3 (KO+EN) + PaddleOCR korean — 명시 권고 |
| CF3-04 | **하드웨어 요구** | r01: B 48GB+ VRAM | r02: Apple Silicon MLX-LM + Qwen2.5-7B Q4 | 3차 T8 G8: 16GB Mac choke — Q-γ 사용자 답변 필수 |
| CF3-05 | **Annex 22 결정론** | r01: B 모델 weight 동결 | r02: 약한 재현성 (인용 사실 동일성) | 3차 T6: corpus_version_at_qa_time + frozen snapshot — 정합 |
| CF3-06 | **사용자 페르소나 P1-P4** | r01: 4 페르소나 분석 | r02: 미수행 | 3차: 미수행 — 1차 T3 결과 종합 단계에서 활용 |
| CF3-07 | **시나리오 매트릭스** | r01: 4영역 시나리오 | r02: 미수행 | 3차: framework PHASE 3 미실행 — 4-5차 후보 |
| CF3-08 | **TCO·deprecation·Annex 22 일정** | r01: 6/12/24개월 | r02: 미수행 | 3차: 미수행 — round-N Sustainability 후보 |

### 2.2. 2차 ⟷ 3차 (3차에서 새로 식별)

| # | 충돌·갱신 지점 | 2차 입장 | 3차 입장 | 해소 방향 |
|---|---|---|---|---|
| CF23-01 | **워크플로우 표현** | r02 T2 Configuration Architect: CLAUDE.md 6계층 + Subagent 6 토폴로지 + Skills 5종 + Hook 14 이벤트 매핑 | r03 T1: workflow.md 절차적+선언적 혼합 | 양립. 2차는 *어떤 컴포넌트*, 3차는 *어떤 코드 패턴*. 종합 단계에서 컴포넌트→패턴 매핑. |
| CF23-02 | **검증기 종류** | r02 T5 Theory: ALCE / RAGAS / TruLens / ARES / Faithfulness | r03 T5: 5개 신규 검증기 (Faithfulness/Existence/In-Context/Self-Consistency/Adversarial Reviewer) — 결정적 + LLM 혼합, 다른 모델 패밀리 권고 | 양립 — 2차의 이론을 3차가 코드 패턴으로 구체화. 단 RAGAS/TruLens는 SaaS → ❌LOCAL-BLOCKED 강제 (2차도 명시). |
| CF23-03 | **검증 게이트 단순성 vs 정밀** | r02 T2 Branch 2.1 Minimal: 단순 5 hooks 미만 + 1 skill | r03 T4: 10 reusable + 5 QA 특화 = 15+ 컴포넌트 | 충돌 명백. T4는 본 라운드 8 teammate 변형 결과 누적. T2 Minimal은 *최소 시작 옵션*, T4는 *완성 시점 추정*. **해소**: 단계 도입 (Phase 3.1 → 3.2). |
| CF23-04 | **PDF 도구 평가** | r02 T4: 60+ 도구 ✅/⚠️/❌ 분류 (Marker/Docling/MinerU/Surya/PaddleOCR/Tesseract 등) | r03 T2: 권장 스택 명시 (Docling+PyMuPDF / Tesseract+PaddleOCR / BGE-M3 / LanceDB / BGE-reranker-v2-m3) | 정합 — 3차가 2차의 평가 매트릭스 위에 *통합 패턴* 추가. 충돌 없음. |
| CF23-05 | **Self-RAG 파인튜닝** | r02 T5: 파인튜닝 전제 명시 — Q-9 파킹 (도메인 fine-tuning 별도 라운드) | r03: 파인튜닝 미언급 (cost/local 한계) | 정합 — 3차 T8 파킹 "G9 deep-fix"로 후속 라운드 후보. |
| CF23-06 | **Stop hook GitHub #34600 / PostToolUse blocking 불가** | r02 T1: 명시 식별 | r03: 미언급 | 변동 없음 — 3차는 코드 패턴 축이라 hook 버그 직접 다루지 않음. 기존 식별 유지. |

### 2.3. 3차 신규 식별 (1·2차에서 미언급)

| # | 신규 식별 | 출처 | PRD 영향 |
|---|---|---|---|
| N3-01 | **G1 — Anthropic API egress of confidential question text** (질문 자체가 leak surface) | r03 T8 | §Security/Data-Handling — pre-API egress redactor + ZDR 데이터 처리 posture 신설 |
| N3-02 | **G3 — 회고적 질의 (as-of date) lifecycle 산술** | r03 T8 | §Knowledge-Base Schema — `valid_from`/`valid_to`/`supersedes` 시점 인식 retrieval |
| N3-03 | **G4 — Authority hierarchy** (statute > reg > guidance > FAQ) | r03 T8 | §Answer Composition Rules — authority_rank 필드 + 상위 우선 |
| N3-04 | **G5 — "I don't know" UX 추상 계약** (verifier 루프가 거부 대신 그럴듯한 인용 *제조* 위험) | r03 T8 | §Failure Communication — 명시적 임계 + 템플릿 + 로그 |
| N3-05 | **G6 — Golden eval set + nightly regression** (코퍼스 업데이트 후 드리프트 정량화) | r03 T2, T8 | §Quality Assurance & Eval — 신뢰 선언 전 필수 |
| N3-06 | **G7 — Bootstrap (Apple Silicon vs Intel, MPS, Homebrew, uv lockfile + 모델 사전 다운로드 + checksum)** | r03 T8 | §Operations / Bootstrap — 단일 명령 설치 |
| N3-07 | **G15 — 인바운드 채널 (Telegram/Slack/카톡/email 브리지 부재)** | r03 T8 | §UX Surface — Q-υ 사용자 답변 필수 |
| N3-08 | **CR (Claude Code 실제 sub-agent 모델 천장)** — isolated context, mid-task P2P 메시징 불가, "분산 = 병렬 + 중앙 조인" 축퇴 | r03 T1 | §Orchestration — 분산 swarm 사용 범위 명시 (배치 인입에만) |
| N3-09 | **PyMuPDF 한국어 글리프 미렌더링 → Quartz `sips` 폴백** + **Preview.app `#page=` 무시 → AppleScript 폴백** | r03 T3 | §Citation Capture — Mac 특이성 명시 |
| N3-10 | **NFC 정규화 + 스마트 따옴표/리가처/NBSP 통일** — verbatim 검증 알고리즘 핵심 | r03 T3, T5 | §Citation Verification — 정규화 단일 진실 |
| N3-11 | **Web 스냅샷 트리플 (raw HTML + DOM + screenshot + sha256)** — JS 콘텐츠 + 변조 + 시각 분쟁 동시 방어 | r03 T7 | §Web Research — 스냅샷 의무 |
| N3-12 | **Trend ≠ Fact 구분** (`claim_type` 필드 + 트렌드 ≥3 corroborating + synthesis 노트) | r03 T7, T8 | §Web Research / §Answer Composition |
| N3-13 | **녹색 뱃지 금지 원칙** — 검증 ✅ 단일 토큰 출력 금지, 증거 자체 노출 (false confidence < no badge) | r03 T5 | §UX / §Verification — 단일 신호 금지 명문화 |
| N3-14 | **Verifier 루프 cost 정량 (40-60K 토큰/답변 + 60-120s)** + **상관 오류 회피 (다른 모델 패밀리 — Ollama Qwen/Llama)** | r03 T5 | §Cost Governance + §Verification |
| N3-15 | **5 상태 면 분해 (질문/코퍼스/증거/아카이브/트렌드) + SQLite 아카이브 + LanceDB 옵션** | r03 T6 | §State Management |
| N3-16 | **머신 스왑 tar 번들 LOCAL-OK** + **멀티-Mac sync는 단일 Mac 원칙 명문화** (LanceDB/SQLite-WAL 잠금 충돌) | r03 T6, T8 | §Operations / Backup |
| N3-17 | **Anchor ②의 의미 재확인 (Q-λ)** — "데이터·코퍼스만 로컬" vs "추론까지 100% 로컬" — Claude Code Max 자체가 클라우드 추론이므로 후자이면 시스템 전면 재설계 | r03 open-questions | 사용자 답변 필수 — 미답 시 v1 정의 모호 |

## 3. 1·2차에서 식별됐으나 3차에서 미언급 (버려진 후보 잔재)

| 항목 | 1·2차 출처 | 3차 미언급 사유 | 종합 영향 |
|---|---|---|---|
| 사용자 페르소나 P1-P4 (R&D / Pilot / GMP / RA CMC) | r01 T3 Operator Analyst | 본 라운드는 코딩 축에 한정 | 종합 단계에서 r01 T3 결과 그대로 활용 |
| 4영역 자동화 시나리오 매트릭스 | r01 T2 Scenario Explorer | 본 라운드는 코딩 축, framework PHASE 3 미실행 | round-N 후보 |
| TCO·deprecation·Annex 22 시행 | r01 T4 Sustainability | 본 라운드 미수행 | round-N Sustainability 후보 |
| Self-RAG 파인튜닝 | r02 T5 5.1.B2 | 비용·로컬 한계 | T8 파킹 G9 deep-fix |
| ReAct/Reflexion/Tree-of-Thoughts/Plan-and-Solve/Multi-Agent Debate/Self-Refine | r02 T5 5.1.A | 본 라운드는 *코드 패턴*에 한정. 이론은 r02에서 충분 | 종합 시 r02 T5 그대로 |
| Lost-in-Middle (Liu 2023) | r02 T5 | 1M 컨텍스트 한계 — r02에서 식별 | 본 라운드 T2 RAG token 예산에 간접 반영 |
| LLM 자기 평가 약점 (Huang/Stechly/Tyen 2023) | r02 T5 | 본 라운드 T5 "다른 모델 패밀리" 권고가 직접 응답 | 정합 |

## 4. 종합 단계 입력

본 파일이 종합 단계에 제공하는 것:

- **AL3-01 ~ AL3-10**: 1·2·3차 합의 10건 — PRD 본문 작성 시 *흔들림 없는 골격*
- **CF3-01 ~ CF3-08**: r01 ⟷ r02 충돌 8건 — r02 anchor ② 우선 + 일부 유보
- **CF23-01 ~ CF23-06**: r02 ⟷ r03 충돌 6건 — 모두 양립 또는 단계 도입으로 해소
- **N3-01 ~ N3-17**: r03 신규 식별 17건 — 1·2차에서 누락된 것, PRD 섹션별 직접 매핑
- **버려진 후보 7건**: 종합 시 r01·r02 결과 활용 또는 round-N 트리거

종합 시 권장: 본 파일을 *PRD 섹션 결정의 1차 입력*으로 사용. 합의 영역은 직접 골격, 충돌 영역은 해소 방향 선택, 신규 식별은 PRD 신설 섹션.
