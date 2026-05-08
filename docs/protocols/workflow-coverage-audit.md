# Workflow Coverage Audit — workflow.md 본문 정찰 보고서

> **목적**: `prompt/workflow.md` 본문(1950 LOC, 18 Steps × 3 Phases)을 read-only 정찰하여 real-mode dispatch 활성화 전제 5개 미결정(Q1~Q5)에 대해 *본문이 답하는 부분*과 *추가 사용자 결정이 필요한 부분*을 분리한다.
>
> **본 문서 위치**: 선택지 3 (정찰) 산출물. 선택지 1 (D-real 설계 사이클)의 *입력 자료*. 코드·SOT 미접촉.
>
> **생성**: 2026-05-06. **작성자 권한**: read-only 정찰 + docs/ 박제만. **재생산**: workflow.md 변경 시 본 문서 갱신 의무.

---

## 0. Executive Summary — 7가지 결정적 발견

| # | 발견 | 의미 |
|---|---|---|
| 1 | **Q1~Q5 중 4개는 본문에 결정적으로 답되어 있음** | 새 사용자 결정 필요량 대폭 감소 |
| 2 | **Q2 (자식 SOT 생성 시점)은 모호 — Step 5와 Step 11 이중 부트스트랩** | 사용자 명시 결정 필요 |
| 3 | **부모 sub-agent 2종(`corpus-loader`, `health-check`) 정의 부재** | Step 3·4 real dispatch 시 즉시 abort. 빌드 선결 |
| 4 | **`outputs/` 디렉터리 부재** | Step 1부터 산출물 경로 부재. 빌드 선결 |
| 5 | **autopilot 5초/5분 timeout 메커니즘 부재** | 부모 시스템 watchdog 필요. 빌드 선결 |
| 6 | **Step 11 이후 cwd가 `~/QAConsulting/`로 *물리 분리*** | 부모 dispatch 범위는 Step 1~11. Step 12+는 자식 자기 운영 |
| 7 | **자식 sub-agent 4종은 Step 11이 *BUILD_HOME 내부에* 생성** | 부모에 미리 정의 불필요 (D0-3 frozen-copy 정합) |

---

## 1. Q1 — Sub-agent 호출 메커니즘

### 본문이 답하는 부분 ✅

**Step별 Agent 명시** (workflow.md 본문 직접 인용):

| Step | Agent | sub-agent 종류 | 정의 위치 |
|---|---|---|---|
| 1 | `@orchestrator` | (Claude Code 메인 세션 자체) | N/A |
| 2 (human) | `@orchestrator` | sub-agent 호출 0 (Step 5 SOT 부트스트랩 전 단계) | N/A |
| 3 | **`@corpus-loader`** | sub-agent (model: sonnet, tools: WebFetch, Bash, Write) | **부모 정의 부재 ⚠️** |
| 4 | **`@health-check`** | sub-agent (model: haiku, tools: Bash, Read) | **부모 정의 부재 ⚠️** |
| 5 | `@orchestrator` | (단일 쓰기 — 절대 기준 2) | N/A |
| 6~9 | `@orchestrator` | + R-Adversarial-5 시 `@reviewer`·`@fact-checker` 호출 | 부모 차용 ✅ |
| 10 (human) | (사용자) | N/A | N/A |
| 11 | `@orchestrator` | CCP 3단계 적용 + sub-agent 4종 *생성* | 자식 BUILD_HOME에 생성 |
| 12~17 | (자식 시스템 자체 운영) | 자식 q1_dispatcher.py | 자식 자기 |
| 18 | (자식) `inspector-demo` | Phase 1+ 활성 | 자식 자기 |

**호출 형태 (workflow.md line 879~883 직접 인용)**:
- Sub-agent 호출: `subprocess.run(..., timeout=120)` — Phase 0 default 120s
- Orchestrator watchdog: 메인 시퀀스 360s timeout
- 병렬 호출 (Step 9·18) join timeout: 300s
- timeout = abstain 동치 → release 차단 + audit `fallback_mode=true`

### 미결정 / 추가 결정 필요 ⚠️

| 미결정 | 본문 답 | 사용자 결정 필요 |
|---|---|---|
| **Step 3 `@corpus-loader`** 정의 부재 | 본문 명세는 있으나 (model: sonnet, tools: WebFetch/Bash/Write) `.claude/agents/corpus-loader.md` 부재 | 빌드 선결 — 부모가 만들지, Step 3 dispatch 시 *동적 생성*할지 |
| **Step 4 `@health-check`** 정의 부재 | 본문 명세 (model: haiku, tools: Bash/Read) | 동일 |
| Claude Code Task tool로 호출하는가? | 본문은 `subprocess.run` 명시 — 그러나 부모 환경에서 sub-agent 호출은 Task tool 경로가 정상 | 호출 메커니즘 — Task tool? 또는 SDK 직접? |

---

## 2. Q2 — 자식 SOT (`state.yaml`) 생성 시점 ⚠️

### 본문이 답하는 부분 (모순 동거)

**Step 5 본문 (line 478~480)**:
> Bootstrap SOT files:
> 1. Create `.claude/state.yaml` with full schema (workflow, phase=research, current_step=5, ...).
> 2. Create `.claude/assertions.jsonl` (empty file — append-only mode).

→ **Step 5가 부모 cwd `.claude/state.yaml`을 부트스트랩**.

**Step 11.0 본문 (line 836~842)**:
```bash
mkdir -p ~/QAConsulting/.claude/{agents,hooks/scripts,commands,corpus,longitudinal}
mkdir -p ~/QAConsulting/{outputs,outputs/answers,outputs/inspector,autopilot-logs}
cp .../agents/{reviewer,fact-checker,translator}.md ~/QAConsulting/.claude/agents/
cp .../hooks/scripts/{output_secret_filter,...}.py ~/QAConsulting/.claude/hooks/scripts/
```

→ **`state.yaml`·`assertions.jsonl`은 cp 목록에 없음**. 즉 부모에서 자식으로 *복사하지 않음*.

**Step 11 Task #10 (line 865)**:
> Bootstrap `${BUILD_HOME}/.claude/state.yaml` with full child-system schema.

→ **Step 11이 BUILD_HOME에서 *별도로* 부트스트랩**.

### 결론

**Step 5 state.yaml과 Step 11 BUILD_HOME state.yaml은 별개 파일**. Step 5의 state.yaml은 *부모 cwd*에 잔존하며 자식으로 이주하지 않는다.

| 가능 해석 | 의미 | 사용자 결정 필요? |
|---|---|---|
| (A) **Step 5 = 부모 작업 staging** | 부모 cwd state.yaml은 Step 1~10 부모 사이클 전용. Step 11에서 자식 BUILD_HOME에 새로 만듦. 부모 사이클 끝나면 staging은 의미 소멸 | **사용자 결정 필요** — 이 모델이 의도된 것인가? |
| (B) **Step 5 = 자식 SOT의 첫 출생지, Step 11이 BUILD_HOME으로 이주** | Step 11.0 cp 명령에 추가 누락이 본문 결손. *이주 누락 패치 필요* | **사용자 결정 필요** — 이 해석이 의도라면 본문 보강 |
| (C) **둘 다 자식 SOT의 다른 phase** | Step 5 = Phase 1 자식 SOT (research), Step 11 = Phase 3 자식 SOT (implementation). 공존 | **사용자 결정 필요** — 두 파일 동시 존재 시 동기화 정책 부재 |

→ **이 결정 자체가 선택지 1 (D-real 설계 사이클)의 첫 의제**. 본문은 명시 답을 주지 않음 — 사용자 단언이 필요.

### ADR-054 정합성 점검

ADR-054는 "자식 SOT는 Step 5에서 생성 — 부모 미접촉"이라 박제했다. 본문 Step 5는 *부모 cwd*에 만들라 명시 → ADR과 본문이 *부드럽게 모순*. 정확한 의미는 (A)~(C) 중 사용자 단언 필요.

---

## 3. Q3 — 산출물 경로

### 본문이 답하는 부분 ✅

**부모 cwd 산출물 (Step 1~11)**:

| Step | Output (영문) | Output (한글) |
|---|---|---|
| 1 | `outputs/step-01-estimation-receipt.md` | `outputs/step-01-estimation-receipt.ko.md` |
| 2 | `.claude/pending-assertions.tmp.jsonl` + `outputs/step-02-assertion-summary.md` | `.ko.md` |
| 3 | `.claude/corpus/<R&D\|Pilot\|GMP\|RA-CMC>/<id>.pdf` × 11 + `.claude/corpus/index.yaml` + `outputs/step-03-corpus-load-report.md` | `.ko.md` |
| 4 | `outputs/step-04-health-check.md` | `.ko.md` |
| 5 | `.claude/state.yaml` + `.claude/assertions.jsonl` + `outputs/step-05-sot-bootstrap-report.md` | `.ko.md` |
| 6~10 | `outputs/step-NN-*.md` | `.ko.md` |
| 11 | 자식 file tree (BUILD_HOME) + `outputs/step-11-build-report.md` + `outputs/step-11-build-ccp-log.md` | `.ko.md` |

**자식 BUILD_HOME 산출물 (Step 12~18)**:

| Step | Output |
|---|---|
| 12 | `~/QAConsulting/outputs/step-12-first-question-bootstrap.md` |
| 13~17 | `~/QAConsulting/outputs/answers/<answer-id>.md` 등 |
| 18 | `~/QAConsulting/outputs/inspector/<demo-id>.md` |

### 미결정 / 추가 결정 필요 ⚠️

| 미결정 | 본문 답 | 사용자 결정 필요 |
|---|---|---|
| 부모 cwd `outputs/` 디렉터리 부재 | Step 11.0이 자식 BUILD_HOME `outputs/`만 mkdir. 부모는 누가? | **빌드 선결 — Step 1 dispatch 시 자동 생성? 또는 사전 생성?** |
| `.claude/corpus/` 부모 cwd 부재 | Step 3 본문이 만듦 (download 대상 디렉터리) | 자동 생성 (mkdir -p) — 결정 불필요 ✅ |

---

## 4. Q4 — 실패·재시도 정책

### 본문이 답하는 부분 ✅

**각 Step "실패 시 복구" 절 명시**. 패턴:

| 실패 유형 | 본문 정책 | 출처 |
|---|---|---|
| 파싱·다운로드 실패 | 자동 재시도 1~3회 (decorrelated jitter, N4-23) | Step 1·3 |
| ★ verbatim 변경 검출 | 즉시 abstain + W1 FAIL + 사용자 PRD 원본 복원 요청 | Step 1 |
| validate_workflow.py W1~W8 1건 이상 FAIL | 자동 재시도 1회 + 여전히 FAIL 시 사용자 비기술 안내 | Step 5·11 |
| sub-agent timeout (120s) | abstain + audit `fallback_mode=true` | Step 11 #15 |
| Orchestrator watchdog timeout (360s) | 강제 abort + audit "orchestrator-timeout" + 사용자 안내 | Step 11 #15 |
| 사용자 부정·재추정 ≥3회 / 영향 변수 연쇄 ≥5단계 | trade-off 제시 모드 강제 전환 (AC-15.4) | Step 2 |
| SHA-256 불일치 (corpus) | 즉시 폐기 + 출처 재확인 + 사용자 알림 (변조 의심) | Step 3 |
| 가-1 FAIL (Windows/Linux) | 빌드 *영구 차단* | Step 4 |
| 가-3 FAIL (Max 구독) | 진입 차단 + 사용자 안내 | Step 4 |
| 가-9 FAIL (Skim) | Homebrew 사용자 1회 단언 → 자동 설치 → 재점검 → 격하 모드 | Step 4 |

### 미결정 / 추가 결정 필요 ⚠️

| 미결정 | 본문 답 | 사용자 결정 필요 |
|---|---|---|
| **재시도 예산 누적 정책** | 각 Step 본문에 개별 정책. 전체 사이클 누적 예산 부재 | **선택지 1 의제** — 18 Step 통합 retry budget? |
| **부분 abort 시 부모 사이클 상태** | Step 5 abort → Step 6~10 진입 차단? 또는 manual 재진입? | **선택지 1 의제** |
| **사용자 비기술 안내 채널** | "사용자에게 안내" 명시. 채널은? Claude Code 화면? Telegram? | **선택지 1 의제** |

---

## 5. Q5 — Human Steps (autopilot 정의)

### 본문이 답하는 부분 ✅

**workflow.md line 1591~1605 매트릭스 직접 인용**:

| Step | 단계 유형 | Autopilot Default | 사용자 행동 |
|---|---|---|---|
| 1 | system | enabled | 자연어 1회 또는 `/build-prd` |
| **2** | **(human)** | **★ 4 키워드 = disabled** / 시스템 추정값 = enabled (5초 무응답 자동) | 자연어 ≤5회 (★ 빨간 칸 + 추정값 부정) |
| 3 | system | enabled | 0 |
| 4 | system | enabled | Homebrew 자동 설치 시 사용자 1회 단언 |
| 5 | system | enabled | 0 |
| **Phase 1 Exit Gate** | **(human)** | **enabled (5초 무응답 자동 진입)** | 자연어 ≤1회 또는 `/proceed-planning` |
| 6~9 | system | enabled | 0 |
| **10** | **(human) — V-9 받기 진입 시점 박제** | **disabled** | 자연어 1회 ("이대로 구현하라") 또는 `/build-prd` — *최소 1회 / 최대 1회 (강제)* |
| 11~17 | system | enabled | 0 |
| 13 운영 첫 질문 | (human) | disabled (사용자 자연어 입력 의무) | 자연어 1회 |
| 18 | (human) trigger | disabled | `/inspector-demo <id>` |

**NFR-7 ≤10회 산술 PASS 확증**: 최소 4회 / 최대 9회 ≤ 10 ✅

### 미결정 / 추가 결정 필요 ⚠️

| 미결정 | 본문 답 | 사용자 결정 필요 |
|---|---|---|
| **5초/5분 timeout 메커니즘** | 본문 박제만 — 실 구현 부재 | **빌드 선결 — 부모 watchdog 스크립트 필요** |
| **CLAUDE.md autopilot 정합** | 부모 CLAUDE.md `Autopilot Mode` 절은 *부모 사이클*의 정의 | 자식 사이클 timeout이 *부모 Claude Code 화면*에서 어떻게 구현되는가? |
| **(human) Step 자동 우회** | autopilot 모드에서도 Step 10은 disabled — 사용자 단언 강제 | 자동화 도구가 어떻게 사용자 입력을 *대기*하는가? Claude Code AskUserQuestion tool? |

---

## 6. 추가 발견 — 본문이 답하지 않는 8가지 분기

3층위 (역방향) 검증으로 발견한 *놓친 축*:

| # | 분기 | 본문 답 | 결정 필요 |
|---|---|---|---|
| 1 | **부모 sub-agent 정의 부재**: `corpus-loader`·`health-check` | **명시 부재** | 부모가 `.claude/agents/`에 추가? Step 3·4 dispatch 직전 *동적 생성*? |
| 2 | **`outputs/` 디렉터리 부재** | Step 1 dispatch 시 자동 mkdir 가정 | 사전 생성 vs 자동 생성 |
| 3 | **autopilot watchdog** (5초 timeout) | 메커니즘 불명 | 부모 hook? 별도 watchdog 프로세스? |
| 4 | **사용자 입력 채널** (자연어 1회 필요한 단계) | Claude Code 메인 세션 의존 | AskUserQuestion tool 사용? 또는 stdin? |
| 5 | **Q2 자식 SOT 부트스트랩 모호** | Step 5 vs Step 11 (위 §2 참조) | 사용자 단언 필요 |
| 6 | **Step 11 `cd ~/QAConsulting && claude`** | 본문 명시 — 새 Claude Code 세션 진입 | 부모 사이클이 어떻게 자식 세션을 *trigger*하는가? 사용자 수동? |
| 7 | **anchor ② 외부 송출 0 정합 — Step 1·3 외부 호출** | Step 1: PRD 송신 1회만 허용 (CON-4). Step 3: ICH/FDA/EMA 메타데이터만. 본문 정합 | Claude Code WebFetch tool 사용 시 자동 정합 |
| 8 | **`validate_workflow.py` W1~W8 구현 상태** | 부모 hook 존재 ✅ — 본 hook이 자식 빌드에서도 호환되는가? | DNA 차용 시점에 자식 BUILD_HOME으로 복사 (Step 11.0 cp 목록에 *없음* — 본문 결손?) |

---

## 7. 빌드 선결 의무 (real-mode dispatch 활성화 전 반드시 처리)

real-mode dispatch 게이트 해제 PR(선택지 1 산출물) 작성 *전*에 다음이 *모두 정합* 상태여야 한다:

| # | 선결 의무 | 영향 Step | 현재 상태 |
|---|---|---|---|
| 1 | `.claude/agents/corpus-loader.md` 정의 | Step 3 | **부재** ⚠️ |
| 2 | `.claude/agents/health-check.md` 정의 | Step 4 | **부재** ⚠️ |
| 3 | `outputs/` 디렉터리 (부모 cwd) | Step 1~10 | **부재** ⚠️ |
| 4 | autopilot 5초/5분 watchdog 메커니즘 | Step 1·2·5·10·Phase 1 Exit | **부재** ⚠️ |
| 5 | (human) Step 사용자 입력 채널 결정 | Step 2·10·Phase 1 Exit | **결정 부재** ⚠️ |
| 6 | Q2 자식 SOT 부트스트랩 의미 단언 | Step 5·11 | **결정 부재** ⚠️ |
| 7 | Step 11 cp 목록 보강 (`state.yaml`/`assertions.jsonl`/`validate_workflow.py` 누락 여부 확정) | Step 11 | **결정 부재** ⚠️ |
| 8 | Sub-agent timeout 실 구현 (subprocess.run 대비 Task tool) | Step 3·4·9·11·14·18 | **결정 부재** ⚠️ |

---

## 8. 선택지 1 (D-real 설계 사이클) 입력 자료로의 이행

본 정찰 보고서는 다음 5가지로 D-real 설계 사이클의 의제를 좁힌다:

| Q | 본문 답 | D-real 사이클에서 결정할 부분 |
|---|---|---|
| Q1 sub-agent 호출 | ✅ 본문 박제 (Agent 명시 + timeout) | (a) Task tool 경로 vs SDK / (b) corpus-loader·health-check 정의 위치 |
| Q2 자식 SOT 생성 | ⚠️ 모호 (위 §2) | (a)/(b)/(c) 해석 중 단언 / Step 11.0 cp 목록 보강 여부 |
| Q3 산출물 경로 | ✅ 본문 박제 | `outputs/` 사전 생성 정책만 결정 |
| Q4 실패 복구 | ✅ Step별 박제 | 18-Step 통합 retry budget + 사용자 안내 채널 |
| Q5 (human) Step | ✅ 매트릭스 박제 | watchdog 구현 메커니즘 + 사용자 입력 채널 |

**효과**: D-real 사이클의 의제가 5개 신규 결정에서 → **8개 선결 의무 + 5개 잔여 결정**으로 정밀화. 본문이 결정적으로 답한 부분에 대해 *추가 사용자 결정 부담 0*.

---

## 9. 다음 단계

1. **본 보고서 사용자 확인** — 발견된 8 선결 의무 + 5 잔여 결정의 정합성 검토.
2. **선택지 1 (D-real 설계 사이클) 진입** — 본 보고서를 입력으로 *real-dispatch-design.md* 작성.
3. **선택지 1 산출물 → 실 PR** — 게이트 해제 + sub-agent 추가 + watchdog 구현.

본 보고서까지 코드·SOT 수정 0건. 부모 SOT/RLM/철학 100% 보존.
