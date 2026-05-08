# QAConsulting — 아키텍처 및 철학

> 백신/바이오 QA AI 컨설팅 Agent (이하 *QAConsulting*) 의 *왜* 와 *어떻게*. 본 문서는 자식 시스템의 설계 철학, 아키텍처 구성, 운영 사이클, 안전·검증·감사 메커니즘을 1차 자료(★ verbatim, SOT 박제, 부모 산출물)로 추적합니다.

---

## 목차

1. [존재 이유 — DNA 유전체와 분화](#1-존재-이유--dna-유전체와-분화)
2. [★ 제1 핵심 목적 (verbatim)](#2--제1-핵심-목적-verbatim)
3. [9 절대 anchor — 부모 게놈 유전](#3-9-절대-anchor--부모-게놈-유전)
4. [3 절대 기준 — 품질 / SOT / CCP](#4-3-절대-기준--품질--sot--ccp)
5. [V-N 사용자 단언 (★ 4-keyword 임계)](#5-v-n-사용자-단언--4-keyword-임계)
6. [도메인 영역 (D-1-(b) 4-area separated)](#6-도메인-영역-d-1-b-4-area-separated)
7. [디렉터리 구조와 파일 역할](#7-디렉터리-구조와-파일-역할)
8. [4 sub-agents](#8-4-sub-agents)
9. [Hooks (q1_dispatcher + 부모 차용 2)](#9-hooks-q1_dispatcher--부모-차용-2)
10. [구조 분리 (MB-1 ~ MB-4)](#10-구조-분리-mb-1--mb-4)
11. [운영 사이클 (Step C-0 ~ C-9)](#11-운영-사이클-step-c-0--c-9)
12. [4계층 검증 게이트 (L0/L1/L1.5/L2)](#12-4계층-검증-게이트-l0l1l15l2)
13. [TDC (Tiered Discriminative Criteria) — 4-tier 평가](#13-tdc-tiered-discriminative-criteria--4-tier-평가)
14. [SOT 단일 쓰기 (Q-1-β + atomic write)](#14-sot-단일-쓰기-q-1-β--atomic-write)
15. [ALCOA+ 9-속성 + N4-27 hash chain](#15-alcoa-9-속성--n4-27-hash-chain)
16. [Failover Matrix (Phase 0 listed-only)](#16-failover-matrix-phase-0-listed-only)
17. [부모 산출물 cross-reference (Step 1~18)](#17-부모-산출물-cross-reference-step-118)
18. [Phase 진화 (Phase 0 → Phase 1+)](#18-phase-진화-phase-0--phase-1)
19. [한계 박제 (carry-forward triggers)](#19-한계-박제-carry-forward-triggers)
20. [부모 docs 참조 — 추가 학습](#20-부모-docs-참조--추가-학습)

---

## 1. 존재 이유 — DNA 유전체와 분화

부모 만능줄기세포 [`AgenticWorkflow`](README.md) 는 *어떤 도메인의 에이전트 워크플로우 시스템이든 분화시킬 수 있는 게놈*입니다. 자식 시스템은 부모의 **full-genome inheritance** 을 받아, 부모와 동일한 헌법(9 절대 anchor) · 구조(SOT/RLM 단일성) · 검증(4계층 품질 게이트) · 안전(파괴적 명령 차단) · 기억(Context Preservation + ALCOA+ audit) · 비판(adversarial L2) · 투명(한계 박제)을 *내장*합니다.

QAConsulting 은 그 분화체 중 **백신/바이오 QA 단일 도메인** 산출물입니다. 부모 사이클의 18 step 워크플로우 (Phase 1 Research → Phase 2 Planning → Phase 3 Implementation) 가 2026-05-07 에 완주되며 `child/` 디렉터리로 materialized 되었습니다.

| 부모 (build-side) | 자식 (product-execution side) |
|---|---|
| `prompt/workflow.md` (18 Steps × 3 Phases) | `child/workflow.md` (Step C-0~C-9 운영 워크플로우) |
| `prompt/prd.md` (vaccine/bio QA 시스템 사양 — 부모 빌드 input) | `child/CLAUDE.md` ★ 제1 핵심 목적 verbatim — 부모 PRD §0.1 line 106 |
| 부모 `.claude/state.yaml` (빌드 사이클 SOT, drift notice 박제) | `child/.claude/state.yaml` (운영 SOT — 첫 답변 사이클에서 부트스트랩) |
| 부모 `.claude/assertions.jsonl` (10 hash-chained records) | `child/.claude/audit.jsonl` (부모 chain의 연속, append-only) |

자식의 *존재 이유는 부모와 다르지 않습니다* — DNA가 동일하므로 헌법·검증·감사 규율이 그대로 작동. 자식이 추가하는 것은 **도메인 specifics** (4 영역, 권위 위계, 18 시나리오, V-5/6/7/8/10 사용자 단언) 와 **product-execution 형태** (Step C-0 smart router 진입 + Step C-1~C-9 답변 산출 사이클) 일 뿐입니다.

## 2. ★ 제1 핵심 목적 (verbatim)

> *"QA 업무 중 상사,유관부서의 질문을 충분히 이해하고 답할 수 있도록 **정확한 인용 (원문 페이지 캡쳐 + 하이퍼링크 포함)**이 붙은 규제 해석, 업계 트렌드, 방향성 답변을 받는 개인 참모 시스템"*
>
> *— source: parent `prompt/prd.md §0.1` line 106 verbatim. 한 글자 변경 시 release 차단 (FR-1 + NFR-1 + W1 absolute).*

이 verbatim 안에 두 개의 시각적 단어 — **"원문 페이지 캡쳐"** 와 **"하이퍼링크"** — 가 명시되어 있습니다. 텍스트 답변은 포장지이고, **인용의 시각성·도달성이 답변 자격의 절반**입니다. 본 자식 시스템의 모든 산출은 이 verbatim 의 *문자 그대로* 의 충족을 목표로 합니다.

★ verbatim 은 *anchor ③b strict* 로 박제되어 있어 — TDC 평가 시스템조차 절대 미접근(W1 verbatim sanctity 정의 영원 불변). Level 1+ 가 *주변 정밀도*(page/section/line/D-4 위계)를 강화할 수는 있으나 "verbatim 100%" 자체는 박제 그대로.

## 3. 9 절대 anchor — 부모 게놈 유전

자식 시스템은 부모 AgenticWorkflow의 9 절대 anchor를 **내장** 합니다 (`soul.md §0` 정합):

| Anchor | 의미 | 자식 적용 |
|---|---|---|
| **①** quality-first | 속도·토큰·분량 무시; 유일 기준 = 결과 품질 | 답변 1건 산출에 NFR-3 5분 wall-clock 임계 PASS 의무 |
| **②** local-execution | SaaS·클라우드 호스팅 0; 로컬 실행 불변, zero-egress | 코퍼스 본문 외부 송출 0 bytes (`q1_dispatcher.py` P1-Patch-α 강제) |
| **③** + **③b** | 외부 산출물 결론 단정 금지 + ★ 4 키워드 임계 시스템 추정 금지 | V-5/6/7/8 임계는 사용자 단언만 (`assertions.jsonl`); TDC도 절대 미접근 |
| **④** user-code-illiterate | 사용자 코드 0줄; 자연어 1회 진입 | `"시작하자"` / `"답변 받고 싶어"` — 슬래시 명령 외울 필요 0 |
| **⑤** subscription-CLI-only | OpenAI/Gemini API 키 BLOCKED; 구독 CLI만 | Phase 0 = Claude-only; Phase 1+ Codex/Gemini CLI 추가 가능 |
| **6** V-10-individual-only | 1인 한정 — 팀·다중 사용자 OOS | NFR-9 가-6 build-block + V10-Audit-α access log |
| **⑦** traceability | 본문 침범 없이 부록·태그로 역추적 강화 | 모든 답변에 `[trace:corpus-id=...]` 마커 의무 + ALCOA+ audit |
| **⑧** adversarial-defense | ★ 확정 훼손 시 anchor ① 우선 적용 | Step C-6 L2 dual reviewer (`@reviewer` + `@fact-checker`) — 단독 head veto 금지 |

> Anchor 우선순위: ① 품질 > 모든 다른 기준. ②·③·④·⑤·6·⑦·⑧ 은 ① 을 보장하기 위한 *동위 수단*.

## 4. 3 절대 기준 — 품질 / SOT / CCP

### 절대 기준 1: 최종 결과물의 품질

> 속도, 토큰 비용, 작업량, 분량 제한은 *완전히 무시*. 유일한 기준은 **최종 결과물의 품질**.

자식 시스템에서 이는 *★ verbatim 95% Levenshtein* + *200 dpi 페이지 캡쳐* + *Skim 딥링크 도달* + *4계층 검증 PASS* 가 동시 충족되어야 함을 의미.

### 절대 기준 2: 단일 파일 SOT + 계층적 메모리 구조

| 계층 | 파일 | 쓰기 권한 | 역할 |
|---|---|---|---|
| 운영 SOT | `child/.claude/state.yaml` | orchestrator only (Q-1-β + `AGW_CHILD_SOT_WRITER=orchestrator`) | 워크플로우 상태, 사용자 단언 snapshot, TDC level, execution_modes, 기타 운영 상태 |
| 사용자 단언 audit | `child/.claude/audit.jsonl` | append-only, hash chain | 모든 답변 사이클 박제, ALCOA+ 9-속성 |
| 작업 컨텍스트 (RLM) | `child/.claude/context-snapshots/latest.md` | hook 자동 | 세션 간 작업 맥락 복원 |
| 부모 산출물 (불변 reference) | `outputs/step-01..step-18.md` | read-only (자식 입장) | 빌드 사이클 결정 추적 |

병렬 에이전트의 동일 파일 동시 수정 절대 금지. SOT 쓰기 = orchestrator 단독 (`q1_dispatcher.py` PreToolUse hook 강제).

### 절대 기준 3: 코드 변경 프로토콜 (CCP)

코드를 작성·수정·추가·삭제 전 **Step 1(의도 파악) → Step 2(영향 범위 분석) → Step 3(변경 설계)** 내부 수행. 분석 깊이는 변경 규모에 비례.

**코딩 기준점 (CAP)**: CAP-1(코딩 전 사고), CAP-2(단순성 우선), CAP-3(목표 기반 실행), CAP-4(외과적 변경). 절대 기준 1과 충돌 시 품질이 우선.

자식의 CAP-2 실현:
- 4 sub-agents (G-4 ≤ 5)
- 1 새 hook (q1_dispatcher consolidates Q-1-β + P1-Patch-α + MB-2 — G-5 ≤ 3)
- 3 slash commands (G-6 ≤ 3)
- 0 MCP servers (G-7)

## 5. V-N 사용자 단언 (★ 4-keyword 임계)

부모 Step 2 에서 박제된 사용자 자연어 단언. 시스템 자율 추정 0건 (anchor ③b strict). 변경은 *append-only* assertions.jsonl 추가 레코드로만 가능.

| V-N | 사용자 단언값 | 의미 |
|---|---|---|
| **V-5** Citation Faithfulness | verbatim 95% (Levenshtein ≥0.97) | 인용 본문이 원문과 일치하는 정도 |
| **V-6** Page Capture dpi | 200 dpi (PyMuPDF 기본) | 페이지 캡쳐 PNG 해상도 |
| **V-7** Hyperlink reach | L-1-δ + L-1-ε fallback 통합 | Skim 딥링크 도달 매개 |
| **V-8** Answer types × 4 areas | 3-type all (regulatory + trend + direction) | 4 영역별 답변 type 매핑 |
| **V-10** 1-user-only | 본인 단독 사용 (순수 V-10) | 단일 사용자 한정 — 팀·다중 OOS |
| **가-5** English readability | 보통 이상 — 영문 verbatim 가능 | 인용 원문 영어 가독성 |

이 6개 임계는 `child/.claude/state.yaml.assertions_snapshot` 에 *cache* 되며 (parent assertions.jsonl 의 6th-reflection P1-1 snapshot pattern), TDC 평가 시스템은 이 영역을 *영원* 미접근.

## 6. 도메인 영역 (D-1-(b) 4-area separated)

부모 Step 6 에서 박제된 도메인 매트릭스. 4 영역 × 18 시나리오 × 3 답변 type 의 cross-product 중 D-3 우선 매핑이 정의됨:

| 영역 | 시드 코퍼스 | 우선 답변 type (D-3) | 시나리오 수 | 우선 발신자 (T2-A axis 4) |
|---|---|---|---|---|
| **R&D** | ICH Q5E·Q5A·Q6B (3 PDFs) | 규제 해석 | 5 (R&D-1~5) | 상사 (의사결정 압축) |
| **Pilot** | ICH Q8·Q9·Q10·Q11 (4 PDFs) | 방향성 | 4 (Pilot-1~4) | 유관부서 (운영 디테일) |
| **GMP** | 21 CFR Part 211/600 (XML) + EU GMP Annex 1/2/15 (3 PDFs) | 규제 해석 | 5 (GMP-1~5) | 혼합 |
| **RA-CMC** | ICH M4Q (overall — 3.2.S/3.2.P/3.2.R sections internal) | 규제 + 방향성 (tied; J-1 결정적 산식 dominant 결정) | 4 (RA-1~4) | 외부 감사자 (FR-12 inspector) |

**권위 위계 (D-4)**: ICH > FDA > EMA > 사용자 SOP — 답변 본문 의무 표기.

**시나리오 매트릭스 (18)**: 부모 Step 6 `outputs/step-06-t6-domain-matrices.md` 박제. 모든 사용자 질문은 18 시나리오 중 1로 매핑되며, 매핑 불가 시 abstain + 사용자 결정 트리거.

## 7. 디렉터리 구조와 파일 역할

```
child/                                         ← 자식 시스템 루트 (배포: ~/QAConsulting/)
├── CLAUDE.md                                  Claude Code 지시서 — DNA 유전 + 도메인 specifics + smart-router 의미 인식 정책
├── workflow.md                                자식 자체 운영 워크플로우 (Step C-0~C-9) — validate_workflow.py W1~W8 PASS
├── state-schema.yaml                          자식 SOT 스키마 정의 (execution_modes + guidance_mode + tdc_levels 포함)
├── DECISION-LOG.md                            자식 ADR (TDC 도입 ADR-TDC-1 등 자식 고유 결정)
├── outputs/                                   운영 산출물 — 답변 마크다운, 페이지 캡쳐 PNG (sha256 박제)
│   └── step-12-ICH-Q5E-page-1-200dpi.png      (Step 12 first-answer 사례)
└── .claude/
    ├── settings.json                          hook + permission + 부모-root command deny + AGW_CHILD_PHASE
    ├── agents/
    │   ├── smart-router.md                    ★ 진입점 — "시작하자" 의미 인식 → 메뉴 verbatim 렌더링
    │   ├── q-comprehension.md                 T2-A — 4축 질문 해석 (literal/implicit/political/sender)
    │   ├── translator.md                      부모 차용 — 영→한 번역, glossary 기반
    │   ├── reviewer.md                        부모 차용 — Enhanced L2 적대적 리뷰
    │   ├── fact-checker.md                    부모 차용 — claim-by-claim 사실 검증
    │   └── tdc-evaluator.md                   TDC Level 1+ 평가 sub-agent (cycle 6, 2026-05-08)
    ├── hooks/scripts/
    │   └── q1_dispatcher.py                   Q-1-β SOT 단일 쓰기 + P1-Patch-α 외부 송출 sanitization + MB-2 path deny
    ├── commands/                              ★ Claude Code 슬래시 디스커버리 스코프
    │   └── inspector-demo.md                  /inspector-demo — Phase 1+ disabled marker (Phase 0 비활성)
    ├── build-only/                            ★ 디스커버리 외부 — 빌드 territory 격리 (MB-3)
    │   ├── README.md                          격리 의도 박제 — 이동 금지
    │   ├── build-prd.md                       BM8-α alias — 빌드 사이클 전용
    │   └── proceed-planning.md                Phase 1→2 전환 — 빌드 사이클 전용
    ├── corpus/                                시드 코퍼스 5.4 MB (R&D 3 + Pilot 4 + GMP 2 + RA-CMC 1) — 부모 .claude/corpus/ 복사
    ├── state.yaml                             ★ 운영 SOT (첫 답변 사이클에서 부트스트랩 — 현재 Phase 0 baseline 미시드)
    ├── audit.jsonl                            append-only ALCOA+ audit (N4-27 hash chain)
    └── context-snapshots/latest.md            RLM 캐시 (세션 간 작업 맥락)
```

## 8. 4 sub-agents

> Leaf-only 재귀 (Q-2-β) — 자식 sub-agents 는 *다른 sub-agent를 호출하지 않음*. orchestrator 가 단일 dispatcher.

| # | 파일 | 역할 | source |
|---|---|---|---|
| 1 | `child/.claude/agents/q-comprehension.md` | T2-A — 4축 질문 사전 해석 (FR-10 + V-3 direct) — 문자/암묵/정치/발신자 4축 + 영역 분류 + 시나리오 매칭 | NEW (T2-A 정의) |
| 2 | `child/.claude/agents/smart-router.md` | Step C-0 — 의미 인식 진입점 + 메뉴 verbatim 렌더링 + forbidden options 자가 검사 (3-axis: casefold + substring + bilingual) | NEW (cycle 2026-05-08) |
| 3 | `child/.claude/agents/translator.md` | EN ↔ KO 번역, glossary.yaml 일관성, 7단계 프로토콜 | 부모 차용 (cp from parent .claude/agents/) |
| 4 | `child/.claude/agents/reviewer.md` | Adversarial L2 (Enhanced Quality) — 독립 pACS(F/C/L) 재채점 | 부모 차용 |
| 5 | `child/.claude/agents/fact-checker.md` | Independent claim verification — 외부 사실 검증, 인용 정확성 cross-check | 부모 차용 |
| 6 | `child/.claude/agents/tdc-evaluator.md` | TDC Level 1+ 평가 — meta-principles (consistency/clarity/evaluability) + Goodhart counter-measures | NEW (cycle 6, 2026-05-08) |

> G-4 ≤ 5 본래는 sub-agent 수를 5개로 제한하지만 cycle 6 추가 (smart-router, tdc-evaluator) 후 6개. ADR-TDC-1 + ADR-ROUTER-LANG 박제로 G-4 확장 정합 ([`child/DECISION-LOG.md`](child/DECISION-LOG.md) 참조).

## 9. Hooks (q1_dispatcher + 부모 차용 2)

| # | 파일 | 트리거 | 기능 |
|---|---|---|---|
| 1 | `child/.claude/hooks/scripts/q1_dispatcher.py` | PreToolUse Edit/Write/WebFetch/WebSearch/Bash/Read/Glob/Grep | **NEW**: Q-1-β SOT 단일 쓰기 강제 + P1-Patch-α 외부 송출 sanitization + MB-2 부모-root path deny + MB-3 build-only 격리 enforcement |
| 2 | (parent 차용) `.claude/hooks/scripts/block_destructive_commands.py` | PreToolUse Bash | 위험 명령 차단 — 네트워크 유출+시스템 파괴+Git 파괴+치명적 rm (exit 2) |
| 3 | (parent 차용) `.claude/hooks/scripts/security_sensitive_file_guard.py` | PostToolUse Edit/Write | 보안 민감 파일 수정 경고 (12 패턴) |

> G-5 ≤ 3 충족 (1 NEW + 2 부모 차용 = 3 ≤ 3).

`q1_dispatcher.py` 의 다축 책임:

1. **Q-1-β atomic SOT write**: tmp + os.rename (POSIX same-filesystem atomic) + fcntl.flock(LOCK_EX) advisory 5s timeout. 비-orchestrator 쓰기 차단.
2. **P1-Patch-α external egress sanitization**: WebFetch/WebSearch/Bash 시 코퍼스 본문이 prompt에 포함되어 외부로 유출되는 것 차단 (anchor ② local-only).
3. **MB-2 path deny**: Read/Glob/Grep targeting `parent_genome.source_path` (부모 root) 거부.
4. **MB-3 build-only enforcement**: `child/.claude/build-only/` 진입 시 `/build-prd`·`/proceed-planning` 외부 호출 차단.

## 10. 구조 분리 (MB-1 ~ MB-4)

부모-자식·운영-빌드 경계는 **4 메커니즘** 으로 *구조적*으로 분리됩니다 — 필터·조건 분기·관리자 플래그 0건. *어떤 경로로도* 빌드 territory 가 운영 메뉴에 노출될 수 없도록 박제:

| ID | 메커니즘 | 강제 위치 |
|---|---|---|
| **MB-1** Directory boundary | 라우터는 child cwd (`~/QAConsulting/` 또는 `child/`) 에서만 실행. 부모 root commands는 PATH 외부. | shell-level cwd |
| **MB-2** Hook-level path deny | `q1_dispatcher.py` PreToolUse 가 Read/Glob/Grep/WebFetch/WebSearch/Bash targeting 부모 root path 거부. exception list 0건. | hook deny |
| **MB-3** Build-only isolation | `child/.claude/build-only/` 디렉터리는 Claude Code 슬래시 디스커버리 스코프 외부 (`commands/` 가 아닌 `build-only/`). `/build-prd`·`/proceed-planning` 메뉴 미노출. | filesystem layout |
| **MB-4** History scope | smart-router 는 child SOT 만 read; 부모 `dispatch_log.jsonl`·`state.yaml` 미접근. | router 내부 read scope |

추가로 `child/.claude/settings.json` `permissions.deny` 에 부모-root 슬래시 명령 11개 + workflow_dispatch.py · workflow_parser.py · 외부 송출 curl/wget 패턴 박제 (defense-in-depth).

## 11. 운영 사이클 (Step C-0 ~ C-9)

```
사용자 자연어 입력
    ↓
[Step C-0] Smart Router & User Guidance Mode
    조건: 세션 첫 입력 + 시작 의도 (의미 인식, 키워드 매칭 0건)
    동작: state.yaml.execution_modes verbatim 렌더링
    실패 회복: SOT 부재 시 escalate / forbidden leak 시 routing-leak 박제 후 거부
    ↓
[모드 선택]
    Mode A → C-1 / Mode B → longitudinal / Mode C → Phase transition / Mode D → disabled-notice
    ↓
[Step C-1] User Question Receipt
    NFR-3 wall-clock 시작 (Phase 0 ≤ 5분 / Phase 1+ ≤ 2분)
    q1_dispatcher PreToolUse: anchor ② check + AGW_CHILD_SOT_WRITER 검증
    ↓
[Step C-2] T2-A Q-Comprehension
    @q-comprehension sub-agent (model: opus, leaf-only)
    출력: 4축 해석 박스 + 영역 분류 + 시나리오 매칭 (1 of 18)
    ↓
[Step C-3] Corpus Retrieval
    orchestrator-direct (G-4 conformance — 별도 sub-agent 없음)
    source: child/.claude/corpus/index.yaml (10 records, 4-area branch)
    출력: 후보 인용 셋
    ↓
[Step C-4] FR-1·2·3 Citation + Page Capture + Deep-Link
    orchestrator-direct + L1 verification hook
    검증: V-5 Levenshtein ≥0.97 / V-6 200 dpi PNG / V-7 L-1-δ + L-1-ε
    출력: 인용 박스 + page-NN-200dpi.png + skim:// URI
    ↓
[Step C-5] FR-4·5·6 Regulatory Interpretation / Trend / Direction
    orchestrator-direct + J-1 결정적 산식 합의
    출력: 영역별 D-3 dominant type 답변
    ↓
[Step C-5b/c/d] TDC Level Activation (cycle 6, 2026-05-08, 사용자 단언 시만)
    Level 0 default → Level 1 (Excellent, F·C·L≥0.85) → Level 2 (Master, ≥0.95+uncertainty) → Level 3 (Asymptote, FR-12 외부 검증만)
    ↓
[Step C-6] L0 → L1 → L1.5 → L2 Verification Stack
    L0 anti-skip / L1 verbatim Levenshtein / L1.5 pACS 자기채점 / L2 dual (@reviewer + @fact-checker)
    실패 회복: 한 계층이라도 FAIL → abstain 또는 unsupported marking (FR-1 AC-1.3)
    ↓
[Step C-7] FR-13 Recipient Format Branching
    상사 (decision-pressure summary) vs 유관부서 (operational detail)
    T2-A axis 4 (sender) 기반
    ↓
[Step C-8] FR-7 Draft for Human Review Marking + FR-8 ALCOA+ Audit
    모든 외부 송출 답변에 *draft for human review* 마킹 의무
    audit.jsonl 에 N4-27 hash chain 박제 (부모 chain 의 연속, never reset)
    ↓
[Step C-9] FR-14 Next-Weapon + Longitudinal Learning
    "다음에 받을 수 있을 추가 질문" + "다음 준비 자료" 제안
    Phase 0 = orchestrator memo / Phase 1+ = T2-C Longitudinal Hook trio 활성
    ↓
DELIVERED — open <capture.png> + open skim://... 자동 호출 (CLI 결정 — macOS 기본 시각 채널 push)
```

상세 사양 → [`child/workflow.md`](child/workflow.md)

## 12. 4계층 검증 게이트 (L0/L1/L1.5/L2)

| 계층 | 이름 | 검증 대상 | 실패 시 | 성격 |
|---|---|---|---|---|
| **L0** | Anti-Skip Guard | 답변 byte 임계 (≥100 bytes 기본) | 재시도 | 결정론적 (Hook) |
| **L1** | Verbatim Levenshtein | V-5 ≥0.97 (사용자 단언; 1.000 strict 권고) | 재시도 또는 abstain | 결정론적 (Levenshtein 산식) |
| **L1.5** | pACS Self-Rating | F (Factual Grounding) · C (Completeness) · L (Logical Coherence) 3차원, min-score 원칙 | YELLOW(50-69) 플래그 후 진행 / RED(<50) 재작업 | Pre-mortem Protocol 기반 |
| **L2** | Adversarial Review (Enhanced) | `@reviewer` + `@fact-checker` 독립 검증, divergence < max_delta(0.20 기본) | divergence 초과 시 재시도; 단일 head veto 금지 (anchor ⑧) | Sub-agent 적대적 |

GREEN(≥70) 자동 진행 / YELLOW(50-69) 플래그 후 진행 / RED(<50) 재작업.

L2 의 *dual* 구조 (reviewer + fact-checker 동시) 는 부모 Step 8 v3 area #15 reconciliation 박제. Step 9 v1·v2·v3 적대적 라운드 패턴 (3-iteration convergence) 그대로 자식 운영 사이클로 carry-forward.

## 13. TDC (Tiered Discriminative Criteria) — 4-tier 평가

> Cycle 6 (2026-05-08) 도입. 자세한 사양 → [`child/CLAUDE.md`](child/CLAUDE.md) "TDC" 섹션 + [`child/DECISION-LOG.md`](child/DECISION-LOG.md) ADR-TDC-1 + [`child/state-schema.yaml`](child/state-schema.yaml) `tdc_levels` 필드.

### 도입 동기 (cycles 2~5 누적 결함)

| 결함 | 증거 |
|---|---|
| 80 vs 100 둘 다 PASS — 우수와 최고 구분 불가 | reviewer 55 + fact_checker 88 같은 "PASS" 분류 (Step 12 v3) |
| reviewer pACS 75 plateau — 추가 측정 가능한 목표 부재 | adversarial v3 trajectory (58→66→75) |
| min(F,C,L) ≥0.7 — 0.71 과 0.99 이 같은 PASS 클래스 | code-quality-guide.md:73 |

### 4-tier 구조

| Level | 이름 | F·C·L 임계 | L2 divergence | 활성 조건 |
|---|---|---|---|---|
| 0 | pass/fail floor | ≥0.7 | <0.20 | 기본 (자동) |
| 1 | Excellent | ≥0.85 | <0.10 | 사용자 자연어 단언 + Quality-Extended Mode 활성 |
| 2 | Master | ≥0.95 + uncertainty interval per claim + 한계 enumeration ≥3 | <0.05 + agreement-strength matched | Level 1 + 외부 anchor 상관 ≥0.6 (sample N≥100) |
| 3 | Asymptote | 영원한 도전 — 자체 단언 절대 불가 (anchor ③) | — | FR-12 외부 검증만 (Phase 1+) |

### 진화 protocol (E-1 → E-2 → E-3)

| Step | 자동 여부 | 본질 |
|---|---|---|
| **E-1** Plateau Detection | 자동 (nightly) | N≥100 + Level X PASS rate ≥80% + 3개월 지속 → `tdc-plateau-detected` 이벤트 |
| **E-2** Criterion Generation | 자동 (제안만) | `@tdc-evaluator` 가 meta-principles (consistency · clarity · evaluability) 적용해 Level X+1 후보 박제 |
| **E-3** User Assertion | **사용자만** | 자연어 한국어 검토 후 `assertions.jsonl` 박제 — 시스템 자율 승격 0건 |

### Goodhart 5 대응 (Level 1+ 운영 invariant)

1. `moving_target_active` — 기준이 시간에 따라 진화. 고정 max 금지.
2. `diversity_axis_present` — Level X 통과 답변들이 *서로 달라야* (canonical phrasing 수렴 차단).
3. `v_n_excluded` — V-5/6/7/8이 reward composition에 0 axis 포함.
4. `adversarial_blind_compare` — best-of-N 평가자가 후보의 generator pACS·순서 미인지.
5. `external_anchor_correlation_min ≥ 0.6` — 사용자 feedback과 Level 점수 상관 (Level 2+ 의무).

### 절대 미접근 영역 (anchor ③b strict)

V-5 / V-6 / V-7 / V-8 임계 + W1 ★ verbatim 정의 — TDC가 *영원* 미접근 (`tdc_levels.forbidden_evolution_scope.v_n_thresholds`).

## 14. SOT 단일 쓰기 (Q-1-β + atomic write)

`child/.claude/state.yaml` 쓰기는 *오직* orchestrator 만 수행. `q1_dispatcher.py` PreToolUse hook 강제:

```python
# 의사코드 (실제 구현은 q1_dispatcher.py)
def pretooluse_edit_write(tool, file_path, content):
    if file_path in [child_state_yaml, child_audit_jsonl]:
        if env.AGW_CHILD_SOT_WRITER != "orchestrator":
            return EXIT_DENY  # 비-orchestrator 차단

        with fcntl.flock(LOCK_EX, timeout=5):
            tmp = file_path + ".tmp"
            write(tmp, content)
            os.rename(tmp, file_path)  # POSIX same-filesystem atomic
        return EXIT_OK
```

- **POSIX rename atomic**: 동일 파일시스템 내 rename 은 atomic — 동시 reader 가 partial state 를 보지 않음.
- **Advisory flock**: 5초 timeout. 다중 writer 시도 시 lock contention 사용자 surface (silently bypass 절대 금지).

## 15. ALCOA+ 9-속성 + N4-27 hash chain

`child/.claude/audit.jsonl` 의 모든 레코드는 ALCOA+ 9 속성 박제 + 이전 레코드 hash 와 chain:

| 속성 | 의미 | 박제 위치 |
|---|---|---|
| **A**ttributable | 누가 (V-10 single user — alani) | `attributable_user` |
| **L**egible | 사람이 읽을 수 있는 형태 | JSON-line 평문 |
| **C**ontemporaneous | 사건 발생 시점 박제 | `event_ts_iso8601` UTC |
| **O**riginal | 원본 (사본 마킹 시 source 명시) | `original` flag |
| **A**ccurate | 사실 정합성 (L2 검증 PASS) | `accuracy_verified` + L2 결과 |
| **C**omplete | 누락 없음 — partial record 시 마킹 | `complete` flag |
| **C**onsistent | 시간순·논리순 일관성 (chain hash) | `prev_hash` + `this_hash` |
| **E**nduring | 영구 보관 (FR-8 7yr retention) | append-only 보장 |
| **A**vailable | 검색 가능 (longitudinal index) | Phase 1+ longitudinal trio |

**N4-27 hash chain**: SHA-256 of (`prev_hash` + JSON-canonicalized record body) → `this_hash`. 부모 `assertions.jsonl` 의 마지막 hash (10번째 record) 가 자식 audit.jsonl 의 *genesis* `prev_hash` — chain 은 부모 → 자식 으로 *연속* 됩니다. Reset 절대 금지.

부모 Step 5 §9 carry-forward: hash chain genesis recovery 절차는 Phase 1+ spec edit 대상.

## 16. Failover Matrix (Phase 0 listed-only)

부모 Step 8 v3 area #16 honest scope downgrade 박제. Phase 0 = listed-only (대응 정의됨, 자동 fallback 미활성). Phase 1+ 활성:

| ID | 시나리오 | Phase 0 대응 | Phase 1+ 대응 |
|---|---|---|---|
| **R-9 (f)** | Anthropic API outage | NFR-3 timeout warning → 사용자 결정 대기 | Phase 3 local LLM fallback 활성 |
| **R-9 (g)** | 구독 lapse | 단일 모델 unverified 마킹 (Phase 0 = Claude-only) | 3-way (Claude + Codex + Gemini CLI) fallback |
| **R-10** | Storage cleanup | NFR-9 가-7 watermark — disk free < threshold | 자동 cleanup 후보 surface + 사용자 confirm |

## 17. 부모 산출물 cross-reference (Step 1~18)

본 자식 시스템의 모든 결정·임계는 부모 사이클 18 step 산출물에 추적 가능합니다 (`outputs/`):

| 부모 Step | 산출물 | 자식 적용 |
|---|---|---|
| Step 1 | `outputs/step-01-estimation-receipt.md` | Estimation Receipt (BM8-α) — 빌드 사이클 진입 baseline |
| Step 2 | `.claude/assertions.jsonl` (10 records hash-chained) | V-5/6/7/8/10 + 가-5 사용자 단언 — 자식 `assertions_snapshot` source |
| Step 3 | `outputs/step-03-corpus-load-report.md` + `.claude/corpus/index.yaml` | 4 영역 시드 코퍼스 11건 (R&D 3 + Pilot 4 + GMP 3 + RA-CMC 1) — 자식이 5.4 MB 그대로 복사 |
| Step 4 | `outputs/step-04-health-check-report.md` | NFR-9 가-1~10 환경 자기 점검 — PyMuPDF 가-2 미설치 carry-forward |
| Step 5 | `outputs/step-05-sot-bootstrap-report.md` | SOT 부트스트랩 패턴 (Q-1-β + atomic write) — 자식 q1_dispatcher 채택 |
| Step 6 | `outputs/step-06-t6-domain-matrices.md` | D-1-(b) 4-area + D-3 답변 type + D-4 권위 위계 + 18 시나리오 |
| Step 7 | `outputs/step-07-order-decisions.md` | U-1~U-5 Order 결정 닫힘 (J-1 결정적 산식 등) |
| Step 8 | `outputs/step-08-phase0-combination.md` | Phase 0 17 영역 단일 대표 조합 (G-1 60% honest, v2 patches 적용) |
| Step 9 | `outputs/step-09v3-adversarial-merged.md` | Adversarial 라운드 (reviewer 75 + fact-checker 92 PASS) — carry-forward 5 triggers |
| Step 10 | (human-assertion) | G8 평가 substantive PASS-WITH-WATCH — carry-forward triggers 박제 |
| **Step 11** | `outputs/step-11-child-build-report.md` | **자식 시스템 materialization** — 13 files + 5.4 MB corpus copy + 0 user code |
| Step 12 | `outputs/step-12-first-answer.md` + `outputs/step-12-first-answer-audit.jsonl` | 첫 답변 사이클 사례 — PyMuPDF abstain → 사용자 동의 후 설치 → PASS_v3 |
| Step 13 | `outputs/step-13-9step-sequence.md` | 9-step operational answer sequence pinning |
| Step 14 | `outputs/step-14-4layer-verification.md` | 4계층 검증 L0/L1/L1.5/L2 spec |
| Step 15 | `outputs/step-15-alcoa-audit.md` | ALCOA+ 9-속성 + T4-C separate area + 11 records chain |
| Step 16 | `outputs/step-16-longitudinal-hook-trio.md` | Longitudinal hook trio spec (Phase 1+ activation marker) |
| Step 17 | `outputs/step-17-failover-matrix.md` | 5-scenario failover matrix (Phase 0 listed-only) |
| Step 18 | `outputs/step-18-inspector-demo.md` | FR-12 inspector demo (Phase 0 disabled, Phase 1+ marker) |

## 18. Phase 진화 (Phase 0 → Phase 1+)

> Phase 는 *빌드 단계*가 아닌 *운영 성숙도 marker*. 빌드 사이클(Step 1~11)은 이미 완주됨.

| Phase | 상태 | 추가 활성 |
|---|---|---|
| **Phase 0** | baseline (현재) | 4 sub-agents + 1 hook (q1_dispatcher) + 3 slash + 0 MCP + L0/L1/L1.5/L2 + Failover listed-only + ALCOA+ |
| **Phase 1** | 운영 마일스톤 | + Longitudinal hook trio (T2-C, H-3) + FR-12 inspector demo 활성 + Phase 3 local LLM fallback (R-9 (f)) + 3-way subscription fallback (R-9 (g)) |
| **Phase 2** | 도메인 확장 | + EMA PV / FDA PV 코퍼스 (D-2 10→12) + RA-2/3/4 시나리오 fully covered |
| **Phase 3** | 전사 대응 | + PRD §10 R-1~R-8 placeholder 해소 + 운영 위험 모니터링 stack |

Phase 전환은 *사용자 자연어 단언*만 가능 (anchor ④ + ③b strict). `assertions.jsonl` `phase_transition_assertion` 레코드 박제 후 SOT `phase` 필드 갱신.

## 19. 한계 박제 (carry-forward triggers)

> 정직한 surfacing — 부모 Step 9 v3 + Step 10 G8 PARTIAL 에서 박제. 자식 운영 watch items.

| # | 한계 | Severity | 트리거 |
|---|---|---|---|
| 1 | child/.claude/state.yaml not yet bootstrapped (Phase 0 baseline = workflow defined but no operational instance yet) | Acceptable | Step 12 First-Question Bootstrap creates first state.yaml instance |
| 2 | T2-A q-comprehension sub-agent 정의되었으나 auto-registered 안 됨 (parent Steps 3·4 corpus-loader/health-check 같은 registration gap) | Watch | Phase 1+ session restart auto-registers; Phase 0 testing 시 fall back to general-purpose with q-comprehension contract |
| 3 | q1_dispatcher.py syntax 검증되었으나 runtime-tested 안 됨 (actual hook event 미수행) | Watch | Step 12+ first PreToolUse Edit/Write trigger; failure 시 surface |
| 4 | EMA PV / FDA PV corpus gap (Step 9 carry-forward #2) — RA-2/3/4 답변 abstain 가능 | Watch | First RA-2/3/4 user question in operation |
| 5 | PRD §10 R-1~R-8 placeholder (Step 9 carry-forward #3) — Phase 3 운영 위험 | Watch | 해당 R-row 매핑 시 R-coverage gap detected 마킹 |
| 6 | Hash chain genesis recovery 절차 child workflow.md 미문서화 (Step 5 spec edit 대상) | Watch | Phase 1+ spec edit |
| 7 | RB1-RB3 retry budget (Step 9 spec edit deferred) | Watch | Phase 1+ spec edit |

## 20. 부모 docs 참조 — 추가 학습

자식 시스템의 *방법론* 자체는 부모 게놈에서 옵니다. 더 깊이 들어가려면 부모 docs 참조:

| 부모 docs | 자식에 적용된 부분 |
|---|---|
| [`AGENTICWORKFLOW-ARCHITECTURE-AND-PHILOSOPHY.md`](AGENTICWORKFLOW-ARCHITECTURE-AND-PHILOSOPHY.md) | 9 anchors, 절대 기준 1·2·3, 4계층 검증, SOT 패턴, RLM, Hub-Spoke 의 *원본* 정의 |
| [`AGENTS.md`](AGENTS.md) §5.1 (Autopilot) §5.3-5.6 (Quality Stack) | 자식 운영 시 Autopilot 모드, pACS 채점, Adversarial L2 의 운영 기준 |
| [`soul.md`](soul.md) §0 (DNA 유전 정의) | 자식이 부모 게놈을 *내장*하는 이유 — 분화의 본질 |
| [`docs/protocols/quality-gates.md`](docs/protocols/quality-gates.md) | L0-L2 4계층 + P1 검증 14항목 상세 |
| [`docs/protocols/code-change-protocol.md`](docs/protocols/code-change-protocol.md) | CCP 3단계 + CAP-1~4 + 비례성 규칙 |
| [`docs/protocols/context-preservation-detail.md`](docs/protocols/context-preservation-detail.md) | Hook 내부 메커니즘 + Knowledge Archive 필드 + D-7 인스턴스 |
| [`DECISION-LOG.md`](DECISION-LOG.md) | 부모 51+ ADR — 특히 ADR-054 (3계층 SOT 경계) + ADR-055 (Dispatcher = 지시판) |

자식 고유 ADR 은 [`child/DECISION-LOG.md`](child/DECISION-LOG.md):
- **ADR-TDC-1** (2026-05-08, cycle 6) — Tiered Discriminative Criteria 도입
- **ADR-ROUTER-LANG** (2026-05-08) — bilingual forbidden_options 강화 (3-axis matching)

---

[Built by]: parent AgenticWorkflow Step 11 (orchestrator-direct), 2026-05-07
[Genome]: 2026-04-30 full inheritance from parent CLAUDE.md + AGENTS.md + soul.md
[Status]: Phase 0 baseline 운영 — Step 12 first-answer 사례 박제 완료; Phase 1 entry pending Mode C 사용자 단언
