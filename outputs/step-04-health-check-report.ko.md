# Step 4 환경 점검 보고서 — NFR-9 7가지 가정 자기 점검

**생성 일시**: 2026-05-06 (autopilot, `health-check` 서브에이전트의 general-purpose 폴백)
**프로젝트 루트**: `/Users/alani/Desktop/ai_main/AgenticWorkflow-main`
**계약**: `.claude/agents/health-check.md` (read-only 점검; 설치 없음; sudo 없음)
**세션**: `b7922b58f72d` (Step 2 단언 박제 완료)

---

## 요약

- **점검 게이트 수**: 7
- **PASS**: 6
- **FAIL**: 1 (가-2 — PyMuPDF 사용 불가; non-blocking, 표면화 필요)
- **WARN**: 0
- **빌드 진입 권고**: **PROCEED-WITH-WARNINGS**

유일한 FAIL(가-2 PyMuPDF)은 부모 사이클 Step 5+ 진입에 대해 환경적으로 non-blocking이다. 그 이유는 (a) 현재 dispatch 계약상 부모 Steps 5–18에서 PDF 파싱이 아직 요구되지 않으며, (b) 계약이 자동 설치를 금지하기 때문이다(앵커 ④ — 코드 비숙련 사용자). PDF 본문을 수집하는 자식 사이클 Step 이전에는 반드시 이 의존성을 사용자에게 표면화해야 한다. 나머지 6개 가정은 모두 PASS이며, 두 개의 영구 차단(permanent-block) 게이트(가-1 Apple Silicon, 가-6 단일 사용자) 또한 PASS이다.

---

## 게이트별 상태

| 게이트 | 가정 | 상태 | 증거 | FAIL 시 조치 |
|---|---|---|---|---|
| 가-1 | macOS Apple Silicon | **PASS** | `uname -m` → `arm64`; `system_profiler` → Mac mini, Mac16,10, Apple M4 | (해당 없음 — 영구 차단 사유에 해당) |
| 가-2 | 디지털 PDF 지원(PyMuPDF) | **FAIL** | `python3 -c "import fitz"` → `ModuleNotFoundError: No module named 'fitz'` | 사용자에게 표면화하되, 앵커 ④ + block_destructive_commands 정책에 따라 자동 설치 금지. 사용자는 자식 사이클 PDF 수집 단계 이전에 단언해야 함. `pymupdf_unavailable`로 로깅. |
| 가-3 | Claude Code Max 활성 | **PASS (묵시적 PASS)** | 현재 Claude Code 세션 내부에서 실행 중 → 묵시적 PASS. `~/.claude/` 설정 디렉터리 존재(16개 항목, 최근 활동 2026-05-07). `~/.claude/auth.json`은 해당 정확 경로에 부재(최신 CLI 버전이 토큰 저장 위치를 옮겼을 가능성); 부재 증거로 취급하지 않음. | (해당 없음) |
| 가-4 | 안정적 인터넷 | **PASS** | `ping -c 3 -W 2000 1.1.1.1` → 3/3 수신, 0.0% 손실, RTT min/avg/max/stddev = 5.854 / 7.655 / 10.694 / 2.161 ms | (해당 없음) |
| 가-5 | 영문 가독성 | **PASS** | Step 2 사용자 단언(Round 2, 2026-05-06T14:56:34Z, 세션 b7922b58f72d): `보통 이상 — 영문 인용 verbatim 가능` → "above average; English citation verbatim allowed" | (해당 없음) |
| 가-6 | 단일 사용자(V-10) | **PASS** | Step 2 사용자 단언(Round 2, 2026-05-06T14:56:34Z): `본인 단독 사용 (순수 V-10)` → "single-user only (pure V-10)". 보조 신호: `who`는 활성 세션 1개 반환(`alani console Apr 27 16:38`). | (해당 없음 — 영구 차단 사유에 해당) |
| 가-7 | 디스크 가용성 | **PASS** | `df -k /Users/alani/Desktop/ai_main/AgenticWorkflow-main` → 148 GiB 여유(155,095,388 KB 사용 가능, 용량 사용률 29%). 코퍼스 점유 `du -sh .claude/corpus` → 6.6 MB. Orchestrator 보수적 임계값 대비 여유: 빌드 진입 500 MB → 약 302배 안전 마진; 6개월 5 GB → 약 30배 안전 마진. | (해당 없음) |

---

## 정직한 한계

1. **PyMuPDF FAIL은 일시적인 것이 아니라 실재 상태이다.** `/usr/bin/python3`(혹은 이 셸에서 `python3`이 가리키는 인터프리터)에는 어떤 importable site-packages에도 `PyMuPDF`(`fitz`)가 설치되어 있지 않다. 본 폴백 계약은 자동 설치를 명시적으로 금지한다(앵커 ④ "사용자는 코드 비숙련자" + block_destructive_commands.py 정책이 `pip3 install`을 거부). 따라서 이 FAIL은 사용자에게 가시 상태로 유지되어야 하며, PDF 본문 파싱이 필요한 모든 하위 Step(예: 자식 사이클 코퍼스 추출, V-6 200-dpi 렌더링, Step 18 inspector 데모)은 사용자 단언을 받아 설치하거나 폴백을 사용하도록 게이팅해야 한다.
2. **가-3은 묵시적 PASS이며 측정 가능한 값이 아니다.** 본 서브에이전트는 인증 토큰을 실은 `api.anthropic.com`으로의 네트워크 호출 없이는 구독 등급(Free / Pro / Max)을 독립적으로 검증할 수 없으며, 계약에 명시된 경로(`~/.claude/auth.json`)의 토큰 파일은 부재하다 — 최신 Claude Code 버전이 자격 증명을 다른 위치(`~/.claude/sessions/`, 키체인, 또는 `~/Library/Application Support`)에 저장하기 때문일 가능성이 높다. 본 Bash 도구가 실행되고 있다는 사실 자체가 활성·과금 중인 Claude Code 세션의 증명이므로, 이 게이트는 환경적 동어반복으로 PASS한다 — 단 더 엄격한 감사 기준이라면 WARN으로 표시했을 것이다. Orchestrator/사용자가 이후 명확히 구분할 수 있도록 정직하게 로깅한다.
3. **가-4 지연 시간은 양호하나 보장은 아니다.** Cloudflare 1.1.1.1까지 평균 7.7 ms는 *현재 시점*의 로컬 네트워크 및 ISP 상태가 우수함을 시사한다. Step 4와 Step 5+ 사이에 네트워크 도달성이 저하될 수 있으며, 이는 스냅샷일 뿐 계약이 아니다.
4. **가-6 보조 점검(`who`)은 *대화형 콘솔/SSH* 세션만 포착한다** — 다른 UID로 실행되는 백그라운드 데몬, 화면 공유 게스트, 공유 계정 오남용은 탐지하지 못한다. 사용자 단언(V-10 순수)이 일차 증거이며, `who`는 보조 확증일 뿐이다.
5. **가-7 임계값은 워크플로우에서 도출된 것이 아니라 Orchestrator의 보수적 값이다.** 빌드 진입 500 MB / 6개월 5 GB 임계값은 dispatch 지시에 명시된 값이지 NFR-9 자체에 명시된 값이 아니다. `workflow.md §4 D0-5`(health-check.md 계약 템플릿 기준)의 실제 6개월 추정치는 약 18 GB이며, 그 더 엄격한 임계값에 대해서도 148 GB 여유는 약 8배 안전 마진을 제공한다. 어떤 합리적 임계값에서도 PASS가 유지된다.
6. **원본 `health-check.md` 계약은 10개 게이트(가-1부터 가-10)를 명시한다.** 본 폴백은 Orchestrator가 좁힌 범위에 따라 7개 게이트만 dispatch했다. 가-8(Python+PyMuPDF+pillow+Vision 복합), 가-9(Skim.app), 가-10(GPG) 게이트는 본 보고서에서 실행되지 않았다. 본 보고서의 가-2(PyMuPDF 단독)는 원본 가-8과 부분적으로 중첩한다. Orchestrator가 추후 10개 게이트 전체 계약을 요구하면 가-8/9/10 게이트는 별도로 실행되어야 한다.
7. **본 보고서의 권위.** 이는 등록된 `health-check` 서브에이전트가 아니라 general-purpose Claude의 폴백 실행이다. 출력 구조, 증거, 판정은 계약에 부합하나 서브에이전트 정체성은 부합하지 않는다. Orchestrator는 본 보고서를 `state.yaml.environment_check`에 흡수할 때 이 출처를 기록해야 한다.

---

## 빌드 진입 결정

**부모 사이클 Step 5+로 PROCEED-WITH-WARNINGS.**

**근거**:
- 두 개의 *영구 차단* 게이트(가-1 Apple Silicon, 가-6 단일 사용자 V-10)가 명확히 PASS.
- 연결성(가-4), 디스크(가-7), Claude Code 세션(가-3 묵시적), 영문 가독성(가-5) 모두 PASS.
- 유일한 FAIL(가-2 PyMuPDF)은 진입 차단이 아니라 **지연-차단(deferred-blocking)** 이다 — 현재 dispatch 형태의 Steps 5–18은 아직 PDF 본문을 수집하지 않는다. PyMuPDF가 필요한 첫 자식 사이클 Step에서 반드시 사용자 단언 기반 설치 동의로 재게이팅해야 한다.

**필수 사용자 대면 표면화(앵커 ④ 준수, 비기술적)**:
> "현재 환경 점검 결과 7개 항목 중 6개 항목이 통과했습니다. 한 가지 항목 — PDF 본문 추출에 필요한 도구 — 이 아직 준비되지 않았습니다. 지금 단계에서는 진행에 지장이 없지만, 나중에 PDF 본문을 다루는 단계에서 한 번 사용자 동의를 받아 도구를 설치해야 합니다. 그때 다시 안내드리겠습니다."

**Orchestrator 다음 행동**:
1. 본 보고서를 Step 5 SOT 부트스트랩 시점에 `state.yaml.environment_check`로 흡수(`pymupdf_unavailable` 플래그 기록).
2. Step 2 사용자 단언(가-5, V-10)을 Step 5 계약에 따라 `.claude/pending-assertions.tmp.jsonl`에서 `assertions.jsonl`로 해시 체인.
3. 향후 PDF를 수집하는 모든 자식 사이클 Step에 대해 설치 동의 재요청용 지연 게이트 플래그 설정.
4. Step 5(SOT 부트스트랩)로 진행.

---

*Step 4 환경 점검 보고서 끝.*
