# QAConsulting — 사용자 매뉴얼

> 백신/바이오 QA AI 컨설팅 Agent (이하 *QAConsulting*) 의 가장 쉬운 사용법.
>
> 본 매뉴얼은 *사용자가 가장 자주 하는 동작 = `cd → claude → "시작하자"`* 시나리오를 출발점으로 모든 운영을 설명합니다. 사용자 코드 0줄 가정(anchor ④ user-code-illiterate) — 자연어 명령만 사용합니다.

---

## 목차

1. [사전 준비 (한 번만)](#1-사전-준비-한-번만)
2. [가장 쉬운 사용법 — `"시작하자"` 한 줄](#2-가장-쉬운-사용법--시작하자-한-줄)
3. [`"시작하자"` 입력 시 시스템 내부에서 일어나는 일 (단계별)](#3-시작하자-입력-시-시스템-내부에서-일어나는-일-단계별)
4. [사용자 안내 모드 화면 — 4 모드 안내](#4-사용자-안내-모드-화면--4-모드-안내)
5. [Mode A — 답변 받기 (가장 흔한 사용)](#5-mode-a--답변-받기-가장-흔한-사용)
6. [Mode B — 과거 답변 검토 (longitudinal review)](#6-mode-b--과거-답변-검토-longitudinal-review)
7. [Mode C — Phase 전환 단언](#7-mode-c--phase-전환-단언)
8. [Mode D — Inspector demo (Phase 1+ 비활성)](#8-mode-d--inspector-demo-phase-1-비활성)
9. [답변의 구성 요소 이해](#9-답변의-구성-요소-이해)
10. [TDC Level 활성화 (난이도 진화) 사용법](#10-tdc-level-활성화-난이도-진화-사용법)
11. [한계와 트러블슈팅](#11-한계와-트러블슈팅)
12. [Forbidden options — 왜 메뉴에 보이지 않는가](#12-forbidden-options--왜-메뉴에-보이지-않는가)
13. [자주 묻는 질문 (FAQ)](#13-자주-묻는-질문-faq)

---

## 1. 사전 준비 (한 번만)

| 항목 | 확인 명령 | 비고 |
|---|---|---|
| Claude Code CLI 설치 | `claude --version` | macOS 권장 (Skim 통합) |
| `~/QAConsulting/` 경로 존재 | `ls ~/QAConsulting/` | 부모-자식 분리 cwd. MB-1 directory boundary 발효 위치 |
| Skim PDF reader 설치 | `mdfind -name "Skim.app"` | `skim://` 딥링크 도달 매개 (V-7) |
| PyMuPDF (선택, 첫 PDF 캡쳐 시 동의 후 설치) | `python3 -c "import fitz; print(fitz.__version__)"` | 200 dpi 페이지 캡쳐 (V-6). 미설치 시 첫 사용 시 abstain → 사용자 동의 후 `pip3 install pymupdf` |

> **참고**: 본 저장소가 *개발 위치(`~/Desktop/ai_main/AgenticWorkflow-main/child/`)* 라면 `cd child && claude`로 진입해도 동일 동작합니다. 배포 위치(`~/QAConsulting/`)는 ADR-ROUTER-LANG와 MB-1·MB-2의 path resolution 기준입니다.

## 2. 가장 쉬운 사용법 — `"시작하자"` 한 줄

```bash
cd ~/QAConsulting && claude
```

```
시작하자
```

이게 전부입니다. 이후 메뉴가 등장하고, 자연어로 모드를 선택하고, 자연어로 질문하면 됩니다. *어떤 슬래시 명령도 외울 필요 없습니다 (anchor ④).*

> **시작 의도의 자연어 변형 — 키워드 매칭 없음**
>
> 시스템은 의미를 인식합니다. 다음은 *예시*일 뿐입니다 (정규식·키워드 리스트가 아님 — `state.yaml.guidance_mode.semantic_recognition.hardcoded_keyword_list = false` SOT 박제):
>
> "시작" / "시작하자" / "start" / "워크플로우를 시작하자" / "작업을 시작하자" / "이제 해보자" / "begin" / "쓰자" / "들어가자" — 그리고 *의미적으로 동치*인 모든 한·영 변형.
>
> Claude 메인 세션의 LLM이 첫 입력의 *의도*를 직접 판별하므로, 위 목록에 없는 표현이라도 시작 의미가 명확하면 동일하게 작동합니다.

## 3. `"시작하자"` 입력 시 시스템 내부에서 일어나는 일 (단계별)

> 이 섹션은 사용자가 직접 손댈 일은 없지만, *무엇이 일어나는지 알면 트러블슈팅 시 도움*이 됩니다. 자세한 메커니즘은 [`QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md`](QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md) 를 참조하세요.

### 3.1 세션 시작 (Claude Code 시작 시 자동)

`claude` 실행 → SessionStart hook가 다음을 자동 복원:
- **RLM 캐시** (`~/QAConsulting/.claude/context-snapshots/latest.md`) — 이전 세션 작업 맥락
- **assertions.jsonl** — V-5/6/7/8/10 사용자 단언 + ★ 4 키워드 임계 (10 hash-chained records, 부모 chain의 연속)
- **longitudinal index** — 이전 답변 사이클의 ALCOA+ 9-속성 audit 인덱스 (Phase 1+에서 활성)
- **Predictive Debugging cache** — 위험 파일 사전 경고용

이 시점에 `child/.claude/state.yaml` 이 부재하면 (현재 Phase 0 baseline 첫 운영 진입 시점) `state-schema.yaml`의 기본값으로 시드됩니다 (`AGW_CHILD_SOT_WRITER=orchestrator` 환경에서만).

### 3.2 첫 입력의 *의미* 판별 (Claude 메인 세션 LLM)

본 child Claude Code 세션에서 LLM(즉, 메인 세션의 Claude)은 첫 사용자 입력의 *의미*가 다음 중 어느 쪽인지 직접 판별합니다 (정규식·키워드 매칭 0건):

| 첫 입력 의미 | 분기 |
|---|---|
| **시작 의도** ("시작하자" 등) | → `@smart-router` 호출 → 4. 사용자 안내 모드 화면 |
| **명시적 질문** ("이 deviation은 Critical인가?" 등) | → 메뉴 우회, Mode A로 직접 진입 (Step C-1) — 답변 산출 의도가 명백 |
| **모호** | → 보수적으로 메뉴 표시 (사용자가 질문하려 했다면 즉시 "A"로 진입 가능) |

### 3.3 `@smart-router` 호출 시 내부 동작 (Step C-0)

활성 조건은 *세션의 첫 입력*일 때만 — 이후 메뉴를 다시 띄우지 않습니다 (`active_at = session_start_first_input_only`).

`@smart-router` 가 차례로 수행:
1. `child/.claude/state.yaml` 의 `execution_modes` 필드 읽기 (없으면 `state-schema.yaml`에서 시드)
2. **Forbidden options 자가 검사** (3-axis: casefold + substring + bilingual cross-field) — 부모 빌드 territory 항목이 메뉴에 침투하면 *routing-leak* 이벤트 박제 후 거부
3. SOT 순서대로 메뉴 verbatim 렌더링 (옵션 합성·재정렬 0건)
4. 사용자 자연어 응답 → 의미 매핑 → orchestrator에 모드 target 반환

### 3.4 SOT 단일 쓰기 (Q-1-β + atomic write)

세션 중 SOT(`child/.claude/state.yaml`) 쓰기는 *오직* orchestrator만 수행 (`AGW_CHILD_SOT_WRITER=orchestrator`). `q1_dispatcher.py` PreToolUse hook이 비-orchestrator 쓰기를 차단합니다 (advisory `fcntl.flock` 5s timeout + POSIX rename atomic).

## 4. 사용자 안내 모드 화면 — 4 모드 안내

`@smart-router` 가 그리는 화면은 정확히 다음 형태입니다 (한국어, anchor ④, 머리말·이론·마케팅 문구 0):

```
지금 선택할 수 있는 모드:

[A] 답변 받기 — 자연어 질문을 입력하면 인용·페이지캡쳐·딥링크가 붙은 3-type 답변을 받습니다.
[B] 과거 답변 검토 — 이전 답변 사이클의 audit 기록과 longitudinal 학습 흐름을 봅니다.
[C] Phase 전환 단언 — 현재 Phase(0)에서 다음 Phase(1+)로 진입을 단언합니다.
[D] Inspector demo — FR-12 외부 검증 시연 (Phase 1 활성 시 — 현재 비활성)

어떤 모드로 진행하시겠습니까? (예: "A", "답변 받고 싶어", "longitudinal 검토" 등 자연어 가능)
```

> 정확한 라벨은 SOT verbatim 이므로, `state.yaml` 편집 없이는 합성·재정렬 불가합니다 (이것이 자식 시스템 신뢰의 근거).

응답은 자연어로 가능합니다:
- `"A"` / `"답변"` / `"질문하고 싶어"` / `"answer"` → Mode A
- `"B"` / `"longitudinal"` / `"과거 답변 보고 싶어"` / `"history"` → Mode B
- `"C"` / `"Phase 1로"` / `"단계 올려"` / `"upgrade"` → Mode C
- 비활성(`enabled: false`) 모드 선택 시 → 활성 요구사항 안내 후 메뉴 재렌더링

## 5. Mode A — 답변 받기 (가장 흔한 사용)

**Target**: 답변 산출 9단계 (Step C-1~C-9)

### 5.1 사용자 시점

```
"이 deviation은 Critical인가? 우리 회사 SOP는 X로 분류했는데 ICH Q9 기준으로는 어떻게 봐야 할까?"
```

이 한 줄로 충분합니다. 9단계는 *내부적*으로 자동 진행되며, 사용자가 받는 출력은:

1. **텍스트 답변** (markdown) — 규제 해석 / 트렌드 / 방향성 3-type 중 영역 매핑된 dominant type
2. **인용 박스** — `[trace:corpus-id=...]` 마커 + ICH Q9 §X.Y verbatim 95% (Levenshtein ≥0.97)
3. **페이지 캡쳐** — `outputs/step-NN-<corpus>-page-<N>-200dpi.png` 자동 생성, sha256 박제
4. **Skim 딥링크** — `skim://...` URI (클릭 시 macOS Skim이 원문 해당 페이지로 도달)
5. **draft for human review 마킹** (FR-7) — *모든* 외부 송출 답변 의무 부착
6. **수신자 양식 분기** (FR-13) — 질문 발신자가 상사면 의사결정-압축 형식 / 유관부서면 운영 디테일
7. **다음 무기** (FR-14) — "다음에 받을 수 있을 추가 질문" + "다음 준비 자료" 제안
8. **ALCOA+ audit 기록** — `child/.claude/audit.jsonl` append-only, hash chain 박제

### 5.2 NFR-3 wall-clock 목표

| Phase | 첫 응답 | 완전 응답 |
|---|---|---|
| Phase 0 | ≤ 5분 | ≤ 5분 (현재 baseline; Step 12 사례: 3초) |
| Phase 1+ | ≤ 2분 | ≤ 2분 |

### 5.3 영역·시나리오 매핑 (T2-A 4축 사전 해석)

`@q-comprehension` sub-agent가 질문을 4축으로 사전 해석:

| 축 | 의미 | 예시 (위 deviation 질문) |
|---|---|---|
| **문자** (literal) | 표면적 질문 | "deviation Critical 분류" |
| **암묵** (implicit) | 명시되지 않은 가정 | "회사 SOP가 ICH 위계상 어디에 있는가" |
| **정치** (political) | 발신자의 입장·이해관계 | "QA 담당자 입장에서 SOP를 변경할 권한이 있는가" |
| **발신자** (sender) | 답변이 누구에게 가는가 | "상사·유관부서·외부 감사자 중 누구" |

이후 영역(R&D / Pilot / GMP / RA-CMC × 18 시나리오 매트릭스)에 매핑됩니다.

### 5.4 4계층 검증 게이트 (Step C-6)

| 계층 | 검증 | 실패 시 |
|---|---|---|
| **L0** Anti-Skip | 답변 byte 임계 (≥100 bytes 기본) | 재시도 |
| **L1** Verbatim Levenshtein | V-5 ≥0.97 (사용자 단언값) | 재시도 또는 abstain |
| **L1.5** pACS 자기채점 | F·C·L 각 ≥0.7 (Phase 0 기본) | 재시도 |
| **L2** Adversarial 이중 | `@reviewer` + `@fact-checker` 독립 검증 | divergence > max_delta(0.20 기본) → 재시도 |

L2 한 계층이라도 FAIL → *abstain* 또는 *unsupported marking* (FR-1 AC-1.3) — 임의 단정 절대 금지 (anchor ③).

## 6. Mode B — 과거 답변 검토 (longitudinal review)

**Target**: longitudinal read flow

이전 답변 사이클의 audit 기록을 시간순으로 조회합니다. Phase 0에서는 `child/.claude/audit.jsonl` 의 hash-chained 레코드를 읽고:

- 답변 ID, 영역, 시나리오, 수신자 양식
- pACS 점수 (F·C·L), L2 divergence
- 인용 코퍼스, 페이지 캡쳐 경로, Skim URI
- 다음 무기로 제안되었던 항목
- ALCOA+ 9-속성 (Attributable, Legible, Contemporaneous, Original, Accurate, Complete, Consistent, Enduring, Available)

Phase 1+에서는 longitudinal hook trio가 활성되어 자동 학습 흐름이 추가됩니다 (T2-C, H-3 spec).

## 7. Mode C — Phase 전환 단언

**Target**: Phase-transition assertion subroutine

현재 Phase 0(baseline)에서 Phase 1로 진입하는 *사용자 단언*을 박제합니다. Phase 전환은 *시스템 자율 승격이 절대 불가* (anchor ③b strict + ④):

1. 현재 Phase 의 Exit Gate 충족 항목 표시 (Quality-Extended Mode 활성 여부, NFR-3 watchdog, V-N 임계 무결성 등)
2. 사용자 자연어 단언 입력 (예: "Phase 1로 진입한다 — 이유: GMP 시나리오 5건 답변 완주 + L2 divergence < 0.10 지속 1개월")
3. `assertions.jsonl` 에 `phase_transition_assertion` 레코드 박제 (asserted_by_user: true)
4. SOT `phase` 필드 갱신 (`research → planning → implementation → operation` 중 다음으로)

> Phase 전환은 **빌드 사이클 재실행이 아닙니다**. 부모 워크플로우의 Step 1~11(빌드)은 *이미 완주됨*. Phase는 운영의 성숙도 marker입니다 (Phase 0 = baseline, Phase 1+ = 추가 hook·sub-agent·MCP 활성).

## 8. Mode D — Inspector demo (Phase 1+ 비활성)

**Target**: disabled-notice (Phase 0)

FR-12 inspector demo 는 외부 검증자가 시스템을 점검하는 시연 모드. Phase 0에서는 **구조적으로 비활성** (`enabled: false`):

```
Mode D는 Phase 1 활성 시 사용 가능합니다.
활성 요구사항: Phase 0 → Phase 1 전환 단언이 assertions.jsonl에 박제되어야 합니다.
(현재: phase=research/planning/implementation, 운영 마일스톤 마커 미충족)
```

선택 시 Mode C(Phase 전환 단언)로 안내됩니다.

## 9. 답변의 구성 요소 이해

답변 산출은 *텍스트 답변 + 시각 산출물(페이지 캡쳐·딥링크)* 의 결합입니다. ★ verbatim 정의에 "원문 페이지 캡쳐"와 "하이퍼링크"가 *명시*되어 있어 — **답변의 자격 절반이 시각성·도달성에 있습니다**.

### 9.1 텍스트 답변 (3-type)

영역(D-3)별 우선 type 이 다릅니다:

| 영역 | 우선 type | 형식 |
|---|---|---|
| R&D | 규제 해석 | "ICH Q5E 기준 ... — 본 case는 §X.Y에 해당" |
| Pilot | 방향성 | "다음 단계는 ... 권고. 근거 ICH Q8 §X" |
| GMP | 규제 해석 | "21 CFR Part 211.X 또는 EU GMP Annex 1 §X 기준 ..." |
| RA-CMC | 규제 + 방향성 (tied) | 둘 다 산출, J-1 결정적 산식으로 dominant 결정 |

### 9.2 인용 박스 (V-5 verbatim 95%)

```
[trace:corpus-id=ich-q5e-2004]
> "When evaluating ... " (verbatim Levenshtein 1.000)
   — ICH Q5E (2004) §3.2.5 line 142, page 18
```

- Levenshtein ≥ 0.97 (사용자 단언 V-5; 1.000 strict 권고)
- 페이지·섹션·라인 번호 의무
- D-4 권위 위계 (ICH > FDA > EMA > 사용자 SOP) 명시

### 9.3 페이지 캡쳐 (V-6 200 dpi)

`outputs/step-NN-<corpus-slug>-page-<N>-200dpi.png` 형식으로 자동 저장. PyMuPDF 1.26.5 기준 200 dpi PNG, sha256 박제.

자동으로 macOS Preview가 호출되어 사용자 시각 영역에 *직접* 띄워집니다 (`open <capture.png>`).

### 9.4 Skim 딥링크 (V-7 — L-1-δ + L-1-ε fallback)

```
🔗 skim://localhost/Skim/ICH%20Q5E.pdf?page=18
```

클릭 시 macOS Skim 앱이 해당 페이지로 즉시 도달. **L-1-δ** 기본 경로 + **L-1-ε** fallback (Skim 미실행/PDF 미열림 시 대체 경로) 통합.

### 9.5 *draft for human review* 마킹 (FR-7)

모든 외부 송출 답변에 의무 부착:

```
─── ★ draft for human review — release 전 사용자 검토 필수 ───
```

이 마킹 없이 외부 송출 시 anchor ⑦ traceability 위반으로 박제됩니다.

### 9.6 ALCOA+ audit 기록 (FR-8)

`child/.claude/audit.jsonl` append-only, N4-27 hash chain (부모 `assertions.jsonl` chain의 연속).

## 10. TDC Level 활성화 (난이도 진화) 사용법

> Cycle 6 (2026-05-08) 도입. *우수와 최고를 구별*하는 4-tier 평가. 자세한 사양 → [`child/CLAUDE.md`](child/CLAUDE.md) "TDC" 섹션 + [`child/DECISION-LOG.md`](child/DECISION-LOG.md) ADR-TDC-1.

### 10.1 기본 — Level 0 (pass/fail floor)

기본 사용 시 추가 작업 0건. 모든 답변은 Level 0 (pACS ≥0.7, L2 divergence ≤0.20, L0 ≥100 bytes 등) 기본 게이트 적용.

### 10.2 Level 1 (Excellent) 활성화 — 자연어 단언

```
"이번 세션은 Excellent로 운영"
또는
"이 답변은 Level 1로 평가해주세요"
또는
"Excellent tier 켜라"
```

조건 (모두 충족 안 시 *protocol violation* 박제):
1. Quality-Extended Mode 가 *이미* 활성 (NFR-3 5분 watchdog 비활성화 상태)
2. `assertions.jsonl` 에 `tdc_level_assertion` 레코드 박제 (자연어 단언 시 자동)
3. anchor ③b · W1 invariants 박제

활성 시 효과:
- pACS F·C·L 각 ≥0.85 (Level 0 의 0.7 대비 강화)
- L2 divergence < 0.10 (0.20 → 0.10)
- L0 anti-skip + V-3 4축 깊이 추가

### 10.3 Level 2 (Master) 활성화

```
"이 답변은 Master 수준으로 평가"
```

추가 조건 + Level 1 만족:
- pACS F·C·L 각 ≥0.95 + 직렬화 한계 enumeration ≥3 + claim별 uncertainty interval
- L2 divergence < 0.05 + agreement-strength matched
- 외부 anchor 상관 (사용자 feedback) ≥0.6 (`plateau_detection.sample_count_min` = 100 누적 후만 운영 가능)

### 10.4 Level 3 (Asymptote) — 영원한 도전

자체 단언 불가 (anchor ③ 위반). FR-12 inspector demo 외부 검증 시에만 *접근 가능*. Phase 0 ceiling = Level 2.

### 10.5 절대 미접근 영역

> **V-5 / V-6 / V-7 / V-8 임계는 TDC가 *영원* 미접근.** 사용자 단언만 변경 가능 (`assertions_snapshot`).
>
> W1 ★ verbatim sanctity 정의 또한 *불변*. Level 1+ 가 *주변 정밀도*(page/section/line/D-4 위계)를 강화할 수 있으나 "verbatim 100%" 자체는 박제 그대로.

## 11. 한계와 트러블슈팅

### 11.1 PDF 페이지 캡쳐 abstain (PyMuPDF 미설치)

증상: 답변에 페이지 캡쳐 PNG 가 생성되지 않고 `[abstain: PyMuPDF unavailable]` 마킹.

해결:
```
"PyMuPDF 설치해도 좋다"
```
시스템이 사용자 동의를 박제하고 `pip3 install pymupdf` 를 1회 수행 (settings.json `permissions.deny` 의 `pip3 install` 가드 — 사용자 명시 단언 시에만 한시 우회).

### 11.2 EMA PV / FDA PV 코퍼스 부재

증상: RA-2/3/4 시나리오 답변 시 `[abstain: EMA PV / FDA PV corpus gap]` 마킹.

해결: D-2 코퍼스 확장 user-decision 트리거. 자연어로:
```
"D-2 코퍼스를 12로 확장해서 EMA PV·FDA PV 추가"
```

### 11.3 PRD §10 R-1~R-8 placeholder

증상: 특정 R-row 매핑 시 `[R-coverage gap detected]` 마킹.

해결: Phase 3 운영 위험 인지 — 답변 본문 그대로 사용하되 *draft for human review* 마킹을 강조.

### 11.4 Failover (R-9 (f) Anthropic API outage)

증상: NFR-3 5분 wall-clock 임계 초과 + Claude API 응답 없음.

해결 (Phase 0): warning 표시 + 사용자 결정 대기. Phase 1+ 에서는 Phase 3 local LLM fallback 활성.

### 11.5 Failover (R-9 (g) 구독 lapse)

증상: Claude 구독 만료. Phase 0 = Claude-only 이므로 단일 모델 unverified 마킹.

해결 (Phase 0): 사용자가 구독 갱신 후 재시도. Phase 1+ 3-way (Claude + Codex + Gemini CLI) 활성 시 fallback.

### 11.6 R-10 storage cleanup

증상: NFR-9 가-7 watermark — disk free < threshold (10 GB 기본).

해결: `outputs/` 디렉터리 오래된 페이지 캡쳐 PNG 정리 권고. 자연어로:
```
"outputs/ 의 6개월 이상된 PNG 정리 후보 보여줘"
```

### 11.7 child/.claude/state.yaml 미부트스트랩

증상: smart-router 가 "child SOT not bootstrapped — initialization required before routing" 에러.

해결: `AGW_CHILD_SOT_WRITER=orchestrator` 환경 변수 확인. 첫 답변 사이클이 SOT 인스턴스를 시드하므로, Mode A로 우회 진입(첫 입력을 명시적 질문으로) 후 자동 부트스트랩.

### 11.8 routing-leak 이벤트

증상: `[routing-leak detected] execution_modes entry "<id>" matched forbidden string ...`

원인: SOT `execution_modes` 에 부모 빌드 territory 항목이 침투됨 (예상되지 않은 상태). orchestrator가 SOT를 reconcile 한 후 다시 시작.

## 12. Forbidden options — 왜 메뉴에 보이지 않는가

다음 항목은 *어떤 경로·관리자 플래그·조건 분기로도* 사용자 안내 모드 화면에 **노출되지 않습니다** (`state.yaml.guidance_mode.forbidden_options` SOT 박제):

- **Infrastructure Build re-execution** (영문) / **Infrastructure rebuild** / **Infrastructure Build 재실행** / **인프라 빌드 재실행** / **인프라 재빌드** — 한·영 변형 모두 박제 (ADR-ROUTER-LANG, 2026-05-08)
- 부모 빌드 territory 슬래시 명령: `/dispatch-step`, `/dispatch-all`, `/resume`, `/install`, `/maintenance`, `/setup-prompts`, `/verify-prompts`, `/run-prompts`, `/resume-prompts`, `/build-prd`, `/proceed-planning`

이유: 자식 시스템은 *제품 실행* (사용) 측이고, 부모 빌드 사이클은 *이미 완주됨*. 빌드 territory 재진입은 *별도 부모 사이클* 에서만 가능 — 자식 운영 세션은 진입할 수 없도록 **MB-1·MB-2·MB-3·MB-4 4 메커니즘**으로 *구조적*으로 차단되어 있습니다 (filter·조건 은닉 0건).

자세한 메커니즘 → [`QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md`](QACONSULTING-ARCHITECTURE-AND-PHILOSOPHY.md) "구조 분리" 섹션.

## 13. 자주 묻는 질문 (FAQ)

### Q1. 슬래시 명령(`/...`)을 외워야 하나요?

**아니요.** anchor ④ user-code-illiterate — 사용자는 자연어만 사용합니다. 슬래시 명령은 빌드 사이클 전용(`build-only/`)이며 운영 세션에서는 노출되지 않습니다.

### Q2. 메뉴를 다시 보고 싶을 때는?

세션을 새로 시작하세요 (`Ctrl+D` → `claude`). `@smart-router` 는 *세션의 첫 입력*에만 활성화됩니다 (`active_at = session_start_first_input_only`) — UX 결함 방지.

### Q3. 답변에 "draft for human review" 마킹을 떼도 되나요?

**불가**. 모든 외부 송출 답변에 의무 부착(FR-7). 마킹 없이 송출 시 anchor ⑦ traceability 위반 박제.

### Q4. 답변이 Level 2 라고 생성됐는데 사용자가 단언한 적 없습니다?

**Protocol violation 박제** — 시스템 자율 승격 0건이 보장됩니다 (anchor ③b strict). `assertions.jsonl` 에 `tdc_level_assertion` 레코드가 *반드시* 사용자 자연어 단언으로 박제되어야 합니다. 시스템이 자체로 Level 승격 시 `tdc-evolution-protocol-violation` 이벤트가 audit에 박제되며 fallback to Level 0.

### Q5. 첫 답변이 NFR-3 5분 wall-clock 을 초과했습니다.

R-9 (f) outage 가능성 — Phase 0 에서는 warning 표시 후 사용자 결정 대기. 실제 사례(Step 12)는 PyMuPDF 미설치 중 abstain으로 3초 응답 — 도구 부재 확인이 가장 흔한 원인.

### Q6. 부모 워크플로우(`prompt/workflow.md` Step 1~18) 를 다시 실행할 수 있나요?

**자식 운영 세션에서는 불가** — 위의 [Forbidden options](#12-forbidden-options--왜-메뉴에-보이지-않는가) 참조. 별도 부모 사이클(`cd ~/Desktop/ai_main/AgenticWorkflow-main && claude`) 에서만 가능합니다. 자식과 부모는 cwd 경계로 *구조적*으로 분리됩니다 (MB-1).

### Q7. 영어로 질문해도 되나요?

**예**. ★ 4-keyword 인식이 한·영 의미 동치 박제이며, T2-A `@q-comprehension` 도 한·영 양쪽 4축 사전 해석 가능. 단 사용자 단언 가-5 = "보통 이상" 영문 readability 가 전제 — 답변 본문은 한국어가 기본, 인용은 원문 verbatim (대부분 영문).

### Q8. 한 세션에서 여러 모드를 전환할 수 있나요?

**예** — 단 *세션 시작 시 첫 입력*만 메뉴를 띄웁니다. 이후 자연어로:
```
"longitudinal review로 전환"
"다시 답변 받기"
```
와 같이 자유롭게 전환. Orchestrator 가 의미 인식 후 해당 mode target으로 dispatch.

### Q9. 답변 산출 중 Ctrl+C 로 중단하면 어떻게 되나요?

`child/.claude/audit.jsonl` 에 *부분 record* 가 박제될 수 있습니다 — N4-27 hash chain은 unbroken 유지 (atomic write). 다음 세션 시작 시 SessionStart hook이 incomplete 마킹을 surface 하고, 동일 질문 재시도 시 abstain 판단을 위한 "이전 시도 partial" 컨텍스트로 활용됩니다.

### Q10. 사용자 단언 V-5/6/7/8 을 변경하고 싶습니다.

`assertions.jsonl` 의 *append-only* hash chain에 새 레코드 박제. 자연어로:
```
"V-5 임계를 0.99로 강화한다"
```
시스템은 이전 V-5 단언을 *덮어쓰지 않고* 새 레코드로 추가하며, `assertions_snapshot` 의 `v5_threshold` 필드가 최신값으로 갱신됩니다. anchor ③b strict — 시스템 자율 추정 0건.

---

[Built by]: parent AgenticWorkflow Step 11 (orchestrator-direct), 2026-05-07
[Genome]: 2026-04-30 full inheritance from parent CLAUDE.md + AGENTS.md + soul.md
[Status]: Phase 0 baseline operational — Step 12 first-answer 사례 outputs/step-12-first-answer.md 참조
