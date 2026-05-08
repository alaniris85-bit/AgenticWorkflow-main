# QAConsulting — 백신/바이오 QA AI 컨설팅 Agent

> *"QA 업무 중 상사·유관부서의 질문을 충분히 이해하고 답할 수 있도록 **정확한 인용(원문 페이지 캡쳐 + 하이퍼링크 포함)**이 붙은 규제 해석·업계 트렌드·방향성 답변을 받는 개인 참모 시스템."*
>
> *— ★ 제1 핵심 목적 verbatim (parent `prompt/prd.md §0.1` line 106). 한 글자 변경 시 release 차단.*

이 문서는 **자식 시스템의 readme**입니다. 부모 만능줄기세포 `AgenticWorkflow`로부터 분화된 단일 도메인(백신/바이오 QA) 산출물의 entry point.

---

## 한 줄 정체성

**Claude Code 기반 로컬 단독 실행** + **1인 사용자 한정** + **인용(★ verbatim 95% Levenshtein) + 페이지 캡쳐(200 dpi) + Skim 딥링크** + **3-type 답변(규제 해석 / 업계 트렌드 / 방향성)** 의 4 영역(R&D / Pilot / GMP / RA-CMC) 매트릭스.

## 누가 쓰는가

- 단일 사용자: **백신/바이오 QA 담당자 (V-10 single-user 단언)**
- 사용 환경: macOS, Claude Code CLI, Skim PDF reader, 로컬 단일 머신
- 사용자 코드 0줄 가정 (anchor ④ user-code-illiterate) — 자연어 명령만 사용

## 가장 빠른 시작 (3 줄)

```bash
cd ~/QAConsulting        # child cwd 진입 (MB-1 directory boundary 발효)
claude                   # Claude Code 세션 시작 — SessionStart hook가 RLM·assertions 복원
"시작하자"               # 첫 입력의 *의미*가 시작 의도면 → smart-router → 메뉴 화면
```

세션의 *첫* 자연어 입력이 시작 의도(`"시작"`/`"시작하자"`/`"start"`/`"워크플로우를 시작하자"`/의미 동치)이면 `@smart-router` 서브에이전트가 호출되어 **사용자 안내 모드 화면**을 그립니다. 메뉴는 `child/.claude/state.yaml.execution_modes` SOT에서 verbatim 렌더링. 모드 선택 후 자연어 질문을 그대로 넣으면 **Step C-1~C-9 답변 산출 사이클**이 진행됩니다.

> 메뉴 화면이 무엇이고, 모드 선택 후 무엇이 일어나는지의 자세한 안내 → [`QACONSULTING-USER-MANUAL.md`](QACONSULTING-USER-MANUAL.md)

## 무엇이 산출되는가

| 채널 | 형식 | 역할 |
|---|---|---|
| **텍스트 답변** | 한국어 markdown — 규제 해석 / 트렌드 / 방향성 3-type | 본문 (수신자별 양식 분기: 상사 vs 유관부서) |
| **페이지 캡쳐** | 200 dpi PNG, sha256 박제 | 인용의 시각적 절반 — `outputs/` 디렉터리에 저장 |
| **Skim 딥링크** | `skim://` URI (L-1-δ + L-1-ε fallback) | 클릭 시 macOS Skim이 원문 해당 페이지로 도달 |
| **draft for human review 마킹** | FR-7 — 모든 외부 송출 답변에 의무 부착 | 사용자 검토 전 release 금지 |
| **ALCOA+ 9-속성 감사 로그** | `child/.claude/audit.jsonl` (N4-27 hash chain — 부모 chain의 연속) | 모든 답변 사이클 박제, append-only |

## 부모-자식 관계

본 자식 시스템은 부모 만능줄기세포 [`AgenticWorkflow`](README.md)의 **full-genome 유전체** 9 절대 anchor를 *내장*합니다. 부모 docs(방법론·프레임워크)와 자식 docs(도메인 고유 아키텍처)는 분리되어, 자식이 독립적으로 이해·운영될 수 있도록 설계되었습니다.

| 부모 (만능줄기세포) | 자식 (분화체) |
|---|---|
| `AgenticWorkflow` (build-side framework) | `QAConsulting` (product-execution side) |
| `AGENTICWORKFLOW-USER-MANUAL.md` | `QACONSULTING-USER-MANUAL.md` (이 시리즈) |
| `AGENTICWORKFLOW-ARCHITECTURE-AND-PHILOSOPHY.md` | `QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md` |
| `prompt/workflow.md` (18-step 빌드 워크플로우) | `child/workflow.md` (Step C-0~C-9 운영 워크플로우) |
| `.claude/state.yaml` (부모 빌드 사이클 SOT) | `child/.claude/state.yaml` (자식 운영 SOT — 첫 답변 사이클에서 부트스트랩) |
| `soul.md §0` (DNA 유전 정의) | `child/CLAUDE.md` "Parent Genome Inheritance" 표 |

부모와 자식의 경계는 **MB-1~MB-4 4 메커니즘**으로 *구조적*으로 분리되어 있습니다 (필터·조건 분기 0건):

- **MB-1** Directory boundary — child cwd에서만 router 실행, 부모 root commands는 PATH 외부.
- **MB-2** Hook-level path deny — `q1_dispatcher.py` PreToolUse가 부모 root path read·glob·grep·bash 차단.
- **MB-3** Build-only isolation — `child/.claude/build-only/`는 Claude Code 슬래시 디스커버리 외부.
- **MB-4** History scope — router는 child SOT만 read; 부모 `dispatch_log.jsonl`·`state.yaml` 미접근.

## 디렉터리 (요약)

```
child/                                ← 자식 시스템 루트
├── CLAUDE.md                         (Claude Code 지시서 — DNA 유전 + 도메인 specifics)
├── workflow.md                       (자식 자체 운영 워크플로우 — Step C-0~C-9)
├── state-schema.yaml                 (자식 SOT 스키마 정의)
├── DECISION-LOG.md                   (자식 ADR — TDC 도입 등)
├── outputs/                          (운영 산출물 — 페이지 캡쳐 PNG, 답변 마크다운)
└── .claude/
    ├── settings.json                 (hook + permission + 부모-root command deny)
    ├── agents/
    │   ├── smart-router.md           ★ 진입점 — "시작하자" 의미 인식 → 메뉴 렌더링
    │   ├── q-comprehension.md        (T2-A — 4축 질문 해석: 문자/암묵/정치/발신자)
    │   ├── translator.md             (부모 차용)
    │   ├── reviewer.md               (부모 차용 — L2 적대적 리뷰)
    │   ├── fact-checker.md           (부모 차용 — claim-by-claim 검증)
    │   └── tdc-evaluator.md          (TDC Level 평가)
    ├── hooks/scripts/
    │   └── q1_dispatcher.py          (Q-1-β SOT 단일 쓰기 + P1-Patch-α 외부 송출 차단 + MB-2)
    ├── commands/inspector-demo.md    (Phase 1+ 활성 marker)
    ├── build-only/                   ★ 디스커버리 외부 — 빌드 territory 격리 (MB-3)
    │   ├── build-prd.md
    │   └── proceed-planning.md
    └── corpus/                       (시드 코퍼스 5.4 MB — 부모 .claude/corpus/ 복사)
```

전체 구조와 각 파일의 역할 → [`QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md`](QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md)

## 도메인 영역 (D-1-(b) 4-area separated)

| 영역 | 시드 코퍼스 | 우선 답변 type (D-3) | 시나리오 수 |
|---|---|---|---|
| **R&D** | ICH Q5E·Q5A·Q6B (3) | 규제 해석 | 5 (R&D-1~5) |
| **Pilot** | ICH Q8·Q9·Q10·Q11 (4) | 방향성 | 4 (Pilot-1~4) |
| **GMP** | 21 CFR Part 211/600 (XML) + EU GMP Annex 1/2/15 (3 PDFs) | 규제 해석 | 5 (GMP-1~5) |
| **RA-CMC** | ICH M4Q (overall — 3.2.S/3.2.P/3.2.R sections internal) | 규제 + 방향성 (tied) | 4 (RA-1~4) |

**권위 위계 (D-4)**: ICH > FDA > EMA > 사용자 SOP

## 한계 박제 (정직한 surfacing)

| # | 한계 | 트리거 |
|---|---|---|
| 1 | **PyMuPDF / poppler-utils 미설치 시 PDF 페이지 캡쳐 abstain** | 첫 사용 시 사용자 동의 후 `pip3 install pymupdf` 필요 (Step 12 사례) |
| 2 | **EMA PV / FDA PV 코퍼스 부재** — RA-2/3/4 시나리오 답변 시 abstain | 해당 시나리오 첫 질문 시 D-2 10→12 확장 user-decision 트리거 |
| 3 | **PRD §10 R-1~R-8 placeholder** — Phase 3 운영 위험 | 해당 R-row 매핑 시 "R-coverage gap detected" 마킹 |
| 4 | **Failover Matrix Phase 0 listed-only** — R-9 (f) Anthropic API outage / (g) 구독 lapse / R-10 storage cleanup | NFR-3 timeout / 단일 모델 unverified 마킹 |
| 5 | **child/.claude/state.yaml 미부트스트랩** — 첫 운영 답변 사이클이 SOT 인스턴스를 생성 | 첫 질문 시 자동 시드 (`AGW_CHILD_SOT_WRITER=orchestrator` 환경) |
| 6 | **Hash chain genesis recovery 절차 미문서화** | Phase 1+ spec edit |
| 7 | **RB1-RB3 retry budget** — 부모 Step 9 spec edit | Phase 1+ |

## 다음 읽기

| 다음 | 문서 | 목적 |
|---|---|---|
| 1 | [`QACONSULTING-USER-MANUAL.md`](QACONSULTING-USER-MANUAL.md) | "시작하자" 입력 시 무엇이 일어나는지부터, 답변 받기 / 과거 검토 / Phase 전환 / TDC Level 활성화까지 가장 쉬운 사용법 |
| 2 | [`QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md`](QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md) | 설계 철학(★ verbatim, 9 anchors, V-N 임계, MB 분리, TDC) + 아키텍처(Step C-0~C-9, 4 sub-agents, q1_dispatcher, ALCOA+, Failover) |
| 3 | [`child/CLAUDE.md`](child/CLAUDE.md) | Claude Code 세션 내부 지시서 (영어 instruction layer) |
| 4 | [`child/workflow.md`](child/workflow.md) | 자식 자체 운영 워크플로우 (W1~W8 PASS) |
| 5 | [`child/DECISION-LOG.md`](child/DECISION-LOG.md) | 자식 ADR — TDC 도입 등 자식 고유 결정 |
| 6 | [부모 readme](README.md) | "이 만능줄기세포로 다른 자식 시스템을 만들고 싶을 때" 부모 프레임워크 안내 |

---

[Built by]: parent AgenticWorkflow Step 11 (orchestrator-direct), 2026-05-07
[Genome]: 2026-04-30 full inheritance from parent CLAUDE.md + AGENTS.md + soul.md
[Status]: Phase 0 baseline operational — Step 12 first-answer demonstrated; child/.claude/state.yaml bootstraps on first user question
