# AgenticWorkflow

Claude Code 기반의 에이전트 워크플로우 자동화 프로젝트.

## 최종 목표

1. **워크플로우 설계**: 복잡한 작업을 Research → Planning → Implementation 3단계 구조의 `workflow.md`로 설계
2. **워크플로우 실행**: `workflow.md`에 정의된 에이전트·스크립트·자동화 구성을 **실제로 구현**

> 워크플로우를 만드는 것은 중간 산출물이다. **워크플로우에 기술된 내용이 실제로 동작하는 것**이 최종 목표다.

### 존재 이유 — DNA 유전

AgenticWorkflow는 **또 다른 agentic workflow system을 낳는 부모 유기체**다. `workflow-generator` 스킬이 생산 라인이며, 자식 시스템은 부모의 전체 게놈(헌법·구조·검증·안전·기억·비판·투명)을 **내장**한다. 상세: `soul.md §0`.

### ★ 분화된 자식 시스템 — `QAConsulting` (2026-05-07 materialized)

본 저장소는 **이미 1건의 자식 시스템을 분화 완료**했다. 부모 빌드 사이클 18 step (`prompt/workflow.md`) 을 2026-05-07 에 완주하여 `child/` 디렉터리에 백신/바이오 QA AI 컨설팅 Agent (`QAConsulting`) 를 materialized. 자식 docs 는 부모 docs 와 *분리된* 별도 시리즈 (ADR-057):

| 자식 docs | 부모 대응 docs |
|---|---|
| `QACONSULTING-README.md` | `README.md` (이 README는 부모-자식 분리 entry) |
| `QACONSULTING-USER-MANUAL.md` | `AGENTICWORKFLOW-USER-MANUAL.md` |
| `QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md` | `AGENTICWORKFLOW-ARCHITECTURE-AND-PHILOSOPHY.md` |
| `child/CLAUDE.md` (자식 Claude Code 지시서) | `CLAUDE.md` (이 파일) |
| `child/workflow.md` (Step C-0~C-9 운영 사이클) | `prompt/workflow.md` (18-step 빌드 사이클) |
| `child/DECISION-LOG.md` (ADR-TDC-1, ADR-ROUTER-LANG) | `DECISION-LOG.md` (부모 ADR-001~057) |

> **부모-자식 docs 분리 패턴 (ADR-057)**: 부모 docs = *방법론·프레임워크* (어떻게 자식을 만드는가) / 자식 docs = *도메인 고유 아키텍처* (이 자식이 무엇을 어떻게 하는가). 자식 사용자는 자식 docs 만으로 독립 운영 가능.

자식 진입: `cd ~/QAConsulting && claude` → `"시작하자"` → `@smart-router` 메뉴.

## 절대 기준

> 모든 설계·구현·수정 의사결정에 적용되는 최상위 규칙. 아래 모든 원칙보다 상위.

### 절대 기준 1: 최종 결과물의 품질
> **속도, 토큰 비용, 작업량, 분량 제한은 완전히 무시한다.** 유일한 기준은 **최종 결과물의 품질**이다.

### 절대 기준 2: 단일 파일 SOT + 계층적 메모리 구조
> 모든 공유 상태는 단일 파일(SOT)에 집중. SOT 쓰기는 Orchestrator/Team Lead만. 병렬 에이전트의 동일 파일 동시 수정 금지.

### 절대 기준 3: 코드 변경 프로토콜 (CCP)
> 코드를 작성·수정·추가·삭제하기 전에 **Step 1(의도 파악) → Step 2(영향 범위 분석) → Step 3(변경 설계)**를 내부적으로 수행. 분석 깊이는 변경 규모에 비례. **상세**: `docs/protocols/code-change-protocol.md`

**코딩 기준점 (CAP)**: CAP-1(코딩 전 사고), CAP-2(단순성 우선), CAP-3(목표 기반 실행), CAP-4(외과적 변경). 절대 기준 1과 충돌 시 품질이 우선.

### 절대 기준 간 우선순위
> **절대 기준 1(품질)이 최상위**. 절대 기준 2(SOT)와 3(CCP)은 품질을 보장하기 위한 동위 수단.

---

## 프로젝트 구조

```
AgenticWorkflow/
├── CLAUDE.md                        ← 이 파일 (Claude Code 지시서 — 경량 TOC)
├── AGENTS.md                        ← 모든 AI 에이전트 공통 지시서 (Hub — 방법론 SOT)
├── GEMINI.md                        ← Gemini CLI 전용 (Spoke)
├── soul.md                          ← DNA 유전 정의
├── DECISION-LOG.md                  ← 설계 결정 로그 (ADR-001~057)
├── step-registry.yaml               ← READ-ONLY METADATA (workflow.md Step 구조 스냅샷, ADR-054 박제)
├── AGENTICWORKFLOW-USER-MANUAL.md                  ← 부모 매뉴얼 (만능줄기세포로 자식 시스템 만들기)
├── AGENTICWORKFLOW-ARCHITECTURE-AND-PHILOSOPHY.md  ← 부모 설계 철학·아키텍처
├── ★ QACONSULTING-README.md                        ← 자식 시스템 entry README (ADR-057)
├── ★ QACONSULTING-USER-MANUAL.md                   ← 자식 매뉴얼 — "시작하자" 가장 쉬운 사용법
├── ★ QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md   ← 자식 설계 철학·아키텍처
├── child/                                          ← 자식 시스템 본체 (Step 11에서 materialized)
│   ├── CLAUDE.md                                   (자식 Claude Code 지시서)
│   ├── workflow.md                                 (자식 자체 운영 워크플로우 Step C-0~C-9, W1~W8 PASS)
│   ├── state-schema.yaml                           (자식 SOT 스키마)
│   ├── DECISION-LOG.md                             (자식 ADR — TDC, ROUTER-LANG)
│   ├── outputs/                                    (운영 산출물 — 페이지 캡쳐 PNG)
│   └── .claude/
│       ├── settings.json                           (hook + permission + 부모-root command deny)
│       ├── agents/                                 (smart-router · q-comprehension · translator · reviewer · fact-checker · tdc-evaluator)
│       ├── hooks/scripts/q1_dispatcher.py          (Q-1-β + P1-Patch-α + MB-2 통합)
│       ├── commands/inspector-demo.md              (Phase 1+ 활성 marker)
│       ├── build-only/                             ★ 디스커버리 외부 — 빌드 territory 격리 (MB-3)
│       └── corpus/                                 (시드 코퍼스 5.4 MB — 부모 .claude/corpus/ 복사)
├── docs/protocols/                  ← 상세 프로토콜 (on-demand 참조)
│   ├── autopilot-execution.md       (워크플로우 실행 체크리스트 + NEVER DO)
│   ├── quality-gates.md             (L0-L2 4계층 + P1 검증 14항목 상세)
│   ├── ulw-mode.md                  (ULW 강화 규칙 3개 + 런타임 메커니즘)
│   ├── context-preservation-detail.md (Hook 내부 메커니즘 + D-7 인스턴스)
│   └── code-change-protocol.md      (CCP 3단계 + CAP + 비례성 규칙)
├── .claude/
│   ├── settings.json                ← Hook 설정
│   ├── agents/
│   │   ├── translator.md            (영→한 번역, glossary 기반)
│   │   ├── reviewer.md              (적대적 리뷰어, Enhanced L2)
│   │   ├── fact-checker.md          (사실 검증, claim-by-claim)
│   │   ├── corpus-loader.md         (workflow.md Step 3 — 4영역 시드 코퍼스 11건 다운로드, anchor ② strict)
│   │   └── health-check.md          (workflow.md Step 4 — NFR-9 가-1~10 환경 자기 점검)
│   ├── commands/
│   │   ├── install.md               (/install — Setup Init 검증)
│   │   ├── maintenance.md           (/maintenance — 건강 검진)
│   │   ├── resume.md                (/resume — workflow.md 파싱·검증 dry-run, dispatch 차단)
│   │   ├── dispatch-step.md         (/dispatch-step N — Step N stub-mode dispatch, 이벤트만 기록)
│   │   ├── dispatch-all.md          (/dispatch-all — Steps 1-18 순차 stub-mode dispatch)
│   │   ├── setup-prompts.md         (/setup-prompts — 프롬프트 플레이스홀더 치환)
│   │   ├── verify-prompts.md        (/verify-prompts — 프롬프트 무결성 검증)
│   │   ├── run-prompts.md           (/run-prompts — 프롬프트 러너 실행)
│   │   └── resume-prompts.md        (/resume-prompts — 중단 러너 재개)
│   ├── hooks/scripts/               ← Hook + 검증 스크립트
│   │   ├── context_guard.py         (통합 디스패처)
│   │   ├── _context_lib.py          (공유 라이브러리 — 파싱·생성·검증·압축)
│   │   ├── save_context.py          (SessionEnd/PreCompact 저장)
│   │   ├── restore_context.py       (SessionStart 복원 + RLM)
│   │   ├── update_work_log.py       (PostToolUse 9개 도구 추적)
│   │   ├── generate_context_summary.py (Stop 증분 스냅샷 + 안전망)
│   │   ├── diagnose_context.py      (Abductive Diagnosis 사전 분석)
│   │   ├── validate_diagnosis.py    (AD1-AD10 사후 검증)
│   │   ├── validate_pacs.py         (PA1-PA7 + L0 검증)
│   │   ├── validate_review.py       (R1-R5 리뷰 검증)
│   │   ├── validate_traceability.py (CT1-CT5 추적성 검증)
│   │   ├── validate_domain_knowledge.py (DK1-DK7 도메인 지식)
│   │   ├── validate_translation.py  (T1-T9 번역 검증)
│   │   ├── validate_verification.py (V1a-V1c 검증 로그)
│   │   ├── validate_workflow.py     (W1-W8 DNA 유전 검증)
│   │   ├── validate_retry_budget.py (RB1-RB3 재시도 예산)
│   │   ├── gate_check.py            (Sub-agent dispatch 게이트 — verify/review 결정론적 PASS/FAIL)
│   │   ├── setup_init.py            (인프라 건강 검증 + SOT 쓰기 안전)
│   │   ├── setup_maintenance.py     (주기적 건강 검진)
│   │   ├── block_destructive_commands.py (위험 명령+네트워크+시스템 차단, exit 2)
│   │   ├── block_test_file_edit.py  (TDD Guard, .tdd-guard 토글)
│   │   ├── predictive_debug_guard.py (위험 파일 경고, exit 0)
│   │   ├── output_secret_filter.py  (시크릿 탐지, 3-tier 추출, 25+ 패턴, 2-패스 스캔, 131 테스트)
│   │   ├── security_sensitive_file_guard.py (보안 민감 파일 경고, 12 패턴)
│   │   ├── query_workflow.py        (워크플로우 관측성 — dashboard/weakest/retry/blocked, P1: SOT 스키마 검증 + context-aware pACS 추출)
│   │   ├── workflow_parser.py       (prompt/workflow.md 파서 + 8축 dry-run validator + step-registry.yaml emitter, ADR-054)
│   │   ├── workflow_dispatch.py     (Step stub-mode dispatcher + dispatch_log.jsonl append-only event log + autopilot 신호 + outputs/notices 채널, real-mode hard-blocked)
│   │   ├── _test_secret_filter.py   (output_secret_filter 테스트 — 44개)
│   │   ├── _test_sensitive_file_guard.py (security_sensitive_file_guard 테스트 — 44개)
│   │   └── _test_block_destructive.py (block_destructive_commands 테스트 — 43개)
│   ├── context-snapshots/           ← 런타임 (gitignored)
│   └── skills/
│       ├── workflow-generator/      (워크플로우 설계·생성)
│       └── doctoral-writing/        (박사급 학술 글쓰기)
├── translations/glossary.yaml       ← 번역 용어 사전
├── prompt/                          ← 프롬프트 자료 + 부모 자체 워크플로우 (workflow.md)
├── prompt-runner/                   ← 프롬프트 러너 인프라 + 110개 프롬프트 셋
├── tests/                           ← 5종 테스트 패밀리 + 5계층 격리 fixture (901 케이스)
│   ├── conftest.py                  (5계층 격리: L1 dir / L2 env / L3 network / L4 mtime gate / L5 fork-isolation)
│   ├── pytest.ini                   (markers: hook · pipeline · p1 · p3 · dry_run · e2e · prompt_runner · slow)
│   ├── hook_integration/            (T1 단일 hook subprocess — 148 케이스)
│   ├── pipeline/                    (T2 다중 hook 사슬 — P1·P3 — 13 케이스)
│   ├── dry_run/                     (T3 workflow.md 18 Steps stub-mode — 12 케이스)
│   ├── e2e/                         (T4 슬래시 명령 시퀀스 — 11 케이스)
│   └── prompt_runner/               (F9 — 110 prompt 회귀 — 717 케이스)
└── coding-resource/                 ← 이론적 기반 자료
```

## Context Preservation System

컨텍스트 토큰 초과·`/clear`·압축 시 작업 내역 상실을 방지하는 자동 저장·복원 시스템.

| Hook 이벤트 | 스크립트 | 동작 |
|------------|---------|------|
| Setup (`--init`) | `setup_init.py` | 인프라 건강 검증 + SOT 쓰기 안전 + 런타임 디렉터리 생성 |
| Setup (`--maintenance`) | `setup_maintenance.py` | 주기적 건강 검진 + doc-code 동기화 |
| PreToolUse (Bash) | `block_destructive_commands.py` | 위험 명령 차단 — 네트워크 유출+시스템 파괴+Git 파괴+치명적 rm (exit 2) |
| PreToolUse (Edit\|Write) | `block_test_file_edit.py` | TDD 모드 시 테스트 파일 보호 (exit 2) |
| PreToolUse (Edit\|Write) | `predictive_debug_guard.py` | 에러 이력 기반 위험 파일 경고 |
| SessionStart | `restore_context.py` | RLM 포인터 + 과거 세션 인덱스 + Predictive Debugging 캐시 |
| PostToolUse (9개 도구) | `update_work_log.py` | 작업 로그 누적 |
| PostToolUse (Bash\|Read) | `output_secret_filter.py` | 시크릿 탐지 (3-tier 추출, 25+ 패턴, 2-패스 스캔) |
| PostToolUse (Edit\|Write) | `security_sensitive_file_guard.py` | 보안 민감 파일 수정 경고 |
| Stop | `generate_context_summary.py` | 증분 스냅샷 + Knowledge Archive + 안전망 |
| PreCompact | `save_context.py` | 압축 전 스냅샷 저장 |
| SessionEnd | `save_context.py` | `/clear` 시 전체 스냅샷 저장 |

**필수 행동**: 세션 시작 시 `[CONTEXT RECOVERY]` 표시되면, 안내된 파일을 **반드시 Read tool로 읽어** 이전 맥락을 복원.

**상세**: Hook 내부 메커니즘, Knowledge Archive 필드, D-7 인스턴스 → `docs/protocols/context-preservation-detail.md`

## Workflow Parser & Step Registry (Product Build Cycle 1)

`prompt/workflow.md`(부모 자체 워크플로우 청사진, 18 Steps × 3 Phases)를 *읽기·검증*하는 dry-run 인프라. 실 dispatch는 본 사이클에서 차단.

| 구성 | 역할 |
|---|---|
| `/resume` | `workflow_parser.py`를 호출해 8축 검증 + `step-registry.yaml` 갱신. dispatch는 `--no-dispatch` 강제 |
| `workflow_parser.py` | 8 축 dry-run validator (Step ID·헤더·Phase·human·sub-agent·validator·★ 키워드·SOT 선언). `--format=text/table/json` 출력 |
| `step-registry.yaml` | **READ-ONLY METADATA** — workflow.md Step 메타데이터 정적 스냅샷. **NOT runtime state, NOT SOT** (ADR-054 박제) |
| `setup_maintenance.py` | `/maintenance` 시 "Workflow registry drift" 자동 검출 — workflow.md 수정 후 `/resume` 미실행 시 경보 |
| `/dispatch-step N` | Step N을 stub-mode로 dispatch (실 sub-agent 호출 0). 이벤트만 `.claude/context-snapshots/dispatch_log.jsonl`에 append |
| `/dispatch-all` | Steps 1-18 순차 stub-mode dispatch. 단일 session_id 공유. 첫 abort 시 즉시 중단 |
| `workflow_dispatch.py` | dispatcher 본체. real-mode는 `AGW_DISPATCH_REAL=1` + `--allow-real` 이중 게이트 통과 시 **signal 반환** (ADR-055 — Dispatcher는 지시판, Orchestrator가 실 행위자). dispatch_log.jsonl 첫 줄에 `# ... NOT a SOT` 메타 박제. **PR-2**: report에 `autopilot_state` 신호(`auto-proceed`/`user-action-required`/`None`) + abort 시 `outputs/notices/<ts>-<event>.md` 자동 작성 (사용자 안내 채널 (a)+(b)). **PR-3**: `STEP_AGENT_MAP` 1~18 분류 + `real_mode_signal()` (5종 dispatch_action: orchestrator-direct/sub-agent/sub-agent-team/human-assertion/child-cycle) + `--retry-on-abort` `--max-aborts` 옵션 (누적 abort budget) |

**3계층 SOT/메타데이터 경계** (ADR-054):
- 부모 런타임 SOT: `.claude/context-snapshots/latest.md` (단일 파일 SOT)
- 자식 런타임 SOT: `.claude/state.yaml` — workflow.md Step 5가 실행될 때 자식 시스템에 생성. 부모는 미접촉
- 메타데이터: `step-registry.yaml` (런타임 상태 아님)

**상세**: ADR-054 (DECISION-LOG.md), `tests/hook_integration/test_workflow_parser.py` (14 케이스 + table 포맷 6 + drift 7)

## Test Infrastructure (5계층 격리 · 5종 패밀리 · 901 케이스)

`tests/` 트리는 5종 테스트 패밀리와 5계층 격리(ADR-056)로 SOT/RLM 무접촉을 보장하면서 코드베이스 무결성을 결정론적으로 검증한다.

| 패밀리 | 디렉토리 | 추상 레벨 | 케이스 |
|---|---|---|---:|
| **T1 Hook Integration** | `tests/hook_integration/` | 단일 hook subprocess (격리 tmp_path) | 148 |
| **T2 Pipeline** | `tests/pipeline/` | 다중 hook 사슬 (P1 Context Chain · P3 gate_check) | 13 |
| **T3 Dry-Run** | `tests/dry_run/` | workflow.md 18 Steps stub-mode dispatch + 8축 검증 + autopilot 신호 + outputs/notices · retry/budget · real-mode signal 게이트 | 12 |
| **T4 E2E** | `tests/e2e/` | 슬래시 명령 시퀀스 (`/install` → `/resume` → `/dispatch-all` → `/verify-prompts`) — subprocess + L5 fork | 11 |
| **F9 Prompt Runner** | `tests/prompt_runner/` | 110 prompt 회귀 (sha256·md5·byte·char 4-필드 strict) + 스모크 + drift sentinel | 717 |

**5계층 격리** (`tests/conftest.py`):

| 계층 | 메커니즘 | 보호 대상 |
|---|---|---|
| L1 Directory | `CLAUDE_PROJECT_DIR=tmp_path` autouse | 파일 시스템 |
| L2 Environment | `AGW_TEST=1`, `AGW_DRYRUN=1` sentinel | 재귀·실 디스패치 차단 |
| L3 Network | `socket.socket` monkey-patch → `RuntimeError` | 외부 API 호출 0 |
| L4 mtime Gate | `PROTECTED_PATHS` 11개 hash before/after | 부모 SOT/RLM/문서 무변경 |
| **L5 Fork** | `forked_project` fixture (`shutil.copytree` — 비-git 환경 정합) | T3·T4 subprocess가 fork 내부에서만 실행 |

**실행**: `python3 -m pytest tests/ -q` — 901 PASS / 0 FAIL / 0 SKIP / 0 XFAIL.

**상세**: ADR-056 (DECISION-LOG.md)

## 스킬 사용 판별

| 사용자 요청 패턴 | 스킬 | 진입점 |
|----------------|------|--------|
| "워크플로우 만들어줘", "자동화 파이프라인 설계" | `workflow-generator` | SKILL.md |
| "논문 스타일로 써줘", "학술적 글쓰기" | `doctoral-writing` | SKILL.md |

## 설계 원칙

1. **P1 — 정확도를 위한 데이터 정제**: AI 전달 전 Python 등으로 노이즈 제거
2. **P2 — 전문성 기반 위임 구조**: 전문 에이전트에게 위임, Orchestrator는 조율만
3. **P3 — 이미지/리소스 정확성**: 정확한 다운로드 경로 명시, placeholder 불가
4. **P4 — 질문 설계 규칙**: 최대 4개 질문, 각 3개 선택지. 모호함 없으면 질문 없이 진행

## Autopilot Mode

워크플로우 실행 시 `(human)` 단계와 AskUserQuestion을 자동 승인하는 모드. 상세: `AGENTS.md §5.1`

**4계층 품질 보장**: L0(Anti-Skip Guard) → L1(Verification Gate) → L1.5(pACS Self-Rating) → L2(Calibration). 상세: `docs/protocols/quality-gates.md`

**워크플로우 실행 전 반드시 읽기**: `docs/protocols/autopilot-execution.md` — 단계별 체크리스트 + NEVER DO

## ULW (Ultrawork) Mode

프롬프트에 `ulw` 포함 시 활성화되는 **철저함 강도 오버레이**. Autopilot(자동화 축)과 직교. 3가지 강화 규칙: I-1(Sisyphus Persistence), I-2(Mandatory Task Decomposition), I-3(Bounded Retry Escalation).

**상세**: `docs/protocols/ulw-mode.md`

## 언어 및 스타일 규칙

> **위계 (절대 기준 1 근거)**: *내부 LLM 처리* 영역은 **영어** — 토큰 효율(한국어 대비 2~3배 절감) + 정확도(LLM 주 학습 언어) + 해석 일관성. *사용자 대면* 영역은 **한국어** — 명료성·접근성. 두 영역의 경계가 모든 한·영 선택보다 상위 기준.

| 영역 | 언어 | 근거 |
|---|---|---|
| **프레임워크 문서·사용자 대화·질문·보고** (CLAUDE.md, AGENTS.md 본문, 사용자 대면 출력) | 한국어 | 사용자 대면 |
| **에이전트·스킬·훅·커맨드 *내부 지침*** (`.claude/agents/*.md`, `.claude/skills/**` 절차·원칙·매핑, `.claude/commands/*.md` 분석 프로토콜, hook 코드 주석/docstring/내부 로직) | **영어** | 내부 LLM 처리 — 토큰·정확도·일관성 |
| **워크플로우 실행** (자식 workflow.md의 Task·Verification·Review·프롬프트) | 영어 | AI 성능 극대화 |
| **최종 산출물** | 영어 원본 + 한국어 번역 쌍 (`@translator` 서브에이전트) | 정확도 + 접근성 동시 |
| **기술 용어** | 영어 유지 (SOT, Agent Team, Hooks, RLM, ULW 등) | 일관성 |
| **사용자 대면 출력** (`/install`·`/maintenance` 보고 템플릿, hook stderr/stdout 사용자 메시지, 스냅샷 마크다운 헤더) | 한국어 | 사용자 대면 |
| **자연어 매칭 regex** (한국어 워크플로우/사용자 입력 패턴 매칭) | 한국어 리터럴 불가피 | 데이터 본질 — 영어 변환 시 매칭 실패 |
| **도메인 본질이 한국어인 스킬** (`doctoral-writing` 한국어 학술 글쓰기 예시) | 한국어 유지 | 도메인 정확성 우선 (절대 기준 1) |
| **시각화** | Mermaid 다이어그램 선호 | — |
| **깊이** | 간략 요약보다 포괄적·데이터 기반 서술 선호 | 절대 기준 1 |

> **충돌 해소**: *내부 vs 대면* 경계가 모호하면 — (1) 그 텍스트를 LLM이 instruction으로 처리하는가? → 영어. (2) 사용자가 직접 읽는가? → 한국어. 둘 다이면 *분리* (예: `/install`·`/maintenance`의 영어 분석 프로토콜 + 한국어 보고 템플릿).

### 번역 프로토콜

워크플로우에 `Translation: @translator`로 표기된 단계에 한해 `@translator` 서브에이전트 호출. 번역 대상은 텍스트 콘텐츠(`.md`, `.txt`)만. SOT `outputs.step-N-ko`에 기록. 용어 사전 `translations/glossary.yaml` 자동 유지.

## 스킬 개발 규칙

1. **모든 절대 기준을 반드시 포함** — 해당 도메인에 맞게 맥락화
2. **파일 간 역할 분담** 명확히 — SKILL.md(WHY), references/(WHAT/HOW/VERIFY)
3. **절대 기준 간 충돌 시나리오** 구체적으로 명시
4. 수정 후 반드시 **절대 기준 관점에서 성찰**
