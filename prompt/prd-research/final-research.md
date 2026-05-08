---
type: synthesis-input-final
synthesizes-rounds: r01-r04
created: 2026-04-28
last-updated: 2026-04-29
absolute-anchors-applied:
  - 1-quality-first
  - 2-local-execution-only
  - 3-approval-before-final-output
status: rounds-01-02-03-04-completed; gap-reflection-r05-input-applied-2026-04-29; rounds-05-N-pending
output-rule: "선택지·근거·미해결 질문·LOCAL 태그 보존. 결론 단정 금지. PRD.md 본문 작성 금지."
total-source-files: 92
synthesis-methodology: "distilled 1차 통합 + raw 발췌 인용 + cross-cutting 본문 박제 + _meta SOT 채택 + gap-reflection 4단 읽기 박제 (2026-04-29)"
gap-reflection-applied:
  date: 2026-04-29
  reading-protocol: 4-pass (essence / functional / detail / reverse)
  identified-gaps: 17  # B1-B17, 본 final 외부 식별
  blocker: 8           # B1, B2, B3, B4, B5, B6, B7, B8
  critical: 7          # B9, B10, B11, B12, B13, B14, B15
  major: 2             # B16, B17
  teammate-deep-dive: 3  # B1, B6, B7 (agentId a1d7c36bd9de92461)
  user-decision-variables-added: 12  # V-1~V-4, V-Iso-1~4, V-UX-1~4
  body-sections-added: ["§6.7", "§6.8", "§6.9"]
  existing-sections-untouched: true   # §0.6 / §0.7 / §0.8 / §5.3 표는 미수정, cross-ref만 추가
trim-reflection-applied:
  date: 2026-04-29
  reading-protocol: 4-pass-reverse (essence / functional / detail / reverse — what is unnecessary)
  identified-redundancies: 8  # R1-R8, 본인 자인 완전 중복
  body-sections-trimmed: ["§4.5-r02-line", "§7.1", "§7.2", "§7.4", "§7.5", "§7.6", "§7.7", "§7.8"]
  preserved-as-cross-ref-stub: true  # 1줄 인덱스로 축소, 번호·제목 보존, cross-ref·LOCAL 통계 박제
  body-sections-held-on-reservation: 13  # M1-M10 (메타-process / 외부 SOT 의존), P1-P3 (parking verbatim) — 사용자 V-Trim-1·2·3 결정 대기
  information-loss: 0  # 모든 박제 위치 (§0.1·§0.4·§0.5·§0.6·§3.12·§3.15·§4.1·§4.2·§4.6·§5.1·§6.6) 인덱스로 cross-ref 보존
  local-anchor-impact: 0  # LOCAL-OK ~218 / LOCAL-PARTIAL ~78 / LOCAL-BLOCKED ~36 / LOCAL-ANCHOR-EXEMPT 2 모두 보존 (§3.15 박제)
adversarial-reflection-applied:
  date: 2026-04-29
  agents: [A-operational-failure, B-simplicity-purist, C-six-month-maintainer]
  defense-failed-confirmed: 9  # BLOCKER 4 + Critical 5
  blocker: 4         # A-5 자원 고갈 resume, A-8 자식 부팅 복구, C-5/B5 W1-W8 검증, C-9 우선순위 통합
  critical: 5        # A-4/B16 오프라인, B-7 minimal viable, C-1 통합 status, C-8 manifest count, partial-defense-cluster
  partial-defense: 12  # 미수정 (다음 turn 또는 사용자 결정 위임)
  major-deferred: 2   # C-2 CF-ID renaming, C-4 박제 마커 표준화
  improvements-applied: 5  # 개선안 1(§3.16)·2(§5.4 Phase 0)·3(§0.9)·4(§0.10)·9(§6.9.5)
  improvements-deferred: 5  # 개선안 5(C-8 검증 필요)·6·7·8·10
  body-sections-added: ["§0.9", "§0.10", "§3.16", "§5.4-Phase-0", "§6.9.5"]
  existing-sections-untouched: true  # 방어 가능·부분 방어·Major 항목은 미수정
  local-anchor-impact: 0  # 모든 신규 옵션 LOCAL 태그 명시, anchor② 위반 옵션 식별 목적만
parent-project: AgenticWorkflow-main
domain: vaccine-bio-qa-consulting (R&D QA / Pilot / GMP QA / RA CMC)
authoritative-sot: prd-research/_meta/manifest.yaml
local-execution-conflict-aggregate: true
local-execution-tag-counts-aggregate:
  ok: ~218
  partial: ~78
  blocked: ~36
  anchor-exempt: 2  # OpenAI Codex CLI / gemini-cli (사용자 4차 anchor)
---

# PRD Research — Final Synthesis Input

> **본 문서의 위치**
> - PRD.md가 **아니다**. PRD.md를 쓰기 위한 **누적 조사 결과의 통합 입력 자료**다.
> - 본 문서가 결론을 단정하면 절대 기준 ③ 위반이다. 따라서 모든 항목은 "선택지 + 근거 + LOCAL 태그 + (필요 시) 미해결 질문" 형태로 박제된다.
> - 모든 인용은 `[r{N}-T{m}]` (라운드·teammate) 또는 `[r{N}-CC-{file}]` (라운드·cross-cutting) 출처 태그 의무. 원본 raw 파일 경로는 `_meta/manifest.yaml`을 SOT로 한다.

---

# §0. 메타 (Meta)

## §0.1 통합 범위

| 차원 | 값 | 비고 |
|---|---|---|
| 통합 라운드 | r01·r02·r03·r04 | 4 라운드 누적 |
| 원본 파일 수 | **92** | `find prd-research -type f` 기준 93 중 `synthesis/.gitkeep` 1개 제외 |
| Raw teammate 보고 | 25 (r01:4 + r02:5 + r03:8 + r04:8) | 1차 통합 소스는 distilled, raw는 발췌 인용 |
| Distilled 요약 | 25 (1:1 source-raw 매핑) | 본 문서의 1차 통합 소스 |
| Cross-cutting 분석 | 18 | self-validation·parking-lot·inter-teammate-questions·conflicts-with-prior·framework-deviation·subscription-cli-compliance-matrix |
| Context 파일 | 16 (라운드별 4개) | original-prompt·assumption-axis·teammate-config·open-questions-for-user |
| _meta | 3 (manifest.yaml·assumption-axes-log.md·naming-convention.md) | append-only 누적 SOT |
| Round-level README | 5 (root + 4 round) | 인덱스 |
| 명시적 미반영 | 1 (`synthesis/.gitkeep`) | non-content placeholder, 의도적 제외 |

## §0.1.1 Verbatim 인용 깊이 분포 박제 (2026-04-29 마지막 성찰 — P1-2 / M-3 해소)

> **본 §0.1.1의 위치**: 마지막 성찰 M-3(카운트 분포 부재) 해소. §0.1 통합 범위 표는 *합산 카운트*만 박제 — 92 source / 80 변수 / 64 신규 / 33 미해결의 *깊이 분포* 미박제. 본 §0.1.1은 *측정 차원 인벤토리*만 박제 — 실측은 round-05+ 트리거(§0.8 G-S2 정합).
>
> **단정 회피 self-disclose**: 본 §0.1.1은 *측정 미실행 인벤토리*. 합산 카운트는 source-traceable이나 *깊이 분포*는 본 turn 범위 외(ABSOLUTE ANCHOR ③ "보고서/수정만"). 실측 카운트는 사용자 결정 후 별도 turn.

### §0.1.1.1 측정 차원 (round-05+ 트리거 대기)

| 차원 | 측정 대상 | 측정 방법 (제안) | LOCAL |
|---|---|---|---|
| D-1 | source verbatim 인용 횟수 분포 | 92 source 각각이 final 본문에 verbatim 박제된 횟수 (5회+/3-4회/1-2회/0회 4 bin) | LOCAL-OK |
| D-2 | source 본문 인용 byte 분포 | 92 source 각각이 final에서 차지하는 byte 비율 (파레토 박제) | LOCAL-OK |
| D-3 | layer별 final 침투도 | cross-cutting 18건 vs raw 25건 vs distilled 25건 vs context 16건 — 어느 layer가 final에 깊이 인용되었는가 | LOCAL-OK |
| D-4 | "이름만 호출" vs "verbatim 박제" 분류 | source 호출(파일명 mention)과 verbatim 인용을 분리 카운트 | LOCAL-OK |

### §0.1.1.2 측정 미실행 사유 박제

- 실측 grep·byte 합산 작업은 본 마지막 성찰 turn 범위 외 (ABSOLUTE ANCHOR ③ 정합).
- §0.8 G-S2(STRUCTURAL-ADD vs NEW-CONCLUSION 경계 검증)와 결합 — round-05+ 트리거 또는 사용자 별도 지시 시 실행.
- 실측 후 §0.1.1.1 표를 *실측 결과*로 갱신 + §0.1 통합 범위 표에 깊이 컬럼 추가 가능.

**LOCAL 태그**: 본 §0.1.1은 *측정 인벤토리* — LOCAL 영향 0. 모든 측정이 로컬 grep·wc로 가능.

## §0.1.2 Synthesizer 합성 침투도 박제 (2026-04-29 마지막 성찰 — P0-1 / M-2 해소)

> **본 §0.1.2의 위치**: 마지막 성찰 M-2(synthesizer 합성 침투도 미측정) 해소. self-disclose 박스 8건(§5.1·§5.2·§5.3·§5.4·§6.5·§6.7.3·§7.13.1·§8)은 *합성 사실*만 박제, *각 박스 내부의 합성 깊이 비율*은 미측정. 본 §0.1.2는 8 박스 각각의 합성 vs source-traceable 분포 박제.
>
> **단정 회피 self-disclose**: 본 §0.1.2는 *침투도 추정* — final-research.md 자기 텍스트 분석 결과. 실측 byte/word 분포는 round-05+ 트리거 후 갱신. 8 박스 각각에 본 §0.1.2 cross-ref 1줄 추가하여 박스↔§0.1.2 양방향 추적성 보장.

### §0.1.2.1 8 self-disclose 박스의 합성 vs source 분포 매트릭스

| 박스 § | 박스 위치 | 합성 사실 (verbatim 자인) | source-traceable 비율 (추정) | synthesizer 자체 합성 비율 (추정) | 사용자 PRD 작성 시 영향 |
|---|---|---|---|---|---|
| **§5.1** | 합의 8건 통합 | "synthesizer 재구성 — 단일 source에 8 합의 set 부재" | 8 합의 항목 자체 ~100% (개별 항목은 source verbatim) | set 분류·압축 ~100% (8건 도출 자체) | 합의 set은 source 충실, *8 분할*은 임의 |
| **§5.2** | 16-섹션 PRD 골격 | "synthesizer 자체 prescription — 92 source 어디에도 §0~§16 분할 부재" | 각 행 후보 내용 ~100% source-traceable | 16-섹션 분할 구조 ~100% synthesizer | 골격 채택은 사용자 결정(§0.7-④) |
| **§5.3** | P0 4건 | "Q-λ를 P0로 격상 — synthesizer 재분류 (r02·r04 source는 P0 3건)" | Q-α/ω-A/ω-J P0 명시 (r04 source) ~100% | Q-λ P0 격상 ~100% synthesizer | Q-λ 격상은 §0.7-③ 사용자 결정 |
| **§5.4** | Phase 0 신설 | "r02-T2 'Branch 2.1 Minimal' 박제를 §5.4 평행 옵션으로 prepend" | Phase 0 5 컴포넌트 ~80% source-traceable | 5 컴포넌트 set + ★ 절대 목표 매핑 ~20% synthesizer | Phase 0 옵션은 *권장*이 아닌 *동등 옵션* |
| **§6.5** | 라운드 후보 우선순위 | "행별 P0/P1/P2/P3 우선순위 할당은 synthesizer 합성" | 라운드 후보 항목 ~100% source-traceable | P0/P1/P2/P3 매핑 ~100% synthesizer | 우선순위 재검토 권장 |
| **§6.7.3** | BLOCKER/Critical/Major 판정 | "본 판정은 *성찰의 결과*이며 *최종 우선순위 단정*이 아니다" | B1-B17 식별 사실(4단 역방향) ~100% | BLOCKER/Critical/Major 분류 ~100% 성찰 | V-Reflect-1 사용자 결정 |
| **§7.13.1** | r02 README 12건 verbatim | "5 teammate 모두 BLOCKED 후보 강제 배제 — 본 라운드 raw에는 식별 목적 명시" | 12건 verbatim ~100% source | synthesizer 합성 ~0% (단순 verbatim 박제) | *합성 부재* — 가장 충실 |
| **§8** | 출처 태그 의무 prescription | "출처 태그 의무 부과는 synthesizer prescription" | 추적성 보존 정신 source-traceable | 형식 강제 ~100% synthesizer | 사용자 임의 변경 가능 |

### §0.1.2.2 합성 침투도 종합 박제

- **분류**: §5.2 / §6.5 / §6.7.3 / §8 4건은 *분류·구조*가 ~100% synthesizer (구조적 합성). §5.1 / §5.3 / §5.4는 *부분 합성* (set 재구성 또는 격상 재분류). §7.13.1은 *합성 부재* (verbatim only).
- **PRD 작성자 영향**: §5.2(PRD 골격) + §6.5(라운드 우선순위) 2건이 *PRD 진입 직접 영향* — synthesizer 합성 비중 가장 높음. 사용자 결정 시 우선 검토 권장.
- **실측 미실행 사유**: byte/word 분포 실측은 본 turn 범위 외 (ABSOLUTE ANCHOR ③ "보고서/수정만"). 실측 후 본 표 *추정* 컬럼을 *실측*으로 갱신 가능.

### §0.1.2.3 LOCAL 태그 보존 검증

본 §0.1.2는 *추정 박제* — LOCAL 영향 0. 모든 측정이 로컬 grep·wc로 가능. 절대 기준 ② 충족.

## §0.2 절대 기준 적용 선언

### 절대 기준 ① — 품질 절대우선
- **본 통합 정책**: 분량·속도·토큰 비용 무시. 무손실(no arbitrary summarization)·추적 가능(source tag)·재현 가능(verbatim quote 가능)·일관성(naming 통일)·상충 보존(해결된 척 금지) 동시 충족.
- **운영 결과**: distilled 25 모두 1차 통합 소스로 채택. raw 25는 결정 표·수치·코드 idiom·BLOCKED 매트릭스에 한해 발췌 인용. cross-cutting 18은 본문 그대로 박제 또는 직접 인용.

### 절대 기준 ② — 로컬 실행 불변
- **anchor 진화도** (출처 `_meta/assumption-axes-log.md` + 라운드별 original-prompt verbatim):
  - r01 anchor ②: "로컬 컴퓨터에서만 작동. SaaS·클라우드·원격 실행 어떤 형태로도 불허"
  - r02 anchor ② (강도 상승): **"데이터 외부 전송 ZERO"**. r01 Q-β를 사실상 닫음
  - r03 anchor ② (유지): r02와 동일 강도. LOCAL-OK / LOCAL-PARTIAL / LOCAL-BLOCKED 3-tier 태깅 의무
  - r04 anchor ② + **신규 anchor (도메인 고정 제약)**: "OpenAI·Gemini는 반드시 구독 CLI OAuth 경로만. API 키 절대 BLOCKED. 흔드는 선택지는 즉시 BLOCKED 태그 후 보고"
- **본 통합의 LOCAL-* 태그 정책**: 매 항목에 4-tier 명시.
  - `LOCAL-OK`: 데이터 외부 전송 ZERO 충족
  - `LOCAL-PARTIAL`: 일부 외부 호출 (메타데이터·robots-allowed 공개 자료 등)
  - `LOCAL-BLOCKED`: anchor ② 위반 (식별 목적, 권고 아님)
  - `LOCAL-ANCHOR-EXEMPT`: r04 사용자 신규 anchor가 명시 허용한 경로 (Codex CLI Sign in with ChatGPT / gemini-cli Login with Google) — 정책 위반 아님, 사용자 결정 박제. **⚠️ 감사 §B-P0-01 self-disclose 강화**: 본 4번째 tier는 r04 source 어디에도 verbatim 부재 (92 source Grep 0건 — r04 source는 `LOCAL-OK` + 별도 컴플라이언스 필드 `cli-subscription-compliance: ok-primary` 사용). 본 통합이 사용자 anchor 박제 목적으로 *자체 도입*한 분류 layer. **사용자 결정 대기 — §0.7-① 옵션 (a)/(b)/(c) 참조**. 결정 전까지는 self-disclose 강화 형태로 유지.
- **집계** (manifest.yaml `local-execution-tag-counts` 합산):
  - r01: 4 raw 모두 `local-execution-conflict: true` (Branch A 권고 일부 포함)
  - r02: ok 64 / partial 32 / blocked 15 (5 raw 합산, T4가 blocked 10 단독)
  - r03: ok 56 / partial 16 / blocked 9 (T8 갭 식별이라 카운트 부적용)
  - r04: ok 90 / partial 29 / blocked 21 + ANCHOR-EXEMPT 2 (T3 Codex CLI / T4 gemini-cli)
  - **누적 합계**: ok ~218 / partial ~78 / blocked ~36 / anchor-exempt 2

### 절대 기준 ③ — 승인 후 산출
- **본 턴의 단일 산출물**: `final-research.md` (현재 파일).
- **금지 사항**: PRD.md 본문 작성 금지. 결론·권고 단정 금지. 미해결 질문은 미해결 그대로 박제.
- **본 문서의 형식 강제**: 모든 결정 후보는 "선택지 N개 + 각 근거 + LOCAL 태그 + (가능 시) 미해결 사용자 결정 변수 매핑" 형식.

## §0.3 작성 시점·환경

| 항목 | 값 |
|---|---|
| 작성 시점 | 2026-04-28 (asia/seoul) |
| 작성자 | Claude Opus 4.7 (1M context) |
| 작성 환경 | macOS Darwin 25.2.0, working directory `/Users/alani/Desktop/ai_main/AgenticWorkflow-main` |
| 사용자 이메일 | alaniris85@gmail.com |
| 누적 라운드 시간 | r01 (2026-04-26) → r02 (2026-04-27) → r03 (2026-04-27) → r04 (2026-04-28 reset 후 재실행 포함) |

## §0.4 누적 가정 축 진화도 (출처 `_meta/assumption-axes-log.md`)

| 라운드 | 채택 가정 축 | 진입 전제 (이전 라운드 상속) | 다음 라운드에 미친 영향 |
|---|---|---|---|
| r01 | API-LLM 의존 (Branch A) **vs** 완전 오프라인 로컬 (Branch B) — 단일 축 | 없음 (사전 조사) | Branch B 가정이 r02로 상속 |
| r02 | **로컬 실행 가정 하 5축 동시 sub-Branch 분기** — Platform / Configuration / Orchestration / Integration / Theory Foundation. 각 축 X.1+X.2 (10 sub-Branch) | r01 Branch B + 새 anchor② "데이터 외부 전송 ZERO" | r02 5축 결정이 r03으로 상속. Q-β 닫힘 |
| r03 | **8 영역 코딩·구현 패턴** (framework 5×2 변형 — 결합 4 + 도메인 임계 NEW 3 + 역방향 NEW 1) | r01 Branch B + r02 anchor② + r02 5축 결정 | r03 8영역 패턴이 r04로 상속 |
| r04 | **8축 외부 연동** (framework 5×2 변형 — 결합 4 + 도메인 임계 NEW 3 + 역방향 1) + **사용자 신규 anchor (subscription-cli-only-for-openai-gemini)** | r01·r02·r03 누적 + 4차 신규 anchor | round-05+ 트리거 후보 (PHASE 2 토론 / PHASE 3 시나리오 / 사용자 입력 / framework 원본 재실행 / 누적 종합) |

**버려진 축** (`_meta/assumption-axes-log.md` 박제):
- r01 버린 축: "단일 사용자 vs 팀 공유" (1인 자기 한정), "단일 vs 멀티 프로젝트" (멀티는 채택 축 하위 변수), "최소 vs 최대 자동화" (Annex 22 외부 강제)
- r02·r03·r04 버린 축: framework PHASE 2 (4 가치관 토론), PHASE 3 (3 시나리오), PHASE 4 (통합) — 모두 round-05+ 후보로 이월

## §0.5 사용자 anchor 누적 (verbatim 인용 — `_meta/assumption-axes-log.md` + 라운드별 original-prompt)

### r01 anchor ②
> "로컬 실행 불변 — 이 시스템은 사용자의 로컬 컴퓨터에서만 작동한다. SaaS·클라우드 호스팅·원격 실행 전제는 어떤 형태로도 허용되지 않는다. 조사·조언·구조 제안 중 이 전제가 흔들리는 선택지가 나오면 즉시 중단하고 먼저 보고하라."

### r02 anchor ② (강도 상승)
> "기술·이론 선택지 중 로컬 실행 전제를 흔드는 것(필수 클라우드 의존, SaaS 전용 SDK, 원격 실행 전제 모델·서비스 등)이 나타나면 즉시 표시하고 보고하라. 로컬 실행 가능 여부를 모든 선택지에 명시적으로 태깅한다."

### r03 anchor ② (유지 + LOCAL-* 4-tier 태깅 의무화)
> "코딩·구현 선택지 중 로컬 실행 전제를 흔드는 것… 모든 선택지에 [LOCAL-OK / LOCAL-PARTIAL / LOCAL-BLOCKED] 태그를 명시한다."

### r04 anchor ② + 신규 anchor (verbatim — `round-04/cross-cutting/subscription-cli-compliance-matrix.md` 박제)
> "사용자는 이미 OpenAI·Gemini '구독 계정'을 보유하고 있다. 따라서 OpenAI·Gemini를 사용해야 할 경우 절대 API 연결방식을 쓰지 않는다. 반드시 'Claude Code CLI가 사용자의 OpenAI·Gemini 구독 계정을 CLI 안에서 연결·호출'하는 방식으로 기술·코드가 설계되어야 한다. 이 제약을 흔드는 선택지가 나타나면 즉시 BLOCKED 태그 후 보고하라."

### r04 anchor — "사용자는 코드를 전혀 모른다" (verbatim, r04 original-prompt §4)
> "사용자는 코드를 전혀 모른다. 선택지는 '무엇·왜·포기할 것'을 함께 제시."

## §0.6 미해결 정의 (모든 라운드 미해소 또는 부분 해소)

| Q-코드 | 질문 | 상태 | 영향 PRD 섹션 |
|---|---|---|---|
| Q-α | 도메인 명확화 (의료기기/제약/식품/화학/백신/바이오) | r01 식별, r02·r03·r04 부분 해소 ("QA 참모" 명시 but 도메인 미상) | §DOMAIN COVERAGE 전체 |
| Q-β | "로컬 실행"의 정의 | r02 새 anchor②로 사실상 닫힘 ("데이터 외부 전송 ZERO") | (해소) |
| Q-γ | 사용자 컴퓨팅 자원 (M-series RAM·디스크) | r01·r02·r03·r04 모두 미해소. r04 가정: macOS 26.2 Apple Silicon | §LOCAL 일부, §Performance Budget |
| Q-δ | EU GMP Annex 22 시점·범위 | r01·r02·r03·r04 미해소 | §AUDIT |
| Q-ε | CSV (Computer System Validation) 방향 | 미해소 | §EVIDENCE_CHAIN DDL 형태 |
| Q-ζ | 페르소나 명확화 (P1/P2/P3/P4) | r01에서만 분석, r02·r03·r04 미수행 | 모든 시나리오 |
| Q-η~Q-ρ | r02 신규 11건 (도메인·플랫폼·검증 임계·라이선스·기록물) | 미해소 | §AUDIT, §SEC, §VERIFICATION 등 |
| Q-λ | anchor② 의미 재확인 — "데이터·코퍼스만 로컬" vs "추론까지 100% 로컬" (Claude Code Max 자체가 클라우드 추론) | **🚨 Critical** 미해소 | §1 헌법 — 전면 재설계 vs 현 설계 결정 |
| Q-σ | Anthropic API egress of confidential question text 승인 여부 | 미해소 | v1 vs v2 아키텍처 결정 |
| Q-τ | 회고적 질의 (as-of date) 필요 여부 | 미해소 | RAG schema lifecycle 결정 |
| Q-υ | 인바운드 채널 (Telegram/Slack/email) 양방향 | 미해소 | UX 범위 |
| Q-φ | 토큰·USD 예산 cap | 미해소 | verifier 루프 깊이 |
| Q-χ | 답변 정식 기록물화 의무 (PDF + hash + timestamp) | 미해소 | §EXPORT |
| Q-ψ | 다국어 인용 verbatim 정책 | 미해소 | 인용 검증 알고리즘 |
| Q-ω-A | License 확약 (Bash 호출 ToS) | **🚨 P0** 미해소 | §AUTH 합법성 게이트 |
| Q-ω-B | Multi-account corp ChatGPT/Google IT 정책 | 미해소 | §AUTH |
| Q-ω-C | PII default-on scrubber | 미해소 | §SEC + §AUDIT |
| Q-ω-D | Audit retention 기간 (365일 vs 7년) | 미해소 (CF4-07 직접 영향) | §AUDIT |
| Q-ω-E | 내부 SOP 위치 (Notion/Confluence/SharePoint/PDF) | 미해소 | §MCP 인벤토리 |
| Q-ω-F | 약전 라이선스 좌석 (USP/Ph.Eur/JP) | 미해소 | §CITE 약전 인용 가능 여부 |
| Q-ω-G | 한국어 우선순위 (DeepL 즉시 vs 영문 대기) | 미해소 | §I18N |
| Q-ω-H | 인용 provenance (local PDF+page+bbox vs URL) | 미해소 (Adv §3-H 신규) | §CITE 아키텍처 |
| Q-ω-I | 출력 매트릭스 (md/DOCX/PDF-A-3) | 미해소 | §EXPORT pandoc 템플릿 |
| Q-ω-J | 구독 lapse 정책 (fail-fast vs Claude-only 자동 폴백) | **🚨 P0** 미해소 | §FALLBACK 동작 |
| Q-ω-K | Apple Family Sharing 좌석 (개인 vs business) | 미해소 | §AUTH 합법성 |

**누적 합계**: r01 5 + r02 11 + r03 7 (Q-σ~ψ + Q-λ) + r04 9 (Q-ω-A/C/D/E/F/G/I/J/K, B/H 결번) = **32건 미해결** + Q-α/β 통합 시 33건. **PRD 진입 전 닫혀야 할 P0**: Q-α (도메인) / Q-λ (anchor 의미) / Q-ω-A (License 확약) / Q-ω-J (구독 lapse). 4건 P0 + Critical Q-σ.

> ⚠️ **2026-04-29 성찰 보강 박제**: 본 §0.6 33건은 *조사 라운드 내부에서 자기 식별*된 미해결 변수의 인벤토리다. 본 인벤토리 *바깥*에서 4단 역방향 읽기로 추가 식별된 17건 누락(B1-B17, BLOCKER 8 + Critical 7 + Major 2)과 12건 사용자 결정 변수(V-1~V-4 / V-Iso-1~4 / V-UX-1~4)는 §6.7·§6.8·§6.9에 별도 박제. 사용자 결정 시 §0.6 + §6.9를 함께 참조. **§0.6 본 표·§0.6.1~§0.6.3 verbatim 박제·§0.7 결정 대기 블럭은 본 보강에서 미수정.**

> ⚠️ **감사 보강 박제 (audit-report.md §B-P0-02·§B-P0-03·§B-P1-08)**: 위 §0.6 표는 *압축 1줄 요약*이다. r01 시점 Q-α의 원본 의미, r02 11개 변수, r04 9개 변수의 옵션 매트릭스는 이하 §0.6.1~§0.6.3에 verbatim 박제. 사용자 결정 시 본 박제를 반드시 참조.

## §0.6.1 r01 Q-α 원본 verbatim — "비즈니스 모델 질문" (감사 §B-P0-02 복원)

**감사 발견 (audit-report.md §B-P0-02)**: 현 §0.6 line 122의 `Q-α | 도메인 명확화`는 r01 원본 Q-α를 *변형*한 것. r01 원본은 "비즈니스 모델"을 묻는 질문이며 "도메인 분류"는 r02 신규 Q-η에 해당. 시간순 추적성 보존을 위해 원본 verbatim 박제.

**r01 source verbatim** (`round-01-prd-direction/00-context/open-questions-for-user.md` lines 21-37):

> **Q-α — 제1 핵심 목적 (PRD 가장 큰 결정 변수)**
>
> **질문**: 사용자가 본 시스템을 만드는 가장 중요한 목적은 무엇인가?
>
> **선택지**:
> - (a) **본인 컨설팅 업무 자동화 도구** — 1인 컨설턴트가 자기 업무 효율화. 외부 비공개.
> - (b) **클라이언트 납품용 advisory product** — 컨설팅 회사가 클라이언트에게 라이선스·서비스 제공.
> - (c) **인하우스 QA 부서 도구** — 바이오텍 회사가 사내에서 운용.
> - (d) **하이브리드** — 본인용으로 만들되 향후 (b) 또는 (c)로 확장 가능 설계.
>
> **영향**: PRD §3 (페르소나 우선순위) / §5 (기능 깊이) / §7 (범위 외 — 멀티유저·SSO 포함 여부) / §8 (성공 지표 — ROI 정의)
>
> **현재 상태**: 사용자 입력 placeholder로 **공란**. 본 라운드는 **(a) 본인용**으로 잠정 가정.

**박제 사실** (시간순 트레이스):
- r01 시점: 사용자 [★ 제1 핵심 목적] = **공란 (placeholder)**. r01은 (a) 본인용으로 잠정 가정 진행.
- r02 시점: 사용자 anchor에 "QA 참모 시스템 — 정확한 인용·페이지캡쳐·하이퍼링크가 붙은 규제 해석·업계 트렌드·방향성 답변" verbatim 도입. (a) "본인 컨설팅 자동화" 방향과 정합하나 verbatim "본인용" 명시는 부재.
- 결과: r01 Q-α의 **(a)/(b)/(c)/(d) 선택은 여전히 사용자 직접 결정 필요** — r02 anchor 도입으로도 닫히지 않음. §0.7 결정 대기 블럭 ②에 박제.

**§0.6 표의 현 "도메인 명확화" 의미는 r02 신규 Q-η에 해당** (다음 §0.6.2 박제 참조).

## §0.6.2 r02 신규 변수 11건 (Q-η ~ Q-ρ) verbatim 박제 (감사 §B-P0-03)

**감사 발견 (audit-report.md §B-P0-03)**: §0.6 line 128 "Q-η~Q-ρ | r02 신규 11건 ... 미해소"는 1줄 압축. 11개 각 변수의 verbatim 질문·영향이 본문에 분리 박제되지 않음. 사용자 결정 시 옵션 모름. 이하 verbatim 복원.

**출처**: [r02-CC-open-questions-for-user.md] lines 50-98.

### Q-η — 도메인 명확화 (역방향 점검 #1)
- **질문 (verbatim)**: "사용자 주력 도메인은 의료기기 / 제약(생물학적 제제 포함) / 식품 / 화학 / 화장품 / 다중 도메인 중 무엇인가?"
- **영향 (verbatim)**: "코퍼스 구축 우선순위, 인용 형식(K-GMP/ISO 13485/MDR vs ICH Q-series vs HACCP), 권위 출처 화이트리스트 구성, Skill 분기."
- **닫힐 때까지의 가정 (verbatim)**: "다중 가능, 의료기기·제약 양쪽 추정"으로 진행.
- **LOCAL 태그**: 도메인 분류 자체는 LOCAL 무관 (단 분기에 따라 권위 출처 화이트리스트 LOCAL 영향 가능).

### Q-θ — 사용자 직무 단계
- **질문 (verbatim)**: "QA 검사관(현장) / QA 감사(회사 전체) / Regulatory Affairs(규제 신청) / 다중 역할 중?"
- **영향 (verbatim)**: "답변 형식·깊이, 인용 강제 강도, 검증 게이트 임계값."

### Q-ι — 상사·유관부서 질문 패턴 분포
- **질문 (verbatim)**: "가장 자주 들어오는 질문 유형의 분포. (a) 특정 조항 해석 (b) 변경 영향 분석 (c) 타사 동향 (d) 신규 규제 방향성 — 각 비율 추정."
- **영향 (verbatim)**: "워크플로우 우선순위, 질문 분류기(Adaptive RAG) 분기 설계."
- **★ 사용자 #1 목적 직결**: "상사·유관부서 질문" anchor와 직접 매핑.

### Q-κ — 답변 사용처 분포
- **질문 (verbatim)**: "본인 학습 / 상사 보고 / 유관부서 회신 / 규제기관 제출 초안 — 각 비율."
- **영향 (verbatim)**: "검증 강도(L0~L2 게이트), 인용 형식 표준, 한국어 강제 여부."

### Q-λ — Claude API 데이터 송출 컴플라이언스 🚨
- **질문 (verbatim)**: "anchor ② '데이터 외부 전송 ZERO'가 (a) Claude API 호출 자체를 금지하는가, (b) Claude Code Max 사용 시 사용자가 동의·승인한 채널로 보고 허용하는가?"
- **영향 (verbatim)**: "Branch B 완전 로컬(Ollama+로컬LLM) 강제 vs Hybrid(Claude Code + 로컬 보조) 결정 — 시스템 정체성 자체."
- **🚨 가장 중요한 미해소 변수 (verbatim)**: "닫히지 않으면 모든 후속 결정 흔들림."

### Q-μ — Wayback Machine·archive.org 활용 정책
- **질문 (verbatim)**: "영구 인용 안정성을 위해 archive.org Wayback URL 보조 사용 (이미 공개 자료에 한정) 허용 여부."
- **영향 (verbatim)**: "하이퍼링크 무결성 전략. 비허용 시 monolith·SingleFile로 로컬 영구 보존만."
- **LOCAL 태그**: Wayback `LOCAL-PARTIAL` (공개 robots-allowed 자료 한정).

### Q-ν — 인용 검증 임계값
- **질문 (verbatim)**: "답변 거부(abstain) 트리거 임계값. (a) 인용 매칭율 95%↓ / (b) 90%↓ / (c) 다른 기준?"
- **영향 (verbatim)**: "검증 게이트 L1·L1.5 동작."

### Q-ξ — 재시도 정책
- **질문 (verbatim)**: "AgenticWorkflow RB1-RB3 (ULW 활성 3회 / 일반 2회) 그대로 채택 vs QA 참모용 재정의?"
- **영향 (verbatim)**: "워크플로우 안정성 vs 응답 시간 트레이드오프."

### Q-ο — EXAONE 라이선스 검토
- **질문 (verbatim)**: "1인 개인 QA 참모 사용이 LG AI EXAONE 비상용 라이선스에 부합하는가? 법적 검토 후 채택 여부."
- **영향 (verbatim)**: "보조 로컬 LLM 선택 (EXAONE vs Qwen2.5 vs Solar-mini)."
- **보수안 (verbatim)**: "Qwen2.5/Solar로 대체 (라이선스 명확)."
- **LOCAL 태그**: EXAONE / Qwen2.5 / Solar-mini 모두 `LOCAL-OK` (로컬 가중치 다운로드 후 추론).

### Q-π — Playwright MCP 사용 정책
- **질문 (verbatim)**: "Playwright MCP는 페이지 콘텐츠를 모두 Anthropic API로 송신 (Simon Willison TIL 보고). MFDS 사이트 캡처에 사용 허용 vs macOS `screencapture` 완전 로컬만 사용?"
- **영향 (verbatim)**: "페이지 캡처 도구 선택. anchor ②와 Q-λ의 결합으로 결정."
- **LOCAL 태그**: Playwright MCP `LOCAL-PARTIAL` (송신 사실), `screencapture` `LOCAL-OK`.

### Q-ρ — 자식 시스템 DNA 유전 검증
- **질문 (verbatim)**: "AgenticWorkflow 부모 게놈 8요소(헌법·SOT·CCP·검증·안전·기억·비판·투명)가 자식 QA 참모 시스템에 **내장**되었는지의 W1-W8 결정적 검증 스크립트를 어느 라운드에서 설계할 것인가?"
- **영향 (verbatim)**: "`soul.md §0` 정합 검증 — 본 조사는 이론 토대만."

## §0.6.3 r04 신규 Q-ω-A~K 옵션 매트릭스 verbatim (감사 §B-P1-08)

**감사 발견 (audit-report.md §B-P1-08)**: §0.6 표 line 136-146은 옵션 매트릭스 압축. 사용자 결정 시 옵션 모름. r04 source verbatim 옵션 박제.

**출처**: [r04-CC-open-questions-for-user.md] lines 16-86.

### Q-ω-A · License 확약 🚨 P0
- **질문 (verbatim)**: "Claude Code가 **OpenAI Codex CLI / Gemini CLI를 Bash 서브프로세스로 호출하는 행위**가 사용자의 ChatGPT Plus/Pro·Google AI Pro/Ultra 구독 약관과 일관된다고 사용자가 인정하는가?"
- **근거 (T3, T4, T8 verbatim)**: "OpenAI ToS §'automatically or programmatically extracting Output'은 *cookie-session reverse-engineering* 대상. **공식 Codex CLI는 sanctioned client**. Google ToS는 *third-party software accessing OAuth token* 명시 금지. 공식 `gemini` 바이너리 서브프로세스 호출은 그 항에 해당 안함. 그러나 양 사 어느 쪽도 'Claude (다른 LLM)이 자사 CLI를 호출'을 명시 허용한 문서 없음."
- **결정 형식 (verbatim)**: "License 확약 문서를 PRD에 첨부할지(`LICENSE_ATTESTATION.md`), 또는 사용자가 수동으로 매 세션 확인할지."

### Q-ω-C · PII 처리 (default-on PII scrubber?)
- **질문 (verbatim)**: "adverse-event 환자 식별자, 임상 narrative, FAERS 데이터가 시스템에 진입할 가능성이 있는가? 있다면 PII 스크러버 default-on?"
- **근거 (T8 verbatim)**: "GDPR Art. 9 (special category), HIPAA Safe Harbor 18 식별자. PII 누출 시 audit 책임은 사용자."
- **옵션 (verbatim, 3 옵션)**:
  - ω-C-1: PII 입력 가능성 ZERO → 스크러버 off, 단순 워크플로우
  - ω-C-2: PII 입력 가능 → 스크러버 default-on (Apple Intelligence on-device LLM 또는 Presidio 로컬)
  - ω-C-3: PII 입력 가능 + 추가 격리 (별도 sandbox 디렉터리, 별도 SOT)
- **LOCAL 태그**: ω-C-2 Apple Intelligence on-device `LOCAL-OK`. Presidio 로컬 `LOCAL-OK`.

### Q-ω-D · Audit retention 기간
- **질문 (verbatim)**: "audit log·evidence chain·archive 보존 기간은?"
- **근거 (T8, T6 verbatim)**: "FDA biologics 통상 batch record + 1년 또는 product life + 1년. 21 CFR Part 11 §11.10(e) 'as long as the predicate rule requires'."
- **옵션 (verbatim, 4 옵션)**:
  - ω-D-1: 1년
  - ω-D-2: 5년
  - ω-D-3: 7년 (FDA biologics typical)
  - ω-D-4: 무기한 (디스크 한도까지)

### Q-ω-E · 내부 SOP 위치
- **질문 (verbatim)**: "회사·클라이언트 내부 SOP는 어디에 있는가? Notion / Confluence / SharePoint / 로컬 PDF 폴더 / Google Workspace?"
- **근거 (T8, T1 verbatim)**: "위치에 따라 MCP·auth 설계 분기. SharePoint는 corp VPN+ADFS 없으면 LOCAL-BLOCKED."
- **옵션 매트릭스 (verbatim, 5 옵션)**:
  - ω-E-1: 로컬 PDF 폴더만 (`LOCAL-OK`)
  - ω-E-2: Notion (이미 MCP 있음) (`LOCAL-PARTIAL`)
  - ω-E-3: Confluence (커스텀 MCP 필요) (`LOCAL-PARTIAL`)
  - ω-E-4: SharePoint (LOCAL-BLOCKED 가능성) (`LOCAL-BLOCKED`)
  - ω-E-5: 혼합

### Q-ω-F · 약전 (Pharmacopoeia) 라이선스
- **질문 (verbatim)**: "조직이 USP-NF Online / Ph.Eur EDQM / JP English 좌석 라이선스를 보유하는가?"
- **근거 (T5 verbatim)**: "양 약전 모두 paywalled (Ph.Eur는 2025-06부터 online-only 구독). 라이선스 없이 전문 인용 = 저작권 위반."
- **옵션 (verbatim, 4 옵션)**:
  - ω-F-1: 없음 → 약전 인용 금지, 공개 요약만 (`LOCAL-OK` for 공개 요약)
  - ω-F-2: USP-NF만 (`LOCAL-PARTIAL` 좌석 인증)
  - ω-F-3: 셋 모두 (`LOCAL-PARTIAL`)
  - ω-F-4: 사용자 수동 PDF 공급 (frontmatter `user-supplied-license` 박제) (`LOCAL-OK`)

### Q-ω-G · 한국어 우선순위 정책
- **질문 (verbatim)**: "MFDS 영문 번역은 30–90일 지연 발행. 즉시 비공식 번역 인용 / 공식 영문 대기 / DeepL flag 표시 중?"
- **근거 (T5, T8 verbatim)**: "컨설팅 deliverable에서 비공식 번역의 인용 정확도 책임 소재."
- **옵션 (verbatim, 3 옵션)**:
  - ω-G-1: 즉시 비공식 번역 + `[unofficial translation]` banner 의무
  - ω-G-2: 공식 영문 발행까지 대기
  - ω-G-3: 사용자 매번 결정 (interactive)

### Q-ω-I · 출력 매트릭스
- **질문 (verbatim)**: "출력 포맷은? 내부=Markdown, 클라이언트=DOCX, 규제 제출=PDF/A-3?"
- **근거 (T8, T2 verbatim)**: "pandoc reference-doc 템플릿, weasyprint PDF/A-3 archival, mermaid 정적 SVG 사전 렌더 — 모두 출력 매트릭스에 의존."
- **옵션 (verbatim, 4 옵션)**:
  - ω-I-1: Markdown만
  - ω-I-2: Markdown + DOCX
  - ω-I-3: Markdown + DOCX + PDF/A-3 (규제 제출 대비)
  - ω-I-4: 그 외

### Q-ω-J · 구독 lapse 정책 🚨 P0
- **질문 (verbatim)**: "세션 중 ChatGPT/Google AI 구독이 lapse하면 fail-fast 또는 Claude-only 자동 전환?"
- **근거 (T7 verbatim)**: "구독-CLI 인증 실패 시 자동 폴백이 사용자 anchor를 흔들지 않도록 설계."
- **옵션 (verbatim, 3 옵션)**:
  - ω-J-1: fail-fast (refusal_reason 박제 후 답변 거부)
  - ω-J-2: Claude-only 자동 폴백 + banner 의무
  - ω-J-3: 사용자 매번 결정

### Q-ω-B · Multi-account corp 정책 / Q-ω-H · 인용 provenance / Q-ω-K · Apple Family Sharing
- **출처**: r04 self-validation §3 + r04-T8 Adv §3-H. 옵션 매트릭스 본문은 r04 source에 부분 박제 — verbatim 본문은 §0.6 표 line 137·143·146에서 1줄 박제 (현 status 유지). 추후 사용자 결정 시 r04-CC-self-validation §3 직접 참조 권고.

## §0.7 결정 대기 블럭 (감사·성찰 결과 사용자 결정 필요 4건)

**감사 보강 박제 (audit-report.md §B-P0-01·§B-P0-02·§B-P1-10·§B-P1-11)**: 감사가 NEW-CONCLUSION 또는 DISTORTION으로 식별한 항목 중 *사용자 정책 결정*이 결합된 4건. 본 §0.7은 결정 대기 박스 — final 본문 적용은 사용자 결정 후 별도 턴.

### §0.7-① LOCAL-ANCHOR-EXEMPT 4번째 태그 정책 (감사 §B-P0-01)

**감사 발견**: r04 source 어디에도 `LOCAL-ANCHOR-EXEMPT` 4번째 tier 부재 (Grep 92 source 0건). r04-T3·T4 distilled·raw는 모두 Codex CLI / gemini-cli를 `LOCAL-OK` + `cli-subscription-compliance: ok-primary`로 태깅. **본 final이 4번째 tier를 자체 도입** — final §1.4 line 65가 self-disclose.

**현 상태**: final §1.4·§2.4.3·§2.4.4·§3.1·§3.13·§3.14·§3.15 등 12회 사용.

**선택지** (사용자 결정 대기):
- (a) **현 상태 유지** — `LOCAL-ANCHOR-EXEMPT`를 정식 4번째 tier로 채택. r04 사용자 anchor가 도입한 *예외 경로*를 명시 박제하는 의미. **장점**: 사용자 anchor 박제 명확. **단점**: source 92건 어디에도 없는 분류 layer 도입 — synthesizer 권한 초과 가능.
- (b) **`LOCAL-OK`로 환원 + 별도 컴플라이언스 필드 부착** — Codex CLI / gemini-cli를 `LOCAL-OK`로 되돌리고, `cli-subscription-compliance: ok-primary` 필드를 행별 직교 추가 (r04 source 패턴 그대로). **장점**: source 충실. **단점**: anchor 박제가 약화될 수 있음.
- (c) **`LOCAL-PARTIAL` 변경** — OAuth 콜백·로그인 페이지 호출이 부분 외부 트래픽이라는 사실 박제. **장점**: 정직한 분류. **단점**: 사용자 anchor가 명시 허용한 경로임을 약화.

**영향 범위 (수정 시)**: §1.4 line 60-71 LOCAL 태그 정의 + §2.4.3·§2.4.4 12회 + §3.1·§3.13·§3.14·§3.15 매트릭스 + §7.4 합산.

### §0.7-② r01 Q-α 의미 복원 (감사 §B-P0-02)

**감사 발견**: §0.6 line 122 `Q-α | 도메인 명확화`는 r01 원본 Q-α (비즈니스 모델)의 *변형*. r01 원본은 §0.6.1 verbatim 박제됨.

**선택지** (사용자 결정 대기):
- (a) **r01 원본 복원 + 도메인 질문 분리** — Q-α를 비즈니스 모델 (a/b/c/d)로 되돌리고, 도메인 분류는 r02 신규 Q-η로 별도 추적. **장점**: 시간순 정합. **단점**: §5.3 P0·§6.5·§8 P0 4건 재구성 필요.
- (b) **현 상태 유지 + r01 원본은 §0.6.1에 역사 박제** — 현재 §0.6 표는 그대로 두되 §0.6.1을 부속 박제. (현재 본 수정으로 적용된 상태)
- (c) **두 질문 모두 P0로 승격** — Q-α-original (비즈니스 모델) + Q-α-domain (도메인 분류) 양 P0. **장점**: 양쪽 결정 강제. **단점**: P0 5건으로 증가.

**영향 범위 (수정 시)**: §0.6 line 122 + §5.3 P0 표 + §6.5 후보 라운드 P0 + §8 5단계 nextsteps.

### §0.7-③ Q-λ 우선순위 (감사 §B-P1-11)

**감사 발견**: r02 source는 Q-λ를 "🚨 가장 중요한 미해소 변수 — 닫히지 않으면 모든 후속 결정 흔들림"으로 **"Critical"** 라벨. r04 source는 P0=Q-α/Q-ω-A/Q-ω-J 3건만 명시. **final §5.3은 Q-λ를 P0로 승격** — synthesizer 자체 격상.

**선택지** (사용자 결정 대기):
- (a) **r02·r04 source 충실 — Critical로 복원** — Q-λ를 P0에서 제외하고 §0.6 표 그대로 "🚨 Critical" 유지. P0 3건으로 환원. **장점**: source 충실. **단점**: Q-λ가 anchor 의미 자체 결정인데 P0 미만이면 닫히지 않을 위험.
- (b) **현 상태 유지 (P0 4건)** — synthesizer 격상을 채택. 단 §5.3에 self-disclose 추가. **장점**: anchor 의미 결정 강제. **단점**: source 0건 격상.
- (c) **사용자 직접 결정 대기** — Q-λ는 사용자가 답해야 우선순위 결정 가능 — 현 상태에서는 final 단정 회피.

**영향 범위 (수정 시)**: §0.6 line 129 + §5.3 line 2549-2552 + §8 line 2790.

### §0.7-④ §5.2 16-섹션 PRD 골격 (감사 §B-P1-10)

**감사 발견**: §5.2 16-섹션 (§0~§16) 골격 source 0건. r02-CC-conflicts §6는 "AL-01~08을 PRD §1·§5·§7·§9에 채택"이라 §1/§5/§7/§9만 언급. **synthesizer가 자체 PRD 골격 prescription**.

**선택지** (사용자 결정 대기):
- (a) **현 상태 유지 + self-disclose** — 16-섹션 표를 유지하되 헤더에 "synthesizer 자체 prescription, source 0건. 사용자가 PRD 작성 시 임의 변경 가능" 박제. (이번 수정으로 적용 예정)
- (b) **골격 폐기 + r02 4-섹션만 보존** — §1/§5/§7/§9만 남기고 나머지 12 섹션 후보를 §6.5 또는 §7 부록으로 이동. **장점**: source 충실. **단점**: PRD 작성자가 다른 섹션 후보 누락 가능.
- (c) **선택지 A/B/C 분기** — 16-섹션 / 4-섹션 / 사용자 임의 골격 3개 선택지로 분기 박제. **장점**: 결정 박제. **단점**: 분량 증가.

**영향 범위 (수정 시)**: §5.2 line 2523-2543 표 헤더 + §8 line 2796-2800 본 문서 SOT 사용 절차.

## §0.8 본 통합·감사가 놓쳤을 가능성 (사각지대 박제 — 감사 §D-3 10건)

**감사 보강 박제 (audit-report.md §D-3)**: 본 통합·감사 자체가 놓쳤을 가능성을 의식적으로 나열. 추가 조사·검증의 입력 자료. 본 박스는 *발견 부재 박제*이며 *결론·권고 아님*.

| ID | 사각지대 | 검증 필요 | 우선순위 후보 |
|---|---|---|---|
| **G-S1** | final 본문 *내부 일관성* — §2 ↔ §3 ↔ §4 ↔ §5 ↔ §6 ↔ §7 cross-reference 정합성 | §3.1 LLM 추론 경로 행 vs §2.4.3·§2.4.4 LOCAL 태그 일치 / §7 부록 매트릭스 vs §3 본문 일치 | P1 |
| **G-S2** | STRUCTURAL-ADD vs NEW-CONCLUSION 경계 — 누적 합계 (33건/64건/119) 분류·합산이 단순 합인지 임의 재분류인지 | §7.8 "신규 발견 64건" 분류·합산 검증 | P2 |
| **G-S3** | 메시지 3-6 (r02·r03·r04 original-prompt SESSION HEADER 등) 의도적 미박제 vs 실수 누락 구분 | r02·r03·r04 original-prompt 메시지 2-6 검증 — turn-specific 박제 부적절 vs 보존 의무 | P2 |
| **G-S4** | source verbatim 그대로 박제한 것 중 *원본 자체의 오류·환각* — 1차 논문 인용 fabrication 검증 | r02-T5 25 논문 / r03-T7 RSS 출처 / r04-T5 공공 데이터 출처 fact-check (별도 fact-checker agent 필요) | **P0** (★ 사용자 #1 목적 직결) |
| **G-S5** | `synthesis/` 디렉터리 의미 — `synthesis/.gitkeep`만 존재. final이 synthesis/에 *놓여야 할* 산출물 정의 박제 부재 | naming-convention §5 "종합(synthesis) 단계 네이밍" + manifest synthesis-trigger 검증 | P1 |
| **G-S6** | 절대 기준 ② 운영 단계 검증 — retry incident (rate limit = Anthropic API 호출) 자체가 anchor 위반 여부 분류 | final §4.10 + manifest retry-incidents-total 분류 검증 | P2 |
| **G-S7** | manifest count 90 vs final 92 +2 unaccounted — 정확히 어떤 2 파일이 manifest에서 빠졌는지 | manifest.yaml vs `find` 결과 1:1 대조 (가설: r01 README + 1 root README 카운트 차이) | P1 |
| **G-S8** | 서브에이전트 6개의 cross-axis trace 사각지대 — r02 T-09가 r03·r04에서 어떻게 계승되는가의 cross-round trace | T-09 식약처/openFDA/EMA EPAR MCP 후보의 r03·r04 흡수 경로 | P1 |
| **G-S9** | citation 일관성 검증 — `.md` 외에 `§` 표기·sub-tag 일관성 | 본 final의 모든 `[r{N}-CC-...]` 인용 일괄 grep 검증 | P2 |
| **G-S10** | r01 시점 사용자 anchor를 r02·r03·r04 anchor로 *덮어쓰기*한 시간순 왜곡 — r01 placeholder=공란 → final §1.1이 r02 verbatim으로 메우기 | 시간순 박제 vs 통합 박제의 정당성 — 절대 기준 ③ "선택지·근거 보존" 정신과의 충돌 가능성 | P1 |

**판정**: G-S1~G-S10는 추가 심층조사·검증 필요 항목. 본 final 수정본에 G-S4 (★ source-level fact-check) 우선순위 P0로 박제 — 사용자 #1 목적 ("정확한 인용") 직결.

> ⚠️ **2026-04-29 성찰 보강 cross-ref**: 본 G-S 10건은 *통합·감사 자체가 놓쳤을 가능성*에 대한 사각지대 박제다. 4단 역방향 읽기로 추가 식별된 17 누락(B1-B17)은 *통합·감사 외부*에서 부모 의도·자식 시스템 운영 단계의 누락을 식별한 결과로, G-S와 직교 차원이다. §6.7 참조. G-S4(source-level fact-check)와 B3(answer schema)·B14(Critical 영역 분류기)는 *인용 정확성* 측면에서 결합 — round-05+ 트리거 후보.

## §0.9 통합 결정 변수 Status Dashboard (2026-04-29 적대적 성찰 — C-1 해소)

> **본 §0.9의 위치**: §0.6(33) + §0.7(4) + §0.8(10) + §6.7.2(17) + §6.9.1(12) + §6.9.2(4) = **80 결정 변수**가 6개 섹션에 분산. 6개월 후 PRD 진입 시 *닫힌 vs 열린* 변수 단일 grep view 부재(C-1 적대적 에이전트 C 공격, 방어 불가 Critical 판정). 본 §0.9는 *읽기 전용 인덱스* — 변수 추가·수정은 출처 §에서만, §0.9는 *수동 sync* 의도(deviation 위험 self-disclose).
>
> **단정 회피 self-disclose**: 본 §0.9는 *현재 status*만 박제. *우선순위 단정*은 §6.9.5(V-Reflect-1)에 별도 박제. *닫힘 판정*은 사용자 결정 후 별도 turn에서 갱신.

### §0.9.1 변수 카테고리 통합 표

| 카테고리 | 출처 § | 건수 | 상태 분포 | BLOCKER 매핑 | 우선순위 분포 |
|---|---|---|---|---|---|
| Q-α/β/...ω 미해결 | §0.6 | 33 | open 32 / closed 1 (Q-β r02 anchor) | (해당 없음) | P0 4 (Q-α/λ/ω-A/ω-J) + Critical 1 (Q-σ) + 28 |
| §0.7 결정 대기 (감사) | §0.7-① ~ ④ | 4 | open 4 | — | (모두 사용자 정책 결정) |
| §0.8 사각지대 (감사) | §0.8 G-S1 ~ G-S10 | 10 | open 10 | (검증 미실행) | P0 1 (G-S4 fact-check) + P1 5 + P2 4 |
| §6.7.2 4단 역방향 누락 | B1 ~ B17 | 17 | open 17 (식별만) | BLOCKER 8 + Critical 7 + Major 2 | (성찰 판정만, 사용자 격상 대기 §6.9.2 V-Reflect-1) |
| §6.9.1 12 신규 사용자 결정 변수 | V-1~V-4 / V-Iso-1~4 / V-UX-1~4 | 12 | open 12 | B1·B6·B7·B11 직결 | (사용자 결정 위임) |
| §6.9.2 우선순위 격상 변수 | V-Reflect-1 ~ V-Reflect-4 | 4 | open 4 | 메타-결정 | (메타) |
| **합계** | — | **80** | **open 79 / closed 1** | **B-* BLOCKER 8 + Critical 7 + Major 2** | **P0 5 + Critical 1 + 미격상 73** |

### §0.9.2 의존성 그래프 박제 (R-5 mitigation)

> **출처 (verbatim)**: §7.10.2 R-5 — *"사용자 결정 변수의 종속성 그래프 부재 — 6 신규 변수(Q-σ ~ Q-ψ) + 이월 변수가 서로 종속됨. 본 저장 open-questions-for-user.md에 우선순위 표는 있으나 종속 그래프는 없음."*

**1차 종속 (1 변수가 닫혀야 N 변수 결정 가능)**:
- **Q-α (도메인)** → §0 Vision / §3 Domain Coverage / §5 시나리오 / §16 ROADMAP 결정. 미답이면 *PRD 본문 한 줄도 작성 불가* (§5.5#1)
- **Q-λ (anchor② 의미)** → §1 헌법 / §6 / §10 결정 + §5.3 Q-λ 격상 정합성(§0.7-③) 영향
- **Q-σ (Anthropic API egress)** → v1(Claude Code 기본) vs v2(로컬 LLM 폴백) 아키텍처 결정 → Phase 3 trigger
- **Q-ω-A (License 확약)** → §5 AUTH / §3.1 LLM routing (Codex CLI / gemini-cli LOCAL-ANCHOR-EXEMPT) 영향
- **Q-ω-J (구독 lapse)** → §11 RELIABILITY / §3.16 Operational Failure Fallback 정책

**2차 종속 (V-Reflect 메타 변수)**:
- **V-Reflect-1** → BLOCKER 8 ↔ P0 4 통합 결정 → §5.3 / §6.7.3 / §6.9.5 일관성
- **V-Reflect-2** → round-05 트리거 여부 → §6.5 / §6.6 / §6.7~§6.9 처리 방향
- **V-Reflect-3** → B3·B10·B14 추가 teammate 심층조사 → answer schema / 맥락 메타 모델 / Critical 분류기

**3차 종속 (운영 결정 — V-Iso·V-UX·V-1~V-4)**:
- **V-Iso-1·2** (자식 디렉터리·상속) → B6 해소 → §3.16.3 부팅 실패 옵션 매트릭스 의존
- **V-UX-1·2·3** (알림·진행 조회·human 응답) → B7·B11 해소 → §3.16 운영 failure 정책 의존
- **V-1·V-2·V-3·V-4** (자동 구현 명령·청크·resume·게놈 유전) → B1·B5 해소 → §0.10 W1-W8 검증 인벤토리 의존

**닫힘 우선순위 (성찰 결과 — 단정 회피 self-disclose)**:
1. **1단계** (PRD 본문 진입 차단): Q-α / Q-λ / Q-ω-A / Q-ω-J / Q-σ + V-Reflect-1·2 (메타-결정 먼저 닫혀야 BLOCKER↔P0 통합 결정 가능)
2. **2단계** (자동 구현 진입 차단): V-1 ~ V-4 (자동 구현 명령) / V-Iso-1·2 (자식 위치)
3. **3단계** (운영 진입 차단): V-UX-1·2·3 / Q-ω-C·D·E·F·G·I (운영 정책)
4. **4단계** (운영 후 보강): G-S1~G-S10 검증 / B16·B17 (Major) / Q-η~Q-ρ 외 잔여

### §0.9.3 LOCAL 태그 영향 박제

본 §0.9 통합 후 LOCAL 태그 매트릭스 무결성 (§3.15 / §6.9.4 보존):

| 차원 | 보강 전 | 보강 후 (§0.9 추가) | 변동 |
|---|---|---|---|
| LOCAL-OK | ~218 | ~218 (§0.9는 *index*만, 신규 옵션 없음) | ✅ 변동 없음 |
| LOCAL-PARTIAL | ~78 | ~78 | ✅ |
| LOCAL-BLOCKED | ~36 | ~36 | ✅ |
| LOCAL-ANCHOR-EXEMPT | 2 | 2 | ✅ |

**판정**: §0.9는 *읽기 전용 인덱스*. LOCAL 영향 0. ABSOLUTE ANCHOR ② 정합.

### §0.9.4 갱신 정책 박제

- **자동 sync 부재**: §0.6·§0.7·§0.8·§6.7.2·§6.9.1·§6.9.2 6개 출처 표가 변경되면 §0.9를 *수동 sync* 필요. 미동기 시 deviation 위험.
- **갱신 트리거**: (a) 사용자가 변수를 닫음 → status 컬럼 갱신 / (b) 신규 변수 추가 → 카테고리 행 + 의존성 그래프 갱신 / (c) 라운드 추가 → 출처 § 리스트 확장.
- **deviation 검증**: round-05+ 또는 PRD 진입 직전, §0.9 vs 6 출처 표 cross-check 권장.

## §0.10 W1-W8 결정적 검증 스크립트 인벤토리 (2026-04-29 적대적 성찰 — C-5/B5 해소)

> **본 §0.10의 위치**: §6.5 round-05+ 후순위 + §6.9.1 V-4(자식 게놈 유전 강도)에서 *옵션*만 박제. 적대적 에이전트 C 공격 — 자식 시스템 *완성 판정 도구 없음*. soul.md §0 자체 위반 위험. **방어 불가 BLOCKER 판정**(§6.7.3 B5). 본 §0.10은 W1-W8 *각각의 검증 대상·결정적 grep 패턴·출처 §·LOCAL 태그* 매트릭스. 본 보강은 *실행 스크립트 박제 아님* (ABSOLUTE ANCHOR ③ 정합) — *PRD가 박제해야 할 8 요소 명세*만.
>
> **외부 SOT 박제**: W1-W8의 8 게놈 요소 정의는 부모 `soul.md §0`이 SOT. 본 §0.10은 *해당 SOT를 final-research.md에 cross-ref한 인벤토리*. ABSOLUTE ANCHOR ② SOT 분리 정합 — 부모 SOT 변경 시 본 §0.10 수동 sync 필요.

### §0.10.1 8 게놈 요소 → W1-W8 검증 매핑

| W-N | 부모 게놈 요소 (soul.md §0) | 자식 검증 대상 | 결정적 grep 패턴 (제안) | 출처 § | LOCAL |
|---|---|---|---|---|---|
| **W-1** | 헌법 (Constitution) | 자식 CLAUDE.md / soul.md / 절대 기준 ①②③ + 도메인 anchor | `grep -E '^(절대 기준\|ABSOLUTE ANCHOR\|anchor)' child/CLAUDE.md \| wc -l ≥ 3` | §0.2 + §0.5 + §1.1 | LOCAL-OK |
| **W-2** | SOT (단일 작성자) | state.yaml 또는 5 surfaces YAML 물리 분리 + atomic write idiom 사용 | `grep -l 'atomic_write\|fcntl.flock' child/.claude/hooks/` + state file 단일 작성자 검증 | §3.6 + §4.6 (AL-03) | LOCAL-OK |
| **W-3** | CCP (Code Change Protocol) | docs/protocols/code-change-protocol.md 박제 + Step 1·2·3 + CAP-1~4 명시 | `grep -E 'Step 1.*의도\|Step 2.*영향\|Step 3.*변경 설계' child/docs/` | 부모 CLAUDE.md "절대 기준 3" | LOCAL-OK |
| **W-4** | 검증 (Verification) | L0/L1/L1.5/L2 4계층 게이트 + 5 신규 검증기 (Citation Faithfulness 등) + RB1-RB3 재시도 | `ls child/.claude/hooks/scripts/validate_*.py \| wc -l ≥ 7` + 4계층 cross-ref | §3.14 + §5.1 (AL-02·AL3-06·AG-06) | LOCAL-OK |
| **W-5** | 안전 (Safety) | block_destructive_commands.py + output_secret_filter.py + security_sensitive_file_guard.py 직접 재사용 | `ls child/.claude/hooks/scripts/{block_destructive,output_secret_filter,security_sensitive_file_guard}.py` | §5.1 (AgenticWorkflow 자산 재사용) + §3.12 BLOCKED 12 | LOCAL-OK |
| **W-6** | 기억 (Memory) | restore_context.py + save_context.py + update_work_log.py + generate_context_summary.py 직접 재사용 (Context Preservation System) | `ls child/.claude/hooks/scripts/{restore_context,save_context,update_work_log,generate_context_summary}.py` | 부모 CLAUDE.md "Context Preservation System" + AL-04 | LOCAL-OK |
| **W-7** | 비판 (Criticism) | @reviewer + @fact-checker subagent 직접 재사용 (Enhanced L2) + 3-way model agreement 옵션 | `ls child/.claude/agents/{reviewer,fact-checker}.md` + §3.13 cross-ref | §5.1 (AgenticWorkflow 자산) + §3.13 + r04-CC-parking F-4 | LOCAL-OK + LOCAL-ANCHOR-EXEMPT (3-way 사용 시) |
| **W-8** | 투명 (Transparency) | DECISION-LOG.md ADR 패턴 + audit log + 출처 태그 (`[r{N}-T{m}]`) 의무 + ALCOA+ 9속성 | `test -f child/DECISION-LOG.md` + audit chain SQLite WAL 검증 | §5.1 (AL-08) + §4.8 + N4-29 | LOCAL-OK |

### §0.10.2 검증 스크립트 실행 위치 (제안 — 단정 회피)

| 옵션 | 위치 | 트리거 | LOCAL |
|---|---|---|---|
| (a) 자식 시스템 `validate_dna_inheritance.py` (W1-W8 통합) — V-4 (b) "복사 유전" 시 | `child/.claude/hooks/scripts/` | `/install` 또는 SessionStart 1회 | LOCAL-OK |
| (b) 부모 → 자식 외부 검증 — `parent/scripts/verify_child.sh <child-path>` | 부모 메타 | 자식 PRD 진입 전 1회 | LOCAL-OK |
| (c) 부모 + 자식 양방 — V-Iso-3 (b) `update-from-parent` 시 자동 트리거 | 부모·자식 양쪽 | parent_genome.version 갱신 시 | LOCAL-OK |
| (d) 검증 스크립트 부재 — 수동 점검만 | (해당 없음) | 사용자 수동 | LOCAL-OK |

**현 박제 상태**: W1-W8 검증 스크립트는 *모두 미구현* (§6.5 후순위). 본 §0.10은 *명세 박제*만 — 실제 스크립트는 PRD → 자동 구현 단계 산출물.

### §0.10.3 V-4 (자식 게놈 유전 강도) ↔ W1-W8 cross-ref

| V-4 옵션 | W-1 헌법 | W-2 SOT | W-3 CCP | W-4 검증 | W-5 안전 | W-6 기억 | W-7 비판 | W-8 투명 | 박제 깊이 |
|---|---|---|---|---|---|---|---|---|---|
| (a) Inherited DNA 섹션만 — workflow.md 박제 | 박제 | 박제 | 박제 | 명시 | 명시 | 명시 | 명시 | 명시 | 1차원 (텍스트만) |
| (b) hook scripts·SOT 스키마·검증 스크립트까지 *복사* 유전 | 박제 + 파일 | 박제 + 파일 | 박제 + 파일 | 박제 + 파일 | 박제 + 파일 | 박제 + 파일 | 박제 + 파일 | 박제 + 파일 | 3차원 (파일·검증·sync) — soul.md "내장" 가장 충실 |
| (c) symlink 유전 | symlink | symlink | symlink | symlink | symlink | symlink | symlink | symlink | 2차원 (자동 추종) |

**LOCAL 태그**: 모든 V-4 옵션 LOCAL-OK. 부모 자산 직접 재사용 시 외부 전송 0.

### §0.10.4 미정의 공백 박제

| ID | 공백 | 영향 |
|---|---|---|
| G-W1 | W-N 검증 *임계값* (예: validate_*.py 7개 미만 시 W-4 fail) 결정 미박제 | 검증 결정성 약화 |
| G-W2 | parent_genome.version SHA 박제 형식 미정 (날짜만 vs git commit hash vs 8 요소 hash 합산) | V-Iso-3 영향 |
| G-W3 | W-3 CCP는 *프로토콜 문서 박제*만, *런타임 강제* 부재 (사용자가 CCP 무시하면 검증 불가) | 본질적 한계 |
| G-W4 | W-7 비판의 *3-way model agreement* 옵션은 LOCAL-ANCHOR-EXEMPT — Q-ω-A·J 결정 후 활성화 | Q-ω-A·J 종속 |

---

# §1. 시스템 개요 (조사 기반, 결론 아님)

## §1.1 자기 정체 — 누적 정의

**시스템 명칭** (잠정, r01 raw 사용자 anchor + r02·r03·r04 일관 사용): **백신/바이오 QA AI 컨설팅 Agent / QA 참모 시스템** [r01-original-prompt.md + r02-original-prompt.md + r03-original-prompt.md + r04-original-prompt.md] (감사 §B-P2-14: 동일 verbatim이 r02·r03·r04 모두에 존재 — attribution 협소화 보정)

**자기 정의 verbatim** (r02·r03·r04 사용자 anchor §★ 제1 핵심 목적, 3 라운드 동일):
> "QA 업무 중 상사,유관부서의 질문을 충분히 이해하고 답할 수 있도록 정확한 인용(원문 페이지 캡쳐 + 하이퍼링크 포함)이 붙은 규제 해석, 업계 트렌드, 방향성 답변을 받는 개인 참모 시스템"

**핵심 구성요소 후보** (r01 모든 teammate 합의 + r02 추가 + r03·r04 구체화):
- 규제 지식베이스 RAG (ICH Q1-Q14, M4Q, FDA 21 CFR 210/211/600/610, EU GMP + Annex 1/11/13/22, WHO TRS, KGMP) [r01-T2]
- 인용 추적 — 원문 페이지·섹션 명시 (CT1-CT5 자동화) [r01-T2]
- 감사 로그 (ALCOA+) — Hook 기반 update_work_log.py [r01-T2]
- 인간 검토 워크플로우 — 'draft for human review' 마킹, QU 서명 강제 [r01-T2, r01-T1]
- 모델 성능 모니터링 — hallucination rate, citation accuracy [r01-T2]
- 페이지 정확 인용 + 하이퍼링크 (PyMuPDF + Skim deep-link) [r03-T3, r04-T2]
- 산업 트렌드 답변 (4-Tier 적층 + 스냅샷 트리플) [r03-T7]

## §1.2 도메인 scope — 4 페르소나 (P1-P4) — 출처 [r01-T3]

| 페르소나 | 정의 | Branch A | Branch B | 시장 (한국 추정) |
|---|---|---|---|---|
| **P1** | 1인 QA/RA 컨설턴트 (전문가, IT 중급) | ★★★★ | ★★★ | 1,500-3,000명, 백신/바이오 특화 200-400명 (출처 미인용 — r01 self-validation 1.7 검증 필요) |
| **P2** | 중소 바이오텍 인하우스 QA Manager | ★ | ★★★★ | 시리즈 B-C 바이오텍 |
| **P3** | 학계 연구자 / R&D 단계 | ★★★★ | ★★★ | 예산 제한 |
| **P4** | CRO/CMO QA 부서 | ★★ | ★★★★★ | 본 시스템 정의(단독 실행) 초과 |

**r01 T3 권고 (선택지 박제, 결론 단정 아님)**: P1 공통 우선. v1=Branch A + P1 단일, v2=Branch B + P2 R&D 트랙 별도. **단 r02 anchor② "데이터 외부 전송 ZERO"가 사실상 Branch B 강제** → r01 T3의 "v1=A" 권고는 r04 anchor 강화로 폐기 (CF4-01 패턴) — **단 폐기 사유와 원래 근거(시간당 단가 보존, 도구 호출 정확도 96%)는 §4에 보존**.

**r02·r03·r04에서 P1-P4 페르소나 분석 미수행** — 본 라운드들은 기술·이론·코딩·외부 연동 축에 한정. r01 T3 결과를 종합 단계에서 그대로 활용 (CF-06).

## §1.3 핵심 기능 후보 매트릭스 — 출처 [r01-T2 §6.1]

| 영역 | Branch A 적합도 | Branch B 적합도 | 결정적 우위 | 미해결 |
|---|---|---|---|---|
| R&D QA | 4.0/5 (영업비밀 영역 약점) | 3.5/5 | 동등, 영역별 분기 | Q-α |
| Pilot | 2.5/5 | 4.0/5 | **B 압도** | Q-α |
| GMP QA | 2.5/5 | 4.5/5 | **B 압도** | Q-δ Annex 22 |
| RA CMC | 3.5/5 | 3.5/5 | 영역별 분기 | Q-δ 시장 |
| **종합** | **3.1/5** | **3.9/5** | **B 우위** | — |

**Branch B만 가능한 시나리오** (출처 [r01-T2 §6.2], LOCAL-OK 명시):
- TTR / MCB·WCB / 세포주·바이러스 시드 SOP
- Pilot batch record / Scale-up 위험 평가 / PPQ
- Deviation/OOS raw data (제조 + QC)
- APR/PQR (전 배치 통합 분석)
- ICH Q5E Comparability raw 분석 데이터
- Complaint handling (PHI)
- FDA 483 응답 초안의 사실 진술부 (법적 노출)

**Branch A 우선 Top 3** (출처 [r01-T2 §4], r04 anchor 강화로 LOCAL-BLOCKED화 — CF4-01):
1. Post-approval 변경(Type IA/IB/II) 분류 + RTQ/Day 120 응답
2. Protocol/SOP 적대적 리뷰 + Risk assessment(FMEA, ICH Q9)
3. 공급업체 적격성 평가 + audit response 보조

**Branch B 우선 Top 3** (출처 [r01-T2 §4], LOCAL-OK):
1. Deviation/OOS 조사 + Batch record review + APR/PQR
2. TTR + MCB/WCB SOP + Comparability protocol
3. eCTD Module 3.2.S/P 초안 + IND/IMPD CMC

## §1.4 LOCAL 태그 의미 정의 (4-tier 통일)

| 태그 | 정의 | 예 | 출처 박제 라운드 |
|---|---|---|---|
| `LOCAL-OK` | 데이터 외부 전송 ZERO. 전 컴포넌트 로컬 운영 가능 | PyMuPDF, Tesseract, BGE-M3, LanceDB, SQLite WAL, Skim, fswatch, launchd | r02·r03·r04 |
| `LOCAL-PARTIAL` | 일부 외부 호출. 사용자 데이터 외부 *저장*은 없음 | WebFetch (메타데이터 수신만), Wayback SPN, eCFR XML live, Anthropic API 자체 (호출 자체) | r02·r03·r04 |
| `LOCAL-BLOCKED` | anchor ② 위반 — 식별 목적, 권고 아님 | Pinecone, Voyage AI, Cohere, Naver Clova OCR, Google Vision OCR, AWS Textract, HyperCLOVA X API, USP-NF Online, Ph.Eur EDQM, Brave Search MCP (paid), 모든 OpenAI/Gemini API 키 경로 | r02·r03·r04 |
| `LOCAL-ANCHOR-EXEMPT` | r04 사용자 신규 anchor가 명시 허용한 경로. 정책 위반 아님 | OpenAI Codex CLI (Sign in with ChatGPT OAuth), gemini-cli (Login with Google OAuth) | r04 only |

**중요**: `LOCAL-ANCHOR-EXEMPT`는 본 통합에서 도입한 새 태그. r04 사용자 anchor를 박제하기 위함이며, anchor ② 위반이 아니라 사용자 명시 결정의 박제. 본 문서 §4·§3·§5에서 일관 사용.

## §1.5 누적 anchor 정의 + 미결 정의

**해소된 정의**:
- Q-β (로컬 실행 정의) — r02 anchor② "데이터 외부 전송 ZERO"로 closed [r02-CC-conflicts-with-round-01.md §0] (감사 §B-P2-16: `.md` 일관성 통일)
- 시스템 1차 목적 — r02 사용자 anchor 명시 ("QA 참모 — 인용·페이지캡처·하이퍼링크 + 규제 해석·업계 트렌드·방향성 답변")

**미결 정의**:
- **Q-α (도메인)** — 의료기기/제약/식품/화학/백신/바이오/다중 도메인 중 미상. 모든 라운드가 다중 도메인 가정 진행
- **Q-λ (anchor② 의미)** — "데이터·코퍼스만 로컬" vs "추론까지 100% 로컬"의 최종 해석. Claude Code Max 자체가 클라우드 추론이므로 후자이면 시스템 전면 재설계 [r03-CC-conflicts-with-round-01-and-02.md N3-17] (감사 §B-P2-16: `.md` 일관성 통일)
- **Q-σ (Anthropic API egress 승인)** — InfoSec이 질문 텍스트 + SOP 발췌의 Anthropic API 송출을 승인했는가. 미승인 시 (a) 사전 redactor 또는 (b) 로컬 LLM(Ollama+Qwen/Llama) 폴백 필수 [r03-T8 G1]

---

# §2. 축별 종합 — 4 라운드

본 §2는 라운드별 디지스트. 모든 항목은 distilled 요약 + raw 발췌 인용 + 출처 태그. 결론·권고는 단정 안함 — 선택지·근거·LOCAL 태그·미해결 매핑만 박제.

## §2.1 일반·방향 축 (r01 — PRD direction)

**라운드 메타** (출처 `_meta/manifest.yaml` round-01):
- 4 teammate × Branch A vs B 단일 축. PHASE 1만 실행. PHASE 2-3 미실행.
- 가정 축: "API-LLM 의존 vs 완전 오프라인"
- Open questions: 6 (Q-α~ζ)
- Parking lot: 22 raw → 28 카테고리 통합

### §2.1.1 Teammate 1 — Workflow Architect (출처 [r01-T1 distilled + raw])

**핵심 결론 (verbatim)**: "본 시스템의 워크플로우 구조 결정은 본질적으로 'LLM 추론을 어디서 하는가'라는 단 하나의 축으로 귀결되며, GMP CSV 범주 자체를 결정한다. EU GMP Annex 22 초안이 '생성형 AI 및 LLM은 GMP 핵심 기능에서 배제'를 명시했기 때문에, 본 시스템은 처음부터 advisory·drafting·review-aid 영역으로 자기 한정되어야 한다."

**현실적 권고 (선택지 박제)**: **Hybrid (Branch C)** — 비민감 메타작업은 A, 민감 데이터는 B로 분기. SOT 단일 유지, 게이트만 데이터 분류기로 분기. — `LOCAL-PARTIAL` (분기 라우터 자체는 LOCAL-OK, A 분기 항목은 LOCAL-BLOCKED at r04 anchor)

**Branch A — Top 5 필수 요소** (LOCAL-PARTIAL 또는 BLOCKED at r04):
1. append-only audit log + Hook 자동 부착 (Annex 11/Part 11 충족) — `LOCAL-OK`
2. 계층적 도메인 CLAUDE.md (컨텍스트 토큰 보존 + 도메인 정확도) — `LOCAL-OK`
3. `@regulatory-citer` claim-by-claim 검증 (할루시네이션 봉쇄) — `LOCAL-OK`
4. 인간 sign-off gate를 워크플로우 종단에 강제 (Annex 22 LLM 배제 우회) — `LOCAL-OK`
5. DECISION-LOG.md 기반 변경 통제 (GAMP 5 Cat 4 등급 운영) — `LOCAL-OK`

**Branch B — Top 5 필수 요소** (모두 `LOCAL-OK`):
1. 결정론적 인용 DB (LLM 정확도 손실을 Python 색인으로 보전)
2. 단일 에이전트 + 강한 검증 루프 (멀티 에이전트 누적 오류 회피)
3. 컨텍스트 압축·계층 메모리 (128K 한계 대응)
4. 모델 weight 동결 + SHA256 매니페스트 (Annex 22 결정론 + GAMP 5)
5. GPU 자원 관리자 (단일 사용자 단일 모델 직렬 실행)

**A vs B 비교 매트릭스** (출처 [r01-T1 §3], 평가축 13개):

| 평가축 | Branch A | Branch B | 우위 |
|---|---|---|---|
| 로컬 불변식 충족 | 부분 | 완전 | B |
| GMP 데이터 거주성 | 약함 | 강함 | B |
| Annex 22 결정론 | 약함 | 중간 | B |
| 도구 호출 정확도 | 0.88+ | 0.75-0.82 | A |
| 컨텍스트 윈도우 | 200K-1M | 128K | A |
| 병렬 에이전트 | 강함 | 약함 (GPU 병목) | A |
| 기존 자산 재사용 | 100% | 0% | A 압도 |
| 운영 비용 | API 종속 | 전기료만 | B |
| 사용자 하드웨어 요구 | 일반 PC | 48GB+ VRAM | A |
| CSV 재검증 주기 | deprecation마다 | 영구 동결 가능 | B |
| 한국어 GMP 정확도 | 검증된 우위 | 미검증 | A |
| 구현 복잡도 (총) | 중 | 매우 높음 | A |
| 워크플로우 안정성 | 높음 | 중 | A |

**정성 결론 (verbatim)**: "A가 워크플로우 안정성·도메인 정확도·기존 자산 재사용에서 압도. **단 '로컬 전용'을 '데이터 외부 ZERO'로 정의 시 A 자격 미달**." → r02 anchor② 강도 상승으로 A 권고 잔재는 폐기 (CF-01).

**신규 sub-agent 후보** (모두 `LOCAL-OK`):
- `@gmp-reviewer` (SOP/batch record/deviation, ALCOA+ 위반 탐지) — 기존 reviewer.md 패턴 재사용
- `@cmc-drafter` (Module 3 S/P 섹션 초안) — 신규
- `@regulatory-citer` (ICH/FDA/EMA/KGMP 인용, claim-by-claim) — 기존 fact-checker.md 확장
- `@deviation-classifier` (Critical/Major/Minor + CAPA 트리거) — 신규
- `@audit-trail-writer` (ALCOA+ 메타데이터 부착) — 신규, Hook 연동
- `@translator` (영-한, KGMP 용어 사전) — 기존 그대로

**신규 Hooks**:
- `PostToolUse(Edit|Write)`: `attach_audit_metadata.py` — `LOCAL-OK`
- `PreToolUse(Edit on regulated_artifacts/*)`: `enforce_change_control.py` — `LOCAL-OK`
- `Stop`: `generate_validation_log.py` — `LOCAL-OK`

**절대 피해야 할 함정 3가지** (verbatim):
1. LLM 출력을 직접 SOP/배치 기록에 저장 → Annex 22 명시 금지
2. 멀티 에이전트의 "자율 협의"를 GMP 영역에 도입 → ALCOA+ Attributable 위반
3. 모델 버전을 명시 추적 없이 사용 → 검증 무효화

**즉시 활용 자산** (출처 [r01-T1 파킹로트 #7]): `validate_pacs.py` / `validate_traceability.py` / `validate_review.py` / `validate_verification.py` — **4개 GAMP 5 IQ/OQ/PQ 증거로 즉시 재포장 가능**.

### §2.1.2 Teammate 2 — Scenario Explorer (출처 [r01-T2])

**핵심 결론 (verbatim §6.3)**: "Branch B 기본축, Branch A opt-in 보조축. '한쪽만 가능하다면 어느 쪽?' → Branch B. 이유: (a) B는 모든 시나리오에서 작동 가능, A는 데이터 민감 시나리오에서 정책상 차단 (b) 규제 변화는 데이터 주권 강화 방향 (c) '로컬 단독 실행' 명시 요구와 정합."

**규제 변곡점** (verbatim §0):
- FDA 2025-01 AI 가이던스 초안 — 7단계 credibility framework
- **FDA 첫 cGMP AI Warning Letter (2026-04-02 Purolea)** — "Inappropriate Use of AI"가 독립 cGMP 결함 항목으로 등재 [r01 self-validation 1.9 검증 PASS]
- EU GMP Annex 22 + Annex 11 + Chapter 4 개정 (2025-07-07 공개, 의견 수렴 ~2025-10-07)
- EMA AI Reflection Paper (2024-09-09)
- EU AI Act — 의료/제약 LLM 고위험 분류
- 식약처 디지털의료기기 GMP (2025-11-13 제정, 2026-01 시행)
- CEPI 100 Days Mission + Pandemic Preparedness Engine

**핵심 시그널 (verbatim)**: "규제는 AI를 금지하지 않으나 (a) 인간 검토 필수 (b) 정적·감사 가능한 모델 선호 (c) ALCOA+ 준수 (d) 변경 통제·모델 성능 모니터링 의무. → **데이터 외부 전송 여부**가 규제 적합성의 1차 결정 변수."

**공통 핵심 구성요소** (verbatim §5.1, 모두 `LOCAL-OK`):
- 규제 지식베이스 RAG / 인용 추적 / 감사 로그 (ALCOA+) / 인간 검토 워크플로우 / 버전 관리 + 변경 통제 / 모델 성능 모니터링

**충돌하는 요구사항 — 해소 방향 박제 (선택지)**:
- 속도 vs 정확도 → **정확도 우선**
- 자동화 깊이 vs 인간 검토 → **Hybrid (LLM 초안 + QU 서명)**
- 로컬 LLM 추론 한계 vs 다중 가이던스 추론 → **Python 사전 정제 + RAG 청크 설계**
- 데이터 주권 vs frontier 성능 → **Hybrid 분기 라우팅** (r04 anchor로 폐기 가능 — CF4-01)
- 정적 모델 선호(Annex 22) vs continuous learning → **모델 정적 + RAG 코퍼스만 갱신**

**대안 도구 평가** (출처 [r01-T2 §3], 모두 `LOCAL-BLOCKED`):

| 도구 | 강점 | 약점 | 로컬 실행성 |
|---|---|---|---|
| Veeva Vault QualityDocs/QMS | 통합 quality cloud, 산업 표준 | 클라우드 전용, 매우 비쌈 | `LOCAL-BLOCKED` |
| MasterControl | 25+년 침투력, 검증 엔진 | 클래식 UI, AI 클라우드 의존 | `LOCAL-PARTIAL` |
| ValGenesis VLMS | Validation lifecycle 특화 | 좁은 커버리지, 클라우드 | `LOCAL-BLOCKED` |
| 일반 ChatGPT | 즉시 사용 | 인용 환각 20%+, 코퍼스 통합 불가 | `LOCAL-BLOCKED` |

**본 시스템 차별점**: 인용 추적성, 회사 내부 코퍼스 통합, Quality Gate L0-L2, 감사 로그, 로컬 단독 실행.

### §2.1.3 Teammate 3 — Operator Analyst (출처 [r01-T3])

**핵심 결론 (verbatim §4)**: "P1(1인 컨설턴트)을 공통 우선 페르소나로. 두 Branch는 동일 페르소나의 옵션이 아니라 서로 다른 페르소나에 매칭되는 별개 product line."

**PRD 권고 (선택지 박제)**: Branch A를 v1으로 우선 출시 (P1 단일, NDA 안내), Branch B를 v2 별도 트랙. 양 Branch는 동일 코퍼스·sub-agent 정의·hooks 공유 + LLM backend만 교체 가능 추상화 레이어. — **r04 anchor 강화로 v1=A 권고 폐기. 단 추상화 레이어 가능성 자체는 r03 T1·T4·T6에서 부분 검증** (Q3.2 답변).

**사용자 여정 5단계 마찰** (verbatim §2):
- Stage 1 (설치): A는 P1 npm/Node 마찰(이탈 15-20%), P2 IT 정책 위반(이탈 70%+). B는 Ollama 양자화·GPU 튜닝 마찰(첫 실행 4-8h, 30-40% 포기)
- Stage 2 (도메인 코퍼스): 수백 PDF 정리 부담 P1 1-2주, P2 2-4주(누가? 미해결)
- Stage 3 (첫 실행): 추천 첫 워크플로우 = SOP 갭 분석. A는 한국어 번역 품질 저하 우려, B는 첫 추론 30-60초, 영문 정확도 GPQA·MedQA 30-40% 손실
- Stage 4 (반복 사용): B 환각률 70B 모델은 Claude 대비 2-3배 높음 [참고 — r02 N-09에서 Huang/Stechly/Tyen 2023 LLM 자기 평가 약점 보강]
- Stage 5 (확장): 새 도메인·SOP 등록·멀티 클라이언트 분리 — P1·P3만 자력. P2·P4 별도 indigo daemon·context isolation 필요

**규제 도메인 특수 마찰** (verbatim §3):

**신뢰성 부담 — UX 요구사항** (`LOCAL-OK`):
- 모든 산출물 자동 워터마크: "AI-generated draft. Requires QA Manager review and approval."
- ALCOA+ Attributable: AI 작성자 + 검토자(human) + 승인자(human) 3자 표기 의무

**인용 검증 — Hallucination 방어**:
- (i) RAG-only mode (LLM 외부 지식 사용 금지)
- (ii) 인용 검증 sub-agent (`@fact-checker`)
- (iii) 인용 미검증 시 산출물 차단 게이트

**감사 추적 — ALCOA+ 9속성 매핑** (verbatim, 본 시스템 hooks 정합 명시):
- Attributable: user ID + AI model ID
- Legible: 평문 로그
- Contemporaneous: 실시간 (post-hoc 편집 차단)
- Original: prompt 원문 보존
- Accurate: SHA-256 무결성 hash
- Complete: retry·tool call 모두 포함
- Consistent: 동일 포맷
- Enduring: 7-30년 보존
- Available: 검색·추출 가능
- 본 시스템 hooks (`update_work_log.py`, `save_context.py`) 이미 정합. 승급 요건: tamper-evident WORM, e-signature, retention policy

**CSV 부담 — 가장 큰 전략적 분기점** (선택지 박제):
- (α) **Advisory Tool** — CSV 면제, 인간 QA 재검증 의무. **권장 (r04에서도 anchor 위반 아님)**
- (β) **GxP-Validated Tool** — IQ/OQ template 동봉, 별도 product line

### §2.1.4 Teammate 4 — Sustainability Strategist (출처 [r01-T4])

**TL;DR (verbatim §0)**: "24개월 지속가능성 균형점은 Branch A(Claude API) — 단 'API가 우월해서'가 아니라 백신 QA 도메인 특수성(ALCOA+·Annex 22 동적 LLM 금지·1인 인프라 한계) 때문. Branch B는 '추론은 가능하지만 GxP 신뢰성 입증 사실상 불가능'한 구조 함정. 단 Branch A는 모델 deprecation 60일 통지 + 주간 사용 한도 두 시한폭탄."

**6개월 운영 확률 정성 추정 (verbatim, r01 self-validation 1.8 한계 명시 — calibration 부재)**: A 89% vs B 47%.

**Branch A — 가격 사실 (2026-04 기준, verbatim §1)**:
- Opus 4.7: $5/MTok 입력, $25/MTok 출력 (2026-04-16 출시)
- Sonnet 4.6: $3/MTok 입력, $15/MTok 출력
- 프롬프트 캐싱: 캐시 쓰기 1.25×, 캐시 읽기 0.1× → 최대 90% 절감
- Batch API: 50% 할인
- Opus 4.7 신 토크나이저 +35% 토큰 생성 (실제 청구액 상승 가능)

**백신 QA 워크플로우 토큰 추정** (verbatim §1.1):

| 워크플로우 | in | out | 단가 | 월 50건 |
|---|---|---|---|---|
| SOP gap analysis | 35K | 8K | $0.375 | $19 |
| eCTD Module 3.2.S 초안 | 80K | 25K | $1.025 | $51 |
| Deviation 조사 보고서 | 20K | 6K | $0.250 | $13 |
| CAPA 작성 | 15K | 5K | $0.200 | $10 |
| 정기 trend review (월) | 120K | 15K | $0.975 | $0.975 |
| **소계 (월 100건)** | — | — | — | **약 $186/월** |

캐싱 적용 시 **$80-110/월** 실효.

**Deprecation 정책 (verbatim)**:
- 4단계: Active → Legacy → Deprecated → Retired
- 최소 60일 사전 통지
- 연 2-3회 모델 마이그레이션이 기본 주기
- GxP 시스템 재밸리데이션 부담으로 60일은 빡빡

**Anthropic Max 한도**: Max 5x ($100/월), Max 20x ($200/월). 2025-08-28부터 주간 한도 도입. 위 100건/월은 Max 20x로 흡수 가능, 단 1M context 동시 사용 시 충돌.

**Branch B — 70B 클래스 모델 실측** (verbatim §2, 2025-2026):

| 모델 | Q4 VRAM | M4 Max 128GB MLX | RTX 5090 32GB×2 |
|---|---|---|---|
| Llama 3.3 70B | 43-46 GB | 30-45 tok/s | ~27 tok/s |
| Qwen 2.5 72B | ~50 GB | 8-12 tok/s | 24-28 tok/s |
| Qwen3-30B-A3B (MoE) | ~18 GB | M3 Ultra 2,320 tok/s peak | 100+ tok/s |

- M4 Max (546 GB/s) / M3 Ultra (819 GB/s)가 1인 sweet spot
- 컨설팅 워크플로우는 15 tok/s 이상이면 운영 가능
- Mac Studio M4 Ultra 256GB: ₩9,000,000-11,000,000

**도구 호출 정확도 (치명적, verbatim)**:
- Llama 3.3 70B: 약 78%
- Qwen 2.5 72B: 약 82%
- vs Claude Opus 4.7: 약 96%
- → tool-calling 실패 = 워크플로우 중단

**라이선스**:
- Llama 3.3: Llama Community License (재배포 시 의무 명시)
- Qwen 2.5/3: Apache 2.0 (대부분, "Built with Qwen" 명시)
- DeepSeek-R1: MIT 또는 customized

**3년 TCO 비교 (verbatim §2.1)**:
- Branch A: $186/월 × 36 = **$6,696 (₩9,000,000)**
- Branch B: ₩10M 하드웨어 + ₩540K 전기 + ₩7.2M 운영시간(인건비) = **₩17,740,000**
- **순수 토큰 비용으로 B가 1.97배 더 비쌈** (인건비 환산 시) — 일반 통념 반대

**6/12/24개월 시나리오** (verbatim §3, 정성 추정 한계 박제):

| 시점 | A 운영 확률 | B 운영 확률 | 누적 부담 (A) | 누적 부담 (B) |
|---|---|---|---|---|
| 6개월 (2026-10) | 89% | 47% | 마이그레이션 1회 (40h) + Calibration. 월 비용 $80-150 | Llama 3.3→4 마이그. tool-use 깨짐 1-2회. 인프라 80h 누적 |
| 12개월 (2027-04) | 78% | 31% | 마이그레이션 2-3회. Annex 22 대응. 월 비용 $150-250 | Annex 22 critical 금지 인지. 사용 범위 R&D QA로 축소. 인프라 200h |
| 24개월 (2028-04) | 64% | 17% | 누적 마이그레이션 5-6회. 도메인 KB v3. 진화 가능 | 재구축 또는 A로 이전 합리. 매몰비용 ₩15M+ |

**핵심 차이의 출처 (verbatim)**:
- Branch A 위험: **외부 의존성** (가격·deprecation·약관)
- Branch B 위험: **운영자 본인의 시간·전문성·규제 입증**
- 1인 컨설턴트 시간이 가장 비싼 자원 → A가 시간 보존

**최종 권고 (선택지 박제, r02 anchor로 §1·§2 부분 폐기 — CF-01)**:
1. Branch A 우선 채택 + 도메인 지식베이스 캐싱 최적화 — **r02 anchor② 위반, BLOCKED at r04**
2. **하이브리드 보조**: 가명화·민감 데이터는 로컬 Qwen 2.5 32B로 1차 전처리 후 Claude API 호출 — **r02 anchor② 위반 가능, Q-σ 답변 필요**
3. Annex 22 시행 전 (2027-2028) "decision-support / draft tool" 포지셔닝 명문화 — **유지 (r04에서도 정합)**
4. 모델 마이그레이션 SOP를 GAMP 5 Cat 4 변경관리 형식으로 사전 작성 — **유지**

### §2.1.5 r01 Cross-cutting (출처 [r01-CC-*])

**Self-validation 3-layer** (출처 [r01-CC-self-validation-3layer.md]):

**1층위 (사실 일치)** — 양호. 단 3개 항목 사용자 확인 필요:
- 1.5: 결론 충돌 (T1 "API 외부 송신 정의 위배 가능" vs T4 "Branch A 우선") — **자동 해결 안 된 채 남음**
- 1.7: "한국 1인 QA/RA 컨설턴트 1,500-3,000명, 백신 특화 200-400명" — **출처 미인용**, 추정치 명시되어 있으나 PRD 영향 큼
- 1.10: EU Annex 22 "동적 LLM 금지"의 "critical" 경계 미해석

**2층위 (PRD 무너짐 5개)**:
- 무너짐 #1: "제1 핵심 목적" 공란 (Q-α) → 모든 우선순위 침식
- 무너짐 #2: "로컬 실행" 정의 미확정 (Q-β) → §1 헌법 흔들림
- 무너짐 #3: Annex 22 "critical" 경계의 법적 판단 부재 → §6 NFR / §7 범위 외
- 무너짐 #4: 멀티 vs 단일 페르소나 (Q-ζ) → v1·v2 분리 vs 통합
- 무너짐 #5: 데이터 입력 인터페이스 미조사 (Scenario Q3) → §5 거의 모든 항목 추상

**3층위 (역방향) — 14개 누락 축**:
- G1: 사용자 비즈니스 모델·매출 구조 (시간당 단가, 절감 가치) — **사용자 직접**
- G2: 한국 시장 vs 글로벌 우선 — **사용자 직접**
- G3: 법적 책임·보험 구조 — **후속 라운드 필요**
- G4: GAMP 5 카테고리 (Cat 4 vs Cat 5) — **후속 라운드**
- G5: 에러 회복·실패 모드 — **PRD §섹션 가정**
- G6: 모델 마이그레이션 회귀 테스트 인프라 — **후속 라운드**
- G7: 본 프로젝트 기존 자산 1:1 매핑 — **사용자 직접**
- G8: DNA 유전 정합성 (`soul.md §0`) — **사용자 직접**
- G9: MCP 서버 옵션 깊이 (식약처·OpenFDA·EMA) — **후속 라운드 (r03·r04에서 일부 다룸)**
- G10: eQMS 통합 표준 — **후속 라운드**
- G11: 다국어 산출물 — **PRD §섹션 가정**
- G12: 사용자 학습 곡선 시계열 — **PRD §섹션 가정**
- G13: ULW vs Autopilot 모드 제어 — **PRD §섹션 가정**
- G14: 시스템 self-meta change control — **후속 라운드**

**점검 한계 (메타, verbatim)**: "Claude Opus 4.7 단독 수행. 외부 reviewer agent에 의한 적대적 검증 미수행. claim-by-claim fact-check 미수행. 점검자(Claude)와 조사자(4 teammate)가 동일 모델 계열 → echo chamber 리스크."

**Inter-teammate questions** (12개, 출처 [r01-CC-inter-teammate-questions.md]):
- Q1.1 (T1→T2): 인간 sign-off 종단 강제 시 자동화 가치 희석률 정량
- Q1.2 (T1→T3): Branch A 데이터 송신 투명성 임계 + Branch B 추상화 레이어의 GAMP 5 분류 모순
- Q1.3 (T1→T4): Branch A deprecation ROI 임계점 + Branch B 영구 동결 5년 ICH 추종성 + 모델 동결 vs 인용 DB 갱신 비대칭의 ALCOA+ 영향
- Q2.1 (T2→T1): 한국 백신 기업 QA 인력 시간 분배가 KGMP 실사 대응 비중
- Q2.2 (T2→T3): Branch B RAG + Quality Gate 단일 머신 구현 병목
- Q2.3 (T2→T4): MES/LIMS/QMS 미통합 시 deviation/OOS 입력 합리화 패턴
- Q3.1 (T3→Domain Expert): GMP audit inspector 'AI 작성 SOP draft' 발견 시 실제 반응
- Q3.2 (T3→T1): A·B 동일 sub-agent/hooks backend 교체 가능 추상화 기술 가능성
- Q3.3 (T3→Product Strategist): P1 ARR vs P2 ARR 비교 + 기술 부채 규모
- Q4.1 (T4→T1): Annex 22 책임 이전 vs 시스템 자체 적용 대상
- Q4.2 (T4→T2): 모델 마이그레이션 60일 알림 인지부하 한계
- Q4.3 (T4→T3): 클라이언트별 prompt cache namespace 격리 충분성

**Critical 4개**: Q3.1 / Q4.1 / Q3.2 / Q1.2.

**Parking lot — 36 raw → 28 카테고리 통합** (출처 [r01-CC-parking-lot.md]) — 카테고리별 수: 기술 13 / 외부연동 6 / 사용자행동 8 / 구조적리스크 13.

**Critical 후속 라운드 트리거**: T-12 (Branch A·B 추상화 기술 가능성), U-06 (GMP audit inspector 반응), U-07/S-09 (법적 책임 분배), S-03+S-07 (Annex 22 정적 모델 정의 + GAMP 5 카테고리).

**즉시 활용 (라운드 불요)**: T-03 — 본 프로젝트 4개 검증 스크립트 (`validate_pacs.py`, `validate_traceability.py`, `validate_review.py`, `validate_verification.py`) GMP 재포장.

---

## §2.2 기술·이론 축 (r02 — tech-theory-deepdive)

**라운드 메타** (출처 `_meta/manifest.yaml` round-02):
- 5 teammate × 5축 sub-Branch 동시 분기 (Platform / Configuration / Orchestration / Integration / Theory). 각 X.1+X.2 (10 sub-Branch). PHASE 1만.
- 가정 축 진입 전제: r01 Branch B 가정 + 새 anchor② "데이터 외부 전송 ZERO"
- Sources: T1 38 / T2 25 / T3 14 / T4 60 / T5 25 = 162 외부 인용
- Open questions: 15 (이월 5 + 신규 11)
- LOCAL-* 합산: ok 64 / partial 32 / blocked 15 (5 raw, T4 blocked 10 단독)

### §2.2.1 Teammate 1 — Platform Capability Researcher (출처 [r02-T1])

**핵심 결론 (verbatim)**: "Claude Code 플랫폼은 QA 참모 시스템의 60-70%를 내장 기능만으로 구현 가능하다. 나머지 30-40%(스크린샷 캡처, 한국어 OCR, HWP 파싱, 결정론적 인용 검증, RSS 변경 추적)는 MCP(Playwright) + 로컬 Python 스크립트(PyMuPDF/pdfplumber/pyhwp/feedparser) + Hook 검증 게이트의 3중 보강이 필수."

**인용·스크린샷·하이퍼링크 충족도** (verbatim §A-11):

| 요구 | 내장 기능 충족도 | 우회 도구 | LOCAL |
|------|---------------|----------|-----|
| 인용 메타데이터 | ✅ 자동 (`url`, `cited_text`, `start_char_index`, `end_char_index`) | WebFetch citations | `LOCAL-PARTIAL` (Anthropic 서버) |
| 하이퍼링크 | ✅ 70% (실제 검색 URL) | + Stop hook curl 검증 | `LOCAL-PARTIAL` + ✅ 로컬 검증 |
| 스크린샷 | ❌ 0% (vision은 입력만) | Playwright MCP / PyMuPDF / `screencapture` | 도구별 상이 |

**11개 플랫폼 기능 매트릭스** (verbatim §A):

| 기능 | 핵심 가치 | 핵심 한계 | LOCAL |
|---|---|---|---|
| Hooks 27 이벤트 | 결정론적 자동화·차단·검증 | Bash 2분/Hook 600초/PostToolUse blocking 불가 | `LOCAL-OK` |
| Subagents 10 동시 | 부모 컨텍스트 보호·병렬 | 자식 검증 위임 어려움, 11번째 큐잉 | `LOCAL-PARTIAL` |
| Skills (progressive disclosure) | 토큰 절약, on-demand 로드 | 트리거 신뢰성 낮음, 5개 description budget | `LOCAL-OK` |
| MCP (Playwright/Fetch) | 페이지 PNG/PDF 캡처 | Playwright는 Anthropic 송신 (Simon Willison TIL) | `LOCAL-PARTIAL` |
| Slash Commands | 반복 워크플로우 캡슐화 | 결정론 보장 없음 (LLM 해석) | `LOCAL-OK` |
| CLAUDE.md 6계층 | 절대 기준 강제 | 200줄 초과 시 adherence ↓ (context rot) | `LOCAL-OK` |
| Agent SDK / Headless | 정기 작업 자동화 | Max 5h 한도와 충돌 | `LOCAL-PARTIAL` |
| Vision (Opus 4.7) | 한글 PDF 표·다단 처리 강력 | 1500-3000 토큰/이미지, 600 한도 | `LOCAL-PARTIAL` |
| WebFetch/WebSearch | 자동 인용 메타 | **WebSearch 미국 IP만**, PDF 환각 (Issue #23694), 100KB 절단 | `LOCAL-BLOCKED` |
| Sandboxing (seatbelt) | 위험 명령 차단 1차 방어선 | Hook은 샌드박스 외부 (공식 명시) | `LOCAL-OK` |
| 1M 컨텍스트 | 대용량 PDF 1회 처리 | 실효 ~830K, Max 220K/5h, context rot | `LOCAL-BLOCKED` (서버 추론) |

**Branch 1.1 vs 1.2 충돌 6건 — 해소 박제**:
1. WebFetch PDF 처리 → 로컬 PyMuPDF/pdfplumber 페이지 PNG → vision 입력. WebFetch는 metadata 보조
2. CLAUDE.md vs Skill → CLAUDE.md = TOC + 절대 기준 3개. 도메인 지식은 Skill로
3. Subagent 격리 → 자식이 SOT에 인용 객체(url, page, sha) 명시 + 부모 hook으로 sha 재검증
4. Auto-memory 신뢰 → 사용자 프로젝트 Context Preservation 10-hook 패턴 유지. 내장 auto-memory 보조
5. Headless cron → cron은 Bash+Python 우선, LLM 호출은 변경 발견 시에만
6. Agent Teams → Subagent + 단일 SOT 패턴 우선. Agent Teams 보류

**두 관점 합의 10건** (verbatim §D):
1. 인용 강제는 Hook + MCP 결합 필수 (내장 70%)
2. PDF 페이지 PNG 캡처 + 좌표 보존 = 로컬 Python (PyMuPDF/pdfplumber)
3. CLAUDE.md 짧게, Skill로 도메인 분리
4. Subagent 병렬 10개 충분
5. 하이퍼링크 환각 방지 3중 검증 (citations + Stop hook + sha256)
6. Bash 2분 + Hook 600초 안에서 작업 분할
7. seatbelt 샌드박스 자동 활성
8. Max 1M context + Opus 4.7 vision 한국어 PDF 강함
9. HWP는 Claude 도구 미지원 — pyhwp 우회 필수
10. WebSearch 미국 IP만 — 한국 우회 또는 MCP 대체 필수

### §2.2.2 Teammate 2 — Configuration Architect (출처 [r02-T2])

**핵심 결론 (verbatim)**: "1-2개 도메인이면 미니멀(단일 200줄) 정합. 3개 이상이면 정밀(path-scoped) 필연 — 사용자 도메인 수가 결정 변수. QA 참모는 의료기기/제약/식품/화학 다중 가능성 → 정밀 우세. 단 PostToolUse blocking 본질 한계는 동일 → fact-checker subagent + 결정론적 검증 게이트 결합 필수."

**7개 중요 사실** (verbatim §0):
1. CLAUDE.md = user message로 system prompt 뒤 주입 (시스템 강제는 `--append-system-prompt`만)
2. CLAUDE.md walk-up + concat (override 아님, merge)
3. Skill description은 launch에서 항상 로드 (1,536자 cap, 8K 총 budget)
4. Subagent description은 main 컨텍스트에 (delegate 결정용)
5. Hooks는 결정론적 (LLM 해석 없음). Exit 2 = blocking. PostToolUse는 blocking 불가
6. Claude Code 자체는 ✅로컬OK, Anthropic API 호출은 네트워크 필수
7. **Playwright MCP는 모든 페이지 콘텐츠를 Anthropic API로 송신** (Q-π 결정 변수)

**토큰 정량 모델** (verbatim §2.1.D + §2.2.F):

| 차원 | Minimal idle | Minimal active | Precision idle | Precision active |
|------|------|------|------|------|
| CLAUDE.md | 3,000 | 3,000 | 4,500 (User+Project) | 4,500 |
| Subagent desc | 0 | 0 | 600 | 600 |
| Skill desc | 50 | 50 | 1,250 | 1,250 |
| Skill body invoke | 0 | 6,000 | 0 | 6,000 |
| Nested CLAUDE.md (lazy) | 0 | 0 | 0 | 4,500 |
| Hook output | 0 | 1,000 | 500 | 3,000 |
| Path-scoped rules | 0 | 0 | 0 | 1,500 |
| **합계** | **~3,050** | **~13,000** | **~6,850** | **~21,350** |
| 200K 컨텍스트 비율 | 1.5% | 6.5% | 3.4% | 10.7% |

**QA 참모 6-Subagent 토폴로지 (선택지 박제, 모두 `LOCAL-OK` 또는 `LOCAL-PARTIAL`)**:

| Subagent | tools | model | isolation | memory | 역할 |
|---------|-------|-------|-----------|--------|------|
| regulatory-retriever | Read,Glob,Grep,WebSearch,WebFetch,Bash(curl) | sonnet | worktree | project | MFDS/FDA/EMA/ICH/ISO 1차 자료 수집 |
| screenshot-capturer | Read,Bash(screencapture,magick) | haiku | (none) | (none) | PDF 페이지 캡쳐 + 좌표 메타 |
| citation-verifier | Read,Grep,WebFetch | opus | worktree | project | 인용·하이퍼링크·페이지 검증 |
| fact-checker | Read,Glob,Grep,WebSearch,WebFetch | opus | worktree | project | claim-by-claim 독립 검증 |
| translator | Read,Write,Glob,Grep | opus | (none) | project | 영→한 번역 + 용어집 |
| synthesizer | Read,Write,Edit | opus | (none) | (none) | 통합 답변 생성 |

**QA 참모 5-Skill 권장**:
1. `regulatory-search` (project, `LOCAL-PARTIAL`)
2. `citation-verifier` (project, `LOCAL-PARTIAL`)
3. `screenshot-capture` (project, `disable-model-invocation: true` manual-only, `LOCAL-OK`)
4. `hyperlink-validator` (project, `LOCAL-PARTIAL`)
5. `domain-knowledge` (personal, `user-invocable: false` 백그라운드, `LOCAL-OK`)

**27 Hook 이벤트 중 14개 활용**: SessionStart(컨텍스트 회복) · UserPromptSubmit(질문 분류) · PreToolUse(Bash/WebFetch 화이트리스트) · PostToolUse(시크릿 필터·인용 검증) · SubagentStop(pACS 강제) · Stop(인용 audit) · PreCompact/PostCompact(컨텍스트 보존·재주입) · SessionEnd(스냅샷)

**변경 비용 매트릭스** (verbatim §2.2.E):

| 변경 | Minimal | Precision | 차이 |
|------|---------|-----------|------|
| 신규 도메인 추가 | 1줄 | 7-step | 7배 |
| 신규 인용 형식 | regex 1줄 | 4 파일 수정 | 4배 |
| Hook 1개 추가 | (≤4 한도 위반) | settings + 스크립트 + 테스트 | n/a |
| 신규 사용자 (1→2인) | 공유 | 분리·개인화·메모리 | 3배 |

### §2.2.3 Teammate 3 — Orchestration Engineer (출처 [r02-T3])

**핵심 결론 (verbatim)**: "단순 인용 질의는 직렬, 다중 규제 비교/시계열/트렌드는 병렬+ReAct+L0/L1/L1.5/L2. 워크플로우 첫 단계에 질문 분류기 필수 (simple/comparative/temporal/trend 4종 라우팅). 모든 답변에 결정론적 게이트 L0 강제, 외부 노출 답변에 fact-checker subagent + adversarial review 강제."

**Branch 3.1 Lightweight (단순 직렬) 5 패턴**:
- 3.1-A 단일 세션 직렬 (디버깅·재현성·예측 가능성. 한계: 다중 규제 비교에서 무너짐) — `LOCAL-OK`
- 3.1-B 파일 기반 SOT (절대 기준 2 정합. 한계: 단일 쓰기 = 정보 병목) — `LOCAL-OK`
- 3.1-C 수동 재시도 + Hook 로깅 (한계: 1인 인지 부담) — `LOCAL-OK`
- 3.1-D 1M 컨텍스트 예산 (다중 규제 1회 추론. 한계: 200K 초과 premium, MRCR 78.3%) — `LOCAL-PARTIAL`
- 3.1-E 임계점 (단순 인용 질의 적합. 한계: 비교/시계열에서 무너짐)

**Branch 3.2 Advanced (병렬·ReAct·게이트) 7 패턴**:
- 3.2-A 멀티 subagent 병렬 (10) — race condition, cascading degradation 한계
- 3.2-B ReAct loop — 무한 루프 (RB1-RB3 차단), trajectory drift
- 3.2-C **Self-RAG / CRAG** — 인용 정확도 직접 향상 (Bio +14.9%). 한계: Self-RAG 파인튜닝 전제, **CRAG web fallback `LOCAL-BLOCKED`**
- 3.2-D **L0/L1/L1.5/L2 4계층 게이트** — AgenticWorkflow 패턴 직접 재사용. L1·L1.5는 LLM 자기 평가, L2 web 접근 `LOCAL-PARTIAL`
- 3.2-E 자동 재시도 RB1-RB3 + Abductive Diagnosis — 컨텍스트 복구 자동화. 한계: 동일 가설 3회 연속 금지
- 3.2-F Canary + 자기 점수 (pACS) — 비용 절감 + 품질 가시성. 한계: 5% long-tail이 critical일 위험
- 3.2-G 비결정성·디버깅·재현성 — 외부 SOT + 결정 게이트 + 재시도 카운터. 한계: 50%+ 실패가 agent-to-agent 통신

**L0/L1/L1.5/L2 게이트 매핑** (verbatim §3.2-D, **AgenticWorkflow 자산 직접 재사용**):
- **L0 (결정론적)**: 인용 파일 존재 + 페이지 PNG sha256 + 하이퍼링크 well-formed
- **L1 (의미론)**: 답변 각 주장이 인용 페이지 본문에 존재 (LLM 자기 검증)
- **L1.5 (pACS)**: F(Factual) / C(Citation) / L(Link) 3차원 min(), RED(<50) 차단
- **L2 (Adversarial)**: @fact-checker (claim-by-claim, isolation worktree) + @reviewer

**Branch 3.1 vs 3.2 충돌 5건 — 결정 기준 박제**:
1. 비결정성 처리 → SLA 압박 시 3.2, 정확성 최우선 시 3.1
2. Subagent 깊이 → 후보 ≤3이면 3.1, ≥5면 3.2
3. 검증 게이트 깊이 → 외부 노출 = 4계층 강제, 본인용 = L0+L1만
4. Fallback 정책 → 코퍼스 자주 갱신이면 3.1, 정적이면 3.2
5. ReAct 루프 깊이 → 질문 명확 = 3.1, 모호 = 3.2

**두 관점 합의 6건**:
1. SOT 단일 파일 (절대 기준 2)
2. 결정론적 검증 게이트 L0는 모든 답변에 강제
3. 부모 세션이 인용 합성·검증 최종 판단자
4. Adversarial Review (@fact-checker) — 외부 노출 답변에
5. ULW Mode 활성 권장 (RB1-RB3 3회로 확장)
6. 절대 기준 1 (품질) — 토큰·시간 무시

### §2.2.4 Teammate 4 — Integration Specialist (출처 [r02-T4])

**핵심 결론 (verbatim)**: "Phase 1 → 2 → 3 단계 도입. Phase 1: Branch 4.1 (Poppler+ripgrep+BM25+Playwright+pyhwp+Claude Code Max). Phase 2: PyMuPDF+Marker+Tesseract→Surya+ChromaDB+BGE-M3+monolith+lychee 선별. Phase 3: Ollama+Qwen2.5-7B (또는 EXAONE 라이선스 검토 후) 보조 LLM. **모든 ❌ 도구 절대 배제** — 매력적이라도 데이터 송출 = 시스템 정체성 위반."

**양 진영 합의 — Top 10 필수 도구 (모두 `LOCAL-OK`)**:
1. **Poppler** (pdftotext, pdftoppm) — 텍스트·페이지 이미지
2. **PyMuPDF** — 텍스트+이미지+좌표 (페이지 캡쳐 강제 충족)
3. **ripgrep** — 1차 검색·디버깅
4. **BM25** (rank_bm25 / Tantivy) — Hybrid retrieval sparse 축
5. **Playwright** — 페이지 스크린샷·JS 렌더 사이트
6. **trafilatura** — HTML 본문 추출 (정확도 1위)
7. **pyhwp + hwpx** — MFDS HWP 처리 필수
8. **Tesseract** — 1차 OCR 기준선
9. **lychee** — 인용 링크 무결성 주기 검증
10. **monolith / SingleFile** — 인용 시점 페이지 영구 보존 (로컬)

**도메인별 도구 정리 (전수 박제, LOCAL 태그 명시)**:

**A. PDF/문서 처리**:
- ✅로컬: PyMuPDF, pdfplumber, pdf2image, pyhwp/hwpx, GROBID(Docker)
- ⚠️부분로컬: Marker(LayoutLM 모델 다운로드), Docling(IBM), MinerU(macOS 까다로움), unstructured.io(hi-res)

**B. OCR**:
- ✅로컬: Tesseract 5, EasyOCR
- ⚠️부분로컬: Surya, PaddleOCR(macOS 빌드 이슈), PP-OCRv4 한글
- ❌클라우드 (`LOCAL-BLOCKED`): Naver Clova OCR, Google Vision, AWS Textract

**C. Vector DB & 임베딩**:
- ✅로컬 DB: ChromaDB, Qdrant local, LanceDB, FAISS, Milvus standalone(Docker), Weaviate(Docker), pgvector
- ⚠️부분로컬 임베딩: BGE-M3 (다국어 8192 SOTA), multilingual-e5-large, KoE5, KoSimCSE, Nomic-embed
- ❌클라우드 (`LOCAL-BLOCKED`): Pinecone, Voyage AI, Cohere Embed

**D. 로컬 LLM (보조용)**:
- 런타임: Ollama(쉬움), MLX(Apple Silicon 최적화), llama.cpp, LM Studio, mlc-llm. vLLM은 macOS 부적합
- 모델: Qwen2.5-7B/14B(다국어 강), Llama 3.x, Gemma 3, Phi-4, EXAONE 3.5(한국어 SOTA, 라이선스 ⚠️), KULLM, Solar-mini
- ❌클라우드 (`LOCAL-BLOCKED`): HyperCLOVA X API
- **분업 패턴**: Claude=추론·합성·CCP / 로컬=임베딩·재랭크·OCR 후처리·태깅

**E. 웹 크롤링·스크린샷**:
- ✅로컬: Playwright, Puppeteer, Selenium, httpx+trafilatura, readability-lxml, wget/curl
- ⚠️부분로컬: browser-use (LLM 호출)
- MFDS·FDA·EMA: User-Agent 명시 + 1초 딜레이 + 캐시 + openFDA API 활용

**F. MCP 서버**:
- ✅로컬: filesystem, fetch, memory, sequential-thinking, git, sqlite, puppeteer→playwright
- ⚠️부분로컬: brave-search (API 호출)
- **승격 임계점**: 주 5회 이상 호출되는 도메인 도구는 셸 스크립트 → MCP 서버로 승격

**G. 하이퍼링크 무결성**:
- ✅로컬: lychee, markdown-link-check, httpx, monolith, SingleFile
- ❌클라우드 (`LOCAL-BLOCKED`): archive.org Wayback (공개 자료 ⚠️ 예외 검토 — Q-μ), Perma.cc

**❌ 배제 도구 매트릭스 (10개, 모두 `LOCAL-BLOCKED`, verbatim)**:

| 도구 | 매력 포인트 | 배제 이유 |
|------|------------|----------|
| Naver Clova OCR | 한글 OCR 국내 SOTA | 데이터 송출 |
| Google Vision OCR | 정확도 최상위 | 송출 |
| AWS Textract | 표 추출 강력 | 송출 |
| Pinecone | 운영 부담 0 | 임베딩 = 의미 송출 |
| Voyage AI Embeddings | MTEB 상위 | 송출 |
| Cohere Embed | 다국어 강함 | 송출 |
| Perma.cc | 학술 인용 표준 | 클라우드 저장 |
| HyperCLOVA X API | 한국어 LLM | 클라우드 |
| OpenAI Embeddings | 강력 | 송출 |
| archive.org Wayback | 영구 링크 | ⚠️ 공개 자료 한정 정책 결정 필요 (Q-μ) |

**Branch 4.1 vs 4.2 충돌 5건 — 해소**:
1. 페이지 캡쳐 도구 → 4.1 pdftoppm 1차, 4.2 PyMuPDF 좌표 필요 시 승격
2. 의미 검색 vs BM25 → Hybrid retrieval (BM25 + dense, RRF 융합)
3. 로컬 LLM 도입 시점 → Phase 1 Claude 단독 → 측정 → Phase 3 Ollama
4. MCP 서버 vs 셸 → 재사용 빈도 임계점에서 승격
5. HWP 처리 → pyhwp → libreoffice headless → PyMuPDF 3단 폴백

### §2.2.5 Teammate 5 — Theory Foundation Expert (출처 [r02-T5])

**핵심 결론 (verbatim §핵심 권고)**: "**'결정적 골격 + LLM 윤활'**. 검색·인덱스·인용 검증·audit는 결정적 코드(Classical 5.2 우세). LLM은 의미 해석·생성·번역·비판에 한정(Modern 5.1 우세). 위치 식별과 수정은 분리 — Tyen(2023) 보강 Self-Refine."

**LLM 자기 평가 약점 — 1차 논문 3건 (verbatim 인용, N-09 박제)**:
- Huang et al. (2023) arXiv 2310.01798 — LLM Cannot Self-Correct Reasoning Yet
- Stechly et al. (2023) arXiv 2310.12397 — GPT-4 Doesn't Know It's Wrong
- Tyen et al. (2023) arXiv 2311.08516 — LLMs cannot find errors but can correct given location

**Modern 이론 (5.1) — 21 건**:
- ReAct (Yao 2022, ICLR 2023, arXiv 2210.03629)
- Reflexion (Shinn 2023, NeurIPS, arXiv 2303.11366)
- Tree-of-Thoughts (Yao 2023, NeurIPS, arXiv 2305.10601)
- Plan-and-Solve (Wang 2023, ACL, arXiv 2305.04091)
- Multi-Agent Debate (Du 2024, ICML, arXiv 2305.14325)
- Self-Refine (Madaan 2023, NeurIPS, arXiv 2303.17651)
- Vanilla RAG (Lewis 2020, NeurIPS, arXiv 2005.11401)
- Self-RAG (Asai 2024, ICLR, arXiv 2310.11511)
- CRAG (Yan 2024, arXiv 2401.15884)
- GraphRAG (Microsoft 2024, arXiv 2404.16130)
- HyDE (Gao 2023, ACL, arXiv 2212.10496)
- Adaptive RAG (Jeong 2024, NAACL, arXiv 2403.14403)
- RAPTOR (Sarthi 2024, ICLR, arXiv 2401.18059)
- LongRAG (Jiang 2024, arXiv 2406.15319)
- Lost-in-Middle (Liu 2023, TACL, arXiv 2307.03172) — **N-01 박제: 1M 컨텍스트 본질 한계**
- Attributed QA (Bohnet 2022, arXiv 2212.08037)
- ALCE (Gao 2023, EMNLP, arXiv 2305.14627)
- RAGAS (Es 2024, EACL, arXiv 2309.15217)
- ARES (Saad-Falcon 2024, NAACL, arXiv 2311.09476)
- FActScore (Min 2023, EMNLP, arXiv 2305.14251)
- SAFE (Wei 2024, arXiv 2403.18802)

**Classical 이론 (5.2) — 15건**:
- McIlroy 1978 / Kernighan-Plauger 1976 / Raymond 2003 — Unix Philosophy
- Fielding 2000 / RFC 9110 — Idempotency
- Nygard 2007 *Release It!* — Bulkhead, Circuit Breaker
- Harel 1987 / Hopcroft-Ullman 1979 — Statecharts, FSM
- Dijkstra 1974 / Parnas 1972 — Separation of Concerns
- Hunt-Thomas 1999 — DRY / SOT
- Morris 2016 — Infrastructure as Code
- Robertson-Zaragoza 2009 — BM25
- Salton 1975 — Vector Space Model
- W3C PROV-DM 2013 — Provenance (N-10 박제: Citation 메타 스키마)
- Garfield 1955 — Citation Theory
- NIST SP 800-53 — Defense in Depth
- Shore 2004 — Fail-fast
- Schneier-Kelsey 1998 — Audit Log Hash Chain (AL-04 박제)
- ACM Artifact Review 2020 — Reproducibility

**Modern × Classical 통합 매트릭스** (verbatim §통합 1):

| 차원 | Classical | Modern | 시너지 |
|---|---|---|---|
| 인용 강제 | PROV, Garfield, Inverted Index | Attributed QA, ALCE | 결정적 lineage + LLM 평가 |
| 환각 억제 | Defense in Depth, Fail-fast, Audit Log | Self-RAG, CRAG, FActScore | 다층 통제 + 평가 루프 |
| 검색 품질 | BM25, Vector Space | HyDE, Adaptive, GraphRAG | Hybrid retrieval |
| 시스템 설계 | Unix Philosophy, Bulkhead, SoC, DRY | Multi-Agent Debate, Plan-and-Execute | 격벽 + LLM 협력 |
| 신뢰성 | Reproducibility, Idempotency | LLM-as-judge calibration | 외부 효과 재현 + 통계 품질 |

**8개 이론↔Claude Code 갭** (verbatim §통합 2):

| # | 이론 | Claude 현실 | 해결 방향 |
|---|------|-----------|---------|
| 1 | Self-RAG reflection token | 파인튜닝 불가 → 프롬프트 흉내만 | 외부 휴리스틱으로 reflection 결정 (N-05) |
| 2 | Multi-Agent Debate N×R | 1인 비용 폭발 | 비대칭 (Claude+로컬LLM+결정적 grep) (N-07) |
| 3 | GraphRAG 자동 인덱싱 | 비용 폭발 | 수작업 메타 그래프 50건 (N-08) |
| 4 | LongRAG 1M 컨텍스트 | Lost-in-Middle 잔존 | 선택적 풀로드 + 끝부분 reorder (N-01) |
| 5 | RAGAS LLM judge | SaaS 데이터 송출 위험 | 결정적 매칭 + 로컬 judge (`LOCAL-BLOCKED` 박제) |
| 6 | Reflexion 메모리 누적 | 세션 단위 손실 | SOT 파일 영속 + Knowledge Archive 압축 |
| 7 | ToT 분기 탐색 비용 | 실시간 부담 | 큰 사건만 한정, 일반 질의는 CoT+verifier |
| 8 | Plan-and-Execute brittleness | 첫 질의 도메인 무지 | 결정적 검색 시드 + LLM이 정제 |

**이론 → 구현 결정 맵 (요건 A 인용 강제, B 환각 억제, C 로컬 실행, D 1인 운용)**: 본 문서 §3.x 선택지 매트릭스에 통합 인용. 핵심 채택:
- 데이터 모델: **PROV-DM 그대로 vs 단순화 자체 스키마 (양립 박제, T-13)** — 옵션 A: PROV-DM + Citation Theory → `{source_id, url, page, sha256, fetched_at}` / 옵션 B: 단순화 자체 스키마 (사용자 결정 대기). 출처 [r02-CC-parking-lot.md T-13]. (`LOCAL-OK` 두 옵션 동일). **감사 §B-CSR-01 양립 복원**.
- 검색: BM25 + Dense (BGE-M3) + HyDE (`LOCAL-OK`)
- 생성: Attributed QA + ALCE Recall/Precision
- 검증: Defense in Depth + FActScore + Provenance (1차 결정적, 2차 LLM, 3차 사람)
- 기록: append-only `citations.jsonl` + hash chain
- 실패: Fail-fast + `[IsSup]` (인용 누락 → abstain)
- 임베딩: BGE-M3 / E5 (다국어) (`LOCAL-PARTIAL` for download)
- 인덱싱: SQLite FTS5 + BM25
- LLM: Claude Code Max + 로컬 LLM (Qwen 14B / Llama 70B 양자화)
- 평가: 결정적 매칭 우선, 로컬 LLM judge 보조 (RAGAS·TruLens SaaS `LOCAL-BLOCKED`)
- 그래프: 수작업 메타 (NetworkX 50건)
- 외부: 권위 사이트 fetch만, 일반 웹 `LOCAL-BLOCKED`

**두 관점 충돌 6건 — 해소 박제**:
1. 비결정성 vs 재현성 → 약한 재현성 타협
2. LLM-as-Judge vs Defense in Depth → judge는 중간 통제로
3. Self-Refine vs 외부 진실 신호 → Tyen 2023 보강
4. Plan-and-Execute vs ReAct → 매크로 FSM + 마이크로 ReAct
5. 1M 컨텍스트 vs Bulkhead → 단계별 격벽 + reorder
6. GraphRAG 자동 추출 vs SOT → 자동은 제안만, 검증 후 SOT 반영

### §2.2.6 r02 Cross-cutting (출처 [r02-CC-*])

**Self-validation 3-layer** (출처 [r02-CC-self-validation-3layer.md], 세부 본문 §4.1에 통합 — r01⟷r02 충돌):

**1층위 — 8건 충돌 (C-01 ~ C-08)** — 모두 §4.1 통합. 핵심:
- C-01 WebSearch 가용성 (T1: 미국 IP만 vs T3·T5: 자유 사용 가정)
- C-02 Subagent 컨텍스트 격리 평가
- C-03 1M 컨텍스트 활용 vs Lost-in-Middle
- C-04 Hook 인용 강제력 (~85-90% vs ~98%)
- C-05 자기 평가 신뢰성 (pACS vs Huang/Stechly/Tyen)
- C-06 로컬 LLM 도입 시점 (Phase 3 vs 처음부터 비대칭)
- C-07 CRAG 폴백 web search (원논문 의존 vs `LOCAL-BLOCKED`)
- C-08 GraphRAG 자동 인덱싱 (LLM 자동 vs 비용 폭발)

**2층위 — 8건 구조 무너짐 (S-01~08)**:
- S-01 "로컬 실행 불변" 정의 부재 (Q-λ) — PRD §1·§5 흔들림
- S-02 WebSearch 미국 IP 제약 미반영 (T2·T3·T5 인지 못함)
- S-03 인용 페이지 캡처 도구 정책 미정 (Playwright MCP 송신 vs `screencapture` 완전 로컬 — Q-π)
- S-04 HWPX 폴백 체인 미비 → pyhwp → libreoffice headless → PyMuPDF 3단 폴백 명문화 필요
- S-05 Stop hook GitHub #34600 버그 — exit 2 표시되나 feedback 도달 안됨
- S-06 선택지 간 호환성 미검토 — Marker(⚠️) + Surya(⚠️) + BGE-M3(⚠️) + Qwen2.5(⚠️) 동시 채택 시 macOS 메모리·디스크 미평가 (Q-γ 의존)
- S-07 토큰 한도와 cron 충돌 — Max 220K/5h 사용자 본 작업 vs cron 공유
- S-08 자기 검증의 순환 — 답변 작성자와 검증자가 같은 LLM 시 confirmation bias

**3층위 — 24개 누락 항목** (요약 — 본 통합 §6에서 확장):
- G(사용자·도메인) 5: G-01 도메인 명확화 / G-02 직무 단계 / G-03 질문 패턴 분포 / G-04 답변 사용처 / G-05 답변 형식·언어
- H(기존 자산·운영 환경) 3: H-01 기존 코퍼스 / H-02 컴퓨팅 자원 / H-03 macOS 버전
- I(법적·정책) 3: I-01 회사 데이터 외부 송출 / I-02 Wayback 정책 / I-03 EXAONE 라이선스
- J(운영 정책) 5: J-01 SLA / J-02 임계값 / J-03 재시도 / J-04 spot-check / J-05 메모리 압축
- K(거버넌스) 4: K-01 권위 출처 / K-02 코퍼스 갱신 / K-03 버전 관리 / K-04 자식 시스템 DNA
- L(기술 미해결) 4: L-01 자동 메모리 vs 수동 SOT / L-02 `--append-system-prompt` launcher / L-03 `SLASH_COMMAND_TOOL_CHAR_BUDGET` / L-04 prompt caching 5분 TTL

**Inter-teammate合의 10건** — §4.6에 통합. 핵심: A-06 단일 SOT (절대 기준 2) / A-07 결정론적 검증 게이트 L0 / A-08 Adversarial Review (@fact-checker) / A-09 AgenticWorkflow 패턴 직접 재사용 / A-10 Hybrid Retrieval 표준 (BM25 + Dense + HyDE).

**Inter-teammate 미해결 5건**:
- Q-1 EXAONE 라이선스 (Q-ο)
- Q-2 Playwright MCP 송신 정책 (Q-π)
- Q-3 자동 메모리 vs 수동 SOT (보조)
- Q-4 Wayback 활용 정책 (Q-μ)
- Q-5 자식 시스템 DNA 검증 W1-W8 (Q-ρ)

**핵심 종합 통찰 (verbatim, 모든 teammate 수렴)**: **"결정적 골격 + LLM 윤활"**.
- T2: PostToolUse blocking 불가 → 결정적 검증 필수
- T3: SOT 단일 쓰기 + L0 결정적 게이트
- T4: 결정적 매칭 우선, 로컬 LLM judge 보조
- T5: Huang/Stechly/Tyen — LLM 자기 평가 약점, 외부 진실 신호로 평가 강화

**Parking lot 51 raw → 38 카테고리 통합** (출처 [r02-CC-parking-lot.md]). Critical 5: U-01 도메인 / U-06 기존 코퍼스 / O-01 컴퓨팅 자원 / L-01 Q-λ / L-02 GMP 데이터 클라우드 전송.

---

## §2.3 코딩·구현 축 (r03 — coding-implementation-deepdive)

**라운드 메타** (출처 `_meta/manifest.yaml` round-03):
- **8 teammate 변형** (framework 5×2=10 sub-Branch 부분 채택 — 결합 4 + 도메인 임계 NEW 3 + 역방향 NEW 1). 변형 사유: `cross-cutting/framework-deviation.md` 박제
- 가정 축: r01 Branch B + r02 anchor② + r02 5축 결정 위에 *코드 수준 구현 패턴* 추가
- Open questions: 21 (이월 14 + 신규 6 + Q-λ)
- LOCAL-* 합산: ok 56 / partial 16 / blocked 9 (T8 갭 식별 부적용)

### §2.3.1 Teammate 1 — Workflow + Orchestration Architect (출처 [r03-T1])

**핵심 결론 (verbatim)**: "**workflow.md 혼합 권고**: 절차적 외부 셸(QA 답변 경로) + 선언적 `triggers.yaml` 내부(인입·cron). **오케스트레이션 혼합 권고**: 중앙형 Orchestrator 기본 + 배치 인입 시 Swarm. 단일 supervisor 질문 답변에는 분산 swarm 사용 금지(인용 출처 무결성 비복구 손실)."

**workflow.md 스타일 비교** (verbatim §1):

| 스타일 | 강점 | 한계 | 반증 사례 | LOCAL |
|---|---|---|---|---|
| 선언적 | tasks 레코드, 인터프리터 walk, `validate_workflow.py` 스키마 게이트 즉시 적용 | 표현 천장 낮음, 복잡 분기 시 nested `when:` 폭발 | "MFDS 2024-12 vs 2021-08 비교 + 재훈련 대상 추출" 류 다중 문서 추론·동적 재계획 | `LOCAL-OK` |
| 절차적 (현 default) | 가독, `(human)` 체크포인트·Verification 자연스럽게 인라인 | 30+ task 시 컨텍스트 폭발, pACS 자기평가 낙관화 | Dense Checkpoint Pattern 천장 신호 | `LOCAL-OK` |
| **혼합** | 답변=절차적 / 인입·cron=선언적 | 두 파일 정합성 부담 | — | `LOCAL-OK` |

**오케스트레이션 (verbatim §2)**:

| 패턴 | 강점 | 한계 | LOCAL |
|---|---|---|---|
| **중앙형 Orchestrator (기본)** | 단일 SOT 작성자(절대 기준 2 정합), 인용 출처 단일 진실 | Orchestrator 컨텍스트 병목 (긴 답변 스레드) | `LOCAL-OK` |
| 분산 Agent Swarm | 병렬 인입 가능 | **isolated context — mid-task P2P 불가, 결국 "병렬 + 중앙 조인"으로 축퇴 (N3-08)** | `LOCAL-OK` |
| **혼합 (권고)** | 답변=중앙, 배치 인입=Swarm | — | `LOCAL-OK` |

**권장 sub-agent 분배** (verbatim §2A):

| Agent | Owns | Write | LOCAL |
|---|---|---|---|
| @orchestrator | SOT state.yaml, routing | SOT 단일 작성자 | `LOCAL-OK` |
| @pdf-ingestor | indices/{doc_id}/pages.parquet | own dir | `LOCAL-OK` |
| @retriever | top-k {doc_id, page, bbox, score} | retrievals/{q_id}.json | `LOCAL-OK` |
| @citer | resolved citations + PNG 경로 | citations/{q_id}.json | `LOCAL-OK` |
| @drafter | answer.md | answers/{q_id}.md | `LOCAL-OK` |
| @web-researcher | 트렌드 | trends/YYYY-MM/*.md | `LOCAL-PARTIAL` |
| @reviewer + @fact-checker + @translator | 검증·번역 (기존 재사용) | review/fact/ko 보고서 | `LOCAL-OK` |

**로컬 실행 위험 (verbatim §3)**:
- @web-researcher 강제 `LOCAL-PARTIAL` — local-only 모드 toggle 필요
- 임베딩 모델 OpenAI/Voyage 사용 시 모든 질의가 LOCAL-PARTIAL화 → Setup Hook 검증 필수
- **Anthropic API 자체 `LOCAL-PARTIAL`** + 질문 텍스트 송출 미보호 (output_secret_filter는 출력만) — Q-σ 직결
- 페이지 PNG `file://` 링크 외부 공유 시 깨짐 → "package answer" zip 번들 필요

**Reverse Check (verbatim §4)**:
- Sub-agent 통신 천장 주장은 현재 구현 한정 (Anthropic 향후 변경 가능)
- workflow.md 스케일링 25-30 task 한계는 일화적 (OQ-09 측정 필요)
- 한국어 PDF (회전 stamp, 2단, 표) 처리 검증 미수행 → @pdf-ingestor probe 필요 (OQ-08)
- 미고려: 개정 추적, 질의 캐시, 컴플라이언스 immutable archive

### §2.3.2 Teammate 2 — Local RAG Specialist (출처 [r03-T2])

**핵심 결론 (verbatim)**: "**100% 로컬 RAG 스택 권고**: Docling+PyMuPDF / Tesseract+PaddleOCR(korean) / 계층형 청킹 / BGE-M3 / LanceDB / BGE-reranker-v2-m3. Bash CLI 호출이 Claude Code 통합으로 가장 깨끗 (MCP는 보류)."

**권장 스택** (verbatim §1, 모두 `LOCAL-OK`):

| 레이어 | 선택 | LOCAL |
|---|---|---|
| PDF 파싱 | **Docling** (주) + **PyMuPDF** (보조) | `LOCAL-OK` |
| OCR | **Tesseract 5** + **PaddleOCR korean_PP-OCRv3** | `LOCAL-OK` |
| 청킹 | **계층형 (장→조→항)** + 교차참조 anchor 보존 | `LOCAL-OK` |
| 임베딩 | **BGE-M3** (KO+EN, dense+sparse+ColBERT) | `LOCAL-OK` |
| 벡터DB | **LanceDB** (주) 또는 **Qdrant local** | `LOCAL-OK` |
| 리랭커 | **BGE-reranker-v2-m3** | `LOCAL-OK` |
| 스파스 융합 | BM25 (LanceDB FTS) + RRF | `LOCAL-OK` |
| 메타데이터 | YAML manifest `{jurisdiction, doc_id, version, effective_date, supersedes, language}` | `LOCAL-OK` |
| Claude 통합 | **Bash CLI** (`rag_query.py`) → JSON 반환 | `LOCAL-OK` |

**대안 비교 (verbatim §2 — `LOCAL-BLOCKED`)**:
- PDF 파싱 ❌: Adobe PDF Extract API
- 임베딩 ❌: OpenAI text-embedding-3-large, Voyage voyage-3
- 벡터DB ❌: Pinecone, Weaviate Cloud

**도메인 특화 Top 3 실패 모드** (verbatim §3):
1. **Cross-reference shattering** — "제5조의 규정에 따라" anchor 분리. Mitigation: 계층 청킹 + parent-document retrieval.
2. **Page-number drift** — 한국 부처 PDF 인쇄 페이지 vs PDF 페이지 인덱스 불일치. Mitigation: `pdf_page` + `printed_page` 둘 다 메타데이터; 인용 시 printed.
3. **Superseded-version contamination** — 개정 양쪽이 코퍼스에 공존. Mitigation: `effective_date` 필터 + 답변별 frozen snapshot ID.

### §2.3.3 Teammate 3 — Citation & Page-Capture Specialist (출처 [r03-T3])

**핵심 결론 (verbatim)**: "**캡처+링크+검증 스택**: PyMuPDF `get_pixmap(dpi=200)` PNG → `search_for(quote, quads=True)` 하이라이트 → `skim:///path#page=N` (Mac primary) + Chrome (대비) → SHA-256 + verbatim NFC 검증 + 시각 재독 sub-agent. **Preview.app은 `#page=` 무시 — Skim 또는 AppleScript 폴백 강제**."

**권장 스택** (verbatim §1):

| 영역 | 선택 | LOCAL |
|---|---|---|
| 캡처 | **PyMuPDF `get_pixmap(dpi=200)` PNG**, Korean 글리프 미렌더링 시 macOS Quartz `sips` 폴백 | `LOCAL-OK` |
| 하이라이트 | `search_for(quads=True)` → `add_highlight_annot`; 실패 시 stored bbox + `draw_rect` | `LOCAL-OK` |
| 링크 (Mac) | **Skim `skim:///path#page=N`** 1순위 / **Chrome `file://#page=N`** 2순위 | `LOCAL-PARTIAL` |
| 시각 검증 | 2-pass: PyMuPDF 텍스트 NFC + 이미지 재독 sub-agent | `LOCAL-PARTIAL` |
| 정규화 | NFC + 스마트 따옴표/리가처/NBSP 통일 | `LOCAL-OK` |

**뷰어별 `#page=N` 호환성** (verbatim):

| Viewer | 작동 | 비고 |
|---|---|---|
| Skim | ✓ | 권장 |
| Chrome | ✓ | PDFium |
| Firefox | ✓ | PDF.js |
| Safari | 부분 | `file://` cross-origin 차단 |
| **Preview.app** | **✗** | AppleScript 폴백 필요 |
| Adobe Acrobat | ✓ (CLI) | macOS post-2024 flaky |

**인용 레코드 스키마 (verbatim §2)** — `citation_id` / `doc_id` / `doc_path` / `doc_sha256` / `regulation_version` / `page` / `bbox` / `quoted_text_nfc` / `quoted_text_sha256` / `page_image_path` / `page_image_highlighted_path` / `open_url_skim` / `open_url_browser` / `verifier_status` / `verifier_log`

**Verifier loop (verbatim §3)**:
```
def verify_citation(c):
    assert sha256(c.doc_path) == c.doc_sha256                 # freshness
    assert nfc(c.quote) in nfc(page_text)                     # textual verbatim
    assert subagent_read_image(c.page_image_highlighted_path,
                               c.quoted_text_nfc) == "YES"    # visual second-pass
    return PASS
```

**알려진 실패 모드 7개** (verbatim §4):
1. Fabricated citations (GPT-4 의학 18%, Llama2 법률 88%, 인문 DOI 89%)
2. Verbatim-mismatch from quote normalization (NFC vs NFKC, 스마트 따옴표, 리가처, jamo, NBSP) — N3-10
3. Scanned/text-as-image PDFs — search_for 빈 결과; OCR 폴백
4. Preview.app `#page=` 무시 — N3-09
5. Cross-machine `file://` rot
6. Highlight on wrong occurrence (multiple hits)
7. Redactions visible (의도된 동작)

### §2.3.4 Teammate 4 — Skills/Hooks/Commands Developer (출처 [r03-T4])

**핵심 결론 (verbatim)**: "**전략: 범용(3.1) 최대화, 특화(3.2) 최소화.** 약 10개 재사용 컴포넌트 + 약 5개 QA 특화 오케스트레이션. 기존 인프라(@translator/@reviewer/@fact-checker, output_secret_filter, restore_context, save_context, block_destructive_commands, setup_init/maintenance)는 거의 그대로 재사용."

**재사용 매트릭스** (verbatim §1):

| 컴포넌트 | 재사용 수준 |
|---|---|
| @translator / @reviewer / @fact-checker | 완전 재사용 (glossary 확장만) |
| output_secret_filter / restore_context / save_context / block_destructive_commands | 완전 재사용 |
| setup_init / setup_maintenance | 완전 재사용 |
| workflow-generator skill | 부분 재사용 (확장) |

**신규 컴포넌트 (verbatim §2)**:

**Sub-agents (5)** — 모두 `LOCAL-OK` 또는 `LOCAL-PARTIAL`:
- @retriever (`LOCAL-OK`)
- @citer (`LOCAL-OK`)
- @qa-answerer (`LOCAL-OK`)
- @trend-scout (`LOCAL-PARTIAL`)
- @verifier (`LOCAL-OK`)

**Skills (4)**:
- `regulation-ingest` (PDF/URL 파싱 + metadata.yaml) — `LOCAL-OK`
- `citation-verify` (PreToolUse 결정적 인용 검증) — `LOCAL-OK`
- `evidence-bundle` (인용 footnote 집계) — `LOCAL-OK`
- `qa-domain-tuning` (glossary + taxonomy 주입) — `LOCAL-PARTIAL`

**Hooks (5)**:
- `citation_format_guard` PreToolUse Write (`LOCAL-OK`)
- `source_freeze_on_fetch` PostToolUse WebFetch (`LOCAL-OK`)
- `citation_audit_log` PostToolUse Bash (`LOCAL-OK`)
- `qa_pacs_mandatory` Stop (`LOCAL-OK`)
- `question_scope_guard` PreToolUse WebFetch (`LOCAL-OK`)

**Slash Commands (5)**:
- `/qa-ask` (`LOCAL-OK`)
- `/reg-ingest` (`LOCAL-OK`)
- `/trend-digest` (`LOCAL-PARTIAL`)
- `/verify-citation` (`LOCAL-OK`)
- `/show-sources` (`LOCAL-OK`)

**MCP Servers**:
- WebFetch (built-in): `LOCAL-BLOCKED` — cache-first + audit trail
- WebSearch (built-in): `LOCAL-PARTIAL` — 결과는 input, source of truth 아님
- (Custom) PDF parser MCP: `LOCAL-OK` 옵션
- (Custom) Regulatory taxonomy API: `LOCAL-BLOCKED` → 로컬 YAML 워크어라운드

**범용 vs 특화 결정**:

| 컴포넌트 | 결정 |
|---|---|
| @retriever / @citer / @verifier | 범용 (3.1) |
| regulation-ingest / citation-verify / evidence-bundle / domain-tuning | 범용 (3.1) |
| 모든 hooks | 범용 (3.1) |
| @trend-scout + /trend-digest | 범용 (3.1) |
| `/qa-ask` / `/reg-ingest` / `/trend-digest` 커맨드 | QA 특화 (3.2) |
| workflow-qa-citation.md | QA 특화 (3.2) |
| state.yaml (QA SOT) | QA 특화 (3.2) |

**QA 특화 위험 R1-R5** (verbatim §4):
1. R1 Citation Drift — source_freeze_on_fetch hook + @verifier
2. R2 Hallucinated Citations — citation_format_guard + @fact-checker
3. R3 Regulatory Update Misses — @trend-scout + manual quarterly
4. R4 Web Fetch Offline 깨짐 — cache-first
5. R5 Citation Traceability Loss — sources.yaml + citations.yaml + Orchestrator single writer

**즉시 빌드 로드맵 (Phase 3.1)**: 10개 — `.claude/agents/{retriever,citer,verifier}.md` + `.claude/skills/{regulation-ingest,citation-verify,evidence-bundle,domain-tuning}/` + `.claude/hooks/scripts/{citation_format_guard,source_freeze_on_fetch,citation_audit_log}.py`

**Phase 3.2 빌드**: 6개 — `.claude/commands/{qa-ask,reg-ingest,trend-digest}.md` + `workflow-qa-citation.md` + `.claude/state/qa-state.yaml` + glossary 확장

### §2.3.5 Teammate 5 — Verification & Quality Coder (출처 [r03-T5])

**핵심 결론 (verbatim)**: "**기존 4계층 게이트(L0/L1/L1.5/L2) + 5개 신규 검증기 결합**. 풀스택 답변당 40-60K 토큰 / 60-120초 — 비동기 참모 업무 허용. **녹색 뱃지 금지** — 증거 자체 노출이 사용자 보호 원칙."

**기존 검증기 재사용 매핑** (verbatim §1, 모두 직접 재사용):

| 자산 | 재사용 |
|---|---|
| L0 Anti-Skip / L1 Verification Gate / L1.5 pACS / L2 @reviewer | 직접 재사용 |
| @fact-checker | 확장 (web → 로컬 PDF 캐시 repoint) |
| validate_traceability.py CT1-CT5 | 직접 재사용 (`[trace:source-pdf:page-N:bbox-id]`) |
| validate_translation.py T1-T9 | 직접 재사용 |
| validate_retry_budget.py RB1-RB3 | 직접 재사용 |
| validate_domain_knowledge.py DK1-DK7 | 재사용 (CFR/ICH taxonomy 모델링) |
| output_secret_filter.py | 재사용 (PHI/PII 누출) |

**Strict vs Selective per task** (verbatim §2):

| Task | 모드 |
|---|---|
| 규제 인입 (parse+chunk+embed) | **Strict** (한 번 검증, 캐시) |
| Retrieval top-k | Selective (sample 1-in-N) |
| Answer drafting | Selective (pACS만) |
| Citation insertion | **Strict** |
| Citation verification (bbox→quote) | **Strict, 결정적** |
| Trend digest | Selective, downgraded |
| Translation to KO | Strict 구조적 + Selective 의미 |

**신규 검증기 5종** (verbatim §3):

| 검증기 | 패턴 | LOCAL |
|---|---|---|
| **A. Citation Faithfulness** | OCR(crop(page,bbox)) ≈ NFC(quote), Levenshtein≥0.97 | `LOCAL-OK` |
| **B. Source Existence** | SHA-256 매니페스트 일치 | `LOCAL-OK` |
| **C. Quote-in-Context** | ±2 문단 + 주장 → 부정 뒤집힘 검사 (다른 모델 권장) | `LOCAL-PARTIAL` |
| **D. Self-Consistency** | N=3 드래프트, citation Jaccard≥0.7 | `LOCAL-OK` |
| **E. Adversarial Reviewer** | reviewer.md + Citation Adversary lens, A(Attestability) 차원 | `LOCAL-OK` |

신규 스크립트 (3개): `validate_citations.py` (CF1-CF5), `validate_self_consistency.py`, `validate_source_cache.py` — `validate_traceability.py` 형태 그대로.

**비용·지연 (verbatim §4) — N3-14 박제**:

답변별: **40-60K tokens, 60-120s wall-clock**.
- 드래프트 4.5K
- self-consistency × 3 (4.5K × 3 = 13.5K)
- reviewer 13K
- quote-in-context (5 cites × 2.5K = 12.5K)
- 결정적 Python (Faithfulness + Existence): 0 tokens, 1-2s/citation

verifier-loop divergence는 **RB3 (max 10/15 ULW) 경계**. **소진 후 자동 PASS 금지** — 명시적 인간 escalation.

**규제 환각 패턴 8종** (verbatim §5):
1. 가짜 §번호 (21 CFR §211.196 - 실재 §211.194)
2. 올바른 문서·잘못된 §
3. Superseded 버전 (1998 vs 2024)
4. **verbatim-but-out-of-context** (오직 C만 잡음)
5. 부정 뒤집힘 (permitted unless → permitted if)
6. Cross-jurisdiction 혼동 (FDA vs EU GMP)
7. Composite citation (두 단락 결합)
8. Plausible-but-fictional 가이드라인 (ICH Q14 §3.2.1.7)

**문헌**: GPT-4o 19.9% 인용 fabrication / GPT-4 의학 18% / Llama2 법률 88% / 인문 DOI 89%.

**Reverse Check (verbatim §6)**:
- **상관 오류** — Quote-in-Context Verifier(C)와 answerer가 같은 모델 패밀리면 함께 fail. 다른 모델 패밀리(local Qwen/Llama) 권장 — N3-14
- **verbatim-but-misleading** — A는 trivially pass, C가 low recall이면 "verified" 뱃지가 거짓 안심 제공
- **Self-Consistency**는 진실 아닌 shared prior 보상
- **녹색 뱃지 금지** — 검증기별 결과 노출 (N3-13 박제)

### §2.3.6 Teammate 6 — State & Recovery Coder (출처 [r03-T6])

**핵심 결론 (verbatim)**: "**5 상태 면 분해 + 단일 작성자 규율 + 시점 재현 아카이브**. 기존 SOT 패턴 그대로 + SQLite 아카이브 + (옵션) LanceDB 벡터. 머신 스왑은 tar 번들 `LOCAL-OK`."

**5 상태 면 분해 (verbatim §1, N3-15 박제)** — 모두 `LOCAL-OK`:

| 면 | 저장 | 작성자 |
|---|---|---|
| Per-Q&A | JSON + 스냅샷 | Orchestrator only |
| Corpus Index | YAML + LanceDB | @corpus-updater 보고 → Orchestrator merge |
| Evidence Cache | SQLite (메타) + filesystem (PNG) | append-only logs per @verifier |
| Archive | SQLite + JSONL | append-only |
| Trend Digest | YAML rolling + SQLite analytics | 시간창 append |

**단일 작성자 규율** (verbatim §2):
```
@corpus-updater → reports → Orchestrator
@retriever → reports → Orchestrator
@verifier → append-only verification_log.jsonl → Orchestrator (sole merger)
@trend-scout → reports → Orchestrator
Orchestrator → SOT writes (10 tool calls마다 atomic merge)
```

기존 `save_context.py` (lines 35-80) **fcntl.flock 패턴 그대로 채택**.

**복구 시나리오 4종** (verbatim §3):

| Scenario | 메커니즘 |
|---|---|
| A. Context overflow + /clear | save_context (SessionEnd) → restore_context (SessionStart) → Read pointer. QA-specific 힌트 추가 |
| B. Corpus 업데이트 | point-in-time archive (`corpus_version_at_qa_time` + `archived_regulations_snapshot`) |
| C. Old citation 재검증 | qa_archive 쿼리 → cached PNG + @fact-checker |
| D. Mac 스왑 | `tar -czf qa_backup.tar.gz` → 동일 경로 복원, `LOCAL-OK` (N3-16 박제) |

**권장 저장소 구조 (verbatim §4)**:
```
├── state.yaml                    ← Orchestrator SOT (기존 패턴)
├── qa_archive.db                 ← SQLite: 역사적 Q&A + 증거 메타
├── .lancedb/                     ← (옵션) 벡터 인덱스
├── .claude/context-snapshots/    ← 세션 스냅샷 + Knowledge Archive (기존)
└── .claude/evidence/             ← Cached PNG (filesystem)
```

토큰 예산: 1000 Q&A ≈ 800KB 비압축, 스냅샷 압축 한도 내.

**Reverse Check (verbatim §5)**:
1. 백업/복원 `.sh` 스크립트 — 머신 스왑용
2. 우발적 SOT 손상 복구 — setup_maintenance.py 검증 hook 추가
3. 멀티-머신 sync — **단일 Mac 원칙, 수동 rsync** (N3-16 — LanceDB/SQLite-WAL 잠금 충돌 회피)
4. Evidence PNG retention 정책 — 90일 후 archive
5. Corpus 시맨틱 버전 (Q1-2026-update) — SHA-256 외 추가

### §2.3.7 Teammate 7 — Web Research Integrator (출처 [r03-T7])

**핵심 결론 (verbatim)**: "**4-Tier 적층 (Fast/Playwright/RSS/Wayback) + 스냅샷 트리플 (raw HTML + DOM + screenshot + sha256)**. 트렌드는 ≥3 corroborating + 명시적 synthesis 노트 강제. 단일 일화로 트렌드 단정 금지 (`claim_type: fact|trend` 필드 + ≥3 citation_id)."

**소스 분류 (verbatim §1)**:

| 클래스 | 예시 | 접근 | LOCAL |
|---|---|---|---|
| 규제 press/news | FDA news, MFDS 보도자료, EMA, PMDA | RSS + HTML 폴백 | `LOCAL-PARTIAL` |
| 규제 doc repos | FDA WL, Form 483, MFDS 행정처분 | HTML index + per-doc | `LOCAL-PARTIAL` / `LOCAL-BLOCKED` 페이월 |
| 가이던스 바디 | ICH, PIC/S, ISPE, WHO TRS | static PDF | `LOCAL-OK` |
| Peer-company | LinkedIn, press releases | LinkedIn `LOCAL-BLOCKED` | mixed |
| 한국 QA 커뮤니티 | Naver, brunch, KoNECT, KDRA | RSS + 도메인 검색 | `LOCAL-PARTIAL` |
| Professional forums | Reddit, ISPE, LinkedIn groups | Reddit JSON OK, LinkedIn ❌ | mixed |

**4-Tier 도구 추천 (verbatim §2)**:

| Tier | 도구 | LOCAL | 커버 |
|---|---|---|---|
| A | WebSearch (US-only) + WebFetch (auth 우회 불가, JS 미렌더링) | `LOCAL-PARTIAL` | ~70% |
| B | `@web-harvester` Playwright sub-agent (JS 렌더링, screenshot) | `LOCAL-OK` 하네스 / `LOCAL-PARTIAL` 콘텐츠 | JS sites |
| C | feedparser RSS pipeline (~20 큐레이션 feeds → JSONL inbox) | `LOCAL-OK` | 정기 source |
| D | Wayback `archive.org/save` 폴백 | `LOCAL-PARTIAL` | 링크 rot |

❌ 거부 (`LOCAL-BLOCKED`): Perplexity API, Tavily, Exa (cloud SaaS 벤더 lock-in).

**웹 인용 레코드 핵심 필드** (verbatim §3): `citation_id` / `claim` / `url` / `canonical_url` / `retrieved_at` / `fetcher` / `http_status` / `content_type` / **`snapshot: {raw_html_path, rendered_dom_path, screenshot_path, pdf_path, sha256}`** / `title` / `publisher` / `published_at` / `language` / `archive_url` / `robots_check` / `extraction_method` / `verifier_status`

**스냅샷 트리플 (N3-11 박제)**: JS 콘텐츠 + 변조 + 시각 분쟁 동시 방어.

**트렌드 Digest 파이프라인 (verbatim §4)**:
```python
sources → rss_pull / playwright_harvest → snapshot(html+dom+png+sha256)
       → minhash_dedupe → bertopic_cluster → claude_summarize(force_citation)
       → fact_check_subagent → write_digest("digests/YYYY-Wxx.md")
```

**스케줄링** (verbatim):
- `loop` skill — `LOCAL-OK` (dev iteration)
- `schedule` / CronCreate — `LOCAL-PARTIAL`
- **`launchd` → `claude --headless`** — `LOCAL-OK` (production)

**검증**: `validate_traceability.py` (CT1-CT5) 확장 — 모든 claim에 citation_id, snapshot.sha256 강제.

**실패 모드 6종 (verbatim §5)**:
1. Hallucinated URLs — fetched 200 status 강제
2. Stale pretraining override — `Use ONLY content from <fetched>...</fetched>`
3. JS-rendered 빈 결과 — heuristic 폴백 → Playwright
4. Robots/ToS 위반 — `robots_check` 필드, disallowed → manual paste
5. Snapshot rot — Wayback POST `save/<url>` 동시 호출
6. Korean source 번역 drift — @translator + glossary.yaml

**Trend ≠ Fact (N3-12 박제)**: 단일 FDA WL = fact (1 fetch, 1 citation). 트렌드 = ≥3 corroborating + synthesis. `claim_type` 필드 + ≥3 citation_id 강제.

### §2.3.8 Teammate 8 — Adversarial Coverage-Gap Auditor (출처 [r03-T8])

**핵심 결론 (verbatim)**: "**20개 갭 식별 + Top 5 가장 빠뜨릴 위험**. 모두 '결과물이 그럴듯해 보여서 잘못을 탐지 못 함' 패턴. PRD 미반영 시 시스템 출시 후 발각."

**갭 20개 (verbatim §1)** — 모두 PRD 섹션 매핑 박제:

**HIGH (7)**:

| ID | 갭 | LOCAL | PRD 섹션 |
|---|---|---|---|
| G1 | Anthropic API egress of confidential question text — Q-σ 직결 | `LOCAL-PARTIAL` | §Security/Data-Handling |
| G2 | 규제 PDF 라이선싱·재배포 (ISO/IEC/USP/ASTM/PIC/S 유료) | `LOCAL-OK` | §Corpus Governance |
| G3 | 규제 lifecycle + as-of date 산술 — Q-τ 직결 | — | §Knowledge-Base Schema |
| G4 | Authority hierarchy (statute > reg > guidance > FAQ) | — | §Answer Composition Rules |
| G5 | "I don't know" UX + 추상 계약 | — | §Failure Communication |
| G6 | Eval set / golden citation regression | — | §Quality Assurance & Eval |
| G7 | Bootstrap (Apple Silicon vs Intel, MPS, Homebrew, uv lockfile) | `LOCAL-OK` | §Operations/Bootstrap |

**MED (8)**:

| ID | 갭 | LOCAL | PRD 섹션 |
|---|---|---|---|
| G8 | 자원 천장 (16GB Mac choke) — Q-γ 직결 | `LOCAL-PARTIAL` | §Performance Budget |
| G9 | KO↔EN 다국어 roundtrip drift | — | §Multilingual Protocol |
| G10 | Stale-cache detection 신선도 프로브 | — | §Corpus Freshness |
| G11 | Per-query immutable trace + forensics | — | §Observability |
| G12 | 비용·할당량 verifier 루프 — Q-φ 직결 | — | §Cost Governance |
| G13 | 두 규정 충돌 명시화 | — | §Answer Composition Rules |
| G14 | Supervisor 피드백 캡처 | — | §Feedback Loop |
| G15 | 인바운드 채널 (Slack/Telegram/email 브리지 부재) — Q-υ 직결 | — | §UX Surface/Channels |

**LOW (5)**:

| ID | 갭 | LOCAL | PRD 섹션 |
|---|---|---|---|
| G16 | 백업·머신 스왑·멀티-Mac sync | `LOCAL-OK` | §Operations/Backup |
| G17 | PIPA/GDPR/HIPAA 컴플라이언스 | `LOCAL-PARTIAL` | §Compliance |
| G18 | pip install + MCP 공급망 (typo-squat) | — | §Supply-Chain Security |
| G19 | 답변 정식 기록물화 (PDF + hash + timestamp) — Q-χ 직결 | `LOCAL-OK` | §Output Artifacts |
| G20 | Timezone 규율 (KST vs corpus UTC) | — | §Knowledge-Base Schema |

**Top 5 가장 빠뜨릴 (verbatim §2)**:
1. **G1 API egress** — RAG 팀이 retrieval 보안만 생각, 프롬프트 송출 미보호. IT 감사 발각.
2. **G3 lifecycle/as-of date** — RAG 기본은 "latest text", QA는 회고적. 조용히 잘못된 정답.
3. **G4 authority hierarchy** — 코사인 유사도는 binding force 모름. 답변이 *그럴듯하게* 보임.
4. **G5 "I don't know" UX** — verifier 루프가 거부 대신 그럴듯한 인용 *제조*.
5. **G6 골든 eval set** — 코퍼스 업데이트 후 드리프트 정량화 불가능.

**횡단 우려 (verbatim §3)**:
- **Compliance × RAG × State × Observability** = G1+G2+G11+G17 → 단일 spine 필요
- **Temporal correctness × RAG × Citation × Verifier** = G3+G10+G20 → 동일 effective_date 필드 공유
- **Quality gates × Cost × Abstention** = G5+G12 → 같은 retry-budget 노브 양면, 한 메커니즘으로 통합
- **Multilingual × Citation × Authority** = G4+G9 → KO 구속력 EN 번역 시 authority rank 뒤집힘

**사용자 답변 필수 6개** (Q-α/σ/υ/τ/φ/χ로 매핑):
1. 산업 도메인 (pharma GMP / 의료기기 / 화장품 / 식품 / 반도체)
2. **InfoSec API 송출 승인 여부** (미승인 시 redactor 또는 로컬 LLM 필수)
3. 인바운드 채널 (Claude Code 직접 / Telegram-Slack 자동 응답)
4. 회고적 질의 필요 (lifecycle 태깅 hard requirement 결정)
5. 일/월 토큰·USD cap
6. PDF 정식 기록물화 의무

### §2.3.9 r03 Cross-cutting

**Self-validation 3-layer** — §6 누락 영역에 통합. 핵심: 8 teammate 변형의 framework deviation은 cross-cutting/framework-deviation.md에 박제.

**Framework deviation** (출처 [r03-CC-framework-deviation.md]):
- Framework 원본 5×2=10 sub-Branch → 본 라운드 8 teammate 변형
- T1 (결합 1.1+1.2+2.1+2.2), T2 (NEW 도메인), T3 (NEW 도메인), T4 (결합 3.1+3.2), T5 (결합 4.1+4.2), T6 (결합 5.1+5.2), T7 (NEW 도메인), T8 (NEW PHASE 4 분리)
- 변형의 영향: T1/T4/T5/T6 framework 매핑 정합 / T2/T3/T7/T8 framework 매핑 부재 → 종합 단계 추가 작업 또는 round-N에서 framework 원본 재실행

**사용자 권장 결정 (선택지 박제)**:

| 옵션 | 비용 | 영향 |
|---|---|---|
| **수용** (현 8 teammate 변형 유지) | 추가 비용 0 | 종합 단계 진입 가능 |
| **재실행** (framework 원본 5×2 = 10 sub-Branch) | round-04 트리거 + 5 teammate 추가 | framework 정합 확보 |
| **부분 재실행** (T2/T3/T7/T8을 framework Branch X.1+X.2로 재구성) | round-04 + 4 teammate 재실행 | 절충 |

**Inter-teammate 합의 10 / 충돌 8 / 미해결 15** — §4.6에 통합. 핵심 합의:
- AG-01 단일 작성자 SOT
- AG-02 인용 verbatim 비번역 원칙
- **AG-03 녹색 뱃지 금지 원칙** (N3-13)
- AG-04 시점 인식 코퍼스 (effective_date / supersedes / valid_from-to)
- AG-05 결정적 검증기 우선 + LLM 검증기 보조
- AG-06 기존 4계층 게이트 재사용
- AG-07 NFC 정규화 verbatim
- AG-08 Bash CLI > MCP for RAG 통합
- AG-09 Page-image evidence as primary
- AG-10 Trend ≠ Fact

**Parking lot 47 raw → 60 카테고리** (출처 [r03-CC-parking-lot.md]). P0 트리거 후보:
- 카테고리 G "로컬 LLM 폴백" (Ollama+Qwen2.5/Llama3 + 임베딩+리랭커) — Q-σ 미승인 답변 시 우선
- 카테고리 C "Golden eval set" — PRD 진입 전 별도 라운드 강력 권고
- 카테고리 D "InfoSec API 송출 승인 + 규제 PDF 라이선싱 registry" — 컴플라이언스 라운드 후보
- 카테고리 B "도메인 명확화" — 사용자 입력 라운드

---

## §2.4 외부 연동 축 (r04 — external-integration-deepdive)

**라운드 메타** (출처 `_meta/manifest.yaml` round-04):
- **8 teammate 변형** (framework 5×2=10 결합 4 + 도메인 임계 NEW 3 + 역방향 1) + **사용자 신규 anchor** (subscription-cli-only-for-openai-gemini)
- 가정 축: r01 Branch B + r02 anchor② + r03 8영역 코딩 + 4차 신규 anchor
- Sources: T1 25 / T2 12 / T3 16 / T4 12 / T5 38 / T6 8 / T7 8 / T8 0(갭) = 119 외부 인용
- Open questions: 30+ (이월 23 + 신규 9)
- LOCAL-* 합산: ok 90 / partial 29 / blocked 21 + ANCHOR-EXEMPT 2
- Retry incidents: 3 (T1·T5·T8 1차 launch 레이트리밋 → 2차 정상)

### §2.4.1 Teammate 1 — MCP Server Specialist (출처 [r04-T1])

**핵심 5가지 발견 (verbatim)**:
1. **공식 reference 7개로 축소** (2025-05-29 archive). 활성: filesystem / fetch / git / memory / sequential-thinking / time / Everything. 나머지(postgres·sqlite·github·slack·brave-search·puppeteer·gdrive·redis·gitlab·sentry)는 보안 보증 없음 → 직접 사용 금지 (N4-07).
2. **OpenAI/Gemini 구독 CLI 래핑 MCP는 사실상 부재** → 도메인 anchor와 충돌하는 community MCP 모두 `LOCAL-BLOCKED`. LLM-side 비평·검토는 Claude Code 내부 sub-agent로 라우팅.
3. **페이지 정확 인용 off-the-shelf MCP 없음** — `xraywu/mcp-pdf-extraction-server`, `pdf-reader-mcp` 모두 `(page, bbox)` provenance 미보존 → **커스텀 MCP 필수** (N4-09).
4. **Skim.app `skim://` URL scheme이 핵심 pivot point** — `skim:///abs#page=N&search=q` 단일 macOS-local primitive으로 인용 deep-link 해결 (N4-11).
5. **stdio MCP 알려진 운영 위험** (#15945, #35287, #40207, #44006) — 커스텀 서버는 5s 이내 initialize 응답 + 도구별 30s timeout + HTTP 전송 폴백 (N4-08).

**도메인 적합 MCP — 채택 vs 비채택**:

**채택 (project scope)**:
- `regulatory-pdf-citation` (custom Python FastMCP, **신규 개발 필수**) — `LOCAL-OK`
- `skim-deeplink` (custom, ~40 lines) — `LOCAL-OK`
- `playwright` (Microsoft 공식) — `LOCAL-PARTIAL`
- `openfda-mcp-server` (community, single-maintainer 감사 후) — `LOCAL-PARTIAL`
- `ecfr-mcp` (community) — `LOCAL-PARTIAL`
- `fetch` (Anthropic 공식, prompt-injection 경고) — `LOCAL-PARTIAL`

**비채택**:
- filesystem / git / time (Claude Code 내장과 중복)
- memory (단일 작성자 SOT 규율과 충돌)
- sequential-thinking (ULW로 대체)
- brave-search (free tier 폐기, $5/mo metered) — `LOCAL-BLOCKED`
- 모든 archived servers (보안 보증 없음)
- 모든 OpenAI/Gemini API-key 래핑 community MCP (anchor 위반) — `LOCAL-BLOCKED`

**커스텀 MCP `regulatory-pdf-citation` 인터페이스 (verbatim)**:
```python
list_regulatory_corpus() -> [{doc_id, source, title, version, path, sha256, page_count}]
get_pdf_pages(doc_id, page_start, page_end) -> {pages: [{page, text, blocks: [{bbox, text, font}]}]}
search_regulatory_text(query, sources?, doc_ids?, top_k=10) -> [{doc_id, page, snippet, score, bbox, skim_url, citation_string}]
cite(doc_id, page, quote?) -> CitationCard  # 환각 가드: edit-distance < 0.85 시 거부
```

리소스: `regdoc://{doc_id}/page/{page}` — Claude Code @-mention 가능

**LOCAL-* 카운트 (verbatim)**:
- ok: 11 (filesystem/git/memory/seq/time/playwright/zotero/PDF servers/regulatory-pdf-citation custom/skim-deeplink custom/Claude Code as MCP)
- partial: 5 (fetch/openfda/federal-register/ecfr/citecheck)
- blocked: 4 (brave-search 후 metered, OpenAI/Gemini API-key 래핑 community MCP, Apple Family Sharing 좌석)

### §2.4.2 Teammate 2 — Local Tool Integration Expert (출처 [r04-T2])

**환경 검증 (verbatim)**: macOS 26.2 Apple Silicon. Darwin 25.2.0, Build 25C56, `/opt/homebrew` 보틀 native arm64. SIP·Gatekeeper 활성. Intel은 `/usr/local`. `BREW_PREFIX="$(brew --prefix)"`로 portable 작성.

**Tool Inventory — Critical 등급 Top 10** (모두 `LOCAL-OK`):

| Tool | 버전 | Critical 사유 |
|---|---|---|
| **PyMuPDF (fitz)** | 1.26.5 | bbox-accurate 인용 + page→PNG 단일 API |
| **mupdf-tools (mutool)** | 1.27.2 | hook-side bbox 검증 (AGPL subprocess 패턴, 라이브러리 링크 회피) |
| **poppler (pdftotext -bbox-layout)** | 26.04 | audit-grade 교차 검증 |
| **ocrmypdf** | 17.4.2 | 스캔 KFDA/MFDS PDF 텍스트 레이어 추가 |
| **Apple Vision OCR (Shortcuts)** | macOS native | 80ms/page on M-series, Korean 우수 (N4-13) |
| **Skim.app + skimnotes** | 1.7.14 | `skim://` URL — macOS 유일 안정 per-page deep-link (N4-11) |
| **osascript** | preinstalled | Skim/Preview/Safari 제어 유일 경로 |
| **fswatch** | 1.19.1 | `/regulations/` watch (small/medium 코퍼스에 watchman 우위) |
| **launchd LaunchAgents** | preinstalled | 부팅 후 daemon 유지 — cron 비추 |
| **sqlite3 + sqlite-vec** | 3.43+ | 인용 인덱스 + 벡터 — 단일 파일 백업 |

**3개 검증된 파이프라인 (verbatim §2 코드 검증)**:
- **P1**: 규제 PDF → bbox + 하이라이트 PNG + Skim deep-link + skimnotes 사이드카 (원본 PDF 불변, chain-of-custody 보호)
- **P2**: fswatch + launchd → sha256 dedup → ocrmypdf 게이트 → JSONL trigger queue (Claude Code SessionStart hook 소비)
- **P3**: AppleScript + Preview.app fallback (`Cmd+Opt+G` 페이지 점프 + `screencapture -l <winID>` 윈도우 한정)

**Heavy vs Light 결정 매트릭스**:

| 차원 | Heavy 우승 | Light 우승 |
|---|---|---|
| Cold-start | — | <100ms vs 4-8s |
| bbox 정확도 | sub-pixel | word-level |
| Korean+Eng OCR | docling/marker > tesseract; Apple Vision tie | — |
| 결정성 (GMP audit) | 모델 버전 drift | brew 버전 pin |
| 디스크 | 6GB | 300MB |
| 토큰 비용 | 높음 (full md) | 낮음 (page+bbox+quote) |

**규칙**: Light는 Hooks(PostToolUse/Stop), Heavy는 사용자 시작 Bash 서브프로세스 (대화형 QA 리뷰 시).

**macOS 함정 Top 8 (verbatim)** — N4-19/N4-20 박제:
1. Homebrew 보틀 비-notarized → launchd 실행 시 `xattr -dr com.apple.quarantine` 필요
2. SIP-protected paths (`/System`, `/usr` 제외 `/usr/local`) write 금지 → `~/Library/Application Support/qa-cite/` 사용
3. **TCC permissions: AppleScript GUI 자동화는 Accessibility/Automation 권한 필요. launchd 데몬은 `errAEEventNotPermitted -1743`** (N4-20)
4. **Apple Silicon Rosetta**: `pdftk-java`(Temurin arm64) ✓, legacy `pdftk` C++ ✗, `pdf2htmlEX` 비호환 (N4-19)
5. Spotlight 인덱싱: `mdimport <dir>` + `mdfind -onlyin /regs '... cdw'`
6. **launchd: `KeepAlive: true` + `ThrottleInterval`, `LimitLoadToSessionType: Aqua` 필수** (N4-14)
7. 코드 서명: `codesign --options runtime` + `xcrun notarytool submit` (배포 시)
8. **PyMuPDF AGPL** (1.26): 상업 배포 시 라이선스 영향 → mutool subprocess 패턴 우회 (N4-12)

**LOCAL-* 카운트**: ok: 28 / partial: 3 (pdf2htmlEX deprecated / unstructured cloud-leak / launchd LaunchEvents 복잡) / blocked: 2 (cloud-only OCR Textract·Document AI / cloud-only LLM PDF tools LlamaParse·Reducto).

### §2.4.3 Teammate 3 — OpenAI Subscription CLI Specialist (출처 [r04-T3])

**TL;DR — 1개 PRIMARY · 0개 SECONDARY · 6개 BLOCKED** (verbatim):

| 경로 | LOCAL | 사용자 anchor 준수 | 권고 |
|---|---|---|---|
| **OpenAI Codex CLI** (`@openai/codex@0.125.0`, Apache-2.0) — Sign in with ChatGPT OAuth | `LOCAL-ANCHOR-EXEMPT` | ✅ ok-primary | **PRIMARY** |
| Codex CLI as MCP server (`codex mcp-server`) | `LOCAL-ANCHOR-EXEMPT` | ✅ | SECONDARY (stateful multi-turn) |
| `openai` SDK + API key | `LOCAL-BLOCKED` | ❌ anchor 위반 | BLOCKED |
| LangChain/LiteLLM/Instructor + API key | `LOCAL-BLOCKED` | ❌ | BLOCKED |
| Azure OpenAI | `LOCAL-BLOCKED` | ❌ 별도 billing | BLOCKED |
| `revChatGPT`/`acheong08`/cookie scraper | `LOCAL-BLOCKED` | ❌ ToS 위반 (계정 ban 위험) | BLOCKED |
| `CODEX_API_KEY` env path | `LOCAL-BLOCKED` | ❌ silent API billing 폴백 | BLOCKED env scrub |
| 다중 좌석 공유 / family sharing | `LOCAL-BLOCKED` | ❌ ToS 위반 | BLOCKED |

**Codex CLI 핵심 메커니즘 [verified-2026-04]** (verbatim):

**Install**: `npm install -g @openai/codex@0.125.0` 또는 `brew install --cask codex` 또는 GitHub releases binary.

**Auth (1회)**: `codex login` (브라우저 OAuth) 또는 `codex login --device-auth` (헤드리스 device-code). `codex login status` exit 0 검증.

**지원 plan**: Plus / Pro / Business / Edu / Enterprise (verbatim README).

**MFA**: 이메일/패스워드 ChatGPT는 강제. social-login은 inheritence.

**토큰 저장 (`~/.codex/config.toml`)** (verbatim):
- `cli_auth_credentials_store = "file"` → `~/.codex/auth.json` (mode 0600 plaintext)
- `cli_auth_credentials_store = "keyring"` → **macOS Keychain (권장, "Codex Auth" service)** (N4-03)
- `auto` → Keychain 우선 + file 폴백

**토큰 갱신**: 자동 (~10–30일 dormant 후 재로그인 필요, 명시 TTL 미공개). 비-TTY 환경에서 OAuth 갱신 불가 → 헤드리스 자동 재인증 *불가능*. — 2층위 §AUTH 약점 #1 직결.

**쿼터** (volatile, 2026-04 token-based pricing migration 진행, N4-35 박제):
- Plus: 5h당 15–80 메시지
- Pro 5x ($20): 80–400
- Pro 20x ($100, 2x 프로모 ~2026-05-31): 300–1600
- Business: 15–80
- Enterprise/Edu: credit-based

**도메인 권고**: vaccine/bio QA 멀티 에이전트 워크플로우 → **Pro 20x 최소** 필요.

**헤드리스 호출 표준 패턴 (verbatim)**:
```bash
codex exec \
  --model gpt-5.3-codex \
  --sandbox read-only \
  --skip-git-repo-check \
  --ephemeral \
  --json \
  --output-last-message /tmp/codex-final.txt \
  -c model_reasoning_effort=high \
  "..." \
  2>/dev/null
```

**TUI 호출 금지**: bare `codex` 명령은 real terminal 요구 — Claude Code Bash 환경 비호환.

**Failure Modes & Fallbacks** (verbatim):

| 실패 | 감지 | 폴백 |
|---|---|---|
| OAuth 토큰 만료 (>~30일 dormant) | exit≠0 + stderr "auth"/"login" | 사용자에게 [REAUTH NEEDED] surface, 워크플로우 정지 → 수동 `codex login` 후 재개 |
| 5h rate limit | `turn.failed` rate-limit | exponential backoff (15min→60min→4h) **OR** Claude-only 폴백 |
| 주간 쿼터 소진 | 5h 이후도 지속 rate-limit | hard fall back to Claude-only |
| 네트워크 다운 | JSONL 연결 에러 | 30s 후 1회 재시도 → Claude-only |
| 모델 deprecated | "model not found" | `developers.openai.com/codex/models` live list 조회, `config.toml` profile pin |
| schema 비준수 응답 | `turn.failed` schema-violation | `model_reasoning_effort=high` 1회 재시도 → free-form 후 Claude reparse |
| `codex exec` hang | JSONL 이벤트 >120s 부재 | Bash timeout 180000ms → SIGTERM → 폴백 |

**PRD 박제 11개 reflection** (verbatim §6):

§AUTH:
- PRD-AUTH-1: 설치 시 `codex login` 실행 (브라우저 + Plus/Pro/Business/Edu/Enterprise 좌석)
- PRD-AUTH-2: `cli_auth_credentials_store = "keyring"` 강제
- PRD-AUTH-3: `setup_init.py`가 `codex login status` exit 0 검증
- PRD-AUTH-4: `OPENAI_API_KEY`/`CODEX_API_KEY` 런타임 env에서 unset/block (Hook 강제) — N4-04

§RUN:
- PRD-RUN-1: `import openai` / `httpx → api.openai.com` / LangChain-OpenAI **전체 코드베이스 금지**
- PRD-RUN-2: 표준 호출 플래그 (위 §Headless)
- PRD-RUN-3: `gpt-5.3-codex` + `model_reasoning_effort=high` (regulatory-citation tasks)
- PRD-RUN-4: Bash timeout 180s

§SEC:
- PRD-SEC-1: `~/.codex/auth.json` + Keychain "Codex Auth" → `output_secret_filter.py` redaction (token shape: `eyJ…`-style JWT)
- PRD-SEC-2: `~/.codex/auth.json` → `security_sensitive_file_guard.py` 경고
- PRD-SEC-3: `block_destructive_commands.py`에 `cat ~/.codex/auth.json`, `codex logout` (사용자 명시 없는), `export OPENAI_API_KEY=`/`export CODEX_API_KEY=` 차단 — N4-06
- PRD-SEC-4: 단일 좌석 — 동시 호출 rate-limit 초과 금지, `auth.json` 공유 금지

§OBS:
- PRD-OBS-1: `query_workflow.py`가 Codex 호출 추적 (count/model/reasoning_effort/retry/rate-limit/Claude 폴백)
- PRD-OBS-2: L2 Calibration gate가 Codex 2차 의견 동의율을 pACS 신뢰도에 반영

### §2.4.4 Teammate 4 — Gemini Subscription CLI Specialist (출처 [r04-T4])

**TL;DR — 1개 PRIMARY · 6개 BLOCKED** (verbatim):

| 경로 | LOCAL | anchor 준수 | 권고 |
|---|---|---|---|
| **`@google/gemini-cli` — "Sign in with Google" OAuth** | `LOCAL-ANCHOR-EXEMPT` | ✅ ok-primary | **PRIMARY** |
| `gemini-cli` API Key 모드 (`GEMINI_API_KEY`) | `LOCAL-BLOCKED` | ❌ Gemini API billing | BLOCKED |
| `gemini-cli` Vertex AI 모드 (`GOOGLE_GENAI_USE_VERTEXAI=true`) | `LOCAL-BLOCKED` | ❌ 별도 Vertex billing | BLOCKED |
| `google-genai` Python SDK | `LOCAL-BLOCKED` | ❌ 직접 API billing | BLOCKED |
| Vertex AI service-account REST | `LOCAL-BLOCKED` | ❌ | BLOCKED |
| 제3자 OAuth 토큰 프록시 (OpenClaw 등) | `LOCAL-BLOCKED` | ❌ **Google ToS 명시 위반** ("violation … grounds for suspension or termination") | BLOCKED — N4-32 |
| 캐시된 OAuth 토큰 다른 binary 재사용 | `LOCAL-BLOCKED` | ❌ 같은 ToS 조항 | BLOCKED |

**Gemini CLI 핵심 메커니즘 (verbatim)**:

**Install**: `npm install -g @google/gemini-cli` (Node 20+ floor). `npx`/`brew`/`MacPorts` 대안.

**Auth (1회)**: env vars 모두 unset 후 `gemini` 실행 → "Login with Google" 메뉴 선택 → 브라우저 OAuth → 캐시.

**토큰 저장 (mixed 증거 — 공식 미문서화)**:
- 현대: macOS Keychain (`OAuthCredentialStorage` 사용 시)
- 폴백/legacy: `~/.gemini/tokens.json` (initOauthClient가 우선 검사 — 비공식 코드 리딩)
- 설정 (비밀 아님): `~/.gemini/settings.json`, optional `~/.gemini/.env`

**경고**: 토큰 경로는 *구현 상세이며 변경 가능*. 파싱·복사 금지. `gemini` 바이너리에게 관리 위임.

**재인증**: `~/.gemini/tokens.json` 삭제 + Keychain "Gemini CLI"/"Google OAuth Gemini" 항목 제거 후 재실행. 공식 `gemini auth logout` 미존재.

**Workspace 사용자**: `GOOGLE_CLOUD_PROJECT="..."` export 필요. 개인 Google AI Pro/Ultra는 자동 감지 (별도 export 불요).

**쿼터 매트릭스 (verified — N4-34)**:

| Auth | Tier | Daily | Per-min |
|---|---|---|---|
| Google account | Code Assist for Individuals (free) | **1,000** | **60** |
| Google account | **Google AI Pro** 구독 | **1,500** | ≥60 |
| Google account | **Google AI Ultra** 구독 | **2,000** | (미공개) |
| Workspace | Code Assist Standard | 1,500 | — |
| Workspace | Code Assist Enterprise | 2,000 | — |

GitHub issue #13222: Pro daily quota 20-30분 무거운 사용 시 hits ceiling. 쿼터 소진 시 HTTP 429 RESOURCE_EXHAUSTED.

**헤드리스 호출 표준 (verbatim)**:
```bash
unset GEMINI_API_KEY GOOGLE_API_KEY GOOGLE_GENAI_USE_VERTEXAI

cat /path/to/21CFR-part211.pdf | gemini \
  --model gemini-2.5-pro \
  --output-format json \
  --sandbox \
  -p "..."
```

**Critical**: `unset GEMINI_API_KEY GOOGLE_API_KEY` 미수행 시 silent API-key 모드 전환 → billing leak.

**Exit codes**: 0 success / 1 general/API failure / 42 input error / 53 turn-limit exceeded.

**도메인 가치 (vs Claude)**:

| 능력 | Gemini 우위 | Claude 우위 |
|---|---|---|
| 1M+ context | Tie (Claude Opus 4.7[1m]도 1M) | — |
| **Google Search grounding** | **명확 우위** (native `google_web_search` tool) | — |
| PDF multimodal | Slight edge (대형 100+ page PDF) | Tie |
| L2 적대적 리뷰 | 모델 다양성 우위 | reviewer.md sub-agent 존재 |
| 한↔영 번역 | 강함 | `@translator` sub-agent 존재 |
| 비용 (구독 모드) | **무료** (daily quota 한도 내) | 이미 유료 |

**3대 차별화** (도메인 채택 사유):
1. Google Search grounding (트렌드 답변)
2. 모델 다양성 L2 review
3. Claude 예산 빠듯 시 무료 quota 헤드룸

**Borderline ToS (PRD에 박제 필요, N4-33)**: "공식 `gemini` 바이너리를 Claude Code가 서브프로세스로 호출하는 것"은 *third-party software accessing OAuth token* 항에 해당 안함. 그러나 양측 ToS 어느 쪽도 "다른 LLM에 의한 invocation"을 명시 허용 안함 → **잔여 해석 위험** 박제 (Q-ω-A).

**PRD 박제 5개 reflection** (verbatim §6):
1. **§AUTH & Setup**: 1회 `npm install -g` + `gemini` Login with Google. 모든 호출 `unset GEMINI_API_KEY GOOGLE_API_KEY GOOGLE_GENAI_USE_VERTEXAI`. `/install`이 `gemini -p "ping" --output-format json` 검증.
2. **§Model Router**: 장-context (>500p PDF) primary Gemini Pro, fallback Claude. 트렌드/grounding primary Gemini (Claude 폴백 없음 — grounding 동등 안함). L2 review Gemini+Claude. 그 외 Claude.
3. **§Fallback Chain**: Gemini Pro → Gemini Flash (별도 quota pool) → Claude Opus 4.7[1m] → human escalation. 트리거: 429 / network / ToS.
4. **§Compliance / ToS**: 공식 `@google/gemini-cli` 바이너리만 호출. `~/.gemini/tokens.json` 추출 금지. OAuth 토큰 프록시 금지. 제3자 wrapper 금지.
5. **§Observability**: `stats.model`, `stats.tokens`, `stats.latency`를 SOT (`query_workflow.py`)에 기록 → quota burn-down 가시화.

### §2.4.5 Teammate 5 — Public Data Source Connector (출처 [r04-T5])

**핵심 발견 6가지 (verbatim)**:
1. **인용 인프라 ~70% 코퍼스에 강함**: eCFR, EUR-Lex, ICH, EMA EPAR, EudraLex, FDA Guidance, PubMed, ClinicalTrials.gov 모두 stable deep-link + `#page=N` 작동.
2. **2개 hard blocker**: USP-NF (paywalled), Ph.Eur. (2025-06부터 online-only 구독). user-supplied PDF가 first-class input 필요 — N4-16.
3. **Wayback Machine = 인용 보험 정책**: 모든 cited live URL을 retrieval 시점에 SPN 동기 호출로 영구 동결, SOT manifest에 wayback URL 페어 저장 — N4-15.
4. **로컬 캐시 fully achievable on Mac**: ~30–80 GB (Title-21 + EudraLex + ICH + FDA guidance + EMA EPAR vaccine subset).
5. **한국어 소스 추가 엔지니어링 필요**: encoding (CP949), hwp 파일, session state, CAPTCHA. `data.mfds.go.kr` OpenAPI 우회 (정형 데이터) — N4-18.
6. **`#page=N` 보편 지원**: browsers/Preview/Skim/Acrobat. public URL `…pdf#page=N` + 로컬 `skim://{abs-path}.pdf#page=N` 페어.

**Top 5 인용 Deep-Link 승자** (verbatim):
1. **eCFR** — `ecfr.gov/current/title-21/.../section-211.22` (paragraph 단위까지). 골드 스탠다드. — N4-17 (XML > HTML)
2. **EUR-Lex CELEX** — `legal-content/EN/TXT/?uri=CELEX:32001L0083`. 영구·canonical. `format=PDF` 옵션으로 PDF deep-link.
3. **ICH database** — `database.ich.org/sites/default/files/{guideline}.pdf#page=N`. filename에 revision (R1/R2) 박제.
4. **PubMed/PMC** — `pubmed.ncbi.nlm.nih.gov/{PMID}/`. 영구 식별자.
5. **Wayback Machine** — `web.archive.org/web/{timestamp}/{url}`. 인용 보험.

**Top 5 인용 통증점** (verbatim):
1. **USP-NF Online** — paywalled, session-bound URL, 공개 deep-link 없음. Workaround: user-supplied PDF + Skim 로컬 deep-link. (Q-ω-F)
2. **Ph. Eur. (EDQM)** — 2025-06부터 online-only 구독. 라이선스 redistribution 금지.
3. **MFDS Korean portals** — POST/session, encoding mix, hwp, CAPTCHA. 수동 mirror.
4. **PIC/S 회원 전용 annexes** — `docview/{id}` 불투명. title→id 매핑 필요.
5. **News paywalls (Endpoints, STAT+)** — 전문 로그인 필요. metadata + URL + access timestamp만 캐시.

**29개 소스 매트릭스 — 분류 요약** (verbatim, 각 LOCAL 태그 포함):

**A. US 규제 primary (5)**: openFDA(CC0, `LOCAL-OK`), eCFR(Public domain, `LOCAL-OK`), Regulations.gov(api.data.gov key, `LOCAL-OK`), FDA Guidance portal(scrape, `LOCAL-PARTIAL`), Drugs@FDA(scrape, `LOCAL-PARTIAL`).

**B. EU 규제 primary (4)**: EMA EPAR(scrape, `LOCAL-OK`), EUR-Lex(SPARQL, `LOCAL-OK`), EudraLex Vol 4(`LOCAL-OK`), EMA Open Data(CC-BY 4.0, `LOCAL-OK`).

**C. Korea 규제 (3)**: data.mfds.go.kr OpenAPI(KOGL Type 1, `LOCAL-OK`), nedrug.mfds.go.kr(scrape+CAPTCHA, `LOCAL-PARTIAL`), MFDS portal notices(`LOCAL-PARTIAL`).

**D. International standards (3)**: ICH (attribution, `LOCAL-OK`), PIC/S (copyright, `LOCAL-PARTIAL`), WHO TRS/PQ (CC-BY-NC-SA 3.0 IGO, `LOCAL-OK`).

**E. Pharmacopoeias (3)**: USP-NF Online (`LOCAL-BLOCKED`), Ph.Eur EDQM (`LOCAL-BLOCKED`), JP English (free PDF, `LOCAL-OK`).

**F. 산업 트렌드 (9)**: PubMed eutils(`LOCAL-OK` 무료 키), ClinicalTrials.gov v2(`LOCAL-OK` 키 불필요), Endpoints (freemium, `LOCAL-PARTIAL`), FierceBiotech RSS (`LOCAL-PARTIAL`), STAT (freemium, `LOCAL-PARTIAL`), PubChem (`LOCAL-OK`), ChEMBL (CC-BY-SA 3.0, `LOCAL-OK`), DrugBank (Open Data CC0/Full CC-BY-NC, `LOCAL-PARTIAL`), Wayback (`LOCAL-OK`).

**G. Korean industry (2)**: BRIC (copyright, `LOCAL-PARTIAL`), BioSpectator/HitNews (RSS where present, `LOCAL-PARTIAL`).

**권장 로컬 캐시 아키텍처 (verbatim, `LOCAL-OK`)**:
```
~/.bio_qa_cache/
├── manifest.sqlite            ← url, sha256, fetched_at, license_tag, wayback_url
├── ecfr/title-21/{part}/{section}.xml/.html
├── openfda/{endpoint}/{YYYYMM}.jsonl.gz
├── fda-guidance/{media_id}__{slug}.pdf
├── ema-epar/{EMEA-H-C-num}/epar.pdf
├── eudralex/vol4/{annex_n}__{rev_date}.pdf
├── eurlex/{CELEX}.html + .pdf
├── ich/{Q9-R1__2021-11-18}.pdf  ← filename = canonical citation key
├── pics/{PE-009-17}/{part,intro,annex}.pdf
├── who/trs/{volume}__{year}.pdf
├── pubmed/{PMID}.json + {PMC_id}.xml
├── clintrials/{NCT_id}.json
├── mfds/data-portal/{dataset_id}__{YYYYMMDD}.{json,csv}
├── wayback/{sha1(orig_url)}.txt
└── index/citations.duckdb
```

**갱신 주기**: openFDA weekly · eCFR/EudraLex/EPAR monthly · ICH/PIC/S/WHO quarterly · pharmacopoeias on-demand (user-supplied) · news headlines daily (RSS).

**라이선스 자동 전파**: 모든 답변 footer에 cited 소스의 license_tag 표시 (CC0/CC-BY/CC-BY-NC-SA/proprietary/user-supplied).

### §2.4.6 Teammate 6 — Data Flow Architect (출처 [r04-T6])

**5가지 핵심 결론 (verbatim)**:
1. **원자적 쓰기 idiom 코드베이스에 이미 존재** (`_context_lib.py:2257-2285`) — `atomic_write()` + `append_with_lock()` verbatim 재사용. 신규 발명 금지 — N4-23 박제.
2. **5 state surfaces SOT** (절대 기준 2 준수 + 쓰기 cadence별 분할). 단일 작성자 = Claude Code orchestrator — N4-21.
3. **Evidence chain = SQLite WAL + JSONL 미러**. SQLite는 joinable audit replay, JSONL은 crash-survivable append-only ground truth. Parquet/DuckDB는 parking-lot — N4-22.
4. **Real-time은 사용자 가시 latency에만** (Q&A inquiry, citation verifier, inbox arrival). 그 외 (corpus rebuild, RSS poll, delivery retry)는 launchd batch.
5. **로컬 viability**: ingest/retrieval/archive/evidence chain/audit replay 모두 `LOCAL-OK`. embeddings/notifications/regulatory feeds는 `LOCAL-PARTIAL`. 본 설계에 `LOCAL-BLOCKED` 없음.

**Real-time vs Batch 결정 매트릭스** (verbatim, 11 연산):

| 작업 | Mode | LOCAL |
|---|---|---|
| User Q&A | real-time | `LOCAL-OK` (모델 호출 partial) |
| 인박스 PDF 도착 (drag) | real-time (file-watch) | `LOCAL-OK` |
| Bulk 과거 PDF 인입 (1000s) | batch (launchctl) | `LOCAL-PARTIAL` |
| 규제 delta poll (FDA/EMA/MFDS RSS) | batch (cron 06:00/18:00 KST) | `LOCAL-PARTIAL` |
| EMA/FDA RSS push (SSE 지원 시) | real-time (long-lived) | `LOCAL-PARTIAL` |
| Embedding refresh (corpus rebuild) | batch (Sun 02:00) | `LOCAL-OK` or `PARTIAL` |
| Citation verifier | real-time (per citation) | `LOCAL-OK` |
| Audit archive write | real-time atomic | `LOCAL-OK` |
| Telegram/Gmail 알림 | real-time (best-effort) | `LOCAL-PARTIAL` |
| Audit replay | batch (manual) | `LOCAL-OK` |
| Telegram inbound (MCP) | real-time (stdio) | `LOCAL-PARTIAL` |

**APFS 원자적 쓰기 패턴 6 idiom (verbatim §3)**:

| 패턴 | 용도 | 코드 위치 |
|---|---|---|
| tempfile + fsync + rename + dir fsync | 단일 파일 atomic | `atomic_write.sh` (raw §3.1) |
| `cp -c` clonefile(2) | O(1) evidence freeze 스냅샷 | raw §3.2 |
| Python `fcntl.flock` | cross-process advisory lock | `_context_lib.py:2275-2285` |
| `shlock(1)` (Darwin) | 셸 atomic lockfile | raw §3.4 |
| `fswatch + mv -n` | 인박스 atomic 이동 | raw §3.5 |
| launchd LaunchAgent | 주기적 폴 (cron 비추) | raw §3.6 |

**SOT 5 surfaces — `~/qa/state.yaml`** (단일 작성자 = orchestrator, verbatim):

```yaml
schema_version: "2026-04-27"
question:
  active_qid, inbox, in_flight: {qid, text, received_at, source, status, model, retry_count}, completed_today
corpus:
  index_db, embedding_model, embedding_dim, doc_count, last_full_rebuild, last_incremental_add, pending_ingest, failed_ingest
evidence:
  chain_db, chain_count, last_appended_at, unverified_qids, reverification_queue
archive:
  root, layout, total_archived, outbox: {*_pending, *_delivered, *_dead_letter}, last_delivery_at
trend:
  feeds: {fda_drugs, ema_human, mfds_notice}: {url, etag, last_modified, last_polled_at, last_seen_guid, consecutive_failures}
  delta_queue
```

**5 surface 정당화 (verbatim, N4-21)**: 다른 쓰기 cadence → collapse 시 매 이벤트마다 거대 파일 exclusive lock → 분리는 surface별 독립 lock 가능.

**Evidence Chain SQLite DDL (WAL + JSONL 미러, N4-22)** — 5 테이블:
- `documents` — doc_sha256 (PK content-addressed), agency, doc_title, doc_version_tag, ingest_tool_ver
- `questions` — qid (PK), question_nfc, source_channel
- `answers` — qid (FK), primary_model + primary_model_ver, prompt_sha256, response_sha256, verifier_status (passed/failed/partial)
- `citations` — (qid, ordinal) UNIQUE, doc_sha256 (FK), page_number, bbox_*, quoted_text_nfc, quoted_text_sha256, page_image_path, page_highlighted_path, skim_deep_link, verifier_status (exact_match/nfc_match/failed)
- `model_invocations` — (qid, seq) UNIQUE, model_id, role, prompt_sha256, response_sha256, tool_calls_json

**왜 SQLite (Parquet/DuckDB 아님)**: write rate 낮음 (≤ 수천 답변/년), WAL은 concurrent reader + 1 writer trivial, macOS 내장, `cp -c` O(1) 스냅샷.

**JSONL 미러**: `evidence.jsonl` append-only with flock — sqlite 손상 시 ground truth 보존.

**Idempotency 키 (verbatim)**: 인입=`doc_sha256`, Q&A=`qid="Q-"+iso_date+"-"+sha256(question_nfc+received_at)[:8]`, Citations=`(qid, ordinal)`, Delivery=outbox filename `QID.json`.

### §2.4.7 Teammate 7 — Reliability & Fallback Engineer (출처 [r04-T7])

**핵심 원칙 (verbatim)**: "**Vaccine/bio QA에서 잘못된 답변은 답변 없음보다 나쁘다.** 인용·CFR section 번호·guidance ID·numeric spec에 닿는 모든 출력은 fail-fast 기본. Latency·UX·always-on은 *correctness*에 종속."

**심각도 분류 (verbatim)**:
- **HIGH**: 인용/규제 텍스트/수치 spec/배치 ref 손상 가능 → **fail-fast 강제**
- **MED**: UX 저하 / 트렌드 데이터 stale-but-directionally-correct → **graceful with banner**
- **LOW**: 포맷·링크·알림 시점 → **항상 graceful**

**Subscription-CLI 룰을 *런타임 강제* (Hard Constraint 3 메커니즘, N4-05)**:

`safe_codex.sh` / `safe_gemini.sh` 래퍼 동작 (verbatim):
- `OPENAI_API_KEY`/`GEMINI_API_KEY`/`GOOGLE_API_KEY` 환경변수 감지 → exit 2 거부
- CLI 미설치 → exit 10 (graceful skip → Claude-only)
- CLI auth 실패 (unauthorized/expired/revoked) → **exit 10 (DO NOT switch to API-key mode)**
- CLI rate-limit → exit 10
- Orchestrator는 exit 10 = "단계 skip + degradation banner + Claude-only 계속"으로 해석
- `block_destructive_commands.py` 확장: agent emit 시 `export OPENAI_API_KEY=`/`export CODEX_API_KEY=`/`export GEMINI_API_KEY=`/`export GOOGLE_API_KEY=` 패턴 차단 — N4-06

**`safe_codex.sh` (verbatim raw §3.7)**:
```bash
#!/usr/bin/env bash
set -uo pipefail
if [[ -n "${OPENAI_API_KEY:-}" ]]; then
  echo "REFUSE: OPENAI_API_KEY set — subscription-CLI mode required (anchor)" >&2
  exit 2
fi
if ! command -v codex >/dev/null; then
  echo "DEGRADE: codex not installed — fallback to Claude-only" >&2
  exit 10
fi
out=$(codex "$@" 2>&1); rc=$?
if [[ $rc -ne 0 ]]; then
  case "$out" in
    *"unauthorized"*|*"token expired"*|*"revoked"*)
      echo "DEGRADE: codex auth issue — DO NOT switch to API-key mode" >&2
      exit 10 ;;
    *"rate limit"*) exit 10 ;;
    *) exit 1 ;;
  esac
fi
echo "$out"
```

**`safe_gemini.sh`** (대칭): `GEMINI_API_KEY` / `GOOGLE_API_KEY` / `GOOGLE_GENAI_USE_VERTEXAI` 모두 점검. exit 2 (env 발견) / exit 10 (graceful) / exit 1 (other).

**통합별 전략 매트릭스 (verbatim §2)**:

| 통합 | 전략 | 심각도 | 예상 MTBF |
|---|---|---|---|
| pdftotext / pymupdf | **fail-fast** | HIGH | weeks |
| bbox / image crop | **fail-fast** | HIGH | days |
| sha256 source 검증 | **fail-fast** | HIGH | rare |
| OCR (신뢰도 < 80) | **fail-fast** | HIGH | per-doc |
| eCFR live | **graceful with freshness fail-fast** | HIGH | months |
| FDA/EMA/ICH live | **graceful + `[stale: <date>]` banner** | MED→HIGH | weeks |
| Wayback | **graceful (last-resort)** | MED | weeks |
| Codex CLI | **graceful → Claude-only** | MED | days–weeks |
| Gemini CLI | **graceful → Claude-only** | MED | days–weeks |
| PubMed/CT.gov | **graceful** | MED | months |
| Telegram/Gmail | **graceful (queue+retry)** | LOW | weeks |
| Local embedding | **fail-fast** | HIGH | months |
| FAISS index | **fail-fast + auto-rebuild offer** | HIGH | months |
| Disk space | **fail-fast pre-flight** | HIGH | per-disk |
| SOT file lock | **fail-fast with operator prompt** | MED | per-crash |

**원칙**: 인용 경로 = fail-fast / 보강 경로 = graceful + banner. **제3 카테고리 없음**.

**패턴 라이브러리 7개 (verbatim §3)**:
1. **Pre-flight health probe** — HIGH 실패 1+ 시 exit 2 (워크플로우 차단). MED 실패는 banner.
2. **Decorrelated jitter retry** (Marc Brooker AWS 2015): `sleep_n = min(cap, U(base, prev*3))`. attempts=5, base=1s, cap=60s. — N4-23
3. **Hystrix-style circuit breaker**: CLOSED→OPEN(after 5 fails in 60s)→HALF_OPEN(after 120s cooldown)→CLOSED. 파일 기반 state with flock. — N4-24
4. **Per-step + per-integration timeout budget** (Google SRE ch.22 deadline). ecfr_live=8s, codex=120s, gemini=180s. — N4-25
5. **Idempotency keys** (Stripe 2017): `sha256({integration, params})[:32]` → 캐시 폴더 `~/.cache/agentic/idem/`.
6. **Bulkhead semaphore** (Nygard *Release It!*): codex_cli=1, gemini_cli=1, ecfr_live=2, pubmed=3, pdf_extract=4.
7. **safe_codex.sh / safe_gemini.sh** — anchor 강제 래퍼.

**Top-10 작업별 폴백 체인 (verbatim §4)**:

| Op | 등급 | 마지막 단계 |
|---|---|---|
| 21 CFR 211.84 텍스트 | HIGH | **ABORT** (로컬→live→Wayback→manual PDF→거부) |
| ICH Q7 §5.40 wording | HIGH | **ABORT** |
| FDA WL "data integrity" | MED | "trend data unavailable" banner |
| 인용 paragraph bbox+image | HIGH | **ABORT** (pymupdf→pdfplumber→pdftotext→Tesseract OCR≥80→거부) |
| CFR section 존재 검증 | HIGH | "section not verified within 30-day window" |
| Gemini 장-context 2차 의견 | MED | **ABORT to Claude-only** (API 키 폴백 절대 금지) |
| Codex 적대적 비평 | MED | reviewer subagent → 단계 skip with banner |
| 트렌드 검색 mRNA platforms | MED | "training data only — flag for human review" |
| 내부 SOP 임베딩 retrieval | HIGH | **ABORT** (FAISS 손상 시 rebuild 제안 후 거부) |
| Telegram/Gmail 알림 | LOW | osascript notification → notifications.ndjson append |

**재해 복구 플레이북 6개 (verbatim §5)**:
- **DR-1 macOS 재부팅**: `_checkpoint.py` (atomic write JSON), SessionStart에 `[CHECKPOINT FOUND]` surface, HIGH 단계 sha256 verified는 재실행 금지
- **DR-2 APFS corruption / disk full**: pre-flight ≥5GB, mid-flight 60s 점검, ENOSPC fail-fast
- **DR-3 macOS sleep**: `caffeinate -i -s -t 7200`, scheduled은 launchd (cron 금지)
- **DR-4 네트워크 변경 (Wi-Fi/VPN)**: `route -n get default` 비교 → 모든 live-fetch breaker 30s preempt open + DNS re-resolve
- **DR-5 Claude Code crash**: 기존 `save_context.py`/`restore_context.py` 활용 + `checkpoint.json` 재개
- **DR-6 stale SOT lock**: PID alive 검증 + 사용자 prompt (silent steal 금지)

**Audit 요구사항 (verbatim §6)**:
- **Format**: NDJSON `~/.local/state/agentic/failures.ndjson`. Daily rotation, 365-day retention.
- **필드 (15개)**: ts(UTC ISO-8601), workflow_id, step, integration, severity, failure_mode, detection_signal, attempt, breaker_state_before/_after, fallback_taken, staleness_days, user_visible, outcome (answered_with_banner | refused | recovered), request_idem_key, source_sha256, operator_action.
- **Tripwire (구조상 불가)**: `severity=HIGH AND outcome=answered_with_banner` — 발견 시 reliability bug — N4-26
- **Hook 통합**:
  - PostToolUse: `failure_audit.py` (Bash/WebFetch/Edit/Write 종료+stderr → NDJSON)
  - Stop: `generate_context_summary.py` 확장 (Failure Summary 섹션 + tripwire flag)

### §2.4.8 Teammate 8 — Adversarial Coverage Auditor (출처 [r04-T8])

**사명 (verbatim)**: T1-T7이 외부 연동 축에서 *놓친 것*을 찾는다 (negative space).

**20개 누락 축 (verbatim §1)**:

**HIGH (6)**:
1. **OCR for scanned MFDS PDFs** — Apple Vision via Shortcuts / Tesseract `kor+eng`. 2015 이전 식약처 고시는 이미지-only.
2. **Korean MFDS 번역 파이프라인** — DeepL Pro web (Playwright MCP) / `deepl-cli` / Gemini CLI. 조항 번호 보존 필수.
3. **macOS Keychain 토큰 저장** — `security add-generic-password -s "claude-codex-token"`. `~/.codex/auth.json`/`~/.gemini/oauth_creds.json` plaintext 회피.
4. **Citation graph (ICH↔CFR↔EudraLex)** — SQLite recursive CTE / DuckDB. ICH Q9(R1) → 21 CFR 211.22 → EudraLex Vol 4 Annex 11 §4 chain은 컨설팅 deliverable.
5. **다중-버전 규정 diff** — git-lfs 스냅샷 + `git diff --word-diff` on CFR. eCFR `versioner/v1/versions/title-21.json` 역사 XML.
6. **21 CFR Part 11 §11.10(e) Audit Trail tamper-evidence** — hash chain (각 라인 = SHA256(prev_hash + payload)) 또는 sigstore/cosign — N4-27.

**MED (8)**: Calendar (EventKit/AppleScript) 규제 마감 추적, Zotero (`~/Zotero/zotero.sqlite` + Better BibTeX + `zotero://`), 약전 사용자 공급 PDF 라이브러리, pandoc DOCX with reference-doc, mermaid-cli 정적 SVG 사전 렌더, macOS TCC permissions, 특허 DB (Espacenet OPS 무료 / Google Patents Playwright / KIPRIS), 학회 proceedings (PDA TR / ISPE / BIO).

**LOW-MED (4)**: SEC EDGAR biopharma signals (`efts.sec.gov`, free, no auth), 임상시험 registries (CT.gov + EU CTR euclinicaltrials.eu + jRCT), iCloud Drive sync conflicts (`.icloud` placeholder), DST/timezone audit (UTC + IANA TZ).

**LOW (2)**: Voice dictation (whisper.cpp ggml-large-v3-turbo / macOS Speech via Shortcuts), 1Password (`op` CLI biometric) / Bitwarden (`bw` open-source).

**15개 사용자-임팩트 ranked Blind Spots** (verbatim §2):

**HIGH (7)**: 페이지 정확 인용 PyMuPDF 통합 글루 / eCFR XML over HTML / ICH guidelines PDF-only + version drift / MFDS Korean session cookies+KISA TLS / ChatGPT Plus seat 동시 1 세션 한도 / **Codex CLI ToS gray zone (Bash 호출 by other LLM)** — Q-ω-A / **Gemini free tier 60 req/min cap**.

**MED-HIGH (3)**: PII in adverse-event narratives (GDPR Art. 9, HIPAA Safe Harbor 18 식별자) — no teammate scrubs / git-lfs for regulation PDFs (5-50 MB, GitHub LFS 1 GB free quota → 자체 호스팅 Gitea+lfs-server) / MFDS data portal Korean encoding.

**MED (4)**: Notion MCP 3 req/sec rate-limit / Telegram 4096 char cap (document upload 50MB 또는 Telegraph) / Gmail OAuth scope creep (readonly vs modify) / Pandoc DOCX template fidelity (DOCPROPERTY 필드 strip).

**LOW-MED (1)**: Mermaid 정적 SVG 사전 렌더 (regulators 정적 다이어그램 기대).

**11개 사용자 결정 질문 — Q-ω-A~K로 박제** (B/H 결번):
- A: License 확약 (Bash 호출 ToS) → **P0**
- B: Multi-account (corp ChatGPT + corporate IT 정책) → P1
- C: PII 처리 default-on scrubber → P0
- D: Audit retention 기간 (FDA Part 11) → P0
- E: 내부 SOP 위치 (Notion/Confluence/SharePoint/PDF) → P1
- F: 약전 라이선스 좌석 (USP/Ph.Eur/JP) → P1
- G: 한국어 우선순위 (DeepL 즉시 / 공식 영문 대기) → P1
- H: 인용 provenance (local PDF+page+bbox vs URL) → P0 (자체 추가)
- I: 출력 매트릭스 (md/DOCX/PDF-A-3) → P2
- J: 구독 lapse 정책 → **P0**
- K: Apple Family Sharing — 개인/business 좌석 확인 → P1

**6개 예상 teammate 충돌 → PRD 해소 (verbatim §4)**:

| 충돌 | 해소 |
|---|---|
| MCP wrapper vs Bash for Codex/Gemini | **Bash 기본** (사용자 anchor 멘탈 모델 보존). MCP는 stateful 서비스만 |
| 규제 delta real-time vs batch | **하이브리드**: 매일 03:00 KST batch + 사용자 명시 refresh real-time |
| 인용 fail-fast vs graceful | **인용 콘텐츠는 fail-fast, 백그라운드 새로고침은 graceful** |
| MCP everything vs minimal | **MCP는 (a)stateful auth (b)bidirectional (c)official server 시만** |
| Sync vs async LLM | **Sync 기본**, 번역 batch >10건만 async |
| OCR always vs on-demand | **on-demand**: pdfplumber 신뢰도 < 임계 또는 garbage > 30% 시 발동 |

**12개 PRD Compliance Gap (verbatim §5)** — N4-27~N4-31 박제:
1. **21 CFR Part 11 §11.10(e) Audit Trail** — hash chain `audit-log.jsonl` (각 라인 prev_hash). Tamper-evident. — N4-27
2. **Part 11 §11.300 ID/Password Controls** — Keychain 관리/회전/철회 절차.
3. **GDPR Art. 25 Privacy by Design** — PII scrubber default-on. — N4-28
4. **GDPR Art. 30 Records of Processing** — `data-processing-register.md` (서비스/카테고리/lawful basis/retention). — N4-28
5. **ALCOA+** — Attributable/Legible/Contemporaneous/Original/Accurate + Complete/Consistent/Enduring/Available. 매 액션 actor+UTC ts+input/output hash. — N4-29
6. **Logging retention** — 7년 권장 (FDA biologics typical) — Q-ω-D 직결.
7. **Backup & DR** — iCloud Drive는 sanctioned regulated backup 아님 (Apple HIPAA BAA 미체결 for individual iCloud).
8. **Data residency** — 한국 client data → OpenAI/Google US infra 시 PIPA Art. 28-8 (cross-border consent) 적용 가능. 법무 flag. — N4-30
9. **Subprocessor disclosure** — OpenAI/Google/Anthropic은 subprocessor. 클라이언트 계약 disclosure 요구 가능.
10. **Reproducibility** — `codex --version`/`gemini --version` per-session audit log pin (모델/CLI 업데이트 = 출력 변경).
11. **Right to Erasure** — delete-by-subject 아키텍처.
12. **Source watermarking** — 약전 PDF 좌석별 워터마크 — 추출 텍스트 재배포 라이선스 위반 가능.

**결론 (verbatim)**: "**Orchestrator를 위한 bottom line**: Framework의 가장 큰 미해결 위험은 (1) 페이지 정확 인용 인프라 (PyMuPDF + git-lfs + hash chain), (2) Korean-source 파이프라인 (OCR + 번역 + provenance), (3) auth/credential hygiene (Keychain + TouchID + scope minimization), (4) Part 11 audit-trail integrity. T1-T7은 표면 커버; 위 4개가 load-bearing 갭."

### §2.4.9 r04 Cross-cutting

**Self-validation 3-layer** (출처 [r04-CC-self-validation-3layer.md], 본 §2.4.10·§6에 통합):
- 1층위: ✅ 통과 (8/8 teammate 범위 내, LOCAL 100% 부착, CLI-구독 준수 8/8)
- 2층위: ⚠️ 5개 약점 — Auth dormant 30일 / 인용 환각 / cross-integration rate-limit / 사용자 shell rc 오염 / 한국어 정책 미정
- 3층위: ⚠️ 10개 미커버 카테고리 (Claude 자체 rate limit / inbound 양방향 / 협업 도구 / 회사 시스템 / 자동화 도구 / 모니터링 / 비용 추적 / 모델 판올림 / CI/CD / DR) — §6에 통합

**Subscription-CLI Compliance Matrix** (출처 [r04-CC-subscription-cli-compliance-matrix.md] 본문 그대로 박제):

**Compliance level 정의**:
- `ok` — anchor 충족, BLOCKED 명시
- `ok-primary` — anchor 충족, primary path 정의 (Codex CLI / gemini-cli)
- `ok-enforcement` — anchor 런타임 강제 메커니즘 정의
- `ok-edge-case-survey` — anchor 경계 사례 식별
- `n/a` — anchor 무관 (LLM 호출 없음)

**8 teammate compliance level**:

| T | role | level | 역할 |
|---|---|---|---|
| T1 | mcp-server-specialist | **ok** | community MCP (OpenAI/Gemini API key 래핑) 모두 BLOCKED 박제 |
| T2 | local-tool-integration-expert | **n/a** | LLM 호출 안함 |
| T3 | openai-subscription-cli-specialist | **ok-primary** | Codex CLI Sign in with ChatGPT OAuth PRIMARY |
| T4 | gemini-subscription-cli-specialist | **ok-primary** | gemini-cli Login with Google OAuth PRIMARY |
| T5 | public-data-source-connector | **n/a** | LLM 호출 안함 |
| T6 | data-flow-architect | **ok** | model_invocations 테이블이 model_id + primary_model_ver 박제 |
| T7 | reliability-fallback-engineer | **ok-enforcement** | safe_codex.sh / safe_gemini.sh 정의 |
| T8 | adversarial-coverage-auditor | **ok-edge-case-survey** | lapse / multi-account / family-sharing / geo / ToS edge |

**BLOCKED 경로 통합 12개** (8 teammate 합산, 중복 제거):

**OpenAI 측 BLOCKED (T3 직접 + T1 간접)**:
- BLK-OAI-1: `openai` Python SDK with `OPENAI_API_KEY`
- BLK-OAI-2: `langchain-openai` / LiteLLM / Instructor
- BLK-OAI-3: Azure OpenAI (`AZURE_OPENAI_*`)
- BLK-OAI-4: `revChatGPT` / `acheong08/ChatGPT` / cookie-session scraper
- BLK-OAI-5: 계정 credential 공유 / 다중 좌석 재사용
- BLK-OAI-6: `CODEX_API_KEY` env path within Codex CLI
- BLK-OAI-7 (T1): OpenAI 래핑 community MCP

**Gemini/Google 측 BLOCKED (T4 직접 + T1 간접)**:
- BLK-GEM-1: `google-genai` Python SDK with `GOOGLE_API_KEY`
- BLK-GEM-2: Vertex AI Python SDK / `aiplatform` with service account
- BLK-GEM-3: 직접 REST `generativelanguage.googleapis.com` with API key
- BLK-GEM-4: `GEMINI_API_KEY` / `GOOGLE_API_KEY` / `GOOGLE_GENAI_USE_VERTEXAI=true` 환경변수
- BLK-GEM-5: 제3자 OAuth 토큰 프록시 (OpenClaw 등) — **Google ToS 명시 위반**
- BLK-GEM-6 (T1): Gemini 래핑 community MCP

**Hook 확장 권고 (T7 정의)** — 본 통합 §3.x·§5에 반영:
- `block_destructive_commands.py`: 5개 export 패턴 차단 추가 (exit 2)
- `output_secret_filter.py`: `~/.codex/auth.json` + Keychain "Codex Auth" + `~/.gemini/oauth_creds.json` 토큰 redaction
- `security_sensitive_file_guard.py`: 4개 디렉터리/파일 추가
- `setup_init.py`: 시스템 health check (codex login status / gemini ping / env var 미설정 / shell rc inspect)

**Token 저장 권고**:
- Codex CLI: `cli_auth_credentials_store = "keyring"` 강제. macOS Keychain "Codex Auth"
- Gemini CLI: 공식 미문서화. 추정 macOS Keychain (entry "Gemini CLI" / "Google OAuth Gemini") / legacy `~/.gemini/tokens.json`
- 양 토큰 파싱·복사·다른 binary 재사용 금지 (Google ToS 위반)

**전체 anchor 충족도 (verbatim §6)**:

| 차원 | 점수 | 근거 |
|---|---|---|
| Primary path 정의 | ✅ 100% | T3 (Codex), T4 (gemini-cli) — 둘 다 sanctioned OAuth |
| BLOCKED 경로 박제 | ✅ 100% | 12개 |
| 런타임 enforcement | ✅ 100% | T7 safe wrappers + Hook 확장 4종 |
| 토큰 저장 안전 | ⚠️ 90% | Codex Keychain 권고 — gemini-cli는 미문서화로 *추정* |
| 경계 사례 식별 | ✅ 100% | T8 4건 → Q-ω 박제 |
| Audit 추적성 | ✅ 100% | T6 model_invocations 테이블 + T7 failures.ndjson |
| 사용자 결정 의존 | ⚠️ 4건 미해결 | Q-ω-A·B·J·K (사용자 답변 후 closed) |

**전체 anchor 충족도**: **95%** (4 미해결 결정 변수 외).

**Inter-teammate 합의 15** (AL4-01~10 + AL4-11~15) / **충돌 10건 (intra-r04 inter-teammate)** / **미해결 17 (UN4-01~17)** — §4.4·§4.6에 통합.

**Parking lot 70 raw → 52 카테고리 통합** (출처 [r04-CC-parking-lot.md]) — 8 카테고리 (A MCP / B macOS / C 구독 CLI / D 공공 데이터 / E 데이터 흐름 / F 신뢰성 / G 사각지대 / H self-validation 미커버) — §6에 통합.

**Framework deviation** (출처 [r04-CC-framework-deviation.md]):
- Framework 원본 5×2=10 → 본 라운드 8 teammate 변형 (결합 4 + NEW 4)
- Retry incident 박제: T1·T5·T8 1차 launch 사용자 Anthropic Claude 계정 rate-limit (asia/seoul 02:40 reset) → 2차 정상. T8 1차 fact-checker subagent → 즉시 limit hit, 2차 general-purpose로 변경
- round-05+ 운영 권고: **2-wave 분할 launch** (Wave 1: T3+T4+T6+T7 / Wave 2: T1+T2+T5+T8) 또는 teammate 수 감축. fact-checker subagent → general-purpose 사용

---

# §3. 선택지 매트릭스 (LOCAL-* 태그 포함)

본 §3은 모든 선택지를 단일 매트릭스로 통합한다. 각 행에 LOCAL 태그·근거·출처·미해결 매핑 의무. **결론 단정 금지** — 옵션 간 우열은 사용자 결정 변수에 종속.

## §3.1 LLM 추론 경로 (Q-α / Q-λ / Q-σ 직결)

| 옵션 | LOCAL | 근거 | 미해결 |
|---|---|---|---|
| Claude Code Max (Anthropic API) | `LOCAL-PARTIAL` (Anthropic 추론) | r02-T1 11 기능 / r02-T3 ReAct·게이트 / 1M context | Q-λ ("추론까지 100% 로컬"이면 BLOCKED) / Q-σ (질문 텍스트 송출 InfoSec 승인) |
| **OpenAI Codex CLI** (Sign in with ChatGPT OAuth) | **`LOCAL-ANCHOR-EXEMPT`** | r04-T3 PRIMARY. 6 BLOCKED 박제. Pro 20x 권고 | Q-ω-A (License 확약) / Q-ω-J (구독 lapse) / 모델 deprecated |
| **gemini-cli** (Login with Google OAuth) | **`LOCAL-ANCHOR-EXEMPT`** | r04-T4 PRIMARY. 6 BLOCKED 박제. AI Pro 1.5k/day | Q-ω-A / Q-ω-J / Workspace `GOOGLE_CLOUD_PROJECT` |
| 로컬 LLM (Ollama+Qwen2.5/14B/Llama3 70B) — Q-σ 미승인 시 v2 | `LOCAL-OK` | r04-CC-parking G / r02-T4 §D / r01-T4 도구 호출 정확도 0.78-0.82 | Q-σ / Q-γ (하드웨어) / Q-ο (EXAONE 라이선스) |
| OpenAI API key 경로 | **`LOCAL-BLOCKED`** | r04 anchor 위반 (CF4-01 anchor 강화) | — |
| Gemini API key 경로 (Vertex 포함) | **`LOCAL-BLOCKED`** | r04 anchor 위반 | — |
| Azure OpenAI / 별도 billing | **`LOCAL-BLOCKED`** | r04-T3 BLK-OAI-3 | — |
| Cookie-session scraper (`revChatGPT` 등) | **`LOCAL-BLOCKED`** | r04-T3 BLK-OAI-4 ToS 위반, 계정 ban | — |
| 제3자 OAuth 토큰 프록시 (OpenClaw 등) | **`LOCAL-BLOCKED`** | r04-T4 BLK-GEM-5 Google ToS 명시 위반 | — |

## §3.2 Embedding 모델·위치

| 옵션 | LOCAL | 근거 |
|---|---|---|
| **BGE-M3** (KO+EN, dense+sparse+ColBERT, 8192 토큰) | `LOCAL-OK` (`LOCAL-PARTIAL` for download) | r02-T4 SOTA / r03-T2 권장 |
| multilingual-e5-large | `LOCAL-OK` | r02-T4 |
| KoE5 / KoSimCSE | `LOCAL-OK` | r02-T4 한국어 |
| Nomic-embed | `LOCAL-OK` | r02-T4 |
| OpenAI text-embedding-3-large | `LOCAL-BLOCKED` | r02-T4 / r03-T2 / r04 anchor — **CF4-02 anchor 강화 (round-05에서 명시 폐기 권고)** |
| Voyage AI / Cohere Embed / Pinecone | `LOCAL-BLOCKED` | r02-T4 |

**충돌 박제 (CF4-02 intra-r04)**: T6 distilled은 "로컬 BGE-M3 우선, OpenAI fallback 가능"을 잠시 권고. r04 anchor 강화로 fallback 폐기. **단 폐기 사유와 원래 근거(retrieval recall)는 보존** — round-05에서 명시 close.

## §3.3 PDF/OCR 스택

| 옵션 | LOCAL | 근거 |
|---|---|---|
| **PyMuPDF (fitz) 1.26** | `LOCAL-OK` | r02-T1 / r02-T4 / r03-T2·T3 / r04-T2. **AGPL 라이선스 영향 → mutool subprocess 패턴 우회** (N4-12) |
| **mupdf-tools (mutool)** | `LOCAL-OK` | r04-T2 hook-side bbox 검증 |
| **poppler (pdftotext -bbox-layout)** | `LOCAL-OK` | r02-T4 / r04-T2 |
| **Docling** | `LOCAL-OK` (모델 다운로드는 `LOCAL-PARTIAL`) | r02-T4 / r03-T2 권장 |
| pdfplumber | `LOCAL-OK` | r02-T4 |
| Marker / MinerU | `LOCAL-PARTIAL` (LayoutLM 모델 다운로드) | r02-T4 |
| GROBID (Docker) | `LOCAL-OK` | r02-T4 |
| **Tesseract 5** | `LOCAL-OK` | r02-T4 / r03-T2 |
| **PaddleOCR korean_PP-OCRv3** | `LOCAL-OK` (macOS 빌드 이슈) | r03-T2 / r02-T4 |
| **Apple Vision OCR (Shortcuts)** | `LOCAL-OK` (M-series 80ms/page) | r04-T2 N4-13 |
| EasyOCR / Surya | `LOCAL-OK` / `LOCAL-PARTIAL` | r02-T4 |
| **ocrmypdf** | `LOCAL-OK` | r04-T2 |
| Naver Clova OCR | **`LOCAL-BLOCKED`** | r02-T4 (한글 SOTA but 송출) |
| Google Vision OCR | **`LOCAL-BLOCKED`** | r02-T4 |
| AWS Textract / Document AI | **`LOCAL-BLOCKED`** | r02-T4 / r04-T2 |
| LlamaParse / Reducto | **`LOCAL-BLOCKED`** | r04-T2 cloud-only LLM PDF |

**HWP 폴백 체인 (S-04 박제)**: pyhwp → libreoffice headless → PyMuPDF 3단 폴백.

## §3.4 Vector DB

| 옵션 | LOCAL | 근거 |
|---|---|---|
| **LanceDB** | `LOCAL-OK` | r03-T2 권장 / r03-T6 옵션 |
| ChromaDB | `LOCAL-OK` | r02-T4 |
| Qdrant local | `LOCAL-OK` | r02-T4 / r03-T2 |
| FAISS | `LOCAL-OK` | r02-T4 |
| Milvus standalone (Docker) | `LOCAL-OK` | r02-T4 |
| Weaviate (Docker) | `LOCAL-OK` | r02-T4 |
| pgvector | `LOCAL-OK` | r02-T4 |
| **sqlite-vec** | `LOCAL-OK` | r04-T2 / r04-CC-parking B-4 (단일 파일 임베딩) |
| Pinecone | **`LOCAL-BLOCKED`** | r02-T4 / r03-T2 |
| Weaviate Cloud | **`LOCAL-BLOCKED`** | r03-T2 |

## §3.5 인용 deep-link / 페이지 캡처

| 옵션 | LOCAL | 근거 |
|---|---|---|
| **Skim.app `skim:///abs#page=N&search=q`** | `LOCAL-PARTIAL` (Mac primary) | r03-T3 / r04-T1 / r04-T2. **macOS 유일 안정 per-page deep-link** (N4-11) |
| Chrome `file://#page=N` | `LOCAL-PARTIAL` | r03-T3 (PDFium) |
| Firefox `file://#page=N` | `LOCAL-PARTIAL` | r03-T3 (PDF.js) |
| Safari `file://#page=N` | 부분 | r03-T3 (cross-origin 차단) |
| **Preview.app `#page=N`** | **✗ 미지원** | r03-T3 — AppleScript 폴백 필요 |
| Adobe Acrobat CLI | 부분 | r03-T3 (macOS post-2024 flaky) |
| Custom MCP `regulatory-pdf-citation` | `LOCAL-OK` | r04-T1 — **신규 개발 필수** (off-the-shelf MCP는 (page, bbox) provenance 미보존) |
| Custom MCP `skim-deeplink` (~40 lines) | `LOCAL-OK` | r04-T1 |

**Verifier loop (r03-T3 verbatim)** — `LOCAL-OK`:
1. SHA-256 매니페스트 일치 (freshness)
2. NFC verbatim quote in page text
3. Sub-agent visual second-pass (이미지 재독)

## §3.6 SOT 분리 (5 surfaces 물리 분리, N3-15·N4-21 박제)

| 면 | 저장 | 작성자 | LOCAL |
|---|---|---|---|
| Question (per-Q&A) | JSON + 스냅샷 | Orchestrator only | `LOCAL-OK` |
| Corpus Index | YAML + LanceDB | @corpus-updater 보고 → Orchestrator merge | `LOCAL-OK` |
| Evidence Cache | SQLite WAL (메타) + filesystem (PNG) + JSONL 미러 | append-only logs per @verifier | `LOCAL-OK` |
| Archive | SQLite + JSONL | append-only | `LOCAL-OK` |
| Trend Digest | YAML rolling + SQLite analytics | 시간창 append | `LOCAL-OK` |

**원칙**: 단일 작성자 (Orchestrator). Atomic write idiom = `_context_lib.py:2257-2285` 그대로 재사용 (절대 기준 2 정합).

## §3.7 Web Research 4-Tier (r03-T7 박제)

| Tier | 도구 | LOCAL | 커버 |
|---|---|---|---|
| A | WebSearch (US-only) + WebFetch | `LOCAL-PARTIAL` | ~70%. **WebSearch 미국 IP 제약 (N-02)** — 한국 사용자 우회 또는 MCP 대체 필수 |
| B | `@web-harvester` Playwright sub-agent | `LOCAL-OK` 하네스 / `LOCAL-PARTIAL` 콘텐츠 | JS sites |
| C | feedparser RSS pipeline | `LOCAL-OK` | 정기 source |
| D | Wayback `archive.org/save` 폴백 | `LOCAL-PARTIAL` | 링크 rot |
| 거부 | Perplexity API / Tavily / Exa / Brave Search MCP (paid) | **`LOCAL-BLOCKED`** | — |

**스냅샷 트리플 (N3-11)**: raw HTML + DOM + screenshot + sha256 동시 저장.

## §3.8 인바운드 채널 (Q-υ 미해결, G-15 N3-07)

| 옵션 | LOCAL | 근거 |
|---|---|---|
| 사용자가 직접 Claude Code에 입력 (default) | `LOCAL-OK` | 기본 |
| Telegram MCP inbound | `LOCAL-PARTIAL` (Telegram BotAPI) | r04-T6 §1 / r04-CC-parking H-3. 4096 char cap, document upload 50MB |
| Gmail MCP inbound | `LOCAL-PARTIAL` | r04-CC-parking H-4 |
| iMessage / SMS | 미정 | r04-T8 1줄 |
| Slack / Microsoft Teams | `LOCAL-PARTIAL` (corp infra) | r04-T8 |

## §3.9 약전 (Pharmacopoeia) — Q-ω-F 미해결

| 옵션 | LOCAL | 근거 |
|---|---|---|
| **USP-NF Online** | **`LOCAL-BLOCKED`** | r04-T5 paywalled, session-bound URL, 공개 deep-link 없음 |
| **Ph. Eur. (EDQM)** | **`LOCAL-BLOCKED`** | r04-T5 2025-06부터 online-only 구독, redistribution 금지 |
| JP English (free PDF) | `LOCAL-OK` | r04-T5 |
| **User-supplied PDF first-class input** (Skim 로컬 deep-link) | `LOCAL-OK` | r04-T5 권고 (N4-16) — Q-ω-F-4 |

## §3.10 Audit retention (Q-ω-D 미해결, CF4-07 직접 영향)

| 옵션 | 근거 |
|---|---|
| 365일 (NDJSON daily rotation) | r04-T7 §6 |
| 5년 | r04-T8 §5 #6 (옵션) |
| **7년** | r04-T8 §5 #6 — FDA biologics typical |
| 무기한 | r04-T8 §5 #6 (옵션) |

→ 사용자 결정 후 `failures.ndjson` retention policy + evidence_chain 보존 정책 결정.

## §3.11 Container/배포 — 단일 Mac 원칙 (N3-16)

| 옵션 | LOCAL | 근거 |
|---|---|---|
| **단일 Mac 운영** (현재 권고) | `LOCAL-OK` | r03-T6 N3-16 — LanceDB / SQLite-WAL lock 충돌 회피 |
| 멀티 Mac sync (수동 rsync) | `LOCAL-OK` | r03-T6 |
| Time Machine + tar 번들 | `LOCAL-OK` | r03-T6 / r04-T2 |
| iCloud Drive sync | `LOCAL-PARTIAL` | r04-T8 §5 #7 — Apple HIPAA BAA 미체결 (개인 iCloud) |
| CRDT (Yjs/Automerge) — multi-user concurrent SOT | 미정 | r04-CC-parking E-1 |

## §3.12 BLOCKED 12개 통합 매트릭스 (r04-CC-subscription-cli-compliance-matrix 본문 그대로)

본 매트릭스는 r04 사용자 anchor (subscription-cli-only) 충족을 위한 BLOCKED 경로 12개. PRD §AUTH/§RUN/§SEC에 직접 박제 의무.

**OpenAI 측 (7)**:
- BLK-OAI-1 ~ BLK-OAI-7 (위 §2.4.9 참조)

**Gemini/Google 측 (6)**:
- BLK-GEM-1 ~ BLK-GEM-6 (위 §2.4.9 참조)

## §3.13 LLM 비평·검토 위치 (CF4-09 intra-r04, T1·T3·T4 충돌 — 양립으로 해소)

| 옵션 | LOCAL | 근거 |
|---|---|---|
| Claude Code 내부 sub-agent (@reviewer / @fact-checker) | `LOCAL-OK` | r03-T4 / r03-T5 |
| Codex CLI 적대적 비평 | `LOCAL-ANCHOR-EXEMPT` | r04-T3 PRD-OBS-2 (L2 Calibration에 동의율 반영) |
| Gemini CLI 모델 다양성 review | `LOCAL-ANCHOR-EXEMPT` | r04-T4 (3대 차별화 #2) |
| **3-way model agreement (Claude+Codex+Gemini)** | `LOCAL-ANCHOR-EXEMPT` | r04-CC-parking F-4 — HIGH 인용에 ≥2-of-3 동의 강제 |

→ **둘 다 (model diversity)** 박제 — Claude reviewer + Codex (적대적 비평) + Gemini (long context 검증). 출처 [r04-CC-inter-teammate-questions.md] verbatim "L2 review는 Claude reviewer + Codex (model diversity) + Gemini (long context). T8 §4 #4 패턴". **(PRD §VERIFICATION 반영 권고는 §0.7-④ 사용자 결정 후 — synthesizer가 단정한 PRD 섹션 매핑은 §5.2 16-섹션 self-disclose에 박제 — 감사 §B-NEW-CONCLUSION-P1 (h))**.

## §3.14 검증 게이트 4계층 (AgenticWorkflow 패턴 직접 재사용 — AL-02·AL3-06·AG-06)

| 계층 | 정의 | 출처 | LOCAL |
|---|---|---|---|
| **L0 결정론적** | 인용 파일 존재 + 페이지 PNG sha256 + 하이퍼링크 well-formed | r02-T3 / r03-T5 / 본 프로젝트 `validate_pacs.py` 등 | `LOCAL-OK` |
| **L1 의미론** | 답변 각 주장이 인용 페이지 본문에 존재 (LLM 자기 검증) | r02-T3 | `LOCAL-PARTIAL` |
| **L1.5 pACS** | F(Factual) / C(Citation) / L(Link) 3차원 min(), RED(<50) 차단 | r02-T3 / 본 프로젝트 `validate_pacs.py` | `LOCAL-PARTIAL` |
| **L2 Adversarial** | @fact-checker (claim-by-claim, isolation worktree) + @reviewer + Codex/Gemini 2차 의견 | r02-T3 / r03-T5 / r04-T3·T4 | `LOCAL-ANCHOR-EXEMPT` (Codex/Gemini 시) |

**5 신규 검증기 (r03-T5)**:
- A. Citation Faithfulness (`LOCAL-OK`)
- B. Source Existence (SHA-256, `LOCAL-OK`)
- C. Quote-in-Context (다른 모델 패밀리 권장, `LOCAL-PARTIAL`)
- D. Self-Consistency (N=3, `LOCAL-OK`)
- E. Adversarial Reviewer (`LOCAL-OK`)

**비용 (r03-T5)**: 답변당 40-60K tokens / 60-120s. RB3 (max 10/15 ULW) 경계. **소진 후 자동 PASS 금지**.

## §3.15 LOCAL 태그 매트릭스 — 25 raw 합산 (`_meta/manifest.yaml` 박제)

| 라운드 | Teammate | LOCAL-OK | LOCAL-PARTIAL | LOCAL-BLOCKED | conflict |
|---|---|---|---|---|---|
| r01 | T1 Workflow Architect | — | — | — | true |
| r01 | T2 Scenario Explorer | — | — | — | true |
| r01 | T3 Operator Analyst | — | — | — | true |
| r01 | T4 Sustainability | — | — | — | true |
| r02 | T1 Platform Capability | 6 | 4 | 2 | true |
| r02 | T2 Configuration Architect | 8 | 5 | 1 | true |
| r02 | T3 Orchestration Engineer | 9 | 4 | 0 | true |
| r02 | T4 Integration Specialist | 25 | 12 | 10 | true |
| r02 | T5 Theory Foundation | 16 | 7 | 2 | true |
| r03 | T1 Workflow+Orch | 10 | 3 | 0 | true |
| r03 | T2 Local RAG | 12 | 0 | 4 | true |
| r03 | T3 Citation+Capture | 8 | 3 | 0 | true |
| r03 | T4 Skills/Hooks | 12 | 3 | 2 | true |
| r03 | T5 Verification | 5 | 1 | 0 | true |
| r03 | T6 State+Recovery | 6 | 0 | 0 | false |
| r03 | T7 Web Research | 3 | 6 | 3 | true |
| r03 | T8 Adversarial | 0 | 0 | 0 | true (갭 식별 부적용) |
| r04 | T1 MCP | 11 | 5 | 4 | true |
| r04 | T2 Local Tool | 28 | 3 | 2 | false |
| r04 | T3 OpenAI Codex CLI | 2 | 0 | 6 | false (anchor-exempt PRIMARY) |
| r04 | T4 gemini-cli | 1 | 1 | 6 | false (anchor-exempt PRIMARY) |
| r04 | T5 Public Data Source | 17 | 9 | 3 | true |
| r04 | T6 Data Flow | 14 | 5 | 0 | false |
| r04 | T7 Reliability | 17 | 6 | 0 | false |
| r04 | T8 Adversarial | 0 | 0 | 0 | true (갭 식별 부적용) |
| **누적** | | **~218** | **~78** | **~36** | 23/25 conflict |

**conflict 분석**: 25 raw 중 23개 `local-execution-conflict: true` (T6 r03 / T2·T3·T4·T6·T7 r04만 false). 모든 conflict는 식별 목적이며 권고에서 강제 배제. r04 T3·T4는 anchor-exempt이므로 false (사용자 명시 결정).

## §3.16 운영 실패 Fallback 매트릭스 (2026-04-29 적대적 성찰 — A-4 / A-5 / A-8 해소)

> **본 §3.16의 위치**: 적대적 에이전트 A(운영 실패 전문가)가 식별한 *방어 불가* 3축 — (1) 네트워크 단절(B16 / A-4 Critical) / (2) 자동 구현 도중 자원 고갈(A-5 BLOCKER) / (3) 자식 시스템 첫 부팅 실패(A-8 BLOCKER) — 의 옵션 매트릭스. 현 §3.6(SOT) / §3.11(단일 Mac) / §6.8.2(자식 격리) / §6.7.2 B16에 cross-ref. **결론 단정 회피** — 옵션·근거·LOCAL·미해결만.
>
> **단정 회피 self-disclose**: 본 §3.16의 옵션은 *후보 박제*. 사용자 결정 변수 V-Iso-1~4 / V-UX-1~4 / Q-ω-J / Q-σ 답변 후 *권고 단정*은 별도 turn.

### §3.16.1 네트워크 단절 시 답변 fallback (B16 / A-4 해소)

**상황**: 사용자 비행기·휴가·VPN 단절 시 eCFR / openFDA / EMA EPAR / WebSearch / Wayback / Codex CLI / gemini-cli 모두 호출 불가. 현 시스템은 인용 fail-fast(CF4-03) → *답변 거부만 가능*. 사용자 ★ 절대 목표("개인 참모") 가치 0.

| 옵션 | LOCAL | 근거 | 미해결 |
|---|---|---|---|
| **N-1** RAG-only mode (로컬 코퍼스만) — 외부 호출 차단, 로컬 PDF·약전 사용자 supplied만 사용 | `LOCAL-OK` | r01-T3 (i) 1줄 박제 + §3.9 user-supplied PDF first-class | Q-σ (Anthropic API egress 자체가 외부) — Anthropic 호출도 차단 시 v2 로컬 LLM 필수 |
| **N-2** Hybrid degradation — Anthropic 호출은 유지(질문·답변만), 외부 데이터 소스만 차단 | `LOCAL-PARTIAL` | r02 anchor② 일부 위반 가능 (Q-λ 결정 종속) | Q-λ "데이터·코퍼스만 vs 추론까지 100% 로컬" |
| **N-3** Full-offline — 모든 외부 호출 차단 (Anthropic 포함). 로컬 LLM(Ollama+Qwen2.5/14B) 폴백 | `LOCAL-OK` | r04-CC-parking G + r02-T4 §D + r01-T4 도구 호출 정확도 0.78-0.82 | Q-γ (하드웨어) / Q-ο (EXAONE 라이선스) / Q-σ |
| **N-4** Fail-fast (현 기본) — 답변 거부 + banner | `LOCAL-OK` | CF4-03 인용 fail-fast 박제 | 사용자 ★ 절대 목표 가치 0 — 단순 운영 시 |
| **N-5** 사용자 매번 결정 (interactive) | `LOCAL-OK` | Q-ω-G 패턴 동일 | 코드 무능 사용자 부담 |

**연쇄 종속**: V-UX-3 ((human) 응답 정책)이 (a) 모두 autopilot이면 N-1·N-3·N-4 자동 결정 정책 필요 / (b) critical만 사용자 응답이면 *단절을 critical로 분류*하는 트리거 필요 / (c) 모두 사용자 응답이면 N-5 default.

### §3.16.2 자동 구현 도중 자원 고갈 시 resume·rollback 정책 (A-5 해소)

**상황**: 30+ 컴포넌트 자동 구현 도중 디스크 풀 / 메모리 OOM / Anthropic API rate limit / Codex Pro 5h burn-down → *부분 완성 상태 영구 정체*. 현 박제는 §5.2 §12 OPS pre-flight + r04-T7 timeout budget *조사 단계만*.

| 옵션 | LOCAL | 근거 | 미해결 |
|---|---|---|---|
| **R-1** prompt-runner state.json 결정론적 resume — `/resume-prompts` 호출 시 마지막 성공 NNN.txt부터 재개 | `LOCAL-OK` | §6.8.1 I-2 + 부모 prompt-runner 직접 재사용 | V-3 재시작 전략 (a) 채택 시 |
| **R-2** workflow.md SOT(state.yaml) + restore_context.py 의존 — SessionStart 시 마지막 단계부터 재개 | `LOCAL-OK` (확률적) | §6.8.3 자동 구현 재개 가능성 검토 표 + restore_context.py | V-3 (b) 채택 시 — 확률적 (LLM 재해석) |
| **R-3** 두 메커니즘 병렬 운영 (이중화) | `LOCAL-OK` | V-3 (c) | 동기화 비용 — state.json + state.yaml 충돌 가능 |
| **R-4** Pre-flight 강화 — 디스크 풀·메모리·rate limit·구독 burn-down 사전 검증 + 임계 미달 시 자동 구현 진입 자체 차단 | `LOCAL-OK` | §5.2 §12 OPS + r04-T7 §6 timeout budget + N4-25 | 임계값 결정 (V-Reflect-3 trigger) |
| **R-5** Partial-success 박제 — 부분 완성 상태를 evidence chain SQLite WAL에 박제 + 사용자 manual rollback 가능 | `LOCAL-OK` | §3.6 evidence chain DDL + r04-T6 N4-22 | rollback granularity 미정 |
| **R-6** Chunked checkpoint — V-2 청크 경계마다 git commit + tar 번들 (`commit/setup → commit/skeleton → ...`) | `LOCAL-OK` | r03-T6 머신 스왑 tar 번들 N3-16 | V-Iso-4 (자식 git 관리) 종속 |

**연쇄 종속**: V-1·V-2·V-3 (자동 구현 명령·청크·resume)와 직결. V-Reflect-3 (B3·B10·B14 추가 teammate) 결정 시 본 §3.16.2 권고 단정 가능.

### §3.16.3 자식 시스템 첫 부팅 실패 시 복구 시나리오 (A-8 / B6 해소)

**상황**: V-Iso-1~4 결정 후에도 첫 mkdir / symlink / 자산 복사 / hook 등록 / MCP install / launchd 등록 시 실패 가능. 각 옵션의 *실패 모드 분기*는 §6.8.2 5 옵션 비교 매트릭스에 *부재*. 코드 무능 사용자가 *어디부터 다시 시도*해야 하는지 미박제.

**5 옵션별 실패 모드 분기**:

| V-Iso-1·2 옵션 | 실패 모드 | 복구 시나리오 (제안) | LOCAL |
|---|---|---|---|
| **(a) sub-folder `qa-system/`** | 부모 setup_init이 sub-folder state.yaml 미검출 → 검증 우회 / 부모 hook이 자식에 자동 작동 → 부모 work_log.jsonl 오염 | (1) 부모 hook 일시 비활성 (settings.json `disable_for_paths`) (2) sub-folder 검증 우회 fix (3) 부모 work_log 자식 데이터 분리 | `LOCAL-OK` |
| **(b) symlink** | `$CLAUDE_PROJECT_DIR` 해석 실패 / macOS realpath 따라 OS 의존 / 부모 hook 변경 시 자동 영향 | (1) symlink 깨짐 검증 → 자동 재생성 (2) realpath 실측 후 absolute path fallback (3) 부모 hook 버전 핀 박제 | `LOCAL-OK` |
| **(c) 별도 디렉터리 + 복사** | 자산 복사 누락 (hook scripts 변경 후 sync 안 됨) / parent_genome.version drift | (1) `update-from-parent` 슬래시 명령 (V-Iso-3 (b)) 자동 호출 (2) version drift 검증 → diff + 사용자 confirm (3) 핵심 자산만 검증(W1-W8) — §0.10 cross-ref | `LOCAL-OK` |
| **(d) git worktree** | 부모 main hook이 worktree에서 작동 / git tracked conflict | (1) worktree 별도 settings.json (2) `.gitignore` 패턴 명시 (3) conflict 시 자식 우선 정책 | `LOCAL-OK` |
| **(e) in-place transformation** | 부모 메타성 상실 / soul.md §0 위반 | **권장 안 됨** — 옵션 박제만 | `LOCAL-OK` (위치 차원만) |

**컴포넌트별 실패 분기**:

| 컴포넌트 | 실패 모드 | 복구 |
|---|---|---|
| **mkdir** (V-Iso-1) | 권한 부재 / 디스크 풀 / 경로 충돌 | pre-flight `test -w` + sudo 회피 + 사용자 경로 재선택 |
| **자산 복사·symlink** (V-Iso-2) | source 파일 누락 / target 권한 부재 / symlink 순환 | parent integrity 검증 (`shasum`) + target 권한 자동 설정 |
| **hook 등록** | settings.json 파싱 실패 / hook 스크립트 syntax 오류 | jq schema 검증 + Python `py_compile` pre-flight |
| **MCP install** | npm/uv 의존성 충돌 / MCP server 등록 실패 | `claude mcp list` 검증 + lockfile 핀 |
| **launchd 등록** | sudo 권한 부재 / `LimitLoadToSessionType: Aqua` 누락(N4-14) | LaunchAgent 사용자 영역 + Aqua 명시 박제 |
| **regulatory-pdf-citation MCP** | custom MCP 빌드 실패 (~40 lines) | fallback to PyMuPDF 직접 호출 (LOCAL-OK 유지) |
| **첫 답변 verifier loop** | citation accuracy SLA 미달 (B13 부재) | banner 부착 + draft for human review 마킹 |

**연쇄 종속**: V-Iso-1·2·3·4 결정 후에만 본 §3.16.3 *권고 단정* 가능. V-Reflect-2(round-05 신설) 결정 시 *전 컴포넌트 통합 시나리오* 추가 라운드 후보.

### §3.16.4 LOCAL 태그 보존 검증

| 차원 | 보강 전 | 보강 후 (§3.16) | 변동 |
|---|---|---|---|
| LOCAL-OK | ~218 | ~218 + 신규 옵션 (N-1·N-3·N-4·N-5 / R-1~R-6 / V-Iso 5 옵션 모두 / 컴포넌트 7) | ✅ 누적 증가 |
| LOCAL-PARTIAL | ~78 | ~78 + 신규 (N-2 Hybrid degradation) | ✅ |
| LOCAL-BLOCKED | ~36 | ~36 (식별 추가 없음) | ✅ |
| LOCAL-ANCHOR-EXEMPT | 2 | 2 (변동 없음) | ✅ |

**판정**: 절대 기준 ② "데이터 외부 전송 ZERO" 충족. 모든 신규 옵션 LOCAL 태그 명시.

---

# §4. 축 간 상충·미해결 지점 (해결된 척 금지)

본 §4는 라운드 간·라운드 내 모든 충돌·미해결을 박제. 해소된 충돌도 **폐기 사유 + 원래 근거** 보존.

## §4.1 r01 ⟷ r02 충돌 (CF-01 ~ CF-08, 8건) — 본문 그대로 박제

(출처 [r02-CC-conflicts-with-round-01.md] §2)

| # | 충돌 | r01 입장 | r02 입장 | 해소 방향 |
|---|---|---|---|---|
| CF-01 | API-LLM 의존 권고 | r01 4 teammate 모두 `local-execution-conflict: true` 박제, Branch A(Claude API) 분석·일부 권고 포함 (도구 호출 0.88+, 한국어 GMP, 컨텍스트 200K-1M 우위) | r02 anchor② 강제 → Branch A 후보 식별만, 권고에서 강제 배제 (`LOCAL-BLOCKED`) | **2차 anchor 우선** — 1차 Branch A 권고 본문은 보존하되 종합 단계에서 권고 적용 보류. Q-λ 결정 시 재평가 |
| CF-02 | Branch B 도구 호출 정확도 (0.75-0.82) | r01 T1·T4 매트릭스에 약점으로 명시 | T4 비대칭 (Claude 생성 + 로컬 LLM 비판 + 결정적 grep) + T5 Multi-Agent Debate 비대칭으로 우회 | 2차 비대칭 패턴이 1차 약점 부분 해소. 종합 단계에서 통합 |
| CF-03 | 한국어 GMP 정확도 | r01 T1: "B 미검증" | T4 EXAONE 3.5 / Qwen2.5 + KoE5 임베딩 + KoSimCSE — 한국어 SOTA 로컬 옵션 | 2차에서 한국어 로컬 옵션 식별. 단 도메인 fine-tuning은 별도 라운드 (Q-ρ) |
| CF-04 | 하드웨어 요구 | r01 T1·T4: "Branch A 일반 PC, B 48GB+ VRAM" | T4 "Apple Silicon MLX-LM 최적화" + Qwen2.5-7B(~5GB Q4) — 메모리 64GB로 충분. 단 Q-γ 미답변 | 진입 장벽 일부 완화. Q-γ가 결정 변수 |
| CF-05 | Annex 22 결정론 | r01 T1·T2·T4: "Branch B가 모델 weight 동결 + SHA256 매니페스트로 영구 결정론 가능" | T5 Reproducibility (ACM Artifact) — LLM 비결정성은 본질, 약한 재현성 (인용된 사실 집합 동일성) | 양립 가능 — 결정론 정의 명확화 필요 |
| CF-06 | 사용자 페르소나 P1-P4 | r01 T3 분석 | r02 미수행 (기술·이론 축 한정) | **2차에서 빠진 영역** — 종합 시 1차 T3 결과 그대로 활용 |
| CF-07 | 시나리오 매트릭스 | r01 T2 4영역 매트릭스 | r02 미수행 (PHASE 3 미실행) | **2차에서 빠진 영역** — round-04+ PHASE 3 시나리오 트리거 후보 |
| CF-08 | TCO·deprecation·Annex 22 시행 | r01 T4 6/12/24개월 분석 | r02 미수행 | **2차에서 빠진 영역** — round-N Sustainability 트리거 후보 |

**1·2차 합의 8건 (AL-01 ~ AL-08)**:
- AL-01 Hybrid 권고 (1차 T1 Branch C + 2차 T4 Phase 1→2→3 단계 도입)
- AL-02 결정론적 검증 강조 (1차 14개 검증 스크립트 + 2차 "결정적 골격 + LLM 윤활")
- AL-03 SOT 단일 파일 (절대 기준 2)
- AL-04 append-only audit log + Hook 자동 부착
- AL-05 계층적 도메인 CLAUDE.md (path-scoped rules)
- AL-06 인용 강제·할루시네이션 봉쇄 (claim-by-claim + ALCE Citation Recall/Precision)
- AL-07 인간 sign-off gate
- AL-08 DECISION-LOG.md 기반 변경 통제

**1차 식별 후 2차 미언급 (O-01~09, 9건)**: EU GMP Annex 22 LLM 배제 / ALCOA+ 9속성 / 21 CFR Part 11 / GAMP 5 Cat 4 / DECISION-LOG ADR 패턴 / 4 페르소나 마찰 / NDA·IT 보안·CSV 부담 / 클라이언트별 prompt cache namespace / Claude Code CLI 버전 핀.

**2차 신규 발견 (N-01~12, 12건)**:
- N-01 Lost-in-Middle (Liu 2023) — 1M 한계
- N-02 WebSearch 미국 IP 제약
- N-03 Stop hook GitHub #34600 버그
- N-04 PostToolUse blocking 불가
- N-05 Self-RAG 파인튜닝 전제
- N-06 CRAG 웹 폴백 충돌
- N-07 Multi-Agent Debate 비대칭 구성
- N-08 GraphRAG 자동 인덱싱 비용 폭발
- N-09 Huang/Stechly/Tyen 2023 LLM 자기 평가 약점
- N-10 PROV-DM 인용 메타 스키마
- N-11 Apple Silicon MLX-LM 최적화
- N-12 BGE-M3 SOTA

## §4.2 r02 ⟷ r03 충돌 (CF23-01 ~ CF23-06, 6건) — 본문 그대로 박제

(출처 [r03-CC-conflicts-with-round-01-and-02.md] §2.2)

| # | 충돌·갱신 | r02 입장 | r03 입장 | 해소 |
|---|---|---|---|---|
| CF23-01 | 워크플로우 표현 | T2 Configuration Architect: CLAUDE.md 6계층 + Subagent 6 토폴로지 + Skills 5종 + Hook 14 | T1: workflow.md 절차+선언 혼합 | **양립** — 2차 *어떤 컴포넌트* / 3차 *어떻게 코드 패턴*. 종합 단계 매핑 |
| CF23-02 | 검증기 종류 | T5 Theory: ALCE / RAGAS / TruLens / ARES / Faithfulness | T5: 5 신규 검증기 (Faithfulness/Existence/In-Context/Self-Consistency/Adversarial) | **양립** — 이론 → 코드 패턴. 단 RAGAS/TruLens SaaS `LOCAL-BLOCKED` |
| CF23-03 | 검증 게이트 단순성 vs 정밀 | T2 Branch 2.1 Minimal: 단순 5 hooks 미만 + 1 skill | T4: 10 reusable + 5 QA 특화 = 15+ 컴포넌트 | **단계 도입** — Phase 3.1 → 3.2 |
| CF23-04 | PDF 도구 평가 | T4: 60+ 도구 ✅/⚠️/❌ 분류 | T2: 권장 스택 명시 (Docling+PyMuPDF / Tesseract+PaddleOCR / BGE-M3 / LanceDB / BGE-reranker-v2-m3) | **정합** — 매트릭스 → 통합 패턴 |
| CF23-05 | Self-RAG 파인튜닝 | T5: 파인튜닝 전제 명시 (Q-9 파킹) | r03: 파인튜닝 미언급 | **정합** — T8 파킹 G9 deep-fix |
| CF23-06 | Stop hook GitHub #34600 / PostToolUse blocking 불가 | T1: 명시 식별 | r03: 미언급 | 변동 없음 — 2차 식별 유지 |

**2·3차 신규 식별 (N3-01 ~ N3-17, 17건)** — §2.3·§5에 통합. 핵심:
- N3-01 G1 API egress (Q-σ)
- N3-02 G3 lifecycle (Q-τ)
- N3-03 G4 Authority hierarchy
- N3-04 G5 "I don't know" UX
- N3-05 G6 Golden eval set
- N3-06 G7 Bootstrap
- N3-07 G15 인바운드 채널 (Q-υ)
- N3-08 CR (Claude Code sub-agent 천장 — distributed swarm 축퇴)
- N3-09 PyMuPDF 한국어 글리프 + Preview.app `#page=` 무시
- N3-10 NFC 정규화 + 스마트 따옴표 통일
- N3-11 Web 스냅샷 트리플
- N3-12 Trend ≠ Fact
- N3-13 녹색 뱃지 금지
- N3-14 Verifier 비용 정량 (40-60K) + 다른 모델 패밀리
- N3-15 5 상태 면 분해
- N3-16 머신 스왑 tar 번들 + 단일 Mac 원칙
- N3-17 Anchor② 의미 재확인 (Q-λ)

## §4.3 r01·r02·r03 ⟷ r04 충돌 (CF4-01 ~ CF4-06 cross-round) — 본문 그대로 박제

(출처 [r04-CC-conflicts-with-rounds-01-02-03.md] §2)

| # | 충돌 | 이전 입장 | r04 입장 | 해소 패턴 |
|---|---|---|---|---|
| CF4-01 | LLM 외부 호출 경로 | r01 일부 raw가 Branch A 잔재 (CF3-01~08과 동일 패턴) | API 키 *모두* BLOCKED. 구독 CLI만 | **anchor 강화** — 1차 Branch A 잔재는 사용자 새 anchor가 사실상 폐기 |
| CF4-02 | Embedding 호출 위치 | r03 T2: 로컬 BGE-M3 우선, OpenAI fallback 가능 | 로컬만. OpenAI fallback anchor 위반 | **anchor 강화** — round-05에서 명시 close |
| CF4-03 | Web Research API key | r03 T7: WebSearch + Playwright + Wayback | r04 T1: brave-search MCP는 paid → BLOCKED. WebSearch 우선 | **단계 도입** |
| CF4-04 | 검증기 비용 | r03 T5: 답변당 40-60K 토큰 / 60-120s | r04 T7: per-step timeout budget (research 300s / planning 120s / implementation 900s) | **단계 도입** — step-level guardrail |
| CF4-05 | 인용 verifier 위치 | r03 T3 Citation: NFC verbatim + 시각 재독 | r04 T6 evidence chain DDL이 verifier_status를 *citation row 자체에 박제* | **deepening** — 절차 + 상태 박제 컬럼 |
| CF4-06 | SOT 분리도 | r03 T6: 5 상태 면 분해 (논리적) | r04 T6: YAML 5 파일 (물리적) + SQLite WAL evidence chain 별도 | **deepening** — 논리 + 물리 |

**해소 패턴 요약**:
- **패턴 A — Anchor 강화** (CF4-01, CF4-02): 이전 라운드의 *대안 권고*가 사용자 새 anchor에 의해 폐기. round-05+에서는 anchor만 적용
- **패턴 B — 단계 도입 / Deepening** (CF4-03~06): 이전 라운드는 *논리적/추상적*, 4차는 *물리적/구체적*. 둘 다 보존하며 4차가 enrichment

**1·2·3차 ⟷ 4차 정합 15건 (AL4-01 ~ AL4-15)** — §4.6에 통합. 핵심:
- AL4-01 Branch B 1·4차 모두 채택 (anchor 보강)
- AL4-04 Anchor② 유지
- AL4-09 ~ AL4-15 — r03 T2~T8 코드 패턴이 r04 T2~T7에서 macOS-specific 함정·코드 inflation·신뢰성 패턴 추가

**4차 신규 N4-01 ~ N4-35 (35건)** — §6 부록 표에 통합.

## §4.4 r04 내부 inter-teammate 충돌 (CF4-01 ~ CF4-10 intra-round, 10건) — naming 충돌 주의

(출처 [r04-CC-inter-teammate-questions.md] §2)

**중요**: 본 ID는 *intra-r04 inter-teammate*이며, §4.3의 CF4-01~06 (cross-round)과 다르다. 본 통합에서 ID renaming 권고: `CF-intra-r04-NN` vs `CF-cross-r04-NN`.

| # (intra) | 충돌 | T-A | T-B | 해소 (PRD 원칙) |
|---|---|---|---|---|
| CF4-01 | MCP 래퍼 vs raw Bash for Codex/Gemini | T1: MCP 래퍼 (type-safe args) | T2/T3/T4: Bash (transparency, 사용자 멘탈 모델 보존) | **PRD: Bash 기본**. MCP는 stateful (Notion/Telegram/Gmail)만. T8 §4 #1 채택 |
| CF4-02 | 규제 delta real-time vs batch | T5: real-time fetch | T7: 야간 batch + 캐시 | **PRD: 하이브리드**. 매일 03:00 KST batch + 사용자 명시 refresh real-time. T8 §4 #2 |
| CF4-03 | 인용 fail-fast vs graceful | T7: 인용 fail-fast / 보강 graceful | T5: 인용 자체 fail-fast + 백그라운드 graceful | **PRD: 양립**. T8 §4 #3 |
| CF4-04 | MCP everything vs minimal | T1: MCP-first | T6: 최소 인터페이스 | **PRD: MCP는 (a)stateful auth (b)bidirectional (c)official server 시만**. T8 §4 #4 |
| CF4-05 | Sync vs async LLM 호출 | T3/T4: per-session sync | T7: async queue | **PRD: Sync 기본**. async는 번역 batch >10 docs만 |
| CF4-06 | OCR always-on vs on-demand | T5: completeness 위해 always | T6: cost 위해 on-demand | **PRD: on-demand**, pdfplumber 신뢰도 < 임계 또는 garbage > 30% 시 발동 |
| CF4-07 | Audit retention 기간 | T7: 365일 (NDJSON daily rotate) | T8: 7년 (FDA biologics typical) | **사용자 결정 — Q-ω-D**. 둘 다 권고 박제 |
| CF4-08 | Embedding model 위치 | T6: 로컬 (bge-m3) 또는 OpenAI fallback | T1·T7 (간접): 로컬만 — anchor 위반 | **PRD: 로컬만**. T6 fallback 권고 anchor 위반 → 본 cross-cutting에서 *수정 권고*. round-05 close |
| CF4-09 | LLM-side 비평 어디서? | T1: Claude Code 내부 sub-agent | T3·T4: Codex/Gemini 구독 CLI 가능 | **PRD: 둘 다**. L2 review = Claude reviewer + Codex (model diversity) + Gemini (long context) |
| CF4-10 | 실패 audit log 위치 | T7: `~/.local/state/agentic/failures.ndjson` (XDG-style) | T6: `~/qa/...` (도메인 prefix) | **사용자 결정 — round-05 종합 단계** |

## §4.5 r03 내부 inter-teammate 충돌 (r02 8건은 §4.1과 동일 자인 — 2026-04-29 trim 반영)

> **r02 8건 자인 제거 박제 (2026-04-29 trim, R8)**: 본 §4.5의 직전 버전은 "**r02 (8건, 출처 [r02-CC-inter-teammate-questions.md] C-01~08)**: 모두 §4.1 1층위 점검과 동일." 1줄 자인 후 r03 8건만 본문. 자인이 *완전 중복*임을 명시 — §4.1이 동일 정보 충당. 본 trim은 자인 1줄 제거 + r03 본문 유지.

**r03 (8건, 출처 [r03-CC-inter-teammate-questions.md] CF-01~08)**:
- CF-01 Orchestration 중심 vs 분산 → T1 우선 (T4 Swarm은 배치 인입에만)
- CF-02 @drafter vs @qa-answerer 명명 → 종합 단계 결정
- CF-03 Skill domain-tuning 범용성 → 프레임워크 범용 + glossary 도메인별 분리
- CF-04 fact-checker web vs 로컬 PDF 캐시 → T5 우선
- CF-05 Self-Consistency hard gate vs soft → T5 명시 soft
- CF-06 Verifier cost 40-60K vs 비용 cap → 양립 (Q-φ 답변 필요)
- CF-07 Trend digest `loop` vs `launchd` → launchd 권고
- CF-08 Skim install vs PNG 임베드 → 양쪽 다

## §4.6 누적 inter-teammate 합의 (AL/AG/AL3/AL4 = 33건)

**r01 ⟷ r02 합의 8 (AL-01~08)**: §4.1 박제.

**r02 inter-teammate 합의 10 (A-01~10)**: §2.2.6 박제.

**r03 inter-teammate 합의 10 (AG-01~10)**: §2.3.9 박제.

**r04 inter-teammate 합의 15 (AL4-01~15 cross-round + intra)** — §2.4 박제.

**대표 합의 (모든 라운드 동일 방향)**:
- 단일 작성자 SOT (절대 기준 2)
- 결정론적 검증 게이트 L0 강제
- 인용 강제·verbatim 보존·NFC 정규화
- 인간 sign-off gate
- DECISION-LOG.md / append-only audit
- Hybrid 권고 (단계 도입)
- AgenticWorkflow 자산 (translator/reviewer/fact-checker/output_secret_filter/restore_context/save_context/block_destructive_commands/setup_init/setup_maintenance) 직접 재사용

## §4.7 누적 미해결 사용자 결정 변수 33건 — 본문 그대로 박제

§0.6에서 인벤토리화. 핵심:

**P0 (4건)** — PRD 본문 진입 전 닫혀야 함:
- Q-α (도메인 명확화)
- Q-λ (anchor② 의미 재확인)
- Q-ω-A (License 확약 — Bash 호출 ToS)
- Q-ω-J (구독 lapse 정책)

**Critical** — Q-σ (Anthropic API egress 승인) — v1 vs v2 아키텍처 결정.

## §4.8 1차에서 식별·후속 라운드에서 다루지 않음 (버려진 후보 잔재)

(§4.1의 O-01~09 9건 + r03에서 추가 7건)

| 항목 | r01 출처 | 후속 처리 |
|---|---|---|
| EU GMP Annex 22 LLM 배제 | T1 | 종합 시 r01 결론 채택 |
| ALCOA+ 9속성 | T3 | 종합 시 r01 결론 — N4-29에서 r04 보강 |
| 21 CFR Part 11 / 11.10·11.30·11.50·11.70 | T3 | 종합 시 r01 결론 — N4-27에서 r04 보강 (Part 11 §11.10(e) hash chain) |
| GAMP 5 Cat 4 | T3 | 종합 시 r01 결론 |
| DECISION-LOG.md ADR | T1 | 통합 |
| 4 페르소나 (P1-P4) 마찰 | T3 | r02·r03·r04 미수행 — 종합 시 r01 활용 |
| NDA·IT 보안·CSV 부담 | T3 | 종합 시 r01 결론 |
| 클라이언트별 prompt cache namespace | T4 P-7 | round-N 후보 |
| Claude Code CLI 버전 핀 | T4 P-8 | round-N 후보 |

**r03에서 추가 7건**:
- 페르소나 / 시나리오 매트릭스 / TCO / Self-RAG 파인튜닝 / Modern Agentic 이론 / Lost-in-Middle / LLM 자기 평가 약점 — 모두 r03 미수행, r02·r05+에서 처리

## §4.9 Framework deviation — r03·r04 변형 사유 박제

(출처 [r03-CC-framework-deviation.md] + [r04-CC-framework-deviation.md])

**공통 패턴**: framework 5 teammate × Branch X.1+X.2 (10 sub-Branch) → 변형 8 teammate. 결합 4 + NEW 3 + 역방향 1.

**r03 8 teammate**:
- T1 (결합 1.1+1.2+2.1+2.2) workflow + orchestration
- T2 NEW (도메인 임계 — Local RAG)
- T3 NEW (도메인 임계 — Citation+Capture)
- T4 (결합 3.1+3.2) Skills/Hooks
- T5 (결합 4.1+4.2) Verification
- T6 (결합 5.1+5.2) State
- T7 NEW (도메인 임계 — Web Research)
- T8 NEW (PHASE 4 분리 — Adversarial)

**r04 8 teammate**:
- T1 (결합 1.1+1.2) MCP
- T2 (결합 2.1+2.2) Local Tool
- T3 NEW (도메인 고정 제약 — OpenAI Codex CLI)
- T4 NEW (도메인 고정 제약 — gemini-cli)
- T5 NEW (도메인 임계 — Public Data Source)
- T6 (결합 4.1+4.2) Data Flow
- T7 (결합 5.1+5.2) Reliability
- T8 NEW (PHASE 4 분리 — Adversarial)

**임의 변경 금지 원칙 준수**:
- ✅ Framework 원본 변경 없음
- ✅ 저장 규칙 (`_meta/naming-convention.md`) 변경 없음
- ⚠️ Framework PHASE 1 5×2 패턴 부분 미준수 — README + assumption-axis + framework-deviation에 명시 박제

**사용자 권장 결정 (선택지 박제)**:

| 옵션 | 비용 | 영향 |
|---|---|---|
| **수용** (현 8 teammate 유지) | 추가 비용 0 | 종합 단계 진입 가능. T2/T3/T7/T8 framework 매핑 부재는 종합 시 추가 작업 |
| **재실행** (framework 원본 5×2 그대로) | round-N 트리거 + 5 teammate 추가 | framework 정합 확보 |
| **부분 재실행** (T2/T3/T7/T8을 framework Branch X.1+X.2로 재구성) | round-N + 4 teammate 재실행 | 절충 |

## §4.10 운영 incident — r04 8 teammate 동시 launch 레이트리밋

(출처 [r04-CC-framework-deviation.md] §4)

**1차 launch (2026-04-27 22:38 KST)** — 5/8 정상 + 3/8 레이트리밋:
- T1 mcp-server (1차 ID `ac947f0ba5820d157`) — **레이트리밋** ("resets 2:40am Asia/Seoul")
- T5 public-data-source (1차 ID `a8651b7e9794d5d7a`) — **레이트리밋**
- T8 adversarial (fact-checker subagent, 1차 ID `a256c873cdbdd4e89`) — **즉시 레이트리밋**

**재실행 (2026-04-28 KST, rate limit reset 후)** — 정상:
- T1 (2차 ID `a0614aa34f7213192`) — general-purpose 유지
- T5 (2차 ID `a285e2a92395ab2ea`) — general-purpose 유지
- T8 (2차 ID `a6dbfb6c8387f662c`) — **fact-checker → general-purpose 변경**

**round-05+ 운영 권고 (선택지 박제)**:
- **2-wave 분할 launch** (Wave 1: T3 Codex + T4 Gemini + T6 Data Flow + T7 Reliability ~ 5분 대기 ~ Wave 2: T1 MCP + T2 Local CLI + T5 Public Data + T8 Adversarial)
- 또는 teammate 수 감축 (4-6)
- 적대적 점검은 fact-checker 대신 general-purpose subagent 사용

---

# §5. PRD 방향 조언 (골격 수준만, 결론 단정 금지)

본 §5는 PRD 골격 후보. **결정 단정 안 함** — 모든 항목은 "후보 + 근거 + 미해결 매핑" 형식. PRD 본문 작성은 P0 4건 (Q-α / Q-λ / Q-ω-A / Q-ω-J) 닫힌 후 별도 턴.

## §5.1 합의 골격 — AL/AL3/AL4 누적 (모든 라운드 동일 방향)

> ⚠️ **감사 self-disclose (audit-report.md §B-NEW-CONCLUSION-P1 (a))**: 본 §5.1의 "8 합의" set은 **synthesizer 재구성** — r02-CC-conflicts source의 AL-01~08 + r03 AG-01~10 + r04 AL4-01~15 + r02 A-01~10을 통합·중복 제거하여 8개로 압축. 단일 source에 "8 합의 (1·2·3·4차 모두)" 형태로 박제된 set은 부재. 단 8개 항목 자체는 모두 source-traceable. **AL-05 (path-scoped CLAUDE.md) 손실 가능성** 박제 — 4 라운드 통합 set 재구성 시 누락. 사용자가 PRD 진입 시 4 라운드 합의 set을 *재검토* 권장. 출처 [r02-CC-conflicts-with-round-01.md AL-01~08 + r03-CC-inter-teammate-questions.md AG-01~10 + r04-CC-inter-teammate-questions.md AL4-01~15 + r02-CC-inter-teammate-questions.md A-01~10].
>
> **합성 침투도 박제 (§0.1.2.1 §5.1 행)**: 8 합의 항목 자체 ~100% source-traceable / set 분류·압축(8건 도출) ~100% synthesizer. 사용자 PRD 작성 시 *8 분할 자체*는 임의로 변경 가능.

**8 합의 (1·2·3·4차 모두 통합 — synthesizer 재구성, 위 self-disclose 참조)**:
1. SOT 단일 작성자 (절대 기준 2)
2. append-only audit log + Hook 자동 부착
3. 인용 강제 + claim-by-claim 검증 + NFC verbatim
4. 인간 sign-off gate
5. DECISION-LOG.md ADR 패턴
6. 결정적 골격 + LLM 윤활 (검색·인덱스·검증·audit 결정적 / 의미·생성·번역·비판은 LLM)
7. 단계 도입 (Hybrid Phase 1 → 2 → 3)
8. AgenticWorkflow 자산 직접 재사용 (translator/reviewer/fact-checker/output_secret_filter/restore_context/save_context/block_destructive_commands/setup_init/setup_maintenance + L0/L1/L1.5/L2 4계층 게이트 + RB1-RB3 재시도)

## §5.2 PRD 섹션 매핑 후보 (선택지 박제)

> ⚠️ **감사 self-disclose (audit-report.md §B-P1-10 / §B-NEW-CONCLUSION-P1 (b))**: 본 §5.2의 16-섹션 PRD 골격(§0 Vision ~ §16 ROADMAP)은 **synthesizer 자체 prescription** — r02-CC-conflicts.md §6 source는 "AL-01~08을 PRD §1·§5·§7·§9에 채택"이라 §1/§5/§7/§9 4-섹션만 언급. 92 source 어디에도 §0~§16 16-섹션 분할 부재. **사용자 결정 대기 (§0.7-④)** — 본 골격을 채택할지, r02 4-섹션만 보존할지, 임의 변경할지는 PRD 작성자/사용자 결정. **각 행의 후보 내용은 모두 source-traceable**이나 *섹션 분할 구조*는 synthesizer가 부여.
>
> **합성 침투도 박제 (§0.1.2.1 §5.2 행)**: 각 행 후보 내용 ~100% source-traceable / 16-섹션 분할 구조 ~100% synthesizer. **PRD 진입 직접 영향 — synthesizer 합성 비중 가장 높음 (§0.1.2.2 종합 박제 정합).** 우선 검토 권장.

| 섹션 | 후보 내용 | 출처 | 미해결 |
|---|---|---|---|
| **§0 Vision** | "백신/바이오 QA 컨설팅 참모 시스템 — 인용·페이지캡처·하이퍼링크가 붙은 규제 해석·업계 트렌드·방향성 답변" ⚠️ 감사 §B-P2-15: "백신/바이오 QA 컨설팅 참모 시스템" phrase는 source 0건 (Grep 확인) — r01 "백신/바이오 QA AI 컨설팅 Agent" + r02·r03·r04 "(개인) QA 참모 시스템" 두 phrase의 **synthesizer 합성**. 사용자 결정 시 phrase 재선택 권장. | r02·r03·r04 사용자 anchor 일부 verbatim + synthesizer 합성 | Q-α (도메인 명확화) |
| **§1 Constitution** | 절대 기준 ① 품질 / ② 데이터 외부 전송 ZERO / ③ 승인 후 산출 / 신규 anchor: subscription-cli-only | r01·r02·r03·r04 anchor verbatim | Q-λ |
| **§2 Personas** | P1 1인 컨설턴트 우선 / P2 인하우스 / P3 R&D / P4 CRO | r01-T3 (다른 라운드 미수행) | Q-ζ |
| **§3 Domain Coverage** | R&D QA / Pilot / GMP QA / RA CMC × 4영역 시나리오 매트릭스 | r01-T2 + r04-T5 PRD reflection 12개 매핑 | Q-α / Q-δ |
| **§4 Architecture** | r02 5축 + r03 8영역 결합. workflow.md 혼합 (절차 답변 + 선언 인입) + 중앙형 Orchestrator + Swarm은 배치 인입만 | r02-T1~T5 + r03-T1 + r04-T6 | — |
| **§5 AUTH** | Codex CLI Sign in with ChatGPT / gemini-cli Login with Google / 12 BLOCKED + Hook 4종 | r04-CC-subscription-cli-compliance-matrix 본문 | Q-ω-A / Q-ω-B / Q-ω-K |
| **§6 RUN** | 표준 호출 패턴 (Codex `--ephemeral --json --skip-git-repo-check` / Gemini `unset env + --output-format json`) + safe_codex.sh / safe_gemini.sh 런타임 enforcement | r04-T3 / r04-T4 / r04-T7 | — |
| **§7 SEC** | 12 BLOCKED + Hook 확장 4종 (block_destructive 5개 export 패턴 / output_secret_filter 토큰 redaction / security_sensitive_file_guard 4 디렉터리 / setup_init health check) | r04-T7 + r04-CC | Q-ω-C (PII default-on scrubber) |
| **§8 CITE** | PyMuPDF + Skim deep-link + NFC verbatim + bbox + 시각 재독 sub-agent + 5 신규 검증기 + custom MCP `regulatory-pdf-citation` | r03-T2/T3/T5 + r04-T1/T2 | Q-ω-F (약전 라이선스) / Q-ω-H (provenance) |
| **§9 EVIDENCE_CHAIN** | 5 surfaces YAML 물리 분리 + SQLite WAL DDL + JSONL mirror + atomic write idiom (`_context_lib.py:2257-2285`) | r03-T6 + r04-T6 | — |
| **§10 VERIFICATION** | L0/L1/L1.5/L2 4계층 + 5 신규 검증기 + 녹색 뱃지 금지 + 다른 모델 패밀리 권장 + 3-way model agreement (Claude+Codex+Gemini) | r02-T3/T5 + r03-T5 + r04-CC-parking F-4 | Q-φ (예산) |
| **§11 RELIABILITY** | 7 패턴 (preflight / decorrelated jitter / Hystrix / timeout budget / idempotency / bulkhead / safe wrappers) + Top-10 폴백 체인 + 6 DR 플레이북 | r04-T7 | — |
| **§12 OPS** | launchd LaunchAgent (cron 비추) / Hook / health check / disk full pre-flight / TCC 권한 사전 요청 / 사용자 shell rc inspection | r04-T2/T6/T7 + r04-CC-self-validation §2 | Q-γ |
| **§13 EXPORT** | md / DOCX (pandoc reference-doc) / PDF/A-3 archival (weasyprint) / mermaid 정적 SVG 사전 렌더 | r04-T8 §1 MED | Q-ω-I |
| **§14 AUDIT** | 21 CFR Part 11 §11.10(e) hash chain (각 라인 SHA256(prev_hash + payload)) / GDPR Art. 25 Privacy by Design / Art. 30 Records of Processing / ALCOA+ 9속성 / PIPA Art. 28-8 / 7년 보존 (FDA biologics) 또는 365일 (XDG) | r04-T8 §5 N4-27~31 | Q-δ / Q-ω-D |
| **§15 RISKS** | Lost-in-Middle / WebSearch US IP / Stop hook GitHub #34600 / PostToolUse blocking 불가 / Self-RAG 파인튜닝 전제 / LLM 자기 평가 약점 (Huang/Stechly/Tyen 2023) / 30일 dormant OAuth / Codex/Gemini ToS gray zone | r02 N-01~12 + r03 N3 + r04 N4 | — |
| **§16 ROADMAP** | Phase 1 즉시 빌드 (Phase 3.1 = 10 컴포넌트) / Phase 2 (Phase 3.2 = 6 QA 특화) / Phase 3 보조 LLM (Q-σ 답변 후) / round-05+ 후보 | r03-T4 | Q-σ |

## §5.3 PRD 진입 전 닫혀야 할 P0 (조사가 식별한 최소 필수)

> ⚠️ **감사 self-disclose (audit-report.md §B-P1-11)**: r04-CC-conflicts source line 144 verbatim "**최소 P0 3건** (Q-α / Q-ω-A / Q-ω-J)". r02 source는 Q-λ를 "🚨 가장 중요한 미해소 변수 — 닫히지 않으면 모든 후속 결정 흔들림" — **Critical** 라벨. **본 §5.3의 "Q-λ를 P0로 격상"은 synthesizer 재분류** (r02 r04 source 양쪽 모두 P0 3건 명시). 사용자 결정 대기 (§0.7-③). 단 Q-λ가 시스템 정체성 결정이라는 점에서 P0 격상이 정합적이라 판단해 본 통합은 4건 P0로 박제. **사용자가 source 충실성을 우선하면 Critical로 환원 가능**.
>
> **합성 침투도 박제 (§0.1.2.1 §5.3 행)**: Q-α/ω-A/ω-J P0 명시(r04 source) ~100% source / Q-λ P0 격상 ~100% synthesizer. §0.7-③ 사용자 결정 직결.

| P0 | 질문 | 닫지 않으면 PRD 어느 섹션 작성 불가 | source 출처 |
|---|---|---|---|
| **Q-α** | 도메인 (의료기기/제약/식품/화학/백신/바이오) | §0 / §3 / §5 시나리오 / §16 | r01·r04 P0 명시 |
| **Q-λ** ⚠️ | anchor② 의미 (데이터·코퍼스만 vs 추론까지 100% 로컬) | §1 헌법 / §6 / §10 — 시스템 전면 재설계 vs 현 설계 결정 | **r02 Critical / r04 P0 미명시 — synthesizer 격상** |
| **Q-ω-A** | License 확약 (Bash 호출 ToS) | §5 AUTH 합법성 게이트 | r04 P0 명시 |
| **Q-ω-J** | 구독 lapse 정책 | §11 폴백 동작 | r04 P0 명시 |

**Critical (P0와 동급)**:
- **Q-σ** (Anthropic API egress 승인) — v1 vs v2 아키텍처 결정. 미승인 시 round-N 로컬 LLM 라운드 트리거 필요. 출처 [r03-CC-open-questions-for-user.md BLOCKING]

> ⚠️ **2026-04-29 성찰 보강 cross-ref**: 본 §5.3 P0 4건은 *조사 라운드가 자체 식별한* 미해결 변수다. 4단 역방향 읽기는 본 4건 *바깥*에서 BLOCKER 8건(B1-B8)을 추가 식별 — *PRD 진입 전 동일 강도로 닫혀야 함*에도 본 표에 미박제. 단정 회피 원칙(절대 기준 ③)에 따라 "P0로 격상"은 본 보강에서 단정하지 않고, §6.7·§6.9에 BLOCKER 판정 + 사용자 결정 변수로만 박제. 사용자가 PRD 진입 시 본 §5.3과 §6.7·§6.9를 통합 검토 권고.

## §5.4 단계 도입 로드맵 후보 (Phase 1→2→3)

(출처 r02-T4 + r03-T4 + r04-T7)

**Phase 0 — Minimal Viable (2026-04-29 적대적 성찰 — B-7 해소)**:

> **본 Phase 0의 위치**: 적대적 에이전트 B(단순성 원리주의자)가 식별한 *방어 불가 Critical* — full-feature(Phase 1 = 25 컴포넌트) 매트릭스만 박제, *최소 사용 가능 시스템* 옵션 부재. r02-T2 "Branch 2.1 Minimal: 단순 5 hooks 미만 + 1 skill" 박제(§2.2.2 매장)를 §5.4 본문에 *Phase 1 평행 옵션*으로 prepend.
>
> **단정 회피 self-disclose**: Phase 0은 *옵션 박제*. Phase 1과 동등 권고 — 사용자가 ★ 절대 목표 충족도 vs 진입 비용 trade-off 결정.
>
> **합성 침투도 박제 (§0.1.2.1 §5.4 행)**: Phase 0 5 컴포넌트 ~80% source-traceable (r02-T2 Branch 2.1 Minimal 박제) / 5 컴포넌트 set + ★ 절대 목표 매핑 ~20% synthesizer. *권장*이 아닌 *동등 옵션*.

**Phase 0 구성 (r02-T2 Branch 2.1 source verbatim)**:
- **Hook 4종 미만** — 핵심만: (1) `output_secret_filter.py` (시크릿 필터) (2) `block_destructive_commands.py` (안전) (3) `update_work_log.py` (감사) (4) `validate_pacs.py` (검증) — 부모 자산 직접 재사용 (LOCAL-OK)
- **Skill 1종** — `qa-citation` (인용·페이지캡처·하이퍼링크 강제) — 단일 skill로 ★ 절대 목표 핵심 충족
- **단일 채널** — Claude Code CLI 직접 입력 (B8 default), inbound·outbound 추가 채널 제외
- **단일 LLM 경로** — Claude Code Max만 (Codex CLI / gemini-cli 제외 → Q-ω-A·J 미답 시 진입 차단 회피)
- **단일 코퍼스** — user-supplied PDF + eCFR (LOCAL-OK 출처만)
- **검증 게이트** — L0 결정론 + L2 adversarial(@reviewer만) — L1·L1.5 제외 (40-60K tokens / 60-120s 비용 회피)

**Phase 0 충족 vs 미충족 (★ 사용자 절대 목표 매핑)**:

| 사용자 절대 목표 verbatim | Phase 0 충족도 | 미충족 영역 |
|---|---|---|
| "정확한 인용 (원문 페이지 캡쳐 + 하이퍼링크 포함)" | ✓ 핵심 충족 (PyMuPDF + Skim + sha256 페이지 PNG) | — |
| "규제 해석" | △ 부분 (eCFR + user-supplied만, MFDS·EMA·openFDA 제외) | 다중 출처 통합 |
| "업계 트렌드" | ✗ 미충족 (Web Research 4-Tier 제외) | RSS pipeline / @web-harvester |
| "방향성 답변" | △ 부분 (Claude 단독, model diversity 없음) | 3-way agreement |
| "코드 무능 사용자 자동 구현" | ✓ 충족 (5 컴포넌트 자동 구현 가능) | — |

**Phase 0 → Phase 1 마이그레이션 트리거 (선택지 박제)**:
- **M-0-1** 사용자 측정 결과 트렌드·방향성 답변 부족 인식 → Phase 1 진입
- **M-0-2** Q-σ 답변 후 v2 로컬 LLM 라운드 진입 → Phase 1 또는 Phase 3 평행
- **M-0-3** 라이선스 (Q-ω-A·J) 답변 후 Codex/Gemini 추가 → Phase 1 진입
- **M-0-4** Phase 0 30일 운영 후 Golden eval set (G6) 결과 기반 Phase 1 진입

**LOCAL 태그**: Phase 0 모든 컴포넌트 `LOCAL-OK` (Codex/Gemini 미사용 → ANCHOR-EXEMPT 0). Q-ω-A·J 미답 시 진입 안전.

**Phase 0 진입 차단 변수 감축**: §5.3 P0 4건 중 Q-α(도메인) + Q-λ(anchor 의미) 2건만 필요. Q-ω-A·J는 *Codex/Gemini 도입 시점*까지 미루기 가능 — Phase 0이 P0 12건 (V-Reflect-1 (a)) 또는 8건 (V-Reflect-1 (b)) 부담을 *축소*하는 옵션.

**Phase 1 — 즉시 빌드 (현 자산 + Hook 4종 추가)**:
- 기존 4계층 게이트 + 14 검증 스크립트 + 5 sub-agent (translator/reviewer/fact-checker/retriever/citer 일부) + AgenticWorkflow Hooks
- 신규 Hook 5종 (citation_format_guard / source_freeze_on_fetch / citation_audit_log / qa_pacs_mandatory / question_scope_guard)
- 신규 sub-agent (retriever/citer/verifier/qa-answerer/trend-scout)
- 신규 Skill (regulation-ingest/citation-verify/evidence-bundle/qa-domain-tuning)
- safe_codex.sh / safe_gemini.sh + block_destructive 5 패턴 추가

**Phase 2 — QA 특화 + 5 surfaces SOT**:
- 5 Slash Command (/qa-ask, /reg-ingest, /trend-digest, /verify-citation, /show-sources)
- workflow-qa-citation.md + qa-state.yaml + glossary 확장
- 5 surfaces YAML 물리 분리 + SQLite WAL evidence chain
- Custom MCP (regulatory-pdf-citation, skim-deeplink)

**Phase 3 — 측정 후 보조 LLM (Q-σ 답변 후)**:
- Ollama + Qwen2.5-7B (또는 EXAONE 라이선스 검토 후)
- Phase 1 Claude 단독 → 측정 → Phase 3 Ollama 비대칭 (Claude 생성 + 로컬 비판 + 결정적 grep)

## §5.5 본 통합이 PRD 진입 시 무너지는 5개 약점 (자기 점검 2층위)

(출처 r02 self-validation §2 + r04 self-validation §2 + 본 통합 자체 점검)

1. **결론 단정 금지 vs PRD 본질 충돌** — 본 문서가 "선택지 + 근거"만 제시하므로 PRD 작성자가 33+ 미해결 답변 없이는 한 줄도 못 씀. **완화**: §5.3 P0 4건 명시. 그 외는 §15 RISKS / §16 ROADMAP 후순위.
2. **출처 소실 위험** — 25 raw 발췌 시 "어느 인용·표를 채택했는가" 추적성 부족 시 PRD에서 근거 역추적 불가. **완화**: 모든 발췌에 `[r{N}-T{m}-§{section}]` 태그.
3. **상충 은폐 위험** — CF4-08 (Embedding fallback)처럼 *폐기*된 권고를 단순 "anchor 위반"으로만 표시하면 *왜 그런 권고가 나왔는지* 사라짐. **완화**: §4에 "폐기됨 + 폐기 사유 + 원래 근거" 3-tuple 보존.
4. **LOCAL 태그 마이그레이션 부재** — manifest.yaml의 `local-execution-tag-counts`가 raw 단위로만 박제됨. 선택지 매트릭스(§3)에 옮길 때 *항목 단위*로 재분배 필요. **완화**: §3 모든 행에 LOCAL 태그 컬럼 의무.
5. **inter-teammate vs cross-round 충돌 ID 충돌** — `CF4-01~06` (cross-round)와 `CF4-01~10` (intra-r04 inter-teammate)이 같은 prefix. **완화**: §4에 ID renaming 규칙 명시 — `CF-cross-r0X-NN` vs `CF-intra-r0X-NN`.

---

# §6. 남은 공백 (추가 조사 필요한 영역)

**자기 점검 3층위 결과 통합** — 본 통합도 같은 약점 상속. §6은 *없는 것을 찾는* 점검이다.

## §6.1 Framework 미실행 단계 (모든 라운드 공통)

| 단계 | 미실행 사유 | round-05+ 트리거 후보 |
|---|---|---|
| PHASE 2 토론 (4 가치관: Branch 2.A 표현력/2.B 안정성/2.C 속도/2.D 자립성 또는 기능 극대화/안정성/단순성/자립성) | r02·r03·r04 모두 PHASE 1만 | round-05 |
| PHASE 3 시나리오 (Experimental/Pragmatic/Established 또는 Full Integration/Selective/Self-Contained) | 미실행 | round-05/06 |
| PHASE 4 통합 (종합 보고서 + 레퍼런스) | synthesis 단계로 미루어짐 | synthesis 단계 |
| Framework 원본 5×2 재실행 (8 변형 검증) | r03·r04 변형 채택 | round-N 후보 |

## §6.2 도메인·페르소나 미명확 (조사가 답할 수 없는 영역)

- **Q-α (도메인)** — 의료기기/제약/식품/화학/백신/바이오. 모든 라운드 가정 위에서 진행
- **Q-ζ (페르소나 P1-P4)** — r01 T3에서만 분석, r02·r03·r04 미수행
- **사용자 자원 인벤토리** — Q-γ 하드웨어 / Q-ε CSV / Q-δ Annex 22 시점 미답
- **사용자 비즈니스 모델·매출 구조** (r01 self-validation G1) — 사용자 직접
- **사용자 한국 vs 글로벌 우선** (r01 self-validation G2) — 사용자 직접

## §6.3 외부 연동 누락 카테고리 10건 (r04 self-validation §3-A~J 직접 인용)

| ID | 카테고리 | 상세 |
|---|---|---|
| C1 | Claude Code 자체의 외부 연동 (메타-축) | Anthropic API 자체 retry/quota 패턴 / 1M context split 정책 |
| C2 | 양방향 inbound 채널 | Telegram inbound / Email / iMessage / SMS — Q-υ 미답 |
| C3 | 협업 도구 | M365 SharePoint·Teams·OneDrive / Google Workspace Docs / Confluence — Q-ω-E |
| C4 | 회사 내부 시스템 | LIMS / eCTD validator / ERP / VPN / SSO (Okta/ADFS/Azure AD) |
| C5 | 자동화 도구 | Zapier / Make.com / n8n / Apple Shortcuts |
| C6 | 모니터링·알림 | Sentry / macOS Notification Center / Screen Time |
| C7 | 비용 추적·관측성 | Codex 5h burn-down / Gemini daily quota dashboard / integration budget plan |
| C8 | 모델 판올림 자동화 | Codex `gpt-5.x` / Gemini 2.5/3.x 추적 |
| C9 | CI/CD·배포 | git repo 관리 시 Hooks sync / two-machine 사용자 |
| C10 | 백업·재해 복구 | Time Machine + git lfs / 클라우드 sanctioned (HIPAA BAA 포함) / Cross-region DR |

## §6.4 r04 self-validation §3에서 식별된 메타 갭

**메타-역방향 점검 (T8 자체가 빠뜨린 것)**:
- r03·r04 T8 (adversarial-coverage-auditor)가 사각지대를 식별했으나 "본 T8 자체가 빠뜨린 것"은 미식별. round-05+ 메타-점검 라운드 필요

**L2 calibration per-teammate confidence weight 미정의**:
- T1 sources-count: 25 (low-maturity OpenFDA-MCP) vs T6 sources-count: 8 (코드베이스 직접 검증) — *동등 가중치* 종합 시 calibration 왜곡
- 본 final-research.md도 같은 약점 상속

**감사 추적성 갭**:
- T8 §5 1번 (21 CFR Part 11 hash chain) 권고 → T6 evidence chain DDL에 *추가 안됨*. T6 DDL이 ALCOA+를 만족하는지 명시 검증 안됨
- T7 audit log retention 365일 vs T8 §5 6번 7년 권고 *충돌* → CF4-07로 박제 (Q-ω-D)

**아키텍처 갭**:
- T1 권고 `regulatory-pdf-citation` 커스텀 MCP의 *어디에 코드가 위치*하는지 미정 (project root? 별도 repo?). T6 SOT 단일 작성자 규율과 어떻게 결합되는지 미정
- T1·T6·T7 모두 SQLite 사용을 권고하지만, *3개 다른 SQLite DB* (corpus.sqlite / evidence.sqlite / failures.ndjson)이 *atomic transaction across DBs* 필요한 케이스 미정의

**비용 모델 갭**:
- T3·T4 모두 구독 quota 기재했으나, *워크플로우 1회당 평균 호출 수* 미정. r03 T5가 "답변당 40-60K 토큰 / 60-120s"를 식별했으나, r04에서 외부 연동 추가 시 **integration budget plan** 미작성

**규제 갭**:
- T8 §5 8번 PIPA Art. 28-8 (한국 cross-border consent) 식별. 그러나 **how to comply at runtime** (consent record schema? 데이터 처리 카테고리 enum?) 미정

## §6.5 추가 라운드 트리거 후보 (round-05+)

> ⚠️ **감사 self-disclose (audit-report.md §B-P1-12 / §B-NEW-CONCLUSION-P1 (f))**: 라운드 후보 항목 자체는 모두 source-traceable (r01-CC-inter-teammate / r02-CC-parking-lot / r03-CC-parking-lot / r04-CC-parking-lot 등). **그러나 행별 P0/P1/P2/P3 우선순위 *할당*은 synthesizer 합성** — r04 parking source는 *카테고리-단위* 우선순위(C·F·G-14=P0 / D·H-3=P1 / A·B·E=P2 / F-1~9=P3)이며 *후보 라운드 단위* 할당 부재. 본 §6.5 표의 "P0/P1/P2/P3" 컬럼은 synthesizer가 source 카테고리를 *후보 라운드*로 재매핑한 결과. 사용자가 PRD 진입 시 우선순위를 재검토 권장.
>
> **합성 침투도 박제 (§0.1.2.1 §6.5 행)**: 라운드 후보 항목 ~100% source-traceable / P0/P1/P2/P3 매핑 ~100% synthesizer. **PRD 진입 직접 영향 — synthesizer 합성 비중 §5.2와 동급으로 높음 (§0.1.2.2 종합 박제 정합).** 우선 검토 권장.

| 라운드 후보 | 처리 항목 | 우선순위 (⚠️ synthesizer 합성) |
|---|---|---|
| 사용자 입력 라운드 (Q-α + Q-ω + 누적 일괄 답변) | P0 4건 + Critical Q-σ + 누적 33건 | **P0** |
| 로컬 LLM 폴백 라운드 (Q-σ 미승인 시) | Ollama + Qwen2.5/Llama3 + 임베딩+리랭커 stack 검증 | P1 (Q-σ 답변 후) |
| Sustainability DeepDive (TCO + Annex 22 시행) | r01-T4 6/12/24개월 분석 갱신 + Annex 22 최종본 추적 | P1 |
| Regulatory & Liability DeepDive | U-06 inspector 반응 / U-07 책임 분배 / S-03 Annex 22 정적 모델 / S-07 GAMP 5 | P1 |
| User Discovery DeepDive | U-02 한국 시장 / U-03 ROI / U-08 ARR | P1 |
| 도메인 입력 라운드 (Q-α 답변 후) | 도메인 권위 위계·KFDA notification·ICH 매핑 | Q-α 답변 후 |
| Channel 브리지 라운드 (Q-υ (b) 답변 시) | Telegram skill 확장 / Gmail MCP inbound | Q-υ 답변 후 |
| PHASE 2 토론 (4 가치관) | r02 또는 r03 또는 r04 결과 위에 적용 | P2 |
| PHASE 3 시나리오 (3 시나리오) | PHASE 2 후 | P3 |
| Framework 원본 5×2 재실행 | 변형 검증 | P3 |
| 누적 종합 (`synthesis/r01-r04-merge-*.md`) | 본 final-research.md를 입력으로 PRD 작성 | **P0** (P0 4건 닫힌 후) |
| 메타-점검 라운드 (T8이 빠뜨린 것) | r03·r04 T8 식별 자체에 대한 검증 | P3 |
| Golden eval set 라운드 | r03 T8 G6 — PRD 진입 전 강력 권고 | P1 |
| InfoSec 라운드 | r03 T8 G1 + 규제 PDF 라이선싱 registry | P1 |

## §6.6 신규 N4 35건 통합 (r04 cross-round) — 본 §6에서 종합

(출처 [r04-CC-conflicts-with-rounds-01-02-03.md] §3)

| ID | 항목 | teammate | PRD 영향 |
|---|---|---|---|
| N4-01 | OpenAI Codex CLI Sign in with ChatGPT OAuth | T3 | 핵심 anchor 입증 |
| N4-02 | Gemini CLI "Login with Google" | T4 | 핵심 |
| N4-03 | macOS Keychain `cli_auth_credentials_store="keyring"` | T3 | 보안 |
| N4-04 | API key env unset 의무 (5개 환경변수) | T3, T4, T7 | 런타임 강제 |
| N4-05 | safe_codex.sh / safe_gemini.sh 래퍼 (exit 2/10/1) | T7 | 런타임 강제 |
| N4-06 | block_destructive_commands.py 5개 export 패턴 차단 | T3, T7 | Hook 확장 |
| N4-07 | MCP archived 7개 보안 보증 없음 → 사용 금지 | T1 | 채택 매트릭스 |
| N4-08 | stdio MCP 운영 위험 (#15945/#35287/#40207/#44006) | T1 | 운영 |
| N4-09 | regulatory-pdf-citation 커스텀 MCP 신규 개발 필수 | T1 | 신규 개발 |
| N4-10 | skim-deeplink 커스텀 MCP (~40 lines) | T1 | 신규 개발 |
| N4-11 | Skim.app `skim://` URL — macOS 유일 안정 per-page deep-link | T1, T2 | 인용 인프라 |
| N4-12 | PyMuPDF 1.26 AGPL-3.0 — mutool subprocess 우회 | T2 | 라이선스 |
| N4-13 | Apple Vision OCR via Shortcuts CLI — Korean 80ms/page | T2, T8 | OCR 옵션 |
| N4-14 | launchd `LimitLoadToSessionType: Aqua` 필수 | T2 | 운영 함정 |
| N4-15 | Wayback Machine SPN 동기 호출 = 인용 보험 | T5 | 인용 보험 |
| N4-16 | USP-NF / Ph.Eur EDQM `LOCAL-BLOCKED` + user-supplied PDF first-class | T5, T8 | 약전 |
| N4-17 | eCFR XML > HTML — 구조화 deep-link | T5, T8 | 인용 deep-link |
| N4-18 | MFDS data.mfds.go.kr OpenAPI (KOGL Type 1, 10k req/day) | T5, T8 | 한국 데이터 |
| N4-19 | Apple Silicon 함정: pdftk-java(Temurin arm64) ✓ / legacy pdftk ✗ / pdf2htmlEX ✗ | T2 | 환경 구축 |
| N4-20 | macOS TCC 권한 (Accessibility/Automation) — 사전 승인 | T2, T8 | 환경 구축 |
| N4-21 | 5 state surfaces YAML 물리 분리 — 쓰기 cadence별 독립 lock | T6 | SOT |
| N4-22 | Evidence chain SQLite WAL + JSONL mirror | T6 | audit |
| N4-23 | Decorrelated jitter retry `min(cap, U(base, prev*3))` | T7 | 신뢰성 |
| N4-24 | Hystrix 3-state circuit breaker 파일 기반 | T7 | 신뢰성 |
| N4-25 | per-step timeout budget (Google SRE ch.22) | T7 | 신뢰성 |
| N4-26 | Tripwire `severity=HIGH AND outcome=answered_with_banner` | T7 | audit 알람 |
| N4-27 | 21 CFR Part 11 §11.10(e) hash chain audit | T8 | Compliance |
| N4-28 | GDPR Art. 25 PII scrubber default-on + Art. 30 records | T8 | Compliance |
| N4-29 | ALCOA+ 9속성 매핑 | T8 | Compliance |
| N4-30 | PIPA Art. 28-8 cross-border consent | T8 | Compliance |
| N4-31 | Notion as SOT for client SOP — Part 11 audit 불가 → working drafts only | T8 | 채택 매트릭스 |
| N4-32 | Google ToS 명시 위반: 제3자 OAuth 토큰 프록시 (OpenClaw) | T4 | BLOCKED |
| N4-33 | OpenAI ToS gray zone: Claude Code → Codex CLI Bash 호출 | T3, T8 | Q-ω-A |
| N4-34 | Gemini Code Assist 1k/day free, AI Pro 1.5k/day, Ultra 2k/day | T4 | 쿼터 |
| N4-35 | Codex CLI 가격 모델 2026-04-02 token-based migration (Pro 20x $100, 2x 프로모 ~2026-05-31) | T3 | 라이선스 |

---

## §6.7 4단 역방향 읽기 결과 — 통합·감사 *바깥*에서 식별된 17 누락 (2026-04-29 성찰 박제)

> **본 §6.7의 위치**: 본 통합(§2-§5)·감사(audit-report.md)·자기 사각지대(§0.8)는 *조사 라운드 내부*의 갭을 식별. 본 §6.7은 4단 읽기 프로토콜(1차 본질 → 2차 기능 → 3차 세부 → 4차 역방향)로 *조사 라운드 외부*에서 누락을 식별한 결과 박제. 본 보강은 final 본문(§1-§5)을 *수정하지 않음* — §6.7·§6.8·§6.9 신규 박제만으로 절대 기준 ③ "결론 단정 금지" 준수.
>
> **단정 회피 원칙 self-disclose**: 본 §6.7의 BLOCKER/Critical/Major 판정은 *성찰의 결과*이며 *최종 우선순위 단정*이 아니다. P0/P1/P2 격상은 사용자 결정에 위임 (§6.9 V-Reflect-* 박제).

### §6.7.1 4단 읽기 프로토콜 박제

| 차수 | 목표 | 적용 결과 (final-research.md 대상) |
|---|---|---|
| 1차 (본질·Why) | 목적·철학·방향 — 설계 툴로 읽지 않음 | r02·r03·r04 사용자 anchor verbatim 박제 + 절대 기준 ① ② ③ + 8 합의(synthesizer 재구성) 확인 |
| 2차 (연관 확장) | 서비스 단계·과정·기능·구현 아이디어 | 5 surfaces SOT / 4-tier verification gate / Web Research 4-Tier / 인바운드 채널 / LLM routing 3-way / Audit chain 확인 |
| 3차 (중간 정밀) | BLOCKED 12 매트릭스 / LOCAL 25 raw 합산 / N4 35건 / 파킹로트 64건 확인 | §3 / §4 / §6.6 / §7 통계 일관성 확인 |
| 4차 (역방향) | *없는 것* 식별 — 사용자 목적 ① 로컬 자동 구현 / ② 코드 무능 전제를 통과시키기 위해 필요하지만 부재한 항목 | **17 누락 식별 (B1-B17)** |

### §6.7.2 17 누락 인벤토리 (LOCAL 태그 + 출처 + final 처리 상태)

> 본 표의 누락은 final-research.md *외부*에서 식별된 것만 박제. final이 자기 식별한 33+10+10건(§0.6·§0.8·§6.3·§6.4·§6.5·§7.9)은 재인용하지 않음.

| ID | 누락 항목 | LOCAL 태그 영향 | final 처리 상태 | 사용자 목적 연결 | 출처 (재구성) |
|---|---|---|---|---|---|
| **B1** | PRD → 30+ 컴포넌트 자동 구현의 *공식 진입 슬래시 명령*·트리거 시퀀스 | LOCAL-OK (모든 진입 옵션 로컬) | △ §5.4 컴포넌트 나열만, "어떻게 시작" 부재 | ① 자동 구현의 *물리적 출발점* 부재 | 부모 SKILL.md / USER-MANUAL §6 / commands/install.md / run-prompts.md / setup_init.py 직접 Read |
| **B2** | 33건 미해결 + Critical Q-σ + BLOCKER 8건을 *코드 무능 사용자가 답하는 대화형 입력 절차* | LOCAL-OK | △ §0.6 옵션 매트릭스만, *수집 워크플로우* 부재 | ② 사용자가 답하는 메커니즘 미정 | AskUserQuestion tool / autopilot mode / workflow-generator skill 결합 미박제 |
| **B3** | 답변 자체의 *전달 구조 스키마* (answer.md/json: qid / claim / citation block / 페이지 PNG 경로 / 검증점수 / banner / ALCOA+ 필드 / e-sig) | LOCAL-OK | △ evidence chain DDL `answers` 테이블 5필드만 (§2.4.6) — PRD §EXPORT 작성 불가 | ① 시스템 산출물의 *형식 spec* 부재 | r04-T6 §3.2 5필드 외 미정의 |
| **B4** | End-to-end *first answer* 시나리오 — Day-0 setup → Day-1 첫 질문 → 첫 답변 → 검토 | LOCAL-OK | △ r01-T3 Stage1-5 *마찰* 분석만, 운영 시나리오 부재 | ② 코드 무능 사용자가 *어떻게 처음 사용*하는가 | r01-T3 §2 추상만 |
| **B5** | W1-W8 자식 DNA 유전 *결정적 검증 스크립트* 설계 | LOCAL-OK | △ §6.5 P3 후순위 — 자식 시스템 *구현 완료 판정* 도구 없음 | ① ② "자동 구현이 *끝났다*"를 사용자가 어떻게 아는가 | r02 Q-ρ + r03·r04 미실행 |
| **B6** | 자식 시스템 *디렉터리 위치*와 부모 자산 *상속 방식*(symlink/copy/sub-folder) | LOCAL-OK | ✗ 박제 부재 — `~/qa/` 가상 1줄(r04-T6) 외 정의 부재 | ① 어디에 시스템이 *물리적으로 사는가* | 부모 USER-MANUAL §6 "별도 프로젝트" 단서만 |
| **B7** | 자동 구현 *진행 가시성* — 코드 무능 사용자에게 보여줄 progress UX (statusline/Telegram push/Notification) | LOCAL-PARTIAL (Telegram outbound 시) / LOCAL-OK (statusline·내부 hook) | △ §3.8에 inbound 채널 옵션만, *outbound 알림*은 r04-T6 outbox 1줄 | ② 사용자가 *어디까지 진행됐는지* 모름 | 부모 query_workflow.py 4 mode 박제, slash command 노출 안 됨 |
| **B8** | *메인 트리거 UX* 결정 — 사용자가 *어떻게 질문을 던지는가*의 1차 채널 | LOCAL-OK ~ LOCAL-PARTIAL | △ §3.8 옵션 매트릭스만, Q-υ "미해결" — *기본 채널* 선택 부재 | ② 코드 무능 사용자가 *어떻게* 질문하는가 | §3.8 5 옵션 박제 — 단정 부재 |
| B9 | 인간 sign-off의 *코드 무능 사용자 UX*(슬래시 / 폰 답장 / 별도 yaml) | LOCAL-OK | △ AL-07 "인간 sign-off gate" 합의 박제만, *입력 형식* 부재 | ② ALCOA+ Attributable + Contemporaneous 충족하면서 사용자가 *어떻게* sign-off | AL-07 박제 |
| B10 | 사용자/맥락/역할 *메타데이터 모델* (클라이언트 X / 답변 대상 Y(상사) / 프로젝트 Z) | LOCAL-OK | ✗ evidence chain `questions` 테이블 3필드만 (qid, question_nfc, source_channel) — *역할/맥락* 컬럼 부재 | ① anchor 핵심 "상사·유관부서 질문"의 *맥락 추적성* 미정 | r04-T6 DDL |
| B11 | 답변의 *전달·기록 outbound* 채널 — 사용자가 답변을 *받아보는* 형식 | LOCAL-PARTIAL (Telegram·Gmail 시) / LOCAL-OK (파일 export 시) | △ telegram out 1줄 / Gmail outbound 미정 | ① 사용자가 답변을 *어떻게 사용*하는가 | inbound·outbound 분리 부재 |
| B12 | 결정론·재현성 정책 — 모델 ID·버전·temperature·sampling param의 *고정·기록* 정책 | LOCAL-PARTIAL (모델 호출 자체) | △ r04-T8 §5#10 1줄(`--version` per-session pin) | ① Annex 22 "정적 모델 선호" 충족 *런타임 강제* 부재 | r04-T8 |
| B13 | 첫 답변·구현 acceptance criteria (citation accuracy SLA / 답변 시간 SLA / verifier cost cap / 도메인 throughput) | LOCAL-OK | △ r03-T5 비용 40-60K tokens / 60-120s만 — *완성 판정 기준* 부재 | ① 시스템이 *기능한다*는 판정 기준 없음 | r03-T5 비용 박제 |
| B14 | 답변의 *Critical 영역* 분류기 (Annex 22 "동적 LLM critical 금지" 강제용) | LOCAL-OK | △ r01-T1 함정 3개 추상만, *런타임 분류 함수* 부재 | ① 자동 구현 후 critical 영역 *식별 함수* 없음 | r01-T1 §함정 |
| B15 | 라이선스 컴플라이언스 *자동 추적* (PyMuPDF AGPL / EXAONE 비상용 / 약전 / Llama 등) | LOCAL-OK | △ N4-12 + Q-ω-A 박제 — *런타임 검증 Hook* 부재 | ① ② 코드 무능 사용자가 *모르고* 라이선스 위반 위험 | N4-12 / Q-ω-A |
| B16 | 오프라인 시 fallback 정책 (비행기·휴가 중 RAG-only mode) | LOCAL-OK (오프라인 자체) | △ r01-T3 (i) 1줄, 정의 부재 | ② 보조적 — 사용자 일상 단절 시 답변 가능 여부 미정 | r01-T3 |
| B17 | 백업·복원 *어디로* (iCloud=PARTIAL HIPAA 미체결, Time Machine=local만) | LOCAL-PARTIAL ~ LOCAL-BLOCKED (클라우드 백업 시) | △ Q-ω-K 결번 처리, 박제 부재 | ① 백업 정책 미정 | Q-ω-K |

### §6.7.3 3층위 판정표 — 6개월 후 구현 시작 시나리오

> **시나리오 α**: 2026-10경, 사용자가 PRD 작성 후 Claude Code에 "이 PRD대로 자동 구현 시작" 명령 입력 → 자동 구현 시작.
> **시나리오 β**: 자동 구현 완료 후 사용자 *첫 질문* 던짐 → 첫 답변 산출 → 검토.
> **L1 사실 매핑**: ✗(부재) / △(1줄·후순위) / ✓(옵션 매트릭스 박제).

| ID | L1 사실 | L2 시나리오 α(자동 구현 시작) | L2 시나리오 β(첫 질문·답변) | L3 철학 정합성 (① 자동 / ② 코드 무능) | 판정 |
|---|---|---|---|---|---|
| B1 | ✗ | **즉시 정지** — 시작점 부재 | 무관 | ① 직접 훼손 | **BLOCKER** |
| B2 | △ | PRD 작성 자체 정지 — 답이 없으니 PRD 본문 못 씀 | 무관 | ② 직접 훼손 (33+8건 자유응답 강요는 비현실) | **BLOCKER** |
| B3 | △ | §EXPORT 섹션 작성 불가 | **첫 답변 형식 없음** | ① 산출물 *형태* 부재 | **BLOCKER** |
| B4 | △ | 무관 | **사용자가 첫 사용 흐름 모름** | ② 코드 무능 사용자에게 첫 사용 흐름 부재 = 사용 불가 | **BLOCKER** |
| B5 | △ | 자동 구현 종료 후 *완성 판정* 도구 없음 | 자식 게놈 8요소 내장 검증 안 됨 | ① ② 완료 선언 결정론 부재 — soul.md §0 자체 위반 | **BLOCKER** |
| B6 | ✗ | **첫 결정에서 멈춤** — `~/qa/` vs sub-folder vs symlink 미정 시 첫 mkdir 불가 | 무관 | ① 자동 구현의 *물리적 위치* 미정 → 부모 오염 또는 자식 missing 위험 | **BLOCKER** |
| B7 | △ | 30+ turn 구현 중 사용자가 *어디까지·다음에 뭘* 모름 | 무관 | ② 코드 무능 사용자 친화 progress UX 부재 | **BLOCKER** |
| B8 | △ | 무관 | **첫 질문 던지는 방식 미정** | ② 코드 무능 사용자에게 *주된 채널* 결정 부재 = 사용 불가 | **BLOCKER** |
| B9 | △ | 무관 | ALCOA+ Attributable + Contemporaneous 충족 *어떻게* | ② 코드 무능 사용자 sign-off 표시 부재 | Critical |
| B10 | ✗ | 무관 | "상사 X가 물은 질문 Y for 클라이언트 Z" 추적성 없음 | ① anchor 핵심 맥락 추적성 미정 | Critical |
| B11 | △ | 무관 | 답변이 *어떤 형식으로 사용자에게 전달*되는가 | ① 답변 미전달 시 시스템 가치 0 | Critical |
| B12 | △ | 모델 변경 시 답변 변동 추적 불가 | 모델 변경 시 답변 변동 추적 불가 | ① Annex 22 컴플라이언스 위험 | Critical |
| B13 | △ | 무관 | 시스템이 *작동한다*는 판정 기준 없음 → debug 불가 | ① 자동 구현 *완료 기준* 객관성 미정 | Critical |
| B14 | △ | Annex 22 "동적 LLM critical 금지" *런타임 강제* 부재 | Annex 22 *런타임 강제* 부재 | ① GMP critical 영역 무단 진입 위험 | Critical |
| B15 | △ | PyMuPDF AGPL violation 사용자 모르게 발생 가능 | 무관 | ① ② 라이선스 위반 책임 사용자 | Critical |
| B16 | △ | 무관 | 비행기/네트워크 단절 시 답변 가능 여부 미정 | 보조 | Major |
| B17 | △ | 무관 | HIPAA BAA 없는 iCloud 자동 sync 시 추가 컴플 위반 | 보조 | Major |

**최종 판정**:
- **BLOCKER 8건**: B1, B2, B3, B4, B5, B6, B7, B8 — 시나리오 α 또는 β의 첫 단계에서 *즉시 정지*시키거나 사용자 목적 ①·②를 *직접* 훼손
- **Critical 7건**: B9-B15 — 운영 단계에서 시스템 *유효성* 또는 *컴플라이언스* 위협
- **Major 2건**: B16, B17 — 보조 시나리오

> **단정 회피 self-disclose**: 본 판정은 *성찰의 결과*이며 *최종 우선순위 단정*이 아니다. P0/P1 격상은 §6.9 V-Reflect-* 사용자 결정 변수에 위임.
>
> **합성 침투도 박제 (§0.1.2.1 §6.7.3 행)**: B1-B17 식별 사실(4단 역방향) ~100% source(부모 의도 + r02·r03·r04 raw) / BLOCKER/Critical/Major 분류 ~100% 성찰 합성. V-Reflect-1 사용자 결정 직결.

---

## §6.8 BLOCKER 3건 추가 심층조사 결과 (B1·B6·B7) — 부모 의도 박제

> **출처**: 본 §6.8은 4단 역방향 읽기에서 BLOCKER 판정된 8건 중 *외부·부모 코드 직접 분석으로 닫힐 수 있는 3건*(B1·B6·B7)에 대한 1개 general-purpose teammate 심층조사 결과 박제. 부모 프로젝트(`/Users/alani/Desktop/ai_main/AgenticWorkflow-main`) 30+ 파일 직접 Read 결과.
>
> **teammate 메타** (재현성):
> - 호출 시점: 2026-04-29 (asia/seoul)
> - subagent_type: general-purpose
> - agentId: a1d7c36bd9de92461
> - tool_uses: 46
> - duration_ms: 394022
> - LOCAL 태그: 모든 옵션에 명시
>
> **나머지 BLOCKER 5건**(B2·B3·B4·B5·B8)은 외부 정보로 닫히지 않거나 사용자 결정·라운드 추가 필요 — round-05+ 트리거 후보로 §6.9에 박제.

### §6.8.1 (B1) PRD → 자동 구현 진입 메커니즘

**부모 의도 (Read 결과)**: 부모는 "PRD → 30+ 컴포넌트 자동 구현"의 공식 슬래시 명령을 **정의하지 않는다**. 가장 가까운 후보는 두 도구다.

| 도구 | 위치 (절대 경로) | 역할 | LOCAL |
|---|---|---|---|
| `workflow-generator` 스킬 | `.claude/skills/workflow-generator/SKILL.md` | **설계용** — PRD/아이디어 → workflow.md 생성. *실행 트리거 없음* | LOCAL-OK |
| `prompt-runner` (`/run-prompts`) | `prompt-runner/run.py` + `prompts/NNN.txt` + `state.json` | **실행용** — 사전 분해된 텍스트 프롬프트 시퀀스 110개를 subprocess로 자동 실행. resume 가능, AUTO_RESPOND_PATTERNS 한국어 지원 | LOCAL-OK |

**핵심 단서 (verbatim)**: `AGENTICWORKFLOW-USER-MANUAL.md` §6.1 "Phase 1 workflow-generator → Phase 2 워크플로우 구현" 명시. 그러나 **Phase 1 → Phase 2 *트리거*는 박제 안 됨**. workflow-template.md §Implementation은 "도메인 작업"을 가리키지 *자식 시스템 자체를 코드로 만드는 메타 단계*를 가리키지 않음. `/install`은 인프라 검증, `/maintenance`는 건강 검진 — 자식 구현 트리거 아님.

**6 옵션 매트릭스**:

| # | 옵션 | LOCAL | 강점 | 약점 |
|---|---|---|---|---|
| **I-1** | workflow-generator → workflow.md → 사용자가 "이 workflow를 구현해줘" 한 번 명령 | `LOCAL-OK` | 부모 공식 진입로 부합 | 30+ 컴포넌트는 200K 컨텍스트 초과 가능. **공식 자동 트리거 없어 사용자가 매 단계 수동 지시** |
| **I-2** | PRD를 30~110개 prompts/NNN.txt로 사전 분해 → `/run-prompts` 한 번 호출 | `LOCAL-OK` | 부모 안에서 가장 검증된 결정론적 자동 진행. 재부팅·rate limit 강건 | PRD→prompts 분해 자체가 선행 |
| **I-3** | workflow.md 안에 *자기 구현 단계*를 Implementation phase로 박제 + 4계층 검증 | `LOCAL-OK` | 자식 구현에 L0/L1/L1.5/L2 그대로 적용 | 30+ 단계 1 세션 못 끝남 → restore_context 의존 |
| **I-4** | 5청크 분해(setup/skeleton/MCP/integration/test) + 청크별 단일 세션 | `LOCAL-OK` | 컨텍스트·rate limit 회피, 청크 끝마다 사용자 검토 | 청크 경계 설계 실수 시 의존 충돌 |
| I-5 | 외부 도구 위임(Cursor·Computer Use) | `LOCAL-BLOCKED` | 광범위 자동 코드 생성 | **anchor② 위반** — 식별 목적만 |
| **I-6** | I-1 + Genome Inheritance Protocol(SKILL.md 184-188)로 자식 게놈 9요소 구조적 내장 | `LOCAL-OK` | 부모 의도에 가장 충실 | "두 번째 명령(이대로 구현하라)" 부재 — **B-Impl 핵심 공백** |

**우선순위 후보** (단정 금지):
- **C-1 (가장 부모 의도 부합)**: I-6 + I-3 + I-4 결합. 단점은 "두 번째 명령"이 부모에 정의 안 되어 PRD에서 직접 정의해야.
- **C-2 (가장 결정론적)**: I-2. 부모가 *실제 사용 중*인 자동 실행 메커니즘. 단점은 PRD→prompts 분해 자체가 선행.
- **C-3 (혼합)**: C-1 → C-2. workflow-generator 설계 깊이 + prompt-runner 결정성 동시 활용.

**미정의 공백**: G-1 부모는 "PRD → 30+ 컴포넌트 자동 구현"의 공식 트리거 슬래시 명령 미정의 / G-2 workflow.md Implementation phase는 도메인 작업이지 메타 단계 아님 / G-3 30+ 컴포넌트 1 세션 처리 검증 사례 없음 / G-4 prompt-runner는 110개 prompts.txt가 사전 작성되어야 시작 — 분해기 부재 / G-5 launchd LaunchAgent / 2 custom MCP / sqlite-vec / LanceDB 등 부모 미경험 컴포넌트 / G-6 (team) 단계 30+ 병렬 시 SOT 단일 쓰기 충돌 / G-7 rate limit·재부팅 시 prompt-runner만 명시 resume 지원.

### §6.8.2 (B6) 메타 부모 → 자식 시스템 디렉터리·자산 상속 모델

**부모 의도 (Read 결과)**: USER-MANUAL §6 verbatim — *"아래 파일들은 이 코드베이스로 새 프로젝트를 만들 때 해당 프로젝트 내에 생성하는 것입니다. AgenticWorkflow 코드베이스 자체에는 이 파일들이 없는 것이 정상입니다."* → **자식은 *별도 프로젝트 디렉터리*에 거주**가 부모의 강한 단서. 부모 디렉터리는 순수 메타 코드베이스. setup_init.py line 311-315는 `state.yaml` 존재 = active workflow 표지로 사용 — 부모 자체에 state.yaml 없음 검증.

**5 옵션 비교 매트릭스**:

| 옵션 | 위치 | LOCAL | SOT 충돌 | CLAUDE.md 계층 | hooks 공유/격리 | DNA 검증(W1-W8) | CCP 전파 |
|---|---|---|---|---|---|---|---|
| (a) sub-folder `AgenticWorkflow-main/qa-system/` | 부모 안 | `LOCAL-OK` | setup_init이 sub-folder state.yaml 미검출 → **검증 우회 위험** | 부모-자식 충돌 | 부모 hook이 자식에 자동 작동 — 부모 work_log.jsonl 오염 | 가능 but 부모 오염 시 무의미 | 자식 변경이 부모 영향 위험 |
| (b) symlink `~/qa/ → ../.claude/hooks/` | 부모 밖 | `LOCAL-OK` | 분리 | 분리 | 부모 hook 업데이트 자동 전파(양날). `$CLAUDE_PROJECT_DIR` 해석 OS 의존 | 안전 | 자식만 — 단 부모 hook 변경 시 자동 영향 |
| **(c) 별도 디렉터리 + 자산 *복사*** `~/qa/` | 부모 밖 | `LOCAL-OK` | 완전 격리 | 분리 | hooks 사본. 수동 sync. soul.md "내장" 부합 | 안전 + parent_genome.version 추적 | 완전 격리 |
| (d) git worktree | 부모 worktree | `LOCAL-OK` | 부모 main hook이 worktree에서 작동 | git tracked — conflict 위험 | 공유 | 경계 흐림 | 위험 |
| (e) in-place transformation | 부모 = 자식 | `LOCAL-OK` (위치 차원) | 부모 메타성 상실 | 부모 정체성 파괴 | 격리 불가 | 부모 자체에 적용 — 정합성 깨짐 | 의미 상실 |

**우선순위 후보** (단정 금지):
- **P-Iso-A (가장 격리·부모 의도 부합)**: 옵션 **(c) 별도 디렉터리 + 자산 복사**. USER-MANUAL §6 + soul.md §0 "내장" + parent_genome.version 추적 + SOT/CCP 완전 격리.
- **P-Iso-B (중간)**: 옵션 (b) symlink — 부모 evolution 자동 추종. 단 `$CLAUDE_PROJECT_DIR` 검증 필요.
- **P-Iso-C (피해야 할)**: 옵션 (e) in-place — soul.md §0 위반.

**미정의 공백**: G-Iso-1 workflow-generator/SKILL.md는 *위치* 미정의 / G-Iso-2 parent_genome.version은 "워크플로우 생성 시점 날짜"만 정의 — *경로*나 *상속 방식* 미박제 / G-Iso-3 sub-folder(a) 시 CLAUDE.md 자동 로드 우선순위 모호 / G-Iso-4 symlink(b) 시 macOS `realpath`·`$CLAUDE_PROJECT_DIR` 해석 OS 의존 / G-Iso-5 sub-folder(a) 시 부모 PostToolUse hook이 자식 작업에 작동 → 부모 work_log 오염 / G-Iso-6 launchd LaunchAgent sub-folder 시 PID 충돌 가능.

### §6.8.3 (B7) 자동 구현 *진행 가시성* 패턴

**부모 의도 (Read 결과)**: 부모는 진행 가시성을 **3단 구조**로 박제:

| 단계 | Hook | 파일 | 역할 | LOCAL |
|---|---|---|---|---|
| 즉시(매 도구 사용) | PostToolUse | `update_work_log.py` → work_log.jsonl | 9개 도구 추적 + 75% 토큰 임계 시 proactive save | `LOCAL-OK` |
| 세션 종료 시 | Stop | `generate_context_summary.py` → snapshot + knowledge-index.jsonl | 5KB 증분, "If SessionEnd fails, this is the safety net" | `LOCAL-OK` |
| 세션 시작 시 | SessionStart | `restore_context.py` → `[CONTEXT RECOVERY]` 표면화 | RLM pointer + brief summary | `LOCAL-OK` |

**사용자 능동 조회 진입점**: `query_workflow.py --dashboard / --weakest-step / --retry-summary / --blocked` — 4 mode 박제. **단 slash command로 노출 안 됨**(코드 무능 사용자가 직접 python3 호출해야).

**부모는 외부 알림 채널을 일급 시민으로 두지 않음**: settings.json line 11에서 `Bash(osascript *)` deny rule. Telegram MCP / push notification 사용처 0건. → **자식 시스템 PRD에서 새로 박제해야 한다.**

**10 옵션 매트릭스**:

| 옵션 | 채널 | LOCAL | 친화도 | 자리 비움 강건 |
|---|---|---|---|---|
| U-1 | CLI dashboard `python3 query_workflow.py --dashboard` | `LOCAL-OK` | 낮음 | 능동만 |
| U-2 | `/status` slash 신설 → query_workflow.py 호출 | `LOCAL-OK` | 중 | 능동만 |
| U-3 | statusline (`~/.claude/settings.json` statusLine) | `LOCAL-PARTIAL` (부모 미사용) | 높음 | 화면 활성 시만 |
| **U-4** | **Telegram MCP outbound — 진행률·에러·`(human)` 질문 push** | `LOCAL-PARTIAL` | **매우 높음(폰 진동)** | **매우 강건** |
| U-5 | macOS Notification Center(osascript NSUserNotification) | `LOCAL-BLOCKED`(deny rule) → 풀면 `LOCAL-OK` | 높음 | 화면 잠금 후 누적 |
| U-6 | TaskCreate/TaskUpdate/TaskList | `LOCAL-OK` | 중 | 세션 활성 시만 |
| U-7 | AskUserQuestion | `LOCAL-OK` | 매우 높음 | 사용자 자리 있을 때만 |
| U-8 | `loop` skill / ScheduleWakeup | `LOCAL-OK` | 중 | 세션 활성 시만 |
| **U-9** | **/loop dynamic + Telegram out** | `LOCAL-PARTIAL` | **높음** | **매우 강건** |
| U-10 | state.json 직접 조회(prompt-runner mode) | `LOCAL-OK` | 낮음 | 능동 |

**자동 구현 *재개 가능성* 검토**:

| 시나리오 | 부모 메커니즘 | 가능 여부 |
|---|---|---|
| Anthropic API rate limit | run.py `run_with_retry` + state.json | `LOCAL-OK` |
| 세션 종료 / `/clear` | SessionEnd → save_context.py | `LOCAL-OK` |
| 컨텍스트 75% 임계 | proactive save | `LOCAL-OK` |
| macOS 재부팅 | Stop hook 매 응답 후 영속 | `LOCAL-OK` |
| Claude Code 프로세스 사망 | state.json + work_log + snapshot 영속 → restore | `LOCAL-OK` |
| **30+ 컴포넌트 도중 *밤새 떠남*** | run.py `/resume-prompts` 결정론적 / workflow-generator 모드 *확률적* | `LOCAL-PARTIAL` |

**우선순위 후보** (단정 금지):
- **P-UX-A (자리 비움 강건)**: autopilot 활성 + Telegram MCP push + `/status` slash + Decision Log
- **P-UX-B (균형)**: autopilot + statusline + `/status` + AskUserQuestion(critical만)
- **P-UX-C (가장 결정론적)**: prompt-runner mode + state.json + macOS Notification
- **P-UX-D (가장 코드 무능 친화)**: P-UX-A + `/loop dynamic` 멈춤 감지 → telegram push

**미정의 공백**: G-UX-1 query_workflow.py slash 미노출 / G-UX-2 외부 알림 일급 미박제 (osascript deny) / G-UX-3 autopilot 자동 승인 시 critical 결정도 자동 → 사용자 깨어났을 때 되돌리기 어려움 / G-UX-4 autopilot 비활성 시 사용자 30번 응답 부담 / G-UX-5 prompt-runner는 결정론, workflow.md 기반은 LLM 확률적 / G-UX-6 launchd 등록 sudo 차단됨 / G-UX-7 폰 push 부재 / G-UX-8 restore_context는 `[CONTEXT RECOVERY]` 텍스트만 — 사용자가 *읽고 Read tool* 명령해야.

### §6.8.4 종합 — 본 심층조사가 닫지 못한 것

부모 프로젝트는 다음 3가지를 박제하지 않았다 — *PRD가 직접 박제해야 함*:

1. **B1**: PRD 1개 → 30+ 컴포넌트 자동 구현의 *공식 진입 슬래시 명령*. workflow-generator(설계)와 prompt-runner(텍스트 시퀀스 실행) 사이의 다리 부재.
2. **B6**: 자식 디렉터리 *위치*와 부모 자산 *상속 방식*. USER-MANUAL §6 "별도 프로젝트" 강한 단서만 박제 — symlink/copy/sub-folder는 사용자 결정.
3. **B7**: *외부 알림 채널*(Telegram, macOS Notification). 부모는 *내부 영속 메모리*는 강건하나 폰 push 일급 시민 아님.

**teammate가 직접 Read한 부모 파일** (재현성 박제):
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/CLAUDE.md`
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/soul.md`
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/AGENTS.md` (1-270, 419-620)
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/AGENTICWORKFLOW-USER-MANUAL.md` (19-560)
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/AGENTICWORKFLOW-ARCHITECTURE-AND-PHILOSOPHY.md` (87-225)
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/skills/workflow-generator/SKILL.md`
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/skills/workflow-generator/references/workflow-template.md` (1-120)
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/skills/workflow-generator/references/claude-code-patterns.md` (300-420)
- `.claude/commands/install.md`, `maintenance.md`, `run-prompts.md`, `setup-prompts.md`, `resume-prompts.md`
- `.claude/hooks/scripts/setup_init.py`, `query_workflow.py`, `update_work_log.py`, `generate_context_summary.py`, `restore_context.py`
- `.claude/settings.json`
- `docs/protocols/autopilot-execution.md` (1-120)
- `prompt-runner/run.py` (1-300), `manifest.json`, `prompt-refining-strategy.md` (1-100)
- `prompt-runner/prompts/001.txt`, `002.txt`
- `prompt/prd_teammate_executable.md` (1-120)

---

## §6.9 신규 사용자 결정 변수 12건 + 성찰 결과 P0/P1 격상 변수

> **본 §6.9의 위치**: §0.6의 33건 미해결 변수와 *직교 차원*으로 박제. 본 12건은 4단 역방향 읽기 + B1·B6·B7 심층조사에서 도출된 *PRD 진입 전 닫혀야 할 추가 변수*. 단정 회피: P0/P1 격상은 사용자 결정 변수 V-Reflect-* 박제로 위임.

### §6.9.1 12 신규 사용자 결정 변수 통합 표

| 변수 # | 결정 사항 | 옵션 (3개씩, P4 규칙) | LOCAL 영향 | BLOCKER 매핑 |
|---|---|---|---|---|
| **V-1** | 자동 구현 *명령 형식* | (a) workflow-generator + 추가 슬래시 명령 신설(`/build-from-workflow`) (b) prompt-runner + PRD→prompts 분해 사전 작업 (c) 둘 다 + 사용자 선택권 | `LOCAL-OK` 모든 옵션 | B1 |
| **V-2** | 청크 경계 (Chunking) | (a) 5단계(setup/skeleton/MCP/integration/test) (b) 컴포넌트 유형별 6단계(agents/skills/commands/hooks/scripts/MCP) (c) prompt-runner CLEAR_POSITIONS 패턴 | `LOCAL-OK` | B1 |
| **V-3** | 재시작·resume 전략 | (a) prompt-runner state.json 의존 (b) workflow.md SOT(state.yaml) + restore_context.py 의존 (c) 둘 다 병렬 운영 | `LOCAL-OK` | B1 / B7 |
| **V-4** | 자식 게놈 유전 강도 | (a) Inherited DNA 섹션만 — workflow.md 박제 (b) hook scripts·SOT 스키마·검증 스크립트까지 *복사* 유전 (c) symlink 유전 | `LOCAL-OK` | B1 / B5 / B6 |
| **V-Iso-1** | 자식 디렉터리 위치 | (a) `~/qa/` (별도 — P-Iso-A 권장) (b) `AgenticWorkflow-main/qa-system/` (sub-folder — 위험) (c) `~/Documents/qa-ai/` (별도, 다른 위치) | `LOCAL-OK` | B6 |
| **V-Iso-2** | 부모 자산 상속 방식 | (a) 복사(부모와 시간 디커플링) (b) symlink(부모 evolution 자동 추종) (c) 부분 복사 + 부분 symlink (예: skills는 symlink, hook scripts는 복사) | `LOCAL-OK` | B6 |
| **V-Iso-3** | 부모 evolution 추적 | (a) parent_genome.version으로 SHA 박제, 수동 sync (b) `update-from-parent` 슬래시 명령 신설 (c) 추적 안 함 | `LOCAL-OK` | B5 / B6 |
| **V-Iso-4** | 자식 git 관리 | (a) 자식 자체 git repo (b) 부모 monorepo 안의 별도 path (c) git 미사용 | `LOCAL-OK` | B6 / B17 |
| **V-UX-1** | 자리 비움 알림 채널 | (a) Telegram bot push (b) macOS Notification(deny rule 풀고) (c) 둘 다 | `LOCAL-PARTIAL` (Telegram 시) / `LOCAL-OK` (Notification 시) | B7 / B11 |
| **V-UX-2** | 진행 조회 방식 | (a) `/status` slash command (b) Telegram bot에 `/status` 명령 보내면 응답 (c) 둘 다 | `LOCAL-OK` ~ `LOCAL-PARTIAL` | B7 |
| **V-UX-3** | (human) 응답 정책 | (a) 모두 autopilot 자동 (b) critical만 사용자 응답 대기 (c) 모두 사용자 응답 대기 (코드 무능 사용자에게는 부담) | `LOCAL-OK` | B7 / B9 |
| **V-UX-4** | 재개 신뢰도 | (a) prompt-runner state.json 결정론적 (b) workflow.md SOT + restore_context 확률적 (c) 두 메커니즘 병렬 운영 (이중화) | `LOCAL-OK` | B7 |

### §6.9.2 성찰 결과 우선순위 격상 변수 (V-Reflect-*) — 사용자 결정 위임

> **단정 회피 self-disclose**: 본 §6.9.2는 §6.7.3 BLOCKER/Critical/Major 판정을 *최종 P0/P1 격상*으로 단정하지 않는다. 사용자가 PRD 진입 전 본 표로 결정.

| 변수 # | 결정 사항 | 옵션 (3개씩) | 영향 |
|---|---|---|---|
| **V-Reflect-1** | BLOCKER 8건의 우선순위 | (a) 모두 §5.3 P0와 동급으로 격상(P0 → 12건) (b) BLOCKER 8 → P0, Critical 7 → P1, Major 2 → P2 (c) 사용자가 항목별 직접 결정 | §5.3 P0 표 / §0.6 누적 합계 |
| **V-Reflect-2** | 처리 라운드 분리 | (a) 본 §6.7-§6.9를 final 본문 일부로 통합(현 상태) (b) round-05를 "성찰 결과 입력 라운드"로 신설 — BLOCKER 8 + Critical 7 + Major 2 + 12 V-* + Q-α/λ/ω 통합 (c) PRD 작성 단계에서 직접 흡수 | round-05 디렉터리 / framework PHASE 1 5×2 |
| **V-Reflect-3** | B3·B10·B14 추가 teammate 심층조사 | (a) 즉시 시행 (외부 정보 보강 — answer schema 표준 / 맥락 메타 모델 / Critical 영역 분류기) (b) round-05+ 트리거 후 (c) 시행 안 함 | 토큰 비용 / 외부 정보 신뢰성 |
| **V-Reflect-4** | 추가 라운드 트리거 후보 | (a) round-05 = 사용자 입력 라운드 (33+8건 일괄) (b) round-05 = 메타-점검 라운드 (T8이 빠뜨린 것 + B1-B17 검증) (c) round-05 = Golden eval set + InfoSec 라운드 | round-05 framework·소요 |
| **V-Reflect-5** ⚠️ | 성찰 종료 기준 (2026-04-29 마지막 성찰 — P0-2 / M-4 해소) | (a) 신규 발견 0건 2회 연속 시 종료 — *결정론적 종료 조건* (b) 사용자 명시 종료 선언 — *수동 종료* (c) round-05 진입 직전 시간 한도 cutoff — *시간 기반 종료* | 무한 재귀 차단 / PRD 진입 시점 / *마지막 성찰* 자체에 본 변수 적용 시 (a) 조건 미충족 → 다음 turn 추가 성찰 가능 |

> **V-Reflect-5 자기 적용 박제 (M-4 단정 회피)**: 본 마지막 성찰은 6 신규 메타-층위 발견(M-1~M-6) → V-Reflect-5 (a) "신규 발견 0건 2회 연속" 미충족 → *원칙적으로 다음 성찰 가능*. 그러나 사용자가 V-Reflect-5 (b) "마지막 성찰 종료 선언"을 명시할 경우 (a) 조건 미충족이어도 종료. **본 turn에 사용자 종료 선언 부재 시 V-Reflect-5는 *결정 대기*로 박제 — round-05+ 또는 PRD 진입 직전 결정 필요**.

### §6.9.3 사용자 목적 ① ② 정합성 점검표

| 사용자 목적 verbatim | 본 보강 후 final 정합성 | 위험 |
|---|---|---|
| ① "사용자의 로컬 컴퓨터에서 자동 구현하는 AI agentic workflow automation system의 PRD.md 작성" | §6.7 BLOCKER 8건이 *모두* PRD 진입 전 닫혀야 함을 박제. §6.8 부모 의도 추정 박제 — *완전 자동 구현*의 진입로(B1)·격리 모델(B6)·진행 가시성(B7) 옵션 매트릭스 박제. **단정 부재** | V-Reflect-1·V-Reflect-2 결정 전까지 PRD 본문 작성 차단. ABSOLUTE ANCHOR ③ 정합 |
| ② "사용자는 코드 구현 능력이 전혀 없다. Claude Code가 사용자 의도를 파악해 처음부터 끝까지 완벽하게 자동 구현해주는 agentic workflow" | §6.8 P-UX-D(autopilot + Telegram + /loop dynamic) 박제. AskUserQuestion·autopilot 결합 가능성 박제. **단정 부재** | V-UX-3 (human) 응답 정책에 따라 ② 정합성 변동. autopilot 자동 승인 시 critical 결정 자동 위험 — V-UX-3 (b) "critical만 사용자 응답 대기" 권장 후보 |

### §6.9.4 LOCAL 태그 보존 검증

본 §6.7-§6.9 추가 후 LOCAL 태그 매트릭스 무결성:

| 차원 | 보강 전 | 보강 후 | 변동 |
|---|---|---|---|
| LOCAL-OK | ~218 | ~218 + 신규 옵션 (V-1~V-4 모두 / V-Iso-1~4 모두 / V-UX-2 일부 / V-UX-3 모두 / V-UX-4 모두) | ✅ 누적 증가 |
| LOCAL-PARTIAL | ~78 | ~78 + 신규 옵션 (V-UX-1 (a) Telegram / V-UX-2 (b) Telegram bot / B7 U-3 statusline·U-4 Telegram·U-9 /loop+Telegram) | ✅ |
| LOCAL-BLOCKED | ~36 | ~36 + 식별 (B1 I-5 외부 도구 / B7 U-5 osascript deny rule) | ✅ 식별 목적만, 권고 없음 |
| LOCAL-ANCHOR-EXEMPT | 2 | 2 (Codex CLI / gemini-cli) — 본 보강에서 변동 없음 | ✅ |

**판정**: 절대 기준 ② "데이터 외부 전송 ZERO" 충족. 모든 신규 옵션에 LOCAL 태그 명시. anchor② 위반 옵션은 *식별 목적*만이며 권고에서 강제 배제.

### §6.9.5 V-Reflect-1 우선순위 통합 가이던스 (2026-04-29 적대적 성찰 — C-9 해소)

> **본 §6.9.5의 위치**: 적대적 에이전트 C(6개월 후 유지보수자)가 식별한 *방어 불가 BLOCKER* — §6.7.3 BLOCKER 8 vs §5.3 P0 4 = *PRD 진입 차단 기준 통합 미정*. V-Reflect-1 결정 시 사용자가 *통합 12 vs 단계 도입 8 vs 항목별 결정* 즉각 비교 가능하도록 옵션·영향·근거 매트릭스 박제.
>
> **단정 회피 self-disclose**: 본 §6.9.5는 *결정 보조 표*. 우선순위 단정은 사용자에게 위임. §5.3 self-disclose(Q-λ 격상)와 §6.7.3 self-disclose(BLOCKER ≠ P0 단정)가 *서로 다른 격상 기준* — 본 §6.9.5는 *기준 통일 시도가 아닌 옵션 매트릭스*.

**3 옵션 비교**:

| 옵션 | 통합 결과 | 근거 | PRD 진입 차단 변수 수 | 닫힘 비용 (사용자 결정 부담) |
|---|---|---|---|---|
| **(a) 통합 12건** (BLOCKER 8 + P0 4 모두 P0 동급) | Q-α / Q-λ / Q-ω-A / Q-ω-J + B1 / B2 / B3 / B4 / B5 / B6 / B7 / B8 | 본 final §6.7.3 단정 회피 + §5.3 단정 회피 양쪽 *동등 강도* 박제 → 통합 시 *최소 차단 set*이 12 | 12 | 가장 높음 — 사용자가 12 변수 일괄 답변 |
| **(b) 단계 도입 — P0 4 → BLOCKER 4 추가** | Phase A: P0 4건 (Q-α/λ/ω-A/ω-J) / Phase B: BLOCKER 4건 (B1·B6·B7·B8 — 8건 중 시나리오 첫 단계 차단 직결) | §5.3 self-disclose("source 충실 — Q-λ Critical") + §6.7.3 시나리오 α/β("B1·B6·B7·B8이 시나리오 첫 단계 차단") + §6.9.3 사용자 목적 정합성 | 4 + 추가 4 = 8 (단계 도입) | 중간 — Phase A 4 + Phase B 4 |
| **(c) 사용자 항목별 결정** (per-variable user policy) | 12 변수 각각 P0/P1/P2 사용자 결정 후 통합 | 단정 회피 정신 가장 강함 + V-Reflect-1 (c) 정합 | 가변 (사용자 답변 후 결정) | 낮음 (점진) but 비결정적 |

**옵션별 영향 매핑 (12 변수 → PRD 섹션)**:

| 변수 | 옵션 (a) 영향 § | 옵션 (b) 영향 § | 옵션 (c) 영향 § |
|---|---|---|---|
| Q-α | §0 / §3 / §5 / §16 | Phase A (P0 즉시) | 사용자 결정 후 |
| Q-λ | §1 / §6 / §10 | Phase A (P0 즉시) | 사용자 결정 후 |
| Q-ω-A | §5 AUTH | Phase A (P0 즉시) | 사용자 결정 후 |
| Q-ω-J | §11 RELIABILITY | Phase A (P0 즉시) | 사용자 결정 후 |
| B1 (자동 구현 진입) | §5.4 / §0.10 | Phase B | 사용자 결정 후 |
| B2 (대화형 입력 절차) | §0.6.1~3 옵션 매트릭스 + AskUserQuestion | (옵션 (b) 미포함 — V-Reflect-1 (b) 채택 시 Phase C 후순위) | 사용자 결정 후 |
| B3 (answer schema) | §EXPORT / V-Reflect-3 추가 teammate | (Phase C 후순위) | 사용자 결정 후 |
| B4 (first answer 시나리오) | §운영 시나리오 | (Phase C 후순위) | 사용자 결정 후 |
| B5 (W1-W8 검증) | §0.10 + V-4 | (Phase C 후순위) | 사용자 결정 후 |
| B6 (자식 디렉터리·상속) | §3.16.3 + V-Iso-1·2·3·4 | Phase B | 사용자 결정 후 |
| B7 (진행 가시성) | V-UX-1·2·3·4 | Phase B | 사용자 결정 후 |
| B8 (메인 트리거 UX) | §3.8 default 결정 + V-UX | Phase B | 사용자 결정 후 |

**근거 reference**:
- 옵션 (a) 정합 근거: §6.7.3 단정 회피 self-disclose ("BLOCKER 판정은 *성찰의 결과*") + §5.3 self-disclose ("synthesizer 격상") — 양쪽 단정 회피이므로 통합 시 *최대 set*가 보수적
- 옵션 (b) 정합 근거: §5.3 source 충실 ("r02·r04 source는 P0 3건") + §6.7.3 시나리오 α/β (B1·B6·B7·B8이 시나리오 첫 단계 차단) — *물리적 차단* 직결 4건만 P0 추가
- 옵션 (c) 정합 근거: ABSOLUTE ANCHOR ③ "단정 회피" 가장 강함

**연쇄 영향**:
- V-Reflect-1 (a) → V-Reflect-2 (a/b) 어느 것도 가능 (변수 12개 부담)
- V-Reflect-1 (b) → V-Reflect-2 (b) "round-05 성찰 결과 입력 라운드" 정합도 높음 (Phase A·B 단계 도입)
- V-Reflect-1 (c) → V-Reflect-2 (a) "본 final 통합" 정합도 높음 (점진 결정)

**Phase 0 진입 시 차단 변수 감축 (§5.4 Phase 0 cross-ref)**:
- 옵션 (a) 12건 → Phase 0 진입 시 Q-α + Q-λ 2건만 필수 (Q-ω-A·J 미루기 가능)
- 옵션 (b) Phase A 4건 → Phase 0 진입 시 동일 2건
- 옵션 (c) 가변 → Phase 0 진입 시 동일 2건

**LOCAL 태그**: 본 §6.9.5는 *결정 가이던스* — LOCAL 영향 0. 의사결정이 LOCAL anchor 침해하지 않음을 검증 (a/b/c 모두 anchor② 충족).

### §6.9.6 부재 결정 (Cancellation Decision) 변수 박제 (2026-04-29 마지막 성찰 — P1-3 / M-6 해소)

> **본 §6.9.6의 위치**: 마지막 성찰 M-6(부재 결정 박제 부재) 해소. §0.6 33건 + §0.7 4건 + §0.8 10건 + §6.7.2 17건 + §6.9.1 12건 + §6.9.2 5건(V-Reflect-5 추가) = 81 결정 변수가 *모두* "어떻게 만들 것인가"에 집중. *시스템을 만들지 않거나 축소·폐기할 결정 변수*는 박제 부재. 본 §6.9.6은 3 신규 V-Cancel 변수 박제.
>
> **단정 회피 self-disclose**: 본 §6.9.6은 *옵션 박제* — 부재 결정 자체는 사용자 결정. 절대 기준 1(품질) "만들지 않는 게 최고 품질" 가능성 보존. 본 §6.9.6 추가 시 §0.9 통합 변수 카운트 80 → 84 갱신 필요(자동 sync 부재 — §0.9.4 정합).

| 변수 # | 결정 사항 | 옵션 (3개씩) | LOCAL 영향 | 트리거 시점 |
|---|---|---|---|---|
| **V-Cancel-1** | 시스템 부재 결정 (전체 폐기) | (a) Q-λ 답변 결과 anchor② "추론까지 100% 로컬"이면 Claude Code 기반 시스템 폐기 + Ollama-only round-N 진입 / (b) Q-ω-A License 확약 불가 시 Codex/Gemini 미사용 + Phase 0 단독 운영 / (c) 부재 결정 안 함 (현 진행) | LOCAL-OK | P0(Q-λ / Q-ω-A) 답변 후 |
| **V-Cancel-2** | 시스템 축소 결정 | (a) Phase 0 단독 운영 (5 컴포넌트만, Phase 1·2·3 진입 안 함) / (b) Phase 1까지만 (Phase 2·3 진입 안 함) / (c) 축소 안 함 (Phase 1 → 2 → 3 진입) | LOCAL-OK | Phase 0 30일 운영 후 |
| **V-Cancel-3** | round-05+ 진행 중단 결정 | (a) 마지막 성찰 종료 후 round-05 미진행 — PRD 진입 직행 / (b) round-05 1회만 진행 후 PRD 진입 / (c) round-05+ 다회 진행 (V-Reflect-2 (b) 정합) | LOCAL-OK | V-Reflect-5 결정 후 |

**부재 결정의 근거 (verbatim 박제)**:
- 절대 기준 1 "최종 결과물의 품질" — *만들지 않는 게 최고 품질*인 시나리오: (i) 본 시스템이 사용자 #1 목적을 충분히 충족하지 못하면 미진행 (ii) 라이선스 위반 위험이 높으면 미진행 (iii) 운영 비용이 가치를 초과하면 미진행
- soul.md §0 "부모 유전" — *부재 결정도 유전 가능*: 자식 시스템이 부모와 동일하게 *부재 결정 변수*를 박제해야 정합 (W1-W8 외 9번째 게놈 후보)

**관계 매핑**:
- V-Cancel-1 ↔ Q-λ / Q-ω-A 직결 (P0 답변 결과에 따라 trigger)
- V-Cancel-2 ↔ §5.4 Phase 0·1·2·3 (단계 도입 로드맵 의존)
- V-Cancel-3 ↔ V-Reflect-2 / V-Reflect-5 (성찰 종료 결정 의존)

**LOCAL 태그**: 모든 V-Cancel 옵션 LOCAL-OK. *부재 결정*이 anchor② 침해하지 않음.

---

# §7. 부록

## §7.1 Manifest 재현 — 제거 (2026-04-29 trim, R1)

> **trim 박제**: 직전 버전(20줄)은 §0.1 frontmatter `total-source-files: 92` + `authoritative-sot: prd-research/_meta/manifest.yaml`과 *완전 중복* — 본인 자인 "(단축, `_meta/manifest.yaml` 채택)". 정보 손실 0. 통계 1줄 인덱스: rounds=4, raw=25 (r01:4+r02:5+r03:8+r04:8), distilled=25, cross-cutting=18, context=16, total=92 (manifest 90 + 2 unaccounted §7.14·§0.8 G-S7 박제), retry-incidents=3 (r04 T1·T5·T8). framework=`prd_teammate_executable.md` (r01) / `Technology_Development_DeepDive_PRD_Teammate_Executable.md` (r02) / `Coding_Implementation_DeepDive_PRD_Teammate_Executable.md` (r03 8 변형) / `External_Integration_DeepDive_PRD_Teammate_Executable.md` (r04 8 변형). r03·r04는 `cross-cutting/framework-deviation.md` 생성.

## §7.2 Assumption-axes 재현 — 제거 (2026-04-29 trim, R2)

> **trim 박제**: 직전 버전은 *내용 0줄, 통합 메모만 1줄*("§0.4·§0.5에 통합") + 향후 라운드 추가 형식 1줄. §0.4·§0.5와 *완전 중복*. SOT는 `_meta/assumption-axes-log.md`. 향후 라운드 추가 시 동일 형식 유지 (채택 축 / 버린 축 / 의존성 / 충돌·중복 점검 / 다음 라운드 영향).

## §7.3 Naming-convention 재현 (`_meta/naming-convention.md` 채택)

> **감사 §B-P1-01 보강**: 본 §7.3은 `_meta/naming-convention.md`의 SOT 재현 박제. 이전 버전은 5줄 요약 — verbatim 박제로 확장.

### §7.3.1 디렉터리 네이밍 (verbatim, source §1)

| 레벨 | 패턴 | 예시 |
|---|---|---|
| 라운드 | `round-NN-{topic-slug}/` | `round-01-prd-direction/` |
| 라운드 내부 | `00-context/`, `raw/`, `distilled/`, `cross-cutting/` | (고정) |
| 종합 | `synthesis/{round-range}-{topic}.md` | `synthesis/r01-r02-merge.md` |
| 메타 | `_meta/` (언더스코어 prefix로 라운드와 분리) | `_meta/manifest.yaml` |

**라운드 번호 (verbatim)**: zero-padded 2자리(01-99). 100차 도달 임박 시 `round-001/` 3자리로 마이그레이션 (정렬 깨짐 방지).

**Topic slug (verbatim)**: 영소문자 + hyphen. 한국어 금지 (파일시스템 호환성).

### §7.3.2 파일 네이밍 (verbatim, source §2)

**Raw 파일** (teammate 원문):
```
raw/teammate-{id}-{role-slug}.md
```
- `id`: 1자리 숫자 (라운드 내 일련번호)
- `role-slug`: kebab-case (예: `workflow-architect`, `scenario-explorer`)

**Distilled 파일** (요약):
```
distilled/teammate-{id}-summary.md
```
- raw와 1:1 대응. frontmatter `source-raw` 필드로 raw 경로 역참조 의무.

**Cross-cutting 파일** (횡단 분석):
```
cross-cutting/{kind}.md
```
- `kind`: `self-validation-3layer`, `parking-lot`, `inter-teammate-questions`, `conflicts`, `consensus` 등.
- 라운드 간 횡단(라운드 N개 통합)은 `synthesis/`로 이동.

**Context 파일** (라운드 컨텍스트):
```
00-context/{kind}.md
```
- `kind`: `original-prompt`, `assumption-axis`, `teammate-config`, `open-questions-for-user` 등.

### §7.3.3 Frontmatter (YAML 메타데이터) — 모든 .md 파일 의무 (verbatim, source §3)

**공통 필수 필드**:
```yaml
---
type: raw | distilled | cross-cutting | context | meta-log | meta-rules | index
round: round-NN
created: YYYY-MM-DD
---
```

**Raw 파일 추가 필드**:
```yaml
teammate-id: 1
teammate-role: workflow-architect
agent-id: <agent UUID>          # 재현성 추적
assumption-axis: "{axis}"
original-prompt-ref: 00-context/teammate-config.md#teammate-1
sources-count: <N>              # 외부 인용 수
local-execution-conflict: true|false   # 절대 기준 ② 위반 가능성
```

**Distilled 파일 추가 필드**:
```yaml
source-raw: raw/teammate-N-{role}.md
distillation-method: "원문의 결론·표·Top-N만 추출, 새로운 종합 없음"
distilled-by: claude-opus-4-7
local-execution-conflict: true|false   # raw에서 상속
```

**Cross-cutting 파일 추가 필드**:
```yaml
sources:
  - raw/teammate-1-{role}.md
  - raw/teammate-2-{role}.md
  ...
analysis-kind: validation | parking-lot | conflicts | consensus | questions
```

**Context 파일 추가 필드**:
```yaml
context-kind: original-prompt | assumption-axis | teammate-config | open-questions
```

### §7.3.4 라운드 추가 절차 (체크리스트, verbatim source §4)

새 라운드 N차 시작 시:
```
[ ] mkdir -p prd-research/round-NN-{slug}/{00-context,raw,distilled,cross-cutting}
[ ] round-NN-{slug}/README.md 작성 (라운드 인덱스)
[ ] _meta/manifest.yaml에 라운드 항목 추가
[ ] _meta/assumption-axes-log.md에 채택·미채택 축 append
[ ] 00-context/ 4개 파일 작성
[ ] teammate 실행 후 raw/ 원문 저장 (변경 금지)
[ ] distilled/ 요약 작성 (frontmatter source-raw 필수)
[ ] cross-cutting/ 분석 작성
[ ] 라운드 README와 root README 갱신
```

### §7.3.5 종합(synthesis) 단계 네이밍 (verbatim source §5)

```
synthesis/r01-only-{topic}.md          # 단일 라운드 종합
synthesis/r01-r02-merge-{topic}.md     # 다중 라운드 통합
synthesis/r01-r05-final-prd-input.md   # PRD 입력 직전 통합
```

종합 파일은 frontmatter `synthesizes-rounds` 필드로 어느 라운드들을 통합했는지 명시.

### §7.3.6 절대 기준 ② 위반 표시 의무 (verbatim source §6)

**Branch A(외부 API)·SaaS·원격 실행 전제를 권고·분석·언급한 모든 파일**은 frontmatter에 다음 박제:
```yaml
local-execution-conflict: true
local-execution-note: "{어떤 권고가 어떤 조건에서 ② 위반 가능한지 1줄}"
```
종합 단계에서 이 플래그를 grep하여 충돌 자동 탐지 가능.

### §7.3.7 변경 통제 (verbatim source §7)

이 파일(`naming-convention.md`)을 수정할 때:
- 절대 기준 3 (CCP) 적용: Step 1 의도 → Step 2 영향 범위 → Step 3 변경 설계
- 변경 이유는 `synthesis/` 또는 별도 ADR로 기록 (DECISION-LOG 패턴)
- 하위 호환성 깨지면 마이그레이션 SOP 동봉

## §7.4 LOCAL 태그 매트릭스 — 25 raw 합산 — 제거 (2026-04-29 trim, R3)

> **trim 박제**: 직전 버전은 §3.15와 *완전 동일 표 박제*. 본인 자인 "§3.15에 통합". LOCAL anchor② 추적성은 §3.15에서 보존. 누적 통계 1줄: ok ~218 / partial ~78 / blocked ~36 / anchor-exempt 2 (frontmatter `local-execution-tag-counts-aggregate` 박제와 정합). LOCAL 실행 불변(anchor ②) 충족.

## §7.5 누적 미해결 질문 33건 통합 표 — 제거 (2026-04-29 trim, R4)

> **trim 박제**: 직전 버전은 §0.6 + §0.6.1·§0.6.2·§0.6.3 verbatim과 *완전 중복*. 본인 자인 "§0.6에 통합". 인벤토리 1줄: P0 4 (Q-α / Q-λ / Q-ω-A / Q-ω-J — §5.3 self-disclose 후 사용자 결정 §0.7-③) + Critical Q-σ + 나머지 28 = 33건. 사용자 결정 변수 직결.

## §7.6 BLOCKED 12개 매트릭스 — 제거 (2026-04-29 trim, R5)

> **trim 박제**: 직전 버전은 §3.12와 *완전 중복*. 본인 자인 "§3.12에 통합". 출처 [r04-CC-subscription-cli-compliance-matrix.md] 본문 그대로. r04 사용자 anchor (subscription-cli-only) 충족 BLOCKED 경로 12개 (BLK-OAI-1~7 + BLK-GEM-1~6) — PRD §AUTH/§RUN/§SEC 직접 박제 의무는 §3.12에서 보존.

## §7.7 Inter-teammate 합의 33건 — 제거 (2026-04-29 trim, R6)

> **trim 박제**: 직전 버전(10줄)은 §4.6 + §5.1과 *완전 중복*. 본인 자인 "§4.6에 통합" + 핵심 8 합의 §5.1 골격 흡수. 합의 ID: AL-01~08 + AL3-01~10 + AL4-01~15 + r02 A-01~10 + r03 AG-01~10 = 33건. 핵심 8 (모든 라운드 동일): SOT 단일 작성자 / append-only audit + Hook / 인용 강제 + verbatim / 인간 sign-off gate / DECISION-LOG ADR / 결정적 골격 + LLM 윤활 / 단계 도입 (Hybrid) / AgenticWorkflow 자산 직접 재사용. **자산 재사용 모듈** (LOCAL-OK 보존): translator / reviewer / fact-checker / output_secret_filter / restore_context / save_context / block_destructive_commands / setup_init / setup_maintenance + L0/L1/L1.5/L2 4계층 게이트 + RB1-RB3 재시도.

## §7.8 신규 발견 누적 64건 — 제거 (2026-04-29 trim, R7)

> **trim 박제**: 직전 버전은 합산 라벨만 — §4.1 (N-01~12, 12건 r02 신규) + §4.2 (N3-01~17, 17건 r03 신규) + §6.6 (N4-01~35, 35건 r04 신규) = 64건에 *모두 verbatim 박제됨*. 합산 1줄: 12 + 17 + 35 = 64. PRD §15 RISKS / §섹션 신설에 직접 매핑은 §4·§6.6에서 보존.

## §7.9 r02 parking-lot 카테고리 4 "기술 미해결" 21개 verbatim 박제 (감사 §B-P1-07)

**감사 발견**: r02-CC-parking-lot.md 카테고리 4 "기술 미해결" T-01~T-21 21개 항목 중 다수가 final 본문에 verbatim 박제 부재. 특히 **T-09 (사용자 #1 목적 직결)** 누락. 본 §7.9에서 verbatim 복원.

**출처**: [r02-CC-parking-lot.md] §카테고리 4 (lines 65-106).

### 4-A. PDF/문서 (T4 출처)

| ID | 항목 | 우선순위 |
|---|---|---|
| T-01 | macOS Apple Silicon에서 PaddleOCR 설치 안정성 — 빌드 이슈 다수 보고 | High (실측 필요) |
| T-02 | MinerU의 macOS MPS 지원 성숙도 — 공식 지원 명시 없음 | Mid |
| T-03 | MTEB-ko 한국어 임베딩 벤치마크 최신성 — BGE-M3 vs KoE5 vs multilingual-e5-large 1인 코퍼스 실측 | High |
| T-04 | HWPX 라이브러리 성숙도 — 신규 한컴 형식. libreoffice headless 변환 폴백 필수 | High |
| T-05 | Marker vs Docling vs PyMuPDF 한글 PDF 정확도 실측 — 사용자 코퍼스 100p 샘플로 비교 | High |

### 4-B. 검색·인덱스

| ID | 항목 | 우선순위 |
|---|---|---|
| T-06 | vector dimension 폭발 대응 — 25만 페이지 × 5 chunk = 125만 벡터. ChromaDB 단일 인스턴스 한계 | High |
| T-07 | 하이브리드 검색 RRF 가중치 튜닝 — BM25 vs dense 가중치 도메인별 최적값 | Mid |
| T-08 | MFDS 사이트 rate limit 실측 — 공식 수치 없음. 야간 배치 + 1초 딜레이 보수 운영 | Mid |
| **T-09** ★ | **MCP 서버 도입 가능성 — 식약처 안전나라 API, openFDA, EMA EPAR DB** ← **★ 사용자 #1 목적 직결: 규제 권위 출처 직접 연동 후보** | Mid |

### 4-C. 오케스트레이션·이론

| ID | 항목 | 우선순위 |
|---|---|---|
| T-10 | Self-RAG reflection 시뮬레이션 깊이 — 4토큰 모두 흉내 vs 일부. [IsSup] 우선순위 | Mid |
| T-11 | ToT 사용 정책 — "큰 사건" 정의 기준 (새 고시 영향 분석? 다중 규제 충돌?) | Low |
| T-12 | GraphRAG 수작업 메타 그래프 범위 — 핵심 50건? 200건? | High |
| T-13 | 인용 메타 스키마 표준화 — **PROV-DM 그대로 vs 단순화 자체 스키마 (양립 박제)** ← 감사 §B-CSR-01 양립 복원 (line 824 §2.2.5에 박제) | Mid |

### 4-D. Claude Code 플랫폼

| ID | 항목 | 우선순위 |
|---|---|---|
| T-14 | Anthropic prompt caching 5분 TTL — 본 시스템 활용 가능성 | Mid |
| T-15 | GitHub Issue #34600 (Stop hook exit 2 버그) 우회책 검증 | High |
| T-16 | Auto memory(v2.1.59+) vs 수동 SOT 분리 어느 것이 1차? | Mid |
| T-17 | `--append-system-prompt` launcher script로 인용 강제 시스템 수준 격상 | High |
| T-18 | Skill 6+ 운영 시 `SLASH_COMMAND_TOOL_CHAR_BUDGET` 확장 부작용 | Low |
| T-19 | `InstructionsLoaded` hook으로 path-scoped rules 디버깅 자동화 | Low |
| T-20 | TaskCreate/TaskUpdate 활용한 워크플로우 추적 | Mid |
| T-21 | Agent Teams (별도 세션 간 통신) — 비동기 fact-checking | Low |

### 4-E. 카테고리 5 자식 DNA 유전 (3 항목)

| ID | 항목 | 출처 | 우선순위 |
|---|---|---|---|
| W-01 | AgenticWorkflow 부모 게놈 8요소가 자식 QA 참모에 내장됐는지의 W1-W8 결정적 검증 | T5 11번 파킹 | High (자식 시스템 정체성) |
| W-02 | 다국어 평가 — KoNLI 한국어 강함, 평가 LLM은 한국어 약함 | T5 Q-9 | Mid |
| W-03 | Reflexion 메모리의 SOT 파일화 후 폭발 방지 압축 정책 | T5 Q-7 | Mid |

## §7.10 r03 self-validation B-1~B-5 + R-1~R-7 verbatim 박제 (감사 §B-P1-05)

**감사 발견**: r03-CC-self-validation-3layer.md의 2층위 5개 + 3층위 7개 = 12개 메타 갭 항목이 final §2.3.9에서 1줄 요약으로만 처리. 종합 단계 영향 명시한 항목이므로 verbatim 복원.

**출처**: [r03-CC-self-validation-3layer.md] §2층위 lines 71-82 + §3층위 lines 91-119.

### §7.10.1 2층위 — 경계가 흔들린 지점 (B-1 ~ B-5, verbatim)

**B-1. Teammate ID 1자리 한계 (verbatim)**: 본 라운드는 8 teammate. naming-convention §2 raw `teammate-{id}` "1자리 숫자". 1-9까지는 1자리. **10번째부터 라운드는 규칙 갱신 필요** (예: `teammate-10-...`이 자연 정렬을 깨지 않으나 명세는 1자리 한정). 본 라운드 8명은 한계 직전.

**B-2. Framework 매핑 부재 (verbatim)**: 1차는 4 teammate × Branch A/B (8 sub-Branch), 2차는 5 teammate × Branch X.1+X.2 (10 sub-Branch), 3차는 framework 5×2 변형으로 8 teammate. 라운드별 framework 매핑이 매번 다름 — manifest.yaml의 `framework` 필드만으로는 변형 사유 추적 어려움. 본 라운드는 별도 `cross-cutting/framework-deviation.md`로 박제하나, 규칙은 *해당 파일을 만들어야 함*을 명시하지 않음. 4차+ 시 동일 패턴 반복 가능성.

**B-3. local-execution-tag-counts 의미 변동 (verbatim)**: 본 라운드 T8 (Adversarial) 갭 식별이라 카운트 0/0/0 + frontmatter note에 부적용 명시. naming-convention §3은 raw 기본 필드로 카운트를 명시하지 않으므로 형식적 충돌은 없으나, 카운트 0 의미가 (a) 실제 0개 vs (b) 부적용 vs (c) 미확인의 3중 해석 가능 — 종합 단계 grep 시 모호.

**B-4. inherited-from-round-N 깊이 (verbatim)**: 3차의 open-questions-for-user.md는 inherited-from-round-01 + inherited-from-round-02 두 단계 상속. 4차+ 시 4단계 상속 발생, frontmatter list 길이 폭발 가능. 종합 단계 단순 grep으로 닫힘 추적 어려움.

**B-5. axis-name 중복 가능성 (verbatim)**: 본 라운드 axis-name=coding-implementation, 2차=tech-theory. 두 축이 *상호 의존* (T2 RAG의 도구 선택은 2차 T4 Integration Specialist 매트릭스에 의존). axis 간 *의존 그래프* 메타가 부재 — manifest.yaml에 `depends-on-rounds` 추가 권고.

### §7.10.2 3층위 — 종합 단계에 필요한데 빠뜨린 것 (R-1 ~ R-7, verbatim)

**R-1. PHASE 2-3-4 미실행 박제 부족도 (verbatim)**: round-02 README는 "PHASE 1 only — PHASE 2-3 미실행"을 명시. 본 라운드도 동일하나, framework 변형 사유와 PHASE 2-4 미실행 사유가 *cross-cutting/framework-deviation.md*에 분리 박제되어 README 단독 grep 시 누락 가능. **Mitigation**: README와 deviation 파일 cross-link 강화 필요.

**R-2. 사용자 anchor의 시간적 변화 추적 부재 (verbatim)**: 1차 anchor ②는 "로컬 실행 불변", 2차 anchor ②는 "데이터 외부 전송 ZERO"로 강도 상승, 3차 anchor ②는 2차와 동일 의미 유지. anchor의 *역사*가 별도 추적되지 않음 — 종합 단계에서 "anchor가 어느 라운드에서 어떻게 변했는가"를 grep 가능한 단일 파일이 없음. **Mitigation 권고**: `_meta/anchor-evolution-log.md` 신설 (본 저장 범위 외 — 별도 ADR 후 진행).

**R-3. 1·2차 raw에서 본 라운드 결론과 *공명*하는 부분 미인용 (verbatim)**: 예: 1차 T1 distilled `Hybrid (Branch C)` 결론과 본 라운드 T1 hybrid 결론이 정합. 2차 T5 ALCE Citation Recall/Precision (Gao 2023)과 본 라운드 T5 Citation Faithfulness 검증기가 정합. 본 저장의 `conflicts-with-round-01-and-02.md`에 "정합" 항목으로 박제하나, 그 외 미세한 정합 지점은 추적 안됨.

**R-4. 본 라운드 raw 간 내부 충돌 명시 약함 (verbatim)**: 8 teammate 사이에서 충돌 가능성 (예: T1의 Centralized Orchestrator 권고 vs T6의 append-only logs per agent 패턴 — 양립 가능하나 미세 충돌). 본 저장 `inter-teammate-questions.md`에 박제하나, raw 단위 충돌 지점 정확한 인용 부족할 수 있음.

**R-5. 사용자 결정 변수의 종속성 그래프 부재 (verbatim)**: 6 신규 변수 (Q-σ ~ Q-ψ) + 이월 변수가 서로 종속됨 (Q-σ가 No이면 Q-φ 의미 변동). 본 저장 open-questions-for-user.md에 우선순위 표는 있으나 *종속 그래프*는 없음 — 사용자 답변 1개 시 다른 질문 답변 필요성 자동 갱신 어려움.

**R-6. 버려진 후보 (framework 5×2 그대로 미실행)의 *재실행 트리거 조건* 부재 (verbatim)**: `assumption-axis.md`에 "round-N에서 framework 원본 그대로 재실행 가능"으로 박제했으나, 어느 시점·어느 신호로 재실행을 트리거하는지 미정의. 종합 단계에서 "본 라운드 변형이 충분했는가"를 측정할 기준 없음.

**R-7. 재현 가능 근거 — agent ID 미반환 (T4, T6) (verbatim)**: Explore subagent_type을 사용한 T4·T6은 agent ID 미반환. 본 저장 frontmatter에 "explore-subagent-no-id-returned" 명시했으나, 재실행 시 정확한 agent 매개변수 복원 불가능. **Mitigation 권고**: 재실행 필요 시 동일 prompt + Explore subagent_type으로 재호출.

## §7.11 r03 parking-lot 60 카테고리 verbatim 박제 (감사 §B-P1-06)

**감사 발견**: r03-CC-parking-lot.md의 카테고리 A~G 60개 항목이 final §2.3.9에서 P0 트리거 4건만 박제. 후속 라운드 정보 부족. verbatim 복원.

**출처**: [r03-CC-parking-lot.md] lines 24-115.

### 카테고리 A — 외부 도구·MCP·통합

| 항목 | 출처 | 비고 | 🏷️ |
|---|---|---|---|
| pdf-index MCP 서버 (다중 세션 공유) | T1 | LOCAL-OK 가능 | OK |
| Naver/Daum 검색 MCP (custom 필요) | T7 | 한국 소스 커버리지 | LOCAL-PARTIAL |
| Notion sync (mcp__claude_ai_Notion__notion-create-pages) | T7 | 트렌드 digest 외부 surface | LOCAL-PARTIAL |
| FDAzilla / Redica 구독 비용편익 | T7 | 페이월 — LOCAL-BLOCKED | BLOCKED |
| Bash CLI vs MCP for RAG 통합 | T2 | baseline 측정 후 결정 | OK |
| Playwright MCP 본 하네스 미확인 | T7 | 설치 필요 | OK |

### 카테고리 B — 도메인 지식·규제·페이월

| 항목 | 출처 | 비고 |
|---|---|---|
| 도메인 명확화 (의료기기/제약/식품/화학/백신/바이오) | T2, T8 | Q-α 미해소 |
| HTML-only 규정 (law.go.kr) — 헤드리스 Chromium + WARC | T3 | 별도 조사 필요 |
| 페이월 규정 (Westlaw-Korea, KISO members-only) | T3 | locally-cached PDF가 유일 증거 |
| 한국 OCR 한자 혼용 옛 규정 정확도 | T2 | 수동 review queue |
| Korean QA 커뮤니티 큐레이션 (KoNECT, KDRA, 식약처 Q&A) | T7 | Google index 부족 |
| 규제 amendments auto-detection (RSS/API watchers) | T8 | G10 active version |
| 규제 fine-tuning (KO/EN bilingual corpus) | T8 | G9 deep-fix |
| 도메인 KG / GraphRAG (Docling 섹션 트리 → Neo4j) | T2 | baseline 후 결정 |

### 카테고리 C — 검증·평가·관측성

| 항목 | 출처 | 비고 |
|---|---|---|
| **Golden eval set** (과거 supervisor 질문 + 정답 인용) | T2, T8 | **G6 — 신뢰 선언 전 필수** |
| 다른 모델 패밀리 verifier (Ollama Qwen/Llama) | T5 | 상관 오류 회피 |
| Counterfactual verifier (negation flip 가드) | T5 | — |
| PDF integrity hook (digital vs scanned 라우팅) | T5 | 인입 시점 |
| Audit trail SOT (`answer.audit.json` per answer) | T5 | QA defensibility |
| No-green-badge UI 원칙 user manual | T5 | — |
| 신규 검증기 스크립트 — `validate_citations.py`, `validate_self_consistency.py`, `validate_source_cache.py` | T5 | `validate_traceability.py` 형태 |
| Per-Q&A immutable JSONL trace (content-hashed) | T8 | G11 |
| Anthropic batch API 야간 regression | T8 | G6+G12 최적화 |
| Snapshot 재현성 SQLite 원장 (`{query, retrieved_chunk_ids, doc_versions, model_hashes, timestamp}`) | T2 | — |
| Diff detection (silent revision — 동일 URL, 신규 콘텐츠) | T7 | sha256 mismatch alert |
| Verifier override 워크플로우 (충돌 시 ADR) | T6 | — |
| 트렌드 digest 신뢰도 점수 (recency + source authority) | T4 | v2 ML scoring |

### 카테고리 D — 보안·컴플라이언스·공급망

| 항목 | 출처 | 비고 |
|---|---|---|
| 인용 PDF 라이선싱 per-doc registry | T8 | G2 |
| pip install + MCP 공급망 (uv lockfile + 해시 핀) | T8 | G18 |
| PIPA + 약사법 데이터 처리 posture (DPA) | T8 | G17 |
| 회사 InfoSec 데이터 클래스 sign-off | T8 | G1 |
| **Anthropic API egress redactor (사전 검증)** | T8 | **G1 — output_secret_filter는 출력만, 입력 redact 별도** |

### 카테고리 E — 운영·UX·채널

| 항목 | 출처 | 비고 |
|---|---|---|
| Bootstrap 스크립트 (uv lockfile + brew bundle + 모델 사전 다운로드 + checksum) | T8 | G7 |
| 백업/복원 `.sh` 스크립트 (tar + 암호화) | T6, T8 | G16 |
| **Telegram/Slack/카톡/email 인바운드 브리지** | T1, T8 | **G15 — telegram skill 확장** (Q-υ 결정 직결) |
| AskUserQuestion 모호성 disambiguation | T1 | retriever 충돌 시 |
| 음성 입력 (channel × multilingual × privacy) | T8 | defer |
| **답변 PDF + content hash + timestamp 출력** | T8 | **G19 — Q-χ 결정 직결** |
| Cross-machine `file://` 깨짐 — local mini-HTTP 또는 base64 PNG | T3 | — |
| Skim + AppleScript 헬퍼 setup 번들 | T3 | Preview.app 우회 |
| Apple Vision OCR 폴백 | T3 | LOCAL-OK, 빠름 |
| Predictive citation guard hook | T1 | re-ingested 페이지 가드 |
| DKS (Domain Knowledge Structure) Research phase 와이어링 | T1 | medical/legal SKILL.md |

### 카테고리 F — UX 디자인·미세 조정

| 항목 | 출처 | 비고 |
|---|---|---|
| Cross-question 중복 제거 (UX 결정) | T6 | — |
| 트렌드 digest UI HTML 대시보드 | T6 | — |
| 다중 PDF 인용 disambiguation (`[Source: filename#page42]`) | T4 | v2 |
| Evidence PNG retention 정책 (90일 후 archive) | T6 | — |
| Corpus 시맨틱 버전 ("Q1-2026-update") | T6 | SHA-256 외 추가 |
| citation_id + timestamp 워터마크 (tamper-evidence) | T3 | — |
| 토큰 예산 ~6-8K/질의 (cumulative cost 모니터링) | T2 | — |
| Concurrency rate-limit policy per domain (FDA ≤1 req/sec) | T7 | — |
| 스냅샷 git-LFS vs object store | T7 | — |
| 임베딩 dedup 모델 (KoSimCSE vs multilingual-e5) | T7 | — |

### 카테고리 G — 아키텍처·로드맵·로컬 LLM 폴백

| 항목 | 출처 | 비고 |
|---|---|---|
| Agent Swarm vs Sequential pipeline (v1 sequence, v2 parallel async) | T4 | — |
| **로컬 LLM 폴백 (Ollama + Qwen2.5/Llama3 + 임베딩+리랭커)** | T8 | **Q-σ 미승인 시 v2 우선 — round-N 트리거 후보** |
| Multi-Mac CRDT-aware sync | T8 | G16 deep-fix |
| 규제 taxonomy 형식 (YAML pre-built vs API real-time) | T4 | v1 YAML, v2 API |
| Offline 규제 업데이트 cadence (manual quarterly vs cron) | T4 | — |

**통계 (verbatim)**: T1 5 + T2 5 + T3 4+1미해결 + T4 5 + T5 6+3신규스크립트 + T6 5 + T7 7 + T8 6 = **합계 raw 47개**, 카테고리 통합 후 60개.

## §7.12 r04 parking-lot 52 항목 8 카테고리 verbatim 박제 (감사 §B-P1-04)

**감사 발견**: r04-CC-parking-lot.md 8 카테고리(A~H) 52 항목이 final §6에서 카테고리 헤더만 박제. 운영 옵션 다수 사라짐. verbatim 복원.

**출처**: [r04-CC-parking-lot.md] lines 26-153.

### A. MCP 생태계 확장 (T1 §7) — 10 항목

| # | 항목 | 후속 검토 트리거 |
|---|---|---|
| A-1 | Claude Code as MCP server (`claude mcp serve`) — claude.ai connector에 위임 | 별도 클라우드 배포 결정 시 |
| A-2 | `headersHelper` 동적 인증 — 회사 LIMS / eCTD validator 래핑 | 회사 내부 시스템 통합 결정 시 (Q-ω-E 답변 후) |
| A-3 | MCP Channels (`--channels`) push 알림 — 규제 update RSS → 세션 inject | Hook + SOT 패턴이 부족할 때 |
| A-4 | Managed MCP (`/Library/Application Support/ClaudeCode/managed-mcp.json`) IT-admin lockdown | 회사 워크스테이션 배포 결정 시 |
| A-5 | MCP Registry (registry.modelcontextprotocol.io v0) 프로그램 검색 | 새 도메인 MCP 주기적 발견 |
| A-6 | RAGFlow + MCP, pulsemcp.com 디렉터리 (~13,500 listings) | 정기 brain-storm |
| A-7 | eCTD validator MCP — 공개 없음, 커스텀 빌드 기회 | scope 확장 시 |
| A-8 | `@playwright/cli` (early 2026) 비-MCP 4× 토큰 절감 | 브라우저 자동화 bottleneck 시 |
| A-9 | MCP 도구 description 2KB 한도 — 커스텀 인용 서버 *terse* 작성 | 커스텀 MCP 개발 시 |
| A-10 | `query_workflow.py` SOT schema validation 통합 — 인용 카드 JSON schema-validatable | 커스텀 MCP 통합 시 |

### B. macOS 깊이 활용 (T2 §5) — 9 항목

| # | 항목 | 후속 검토 트리거 |
|---|---|---|
| B-1 | Spotlight metadata as corpus index (`.mdimporter` plugin) — 무료 인덱싱 | 별도 vector store 부담 시 |
| B-2 | Apple Vision OCR via Shortcuts CLI — 80ms/page on M-series | OCR 성능 bottleneck 시 |
| B-3 | `vision-cli` Swift wrapper — per-character bbox | 인용 정확도 추가 강화 시 |
| B-4 | `sqlite-vec` 단일 파일 임베딩 — 별도 vector DB 프로세스 회피 | 임베딩 인프라 단순화 시 |
| B-5 | Skim `displayline` line-level deep-link | 페이지보다 정밀한 인용 필요 시 |
| B-6 | `pdfgrep` Hook-side verbatim quote 검증 | 인용 환각 추가 가드 |
| B-7 | `mdls` Spotlight attribute dump → 인용 카드 UI 메타 | 메타 풍부화 |
| B-8 | launchd `LaunchEvents` (FSEvents trigger) — fswatch 데몬 대체 | CPU footprint 절감 |
| B-9 | MCP vs CLI decision: 5+ calls/turn 시 PyMuPDF MCP 래핑이 120ms cold-start 절감 | 인용 호출 빈도 측정 후 |

### C. 구독 CLI 확장 (T3·T4) — 6 항목

| # | 항목 | 후속 검토 트리거 |
|---|---|---|
| C-1 | OAuth 토큰 30일 dormant 후 자동 알림 — UserPromptSubmit hook detect "Codex auth issue" pattern, surface `codex login` reminder *without* offering API-key fallback | 운영 30일+ |
| C-2 | Codex MCP server (`codex mcp-server`) stateful multi-turn — second-opinion review 컨텍스트 비용 절감 | review 단계 성능 측정 후 |
| C-3 | Gemini sandbox `SANDBOX_FLAGS` env 커스터마이즈 — Seatbelt 규칙 추가 | macOS 보안 강화 결정 시 |
| C-4 | `codex exec resume --last "..."` — 이전 세션 follow-up | multi-turn workflow 도입 시 |
| C-5 | `--output-schema` JSON-schema-compliant 출력 — citation 추출 강제 | 인용 자동 추출 자동화 시 |
| C-6 | Pro 20x $100 promo (~2026-05-31) — 2x 보너스 — 라이선스 결정 영향 | 라이선스 갱신 시점 |

### D. 공공 데이터 소스 확장 (T5·T8) — 11 항목

| # | 항목 | 후속 검토 트리거 |
|---|---|---|
| D-1 | EPO Espacenet OPS — 무료 4 GB/month, 등록 필요 — 특허 트렌드 신호 | IP/특허 컨설팅 scope 확장 |
| D-2 | USPTO PatentsView — 무료 JSON, 키 불필요 — vaccine adjuvant 필링 leading indicator | IP scope |
| D-3 | KIPRIS — 한국 특허 — 한국어 인터페이스 | Korean IP scope |
| D-4 | SEC EDGAR full-text (`efts.sec.gov/LATEST/search-index`) — 무료, 키 불필요 | biopharma trend signals 강화 |
| D-5 | EU CTR (euclinicaltrials.eu) 2023 EudraCT 대체 / Japan jRCT | 임상시험 글로벌 스코프 |
| D-6 | WHO PQ (Prequalification) database — 신흥시장 vaccine | 신흥시장 컨설팅 시 |
| D-7 | PIC/S GMP Guide alignment with EU GMP — 많은 APAC regulators (KR/JP/SG) PIC/S 직접 인용 | APAC scope |
| D-8 | ASTM E2500 (verification) + ICH Q12 (lifecycle management) — 신규, 종종 누락 | 최신 규제 추적 |
| D-9 | EMA PRIME / FDA Breakthrough Designation 트래커 — consulting trend signals | 트렌드 강화 |
| D-10 | Conference proceedings (PDA TR / ISPE Baseline / BIO) — paywalled — org-licensed 라이브러리 + SQLite FTS5 | 라이선스 좌석 답변 후 |
| D-11 | Pharmacopoeia user-supplied PDF 라이브러리 indexed locally — 워터마크 위반 검증 절차 | 약전 좌석 답변 후 |

### E. 데이터 흐름·SOT 확장 (T6 §7) — 11 항목

| # | 항목 | 후속 검토 트리거 |
|---|---|---|
| E-1 | CRDT (Yjs/Automerge) over file-watching — multi-user concurrent SOT | 다중 사용자 / 다중 Mac sync 결정 시 |
| E-2 | Event sourcing (immutable event log → SOT projection) | "what did we believe on day X?" compliance 요구 시 |
| E-3 | DuckDB / Parquet 분석 — 수백만 인용 query | 누적 deliverable 5+ 년 후 |
| E-4 | watchman vs raw fswatch — 10k+ 파일 인박스 | 코퍼스 규모 폭증 시 |
| E-5 | kqueue 직접 — 커스텀 file-watcher 데몬 | 특수 monitoring 요구 |
| E-6 | Spotlight `mdimport`/`mdfind` FTS — Finder 내 검색 | OS-level 검색 요구 |
| E-7 | WebSocket bidirectional MCP for Telegram — >5s 지연 회피 | 사용자 알림 latency 불만 시 |
| E-8 | Bounded queue backpressure — 자동 upstream 1000s/sec dump 대비 | 자동화 upstream 도입 시 |
| E-9 | APFS `tmutil localsnapshot` — 전 볼륨 스냅샷 | DR 리허설 |
| E-10 | Cross-machine sync (iCloud Drive vs syncthing) | 2-Mac workflow |
| E-11 | LittleSnitch network-egress firewall 규칙 per-channel | compliance audit egress proof |

### F. 신뢰성·폴백 확장 (T7 §7) — 9 항목

| # | 항목 | 후속 검토 트리거 |
|---|---|---|
| F-1 | SLO 정의 — 30일 MTBF 데이터 후 | 운영 30일+ |
| F-2 | Chaos 엔지니어링 harness — 주기적 실패 주입 (pdftotext segfault, eCFR 503, codex unauthorized, FAISS 손상) | reliability 검증 강화 |
| F-3 | Differential citation 검증 — pymupdf vs pdfplumber pixel-hash 비교 | 인용 정확도 추가 가드 |
| F-4 | 3-way model agreement (Claude+Codex+Gemini) HIGH 인용에 ≥2-of-3 동의 강제 | 라이선스 좌석 모두 보유 시 |
| F-5 | Wayback freshness window 정책 per-source — CFR vs FDA WLs 다른 갱신 cadence | 운영 데이터 축적 후 |
| F-6 | Multi-session lockfile daemon — 여러 Claude Code 세션 어드바이저리 | 동시 세션 사용 시 |
| F-7 | FileVault-only `failures.ndjson` + per-line PII redaction | 보안 강화 |
| F-8 | 알림 dedup — Telegram 성공-after-retry + Gmail 동시 발송 시 중복 방지 | 알림 운영 30일+ |
| F-9 | Embedding model upgrade detection — 모델 버전 mismatch silent wrong neighbors | 임베딩 모델 교체 시 |

### G. 사각지대·미커버 (T8 §6) — 18 항목

| # | 항목 | 후속 검토 트리거 |
|---|---|---|
| G-1 | **Apple Intelligence on-device LLM (macOS 15.1+) — PII scrubber zero-cost. M-series 필요** | OS 15.1+ 설치 후 |
| G-2 | macOS Vision `VNRecognizeTextRequest` Korean OCR — 경쟁력 있음 | OCR 품질 비교 후 |
| G-3 | iCloud Keychain iOS 공유 — FaceID 두-사람 룰 (agent → Telegram → user FaceID approve → proceed) | 보안 강화 결정 시 |
| G-4 | Shortcuts as MCP-adjacent — ~600 system actions (Calendar/Reminders/Mail/Files/Vision) TCC 사전 승인 | OS 통합 강화 |
| G-5 | launchd vs cron — macOS deprecated cron | LaunchAgent 채택 (이미 권고됨) |
| G-6 | `pmset` Power Nap + `caffeinate -i -t <s>` | long-running 작업 시 |
| G-7 | DocC-style citation indexing (Apple symbol-graph format) | 추후 citation graph 강화 |
| G-8 | Sigstore/cosign deliverable signing — 클라이언트 서명 DOCX bundle | 클라이언트 deliverable 보안 |
| G-9 | Patent → trend signal arbitrage (EPO + USPTO) | trend 깊이 강화 |
| G-10 | WHO PQ vaccines | 신흥시장 |
| G-11 | PIC/S APAC alignment | APAC scope |
| G-12 | ASTM E2500 + ICH Q12 | 최신 규제 |
| G-13 | EMA PRIME / FDA Breakthrough trackers | trend |
| G-14 | **Notion as SOT 결론**: Part 11 audit 불가 → working drafts only, controlled documents NO | 클라이언트 SOP scope 결정 |
| G-15 | Voice dictation (whisper.cpp `ggml-large-v3-turbo` / macOS Speech) — GMP walk-down notes | 사이트 방문 컨설팅 |
| G-16 | 1Password (`op` CLI biometric) / Bitwarden (`bw` open-source) — credential rotation | 보안 강화 |
| G-17 | Time Machine + git lfs 통합 — 인덱스 desync — `.git` 제외 + remote 의존 | 백업 전략 결정 |
| G-18 | iCloud Drive sync conflicts (`.icloud` placeholder) | iCloud Drive 사용 시 |

### H. self-validation에서 식별된 미커버 — 15 항목

(§6.3 본 문서에 박제됨 — 본 §7.12에서는 reference만 유지)
H-1 Anthropic API retry/quota / H-2 1M context split / H-3 Telegram inbound / H-4 Email inbound / H-5 iMessage SMS / H-6 M365 / H-7 Google Workspace / H-8 Confluence / H-9 LIMS·eCTD·ERP·VPN·SSO / H-10 Zapier·Make·n8n·Shortcuts / H-11 Sentry·Notification·Screen Time / H-12 비용 dashboard / H-13 모델 판올림 자동화 / H-14 CI/CD Hooks sync / H-15 DR Time Machine·BAA·cross-region

## §7.13 추가 verbatim 박제 (감사 P1·P2 잔여 항목)

> **본 §7.13은 P2 16건 중 본 턴에 verbatim 인용이 가능한 항목과, source 추가 read 후 다음 턴 보강 대기 항목을 동시 박제**. 모든 항목에 source 위치 명시 — 추적성 100% 유지.

### §7.13.1 r02 README 배제 목록 12개 verbatim (감사 §B-P2-07)

**출처**: [r02-README.md] §"배제 목록".

> **5 teammate 모두 ❌LOCAL-BLOCKED 후보 도구를 권고에서 강제 배제했으나, 본 라운드 raw에는 식별 목적으로 명시 포함.**
>
> **배제 목록 (매력적이지만 ❌)**:
> Naver Clova OCR · Google Vision · AWS Textract · Pinecone · Voyage AI · Cohere Embed · HyperCLOVA X API · Perma.cc · **RAGAS SaaS** · **TruLens SaaS** · OpenAI Embeddings · WebSearch (총 12개)

**보정**: final §2.2.4 line 729-742 표는 10개만 박제 — RAGAS SaaS / TruLens SaaS 2건은 §2.2.5 line 833 "RAGAS·TruLens SaaS `LOCAL-BLOCKED`"로 흡수. 본 §7.13.1에서 12 완전 verbatim 박제.

> **합성 침투도 박제 (§0.1.2.1 §7.13.1 행)**: 12건 verbatim ~100% source / synthesizer 합성 ~0% (단순 verbatim 박제). *합성 부재 — 8 박스 중 가장 충실*.

### §7.13.2 r02 inter-teammate A-01~A-05 합의 5건 verbatim (감사 §B-P2-06)

**출처**: [r02-CC-inter-teammate-questions.md] §A "합의" lines (10건 중 1-5).

- **A-01 verbatim**: "인용 강제는 Hook + MCP 결합 없이 불가능 — 내장 기능만으로 70% 충족, 30%는 Playwright/PyMuPDF/검증 hook 보조 필수"
- **A-02 verbatim**: "PDF 페이지 PNG 캡처 + 페이지 번호·좌표 보존은 로컬 Python(PyMuPDF/pdfplumber)이 가장 결정론적"
- **A-03 verbatim**: "CLAUDE.md 200줄·subagent 10개 한도 — 시스템 도구 description 토큰 부담 명시"
- **A-04 verbatim**: "Subagent 10개 권장 한도 — claude code description budget"
- **A-05 verbatim**: "하이퍼링크 환각 방지 3중 검증 — WebFetch citations + Stop hook curl 검증 + sha256 페이지 캡처 동시 사용"

**보정**: final §2.2.6 line 877은 A-06~A-10만 박제. 위 A-01~A-05 verbatim은 본 §7.13.2에서 분리 박제.

### §7.13.3 r02 self-validation S-04 "MFDS HWP 운영 중단" verbatim (감사 §B-P2-08)

**출처**: [r02-CC-self-validation-3layer.md] §2층위 S-04.

> **S-04 verbatim**: "신규 한컴 형식 라이브러리 성숙도 낮음 (T4 보고). **MFDS HWP 처리 시 첫 실패에서 운영 중단**. pyhwp → libreoffice headless → PyMuPDF 3단 폴백 명문화 필요."

**보정**: final §2.2.6 line 863은 운영 중단 강조 누락. 본 §7.13.3에서 verbatim 복원. **★ 사용자 #1 목적 직결**: MFDS = 한국 식약처 = 규제 해석 핵심 출처. HWP 처리 실패는 한국 사용자에게 critical.

### §7.13.4 r04 운영 incident verbatim 디테일 (감사 §B-P2-10)

**출처**: [r04-CC-framework-deviation.md] + [r04-CC-inter-teammate-questions.md] §4 재실행 incident.

- **T1·T5·T8 1차 launch 레이트리밋** (asia/seoul 02:40 reset).
- **fact-checker → general-purpose 변경**: 1차 launch 시 fact-checker subagent type 사용 → 적대적 점검 적합도 검증 후 general-purpose로 변경 (재실행 시).
- **재실행 agent ID 변경**: 동일 prompt + 다른 agent UUID 발급. 재현성 추적은 `_meta/manifest.yaml`에 박제됨.

**보정**: final §7.1 "retry-incidents-total: 3"만 표기 → §7.13.4에서 verbatim 디테일 박제.

### §7.13.5 r04 self-validation 1층위 sources-count 매트릭스 verbatim (감사 §B-P2-11)

**출처**: [r04-CC-self-validation-3layer.md] §1층위 표.

| Teammate | sources-count |
|---|---|
| T1 MCP Server | 25 |
| T2 Local Tool | 12 |
| T3 OpenAI Codex CLI | 16 |
| T4 Gemini CLI | 12 |
| T5 Public Data | 38 |
| T6 Data Flow | 8 |
| T7 Reliability | 8 |
| T8 Adversarial | 0 (갭 식별 mandate, 부적용) |
| **합계** | **119** |

**보정**: final §2.4 line 1372 "1차 자료 합계 119"만 박제 — teammate별 분리 표는 본 §7.13.5에서 verbatim 박제. **L2 calibration 영향 (감사 §6.4)**: T1 25 (low-maturity OpenFDA-MCP) vs T6 8 (코드베이스 직접 검증) — 동등 가중치 종합 시 calibration 왜곡 가능성.

### §7.13.6 r03 conflicts-with-round-01-and-02 §4 충돌 해소 패턴 메타 verbatim (감사 §B-P2-09)

**출처**: [r03-CC-conflicts-with-round-01-and-02.md] §4 메타.

> **충돌 해소 패턴 메타 (verbatim)**: "round-03 conflicts-with-round-01-and-02.md의 패턴(양립 또는 단계 도입)과 동일. 즉 후속 라운드에서 1·2차 충돌 해소가 (a) 양립 박제 (b) 단계 도입 (c) anchor 강화로 폐기 — 3패턴 중 하나로 수렴."

**보정**: final §4.3은 패턴 명시 메타 LOST → §7.13.6에서 verbatim 복원.

### §7.13.7 다음 턴 보강 대기 항목 (source 추가 read 필요)

본 턴 시간 한도 내 verbatim 인용을 완료하지 못한 다음 항목들은 *source 위치만 명시*. 다음 턴 또는 사용자 별도 지시 시 verbatim 인용 보강.

| 감사 ID | 항목 | source 위치 (verbatim 인용 대상) |
|---|---|---|
| B-P0-02 시간순 박제 | r01 시점 사용자 anchor "[★ 제1 핵심 목적] = 공란"의 placeholder 사실 | [r01-original-prompt.md] line 47 + lines 93-96 |
| B-P1-03 | r04 8 teammate prompt 원문 verbatim (T1 hard constraints 3 등 운영 박제) | [r04-CC-teammate-config.md] §"공통 시스템 맥락" + §"teammate별 prompt" |
| B-P1-09 | r02·r03·r04 "버린 후보 축" 6~7행 표 verbatim ("이유"·"후속 라운드 후보?" 컬럼 포함) | [r02-CC-assumption-axis.md] §"버려진 후보 축" + [r03·r04 동일 섹션] |
| B-P1-13 | r03-T1 §1A declarative `tasks:` YAML 코드 (`ingest_regulation` / `answer_question` / `monthly_trend_digest`) | [r03-raw-T1] §1A |
| B-P1-13 | r03-T6 §1 per-Q&A JSON 스키마 (`{qa_session: {question, session_id, corpus_version, ...}}`) | [r03-raw-T6] §1 |
| B-P1-13 | r03-T3 §1 PNG vs WebP vs JPEG 비교 ("Preview.app cannot annotate WebP" → WebP 실격) | [r03-raw-T3] §1 |
| B-P1-14 | r03-T3 Sources 18개 hyperlink (Stanford JLA / PMC / Nature d41586-026-00969-z / arXiv 2604.03173 / OCRmyPDF #1282 / Claude Code Issue #35866 #30925 등) | [r03-raw-T3] §Sources |
| B-P2-01 ★ | r01-T2 raw §3.4 ChatGPT/Gemini 환각 통계 verbatim ("GPT-4o 기준 학술 인용의 20% fabrication, 45% 오류") | [r01-raw-T2] §3.4 |
| B-P2-02 | r01-T1 raw §1.3 계층적 도메인 CLAUDE.md ASCII tree (gmp-baseline / annex-22-constraints / alcoa-plus / csv-gamp5 / 21cfr-part11 / lifecycle/{rd-qa,pilot-qa,gmp-qa,ra-cmc}) | [r01-raw-T1] §1.3 |
| B-P2-03 | r01-T3 raw P1-P4 페르소나 프로파일 정밀화 verbatim ("연 매출 2-5억 원, 클라이언트 3-8개 동시 운영" 등) | [r01-raw-T3] §1 |
| B-P2-04 | r01-T4 raw §1.5 SPOF 6축 + §2.4 Branch B SPOF 3건 verbatim | [r01-raw-T4] §1.5 + §2.4 |
| B-P2-05 | r01-T1 raw §1.5 Agent Teams 알려진 한계 5건 verbatim | [r01-raw-T1] §1.5 |
| B-P2-13 | r04-T6 raw §2 3개 mermaid flow 다이어그램 코드 박스 | [r04-raw-T6] §2 |
| 추가 | r02 신규 N-01~12 verbatim 표 | [r02-CC-conflicts-with-round-01.md] §3 |

**다음 턴 처리 원칙**: 본 §7.13.7 항목은 *추가 source read 후 §7.13.x 또는 §2.x 본문에 verbatim 인용 추가* — synthesizer 임의 paraphrase 금지. 사용자가 우선순위를 결정해 다음 턴에 보강.

## §7.14 Manifest count 90 vs final 92 정합성 박제 (감사 §B-P1-02)

**감사 발견**: `_meta/manifest.yaml` totals.total-files=90, final §0.1 frontmatter `total-source-files: 92`. +2 차이의 출처 verbatim 미명시.

**박제**:
- `find /prompt/prd-research -type f` 실측 = **94 파일** (final-research.md + synthesis/.gitkeep 제외 시 92).
- manifest 90 = "89 + 1 root README" 표기. **+2 차이의 정확한 추가 파일 식별은 §0.8 G-S7로 박제** — 다음 턴 검증 대기.
- 본 final-research.md는 실측 92를 채택. manifest 90은 SOT로 유지하나 +2 unaccounted 사실을 명시 박제 (절대 기준 ① 정직성 우선).

---

# §8. 다음 단계 (PRD 작성 시 입력 자료로서의 본 문서 역할)

## §8.0 First-Read Order 박제 (2026-04-29 마지막 성찰 — P1-1 / M-1 해소)

> **본 §8.0의 위치**: 마지막 성찰 M-1(진입점 부재) 해소. 4170+줄 문서를 6개월 후 사용자가 다시 읽을 때 *어디서부터 읽는가*의 가이드 부재. §0.9(Dashboard)는 적대적 C-1로 신설되었으나 "1순위 entry" 명시 없음. 본 §8.0은 *권장 진입 순서* 박제 — §0.9를 1순위로 명시 + 시점별 분기.
>
> **단정 회피 self-disclose**: 본 §8.0은 *권장 순서* — 사용자 임의 변경 가능. 진입 순서 강제 아님.

### §8.0.1 PRD 작성자 시점 권장 진입 순서

1. **§0.9** (통합 결정 변수 Status Dashboard) — 80 변수 인덱스. *닫힌 vs 열린* 변수 단일 view.
2. **§5.3** (P0 4건) + **§0.7** (감사 결정 대기 4건) — PRD 진입 차단 변수 우선 답변.
3. **§6.9.5** (V-Reflect-1 우선순위 통합 가이던스) — BLOCKER 8 vs P0 4 통합 결정.
4. **§6.9.2** (V-Reflect-1~5) + **§6.9.6** (V-Cancel-1~3) — 메타-결정 + 부재 결정.
5. **§5.2** (PRD 16-섹션 골격) + **§0.1.2** (Synthesizer 합성 침투도) — 골격 채택·변경 결정 전 합성 비중 우선 확인.
6. **§3.1·§3.15** (LLM 추론 경로 + LOCAL 매트릭스) — 기술 선택지 매트릭스.
7. **§8** (다음 단계 4-step 절차) — PRD 작성 진입.

### §8.0.2 다음-turn 자기 자신 시점 권장 진입 순서

1. **§0.1.2** (Synthesizer 합성 침투도) — 본 final이 어디까지 source 충실인지 우선 확인.
2. **§0.6.1·§0.6.2·§0.6.3** (verbatim 박제) — synthesizer paraphrase 회피 위해 verbatim 우선 참조.
3. **§7.13.7** (다음 턴 verbatim 보강 대기 14건) — 추가 박제 작업 트리거.
4. **§0.7·§0.8** (감사 결정 대기 + 사각지대) — 미해결 메타 결정.

**LOCAL 태그**: 본 §8.0은 *순서 박제* — LOCAL 영향 0.

## §8.1 PRD 작성 전 필수

본 문서는 **PRD 본문 작성의 입력**이다. 작성 전 필수:

1. **사용자 P0 답변 수령** (P0 건수는 §0.7-③ 결정 대기):
   - **Q-α** (도메인) — §0 Vision, §3 Domain Coverage 결정. ⚠️ **§0.7-② 별도 결정 필요**: r01 원본 Q-α (비즈니스 모델 a/b/c/d) 복원 여부.
   - **Q-λ** ⚠️ (anchor② 의미) — §1 헌법 결정 (현 설계 vs 전면 재설계). ⚠️ **§0.7-③ 별도 결정 필요**: r02·r04 source는 Q-λ를 "Critical"로 표기 — synthesizer 격상이 적절한지.
   - **Q-ω-A** (License 확약) — §5 AUTH 합법성 게이트.
   - **Q-ω-J** (구독 lapse 정책) — §11 폴백 동작.

2. **Critical Q-σ 답변 수령**: Anthropic API egress 승인 여부 → v1 vs v2 아키텍처 결정. 미승인 시 round-N 로컬 LLM 라운드 트리거.

3. **본 문서를 SOT로 사용** (⚠️ 감사 §B-NEW-CONCLUSION-P1 (h) self-disclose: 출처 태그 의무 부과는 synthesizer prescription. 사용자가 PRD 작성 시 임의 변경 가능):
   - **합성 침투도 박제 (§0.1.2.1 §8 행)**: 추적성 보존 정신 source-traceable / 형식 강제 ~100% synthesizer. 사용자 임의 변경 가능.
   - **권고 (synthesizer prescription)**: PRD 작성 시 모든 항목에 본 문서 출처 태그 (`final-research.md §N.M`) 부착 — 추적성 보존 정신과 정합하나 형식 강제는 source 0건
   - 본 문서 §3 선택지 매트릭스에서 사용자 답변에 따라 선택
   - 본 문서 §4 상충 매트릭스에서 폐기/유지 결정
   - 본 문서 §6 남은 공백을 PRD §15 RISKS / §16 ROADMAP에 반영
   - **§0.7 결정 대기 4건 + §0.8 사각지대 10건**도 PRD 작성 입력으로 함께 검토

4. **본 문서 외 보조 입력**:
   - `_meta/manifest.yaml` (raw 파일 경로 SOT — manifest count 90 vs final 92 +2 unaccounted 박제 §7.14)
   - 25 raw 파일 (필요 시 verbatim quote — 본 final §7.13.7에 다음 턴 verbatim 인용 대기 항목 14건 박제)
   - 라운드별 cross-cutting (5 self-validation + 4 conflicts + 4 parking-lot + 4 inter-teammate-questions + 2 framework-deviation + 1 subscription-cli-compliance-matrix = 20 cross-cutting 분석)
   - **`audit-report.md`** (본 final 무결성 감사 보고서 — 매핑 표 + 누락·왜곡·새-결론 33건 박제)

5. **PRD 작성은 별도 사용자 승인 필요** (절대 기준 ③). 본 문서 단독 작성으로는 PRD 진입 금지.

6. **본 final-research.md 추가 보강 대기** (감사 §B 잔여):
   - §7.13.7 verbatim 인용 대기 14건 (다음 턴 source read 후 보강)
   - §0.7 사용자 결정 대기 4건 (LOCAL-ANCHOR-EXEMPT / Q-α 복원 / Q-λ 우선순위 / §5.2 PRD 골격)
   - §0.8 사각지대 10건 중 P0 G-S4 (★ source-level fact-check) 별도 실행 권장

---

**문서 종료** — 본 `final-research.md`는 1·2·3·4차 누적 조사의 **무손실 통합 입력 (단 §B 잔여 보강 대기)**이며, **PRD 본문이 아니다**. 모든 결정은 사용자 P0 답변 + §0.7 결정 + §0.8 사각지대 검증 후 별도 턴에서 진행한다.

[작성자]: Claude Opus 4.7 (1M context)
[작성 시점]: 2026-04-28 (asia/seoul) — 감사 §B 보강본
[감사 보고서]: `prd-research/audit-report.md` (2026-04-28 작성, FULL 50 / PARTIAL 38 / DISTORTED 3 / LOST 1)
[절대 기준 적용]: ① 품질 절대우선 (감사 보강 — verbatim 추가, 임의 paraphrase 금지) / ② 데이터 외부 전송 ZERO + LOCAL-* 4-tier 태깅 (LOCAL-ANCHOR-EXEMPT는 §0.7-① 결정 대기) / ③ PRD 본문 작성 금지·결론 단정 금지·선택지 보존 (synthesizer 합성 결론 §5.1·§5.2·§5.3·§6.5 self-disclose 추가)
[원본 SOT]: `prd-research/_meta/manifest.yaml` (count 90 vs final 92 +2 unaccounted 박제 §7.14)
[총 통합 파일]: 92 (synthesis/.gitkeep 1개 의도적 제외) + final-research.md 자기 자신 = 94 find 결과 정합

[감사 보강 변경 요약]:
- 신설: §0.6.1 (r01 Q-α verbatim) / §0.6.2 (r02 Q-η~Q-ρ 11건 verbatim) / §0.6.3 (r04 Q-ω-A~K 옵션 verbatim) / §0.7 (결정 대기 4건) / §0.8 (사각지대 10건) / §7.9 (r02 T-01~T-21+W-01~W-03) / §7.10 (r03 B/R 12건) / §7.11 (r03 parking 60) / §7.12 (r04 parking 52 8 카테고리) / §7.13.1~§7.13.6 (P2 보조 verbatim) / §7.13.7 (다음 턴 verbatim 대기 14건) / §7.14 (manifest count 박제) / §7.3.1~§7.3.7 (naming-convention verbatim 7 sub-section)
- 보정: §1.1 attribution (r02·r03·r04 모두) / §1.4 LOCAL-ANCHOR-EXEMPT self-disclose 강화 / §2.2.5 PROV-DM 양립 복원 / §5.1 8 합의 self-disclose / §5.2 16-섹션 self-disclose + §0 Vision phrase self-disclose / §5.3 P0 4건 + Q-λ 격상 self-disclose / §6.5 14 후보 우선순위 self-disclose / §3.13 PRD §VERIFICATION 단정 self-disclose / §8 출처 태그 의무 self-disclose
- 미수정 (다음 턴 또는 사용자 결정 대기): §0.7 4건 본문 적용 / §0.8 10건 검증 / §7.13.7 verbatim 14건

[2026-04-29 gap-reflection 반영 (성찰 보강)]:
- 신설: §6.7 (4단 역방향 17 누락 인벤토리 + 3층위 판정표) / §6.8 (B1·B6·B7 부모 의도 심층조사) / §6.9 (12 신규 사용자 결정 변수 V-1~V-4·V-Iso-1~4·V-UX-1~4 + V-Reflect-1~4 격상 변수 + 사용자 목적 ① ② 정합성 점검표 + LOCAL 태그 보존 검증)
- 보정 (cross-ref 1줄만 추가, 본문 미수정): §0.6 / §0.8 / §5.3 (성찰 보강 cross-ref 박스)

[2026-04-29 trim-reflection 반영 (불필요 보강)]:
- 축소 (1줄 인덱스, 번호·제목·cross-ref 보존, 정보 손실 0): §4.5 (r02 8건 자인 1줄 제거 — R8) / §7.1 Manifest 재현 → §0.1 인덱스 (R1) / §7.2 Assumption-axes → §0.4·§0.5 인덱스 (R2) / §7.4 LOCAL 25 raw 합산 → §3.15 인덱스 (R3) / §7.5 누적 미해결 33건 → §0.6 인덱스 (R4) / §7.6 BLOCKED 12개 → §3.12 인덱스 (R5) / §7.7 Inter-teammate 합의 33건 → §4.6+§5.1 인덱스 (R6) / §7.8 신규 발견 64건 → §4.1+§4.2+§6.6 인덱스 (R7)
- 미수정 (보류 13건, 사용자 V-Trim-1·2·3 결정 대기): §4.9 framework deviation / §4.10 launch incident / §7.3 naming-convention verbatim / §7.9·§7.11·§7.12 parking-lot verbatim / §7.10 r03 self-validation B/R / §7.13.1~§7.13.6 감사 보정 verbatim / §7.13.7 보강 대기 14건 / §7.14 manifest count / §0.8 G-S2·3·6·9 메타 (G-S1·4·5·7·8·10은 직결로 보존)
- LOCAL anchor② 보존 검증: ~218 OK / ~78 PARTIAL / ~36 BLOCKED / 2 ANCHOR-EXEMPT — §3.15 박제로 추적성 100% 유지

[2026-04-29 adversarial-reflection 반영 (적대적 성찰 보강)]:
- 적대적 에이전트 3축 적용: A(운영 실패 전문가) / B(단순성 원리주의자) / C(6개월 후 유지보수자). 방어 불가 확정 9건 (BLOCKER 4 + Critical 5).
- 신설 (5 섹션): §0.9 (통합 결정 변수 Status Dashboard — C-1 해소: 80 변수 카테고리 통합 표 + 의존성 그래프 + LOCAL 검증 + 갱신 정책) / §0.10 (W1-W8 결정적 검증 인벤토리 — C-5/B5 BLOCKER 해소: 8 게놈 매핑 + 검증 위치 4 옵션 + V-4 cross-ref + 미정의 공백 4건) / §3.16 (운영 실패 Fallback — A-4/A-5/A-8 해소: 네트워크 단절 N-1~N-5 / 자원 고갈 R-1~R-6 / 부팅 실패 V-Iso 5 옵션 + 컴포넌트 7 분기) / §5.4 Phase 0 prepend (Minimal Viable — B-7 Critical 해소: 5 컴포넌트 + ★ 절대 목표 매핑 + Phase 1 마이그레이션 트리거 4건) / §6.9.5 (V-Reflect-1 우선순위 통합 가이던스 — C-9 BLOCKER 해소: 옵션 (a)/(b)/(c) 비교 + 12 변수 영향 매핑)
- 미수정 (방어 가능 + 부분 방어 + Major 보류): 방어 가능 3건(A-7/B-6/C-6) / 부분 방어 12건(A-1·A-2·A-3·A-6·B-1·B-2·B-3·B-4·B-5·C-3·C-7·C-10) / Major 2건(C-2 CF-ID renaming · C-4 박제 마커 표준화) — 사용자 별도 결정 또는 다음 turn 진행
- 보류 항목 (다음 turn): 개선안 5(C-8 manifest count +2 unaccounted) — *manifest 1:1 대조 검증 필요*. 본 turn 검증 진행 시 ABSOLUTE ANCHOR ③ "보고서/수정만" 위반 가능 → 사용자 별도 지시 후 진행 권장. 개선안 6·7·8·10도 부분 방어·Major 대상이라 본 turn 미적용.
- LOCAL anchor② 보존 검증: ~218 OK + 신규 옵션 (N-1·N-3·N-4·N-5 / R-1~R-6 / V-Iso 5 옵션) / ~78 PARTIAL + N-2 / ~36 BLOCKED (변동 없음) / 2 ANCHOR-EXEMPT (변동 없음) — 모든 신규 옵션 LOCAL 태그 명시, anchor② 위반 옵션 식별 목적만, soul.md "내장" 정합 (W1-W8 인벤토리)

[2026-04-29 final-reflection 반영 (마지막 성찰 보강)]:
- 마지막 성찰 필살기: *자기 처리 메타-층위 (Self-Handling Meta-Layer)* — 이전 4 성찰(감사/누락/불필요/적대)과 직교. 6 발견 (M-1 진입점 부재 / M-2 합성 침투도 미측정 / M-3 카운트 분포 부재 / M-4 성찰 종료 기준 부재 / M-5 자기 분류 모호 / M-6 부재 결정 부재).
- P0 신설 (2 섹션): §0.1.2 (Synthesizer 합성 침투도 박제 — M-2 해소: 8 self-disclose 박스의 source vs synthesizer 비율 매트릭스) / §6.9.2 V-Reflect-5 행 추가 (성찰 종료 기준 — M-4 해소: 결정론적 vs 수동 vs 시간 종료 옵션 + 자기 적용 박제).
- P1 신설 (3 섹션): §0.1.1 (Verbatim 인용 깊이 분포 박제 — M-3 해소: 4 측정 차원 인벤토리, 실측 round-05+ 트리거) / §6.9.6 (부재 결정 V-Cancel-1·2·3 — M-6 해소: 시스템 폐기·축소·round-05 중단 옵션) / §8.0 (First-Read Order — M-1 해소: PRD 작성자 시점 7단계 + 다음-turn 시점 4단계 + §8.1 본문 분리).
- 보정 (cross-ref 1줄만 추가, 본문 미수정): §5.1 / §5.2 / §5.3 / §5.4 / §6.5 / §6.7.3 / §7.13.1 / §8 8 박스 → §0.1.2.1 침투도 매트릭스 cross-ref (양방향 추적성 보장).
- P2 미반영 (사용자 별도 결정 대기): P2-1 (M-5 자기 분류 박제 — §0.3 작성 환경 표에 "본 문서 언어 분류: (a) 사용자 대화 — 한국어" 1줄 박제 — CLAUDE.md 절대 기준 1 정합 명시).
- LOCAL anchor② 보존 검증: ~218 OK / ~78 PARTIAL / ~36 BLOCKED / 2 ANCHOR-EXEMPT — 본 보강 모두 메타-층위 (인벤토리·매트릭스·순서 박제), 신규 LOCAL 옵션 0건 → 변동 없음. 절대 기준 ② 충족.
- §0.9 자동 sync 미실행 박제: 본 보강 후 통합 변수 카운트 80 → 84 (V-Reflect-5 +1 / V-Cancel-1·2·3 +3) — §0.9.1 카테고리 표 수동 sync는 별도 turn 또는 사용자 지시 후 진행 (§0.9.4 갱신 정책 정합).





