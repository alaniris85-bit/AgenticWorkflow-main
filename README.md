# AgenticWorkflow

**어떤 에이전트 워크플로우로든 분화할 수 있는 만능줄기세포(Pluripotent Stem Cell) 프레임워크.**

복잡한 작업을 **워크플로우로 설계**하고, 그 워크플로우를 **실제로 구현**하여 동작시키는 것이 목표입니다.
줄기세포가 어떤 세포로든 분화하듯, 이 프레임워크는 하나의 코드베이스에서 연구·분석·개발·자동화 등
어떤 도메인의 에이전트 워크플로우든 생성하고 실행할 수 있습니다.

그리고 줄기세포의 분화에서 가장 중요한 사실 — **분화된 모든 세포는 부모의 전체 게놈을 그대로 갖고 있습니다.**
이 코드베이스에서 태어나는 모든 자식 시스템은, 목적은 다르지만, 부모의 전체 DNA(절대 기준, 품질 보장, 안전장치, 기억 체계 등)를
구조적으로 내장합니다. 상세: [`soul.md`](soul.md)

---

## ★ 이 저장소가 분화시킨 자식 시스템 — `QAConsulting`

> 본 저장소는 부모 만능줄기세포 외에 **이미 1건의 자식 시스템을 분화 완료** 한 상태입니다.
> 자식 시스템에 대한 모든 안내는 부모 docs 와 *분리된* 별도 문서 시리즈로 제공됩니다.

| 자식 시스템 | 도메인 | 상태 | Entry |
|---|---|---|---|
| **QAConsulting** — 백신/바이오 QA AI 컨설팅 Agent (개인 참모 시스템) | 백신/바이오 QA 규제 해석·트렌드·방향성 답변 (R&D / Pilot / GMP / RA-CMC 4 영역) | Phase 0 baseline 운영 — Step 12 first-answer 박제 완료 (`child/` 디렉터리에 materialized) | `cd ~/QAConsulting && claude` → `"시작하자"` |

**자식 시스템 docs 시리즈** (부모 docs 와 분리):

| 문서 | 목적 |
|---|---|
| [`QACONSULTING-README.md`](QACONSULTING-README.md) | 자식 시스템 entry README — 한 줄 정체성, 누가 쓰는가, 가장 빠른 시작, 산출물 채널, 부모-자식 관계 |
| [`QACONSULTING-USER-MANUAL.md`](QACONSULTING-USER-MANUAL.md) | 가장 쉬운 사용법 — `"시작하자"` 입력 시 무엇이 일어나는지부터 4 모드별 사용 / TDC Level 활성화 / 한계·트러블슈팅 / FAQ |
| [`QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md`](QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md) | 설계 철학 — ★ 제1 핵심 목적 verbatim, 9 anchors, V-N 임계, MB 분리 + 아키텍처 — Step C-0~C-9, 4 sub-agents, q1_dispatcher, 4계층 검증, ALCOA+, Failover |
| [`child/CLAUDE.md`](child/CLAUDE.md) | Claude Code 세션 내부 지시서 |
| [`child/workflow.md`](child/workflow.md) | 자식 자체 운영 워크플로우 (W1~W8 PASS) |
| [`child/DECISION-LOG.md`](child/DECISION-LOG.md) | 자식 ADR (TDC 도입 등 자식 고유 결정) |

> **부모-자식 문서 분리 패턴 (ADR-057)**: 부모 문서(`AGENTICWORKFLOW-*.md`)는 *방법론·프레임워크* — "어떻게 자식을 만드는가". 자식 문서(`QACONSULTING-*.md`)는 *도메인 고유 아키텍처* — "이 자식이 무엇을 어떻게 하는가". 이 분리는 자식 시스템이 *독립적으로 이해·운영* 될 수 있도록 보장합니다. 상세 → [`DECISION-LOG.md` ADR-057](DECISION-LOG.md).

---

## 프로젝트 목표

```
부모 (이 저장소 — 만능줄기세포):
    Phase 1: 워크플로우 설계  →  prompt/workflow.md (18 Steps × 3 Phases)
    Phase 2: 워크플로우 구현  →  child/ 디렉터리 (분화체) ─────┐
                                                              │
자식 (분화된 산출물):                                          │
    Phase 0: baseline 운영     →  Step C-0~C-9 답변 사이클 ───┘
    Phase 1+: 도메인 확장 + 운영 마일스톤 (T2-C longitudinal · FR-12 inspector · 3-way fallback)
```

워크플로우를 만드는 것은 *중간 산출물* 입니다. **워크플로우에 기술된 내용이 실제로 동작하는 것** — 즉 분화체(자식 시스템)가 사용자 질문에 답변을 산출하는 것 — 이 최종 목표입니다. 본 저장소는 부모 빌드 사이클 18 step을 2026-05-07 에 완주하여 첫 자식 시스템 `QAConsulting` 을 materialized 했습니다.

## 워크플로우 구조 — 부모 빌드 사이클 / 자식 운영 사이클 이중 구조

### 부모 빌드 사이클 (`prompt/workflow.md` — 완주됨)

3단계 18 step:

1. **Research** (Steps 1-4) — Estimation Receipt, 사용자 자연어 단언, 시드 코퍼스 로드, 환경 자기 점검
2. **Planning** (Steps 5-10) — SOT 부트스트랩, 도메인 매트릭스 (4 영역), Order 결정, Phase 0 17 영역 조합, Adversarial 라운드, G8 PARTIAL 평가
3. **Implementation** (Steps 11-18) — **자식 시스템 빌드 (Step 11)** , 첫 답변 사이클 (Step 12), 9-step 답변 sequence, 4계층 검증 spec, ALCOA+ audit, Longitudinal hook trio, Failover Matrix, Inspector demo

빌드 사이클의 각 step 결정은 `outputs/step-NN-*.md` (한·영 쌍) 으로 박제됨. 자식 시스템의 모든 운영 결정은 이 부모 step 산출물에 추적 가능.

### 자식 운영 사이클 (`child/workflow.md` — 가동 중)

Step C-0 (Smart Router) → C-1 (질문 수신) → C-2 (4축 사전 해석) → C-3 (코퍼스 검색) → C-4 (인용 + 페이지 캡쳐 + Skim 딥링크) → C-5 (3-type 답변) → C-5b/c/d (TDC Level) → C-6 (4계층 검증 L0/L1/L1.5/L2) → C-7 (수신자 양식) → C-8 (draft 마킹 + ALCOA+ audit) → C-9 (다음 무기 + longitudinal)

상세 → [`QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md`](QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md) "운영 사이클" 섹션.

## 프로젝트 구조

```
AgenticWorkflow/                    ← 부모 만능줄기세포 (이 저장소 루트)
│
├── ★ 자식 시스템 ─────────────────────────────────────────────────────────────
│   QACONSULTING-README.md                       # 자식 entry README
│   QACONSULTING-USER-MANUAL.md                  # 자식 사용자 매뉴얼 (가장 쉬운 사용법)
│   QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md  # 자식 설계 철학·아키텍처
│   child/                                       # 자식 시스템 본체 (Step 11에서 materialized)
│   ├── CLAUDE.md                                #   Claude Code 지시서
│   ├── workflow.md                              #   자식 자체 운영 워크플로우 (Step C-0~C-9)
│   ├── state-schema.yaml                        #   자식 SOT 스키마 정의
│   ├── DECISION-LOG.md                          #   자식 ADR
│   ├── outputs/                                 #   운영 산출물 (페이지 캡쳐 PNG, 답변 마크다운)
│   └── .claude/
│       ├── settings.json                        #   hook + permission + 부모-root command deny
│       ├── agents/                              #   smart-router, q-comprehension, translator, reviewer, fact-checker, tdc-evaluator
│       ├── hooks/scripts/q1_dispatcher.py       #   Q-1-β + P1-Patch-α + MB-2 통합
│       ├── commands/inspector-demo.md           #   Phase 1+ 활성 marker
│       ├── build-only/                          ★   디스커버리 외부 — 빌드 territory 격리 (MB-3)
│       └── corpus/                              #   시드 코퍼스 5.4 MB (부모 .claude/corpus/ 복사)
│
├── ★ 부모 만능줄기세포 (방법론·프레임워크) ─────────────────────────────────
│   CLAUDE.md                                    # Claude Code 전용 지시서 (경량 TOC)
│   AGENTS.md                                    # 모든 AI 에이전트 공통 지시서 (Hub — 방법론 SOT)
│   GEMINI.md                                    # Gemini CLI 전용 (Spoke)
│   AGENTICWORKFLOW-USER-MANUAL.md               # 부모 사용자 매뉴얼 (만능줄기세포로 자식 시스템 만들기)
│   AGENTICWORKFLOW-ARCHITECTURE-AND-PHILOSOPHY.md   # 부모 설계 철학·아키텍처
│   DECISION-LOG.md                              # 부모 ADR (51+ records)
│   COPYRIGHT.md
│   soul.md                                      # 프로젝트 영혼 — 자식에 유전되는 DNA 정의
│   step-registry.yaml                           # READ-ONLY METADATA (workflow.md Step 메타 스냅샷, ADR-054)
│   docs/protocols/                              # 상세 프로토콜 (on-demand 참조)
│   ├── autopilot-execution.md                   #   워크플로우 실행 체크리스트
│   ├── quality-gates.md                         #   L0-L2 4계층 + P1 검증 14항목
│   ├── ulw-mode.md                              #   ULW 강화 규칙
│   ├── context-preservation-detail.md           #   Hook 내부 + Knowledge Archive
│   └── code-change-protocol.md                  #   CCP 3단계 + CAP
│   prompt/                                      # 부모 자체 워크플로우 (workflow.md, prd.md, distill-partner.md 등)
│   prompt-runner/                               # 110개 프롬프트 자동 순차 실행 도구
│   .claude/
│   ├── settings.json                            #   부모 Hook 설정
│   ├── agents/                                  #   부모 sub-agents (translator, reviewer, fact-checker, corpus-loader, health-check)
│   ├── commands/                                #   /install, /maintenance, /resume, /dispatch-step, /dispatch-all 등
│   ├── hooks/scripts/                           #   22+ hook 스크립트 (CP·Safety·Validation·Obs/Diag)
│   ├── context-snapshots/                       #   런타임 스냅샷 (gitignored)
│   ├── corpus/                                  #   시드 코퍼스 11건 (자식이 5.4 MB 복사)
│   └── skills/
│       ├── workflow-generator/                  #   워크플로우 설계·생성 스킬
│       └── doctoral-writing/                    #   박사급 학술 글쓰기 스킬
│   outputs/                                     # 부모 빌드 사이클 18 step 산출물 (한·영 쌍)
│   tests/                                       # 5종 테스트 패밀리 + 5계층 격리 (901 케이스, ADR-056)
│   translations/glossary.yaml                   # @translator 용어 사전
│   coding-resource/                             # 이론적 기반 자료 (RLM 논문)
└── (자식 시스템은 위 ★ 자식 시스템 섹션 참조)
```

## 절대 기준 (부모 → 자식 모두 적용)

이 프로젝트의 모든 설계·구현 의사결정에 적용되는 최상위 규칙. 자식 시스템이 부모 게놈을 *내장* 한다는 것은 이 절대 기준이 자식 운영에도 그대로 적용됨을 의미합니다:

1. **품질 최우선** — 속도, 비용, 작업량보다 최종 결과물의 품질이 유일한 기준 (자식 적용: NFR-3 5분 wall-clock 무시 가능 — Quality-Extended Mode).
2. **단일 파일 SOT** — Single Source of Truth + 계층적 메모리 구조 (자식 적용: `child/.claude/state.yaml` 단일 + `audit.jsonl` append-only chain).
3. **코드 변경 프로토콜 (CCP)** — 코드 변경 전 의도 → 영향 → 설계 3단계. **CAP-1~4** (코딩 전 사고, 단순성 우선, 목표 기반, 외과적 변경).
4. **품질 > SOT, CCP** — 충돌 시 품질이 우선. SOT와 CCP는 수단이지 목적이 아님.

자식 시스템에 적용된 9 절대 anchor 와 V-N 사용자 단언 → [`QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md §3·§5`](QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md).

## 스킬 — 부모 스킬과 자식 sub-agents

### 부모 스킬 (`/.claude/skills/` — 자식을 *만들* 때 사용)

| 스킬 | 설명 |
|------|------|
| **workflow-generator** | Research → Planning → Implementation 3단계 구조의 `workflow.md`를 설계·생성. Sub-agents, Agent Teams, Hooks, Skills 조합. |
| **doctoral-writing** | 박사급 학위 논문의 학문적 엄밀성과 명료성을 갖춘 글쓰기 지원. 한국어·영어 모두 지원. |

### 자식 sub-agents (`child/.claude/agents/` — 답변 산출 시 사용)

| 서브에이전트 | 역할 | 호출 지점 |
|---|---|---|
| **@smart-router** | Step C-0 — `"시작하자"` 의미 인식 → 메뉴 verbatim 렌더링 + forbidden options 자가 검사 (3-axis bilingual) | 세션 첫 입력 (시작 의도 시) |
| **@q-comprehension** | T2-A — 4축 질문 사전 해석 (literal/implicit/political/sender) + 영역 분류 + 시나리오 매칭 | Step C-2 |
| **@translator** | EN ↔ KO 번역, glossary.yaml 일관성 (부모 차용) | Translation: 단계 |
| **@reviewer** | Adversarial L2 — 독립 pACS(F/C/L) 재채점 (부모 차용) | Step C-6 L2 dual |
| **@fact-checker** | claim-by-claim 사실 검증 (부모 차용) | Step C-6 L2 dual |
| **@tdc-evaluator** | TDC Level 1+ 평가 — meta-principles + Goodhart counter-measures (cycle 6, 2026-05-08) | Step C-5b/c/d (사용자 단언 시) |

## Context Preservation System — 부모 RLM + 자식 ALCOA+ 연속

부모의 Context Preservation System (5+ Hook 스크립트로 작업 내역을 MD 파일로 자동 저장·복원) 은 자식 운영에서도 **그대로 작동** 합니다. 자식은 추가로 ALCOA+ audit chain 을 부모 chain 의 *연속* 으로 박제 (Reset 절대 금지):

| 부모 메커니즘 | 자식 적용 |
|---|---|
| `restore_context.py` SessionStart | 자식 cwd 진입 시 SessionStart hook이 RLM 캐시 + assertions.jsonl 복원 |
| `save_context.py` SessionEnd / PreCompact | 자식 답변 사이클 종료 시 latest.md 갱신 |
| `output_secret_filter.py` PostToolUse | 자식 답변 본문에서 시크릿 탐지 (3-tier 추출, 25+ 패턴) |
| `block_destructive_commands.py` PreToolUse | 자식 settings.json 에서 부모 hook 직접 reuse + permission deny 추가 (`/dispatch-*`, `/build-prd` 등) |
| 부모 `assertions.jsonl` (10 records, hash-chained) | 자식 `audit.jsonl` 의 genesis `prev_hash` 가 부모 마지막 hash — chain 연속 |
| `predictive_debug_guard.py` PreToolUse | 자식 cwd 에서도 risk-scores.json 캐시 조회 → 위험 파일 사전 경고 |

자식 고유 hook **`q1_dispatcher.py`** 가 추가됨 — Q-1-β SOT 단일 쓰기 + P1-Patch-α 외부 송출 sanitization + **MB-2 부모-root path deny** (자식 cwd에서 부모 root read 차단) 통합 (G-5 ≤ 3 충족, 부모 차용 2 + NEW 1 = 3).

상세 → 부모 [`docs/protocols/context-preservation-detail.md`](docs/protocols/context-preservation-detail.md), 자식 [`QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md §15`](QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md).

## Autopilot Mode + ULW Mode + 4계층 품질 보장

자식 시스템은 부모의 모든 품질 보장 메커니즘을 *내장*합니다:

- **Autopilot Mode**: 워크플로우를 무중단으로 실행. `(human)` 단계 자동 승인 + `(hook)` exit code 2 차단 유지. 자식 운영 시 답변 사이클의 사용자 결정 분기점에 적용. → 부모 `AGENTS.md §5.1`
- **ULW (Ultrawork) Mode**: 프롬프트에 `ulw` 포함 시 활성. 3 강화 규칙 (I-1 Sisyphus / I-2 Mandatory Decomposition / I-3 Bounded Retry). 자식 운영 시 답변 산출에 적용 가능. → 부모 `docs/protocols/ulw-mode.md`
- **4계층 품질 보장 (L0/L1/L1.5/L2)**: 부모 워크플로우의 모든 단계 + 자식 답변 사이클의 Step C-6 양쪽에 적용. → 부모 `docs/protocols/quality-gates.md`, 자식 [`QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md §12`](QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md)

## 프롬프트 러너 (Prompt Runner) — 부모 빌드 사이클용

장시간 다단계 프롬프트 시퀀스를 **무인 자동 실행**하는 도구. 110개의 번호가 매겨진 프롬프트 블록(`001.txt`~`110.txt`)을 순서대로 Claude Code에 주입하며, 3번째 프롬프트마다 `/clear`로 컨텍스트를 분리하여 **총 35개 독립 세션**으로 병렬 탐색·검증·통합을 수행합니다.

자식 시스템 운영에서는 *사용하지 않습니다* (자식은 단발 자연어 답변 산출이 본질). 부모 빌드 사이클에서 Research 단계의 병렬 심층조사 자동화에 사용. → `prompt-runner/prompt-refining-strategy.md`

## 테스트 인프라

부모 코드베이스 무결성 검증 — 5종 테스트 패밀리 + 5계층 격리 (ADR-056), 901 케이스. 자식 시스템 코드 (`child/`) 는 부모 fork 격리 환경(L5)에서 dry-run 검증.

| 패밀리 | 추상 레벨 | 케이스 |
|---|---|---:|
| **T1** Hook Integration | 단일 hook subprocess | 148 |
| **T2** Pipeline | 다중 hook 사슬 (P1·P3) | 13 |
| **T3** Dry-Run | workflow.md 18 Steps stub-mode | 12 |
| **T4** E2E | 슬래시 명령 시퀀스 (`/install` → `/resume` → `/dispatch-all` → `/verify-prompts`) | 11 |
| **F9** Prompt Runner | 110 prompt 회귀 (sha256·md5·byte·char 4-필드 strict) | 717 |
| **합계** | | **901** |

실행: `python3 -m pytest tests/ -q` — 901 PASS / 0 FAIL.

## 이론적 기반

`coding-resource/recursive language models.pdf` — 장기기억(long-term memory) 구현에 필수적인 이론을 담은 논문. 에이전트가 세션을 넘어 지식을 축적하고 활용하는 메커니즘의 이론적 토대 (자식 운영의 longitudinal hook trio + ALCOA+ audit chain 의 이론 근거).

## AI 도구 호환성 — Hub-and-Spoke

이 프로젝트는 모든 AI CLI 도구에서 동일한 방법론이 자동 적용됩니다.

**Hub (방법론 SOT)**: `AGENTS.md` — 모든 AI 도구 공통 — 절대 기준, 설계 원칙, 워크플로우 구조 정의.

**Spoke**: Claude Code (`CLAUDE.md`) / Gemini CLI (`GEMINI.md` + `.gemini/settings.json`) / Codex CLI (`AGENTS.md` 직접 읽음) / Copilot CLI (`.github/copilot-instructions.md`) / Cursor (`.cursor/rules/agenticworkflow.mdc`).

자식 시스템은 자체 Spoke (`child/CLAUDE.md`) 를 가지며, 부모 Hub 의 절대 기준을 *내장*합니다.

---

## 문서 읽기 순서

### 자식 시스템 (QAConsulting) 을 사용하려면

| 순서 | 문서 | 목적 |
|------|------|------|
| 1 | **이 README** | 부모-자식 분리 패턴 파악 |
| 2 | [`QACONSULTING-README.md`](QACONSULTING-README.md) | 자식 시스템 정체성·산출물·시작 방법 |
| 3 | [`QACONSULTING-USER-MANUAL.md`](QACONSULTING-USER-MANUAL.md) | `"시작하자"` 입력 시 무엇이 일어나는지 + 4 모드별 사용법 |
| 4 | [`QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md`](QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md) | 설계 철학·아키텍처 — *왜* 와 *어떻게* |

### 만능줄기세포로 *다른 자식 시스템*을 만들고 싶다면

| 순서 | 문서 | 목적 |
|------|------|------|
| 1 | **이 README** | 부모 정체성 파악 |
| 1.5 | [`soul.md`](soul.md) | 프로젝트 영혼 — DNA 유전 철학 |
| 2 | [`AGENTICWORKFLOW-ARCHITECTURE-AND-PHILOSOPHY.md`](AGENTICWORKFLOW-ARCHITECTURE-AND-PHILOSOPHY.md) | 부모 설계 철학과 아키텍처 |
| 2.5 | [`DECISION-LOG.md`](DECISION-LOG.md) | 부모 ADR (51+) — 모든 설계 결정의 맥락 |
| 3 | [`AGENTICWORKFLOW-USER-MANUAL.md`](AGENTICWORKFLOW-USER-MANUAL.md) | 부모 사용법 — workflow-generator 스킬로 새 자식 시스템 설계 |
| 4 | `AGENTS.md` / `CLAUDE.md` | 사용하는 AI 도구에 맞는 지시서 참조 |
| 5 | `docs/protocols/*.md` | 특정 주제(Autopilot·ULW·품질 게이트·CCP·Context Preservation) 심화 |

> **부모 docs 와 자식 docs 를 혼동하지 마세요.** 두 시리즈는 분리된 목적을 가집니다 — 부모(`AGENTICWORKFLOW-*.md`)는 *방법론·프레임워크* / 자식(`QACONSULTING-*.md`)은 *도메인 고유 아키텍처*. 자식 시스템 사용자는 자식 docs 만으로 운영 가능하도록 설계되었습니다.
