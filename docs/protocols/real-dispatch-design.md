# Real-Mode Dispatch Design — 자식 시스템 빌드 활성화 명시 설계서

> **목적**: `workflow_dispatch.py` real-mode hard-block 해제의 전제로 *8 선결 의무 + 5 잔여 결정*에 대한 결정적 설계 답을 박제한다.
>
> **본 문서 위치**: 선택지 1 (D-real 설계 사이클) 산출물. *별도 사이클 real-mode 게이트 해제 PR*의 입력 자료. 코드 수정 0.
>
> **입력 자료**: `docs/protocols/workflow-coverage-audit.md` (선택지 3 정찰 보고서).
>
> **생성**: 2026-05-06. **다음 갱신**: 사용자 승인 후 PR 진입 직전.
>
> **본 문서의 역할**: workflow.md `FR-15 능동 추정 박제` + `Estimation Receipt` 패턴을 차용하여 *시스템 능동 추정 권장*과 *사용자 단언 슬롯*을 분리. anchor ③(외부 결론 단정 회피) 정합 — 시스템↔사용자 내부는 능동 추정 박제 모드.

---

## 0. Executive Summary

| 영역 | 권장 답 | 사용자 결정 부담 |
|---|---|---|
| **8 선결 의무** | 6건 시스템 권장 (자동 채택 가능) + 2건 사용자 단언 의무 | **2건** |
| **5 잔여 결정** | 모두 사용자 단언 슬롯 | **5건** |
| **PR 분할** | 3 단계 PR 권장 (sub-agent 정의 → autopilot 메커니즘 → real-mode 게이트 해제) | 단계별 승인 |
| **롤백 정책** | 각 PR은 stub-mode 무손상 — 환경변수 게이트로 격리 | 회귀 위험 0 |

**총 사용자 단언 부담: 7건** (8개 선결의무 중 2건 + 5 잔여 결정 5건). 본 설계서 검토 후 한 번에 결정 가능.

---

## 1. 8 선결 의무 — 결정적 설계

### 선결 1: `corpus-loader` sub-agent 정의

| 항목 | 내용 |
|---|---|
| 영향 Step | Step 3 (4영역 시드 코퍼스 11건 다운로드) |
| 본문 명세 (line 354) | model: sonnet, tools: WebFetch/Bash/Write |
| 권장 구현 | 신규 `.claude/agents/corpus-loader.md` (frontmatter + Task 본문 박제) |
| 위치 근거 | Step 3 = *부모 사이클*에서 실행 (Step 12+ 자식 사이클 진입 전) → 부모 `.claude/agents/`에 정의 |
| 자동 채택 가능 | ✅ — 본문 명세 그대로 박제 |
| 사용자 단언 슬롯 | 없음 (anchor ③b 정합 — ★ 4 키워드 임계 외부) |

**박제 내용** (PR 단계에서 실 작성):
```yaml
---
name: corpus-loader
description: "Use when downloading 11 seed PDFs from ICH/FDA/EMA. Phase 0 only."
model: sonnet
tools: WebFetch, Bash, Write
permissionMode: default
maxTurns: 6
memory: project
---
You are the corpus-loader for Step 3. Download 4-area seed PDFs (R&D/Pilot/GMP/RA-CMC),
verify SHA-256 against published checksums, run PyMuPDF dpi=200 page-1 verification,
index metadata to .claude/corpus/index.yaml. NEVER send corpus body externally (anchor 2).
On scanned-PDF detection, abstain that PDF + flag for user.
```

### 선결 2: `health-check` sub-agent 정의

| 항목 | 내용 |
|---|---|
| 영향 Step | Step 4 (환경 10 가정 자기 점검) |
| 본문 명세 (line 401) | model: haiku, tools: Bash/Read |
| 권장 구현 | 신규 `.claude/agents/health-check.md` |
| 자동 채택 가능 | ✅ |
| 사용자 단언 슬롯 | 가-9 (Skim) Homebrew 자동 설치 단언 — Step 4 본문에 이미 박제됨 (sub-agent 외부 사용자 인터랙션) |

**박제 내용**: 본문 line 408~419 Task 그대로.

### 선결 3: `outputs/` 디렉터리

| 항목 | 내용 |
|---|---|
| 영향 Step | Step 1~11 (모든 부모 사이클 산출물) |
| 본문 답 | 명시 부재 |
| 권장 구현 | `workflow_dispatch.py`가 Step 1 dispatch 진입 시 `mkdir -p outputs` 자동 실행 |
| 자동 채택 가능 | ✅ — 자동 생성. 사전 생성 불요 |
| 사용자 단언 슬롯 | 없음 |

**대안 검토**:
- (α) 사전 생성 — 사용자가 `mkdir outputs` 1회. 기각: anchor ④ 코드 무능 정합 위반
- (β) **자동 생성 in dispatch** — 권장. 부수 효과 0
- (γ) Step 1 sub-agent가 생성 — 기각: orchestrator 책임 분산

### 선결 4: autopilot 5초/5분 watchdog 메커니즘 ⚠️ **사용자 단언 의무**

| 항목 | 내용 |
|---|---|
| 영향 Step | Step 2 (5초) / Step 10 (5분 알림) / Phase 1 Exit Gate (5초) |
| 본문 답 | "5초 무응답 시 자동 진입" 박제만, 실 메커니즘 부재 |

**대안 3개**:

| 대안 | 메커니즘 | 위험 |
|---|---|---|
| **(α) Bash sleep + stdin** | dispatch 직전 `read -t 5` shell timeout | ❌ Claude Code 메인 세션은 stdin 없음. 기각 |
| **(β) subprocess timeout in dispatcher** | `workflow_dispatch.py`가 Python `signal.alarm(5)` | ⚠️ Claude 메인 세션 차단 — 위험 |
| **(γ) 논리적 박제 (권장)** | autopilot=enabled → 추정값 자동 채택 (timeout 0). disabled → AskUserQuestion tool 호출 (사용자 수동 응답까지 대기) | ✅ 본문 5초/5분은 *논리적 임계*로 해석. 실 시간 측정 부재. autopilot 의미만 보존 |

**권장**: **(γ)** — 본문 timeout은 *논리적 박제*. autopilot enabled 단계는 시스템 추정값 자동 채택 (실 timeout 측정 0회), disabled 단계(Step 10)는 AskUserQuestion tool로 사용자 입력 대기.

> **사용자 단언 슬롯**: (γ) 권장안 채택? 또는 (β) 실제 timeout 구현 강행?

### 선결 5: human Step 사용자 입력 채널

| 항목 | 내용 |
|---|---|
| 영향 Step | Step 2·10·Phase 1 Exit·Step 13 운영 첫 질문·Step 18 |
| 본문 답 | "사용자 자연어 1~5회" — 채널 명시 부재 |
| 권장 구현 | Claude Code **AskUserQuestion** tool (Anthropic deferred tool) |
| 자동 채택 가능 | ✅ |
| 대안 | (α) stdin — Claude Code 메인 세션 부적합 / (β) Telegram channel — 부모 telegram 스킬 존재하나 사용자 OPSEC 부담 / (γ) **AskUserQuestion tool** (권장) |
| 사용자 단언 슬롯 | 없음 (autopilot 매트릭스 본문 박제로 충분) |

### 선결 6: Q2 자식 SOT 부트스트랩 의미 ⚠️ **사용자 단언 의무**

| 항목 | 내용 |
|---|---|
| 영향 Step | Step 5 + Step 11 |
| 본문 답 | 모호 — Step 5와 Step 11이 *다른 cwd*에서 각자 부트스트랩 |

**3 해석**:

| 해석 | 의미 | ADR-054 정합 |
|---|---|---|
| **(A) Step 5 = 부모 작업 staging** | 부모 cwd `.claude/state.yaml`은 부모 사이클 staging. Step 11이 BUILD_HOME에서 *새로* 부트스트랩. 사이클 종료 시 staging archive | ✅ 정합 — 자식 SOT는 자식이 만든다 |
| **(B) Step 5 = 자식 SOT 첫 출생지, Step 11 이주** | Step 11.0 cp 목록 보강 의무 (state.yaml/assertions.jsonl 추가) | ⚠️ 부분 정합 — 부모가 자식 SOT를 미리 만든다는 의미. ADR-054 "부모 미접촉" 위배 |
| **(C) 둘 다 자식 SOT의 다른 phase** | Phase 1 자식 SOT (research) + Phase 3 자식 SOT (implementation). 동기화 정책 부재 | ❌ 단일 SOT 위반. 절대 기준 2 위배 |

**권장**: **(A)** — ADR-054 정합 + 절대 기준 2 정합. Step 5 state.yaml은 부모 사이클 종료 시 `.claude/state.yaml.parent-cycle-staging.<ts>.bak`로 archive.

> **사용자 단언 슬롯**: (A) 권장안 채택? 또는 (B) 본문 보강? (C는 절대 기준 위배 — 제안 배제)

### 선결 7: Step 11.0 cp 목록 보강 검토

| 항목 | 내용 |
|---|---|
| 영향 Step | Step 11 (자식 시스템 빌드) |
| 본문 답 (line 840) | 6개 hook만 cp: `output_secret_filter, block_destructive_commands, security_sensitive_file_guard, update_work_log, generate_context_summary, _context_lib` |
| 권장 구현 | 본문 그대로 — 6개 hook + 자식이 q1_dispatcher.py·validate_citation_faithfulness.py *신규 생성* |
| 자동 채택 가능 | ✅ — 본문 정합 (자식 신규 생성은 task #6·#7 박제) |
| 잠재 결손 | `validate_workflow.py` cp 목록 부재 — 자식 BUILD_HOME에서 W1~W8 검증 시 어떻게? |

**잠재 결손 분석**:
- workflow.md task #5 (line 860): "Parent agents `{reviewer,fact-checker,translator}.md` already copied" — agent만 명시
- workflow.md task #10 (line 865): "Verify with `validate_workflow.py W1~W8`" — 검증 도구는 어디서?
- → 권장: cp 목록 보강 = `validate_workflow.py` + 의존 `validate_*.py` 추가. PR에서 본문 보강 1줄 ⚠️

> **본 항목은 (선결 6의 (B) 채택 시) 본문 보강 의무 동반**. 권장 (A) 채택 시에도 `validate_workflow.py` 누락은 별개 결손 — 사용자 단언 후 수정 가능.

### 선결 8: Sub-agent 호출 경로

| 항목 | 내용 |
|---|---|
| 영향 Step | Step 3·4·9·11·14·18 (sub-agent 호출 단계) |
| 본문 답 (line 879) | `subprocess.run(..., timeout=120)` — 자식 시스템 내부 명시 |
| 권장 구현 | 부모 사이클 = **Claude Code Task tool** (subagent_type=…) / 자식 사이클 = q1_dispatcher.py 내부 subprocess.run |
| 자동 채택 가능 | ✅ — 본문 명세 정합 |
| 사용자 단언 슬롯 | 없음 |

---

## 2. 5 잔여 결정 — 사용자 단언 슬롯 ⚠️

### 잔여 1: 사용자 비기술 안내 채널

| 옵션 | 장 | 단 |
|---|---|---|
| (a) Claude Code 화면 stdout | 단순 | 세션 종료 시 휘발 |
| (b) `outputs/notices/<ts>.md` 파일 | 영구 박제 | 사용자가 별도 확인 의무 |
| (c) Telegram | 즉시 푸시 | OPSEC 부담 + 부모 telegram 스킬 활성화 의무 |

**권장**: **(a) + (b) 동시** — 화면 + 파일 박제. 가장 정직한 정합.

### 잔여 2: 통합 retry budget

| 옵션 | 정의 |
|---|---|
| (a) 무제한 | 본문 그대로 (각 Step 자기 정책) |
| (b) 18-Step 누적 abort ≤ 3회 | 4번째 abort 시 사이클 중단 + 사용자 안내 |
| (c) Phase별 abort ≤ 1회 | Phase 1·2·3 각각 1회 abort까지 |

**권장**: **(b)** — 정직성 + 무한 루프 차단.

### 잔여 3: 부분 abort 시 사이클 상태

| 옵션 | 정의 |
|---|---|
| (a) Manual 재진입 | 사용자가 `/dispatch-step <N>` 수동 호출 |
| (b) 자동 재시도 1회 | abort 직후 같은 Step 1회 재시도 후 abort |
| (c) Phase 처음으로 rewind | 위험 — 산출물 폐기 |

**권장**: **(b)** — 본문 "자동 재시도 1회" 패턴과 정합.

### 잔여 4: Step 11 후 자식 세션 진입

| 옵션 | 정의 |
|---|---|
| (a) 부모가 자동 trigger | `cd ~/QAConsulting && claude` 자동 실행 — Claude Code multi-session 메커니즘 부재로 어려움 |
| (b) 부모가 명령 표시 + 사용자 수동 진입 | workflow.md line 814 본문 박제 정합 |
| (c) 같은 세션에서 cwd 전환 | Claude Code 단일 세션 내 cwd 변경은 불완전 |

**권장**: **(b)** — 본문 정합.

### 잔여 5: ADR-055 박제

| 옵션 | 정의 |
|---|---|
| (a) 박제 | 본 설계 결과를 ADR-055 "Real-Mode Dispatch 설계" 영구 박제 |
| (b) 박제 안 함 | 본 docs/protocols/ 문서 자체로 충분 |

**권장**: **(a)** — 미래 사이클이 본 설계를 인용 가능. ADR-054와 짝.

---

## 3. PR 분할 계획 (real-mode 게이트 해제)

본 설계 결과는 **단일 PR로 진행 시 R-3 외과성 위반** (총 변경 추정 +500 LOC). 3 단계 PR로 분할:

### PR-1: Sub-agent 정의 + outputs 자동 생성

| 변경 | 파일 | LOC |
|---|---|---|
| `corpus-loader` agent | `.claude/agents/corpus-loader.md` 신규 | +30 |
| `health-check` agent | `.claude/agents/health-check.md` 신규 | +30 |
| `outputs/` 자동 mkdir | `workflow_dispatch.py` 수정 | +10 |
| 회귀 테스트 | `tests/hook_integration/test_workflow_dispatch.py` 확장 | +30 |
| **총** | | **+100** |

**위험**: 0 — sub-agent 정의 신규 + dispatcher 추가 검사 (real-mode 미활성). 회귀 무손상.

### PR-2: Autopilot 메커니즘 + 사용자 안내 채널

| 변경 | 파일 | LOC |
|---|---|---|
| (γ) autopilot 논리 박제 | `workflow_dispatch.py` 수정 | +60 |
| AskUserQuestion 통합 | `workflow_dispatch.py` 수정 | +40 |
| `outputs/notices/` 채널 | `workflow_dispatch.py` 수정 | +30 |
| Retry budget (b) | `workflow_dispatch.py` 수정 | +40 |
| 회귀 테스트 | 확장 | +60 |
| **총** | | **+230** |

**위험**: 중 — Q2 (선결 6) 사용자 단언 (A) 채택 가정. (B) 채택 시 본문 보강 동반.

### PR-3 (✅ 완료, 2026-05-06): real-mode 게이트 해제 + Signal 반환 아키텍처 (ADR-055)

| 변경 | 파일 | LOC |
|---|---|---|
| `--allow-real` + `AGW_DISPATCH_REAL=1` 게이트 해제 | `workflow_dispatch.py` 수정 | +50 |
| Task tool 호출 통합 | `workflow_dispatch.py` 수정 | +80 |
| Step별 실 dispatch 처리 (Step 1·3·4 우선) | `workflow_dispatch.py` 수정 | +60 |
| 통합 회귀 + e2e 테스트 | 확장 | +100 |
| ADR-055 박제 | `DECISION-LOG.md` | +50 |
| `CLAUDE.md` 업데이트 | 수정 | +15 |
| **총** | | **+355** |

**위험**: 고 — 첫 실 sub-agent 호출. PR-3는 Step 1·3·4만 실 dispatch (Step 2 human 우선 검증 후), Step 5~11은 별도 PR-4·5에서 점진 활성.

**총 신규/수정**: +685 LOC × 3 PR. 단일 사이클의 R-3 외과성 한계 대비 *3등분*하여 회귀 위험 격리.

---

## 4. 통합 timeout / retry 정책 매트릭스

| 영역 | 본문 박제 | 권장 구현 |
|---|---|---|
| Sub-agent 호출 | 120s | Claude Code Task tool default + 사이클 watchdog 360s |
| Orchestrator 메인 | 360s | 환경변수 `AGW_ORCHESTRATOR_TIMEOUT_SEC=360` |
| 병렬 호출 | 300s | Step 9·18에서만 적용 |
| autopilot 5초/Step 2 | 논리적 박제 | 추정값 자동 채택 (timeout 무시) |
| autopilot 5분/Step 10 | 논리적 박제 | AskUserQuestion 사용자 응답 대기 |
| Phase 1 Exit Gate 5초 | 논리적 박제 | autopilot enabled = 자동 진입 |
| 통합 retry budget | 명시 부재 | (b) 18-Step 누적 abort ≤ 3 |
| 자동 재시도 | 1회 (각 Step) | 본문 정합 (b) |

---

## 5. 리스크 + 완화

| # | 리스크 | 완화 |
|---|---|---|
| 1 | PR-3 첫 실 dispatch 시 sub-agent 호출 실패 | PR-3는 Step 1·3·4만 활성 → 실패 시 원인 격리 가능 |
| 2 | Q2 사용자 단언이 (B)로 결정 시 본문 보강 동반 | PR-1 직전 본문 보강 + 본 설계 갱신 1 사이클 |
| 3 | Claude Code AskUserQuestion tool deferred — 미스키마 호출 시 InputValidationError | PR-2 진입 직전 ToolSearch로 스키마 사전 로드 |
| 4 | 18-Step 누적 retry budget 도달 시 사이클 중단 | `outputs/notices/cycle-aborted-<ts>.md` + 재진입 명령 안내 |
| 5 | Step 11 자식 빌드 후 부모↔자식 cwd 전환 모호 | (b) 사용자 수동 진입 — 본문 정합 |
| 6 | corpus 다운로드 anchor ② 위반 가능성 | sub-agent의 WebFetch는 "메타데이터·공개 자료 한정" 본문 정합. PostToolUse output_secret_filter 강제 차단 유지 |

---

## 6. ABSOLUTE ANCHOR 정합 점검

| 축 | 본 설계 영향 |
|---|---|
| ① 품질 절대우선 | 7 사용자 단언 = 정직성 최대. 본문 결손은 본문 보강으로만 해결 |
| ② SOT + RLM 불변 | Step 5 staging 해석 (A) — ADR-054 정합. RLM 미접촉 |
| ③ 코드 변경 프로토콜 | 본 설계는 *문서만*. PR-1·2·3 각각 CCP 3단계 적용 의무 |
| 절대 기준 2 | (A) 단일 SOT 의미 보존. (C) 배제 |
| anchor ②(외부 송출) | corpus 메타데이터 한정 — 본문 정합 |
| anchor ③b (★ 4 키워드 추정 0) | 본 설계는 ★ 4 키워드 영역 미접촉 |
| anchor ④ (코드 무능) | autopilot watchdog (γ) — 사용자 코드 0줄 |

---

## 7. 사용자 단언 슬롯 — 7건 한 번에

> **본 설계서를 채택할 시 다음 7건에 대해 한 번에 단언 가능**:

| # | 단언 슬롯 | 권장 답 | 대안 |
|---|---|---|---|
| 1 | **선결 4** autopilot watchdog | (γ) 논리적 박제 | (β) 실 timeout (위험 인지) |
| 2 | **선결 6** Q2 자식 SOT | (A) 부모 staging | (B) 본문 보강 동반 |
| 3 | **잔여 1** 안내 채널 | (a)+(b) 화면 + 파일 | (c) Telegram |
| 4 | **잔여 2** retry budget | (b) ≤3 누적 | (a) 무제한 / (c) Phase별 1 |
| 5 | **잔여 3** 부분 abort | (b) 자동 재시도 1회 | (a) Manual |
| 6 | **잔여 4** 자식 세션 진입 | (b) 사용자 수동 | (a) 자동 trigger |
| 7 | **잔여 5** ADR-055 박제 | (a) 박제 | (b) 본 docs만 |

**가장 단순한 답**: "권장 답 모두 채택" 한 줄.

**가장 안전한 답**: 7건 검토 후 일부 변경 — 변경 항목만 명시.

---

## 8. 다음 단계 — 별도 사이클에서 PR-1 진입

본 설계서 사용자 승인 후:

1. **PR-1 사이클 진입** — sub-agent 2종 정의 + outputs 자동 생성. 위험 0.
2. **PR-2 사이클** — autopilot 메커니즘 + 채널.
3. **PR-3 사이클** — real-mode 게이트 해제 + Step 1·3·4 첫 실 dispatch.
4. **점진 확장** — PR-4 (Step 5·6~9) / PR-5 (Step 10·11) / PR-6 (자식 사이클 진입).

본 사이클까지 코드·SOT 수정 0건. 부모 SOT/RLM/철학 100% 보존.
