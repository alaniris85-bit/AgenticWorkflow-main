---
type: workflow-design
created: 2026-04-30
revised: 2026-05-01 (4차 설계도 — 6차 적대적 성찰 P0×11 + P1×9 + P2×6 = 26건 반영본 / 3차 = 5차 16건 + 6차 1단계 6건 / 1차 = prd.md 4차 + workflow-idea.md 5차 + 사용자 권장안 47건 통합)
parent-prd: prompt/prd.md (1457줄, 4차 적대적 성찰 반영본)
parent-idea: prompt/workflow-idea/workflow-idea.md (2137줄, 5차 감사 반영본)
parent-genome:
  source: AgenticWorkflow (parent organism)
  version: 2026-04-30
  inheritance: full-genome (헌법·SOT·CCP·검증·안전·기억·비판·투명)
output-target:
  child-system: 백신/바이오 QA AI 컨설팅 Agent (개인 참모 시스템)
  build-host: 사용자 macOS Apple Silicon 단일 머신 (NFR-9 가-1)
  install-mode: Claude Code 단독 자동 구현 (anchor ④ 코드 무능 정합)
absolute-anchors-applied:
  - 1-quality-first
  - 2-local-execution-zero-egress
  - 3-no-conclusion-assertion-EXTERNAL-ONLY
  - 3b-star-keyword-thresholds-NO-ESTIMATION
  - 4-user-code-illiterate
  - 5-subscription-cli-only-for-openai-gemini
  - 6-V10-individual-only
  - 7-traceability-without-implementation-detail
  - 8-adversarial-defense-priority-over-traceability
status: |
  draft (1차 설계도)
  본 파일은 *부모 AgenticWorkflow가 자식 QA 컨설팅 Agent를 빌드+운영*하는 청사진이다.
  사용자 검토·승인 후 Phase 1 Research 진입.
  실제 코드 구현은 사용자 "이대로 구현하라" 단언 후 별도 단계.
notation:
  "★": "제1 핵심 목적 verbatim 단위 (V-1~V-10)"
  "V-N": "★ verbatim 분해 ID (PRD §0.1·C.6.1)"
  "FR-N / NFR-N / SC-N / R-N / CON-N": "PRD §4·5·7·10·6 항목"
  "[LOCAL-OK / LOCAL-PARTIAL / LOCAL-BLOCKED / LOCAL-FALLBACK / LOCAL-CLI-CANDIDATE]": "로컬 실행 적합성 태그"
  "Phase 0/1/2+": "PRD §8 ROADMAP 단계"
  "★ 제1 목적 연결": "각 단계가 ★ verbatim 또는 anchor 또는 사용자 목적 1·2에 연결되는 명시 줄"
forbidden:
  - 사용자 코드 작성 요구 0건 (anchor ④)
  - 외부 데이터 *저장* 송출 0건 (anchor ②)
  - ★ 4 키워드 임계 시스템 추정 0건 (anchor ③b — 사용자 직접 단언만)
  - 외부 결론 단정 (외부 산출물 한정 — anchor ③ — 시스템 ↔ 사용자 내부는 능동 추정 박제 모드)
glossary:
  star: "★ 제1 핵심 목적 인용 마커 — 한 글자 변경 절대 금지"
  star-4-keyword: "V-5·V-6·V-7·V-8 4개 사용자 단언 영역 합칭 (인용 정확도 임계·페이지 캡처 해상도·하이퍼링크 도달 매체·3 답변 타입). 'star-keyword'·'4-keyword threshold'와 동의."
  V-N: "★ verbatim의 N번째 분해 단위 (V-1~V-10 — PRD §0.1 + workflow-idea §1)"
  V-1: "QA 업무 중 부사구 — 6개월~7년 longitudinal 동거 본질"
  V-3: "충분히 이해 — 질문 해석 4축 (literal/implicit/political/sender)"
  V-5: "Citation Faithfulness threshold (Levenshtein 비율)"
  V-6: "Page Capture resolution (dpi)"
  V-7: "Hyperlink reach mechanism (Skim URI + Frozen-copy 동시 충족)"
  V-8: "Answer type priority (regulatory-interpretation / industry-trend / direction 3 type × 4영역 매트릭스)"
  V-9: "답할 수 있도록 — 답변 수령 즉답성 본질"
  V-10: "1인 한정 단언 (single-user assertion — boolean true 강제)"
  anchor: "부모 AgenticWorkflow에서 상속된 8개 절대 제약 (anchor ①~⑧)"
  anchor-2: "외부 *저장* 송출 ZERO (PostToolUse output_secret_filter 강제 차단)"
  anchor-3: "외부 결론 단정 회피 (외부 산출물 한정 — 시스템↔사용자 내부는 능동 추정 박제 모드)"
  anchor-3b: "★ 4 키워드 임계의 시스템 추정 0건 — 사용자 직접 단언만"
  anchor-4: "사용자 코드 작성 요구 0건 (코드 무능 가정)"
  anchor-5: "OpenAI/Gemini는 사용자 구독 CLI(OAuth) only — API 키 경로 BLOCKED"
  anchor-6: "V-10 1인 한정 — 팀 미공유"
  anchor-8: "적대적 방어 우선 (G-2 ★ 신성성 약화 절대 금지와 동위)"
  Phase-0: "초기 빌드 진입 모드 — Claude-only + leaf-only 4 sub-agent + L0+L1+L1.5+L2 4계층 검증"
  Phase-1+: "기능 격상 진입 — R-Phase1-A·B·C·D 트리거 충족 시 사용자 단언으로 활성"
  orchestrator: "SOT 단일 쓰기 권한자 = Claude Code 메인 세션. sub-agent는 read-only"
  SOT: "Single Source of Truth — `.claude/state.yaml` 단일"
  pACS: "Provenance-Aware Confidence Score — F/C/L 자체 평가"
  audit-log: "ALCOA+ 9속성 + hash chain 검증 가능한 답변 거래 기록 (`.claude/audit.jsonl`)"
  assertions-jsonl: "★ 단언 별도 영역 (`.claude/assertions.jsonl`) — T4-C iii-2 정합"
  frozen-copy: "시점 고착 PDF 동결본 (deep-link migration 대비 V-7 매개)"
  deep-link: "V-7 도달 매개 — Skim URI(`skim://`) + frozen-copy 경로 동시 충족"
  ALCOA-plus: "Attributable·Legible·Contemporaneous·Original·Accurate·Complete·Consistent·Enduring·Available 9속성"
  CCP: "Code Change Protocol 절대 기준 3 — Step 1 의도·2 영향·3 설계 (Step 11에서 강제 적용)"
  CAP: "코딩 기준점 1·2·3·4 (코딩 전 사고·단순성·목표 기반·외과적 변경)"
---

# Workflow — 백신/바이오 QA AI 컨설팅 Agent (개인 참모 시스템) 자동 구축·운영 청사진

> **★ 제1 핵심 목적 (verbatim — 한 글자 변경 0)**
>
> **"QA 업무 중 상사,유관부서의 질문을 충분히 이해하고 답할 수 있도록 정확한 인용 (원문 페이지 캡쳐 + 하이퍼링크 포함)이 붙은 규제 해석, 업계 트렌드, 방향성 답변을 받는 개인 참모 시스템"**

> **본 파일의 위치**: `prompt/prd.md`(WHAT) + `prompt/workflow-idea/workflow-idea.md`(후보·트레이드오프) → **`prompt/workflow.md`(본 파일 — HOW 확정)** → 부모 Claude Code가 본 파일을 *그대로 자동 실행*해 자식 QA 컨설팅 Agent를 빌드·운영.
>
> **본 파일은 *설계도*이다 — 실행 명령은 별도 사용자 단언("이대로 구현하라" 또는 `/build-prd` 1회) 후 진행.**

---

## Overview

- **Input**: `prompt/prd.md` (1457줄, ★ verbatim + V-1~V-10 + FR-1~15 + NFR-1~10 + SC-1~7 + CON-1~8 + R-1~10) + `prompt/workflow-idea/workflow-idea.md` (2137줄, T1~T5 25+ 후보 + 사용자 권장안 47건)
- **Output**: 자식 시스템 — 백신/바이오 QA AI 컨설팅 Agent (개인 참모 시스템). 사용자 macOS 머신에서 *코드 0줄 작성*으로 빌드·운영. 첫 ★ 답변 1건 산출까지 사용자 자연어 입력 ≤10회.
- **Frequency**: 빌드 1회 (Phase 0 진입) + 운영 longitudinal 6개월~7년 (V-1 정합)
- **Autopilot**: enabled — 단, ★ 4 키워드 임계 + V-10 1인 한정 + 도메인 단언 등 *사용자 직접 단언* 영역은 자동 승인 *제외* (anchor ③b 정합)
- **pACS**: enabled — 모든 단계가 자체 신뢰 평가 (F/C/L) 박제. ★ 4 키워드 임계 미달 시 강제 abstain.

---

## Inherited DNA (Parent Genome)

> 본 워크플로우는 부모 AgenticWorkflow의 전체 게놈을 유전한다. 도메인은 다르지만 게놈은 동일하다 (`soul.md §0`).

**Constitutional Principles (도메인 맥락화)**:

1. **Quality Absolutism (절대 기준 1)** — *★ 4 키워드 신성성 100% 보존* + *최종 답변 품질이 사용자 ★ "충분히 이해" 만족도(SC-6)에 직결*. 속도·토큰·분량은 무시. **★ 4 키워드 임계 약화 절대 금지(G-2)** + **★ 영역 단순성보다 신성성 우선**.
2. **Single-File SOT (절대 기준 2)** — `.claude/state.yaml` 단일 파일에 모든 공유 상태 집중. **사용자 단언 audit log는 `.claude/assertions.jsonl` 별도 영역**(§1.3.3 ★ 확정 훼손 본문 박제 정합 / T4-C). SOT 쓰기는 Orchestrator만 — sub-agent들은 read-only + 결과를 Orchestrator가 흡수.
3. **Code Change Protocol (절대 기준 3)** — 자식 시스템 빌드 시 모든 코드 변경에 의도→영향→설계 3단계 적용. **CAP-1~4 내면화** (코딩 전 사고·단순성·목표 기반·외과적 변경). 단, 절대 기준 1과 충돌 시 품질 우선.

**Inherited Patterns (자식 발현 — 각 component의 *구체 발현*은 해당 Step Task에 직접 박제됨)**:

> 6차 P2-2 박제 — 9 component 표 제거 (Step Task와 중복). 발현 위치 색인:
> - 3-Phase Structure → Step 1~5 (Research) / Step 6~10 (Planning) / Step 11~18 (Implementation)
> - SOT Pattern → Step 5·11 + state.yaml 스키마 절
> - 4-Layer QA → Step 14 L0/L1/L1.5/L2
> - P1 Hallucination Prevention → Step 11 Q-1-β dispatcher + validate_*.py
> - P2 Expert Delegation → Sub-agents 절 (G-4 ≤5)
> - Safety Hooks → Hooks 절 (G-5 ≤3)
> - Adversarial Review → Step 9 + Step 14 L2
> - Decision Log → Decision Log 절 (autopilot-logs/)
> - Context Preservation → Step 16 + RLM 복원

**Domain-Specific Gene Expression (자식 시스템에서 강하게 발현되는 유전자)**:

- **★ verbatim 신성성 보존 유전자** (강 발현): V-5·V-6·V-7·V-8 4 키워드 임계는 *사용자 직접 단언만* (시스템 추정 0건) — anchor ③b 정합. ALCOA+ 9속성 모두 충족.
- **longitudinal 동반자 유전자** (강 발현): V-1 "QA 업무 중" 부사구의 6개월~7년 동거 본질 → FR-14 학습·SLTP 4-tier storage·environment-shift 항구 작동 (EV-1~5 정합).
- **참모 5 행동 체화 유전자** (강 발현): §0.2 5 행동(질문 이해·맥락 추론·권고·다음 무기·longitudinal)이 답변 산출 9단계에 *분산 매핑* — 형식이 정체를 정의하지 않음.
- **외부 결론 단정 회피 유전자** (특수 발현 — 분리 적용): anchor ③의 적용 범위가 *외부 산출물 한정*. 시스템 ↔ 사용자 내부는 *능동 추정 박제 모드* (FR-15) — 80 변수 떠넘기기 회피.
- **자기 재생산 유전자** (약 발현 — 의도적 약화): SC-5 W1-W8 게놈 검증은 *비-KPI*로 강등 (Q-7 정신) — ★ 외연 확장 회피.

---

## ★ 제1 목적 ↔ 본 워크플로우 단계 매핑 매트릭스 (Step → V-N + FR-N)

| Step | 단계명 | 제1 목적 직접 연결 | V-N 직접 충족 |
|---:|---|---|---|
| 1 | PRD·workflow-idea 적재 + Estimation Receipt 생성 (BM8-α) | FR-15 능동 추정 박제 + AC-9.1 자연어 1회 빌드 진입 | V-1·V-3·V-4 매개 |
| 2 | 사용자 단언 1~5회 + ★ 단언 슬롯 = 영수증 빨간 칸 (S4-rec-α) | §1.3.3 ★ 확정 훼손 해소 + ALCOA+ Attributable | **V-5·V-6·V-7·V-8 4 키워드 신성성 단언** + V-10 |
| 3 | 4영역 시드 코퍼스 11건 다운로드·verbatim 검증 (D-2) | FR-11 코퍼스 적재 + ★ 권위 출처 정합 | V-5·V-6·V-7 (코퍼스 = 인용·캡처·deep-link 물리 전제) |
| 4 | 환경 10 가정 + 디스크 N GB 자기 점검 + K-11 1·5·7년 환경 변동 매트릭스 (NFR-9 가-1~10 + L-4 detection cron) | NFR-9 + R-10 + 가-7 ★ 확정 훼손 본문 박제 + V-7 longitudinal 항구성 | V-1 longitudinal 지속 가능성 + **V-7 매개 환경 변동 생존** |
| 5 | SOT 부트스트랩 (`state.yaml` + `assertions.jsonl`) | 절대 기준 2 + §1.3.3 별도 영역 audit | V-5~V-8 단언 신성성 보존 |
| 6 | T6 도메인 분배 본격 회의 (4영역 분리 매트릭스 D-1-(b)) | 사용자 목적 1 verbatim "4영역 모두" 직접 | V-1·V-8 4영역 공통 본질 |
| 7 | Order 라운드 (U-1~5 채택 — S4-rec-α + BM8-α + S-3-α + J-1 + A-1-rec-α + A-2-rec-α) | §1.3.3 audit 닫음 + NFR-2 결정적 산식 격리 | V-5~V-8 단언 위치 + V-9 즉답성 |
| 8 | Convergence 라운드 (Phase 0 단일 대표 조합 사용자 확인) | G-1 단순성 + ★ 5요소 80% 충족 가설 작동 | V-3·V-5·V-7·V-9 직접 |
| 9 | Adversarial-5 라운드 (5차+ 적대적 성찰) | anchor ⑧ 적대적 방어 우선 + B.1.4 N-Patch-Priority-6 닫음 | 모든 V-N 보호 |
| 10 | Workflow-Entry 게이트 통과 (G8-1·2·3 PASS) | 사용자 "이대로 구현하라" 단언 후 빌드 진입 | V-9 받기 진입 시점 박제 |
| 11 | 자식 시스템 빌드 (sub-agent + hook + slash + SOT) | FR-9 자동 구현·완-1~4 4 차원 + AC-9.1·9.2 | V-10 1인 한정 + anchor ④ 코드 무능 |
| 12 | First-Question Bootstrap (시드 코퍼스 + 첫 답변 1회) | §0.5 (e) ≤1회 임계 + AC-11.1 적재 PASS | V-9 첫 받기 + V-1 진입 |
| 13 | 답변 산출 9단계 시퀀스 (FR-1~15 통합) | §4.11 통합 시퀀스 + 참모 5 행동 체화 | **V-3·V-5·V-6·V-7·V-8·V-9 6 V-N 동시 충족** |
| 14 | 다층 검증 게이트 4계층 (T4-B L0/L1/L1.5/L2) + L1.1 다국어 verbatim 보존 부속 게이트 (N-Patch-4) | NFR-1·2 + ★ 4 키워드 verbatim 100% + 영-한 번역 손실 0% | **V-5·V-6·V-7·V-8 신성성 보호 핵심** + 다국어 ① 보장 |
| 15 | ALCOA+ audit log + 사용자 단언 audit (T4-C 별도 영역) | FR-8 9속성 + §1.3.3-(i)(ii)(iii)(iv) | V-5~V-8 audit Attributable + V-10 audit |
| 16 | longitudinal 누적 (T2-C hook 트리오 background) | FR-14 + V-1 부사구 longitudinal | V-1·V-3·V-4 longitudinal 본질 |
| 17 | 운영 실패 복구 (Q-3·4·5 + L-4 통합 Failover Matrix 5-시나리오) | R-9 (f)·(g) + R-10 + FR-9 AC-9.4 자율 자가복구 + FR-11 deep-link 자동 마이그레이션 | V-1·V-9 연속성 + **V-7 매개 longitudinal 지속성** |
| 18 | 인스펙터 시연 모드 (FR-12 — Phase 1+) | SC-7 외부 검증 + §1.3.3-(iv) 단언 이력 시각 재현 | V-10 audit + ★ 신성성 longitudinal 가시화 |

---

## Local-Execution Invariant (모든 단계 공통 전제)

> **anchor ② "데이터 *저장* 송출 ZERO" + anchor ⑤ "OpenAI/Gemini 구독 CLI only"** 모든 단계에 *예외 없이* 적용.

| 항목 | 강제 사실 | 위반 시 처리 |
|---|---|---|
| 사용자 코퍼스 본문·답변·인용·audit log·★ 단언 | 외부 *저장* 송출 0건 (PostToolUse `output_secret_filter` 강제 차단) | 즉시 abstain + Hook exit 2 차단 |
| Anthropic Claude API (1차 추론) | 사용자 질의 텍스트 *추론용 1회 송신*만 허용 (CON-4 + Q-λ 능동 추정 박제) | 사용자 부정 시 v2 (Phase 3 로컬 LLM) 진입 |
| OpenAI Codex / Google Gemini | 사용자 구독 CLI(`codex` / `gemini`)를 OAuth로 호출만 허용 — API 키 경로 BLOCKED | API 키 발견 시 hook exit 2 + 사용자 안내 |
| 외부 가이드라인 PDF 다운로드 | 공개 자료 + 메타데이터 한정 (FR-11 AC-11.1 정합 / D-2 11 시드 한정) | 비공개 자료 발견 시 abstain |
| 클라우드 storage·shared workspace | **[LOCAL-BLOCKED]** | 빌드 진입 시 자기 점검 차단 (NFR-9 가-6 1인 한정) |
| 외부 검증 위탁 (SC-6.3 면-③) | *물리 매체 인계* 또는 *사용자 머신 직접 확인* 모드만 (FR-12 AC-12.5) | 송출 시도 시 hook 차단 |

**모든 단계의 도구·라이브러리·메커니즘은 다음 LOCAL-* 태그 중 하나를 부착한다**:
`[LOCAL-OK]` / `[LOCAL-PARTIAL]` / `[LOCAL-BLOCKED]` / `[LOCAL-FALLBACK]` / `[LOCAL-CLI-CANDIDATE]` / `[LOCAL-MCP-CANDIDATE]` / `[LOCAL-AMBIG]` / `[LOCAL-ANCHOR-EXEMPT]`

---

# Phase 1 — Research (PRD 적재·사용자 단언·환경 점검·SOT 부트스트랩)

> **목적**: ★ 4 키워드 임계의 *사용자 직접 단언* 도착 + 4영역 시드 코퍼스 보유 + 환경 7 가정 PASS → SOT 부트스트랩 완료. 빌드 진입 *전제* 충족.
>
> **사용자 행동 임계**: §0.5 단계 (a)·(b) 임계 — 자연어 입력 ≤ **6회** (1회 빌드 트리거 + 5회 영수증 부정).

---

### Step 1. PRD·workflow-idea 적재 + Estimation Receipt 생성 (BM8-α)

- **★ 제1 목적 연결**: V-1·V-3·V-4 매개 + FR-15 능동 추정 박제 + AC-9.1 자연어 1회 빌드 진입 + §0.5 단계 (a) PRD 입력 임계.

#### 1.0 ★-Core/Mediate/Weak 분류 적재 (6차 P0-6 박제 — workflow-idea §3.0 직접 인용)

> **목적**: workflow-idea §3.0.1~3 25 항목의 ★ 연결 강도 분류표를 본문에 박제. Phase 0 빌드 우선순위 결정 근거.

| 강도 (I/II/III) | 분류 | workflow-idea 항목 (대표) | 자식 발현 위치 |
|---|---|---|---|
| **★-Core (8건, I 직접)** | V-3·V-5·V-6·V-7·V-8·V-9 직접 발현 후보 | T2-A 질문 이해 / T4-A Citation Gate / T4-B 4계층 / T4-C 별도 audit / T1-B 영수증 single-pass / T1-E 코퍼스 4영역 / D-1 4영역 분리 / D-2 11 시드 | Step 13·14·15 + Step 1·2·3 |
| **★-Mediate (11건, II 매개)** | 신성성 보존 매개 | T2-B 수신자 양식 / T2-C longitudinal / T3-A SLTP / Q-1-β dispatcher / J-1 결정적 산식 / S4-rec-α 빨간 칸 / N3-Math-α / V10-Audit-α / P1-Patch-α / N-Patch-1·4·8 / M-Patch 변경 슬롯 | Step 2·11·14·16 |
| **★-Weak (6건, III 약 발현)** | DNA 검증 비-KPI 강등 영역 | W1-W8 게놈 검증 / SC-5 자기 재생산 / FR-12 인스펙터 시연 (Phase 1+) / Phase 1+ R-Phase1-A·B·C·D 격상 트리거 / 5 수신자 확장 / 3-way agreement Phase 1+ | 절대 기준 자기 점검 절 + Phase 1+ 격상 라운드 절 |

> **분류 갱신 의무 (workflow-idea §3.0 self-disclose 정합)**: 후속 라운드(7차+)에서 강도 변경(예: ★-Mediate → ★-Core 격상) 발생 시 본 표 + workflow-idea §3.0 양 곳 동시 갱신.
>
> **★ 제1 목적 연결**: 본 분류표는 *Phase 0 의도된 격하 vs 비의도된 결손* 구분의 근거 — 6차 성찰 누락 4건(N-Patch-4·L-4·K-11·N-Patch-8) 중 ★-Core/Mediate에 해당하는 항목은 *비의도된 결손*으로 P0 우선순위 보강 의무.

#### 1.1 Estimation Receipt 형식 정의 (6차 P1-6 박제 — workflow.md self-contained 정합)

> **형식**: 마크다운 표 + YAML frontmatter (혼합). 1 화면 ≤ 30 항목 임계 (NFR-10.1 입력 부담 회피).

**필수 6 섹션**:

1. **FrameworkMetadata**: `source: prompt/prd.md (1457줄)` + `entry: BM8-α 자연어 1회 또는 /build-prd`
2. **5 P0 Active Estimations** (Q-α·Q-λ·Q-ω-A·Q-ω-J·Q-σ — 각 행에 `source: <prd.md §N>` 의무):
   - Q-α 도메인 (prd.md §0.6.1) — 기본값 "백신/바이오 + (컨설팅 + 클라이언트 납품) 하이브리드"
   - Q-λ 구현 범위 (prd.md §8.2) — "Phase 0 = Claude-only + leaf-only 4 sub-agent"
   - Q-ω-A 첫 답변 임계 (prd.md §5.2 NFR-3) — "≤ 5분"
   - Q-ω-J 재귀 임계 (prd.md §1.3.2) — "≤ 3회 부정·재추정 사이클"
   - Q-σ 장기 운영 정책 (prd.md §0.2 + V-1) — "6개월~7년 longitudinal"
3. **4 §0.7 결정** (prd.md §0.7 직접 인용 의무).
4. **12 §6.9 V 변수** (prd.md §6.9 직접 인용 의무 — V-1~V-10 + V-Reflect-1·2).
5. **47 사용자 권장안 기본값** (부록 D 47건 매핑 표 cross-ref — 본 영수증은 *기본값 채택* 1열만, 상세는 부록 D).
6. **★ 4-Keyword 빨간 칸 (사용자 단언 의무)** — V-5·V-6·V-7·V-8·V-10 5 슬롯, 기본값 *공란* (anchor ③b 정합 — 시스템 추정 박제 0):

   | V-N | 항목 | 기본값 | 사용자 단언 입력 |
   |---|---|---|---|
   | **V-5** | Citation Faithfulness | (공란) | [필수 입력] |
   | **V-6** | Page Capture dpi | (공란) | [필수 입력] |
   | **V-7** | Hyperlink mechanism | (공란) | [필수 입력] |
   | **V-8** | 3 Answer types × 4영역 | (공란) | [필수 입력] |
   | **V-10** | 1인 한정 | (공란) | [필수 입력] |

> **빨간 칸 시각 분리 구현 (S4-rec-α)**: markdown 테이블의 V-N 행에 `<!-- RED-CELL -->` HTML 주석 + 본문 prefix `**[★ 빨간 칸]**` 명시 (시각 차별화). 영수증 렌더 시 사용자 가독 의무.
>
> **검증** (`validate_workflow.py W1·W2·W3`):
> - W1: ★ verbatim 변경 0건
> - W2: 6 섹션 필수 박제 + 모든 추정값에 `source: <prd.md §N>` 태그 존재
> - W3: 빨간 칸 5 V-N 모두 입력 슬롯 존재 + 기본값 공란 PASS

- **Pre-processing**:
  - PRD §0.1 ★ verbatim 추출 (한 글자 변경 0건 — `validate_workflow.py` W1 검증).
  - PRD §0.6·§0.7·§6.9 미해결 변수 + workflow-idea §5.4 U-1~U-5 + 사용자 권장안 47건(이전 세션 박제) 통합 추출.
  - **P1-Patch-rec PreToolUse hook (Q-1-β 통합 dispatcher 흡수)**: 외부 송출 가능 payload 정제 — 사용자 코퍼스 본문 0건·메타데이터·프롬프트만 송신 (anchor ② 강화).
- **Agent**: `@orchestrator` (Claude Code 메인 세션, model: opus)
- **Verification** (Task 앞에 배치):
  - [ ] **구조적 완전성**: Estimation Receipt 1장 — 5 P0 (Q-α·Q-λ·Q-ω-A·Q-ω-J·Q-σ) + §0.7 4 결정 + §6.9 12 V 변수 모두 표 형식 박제.
  - [ ] **데이터 정합성**: ★ verbatim 4 키워드 임계 영역(V-5·V-6·V-7·V-8)은 *추정값 박제 0건*, *사용자 단언 슬롯 빈칸* — 영수증 *빨간 칸* 시각 분리 (S4-rec-α 정합).
  - [ ] **기능적 목표**: 사용자 권장안 47건 모두 영수증 시스템 추정값 영역에 *기본값 채택*으로 박제 (예: D-1=4영역 분리 매트릭스 / D-2=11 시드 코퍼스 / U-1=S4-rec-α / U-2=BM8-α / U-3=leaf only / U-4=Phase 1+ / U-5=1.5배).
  - [ ] **파이프라인 연결**: 영수증이 Step 2 *사용자 부정·수정* 입력 형식과 호환 — 자연어 1회로 부정 가능한 항목별 ID 부착.
- **Task** (English, AI 성능 정합):
  > Read `prompt/prd.md` and `prompt/workflow-idea/workflow-idea.md` in full. Generate an **Estimation Receipt** (single document) that pins:
  > 1. The ★ verbatim (a single character change is forbidden — copy verbatim from PRD §0.1).
  > 2. **System active estimations** for 5 P0 + 4 §0.7 decisions + 12 V variables, *each with source citation* (e.g., "Q-α: vaccine/bio + (consulting + client delivery hybrid) — source: user verbatim + final-research §0.6.1").
  > 3. **System default selections** for User Recommendations 47 (anchor: S4-rec-α / BM8-α / D-1-(b) / D-2 11 seeds / A-1-rec-α / A-2-rec-α / N3-Math-α / P1-Patch-α / P4-Patch-rec / V10-Audit-α / Phase 0 single representative combination 17 areas) — pinned as defaults the user can negate.
  > 4. **★ 4-Keyword User Assertion Slots** in a *visually distinct red-bordered section* (per S4-rec-α): V-5 Citation Faithfulness threshold / V-6 Page Capture resolution / V-7 Hyperlink reach mechanism / V-8 3 answer types — *blank by default, user direct assertion required*.
  > 5. Output the Receipt to `outputs/step-01-estimation-receipt.md`.
  > 6. Do NOT estimate ★ 4-keyword thresholds — anchor ③b violation.
- **Output**: `outputs/step-01-estimation-receipt.md` (Estimation Receipt 1장 — 1 화면 ≤ 30 항목 임계 정합 / NFR-10.1 입력 부담 회피).
- **Translation**: `@translator` → `outputs/step-01-estimation-receipt.ko.md` (사용자 가독성 + 영수증 빨간 칸 한국어 라벨).
- **Post-processing**: `validate_workflow.py W1·W2·W3` 실행 — ★ verbatim 변경 0건 + ID 충돌 0건 + LOCAL-* 태그 누락 0건 검증.
- **Review**: `@fact-checker` (영수증 시스템 추정값 *출처 정합 검증* — 47 권장안 모두 workflow-idea·prd 직접 인용 PASS 의무).
- **실패 시 복구 (Recovery)**:
  - PRD/workflow-idea 파싱 실패 → 자동 재시도 3회 (decorrelated jitter — N4-23) + FAIL 시 사용자 비기술 안내 ("PRD 파일을 읽을 수 없습니다 — 파일 경로 확인 후 자연어로 알려주세요").
  - ★ verbatim 변경 검출 → 즉시 abstain + W1 FAIL 보고 + 사용자에게 PRD 원본 복원 요청.
  - 권장안 47건 중 박제 누락 발견 → 누락 ID 보고 + 자동 재추출 1회.
- **사용자 행동**: "이 PRD로 만들어줘" 자연어 1회 (BM8-α 자연어 alias) — 또는 `/build-prd` 슬래시 1회.

---

### Step 2. (human) 사용자 단언 1~5회 + ★ 단언 슬롯 빨간 칸 채움 (S4-rec-α)

- **★ 제1 목적 연결**: §1.3.3 ★ 확정 훼손 본문 박제 직접 해소 + ALCOA+ Attributable 5-tuple 박제 + V-5·V-6·V-7·V-8·V-10 사용자 직접 단언.
- **Pre-processing** (5차 성찰 D1-1 신규 박제):
  - Step 1 영수증의 ★ 4 키워드 빨간 칸 5 슬롯(V-5·V-6·V-7·V-8·V-10) + 가-5 영어 가독 단언 슬롯 (D0-2 정합) 활성화.
  - 임시 단언 큐 파일 부트스트랩: `.claude/pending-assertions.tmp.jsonl` 생성 (Step 5 hash chain 부트스트랩 전 임시 적재). orchestrator가 사용자 자연어 응답을 파싱해 큐에 append → Step 5에서 일괄 hash chain 생성 후 임시 파일 삭제.
  - UserPromptSubmit hook 부재 시점 (Phase 1 = 자식 시스템 빌드 전)이므로 *부모 시스템 orchestrator*가 사용자 응답 직접 캡처.
- **Agent** (5차 성찰 D1-1 신규 박제): `@orchestrator` (Claude Code 메인 세션 — 부모 시스템 orchestrator 역할). sub-agent 호출 0 (Step 5 SOT 부트스트랩 전 단계 — leaf only 정합).
- **Action** (사용자 행동 — anchor ④ 코드 0줄):
  1. Step 1 영수증 1 화면 검토 (가독 시간 권장 ≤ 5분 — V-9 즉답성 본질 정합, 단 본 단계는 *진입 1회성*이므로 NFR-3 5분 임계 *외부*).
  2. **★ 4 키워드 빨간 칸** 5 항목 자연어 단언 (예시):
     - V-5 인용 정확도 임계: "verbatim 100%" 또는 "85% 이상" (시스템 *추정 박제 금지*).
     - V-6 페이지 캡처 해상도: "200dpi" 또는 사용자 단언.
     - V-7 하이퍼링크 도달 매체: "(i) 로컬 동결본 PDF + (ii) 페이지캡처 PNG 동시 충족" 또는 사용자 단언.
     - V-8 3 답변 type 우선순위: "규제 해석 = R&D·GMP·RA / 방향성 = Pilot 우선" 또는 사용자 단언.
     - V-10 1인 한정 단언: "예, 1인 사용 — 팀 미공유" (강제 단언 — 미단언 시 빌드 차단).
  3. **시스템 추정값 부정·수정 자연어 ≤ 5회** (영수증 5 P0 + 4 §0.7 + 12 V 변수 + 47 권장안 영역 — 부정 안 한 항목은 추정값으로 자동 진행).
- **Command**: 자연어 응답 (BM8-α — 슬래시 부재 모드) 또는 `/assert <항목ID> <값>` 슬래시 보조.
- **Autopilot Default**: ★ 4 키워드 빨간 칸 5 항목은 **autopilot 자동 승인 *제외*** (anchor ③b 정합 — 사용자 직접 단언 의무). 시스템 추정값 영역만 autopilot 자동 진행 (5초 사용자 무응답 시).
- **★ 단언 audit log 의무**: 단언자=사용자 / 시각 (UTC ISO8601) / 변수 ID (V-N) / 단언값 / 자연어 원문 verbatim 5-tuple → 우선 `.claude/pending-assertions.tmp.jsonl`에 append (Step 5에서 hash chain 생성 후 `.claude/assertions.jsonl`로 이동) — T4-C iii-2 정합 + N4-27 21 CFR Part 11 §11.10(e).
- **Output** (5차 성찰 D1-1 신규 박제):
  - `.claude/pending-assertions.tmp.jsonl` (5+ entries — V-5·V-6·V-7·V-8·V-10 + 가-5 영어 가독 + 47 권장안 부정 응답 N건)
  - `outputs/step-02-assertion-summary.md` (사용자 단언 요약 + 추정값 부정·수정 결과)
- **Translation**: `@translator` → `outputs/step-02-assertion-summary.ko.md`.
- **Post-processing**: 임시 큐 무결성 검증 — V-5·V-6·V-7·V-8·V-10 5건 모두 존재 PASS 의무 (1건이라도 부재 시 빌드 차단).
- **실패 시 복구**:
  - 사용자 응답 ≥ 6회 → NFR-7 ≤10회 임계 위반 가능 — 자기 점검 보고 + "응답이 많아지고 있습니다 — 추정값 일괄 채택을 권장합니다" 비기술 안내 (§5.5.4 권장-γ 정합).
  - V-5~V-8·V-10 빨간 칸 미단언 → 빌드 차단 + 단언 도착까지 대기.
  - 사용자 부정·재추정·재부정 사이클 ≥ 3회 / 영향 변수 연쇄 갱신 ≥ 5단계 → §1.3.2 재귀 임계 도달 → *명시 trade-off 제시 모드 강제 전환* (AC-15.4 정합).

#### 2.5 ★ 단언 슬롯 위치 4옵션 비교 (6차 P0-9 박제 — workflow-idea §4 직접 인용)

> **목적**: workflow-idea §4 "★ 4 키워드 슬롯 위치 회피 불가 결정 영역"의 4옵션을 본문에 박제. 본문 결정은 이미 채택(영수증 빨간 칸 = S4-rec-α). 후속 변경 비교 근거 가시화.

| 옵션 | 슬롯 위치 | audit 정합 (§1.3.3-(i)) | 즉답성 | NFR-7 ≤10회 | anchor ③b 정합 | 본문 채택 |
|---|---|---|---|---|---|---|
| **U-1-α (S4-rec-α)** | Estimation Receipt 빨간 칸 (Step 1·2 시점) | ✅ 별도 영역 + 단일 위치 | 빌드 진입 1회성 | 1~5회 | ✅ | **✅ 채택** |
| U-1-β (게이트 직전) | Step 14 L1 게이트 진입 직전 단언 | ⚠️ 답변별 단언 누적 — audit 영역 닫힘 차단 어려움 | 답변마다 지연 발생 | 답변당 +1회 → 임계 위반 | ⚠️ 시스템 추정 박제 위험 (답변별 누락 시) | ❌ |
| U-1-γ (첫 질문 직전) | Step 13 첫 질문 진입 직전 1회 | ⚠️ 빌드 후·첫 질문 전 단계 신설 의무 | 빌드 후 1회 추가 | +1회 | ✅ | ❌ (Step 12 First-Question Bootstrap과 중복) |
| U-1-δ (다중 위치) | Step 1·2·14·17.5 분산 단언 | ❌ 다중 위치 = 단일 SOT 위반 | 분산 지연 | +N회 | ❌ 누락 시 닫힘 차단 불가 | ❌ |

> **채택 근거**: U-1-α는 *audit 영역 닫힘 차단* + *단일 SOT 정합* + *NFR-7 ≤10회 산술* 모두 PASS. 사용자 부정 시 Step 2 빨간 칸 외 영역 변경 슬롯에서 U-1-β로 전환 가능 (단, audit 정합 약화 비기술 안내 의무).
>
> **★ 제1 목적 연결**: ① "정확한 인용 (verbatim)" 신성성 = 단일 슬롯 위치에서 사용자 직접 단언 PASS 의무. 다중 위치 시 누락 가능성 = V-5·V-6·V-7·V-8 신성성 약화 직접 위협.

---

### Step 3. 4영역 시드 코퍼스 11건 다운로드·verbatim 검증 (D-2)

- **★ 제1 목적 연결**: V-5·V-6·V-7 *물리 전제* (코퍼스 부재 시 인용 0) + FR-11 AC-11.1·11.3 + 사용자 목적 1 "4영역 모두" 직접.

#### 3.0 시드 코퍼스 설계 원칙 + 범위 외 정책 (6차 P2-6 박제)

> **목표**: 4영역(R&D·Pilot·GMP·RA-CMC) QA 질문 상위 80% 커버 가설 — 11건 시드. 신뢰성 = ICH/FDA/EMA 공식 권위 (D-4 위계).

**선정 근거 (영역별)**:

| 영역 | 가이드라인 | 선정 근거 | 커버 범위 |
|---|---|---|---|
| **R&D** | ICH Q5E | Comparability of biotech products — 백신/바이오 비교성 의무 | 세포주·MCB·배치 비교 |
| **R&D** | ICH Q5A | Viral safety — R&D 안전성 시험 필수 | 바이러스 감염 시험 |
| **R&D** | ICH Q6B | 생물의약품 규격 설정 — R&D 품질 기준 | API/DP 규격 |
| **Pilot** | ICH Q8 | Pharmaceutical development — Pilot scale-up 설계 | pilot batch 설계 |
| **Pilot** | ICH Q9 | Risk management — Pilot FMEA/FTA | 위험 분석 |
| **Pilot** | ICH Q10 | PQS — Pilot 이후 운영 품질 시스템 | 품질 관리 체계 |
| **GMP** | 21 CFR Part 211 | FDA biologics GMP — 미국 제조 기준(절대) | 제조 공정·QA·기록 |
| **GMP** | EU GMP Annex 1 | EU 멸균 의약품 GMP (EU 수출) | 멸균 공정 |
| **RA-CMC** | ICH M4Q | CTD Module 3 — RA 규제 제출 ICH 통합 양식 | CMC 전체 문서화 |
| **RA-CMC** | EMA Process Validation Guideline | EU 권장 CMC — EMA 심사 기준 | EU 심사 |
| **RA-CMC** | FDA Process Validation Guidance | FDA 권장 공정 검증 — RA 실질 기준 | 공정 검증 |

**커버 범위 외 (질문 처리 정책)**:

| 영역 외 시나리오 | 자동 처리 |
|---|---|
| 특정 원료 공급처(예: Sigma-Aldrich LOT) | abstain + `unsupported_reason: vendor-specific` 마킹 + FR-11 갱신 안내 |
| 사용자 SOP (당사 GMP 절차) | abstain + `unsupported_reason: user-internal-sop` + 사용자 비기술 안내 ("내부 SOP 문서 추가 필요") |
| 임상 개발 QA (ICH E1-E6) | abstain + `unsupported_reason: clinical-out-of-scope` (Phase 1+ 코퍼스 확장 후보) |
| 신규 가이드라인 신판 (예: Q5E R2) | Step 17.5 L-4 detection 자동 발동 + 사용자 단언 후 코퍼스 갱신 |

> **운영 중 코퍼스 갱신 정책**: ICH/FDA/EMA 신판 릴리스 시 Step 17 §17.5 L-4 자동 감지 → 사용자 단언 후 부분 갱신. 신규 영역 추가 (예: 임상 QA)는 Phase 1+ 격상 트리거.
>
> **★ 제1 목적 연결**: 11건 코퍼스 = "정확한 인용" 물리 전제. 범위 외 처리 정책 박제 = 6개월 후 사용자가 "왜 이 질문은 답할 수 없는가"에 시스템이 명확히 답할 수 있는 근거.

- **Pre-processing**:
  - 4영역 × 시드 코퍼스 매트릭스 (D-2 권장안 박제):
    - **R&D**: ICH Q5E (Comparability) / ICH Q5A (Viral Safety) / ICH Q6B (Specifications)
    - **Pilot**: ICH Q8 (Pharmaceutical Development) / ICH Q9 (Risk Management) / ICH Q10 (PQS)
    - **GMP**: 21 CFR Part 211 (FDA biologics GMP) / EU GMP Annex 1 (Sterile Manufacture)
    - **RA CMC**: ICH M4Q (CTD Module 3 — 단일 가이드라인 PDF, *3.2.S Drug Substance + 3.2.P Drug Product 섹션 포함*) / EMA Guideline on Process Validation (CHMP/CVMP/QWP/BWP/70278/2012) / FDA Guidance for Industry: Process Validation General Principles and Practices (5차 성찰 D2-3 정합 — RA CMC 영역 *3 별개 PDF*로 박제하여 11건 산술 PASS).
  - 출처 검증: ICH `https://www.ich.org/`, FDA `https://www.fda.gov/`, EMA `https://www.ema.europa.eu/` 공식 메타데이터 한정 (P3 정확성 + anchor ② 메타데이터·공개 자료 한정).
- **Agent**: `@corpus-loader` sub-agent (model: sonnet, tools: `WebFetch`, `Bash`, `Write`)
- **Verification**:
  - [ ] **구조적 완전성**: 4영역 × 11건 모두 다운로드 PASS — 누락 0건.
  - [ ] **데이터 정합성**: 각 PDF 다운로드 직후 SHA-256 hash + page count 검증 (Q-4-β checksum 정합) → ICH/FDA/EMA 공식 메타데이터 hash와 일치.
  - [ ] **파이프라인 연결**: 코퍼스 storage 위치(`.claude/corpus/<area>/<id>.pdf`) + 메타데이터 인덱스(`.claude/corpus/index.yaml`)가 Step 11 자식 시스템 빌드의 검색 sub-agent 입력 형식과 호환.
  - [ ] **교차 단계 추적성**: 각 PDF에 *download timestamp + SHA-256 + source URL* 메타데이터 부착 — Step 15 audit log 추적 가능 [trace:step-3].
- **Task** (English):
  > Download 11 seed corpus PDFs from ICH/FDA/EMA official sources to `.claude/corpus/<area>/<id>.pdf`. For each:
  > 1. Verify SHA-256 against published checksum (FDA/EMA OpenAPI / N4-18 + N4-17 eCFR XML).
  > 2. Run PyMuPDF `get_pixmap(dpi=200)` on page 1 to verify digital PDF (NFR-9 가-2 정합) — if scanned image PDF detected, abstain that PDF + flag for user (NFR-9 가-2 violation, abstain path = N-Patch-Priority-2 정합).
  > 3. Index metadata in `.claude/corpus/index.yaml`: id, area, title, version, download_ts, sha256, source_url, page_count, language.
  > 4. Apple Vision OCR 80ms/page (N4-13) for fallback text extraction layer (LOCAL-OK macOS).
  > 5. **DO NOT** send corpus body text externally (anchor ② strict).
- **Output**:
  - `.claude/corpus/<R&D|Pilot|GMP|RA-CMC>/<id>.pdf` × 11
  - `.claude/corpus/index.yaml` (메타데이터 인덱스)
  - `outputs/step-03-corpus-load-report.md` (적재 결과 + abstain 항목 + 디스크 사용량 보고)
- **Translation**: `@translator` → `outputs/step-03-corpus-load-report.ko.md`.
- **Post-processing**:
  - 디스크 사용량 측정 → SOT `state.yaml.disk_usage` 갱신.
  - `validate_workflow.py W6` (LOCAL-* 태그 정합 검증).
- **Review**: `@reviewer` (다운로드 누락 / hash 불일치 / 스캔 PDF 검출 PASS 의무 — 4영역 시나리오 진입 차단 검증).
- **실패 시 복구**:
  - 네트워크 단절 → decorrelated jitter 재시도 3회 (N4-23) → FAIL 시 사용자 비기술 안내 ("인터넷 연결 확인 후 자연어로 재시도").
  - SHA-256 불일치 → 즉시 폐기 + 출처 재확인 + 사용자 알림 (변조 의심).
  - 스캔 PDF 검출 (NFR-9 가-2 위반) → 해당 PDF abstain + Apple Vision OCR fallback 마킹 + 사용자 단언 시 변경 가능 (예: "OCR 후 사용" 또는 "다른 디지털 PDF로 교체").
  - 디스크 부족 (NFR-9 가-7 위반) → R-10 storage 정리 정책 발동 또는 사용자에게 외부 storage 안내 (T3-D ESF).

---

### Step 4. 환경 10 가정 자기 점검 (NFR-9 가-1~10 + 디스크 N GB)

> **5차 성찰 D0-2 박제**: 가-8/9/10(Python+PyMuPDF / Skim.app / GPG) 신규 추가 — V-7 deep-link·V-5/V-6 인용·캡처·Step 18 GPG 서명 모두 직접 의존 환경. 환경 부재 시 빌드 0초 차단.

- **★ 제1 목적 연결**: NFR-9 + R-10 + 가-7 ★ 확정 훼손 본문 박제 + V-1 longitudinal 지속 가능성 + AC-9.4 빌드 실패 자동 진단 + **V-7 매개 인프라 가시화 (Skim deep-link)** + **V-5/V-6 인프라 가시화 (PyMuPDF·Apple Vision OCR)**.
- **Pre-processing**:
  - 디스크 N GB 추정 산식 (NFR-9 가-7) — **5차 성찰 D0-5 산식 분리 박제**:
    - 코퍼스 = 11 PDF × 평균 5MB = ~55MB (1회 적재 / 시점 무관)
    - 페이지캡처 PNG (200dpi) = 답변별 ~5매 × 일일 답변 5건 × ~500KB = **~12.5MB/일**
    - 동결본 = 인용 횟수 × 평균 10MB ≈ **~50MB/일**
    - audit log (FR-8) = 일일 ~10MB
    - FR-14 학습 데이터 = ~830MB/월 (6개월 ~5GB 도달 후 SLTP T2 강등)
    - **6개월 합산 추정 (Phase 0~1 진입)**: 코퍼스 0.055GB + 캡처 (12.5MB×180일) 2.25GB + 동결본 (50MB×180일) 9GB + audit (10MB×180일) 1.8GB + 학습 5GB = **~18.1GB** (6개월 시점 디스크 사용량 — 7년 환산 아님).
    - **7년 합산 추정 (V-1 longitudinal 종단)**: 코퍼스 0.055GB + 캡처 (12.5MB×365×7) 32GB + 동결본 (50MB×365×7) 128GB → SLTP T3·T4 정리 후 잔존 ~30GB + audit (10MB×365×7) 25GB + 학습 잔존 ~5GB = **~92GB raw / ~42GB SLTP 정리 후**.
    - **임계값 50GB** = *7년 SLTP 정리 후 종단 추정 + 안전 여유 20%* — 6개월 시점은 ~18GB / 1년 시점 ~25GB 추정.
    - **R-10 storage 정리 정책 발동 트리거**: 디스크 사용 80% (40GB) 도달 시 자동 발동 — *갑작스런 정리 통보 회피* (5차 성찰 B-11 차단점 직접 해소).
    - 모든 임계값은 *시스템 능동 추정 박제* — 사용자 부정 시 Step 2 영수증 빨간 칸 외 영역에서 변경.
- **Agent**: `@health-check` sub-agent (model: haiku, tools: `Bash`, `Read`)
- **Verification**:
  - [ ] **구조적 완전성**: 10 가정 모두 점검 — PASS·FAIL 표 박제.
  - [ ] **기능적 목표**: 가-1 macOS Apple Silicon 확인 (`uname -m == arm64`) / 가-2 코퍼스 디지털 PDF 확인 (Step 3 통합) / 가-3 Claude Code Max 구독 활성 (`/login` 토큰 검사) / 가-4 인터넷 연결 (`ping -c 1 anthropic.com`) / 가-5 영어 가독 (Step 2 사용자 단언 통합 — 가-5 단언 슬롯 신규 박제) / 가-6 1인 한정 (Step 2 V-10 단언 통합) / 가-7 디스크 ≥ 50GB 가용 (`df -k /`) / **가-8 Python 3.10+ + PyMuPDF + pillow + Apple Vision OCR (`python3 -c "import fitz, PIL.Image; print('ok')"`)** / **가-9 Skim.app 설치 (`mdfind -name Skim.app | head -1` non-empty — V-7 `skim://` deep-link 매개)** / **가-10 GPG 설치 (`which gpg`) — Step 18 AC-12.2 서명된 archive 의존**.
  - [ ] **데이터 정합성**: 가-7 임계값(50GB) + 가-8/9/10 신규 가정은 *시스템 능동 추정 박제* — 사용자 부정 시 변경.
  - [ ] **anchor ④ 코드 무능 정합 자동 설치**: 가-8/9/10 미충족 시 자동 설치 흐름 박제 — Homebrew 미설치 시 사용자에게 *비기술 안내 1회* 후 사용자 단언 받아 `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"` 실행 → `brew install skim gnupg` + `pip3 install PyMuPDF pillow` 자동 실행. **Homebrew 자체 설치는 *사용자 1회 단언* 의무 (anchor ② sudo 권한 부재 정합)**.
- **Task** (English):
  > Run health check for 10 environment assumptions:
  > 1. macOS Apple Silicon: `uname -m` must equal `arm64`. Else FAIL.
  > 2. Digital PDF corpus: Verified in Step 3.
  > 3. Claude Code Max subscription: Check `~/.claude/auth.json` token validity.
  > 4. Internet connectivity: `curl -sf -m 5 https://api.anthropic.com/` HTTP 2xx.
  > 5. English readability: User assertion in Step 2 (가-5 slot newly pinned per 5th-reflection D0-2).
  > 6. Single-user assertion: User V-10 assertion in Step 2.
  > 7. Disk ≥ 50GB available: `df -k /` parsed output.
  > 8. **Python + PyMuPDF + pillow + Apple Vision**: `python3 -c "import fitz, PIL.Image; from Foundation import NSURL; print('ok')"` — exit 0. Else trigger auto-install: `pip3 install PyMuPDF pillow pyobjc`.
  > 9. **Skim.app**: `mdfind 'kMDItemCFBundleIdentifier == "net.sourceforge.skim-app.skim"' | head -1` non-empty. Else trigger auto-install: `brew install --cask skim` (Homebrew 부재 시 사용자 1회 단언 후 Homebrew 설치).
  > 10. **GPG**: `which gpg && gpg --version | head -1`. Else trigger auto-install: `brew install gnupg`.
  > For each FAIL after auto-install attempt, generate non-technical user message (anchor ④ — no code in error message). Write summary to `outputs/step-04-health-check.md` + per-assumption status + install action log.
- **Output**: `outputs/step-04-health-check.md` (7 가정 PASS·FAIL + 비기술 안내 + 디스크 사용 추정).
- **Translation**: `@translator` → `outputs/step-04-health-check.ko.md`.
- **Post-processing**: SOT `state.yaml.environment_check` 갱신.
- **실패 시 복구**:
  - 가-1 FAIL (Windows/Linux) → 빌드 *영구 차단* + 사용자 비기술 안내 ("이 시스템은 macOS Apple Silicon 전용입니다").
  - 가-3 FAIL (Max 구독 미활성) → "Claude Code Max 구독 활성화 후 자연어로 재시도" + Phase 0 진입 차단.
  - 가-4 FAIL (네트워크) → 일시 차단 + 30초 후 자동 재점검.
  - 가-5 FAIL (영어 가독 부정) → V-3 질문 이해 박스 한국어 보강 모드 진입 (FR-10 정합) — 빌드는 진행.
  - 가-6 FAIL (1인 한정 부정) → 빌드 *영구 차단* + §11-⑦ OOS 안내.
  - 가-7 FAIL (디스크 부족) → R-10 정리 정책 발동 권고 또는 외부 storage 안내 (T3-D ESF).
  - **가-8 FAIL (Python 환경)** → 자동 `pip3 install` 1회 → 재점검 → 여전히 FAIL 시 사용자 비기술 안내 ("Python 3.10 이상이 필요합니다 — 시스템 환경설정에서 확인 후 자연어로 재시도").
  - **가-9 FAIL (Skim 미설치)** → Homebrew 부재 시 사용자에게 "[Homebrew 자동 설치]" 1회 단언 받음 → `brew install --cask skim` → 재점검 → 여전히 FAIL 시 V-7 deep-link 매개 = *frozen-copy 단독 모드*로 격하 + 사용자 비기술 안내 ("'하이퍼링크' 신성성 약화 — Skim 직접 설치 후 자연어로 재시도 권고").
  - **가-10 FAIL (GPG 미설치)** → `brew install gnupg` 자동 시도 → 재점검 → 여전히 FAIL 시 Step 18 인스펙터 시연 *서명 부재 모드*로 격하 (Phase 1+ 활성 시점에만 영향 — Phase 0 빌드는 진행).

#### 4.K-11 환경 변동 시나리오별 deep-link 생존 매트릭스 (6차 성찰 P0-3 박제 — V-1 longitudinal 6개월~7년 직접 정합)

> **목적**: ★ 제1 목적 ① "정확한 인용 (원문 페이지 캡쳐 + 하이퍼링크 포함)"의 longitudinal 지속성 보장. Skim macOS 단독 의존 → 1·5·7년 환경 변동 시나리오별 fallback 메커니즘 사전 박제. 본 매트릭스는 *시스템 능동 추정*이며 사용자 부정 시 변경.

| 변동 시나리오 | 시점 추정 | V-7 deep-link 생존 가설 | Fallback 자동 발동 정책 | 사용자 비기술 안내 |
|---|---|---|---|---|
| **V-K11-2** macOS 메이저 업그레이드 (예: Tahoe → 후속) | 1~2년 | Skim 호환성 불확실 (sourceforge 프로젝트 유지보수 의존) | SessionStart 시 `skim:///test.pdf#page=1` URL handler 응답 검증 → 실패 시 *frozen-only 격하 모드* 자동 진입 + V-7 단언값에서 (i) 동결본만 활성 | "macOS 업그레이드 후 Skim deep-link 실패 — '하이퍼링크' 매개를 동결본 페이지 캡쳐로 자동 격하했습니다. Skim 재설치 또는 대안 PDF 뷰어 단언 시 재활성화 가능." |
| **V-K11-4** 머신 이전 (구형 머신 → 신형 머신) | 1~7년 (사용자 결정) | `BUILD_HOME = ~/QAConsulting/` 디렉터리 통째 이전 시 PDF 파일 시스템 경로 변경 → `skim://` URL 절대 경로 깨짐 | 이전 후 첫 SessionStart 시 `parent_genome.user_id` 일치 + `realpath ~/QAConsulting/.claude/corpus/*.pdf` 재계산 → audit log 내 *모든* 기존 deep-link `skim://` 절대 경로 일괄 재맵 (대소문자·공백 보존) + 재맵 이벤트 audit 기록 | "머신 이전 감지 — 본 시스템의 모든 인용 하이퍼링크를 신규 경로로 자동 갱신했습니다. 첫 답변 시 deep-link 정상 작동 확인 권장." |
| **V-K11-5** Skim 프로젝트 종료 (sourceforge unmaint) | 5~7년 | URL handler 미동작 | `skim://` URL 응답 30초 타임아웃 → V-7 매개 영구 *frozen-only 격하* + 사용자 비기술 안내 + 대안 PDF 뷰어 후보 제시(`Preview.app` open URL 미지원이므로 대안 부재 → 동결본 단독 의존) | "'하이퍼링크' 매개가 영구 약화되었습니다 — 동결본 페이지 캡쳐를 직접 클릭하여 원문 확인 권장. ★ 4 키워드 단언값 V-7에서 (ii) 페이지 캡쳐 단독 모드로 변경할지 재단언 권고." |
| **V-K11-6** 사용자 OS 변경 (macOS → Linux/Windows) | 미정 | 가-1 위반 (NFR-9) | 빌드 *영구 차단* + §11-⑦ OOS 안내 (anchor 6 V-10 macOS Apple Silicon 1인 한정 정합) | "이 시스템은 macOS Apple Silicon 전용입니다 — 머신 변경 시 별도 설치 필요." |

> **6차 P2-3 박제 — 6→4 시나리오 축소**: V-K11-1(macOS minor 무동작) 제거 — 가-1 SessionStart 재점검과 정합 시 자동 무동작. V-K11-3(Apple Silicon 세대 변경) 제거 — 가-1 `uname -m == arm64` 동일 검증과 중복.
>
> **자동 발동 메커니즘 (6차 P0-1 박제)**: V-K11-2·4·5는 모두 Q-1-β dispatcher의 `--event=session_start` 분기에서 1회 자동 실행 — *실제 분기 함수 spec은 Step 11 자식 빌드 단계에 박제* (`q1_dispatcher.py` 내부 5개 검사 항목: macOS major detection / Skim URL handler probe / `realpath` 재계산 / Skim 설치 검증 / `uname -m` 재검증). V-K11-6은 Step 4 가-1 점검 시점에 즉시 차단. 운영 중 검출 시 Step 17 Failover Matrix 5-시나리오로 분기.
>
> **검증 의무**: `validate_workflow.py W-K11` 신규 항목 — V-K11-2·4·5·6 4 시나리오별 fallback 정의 존재 + Step 11 task #13 자동 발동 hook 결선 PASS (Step 5 SOT 부트스트랩 시 필수 통과). V-K11-1·3은 6차 P2-3에서 제거됨 (가-1과 중복).
>
> **★ 제1 목적 연결**: V-1 부사구 "6개월~7년" 본질 + V-7 매개 항구성 직접. 환경 변동 시 사용자가 자동으로 fallback 안내를 수령 → 답변 인용 도달 불능 차단.

---

### Step 5. SOT 부트스트랩 (`state.yaml` + `assertions.jsonl`)

- **★ 제1 목적 연결**: 절대 기준 2 + §1.3.3-(i) 별도 영역 audit + Q-1-β 통합 dispatcher 단일 쓰기 정합 (V10-Audit·P1-Patch 통합 흡수).
- **Pre-processing**: `parent_genome` 메타데이터 + Step 1·2·3·4 산출물 통합.
- **Agent**: `@orchestrator` (단일 쓰기 — 절대 기준 2)
- **Verification**:
  - [ ] **구조적 완전성**: `state.yaml` 모든 필수 필드 박제 (workflow / phase / current_step / outputs / autopilot / pacs / parent_genome / assertions_pointer / disk_usage / environment_check / **assertions_snapshot — 6차 P1-1 신규**).
  - [ ] **데이터 정합성**: `assertions.jsonl` Step 2 사용자 단언 5-tuple × 5+ entries hash chain PASS — 첫 record의 prev_hash = `genesis`.
  - [ ] **assertions_snapshot 동기화 의무 (6차 P1-1 박제 — OPS-2 SOT ↔ assertions 동기화 결손 해소)**: `state.yaml.assertions_snapshot` 필드 = assertions.jsonl 마지막 레코드 시점 사용자 단언값 cache. Step 14 L1 게이트가 `user_v5_threshold` 변수를 *이 cache에서 직접 읽기*. assertions.jsonl 갱신 시 (Step 2 빨간 칸 외 영역 변경 슬롯) → orchestrator가 즉시 snapshot 재기입 의무.
    ```yaml
    assertions_snapshot:
      v5_threshold: 1.00     # float (1.0=100%, 0.85=85%) — Step 2 V-5 단언 정규화 결과
      v6_dpi: 200            # int
      v7_media: ["frozen-copy", "page-capture"]   # list — V-7 단언
      v8_answer_types: {R&D: [interp], Pilot: [direction], GMP: [interp], RA-CMC: [interp, direction]}
      v10_single_user: true  # bool — V-10
      snapshot_ts_iso8601: "<assertions.jsonl 마지막 record의 ts>"
      assertions_last_hash: "<sha-256 of last assertions.jsonl record>"   # 정합 검증
    ```
  - [ ] **파이프라인 연결**: SOT pointer가 Step 6 T6 회의 입력과 호환 — `state.yaml.outputs.step-1`·`step-2`·`step-3`·`step-4` 파일 경로 모두 존재.
  - [ ] **교차 단계 추적성**: `state.yaml.parent_genome.version = 2026-04-30` + `inheritance = full-genome` 기록.
  - [ ] **Atomic write 정합 (6차 P1-2 박제 — OPS-3 동시성 결손 해소)**: state.yaml + assertions.jsonl + audit.jsonl + longitudinal/index.yaml 모두 *atomic write 패턴* 의무 — `<file>.tmp` → `mv <file>.tmp <file>` (POSIX same-filesystem rename atomic). Append-only jsonl은 `fcntl.flock(LOCK_EX)` advisory lock 5초 timeout. YAML index는 advisory `<file>.lock` 파일 + 10초 timeout. Stop hook과 UserPromptSubmit hook 동시 쓰기 시 lock contention 발생 시 fail-fast + audit "lock-contention" 이벤트.
- **Task** (English):
  > Bootstrap SOT files:
  > 1. Create `.claude/state.yaml` with full schema (workflow, phase=research, current_step=5, outputs, autopilot=enabled, pacs=enabled, parent_genome, assertions_pointer=`./assertions.jsonl`).
  > 2. Create `.claude/assertions.jsonl` (empty file — append-only mode).
  > 3. **Migrate temporary queue to canonical jsonl** (5th-reflection D1-1): read `.claude/pending-assertions.tmp.jsonl` line-by-line → for each entry, compute `prev_hash` (genesis for first record, then SHA-256 of previous canonical record) + `this_hash = SHA-256(prev_hash + entry_json)` → append to `.claude/assertions.jsonl` as canonical record `{user_id, ts_ISO8601_UTC, V_id, value, source_verbatim, prev_hash, this_hash}` (T4-C ii-1·2 + N4-27 21 CFR Part 11 §11.10(e) hash chain). After successful migration + verification, **delete `.claude/pending-assertions.tmp.jsonl`**.
  > 4. Set `chflags uchg` on assertions.jsonl is NOT applied (iii-1 BLOCKED — root permission requirement violates anchor ④). Apply application-level immutability (iii-2): writes only via `@orchestrator`, every modification = new record.
  > 5. Run `validate_workflow.py W4·W5·W6·W7·W8` (DNA inheritance verification).
- **Output**:
  - `.claude/state.yaml` (SOT bootstrap)
  - `.claude/assertions.jsonl` (★ 단언 별도 영역 — Step 2 단언 5+ entries)
  - `outputs/step-05-sot-bootstrap-report.md`
- **Translation**: `@translator` → `outputs/step-05-sot-bootstrap-report.ko.md`.
- **Post-processing**: `validate_workflow.py W1~W8` 전체 통과 검증 → FAIL 시 Step 5 재실행.
- **실패 시 복구**:
  - SOT 파일 충돌 (이전 빌드 잔존) → archive (`./.claude/state.yaml.bak.<ts>`) + 신규 부트스트랩 + 사용자 알림.
  - hash chain 검증 FAIL → 모든 assertion record 재기록 + audit log "rebuild" 표시.
  - W1~W8 1건 이상 FAIL → 자기 진단 보고 + 자동 재시도 1회 + 여전히 FAIL 시 사용자 비기술 안내.

---

### Phase 1 Exit Gate (human) — Phase 1 Research 완료 검토 [Step 번호 외]

> **5차 성찰 D0-1 박제**: 본 게이트는 *Step 번호 외*에 위치 (Step 5 종료와 Step 6 진입 사이). 이전 1차 설계도의 "Step 6 (human)"가 Phase 2 Step 6 R-T6와 번호 충돌했던 결손을 해소. `state.yaml.current_step = 5` 완료 후 `state.yaml.phase_transition = pending` 박제 → 게이트 통과 시 `current_step = 6` 진입.

- **Action**: 사용자가 Step 1~5 산출물 통합 보고서 검토 → "Phase 2 Planning 진입" 자연어 1회 또는 `/proceed-planning` 슬래시.
- **Command**: `/proceed-planning` (또는 자연어 alias "planning 단계로").
- **Autopilot Default**: enabled — 5초 무응답 시 자동 진입 (Phase 1 Research 산출물에 ★ 4 키워드 단언 + 환경 가-1~10 PASS + SOT bootstrap 모두 포함된 경우만).
- **검증 대상**:
  - Estimation Receipt 시스템 추정값 정합성
  - 사용자 단언 audit log 정합성 (★ 단언 5-tuple)
  - 4영역 시드 코퍼스 11건 다운로드 보고
  - 환경 가-1~10 가정 PASS 보고 (가-8/9/10 신규 포함)
  - SOT 부트스트랩 보고
- **사용자 행동 카운트**: 자연어 ≤1회 (autopilot enabled 5초 무응답 자동 진입 시 0회 — NFR-7 산술 *최소·최대* 범위 정합).

---

# Phase 2 — Planning (T6 → Order → Convergence → Adversarial-5 → Workflow-Entry)

> **목적**: 5 후속 라운드(R-T6 → R-Order → R-Convergence → R-Adversarial-5 → R-Workflow-Entry) 자동 진행 → workflow.md 본문 작성 *진입 게이트* G8-1·2·3 PASS → 자식 시스템 빌드 진입 준비.
>
> **autopilot 정합**: 본 Phase 2 모든 단계는 *autopilot enabled 자동 진행* — 단, **사용자 직접 단언 영역**(★ 4 키워드 + 도메인 + V-10)은 자동 승인 제외.

---

### Step 6. R-T6 라운드 — 도메인 분배 본격 회의 (D-1-(b) 4영역 분리 매트릭스)

- **★ 제1 목적 연결**: 사용자 목적 1 verbatim "4영역 모두" 직접 + V-1·V-8 4영역 공통 본질 + C-1·C-4 ★ 확정 훼손 닫음.

#### 6.0 D-1~5 도메인 본질 + 4영역 × 18 시나리오 매트릭스 (6차 P0-7 박제 — workflow-idea §3.9 직접 인용)

> **목적**: workflow-idea §3.9 (1455~1505줄) D-1~D-5 도메인 본질 후보 + PRD §3.1~§3.4 18 시나리오를 본문에 명시 박제. Step 6 T6 라운드의 *실제 결정 입력*.

| ID | 도메인 본질 차원 | Phase 0 채택 |
|---|---|---|
| **D-1** | 영역 분리 정책: (a) 통합 매트릭스 1장 vs **(b) 4영역 분리 매트릭스 4장** | **(b) 채택** — 사용자 권장 ID-3 |
| **D-2** | 시드 코퍼스 수: 11건 (R&D 3 + Pilot 3 + GMP 2 + RA-CMC 3) | 채택 — Step 3 §3.0 박제 |
| **D-3** | 답변 type 우선순위 매트릭스: 4영역 × 3 type | R&D=interp / Pilot=direction / GMP=interp / RA-CMC=interp+direction (default — 사용자 부정 시 변경) |
| **D-4** | 권위 위계: ICH > FDA > EMA > 사용자 SOP | 채택 (default) |
| **D-5** | 도메인 의미 분기 layer (DKS 활성): Step 6 = 2차 layer (시나리오 분기) / Step 14 = 3차 layer (`@fact-checker` Phase 1+) | 채택 |

**4영역 × 18 시나리오 (PRD §3.1~§3.4 직접 인용)**:

| 영역 | 시나리오 ID | 시나리오 요약 | 답변 type | 시드 코퍼스 매핑 |
|---|---|---|---|---|
| **R&D** (5) | R&D-1 | 비교성 평가 (배치/공정 변경) | interp | ICH Q5E |
| | R&D-2 | 바이러스 안전성 시험 설계 | interp | ICH Q5A |
| | R&D-3 | 생물의약품 규격 설정 | interp | ICH Q6B |
| | R&D-4 | 원료 변경 영향 평가 | interp+direction | Q5E + Q6B |
| | R&D-5 | 안정성 시험 설계 | direction | Q5A + Q6B |
| **Pilot** (4) | Pilot-1 | scale-up 설계 | direction | ICH Q8 |
| | Pilot-2 | 위험 분석 (FMEA/FTA) | direction | ICH Q9 |
| | Pilot-3 | 품질 관리 체계 (PQS) | direction | ICH Q10 |
| | Pilot-4 | 공정 변경 관리 | interp+direction | Q8 + Q10 |
| **GMP** (5) | GMP-1 | 미국 제조 GMP 적합성 | interp | 21 CFR Part 211 |
| | GMP-2 | EU 멸균 의약품 GMP | interp | EU GMP Annex 1 |
| | GMP-3 | 제조기록 (BPR) 작성 | interp | 21 CFR 211 |
| | GMP-4 | 일탈·CAPA 처리 | interp+direction | 21 CFR 211 + Annex 1 |
| | GMP-5 | 클린룸 등급 관리 | interp | EU Annex 1 |
| **RA-CMC** (4) | RA-1 | CTD M3 작성 (3.2.S/P) | interp | ICH M4Q |
| | RA-2 | EMA 공정 검증 심사 대응 | interp | EMA PV Guideline |
| | RA-3 | FDA 공정 검증 (3-batch validation) | interp+direction | FDA PV Guidance |
| | RA-4 | 변경 관리 (post-approval) | interp+direction | M4Q + EMA PV |

> **★ 제1 목적 연결**: 사용자 목적 1 verbatim "4영역 모두" = 18 시나리오 모두 시드 코퍼스 매핑 PASS 의무. 매핑 누락 시 abstain 처리(Step 13 unsupported 마킹) — 6개월 후 사용자가 "왜 이 영역은 답변 못 하는가" 추적 가능.

- **Pre-processing**: Step 1 영수증 + Step 3 코퍼스 인덱스 + workflow-idea §3.9 D-1~5 후보 매트릭스 적재.
- **Agent**: `@domain-architect` sub-agent (model: opus, tools: `Read`, `Write`)
- **Verification**:
  - [ ] **구조적 완전성**: 4영역 × FR-N 매핑 매트릭스 — PRD §3.1 R&D-1~5 (5건) + §3.2 Pilot-1~4 (4건) + §3.3 GMP-1~5 (5건) + §3.4 RA-1~4 (4건) = **18 시나리오** 모두 매핑.
  - [ ] **기능적 목표**: D-1-(b) 4영역 *분리* 매트릭스 채택 — 각 영역별 별도 매트릭스 1장씩 (총 4장) — 사용자 권장안 ID-3 직접 적용.
  - [ ] **데이터 정합성**: D-3 답변 type 우선순위 = (R&D=규제 해석 / Pilot=방향성 / GMP=규제 해석 / RA CMC=규제 해석+방향성 동급) 사용자 권장안 박제 + Step 2 사용자 부정 시 변경.
  - [ ] **교차 단계 추적성**: 18 시나리오 각각이 [trace:step-3 corpus-id] 마커로 시드 코퍼스에 매핑.
- **Task** (English):
  > Generate 4-area separated FR mapping matrices (D-1-(b) per user recommendation):
  > 1. R&D area matrix: 5 scenarios × FR-1~15 (which FR each scenario invokes, citing seed corpus from Step 3).
  > 2. Pilot area matrix: 4 scenarios × FR-1~15.
  > 3. GMP area matrix: 5 scenarios × FR-1~15.
  > 4. RA CMC area matrix: 4 scenarios × FR-1~15.
  > 5. Answer type priority per area (D-3): R&D=interp / Pilot=direction / GMP=interp / RA CMC=interp+direction (default — overridable by user).
  > 6. Authority hierarchy (D-4): ICH > FDA > EMA > user SOP (default).
  > Output to `outputs/step-06-t6-domain-matrices.md`.
- **Output**: `outputs/step-06-t6-domain-matrices.md` (4영역 분리 매트릭스 4장 + 답변 type 우선순위 + 권위 위계).
- **Translation**: `@translator` → `outputs/step-06-t6-domain-matrices.ko.md`.
- **Post-processing**: SOT `state.yaml.outputs.step-6` 갱신 + N-Patch-Priority-1·4 닫음 표시.
- **Review**: `@reviewer` (4영역 시나리오 18건 누락 0건 검증 + V-N cross-ref 정합 PASS).
- **실패 시 복구**:
  - 시나리오 누락 발견 → 자동 재추출 + PRD §3 직접 인용 검증.
  - 답변 type 우선순위에 사용자 부정 → §1.3.2 능동 추정 박제 모드 진입 + 사용자 단언으로 변경.

---

#### 6.5 Order-1~5 의존 순서 그래프 (6차 P0-10 박제 — workflow-idea §5.5 직접 인용)

> **목적**: Step 7 R-Order 라운드 진입 직전, U-1~5 5 미결정의 의존 순서를 명시 박제. *결정 프로세스* 부재 결손 해소.

```
Order-1 (U-2 BM8 진입 메커니즘)
   ↓ 결정 → Step 1 영수증 형식 박제
Order-2 (U-1 ★ 단언 슬롯 위치)  ←── §2.5 4옵션 비교 결과 = U-1-α 영수증 빨간 칸
   ↓ 결정 → Step 2 빨간 칸 위치 박제
Order-3 (U-4 3-way agreement Phase 0 진입 여부)
   ↓ 결정 (Phase 1+ deferred — anchor ⑤ 정합)
Order-4 (U-3 sub-agent 수)
   ↓ 결정 (leaf only 4 — G-4 ≤5)
Order-5 (U-5 부록 임계 = 본문 1.5배)
   ↓ 결정 → G-3 정합
```

**의존 결정 체크리스트 (Step 7 진입 차단 조건)**:
- [ ] Order-1 결정 PASS → BM8-α 채택 + Step 1 영수증 형식 박제 PASS
- [ ] Order-2 결정 PASS → §2.5 4옵션 비교 결과 = U-1-α (영수증 빨간 칸) PASS
- [ ] Order-3 결정 PASS → Phase 0 = Claude-only / Phase 1+ R-Phase1-A 트리거 박제 PASS
- [ ] Order-4 결정 PASS → leaf only 4 sub-agent + G-4 산술 검증 PASS
- [ ] Order-5 결정 PASS → 부록 ≤ 본문 1.5배 + G-3 산술 검증 PASS

> **자동 진행 정책 (autopilot enabled)**: Order-1·4·5는 시스템 추정값 채택 (사용자 부정 5초 대기 후 자동 진행). Order-2·3은 §2.5 / R-Phase1-A 트리거에서 사용자 단언 의무. 1건이라도 FAIL → Step 7 R-Order 라운드 진입 차단 + 사용자 비기술 안내.
>
> **★ 제1 목적 연결**: 의존 순서 박제 = 6개월 후 새 유지보수자가 "왜 U-2가 U-1보다 먼저 결정되는가" 추적 가능. 무 순서 시 결정 충돌 → ★ 신성성 약화 경로.

---

### Step 7. R-Order 라운드 — U-1~5 결정 + 권장안 통합 채택

- **★ 제1 목적 연결**: §1.3.3 audit 닫음 + NFR-2 결정적 산식 격리 + V-5~V-8 단언 위치 + V-9 즉답성 + 사용자 권장안 ID-1·2·15·16·17 직접 적용.

#### 7.0 J-1~4 합의 판정자 격리 4옵션 비교 (6차 P0-8 박제 — workflow-idea §3.11 직접 인용)

> **목적**: NFR-2 환각 봉쇄 메커니즘 = 합의 판정자(judge) 격리 옵션. workflow-idea §3.11 (1476~1505줄) J-1~4 후보를 본문에 명시 박제 후 Phase 0 채택 = J-1.

| 옵션 | 판정자 | NFR-2 합의 산식 | Phase 0 적용 | 환각 봉쇄 강도 | 본문 채택 |
|---|---|---|---|---|---|
| **J-1** | 결정적 산식 (코드) — Levenshtein + enum 비교 | 산식 PASS = 합의 PASS | Claude-only 단일 모델에서도 산식만 검증 가능 | ★ 강 (산식 명시) | **✅ 채택** |
| J-2 | 별도 reviewer-agreement sub-agent (parent reviewer.md DNA 차용) | sub-agent 의견 + 산식 | Phase 0 G-4 ≤5 위반 위험 (sub-agent 추가) | ★★ 중 | ❌ (Phase 1+ R-Phase1-B로 deferred) |
| J-3 | 격리 외부 LLM (Codex 또는 Gemini 단독 호출) | 외부 LLM 의견 | Phase 0 anchor ⑤ Claude-only 정합 위반 | ★★ 중 | ❌ |
| J-4 | 3-way 병렬 (Claude + Codex + Gemini) ≥2-of-3 | 다중 모델 합의 | Phase 0 = Codex/Gemini 환경 부재 시 진입 불가 | ★★★ 강 | ❌ (Phase 1+ R-Phase1-A로 deferred) |

> **채택 근거 (Phase 0 = J-1)**: anchor ⑤ Claude-only 정합 + G-4 ≤5 정합 + 결정적 산식만으로 V-5 verbatim 100% 검증 가능. Phase 1+ 진입 시 R-Phase1-A (3-way) + R-Phase1-B (J-2 reviewer-agreement) 자동 권고.
>
> **재귀 깊이 (J-2-d 계열 — workflow-idea §3.11.1)**: Phase 1+ R-Phase1-B 활성 시 reviewer-agreement sub-agent 재귀 호출 깊이 = **≤ 1** (단일 패스 한정 — 무한 재귀 회피 + NFR-3 5분 임계 정합). J-2-d-α(0)/β(1)/γ(3) 옵션 중 β 채택. 사용자 부정 시 Step 2 빨간 칸 외 영역 변경 슬롯.
>
> **★ 제1 목적 연결**: ① "정확한 인용" 신성성 = 합의 판정자 격리. Phase 0 J-1 단독으로도 V-5 verbatim 검증 가능 — 단일 모델 hallucination 위험은 *결정적 산식*이 차단(산식은 LLM 출력에 의존하지 않음).

- **Pre-processing**: workflow-idea §5.5 Order-1~5 의존 그래프 + 사용자 권장안 ID-1~17 + Step 6 4영역 매트릭스.
- **Agent**: `@orchestrator` (직접 처리 — Order 결정은 Orchestrator 책임)
- **Verification**:
  - [ ] **구조적 완전성**: U-1~U-5 5 미결정 모두 결정 — 5 채택 박제.
  - [ ] **기능적 목표**:
    - U-1 ★ 단언 슬롯 위치 = **S4-rec-α 영수증 빨간 칸** (사용자 권장 ID-1)
    - U-2 BM8 진입 = **BM8-α 영수증 + 자연어 alias** (사용자 권장 ID-2)
    - U-3 sub-agent 수 = **leaf only 4** (Phase 0 G-4 ≤5 정합)
    - U-4 3-way Phase 0 = **Phase 1+ 진입** (Phase 0 = Claude-only / anchor ⑤ 적용 부재)
    - U-5 부록 임계 = **본문 1.5배 이하** (G-3 정합)
  - [ ] **데이터 정합성**: S-3 다중 위치 vs 단일 위치 = **단일 위치 (영수증 빨간 칸)** 채택 — §1.3.3-(i) 별도 영역 정합 + ALCOA+ Original 무충돌.
  - [ ] **교차 단계 추적성**: J-1 결정적 산식 비교 (판정자 = 코드) 채택 / A-1-rec-α (사용자 권장 ID-15) / A-2-rec-α γ-3 Phase 0=Claude-only / Phase 1+ 차단 (사용자 권장 ID-16) / A-2-δ-α 병렬 + ≤30초 (사용자 권장 ID-17) 모두 박제.
- **Task** (English):
  > Apply user-approved recommendations 47 to U-1~U-5 closures:
  > - U-1 = S4-rec-α (red-bordered cell in Estimation Receipt — Step 1 already implemented).
  > - U-2 = BM8-α (natural language alias — Step 1 already implemented).
  > - U-3 = leaf only 4 sub-agents in Phase 0 (G-4 ≤5 conformance).
  > - U-4 = 3-way agreement deferred to Phase 1+ (Phase 0 = Claude-only, anchor ⑤ no-op).
  > - U-5 = appendix ≤ 1.5x body (G-3 conformance).
  > Apply S-3-α / J-1 / A-1-rec-α / A-2-rec-α γ-3 / A-2-δ-α / M-Patch-1 (AC-10.4 freq) / M-Patch-2-c (red cell change slot) / Z-1-α (sequential Order forced) per recommendations 18, 19, etc.
  > Output decision rationale + cross-ref to `outputs/step-07-order-decisions.md`.
- **Output**: `outputs/step-07-order-decisions.md` (U-1~5 + 권장안 통합 채택 결정 + 근거 + 배제 대안 사유).
- **Translation**: `@translator` → `outputs/step-07-order-decisions.ko.md`.
- **Post-processing**: SOT `state.yaml.decisions.order_round` 갱신.
- **Review**: `@reviewer` (47 권장안 누락 0건 + 의존 순서 정합 검증).
- **실패 시 복구**:
  - 사용자 권장안 충돌 발견 → 사용자에게 비기술 trade-off 제시 + 자연어 1회 결정.
  - Order 의존 그래프 위반 (예: U-2 미결정 상태에서 U-3 결정) → 자동 재정렬 + 보고.

---

### Step 8. R-Convergence 라운드 — Phase 0 단일 대표 조합 17 영역 사용자 확인

- **★ 제1 목적 연결**: G-1 단순성 + ★ 5요소 80% 충족 가설 + 540+ 조합 폭증 해소 + V-3·V-5·V-7·V-9 직접.

#### 8.0 Z-1~3 조합 폭증 해소 + 17 영역 명시 + 540 산식 (6차 P0-11 박제 — workflow-idea §3.16 직접 인용)

> **목적**: 540+ 조합 폭증 산식 + Phase 0 단일 대표 조합 17 영역 명시 박제. workflow-idea §3.16 (1523~1535줄) Z-1~3 옵션 중 채택.

**540+ 조합 산식**:
- 4 sub-agent × 4 hook × 3 slash × 3 영역 분리 × 7 V-N 임계 × 7 NFR × M-Patch 변형 ≈ **540+ 조합 (이론적 상한)**.
- Phase 0 단순성 가설 G-1: *1개 조합으로 수렴* → 539 조합 가지치기.

**Z-1~3 폭증 해소 옵션**:

| 옵션 | 폭증 해소 메커니즘 | NFR-7 ≤10회 산술 | 본문 채택 |
|---|---|---|---|
| **Z-1-α** | Phase 0 = 단일 대표 조합 17 영역 사용자 확인 (1회) → 1 조합 고정 | 사용자 확인 1회만 추가 | **✅ 채택** |
| Z-2 | Phase 0 = 사용자에게 17 × 3-5 후보 = 51~85회 단언 의무 | NFR-7 위반 (≥10회) | ❌ |
| Z-3 | Phase 0 = 시스템 자동 17 채택 (사용자 확인 0) | anchor ③b 위반 (★ 임계 추정 박제) | ❌ |

**Phase 0 단일 대표 조합 17 영역 명시 (workflow-idea §3.16.3.1)**:

| # | 영역 | 채택 후보 | 근거 |
|---|---|---|---|
| 1 | Sub-agent: Q-Comprehension (T2-A) | active | V-3 직접 |
| 2 | Sub-agent: Citation-Gate (T4-A) | active | V-5·V-6·V-7 직접 |
| 3 | Sub-agent: Multi-Verifier (T4-B) | active | L0/L1/L1.5/L2 |
| 4 | Sub-agent: Recipient-Formatter (T2-B) | active | V-2 (Phase 0 = 2 수신자) |
| 5 | Hook: block_destructive_commands | active | anchor ② 강제 |
| 6 | Hook: security_sensitive_file_guard | active | 12 패턴 |
| 7 | Hook: q1_dispatcher (Q-1-β 통합) | active | G-5 ≤3 |
| 8 | Slash: /build-prd (BM8-α alias) | active | NFR-7 |
| 9 | Slash: /proceed-planning | active | Phase 1→2 |
| 10 | Slash: /inspector-demo | inactive (Phase 1+) | H-1 |
| 11 | MCP servers | 0 | G-7 |
| 12 | Verification: L0 Anti-Skip | active | Step 14 |
| 13 | Verification: L1 Verbatim Levenshtein | active | NFR-1 |
| 14 | Verification: L1.5 pACS F/C/L | active | min ≥ 0.7 (Phase 0) |
| 15 | Verification: L2 @reviewer | active | Phase 0 = single (Phase 1+ +@fact-checker) |
| 16 | Fallback: Failover Matrix 5-시나리오 | active | Step 17 |
| 17 | Audit: ALCOA+ 9속성 + hash chain | active | Step 15 |

> **G-1 단순성 가설 검증 = ★ 5요소 80% 충족**:
> - ★ 5요소 (V-1·V-5·V-6·V-7·V-8) 중 4 충족 시 80% PASS — V-1 longitudinal은 운영 후 측정 (Phase 0 = 4/5 = 80% PASS 가설).
>
> **★ 제1 목적 연결**: 17 영역 명시 박제 = 6개월 후 사용자가 "Phase 0 시스템에 무엇이 있는가" 즉답 가능. 무 명시 시 추적 불능.

- **Pre-processing**: workflow-idea §3.16.3.1 Phase 0 단일 대표 조합 17 영역 박제 + Step 7 Order 결정.
- **Agent**: `@orchestrator`
- **Verification**:
  - [ ] **구조적 완전성**: Phase 0 단일 대표 조합 17 영역 모두 채택 박제 (Q-1-β 통합 dispatcher / Q-2-β leaf only / Q-3-α 1-model 폴백 마킹 / Q-4-β checksum verify / Q-5-β background download + ... 17 영역).
  - [ ] **기능적 목표**: G-4 sub-agent ≤5 / G-5 hook ≤3 / G-6 slash ≤3 / G-7 MCP 0 산술 PASS — Phase 0 진입 6 후보 (T2-A, T4-A, T1-E, T1-B, T3-A, T3-B) 모두 ★-Core 정합.
  - [ ] **데이터 정합성**: NFR-7 ≤10회 산술 정합 (A-1-rec-α + Z-1-α + M-Patch-6-default-α + P4-Patch-rec ≤4) PASS.
  - [ ] **파이프라인 연결**: 17 영역 채택 결과가 Step 11 자식 빌드 spec 입력 형식과 호환 (sub-agent / hook / slash / SOT schema 명시).
- **Task** (English):
  > Pin Phase 0 single representative combination across 17 areas (workflow-idea §3.16.3.1):
  > 1. Generate combination spec listing each area + adopted candidate + rationale.
  > 2. Compute G-4·5·6·7 conformance check (sub-agents 4 ≤ 5 / hooks 3 ≤ 3 / slash 3 ≤ 3 / MCP 0).
  > 3. Compute NFR-7 arithmetic: Step 1 (1 build trigger) + Step 2 (≤5 receipt negations) + Step 9 review (1) + Step 12 first question (1) = 8 ≤ 10 PASS.
  > 4. Output to `outputs/step-08-phase0-combination.md`.
  > User confirmation required: present summary in red-bordered section. User negates any area → re-converge.
- **Output**: `outputs/step-08-phase0-combination.md` (17 영역 채택 + G-1·4·5·6·7 산술 + NFR-7 산술).
- **Translation**: `@translator` → `outputs/step-08-phase0-combination.ko.md`.
- **Post-processing**: SOT `state.yaml.decisions.phase0_combination` 갱신.
- **Review**: `@fact-checker` (17 영역 모두 workflow-idea·prd 직접 인용 PASS).
- **실패 시 복구**:
  - 사용자 1 영역 부정 → 해당 영역 후보 매트릭스 재제시 + 자연어 1회 재결정.
  - G-1·4·5·6·7 산술 위반 → 자동 영역 축소 + 사용자 보고.
  - NFR-7 ≤10 산술 위반 → A-1·M-Patch-6·P4-Patch 임계 재조정 권고.

---

### Step 9. R-Adversarial-5 라운드 — 5차+ 적대적 성찰

- **★ 제1 목적 연결**: anchor ⑧ 적대적 방어 우선 + B.1.4 N-Patch-Priority-6 닫음 + MN5-1~7 5차 누락 6차 적대적 성찰 진입.
- **Pre-processing**: workflow-idea §7.7·7.8 + 5차 사각 4건 + MN4-1~6 + MN5-1~7 통합.
- **Agent**: `@reviewer` (Pre-mortem + Independent pACS) + `@fact-checker` (claim-by-claim) **병렬 호출** (Agent Team 패턴 — `step-scoped`).
- **Team Tasks**:
  - `@reviewer` (model: opus): "Attack the Phase 0 single representative combination from Step 8 — find all hidden assumptions, untested edge cases, and PRD §10 R-1~R-8 risks not yet pinned. Output to `outputs/step-09-adversarial-reviewer.md`."
  - `@fact-checker` (model: opus): "Independent verification of all 47 user recommendations + claim-by-claim cross-ref against PRD/workflow-idea. Output to `outputs/step-09-adversarial-factcheck.md`."
- **Join**: 양 산출물 합류 후 Orchestrator가 `outputs/step-09-adversarial-merged.md` 생성.
- **Verification**:
  - [ ] **구조적 완전성**: PRD R-1~R-8 8 위험 모두 처리 — N-Patch-Priority-6 (4차 O-2) 닫음 보고.
  - [ ] **기능적 목표**: 4차 K-1~15 잔존 + 5차 MN5-1~7 + 사각-1·2·3·4 모두 점검 PASS·FAIL 박제.
  - [ ] **데이터 정합성**: 신규 결함 발견 시 SOT `state.yaml.adversarial_findings` 누적 + Step 7·8 재진입 트리거 자동 발동.
- **Output**:
  - `outputs/step-09-adversarial-reviewer.md`
  - `outputs/step-09-adversarial-factcheck.md`
  - `outputs/step-09-adversarial-merged.md`
- **Translation**: `@translator` → `outputs/step-09-adversarial-merged.ko.md`.
- **Post-processing**: SOT `state.yaml.adversarial_round` 갱신 + 6차 적대적 성찰 트리거 슬롯 박제.
- **SOT 쓰기 주의 (절대 기준 2)**: Team Lead = `@orchestrator` (Step 9 진행 호출자). 팀원 산출물은 별도 파일에만 — `state.yaml` 직접 수정 금지.
- **실패 시 복구**:
  - 신규 치명 결함 발견 → Phase 2 *재진입* (Step 6·7·8 재실행) + 사용자 비기술 안내.
  - reviewer/fact-checker 의견 충돌 → 양 측 근거 사용자에게 비기술 trade-off 제시 + 자연어 1회 결정.

---

### Step 10. (human) Workflow-Entry 게이트 통과 — G8-1·2·3 PASS 확인

- **★ 제1 목적 연결**: V-9 받기 진입 시점 박제 + 사용자 "이대로 구현하라" 단언 = anchor ④ 코드 0줄 + 사용자 목적 2 완벽 자동 빌드.
- **Action**: 사용자 검토 + "이대로 구현하라" 자연어 1회 또는 `/build-prd` 슬래시.
- **Command**: `/build-prd` (또는 자연어 alias "이대로 만들어줘" / "구현 진행").
- **Autopilot Default**: **disabled** — 본 단계는 *autopilot 자동 승인 제외* (V-9 받기 진입 *시점 박제*가 사용자 단언 본질). 5분 무응답 시 사용자에게 알림 (NFR-3 비방해 정합).
- **G8-1·2·3 게이트 정의 상세 (6차 P1-7 박제 — workflow-idea §8 직접 인용)**:

  **G8-1 (구조 정합) 5 항목**:
  - (a) ★ verbatim 한 글자 변경 0 (`validate_workflow.py W1` PASS)
  - (b) anchor ①~⑧ 모두 본문 명시 + 충돌 0 (W2 PASS)
  - (c) LOCAL-* 태그 누락 0 — 모든 도구·라이브러리·메커니즘 (W6 PASS)
  - (d) 1~5차 적대적 성찰 + 6차 적대적 성찰 26건(P0×11+P1×9+P2×6) 반영률 100% — 본 designation log 참조 (W7 PASS)
  - (e) 4차 K-1~5 본문 박제 + 6차 OM-1~9 잔여 누락 모두 본문 박제 (W8 PASS)

  **G8-2 (결정 정합) 3 항목**:
  - (a) Step 6 D-1~5 채택 + 4영역 × 18 시나리오 매핑 PASS (Step 6 §6.0 박제 검증)
  - (b) Step 6.5 Order-1~5 의존 결정 체크리스트 5건 모두 PASS (Step 7 진입 차단 조건)
  - (c) Step 7 U-1~5 채택 + J-1~4 비교 결과 J-1 + Step 8 §8.0 Z-1~3 → Z-1-α + 17 영역 사용자 확인 PASS

  **G8-3 (적대적 정합) 3 항목**:
  - (a) Step 9 R-Adversarial-5 라운드 PASS (5차+6차 통합 — neither 신규 치명 결함 발견)
  - (b) N-Patch-Priority-2·3 차단 보강 + 6차 OPS-1~6 운영 결손 6건 (Step 4·5·11·14·16·17.5 박제) PASS
  - (c) Step 2 ★ 4 키워드 빨간 칸 5 단언 모두 사용자 직접 단언 PASS (V-5·V-6·V-7·V-8·V-10) + V-10 1인 한정 강제 PASS

- **G8-1·2·3 PASS 자동 검증** (`validate_workflow.py W1~W8` + 4계층 게이트):
  - [ ] G8-1 5 항목 (a)~(e) 모두 PASS
  - [ ] G8-2 3 항목 (a)~(c) 모두 PASS
  - [ ] G8-3 3 항목 (a)~(c) 모두 PASS
  - [ ] **3 게이트 1건 이상 FAIL → Step 10 진입 차단** (Phase 0 잔류 — 해당 영역 재진입 의무)
- **실패 시 복구**:
  - G8-1·2·3 1 게이트 이상 FAIL → 해당 Step 재진입 + 사용자 비기술 안내.
  - 사용자 부정 ("아직 안 됐다" 등) → Step 6·7·8·9 중 부정 영역 재진입.

---

# Phase 3 — Implementation (자식 시스템 빌드 + 운영 + 답변 산출 9단계 시퀀스)

> **목적**: 자식 백신/바이오 QA AI 컨설팅 Agent 빌드 → 첫 ★ 답변 산출 → 운영 longitudinal 6개월~7년 동거 (V-1 정합).
>
> **autopilot 정합**: Step 11~17 자동 진행 (사용자 자연어 입력 0건). Step 18 인스펙터 시연 모드는 사용자 호출 시 진입.

> **운영 모드 UI 박제** (5차 성찰 D1-3):
>
> 자식 시스템 빌드 완료 후 (Step 11 종료 시점) **Claude Code 세션이 자식 디렉터리에서 idle 대기**하는 모드로 전환:
> - **첫 진입**: orchestrator가 빌드 직후 `cd ~/QAConsulting && claude` 명령 박제 → 사용자에게 비기술 안내 ("준비 완료 — 새 터미널에서 위 명령으로 진입 후 자연어로 질문하세요").
> - **6개월 후 재기동**: 사용자가 새 터미널 → `cd ~/QAConsulting && claude` → SessionStart hook이 RLM 캐시 + longitudinal index + assertions.jsonl 자동 복원 → idle 대기.
> - **운영 중**: UserPromptSubmit hook이 *항상* 활성 (자식 시스템 `q1_dispatcher.py --event=user_prompt` 분기) — 사용자 자연어 질문 입력 시 즉시 Step 13 9단계 시퀀스 트리거.
> - **세션 종료**: 사용자가 `/clear` 또는 세션 닫기 시 SessionEnd hook이 SOT + audit log + longitudinal index 모두 동결본 저장.
>
> **부모 시스템 분리**: Phase 3 진입 후 부모 시스템(`/Users/alani/Desktop/ai_main/AgenticWorkflow-main/`)과 *물리 분리* — 자식 시스템은 자신의 `~/QAConsulting/` 내부만 cwd로 사용. 부모 시스템 갱신은 자식에 영향 0 (D0-3 frozen-copy 정합).

---

### Step 11. 자식 시스템 빌드 (sub-agent + hook + slash + SOT schema)

- **★ 제1 목적 연결**: FR-9 자동 구현 *완-1~4* 4 차원 + AC-9.1·9.2 + V-10 1인 한정 + anchor ④ 코드 0줄.

#### 11.0 빌드 위치 박제 (5차 성찰 D0-3 — 부모 게놈 drift 방지)

> **`BUILD_HOME = ~/QAConsulting/`** (절대 경로: `/Users/<username>/QAConsulting/`)
>
> 부모 시스템(`/Users/alani/Desktop/ai_main/AgenticWorkflow-main/`)과 *물리 분리*. 사용자 부정 시 사용자 단언으로 변경 (Step 2 영수증 빨간 칸 외 영역).
>
> **부모 hook 차용 정책**: *복사 + 버전 pinning* — 심볼릭 링크 금지 (부모 디렉터리 이동 시 자식 깨짐 방지). 복사 시점에 `parent_genome.version = 2026-04-30` SOT 기록 → 부모 갱신 시 자식 영향 0 (사용자 단언 후 명시적 sync 의무).
>
> **빌드 진입 자동 명령** (Claude Code orchestrator 자동 실행):
> ```bash
> mkdir -p ~/QAConsulting/.claude/{agents,hooks/scripts,commands,corpus,longitudinal}
> mkdir -p ~/QAConsulting/{outputs,outputs/answers,outputs/inspector,autopilot-logs}
> cp /Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/agents/{reviewer,fact-checker,translator}.md ~/QAConsulting/.claude/agents/
> cp /Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/hooks/scripts/{output_secret_filter,block_destructive_commands,security_sensitive_file_guard,update_work_log,generate_context_summary,_context_lib}.py ~/QAConsulting/.claude/hooks/scripts/
> cp /Users/alani/Desktop/ai_main/AgenticWorkflow-main/translations/glossary.yaml ~/QAConsulting/translations/glossary.yaml
> ```
>
> **부모 디렉터리 변경 가능성 대응**: orchestrator는 SOT의 `parent_genome.source_path` 필드 박제 + 빌드 시점 `realpath` 결정 → 6개월 후 부모 이동 시에도 자식은 *복사된 본인의 사본*에 의존 (drift 격리).

- **Pre-processing**: Step 8 단일 대표 조합 spec + Step 7 Order 결정 + Step 6 4영역 매트릭스 + 11.0 BUILD_HOME 박제.
- **Agent**: `@orchestrator` (CCP 3단계 적용 — Step 1 의도·Step 2 영향 범위·Step 3 변경 설계).
- **Verification**:
  - [ ] **구조적 완전성**: `.claude/agents/` × 4 (Q-Comprehension / Citation-Gate / Multi-Verifier / Recipient — leaf only) + `@reviewer` `@fact-checker` `@translator` 기존 3 = 7 중 Phase 0 활성 4 (G-4 ≤5 정합).
  - [ ] **기능적 목표**: `.claude/hooks/scripts/*.py` 통합 dispatcher (Q-1-β) + `validate_*.py` 결정적 검증 + `output_secret_filter.py` + `block_destructive_commands.py` + `security_sensitive_file_guard.py` 모두 부모 시스템에서 *직접 차용* (자식 시스템 = 부모 게놈 직접 발현).
  - [ ] **데이터 정합성**: `.claude/commands/build-prd.md` (BM8-α 슬래시 alias) + `.claude/commands/proceed-planning.md` + `.claude/commands/inspector-demo.md` (FR-12 — Phase 1+ 활성) 3개 (G-6 ≤3 정합).
  - [ ] **파이프라인 연결**: SOT schema = workflow / phase / current_step / outputs / autopilot / pacs / parent_genome / assertions_pointer / corpus_index_pointer / disk_usage / environment_check / decisions / longitudinal_index — Step 12 첫 답변 진입 시 모두 read-only.
- **Task** (English):
  > Build the child QA Consulting Agent system at **BUILD_HOME = `~/QAConsulting/`** (5th-reflection D0-3 pinned location):
  > 0. **Verify `parent_path = $(realpath /Users/alani/Desktop/ai_main/AgenticWorkflow-main)` exists** + execute 11.0 `mkdir + cp` block above. Pin `parent_genome.source_path = parent_path` and `parent_genome.copy_ts_iso8601 = $(date -u +%FT%TZ)` to SOT.
  > 1. Create `${BUILD_HOME}/.claude/agents/q-comprehension.md` (T2-A — V-3 question understanding sub-agent, model: opus, memory: project, tools: Read/Grep/Glob).
  > 2. Create `${BUILD_HOME}/.claude/agents/citation-gate.md` (T4-A — V-5 verbatim 100% deterministic gate, model: sonnet, tools: Read/Bash for PyMuPDF).
  > 3. Create `${BUILD_HOME}/.claude/agents/multi-verifier.md` (T4-B — L0/L1/L1.5/L2 4-layer dispatcher, model: opus, tools: Read/Grep/Bash/Task).
  > 4. Create `${BUILD_HOME}/.claude/agents/recipient-formatter.md` (T2-B — V-2 supervisor/related-dept formatter, model: sonnet, tools: Read/Edit). [Phase 1+: extends to 5 recipients]
  > 5. Parent agents `{reviewer,fact-checker,translator}.md` already copied in 11.0 (NOT symlinked — DNA inheritance via *frozen copy* per D0-3).
  > 6. Create `${BUILD_HOME}/.claude/hooks/scripts/q1_dispatcher.py` (Q-1-β unified PostToolUse + UserPromptSubmit + Stop dispatcher — single SOT writer + P1-Patch-α payload sanitizer + V10-Audit-α single-user access audit).
  > 7. Create `${BUILD_HOME}/.claude/hooks/scripts/validate_citation_faithfulness.py` (deterministic Levenshtein ≥ 0.97 + verbatim 100% — NFR-1 fixed gate).
  > 8. Parent hooks `{output_secret_filter,block_destructive_commands,security_sensitive_file_guard,update_work_log,generate_context_summary,_context_lib}.py` already copied in 11.0 (frozen — sync only via explicit user assertion).
  > 9. Create `${BUILD_HOME}/.claude/commands/{build-prd,proceed-planning,inspector-demo}.md`.
  > 10. Bootstrap `${BUILD_HOME}/.claude/state.yaml` with full child-system schema (incl. `parent_genome.source_path`, `parent_genome.copy_ts_iso8601`). Verify with `validate_workflow.py W1~W8`.
  > 11. CCP Step 1·2·3 documentation in `${BUILD_HOME}/outputs/step-11-build-ccp-log.md`.
  > 12. **All subsequent steps 12~18 operate inside `BUILD_HOME` cwd** — Claude Code session opens with `cd ~/QAConsulting && claude` (D1-3 정합).
  > 13. **q1_dispatcher.py 분기 spec (6차 P0-1·P0-4 박제)**: 단일 파일 내 `--event=` 분기로 G-5 ≤3 정합. 다음 5개 분기 함수 의무 구현:
  >    - `--event=session_start` 분기: (a) K-11 V-K11-2·4·5 자동 검사 5 항목 (macOS major detection / Skim URL handler probe `skim:///` HEAD 30s timeout / `realpath` 재계산 / Skim 설치 `mdfind` / `uname -m == arm64` 재검증) (b) L-4 PDF v2 detection — corpus index version_map ↔ 현재 SHA-256+page_count 비교 → 3-Tier 분기 (T-α: in-place verbatim re-verify / T-β: section-header text matching → 페이지 번호 자동 재맵 / T-γ: archive old + new entry) (c) V10-Audit-α 단일 사용자 access 점검 (d) restore_context (RLM 캐시) (e) longitudinal index 무결성 검증.
  >    - `--event=user_prompt` 분기: P1_payload_sanitizer (anchor ② 외부 송출 정제) + 자연어 매칭 트리거 → Step 13 9단계 시퀀스.
  >    - `--event=post_tool_use` 분기: validate_citation_faithfulness (NFR-1 fixed gate) / validate_translation_verbatim_preservation (L1.1 게이트 — N-Patch-4) / output_secret_filter / update_work_log / security_sensitive_file_guard (12 패턴).
  >    - `--event=stop` 분기: generate_context_summary + longitudinal index 갱신.
  >    - `--event=session_end` 분기: save_context (전체 스냅샷 동결).
  > 14. **Atomic write 패턴 의무 (6차 P1-2 박제)**: 모든 SOT 파일 (state.yaml / assertions.jsonl / audit.jsonl / longitudinal/index.yaml / corpus/index.yaml) 쓰기는 다음 패턴:
  >    - YAML: `tmp_path = file + ".tmp"` → write to tmp → `os.rename(tmp_path, file)` (POSIX atomic on same FS).
  >    - JSONL append: `with open(file, "a") as f: fcntl.flock(f, LOCK_EX); f.write(json.dumps(record) + "\n"); f.flush(); os.fsync(f.fileno()); fcntl.flock(f, LOCK_UN)` (LOCK timeout 5s).
  >    - YAML index에 advisory `<file>.lock` 사용 — Stop hook과 UserPromptSubmit hook 동시 쓰기 contention 시 fail-fast + audit "lock-contention" 이벤트.
  >    - Frozen-copy 파일명: `.claude/frozen/<question-id>/<n>-<ts>-<sha256-prefix-12>.pdf` (충돌 회피).
  > 15. **Sub-agent timeout 정의 의무 (6차 P1-4 박제 — OPS-5 deadlock 결손 해소)**:
  >    - 각 sub-agent 호출: `subprocess.run(..., timeout=120)` (Phase 0 default 120s, NFR-3 5분 임계 정합).
  >    - Orchestrator watchdog: 메인 시퀀스 360s timeout — 초과 시 강제 abort + audit "orchestrator-timeout" 이벤트 + 사용자 비기술 안내 ("답변이 너무 오래 걸려 중단되었습니다 — 다시 시도해 주세요").
  >    - 병렬 호출 (Step 9·18) join timeout: 300s — 초과 시 partial result + escalation flag.
  >    - timeout 발생은 *abstain*과 동치 — release 차단 + audit `fallback_mode=true` 기록.
- **Output**:
  - 자식 시스템 전체 file tree (`.claude/agents/*` × 4 + `.claude/hooks/scripts/*` × 3 신규 + 기존 차용 + `.claude/commands/*` × 3 + SOT)
  - `outputs/step-11-build-report.md` + `outputs/step-11-build-ccp-log.md`.
- **Translation**: `@translator` → `outputs/step-11-build-report.ko.md`.
- **Post-processing**:
  - `validate_workflow.py W1~W8` 전체 통과 검증.
  - `validate_pacs.py` 4 sub-agent 정의 검증.
- **Review**: `@reviewer` (자식 시스템 게놈 유전 검증 — DNA component 9 모두 발현 PASS).
- **실패 시 복구**:
  - 파일 생성 충돌 (이전 빌드 잔존) → archive + 신규 빌드.
  - W1~W8 1건 이상 FAIL → 해당 컴포넌트 재생성 + 자기 진단 보고.
  - sub-agent 정의 오류 → CCP Step 2 영향 범위 재분석 + 자동 정정.

---

### Step 12. First-Question Bootstrap (시드 코퍼스 + 첫 답변 1회 보장)

- **★ 제1 목적 연결**: §0.5 (e) ≤1회 임계 + AC-11.1 적재 PASS + V-9 첫 받기 + V-1 진입 + 사용자 권장안 ID-25 (T1-E E-2 코퍼스 4영역 정합).
- **Pre-processing**: Step 3 11 시드 코퍼스 인덱스 + Step 11 자식 sub-agent들 활성화 확인.
- **Agent**: `@orchestrator` + `@q-comprehension` + `@citation-gate` + `@multi-verifier` 직렬 호출.
- **Verification**:
  - [ ] **구조적 완전성**: 첫 답변 1건 산출 — V-3 질문 해석 박스 + V-5 인용 + V-6 페이지 캡처 + V-7 deep-link + V-8 답변 type + V-9 수령 보고 모두 박제.
  - [ ] **기능적 목표**: NFR-3 첫 응답 ≤ 5분 (Phase 0 임계) PASS — 측정값 보고.
  - [ ] **데이터 정합성**: ★ 4 키워드 임계 (Step 2 사용자 단언값) PASS — 1건이라도 미달 시 abstain.
  - [ ] **파이프라인 연결**: 첫 답변이 audit log (FR-8) + assertions.jsonl 정합 박제.
- **Task** (English):
  > Bootstrap the first answer cycle:
  > 1. Sample question (Phase 0 default): "What does ICH Q5E say about comparability of biotechnological products?" (R&D scenario seed — overridable by user first input).
  > 2. Invoke `@q-comprehension` for question interpretation box (V-3 + FR-10 AC-10.1).
  > 3. Search seed corpus (Step 3 index) — find ICH Q5E PDF.
  > 4. Invoke `@citation-gate` to extract verbatim citations + PyMuPDF page capture (200dpi PNG) + Skim deep-link (`skim://`) + frozen copy (AC-3.4.1 i+ii).
  > 5. Invoke `@multi-verifier` 4-layer (L0 ≥100 bytes / L1 verbatim ≥ user_threshold% / L1.5 self-rate F/C/L / L2 reviewer for first-answer guarantee).
  > 6. Mark "draft for human review" (FR-7 AC-7.1).
  > 7. Append to audit log (FR-8 ALCOA+ 9-attr).
  > 8. Output to `outputs/step-12-first-answer.md`.
  > 9. Measure wall-clock time + first-response time. Compare to NFR-3 5min threshold (Phase 0).
- **Output**:
  - `outputs/step-12-first-answer.md` (첫 답변 + 인용·캡처·deep-link + 검증 게이트 PASS·FAIL + draft for human review 마킹)
  - `outputs/step-12-first-answer-audit.jsonl` (FR-8 audit log entry)
  - `outputs/step-12-latency-report.md` (NFR-3 측정)
- **Translation**: `@translator` → `outputs/step-12-first-answer.ko.md`.
- **Post-processing**:
  - SOT `state.yaml.first_answer_completed = true` 갱신.
  - `validate_traceability.py CT1~CT5` 첫 답변 추적성 검증.
- **Review**: `@reviewer` + `@fact-checker` 병렬 (첫 답변 = 자식 시스템 *생존 신호*이므로 양 측 검증 의무).
- **실패 시 복구**:
  - L0~L2 게이트 FAIL → 답변 abstain + abstain 사유 사용자 비기술 보고 (anchor ④).
  - NFR-3 5분 임계 위반 → 자기 진단 보고 + N3-Math-α 발동 (병렬 + RCS + 조건부 단축).
  - 시드 코퍼스 ICH Q5E 부재 → Step 3 재실행 + 사용자 알림.

---

### Step 13. 답변 산출 9단계 시퀀스 (FR-1~15 통합 — 운영 모드 진입)

- **★ 제1 목적 연결**: §4.11 통합 시퀀스 + 참모 5 행동 체화 + V-3·V-5·V-6·V-7·V-8·V-9 6 V-N 동시 충족.
- **Pre-processing**:
  - 사용자 질문 입력 (UserPromptSubmit hook 자동 트리거 + Q-1-β dispatcher가 P1-Patch-α payload 정제).
  - 질문 자체에 외부 식별자 부착 (audit log 추적용).
- **Agent**: `@orchestrator` (시퀀스 조율) + leaf sub-agents (Q-2-β leaf only — orchestrator만 SOT 쓰기).
- **Verification** (Step 14 4계층 검증과 직렬 연결 — 5게이트 표기 ❌ → 4계층 통일):

  **9단계 ↔ Sub-agent ↔ V-N ↔ 완료 판정 매핑 표 (6차 P0-2 박제 — MAINT-2 결손 해소)**:

  | 내부 단계 | 작업 내용 | 담당 Sub-agent | V-N 직접 충족 | 완료 판정 기준 |
  |---|---|---|---|---|
  | 1 | 질문 이해 박스 (4축: literal/implicit/political/sender_essential_interest) | `@q-comprehension` | V-3 | 4축 모두 작성 + uncertainty level 박제 |
  | 2 | 검색·식별 (Step 3 시드 코퍼스 한정 — 외부 검색 anchor ② 차단) | `@q-comprehension` (orchestrator leaf — Step 3 corpus index.yaml 활용) | (V-1·V-8 매개) | 해당 PDF id ≥ 1개 식별 + corpus 외 영역이면 unsupported 마킹 |
  | 3 | 인용·캡처·deep-link | `@citation-gate` | **V-5·V-6·V-7 직접** | citation ≥ 1 + page-capture PNG ≥ 1 + skim_uri+frozen-copy 둘 다 PASS |
  | 4 | 분류·권고 | `@orchestrator` (Phase 1+: +`@multi-verifier` 3-way) | **V-8 직접** | answer_type ∈ {regulatory-interpretation, industry-trend, direction} + recommendation 명시 (decision_required_by_user=true) |
  | 5 | **Step 14 다층 검증 4계층 (L0/L1/L1.1/L1.5/L2)** ※ 본 단계는 Step 14를 호출하는 *링크 단계* — 별도 "5게이트" 표기 폐기 | `@multi-verifier` | (모든 V-N 보호) | 4계층 모두 PASS 또는 명시적 FAIL reason + abstain |
  | 6 | 수신자 양식 (Phase 0 = boss/related-dept) | `@recipient-formatter` | V-2 | recipient field 채움 + cross-recipient leakage 0 |
  | 7 | draft for human review 마킹 | orchestrator | (FR-7 정합) | `draft_for_human_review: true` + onboarding 1줄 박제 |
  | 8 | ALCOA+ audit (Step 15 호출) | Q-1-β PostToolUse hook | (모든 V-N audit) | audit.jsonl 1 entry 생성 + hash chain PASS |
  | 9 | 다음 무기 + 학습 | orchestrator (Stop hook background) | **V-9 직접** | next_weapon field 채움 + longitudinal index 갱신 |

  > **5게이트 표기 폐기 명시 (6차 P0-2 박제 — MAINT-2 충돌 해소)**: 이전 표기 "단계 5 = 다층 검증 5게이트"는 **오기**였음. 정정 = **단계 5 = Step 14 4계층(L0/L1/L1.1/L1.5/L2 — 단, L1.1은 다국어 답변 시만 활성하는 *부속* 게이트). Phase 0 4계층 = L0+L1+L1.5+L2 / 다국어 답변 시 L1.1 추가**. Step 14의 `gates_pass` frontmatter에 L1.1 필드 신규 추가 의무 (이미 frontmatter L698~702에 박제됨).

- **Verification (실행)**:
  - [ ] **구조적 완전성**: 위 9단계 매핑 표 9 행 모두 완료 판정 PASS.
  - [ ] **기능적 목표**: 각 단계 산출물 1건 PASS·FAIL 박제 + 1건이라도 FAIL 시 abstain.
  - [ ] **데이터 정합성**: 답변 내 사실 주장 ↔ 인용 1:1 매핑 100% (FR-1 AC-1.1) + ★ 4 키워드 임계(Step 2 단언값) PASS.
  - [ ] **파이프라인 연결**: 9단계 산출물이 단계 14 다층 검증 + 단계 15 audit + 단계 16 longitudinal 입력과 호환.
  - [ ] **교차 단계 추적성**: 모든 답변 record에 [trace:question-id + step-X] 마커 부착.
- **Task (참모 5 행동 매핑 — English)**:
  > Execute 9-stage answer sequence per FR §4.11. Map to 5 staff officer actions:
  > - Action ① "Question Comprehension" → Stage 1 (`@q-comprehension`).
  > - Action ② "Context Inference" → Stage 1 + 6 (`@q-comprehension` + `@recipient-formatter`).
  > - Action ③ "Recommendation" → Stage 4 (`@orchestrator` + Phase 1+: `@multi-verifier` 3-way agreement).
  > - Action ④ "Next-Step Equipping" → Stage 9 (`@orchestrator` Stop hook → `next-weapon` field in answer).
  > - Action ⑤ "Longitudinal Partnership" → Stage 9 background (T2-C hook trio — H-3 background-forced).
  > Output answer to `outputs/answers/<question-id>.md` + audit entry to `.claude/audit.jsonl`.
- **Output**:
  - `outputs/answers/<question-id>.md` (★ 답변 1건 — 인용·캡처·deep-link·5 행동 박제·draft 마킹)
  - `.claude/audit.jsonl` 1 entry (FR-8 ALCOA+)
  - `outputs/answers/<question-id>-trace.md` (9단계 추적성)

  **답변 frontmatter schema** (5차 성찰 D1-2 박제 — 필수 필드):
  ```yaml
  ---
  question_id: <UUIDv4 또는 ts-uuid>
  ts_iso8601_utc: <ISO8601>
  recipient: boss | related-dept  # Phase 1+: + self/regulator/educator
  area: R&D | Pilot | GMP | RA-CMC
  answer_type: regulatory-interpretation | industry-trend | direction  # V-8 3 type
  comprehension_box:  # V-3 4축 (D1-2)
    literal: <자명한 의미>
    implicit: <암묵 가정>
    political: decision-pressure | operational-burden | learning-interest
    sender_essential_interest: <발신자 본질 관심>
  recommendation: <권고 내용 — 결정 아님>  # 참모 행동 ③ (D1-2 / D2-6 분리)
  decision_required_by_user: true  # *항상 true* — 사용자가 권고를 결정으로 변환할 책임 (D2-6)
  citations:  # V-5 verbatim 인용
    - guideline_id: "ICH Q5E"
      section: "3.2.1"
      page: 12
      verbatim_text: "..."  # Levenshtein ≥ user_v5_threshold
      verbatim_hash: <SHA-256>
  page_captures:  # V-6 PNG
    - path: ".claude/captures/<question-id>/<n>.png"
      dpi: 200
      source_pdf: ".claude/corpus/<area>/<id>.pdf"
      source_page: <int>
  deep_links:  # V-7 매개 (i)+(ii) 동시 충족
    - skim_uri: "skim:///path#page=N"  # 가-9 PASS 시
      frozen_copy: ".claude/frozen/<question-id>/<n>.pdf"  # 항상 박제
      mode: skim+frozen | frozen-only  # 가-9 FAIL 시 frozen-only 격하
  confidence:  # L1.5 pACS
    F: <0.0~1.0>  # Faithfulness
    C: <0.0~1.0>  # Completeness
    L: <0.0~1.0>  # Logic
  gates_pass:  # Step 14 4계층 + L1.1 다국어 부속
    L0: pass | fail
    L1: pass | fail
    L1_1: pass | fail | not-applicable  # 6차 P0-2 박제 — 다국어 답변 시만 활성 (영어 단독 답변 시 not-applicable)
    L1_5: pass | fail
    L2: pass | fail | not-applicable  # Phase 0 = @reviewer만, Phase 1+ = +@fact-checker
  next_weapon: <다음 무기 — 후속 질문·자료·체크리스트>  # 참모 행동 ④
  draft_for_human_review: true  # FR-7 AC-7.1 — 사용자 검토·승인 전까지 *결정 단정 금지*
  user_review_status: pending | reviewed | approved | rejected
  translation_verbatim_preserved:  # N-Patch-4 — 6차 성찰 P0-2-1 박제 (영-한 번역 시 영어 원문 인용 손실 0% 검증)
    enabled: true | false  # @translator 호출 시 자동 활성
    citation_loss_count: <int>  # 한국어 본문 내 영어 verbatim 인용 누락 건수 (목표 0)
    threshold_violation: <int>  # 영어 원문 verbatim ↔ 한국어 본문 내 영어 인용 1:1 매핑 미달 건수
    gate_result: pass | fail | not-applicable  # Step 14 L1.1 게이트 결과
  ---
  ```
  > **D2-6 정합 onboarding 1줄** (답변 본문 첫 줄 의무): "본 답변은 권고이며, 결정·실행 책임은 사용자(QA)에게 있습니다. — 참모 행동 ③ 정합."
- **Translation**: `@translator` → `outputs/answers/<question-id>.ko.md` (텍스트 산출물만).
- **Post-processing**:
  - SOT `state.yaml.answers_count` 갱신.
  - longitudinal index 누적 (T2-C hook background — 단계 16에서 처리).
- **Review**: 단계 5 다층 검증 게이트 = Step 14에 직접 통합 (별도 단계).
- **실패 시 복구**:
  - 단계 1~9 중 1건이라도 FAIL → 답변 abstain + abstain 사유 박제 + audit log.
  - NFR-3 첫 응답 임계 위반 → N3-Math-α 발동 (병렬 호출 + RCS 우선순위 + L2 reviewer 조건부 단축 — Phase 0 ★ 신성성 영역 한정).
  - V-3 사용자 부족·재해석 응답 (AC-10.4) → FR-10 즉시 재해석 트리거 + 답변 자동 재산출 (M-Patch-1 정합).
  - 코퍼스 부재 (질문이 시드 코퍼스 외 영역) → unsupported 마킹 + FR-11 갱신 안내.

---

### Step 14. 다층 검증 게이트 4계층 (T4-B L0/L1/L1.5/L2) — 답변 release 직전 강제

- **★ 제1 목적 연결**: NFR-1·2 + ★ 4 키워드 verbatim 100% + V-5·V-6·V-7·V-8 신성성 보호 핵심 + GC-4 원본 T4-B 채택 (G-2 정합 — ★ 신성성 영역은 단순성보다 우선).
- **Pre-processing**: Step 13 9단계 산출물 + ★ 4 키워드 사용자 단언값(Step 2) 적재.

  **사용자 단언값 정규화 규칙** (5차 성찰 D2-4 박제 — `.claude/assertions.jsonl`에서 V-N 단언값 추출 시 정규화):
  | V-N | 입력 형식 예시 | 정규화 결과 |
  |---|---|---|
  | V-5 | "verbatim 100%" / "100%" / "1.0" / "완벽 정합" | `1.00` (Levenshtein 임계 ≥ 1.00 = 완전 일치 의무) |
  | V-5 | "85% 이상" / "0.85" / "85%" | `0.85` |
  | V-6 | "200dpi" / "200 dpi" / "고해상" → 추정 | `200` (정수 dpi) |
  | V-7 | "(i) 동결본 + (ii) 페이지캡처" / "둘 다" / "동시 충족" | `["frozen-copy", "page-capture"]` (배열 — 둘 다 PASS 의무) |
  | V-7 | "(i)만" / "동결본 단독" | `["frozen-copy"]` (가-9 FAIL 격하 모드 정합) |
  | V-8 | "R&D=interp / Pilot=direction / GMP=interp / RA=interp+direction" | `{R&D: [interp], Pilot: [direction], GMP: [interp], RA-CMC: [interp, direction]}` |
  | V-10 | "예 / 1인 사용 / 팀 미공유" → boolean | `true` (강제 — false 시 빌드 차단) |
  > 정규화 실패 (예: V-5에 "잘 모름") → 사용자 비기술 안내 + 재단언 의무.
- **Agent**: `@multi-verifier` (model: opus) — 4계층 직렬 디스패처.
- **Verification**:
  - [ ] **L0 Anti-Skip**: 답변 ≥ 100 bytes (산출물 누락 검출). FAIL → abstain.
  - [ ] **L1 Verbatim Verification (결정적)**: 모든 인용 verbatim ≥ Step 2 V-5 단언값(예: 100% 또는 85%). Levenshtein·NFC 정규화. 1건이라도 FAIL → release 차단 (NFR-1 fixed gate + G-2 정합).
  - [ ] **L1.1 Multilingual Verbatim Preservation (결정적 — N-Patch-4 / 6차 성찰 P0-1·P0-3 박제)**: `@translator` 호출로 한국어 번역본(`<question-id>.ko.md`) 생성 시 *영어 원문 verbatim 인용은 한국어 본문에 100% 보존* — 영어→한국어 의역·번역 0건 의무.

    **검증 알고리즘 6단계 (6차 P0-3 박제 — MAINT-3 산식 결손 해소)**:
    1. 영어 답변 frontmatter `citations[]` 배열 길이 = N (영어 verbatim 블록 개수). 각 record의 `verbatim_hash` = SHA-256(`verbatim_text`) (Step 13 단계 3에서 계산 완료).
    2. **Pre-write 패턴 (6차 P1-8 박제 — OPS-4 시간차 결손 해소)**: `@translator`는 `<question-id>.ko.md.tmp`에 먼저 쓰기. PostToolUse hook이 `.tmp` 검증.
    3. `.tmp` 파일에서 영어 텍스트 블록 정규식 매칭: 마크다운 코드 블록 ` ```english ... ``` ` 또는 *blockquote-with-citation* 정책에 따라 식별.
    4. 식별된 영어 블록 각각에 대해: `SHA-256(block_text) == citations[i].verbatim_hash` 순차 매핑. 또는 **fuzzy match Levenshtein ≥ 0.99** 허용 (공백·개행 정규화 후).
    5. 모든 N개 인용이 1:1 매핑 + 해시(또는 fuzzy) PASS → `gate_result: pass` + `mv .ko.md.tmp .ko.md` (atomic commit). `citation_loss_count = 0`.
    6. 1건이라도 미매핑/해시 불일치 → `gate_result: fail` + `.tmp 삭제` (chain-stop) + audit "translation-failed" 기록 + `@translator` 재호출 큐 등록.

    **`@translator` 호출 강제 프롬프트 (glossary.yaml `[DO_NOT_TRANSLATE]` 섹션 자동 주입)**:
    > "Preserve EVERY English verbatim citation block as-is. Do NOT translate English citations. Mark Korean translation with `[KO: ...]` and keep English verbatim text unchanged inside code blocks. The system will verify 1:1 SHA-256 match between English verbatim and your output."

    **번역 banner 의무**: 한국어 본문 첫 줄 = "본 답변은 영어 원본의 한국어 번역본입니다. 모든 영어 verbatim 인용은 원문 보존되었으며, 의역되지 않았습니다." (FR-A1 NFR-4 정합).
  - [ ] **L1.5 pACS Self-Rating**: F (Faithfulness) / C (Completeness) / L (Logic) 0.0~1.0 점수. min(F, C, L) ≥ Phase별 임계값(Phase 0 = 0.7 추정 박제 / 사용자 부정 시 변경).
  - [ ] **L2 Adversarial Review**: `@reviewer` (Pre-mortem + Independent pACS + min(F,C,L) 비교) + `@fact-checker` (claim-by-claim WebSearch — Phase 1+에서 활성). Phase 0은 `@reviewer`만 (G-4 ≤5 + 즉답성 정합).
- **Task** (English):
  > Run 4-layer verification gate on Step 13 output:
  > 1. L0: file size ≥ 100 bytes (rs).
  > 2. L1: For each citation, fetch source PDF text via PyMuPDF, compute Levenshtein after NFC normalization. All ≥ user_v5_threshold or release blocked.
  > 2.5. **L1.1 Multilingual preservation (N-Patch-4)**: After `@translator` produces `<question-id>.ko.md`, run `validate_translation.py T1~T9` enforcing: (a) every English verbatim block from `<question-id>.md` appears *byte-identical* in `.ko.md` (preserved as English, not translated); (b) SHA-256 hash count match; (c) Korean banner string at line 1 verbatim. ANY mismatch → release blocked + retranslation queued.
  > 3. L1.5: Self-rate F/C/L using `validate_pacs.py PA1~PA7`. Min ≥ phase_threshold or escalate.
  > 4. L2: Invoke `@reviewer` for adversarial review. If reviewer's independent pACS diverges from L1.5 by >0.2, flag as "calibration failure" → escalate to user (anchor ④ non-tech message).
  > Output gate result to `outputs/answers/<question-id>-gates.md`.
- **Output**: `outputs/answers/<question-id>-gates.md` (L0/L1/L1.5/L2 PASS·FAIL 표 + 산술).
- **Translation**: `@translator` → `outputs/answers/<question-id>-gates.ko.md`.
- **Post-processing**:
  - 모든 게이트 PASS → 답변 release (FR-7 draft for human review 마킹 유지) + Step 15 audit 진입.
  - 게이트 FAIL → release 차단 + abstain 또는 unsupported 마킹 + 사용자 비기술 안내.
- **실패 시 복구**:
  - L0 FAIL → 답변 재산출 (단계 13 재진입).
  - L1 FAIL → 인용 재추출 + L1 재실행 1회 + 여전히 FAIL 시 release 차단 + abstain.
  - **L1.1 FAIL (다국어 verbatim 손실)** → `@translator` 재호출 1회 (glossary 강제 + verbatim block boundaries 강조 prompt) → 여전히 FAIL 시 release 차단 + abstain + 사용자 비기술 안내 ("한국어 번역 시 영어 원문 인용 보존 실패 — 영문 답변만 release 가능. 재시도 권고."). M-Patch-2 변경 슬롯 정합.
  - L1.5 FAIL → L2 escalation + reviewer 권고 사용자 보고.
  - L2 calibration failure → 사용자 비기술 trade-off 제시 ("답변 신뢰도가 낮습니다 — *재검증* 또는 *abstain* 중 선택"). **release 옵션 영구 차단** — Inherited DNA line 72 G-2 "★ 4 키워드 임계 약화 절대 금지" + anchor ⑧ 적대적 방어 우선 직접 정합 (5차 성찰 D0-4 박제).
  - **NFR-2 폴백 (R-9 (g))**: 3-way agreement 불가 시 (Phase 1+ 한정) Claude-only + `single-model unverified` 마킹 + 재검증 큐 등록 (T4-E 정합).

#### 14.4 사용자 override 슬롯 — 답변별 임시 임계 변경 (6차 P1-9 박제 — OPS-6 결손 해소)

> **목적**: L1·L1.5 게이트 FAIL 후 abstain 결정에 대해 사용자가 *특정 답변 1건만* 임계를 임시 낮춰 release 요청 시의 mechanism 박제. ★ 신성성 약화 회피 의무.

**Override 발동 조건 (모두 충족 의무)**:
- L1 또는 L1.5 게이트 FAIL → abstain 결정 직후
- 사용자가 자연어 "이 답변만 V-5를 0.85로 낮춰주세요" 또는 슬래시 `/override <answer-id> v5=0.85` 입력
- L0 PASS 상태 (산출물 자체는 존재)

**Override 정책 (G-2 ★ 신성성 약화 절대 금지 정합 의무)**:
1. **단일 답변 한정** — `state.yaml.assertions_snapshot.v5_threshold`는 *변경 0*. 단일 답변 record에만 `user_override` 필드 박제.
2. **다음 답변 자동 원복** — 후속 답변은 원래 V-5 단언값으로 검증. override는 *연쇄 0*.
3. **audit log 의무** — `audit.jsonl`에 `{"event": "user_override", "answer_id": "<id>", "original_threshold": 1.00, "overridden_threshold": 0.85, "user_reason": "<사용자 자연어 사유>", "ts_iso8601_utc": "<ts>"}` 기록.
4. **시각 재현 박제** — Step 18 인스펙터 시연 시 override 답변은 *명시 마킹* (`overridden: true` + 원본 단언값과의 차이 표시).
5. **FR-7 마킹 강화** — override 답변의 `draft_for_human_review` 필드 외에 `user_override_warning: true` 추가.

**거절 mechanism (anchor ⑥·⑧ 강제 적용)**:
- V-10 1인 한정 위반 시 (override 시 다른 user_id 등장) → 즉시 거절 + 빌드 차단.
- 동일 답변 ID에 override 시도 ≥ 2회 → 즉시 거절 + audit "override-abuse" 이벤트 + 사용자 비기술 안내 ("동일 답변에 대한 임계 조정은 1회로 제한됩니다").
- L1.1 (다국어 verbatim) override 불가 — 영어 원문 보존은 ★ 신성성 핵심 (override 시 거절).

> **★ 제1 목적 연결**: V-5 신성성 vs 운영 압박의 긴장 관계 해소. 단일 답변 한정 + audit 명시 + 후속 자동 원복으로 G-2 약화 경로 폐쇄.

---

### Step 15. ALCOA+ audit log + 사용자 단언 audit (T4-C 별도 영역) — release 직후

- **★ 제1 목적 연결**: FR-8 9속성 + §1.3.3-(i)(ii)(iii)(iv) + V-5~V-8 audit Attributable + V-10 audit + V10-Audit-α 능동 점검.
- **Pre-processing**: Step 14 PASS 게이트 결과 + Step 13 9단계 산출물 + 답변 record.
- **Agent**: Q-1-β PostToolUse hook (자동 — sub-agent 호출 0).
- **Verification**:
  - [ ] **ALCOA+ 9속성**: Attributable (작성자 = AI / 검토자 = human / 승인자 = human) + Legible + Contemporaneous + Original + Accurate + Complete + Consistent + Enduring + Available 모두 충족.
  - [ ] **데이터 정합성**: hash chain — prev_hash·this_hash (N4-27 21 CFR Part 11 §11.10(e)).
  - [ ] **파이프라인 연결**: Step 16 longitudinal index와 cross-ref 가능 (question-id 통일).
  - [ ] **V10-Audit-α**: 단일 사용자 access audit — 본 record의 user_id가 SOT `state.yaml.parent_genome.user_id`와 일치 (V-10 1인 한정 능동 점검).
- **Task** (English):
  > Append audit record to `.claude/audit.jsonl` (single SOT — Orchestrator only writes):
  > ```json
  > {"question_id", "ts_ISO8601_UTC", "user_id", "ai_author", "human_reviewer_pending", "human_approver_pending", "answer_path", "citations": [...], "gates": {"L0", "L1", "L1.5", "L2"}, "phase", "fallback_mode": false, "prev_hash", "this_hash"}
  > ```
  > For ★ 4-keyword threshold assertions referenced in this answer, also append cross-ref to `.claude/assertions.jsonl` (T4-C separate area).
  > Verify `validate_verification.py V1a·V1b·V1c` PASS.
- **Output**: `.claude/audit.jsonl` 1 entry + `.claude/assertions.jsonl` cross-ref entry.
- **Translation**: none (시스템 audit log — 형식 보존).
- **Post-processing**: `validate_verification.py` 통과 검증 + V10-Audit-α 자동 알림 (단일 사용자 외 access 시 사용자 비기술 안내 — anchor 6 능동 점검).
- **Review**: none (결정적 hook — 부모 시스템 hook 패턴 직접 차용).
- **실패 시 복구**:
  - hash chain 검증 FAIL → 마지막 valid record 이후 모두 invalid 마킹 + 사용자 비기술 안내 + 시스템 정지 트리거 (audit 변조 의심).
  - V10-Audit-α 단일 사용자 위반 (예: 다른 user_id 검출) → 즉시 빌드 차단 + 사용자 알림 (V-10 위반 가능).
  - 디스크 부족 (가-7 위반) → R-10 정리 정책 발동 + audit log T0 절대불변 보호.

---

### Step 16. longitudinal 누적 (T2-C hook 트리오 — background 강제)

- **★ 제1 목적 연결**: FR-14 + V-1 부사구 longitudinal + V-1·V-3·V-4 6개월~7년 동거 본질 + H-3 background 강제 가드레일.
- **Pre-processing**: Step 15 audit log + Step 13 답변 record.
- **Agent**: T2-C hook 트리오 — PostToolUse + Stop + SessionStart (모두 background).
- **Verification**:
  - [ ] **구조적 완전성**: longitudinal index — `.claude/longitudinal/index.yaml` 갱신 (질문 패턴·수신자·★ 4 키워드 충족 여부 누적).
  - [ ] **기능적 목표**: 답변 1건당 hook 작동 시간 ≤ 100ms (V-9 단발 즉답성 비방해 의무 — H-3 정합).
  - [ ] **데이터 정합성**: 6개월 미참조 패턴 = T2 강등 후보 / 1년 미참조 = T3 정리 후보 마킹 (T3-A SLTP 정합).
  - [ ] **NFR-10.3 background 강제 자기 점검**: hook 작동 중 ★ 답변 산출 NFR-3 임계 PASS — `validate_workflow.py` 측정.
  - [ ] **SLTP 4-Tier 자동 강등 정책 (6차 P1-3 박제 — OPS-1 7년 cleanup 결손 해소)**:

    | Tier | 정의 | 보관 형태 | 자동 강등 트리거 |
    |---|---|---|---|
    | **T1 hot** | 최근 1개월 참조 답변 | 원본 (frozen-copy + page-capture PNG + audit) | (default) |
    | **T2 warm** | 1~6개월 미참조 | page-capture PNG 50% 압축 + frozen-copy 유지 + audit 유지 | 매월 1일 SessionStart 시 자동 분류 |
    | **T3 cold** | 6~24개월 미참조 | `.tar.zst` archive 압축 + audit 유지 | 매분기 1일 + 디스크 사용량 80% 도달 시 |
    | **T4 archive** | 24개월+ 미참조 | 외부 storage 안내 (anchor ② 정합 — 송출 0, 사용자가 수동 이전) | 사용자 단언 후만 (자동 발동 0) |

    **자동 발동 메커니즘**:
    - SessionStart hook (Q-1-β `--event=session_start`) 시 `df -k /` 측정 → 80% (40GB) 도달 시 즉시 T1→T2 + T2→T3 강등 1회 실행 + audit "sltp-demotion" 이벤트 기록.
    - 강등 작업은 background async (NFR-3 답변 산출 차단 0 — NFR-10.3 (b) 정합).
    - 사용자 비기술 안내 1회: "저장 공간 정리 중 — 1년 이상 미참조 답변이 압축 보관됩니다. 필요 시 복원 가능."
    - **복원 정책**: T2 → T1 (사용자 답변 재참조 시 자동), T3 → T1 (사용자 단언 후 압축 해제 + 복원).

    > **★ 제1 목적 연결**: V-1 부사구 "6개월~7년 longitudinal" 본질 = 7년 92GB raw → 42GB 정리 후 정합. 무 정리 시 시스템 정지 = ★ 본질 훼손.
- **Task** (English):
  > Background-only hook accumulation:
  > 1. PostToolUse: append answer pattern (question type + recipient + ★ 4-keyword satisfaction) to `.claude/longitudinal/index.yaml` (Orchestrator only writes).
  > 2. Stop: increment `trend_digest` if any new pattern detected (background — does not block tool calls).
  > 3. SessionStart: load yesterday's answer index pointer to RLM cache for `@q-comprehension` to access (read-only).
  > All three hooks MUST be `async/background` — verify with `validate_workflow.py`.
- **Output**: `.claude/longitudinal/index.yaml` (누적 갱신) + `.claude/longitudinal/trend-digest.md` (Stop hook 증분).
- **Translation**: none (시스템 인덱스).
- **Post-processing**: hook 작동 시간 측정 → SOT `state.yaml.hook_latency` 갱신.
- **실패 시 복구**:
  - hook 작동 시간 > 100ms → H-3 위반 → background 강제 재설정 + 사용자 알림. (측정 도구: Python `time.perf_counter()` — hook entry/exit timestamp 차이를 `state.yaml.hook_latency_ms[hook_name]` 필드에 누적. 측정 자체가 hook 부담을 추가하지 않도록 *샘플링 1/10*로 박제.)
  - **longitudinal index 손상** → **YAML 형식 단일 정책** (5차 성찰 D2-2 정합 — SQLite WAL 미사용). 매 Stop hook 시점에 `index.yaml.bak.<ts>` 형식으로 *직전 1회 백업*만 보관 (디스크 절약 + 복구 가능). 손상 검출 시 직전 백업으로 자동 복원 + 사용자 비기술 알림.
  - SessionStart RLM 복원 FAIL → 부분 복원 + 사용자 알림.

---

### Step 17. 운영 실패 복구 — Failover Matrix 5-시나리오 (Q-3·4·5 + L-4 통합)

- **★ 제1 목적 연결**: R-9 (f)·(g) + R-10 + FR-9 AC-9.4 자율 자가복구 + V-1·V-9 연속성 + **FR-11 가이드라인 갱신 시 deep-link 자동 마이그레이션 (L-4 — 6차 성찰 P0-2 박제)** + 사용자 권장안 ID-26·27 (T3-E·T4-E 권장).
- **Pre-processing**: SOT `state.yaml.environment_check` + 외부 서비스 상태 점검 + **코퍼스 PDF 버전 인덱스(`.claude/corpus/index.yaml.version_map`) 비교 (L-4 detection)**.
- **Agent**: Q-1-β dispatcher hook 자동 발동 (sub-agent 호출 0).
- **Verification**:
  - [ ] **시나리오 5건 분기**:
    - (1) Anthropic outage (R-9 (f)) → fallback: Phase 3 로컬 LLM (★ 4 키워드 충족 PASS 의무) — Phase 0은 fail-fast (즉시 정지 + 사용자 알림).
    - (2) 구독 lapse (R-9 (g)) → degraded: Claude-only single-model + `single-model unverified` 마킹 + 재검증 큐 (T4-E 정합).
    - (3) 디스크 풀 (R-10) → degraded: 적재 차단 + 답변 산출 유지 (NFR-10.3 (b) 정합).
    - (4) 적재 자원 경합 (NFR-10.3 (b)) → fallback: 적재 일시 중단 + 답변 자원 우선 (T3-F RCS scheduler).
    - **(5) PDF 갱신·deprecation (L-4 — FR-11 가이드라인 신판 릴리스 detection)** → degraded: 기존 audit log 내 deep-link 자동 마이그레이션 + 영향 답변 record `migration_status: pending-reverification` 마킹 + 사용자 비기술 안내. *상세 메커니즘 아래 §17.5 박제*.
  - [ ] **기능적 목표**: 5 시나리오별 자동 분기 + 사용자 비기술 안내 부착 (anchor ④).
- **Task** (English):
  > Auto-recover via Failover Matrix:
  > 1. Pre-check: ping anthropic.com, check `~/.claude/auth.json`, `df -k /`, `nice` priority of background tasks, **compare each `.claude/corpus/<area>/<id>.pdf` SHA-256 + page count to `index.yaml.version_map[id]`** (L-4 detection — daily SessionStart cron).
  > 2. If FAIL detected → execute scenario branch (fail-fast / degraded / fallback / migration) per matrix.
  > 3. Generate non-technical user message (anchor ④).
  > 4. Append recovery event to audit log (FR-8 — fallback_mode=true entry; for L-4: `migration_event=true` + before/after deep-link diff).
- **Output**: `.claude/audit.jsonl` recovery entry + 사용자 비기술 알림 (필요 시) + **L-4 시 `outputs/migration/<ts>-deep-link-migration.md` (변경 deep-link 일람)**.
- **Translation**: none (시스템 복구 — 알림은 한국어 직접 생성).
- **Post-processing**: SOT `state.yaml.fallback_status` 갱신 + 정상 모드 복귀 시 재검증 큐 자동 처리.
- **실패 시 복구**: Failover 자체 실패 → Phase 3 로컬 LLM 또는 사용자 수동 재시도 안내.

#### 17.5 PDF v2 detection + deep-link migration 정책 (L-4 — 6차 성찰 P0-2 박제)

> **트리거**: SessionStart 시 `.claude/corpus/<area>/<id>.pdf` 각 파일의 *현재 SHA-256 + 페이지 수 + 마지막 수정 시각*을 `.claude/corpus/index.yaml.version_map[id]` 박제 값과 비교 (Q-1-β `--event=session_start` 분기). 또는 사용자가 신판 PDF를 코퍼스에 수동 교체 시 다음 SessionStart에서 자동 검출.
>
> **3-Tier detection**:
> | Tier | 변경 패턴 | 추정 의미 | 자동 정책 |
> |---|---|---|---|
> | **T-α** | 파일명 동일 + 페이지 수 동일 + SHA-256 변경 | 가이드라인 minor revision (오타 수정·서식 갱신) | 기존 deep-link `skim://...#page=N` 유지 + verbatim 재검증 (Levenshtein ≥ V-5 단언값 PASS 시 무경고 / FAIL 시 영향 답변 마킹) |
> | **T-β** | 파일명 동일 + 페이지 수 변경 | 가이드라인 major revision (신규 섹션·삭제) | 영향 답변 `migration_status: pending-reverification` 마킹 + 페이지 캡쳐 PNG는 *그 시점 동결본*으로 영구 보존 (변경 이전 시각 재현 가능 — §1.3.3-(iv) 정합) + 새 페이지 번호 자동 매핑 시도(섹션 헤더 텍스트 매칭) → 실패 시 사용자 비기술 안내 |
> | **T-γ** | 파일명 변경(e.g., `ICH_Q5E_R1.pdf` → `ICH_Q5E_R2.pdf`) 또는 deprecation | 가이드라인 신판 릴리스(R1→R2) 또는 폐기 | 기존 동결본 영구 보존(audit log 추적성) + 신판은 별도 corpus entry로 추가 + 영향 답변 `superseded_by: <new-id>` 추적 슬롯 박제 + 사용자 비기술 안내 ("ICH Q5E R2 신판 릴리스 — 본 답변은 R1 기준이며, 신판 영향 검토를 권고합니다.") |
>
> **Migration 자동 명령** (Q-1-β dispatcher 내부):
> ```python
> # T-α/T-β: in-place verbatim re-verify
> for record in audit_log.iter_records(filter={"superseded_by": None}):
>     for citation in record.citations:
>         if citation.guideline_id == changed_pdf.id:
>             new_text = pymupdf_extract(changed_pdf, page=citation.page)
>             if levenshtein(citation.verbatim_text, new_text) < user_v5_threshold:
>                 record.migration_status = "pending-reverification"
>                 break
> # T-γ: new entry, archive old
> archive_path = f".claude/corpus/_archived/{old_id}_v{old_version}.pdf"
> shutil.move(old_pdf, archive_path)
> # frozen-copy at the time of citation IS preserved separately under .claude/frozen/<question-id>/
> ```
>
> **검증 의무 (`validate_workflow.py W-L4`)**: (a) version_map 필드 존재 / (b) 모든 audit log record에 `migration_status` 필드 존재 / (c) frozen-copy 격리 보존 PASS (구판 인용은 그 시점 PDF 캡쳐로 영구 재현 가능).
>
> **anchor ② 정합**: migration은 *로컬 디스크 내부* 작업만 — 외부 송출 0건. 신판 PDF 다운로드는 사용자 단언 후 Step 3 시드 코퍼스 갱신 정책 통해 진행.
>
> **6차 P0-4 박제 — Step 11 자식 빌드 spec 박제로 자동화 위임 (MAINT-6 결손 해소)**: 본 §17.5 pseudocode는 *spec*만 박제 — 실제 구현은 Step 11 자식 빌드 단계 task #13 `q1_dispatcher.py --event=session_start` 분기 (a)~(e)에 명시 박제됨. 본 §17.5는 *발동 정책 + 3-Tier 분기 + frozen-copy 보존*만 정의. 실패 시 `outputs/migration/<ts>-deep-link-migration-FAILED.md` 생성 + 사용자 비기술 안내. `validate_workflow.py W-L4` (a)~(c) PASS 의무.
>
> **★ 제1 목적 연결**: ① "정확한 인용 + 하이퍼링크" longitudinal 지속성 — 6개월·1년·5년 후 ICH/FDA 가이드라인 신판 릴리스 시에도 답변의 인용 신뢰도 유지. 구판 시각 재현(§1.3.3-(iv)) + 신판 영향 자동 안내 양립.

---

### Step 18. 인스펙터 시연 모드 (FR-12 — Phase 1+ 활성)

- **★ 제1 목적 연결**: SC-7 외부 검증 + §1.3.3-(iv) 단언 이력 시각 재현 + V-10 audit + ★ 신성성 longitudinal 가시화 + Phase 2+ 격하 (H-1 가드레일 정합).
- **Pre-processing**: 사용자 호출 (`@inspector-demo` 또는 `/inspector-demo <answer-id>` 슬래시).
- **Agent**: `@inspector-demo-team` Agent Team (Phase 1+ 활성 — Step-scoped) — `@orchestrator` (Team Lead) + `@citation-gate` (audit 인용 재현) + `@multi-verifier` (게이트 재현) + `@reviewer` (sign-off 재현) + `@translator` (한국어 export).
- **Team Tasks**:
  - `@citation-gate`: "Replay citation extraction at the historical timestamp from audit log."
  - `@multi-verifier`: "Replay 4-layer gate results."
  - `@reviewer`: "Replay sign-off + annotate."
  - `@translator`: "Translate inspector demo package."
- **Join**: 양 산출물 합류 후 Team Lead가 `outputs/inspector/<answer-id>-demo.md` 생성.
- **SOT 쓰기**: Team Lead만 `state.yaml.inspector_demos` 갱신.
- **Verification**:
  - [ ] **AC-12.1**: 단계별 흐름 시각 재현 PASS.
  - [ ] **AC-12.2**: 감사 증거 패키지 외부 형식 (서명된 archive — `.tar.gz` + GPG 서명) export.
  - [ ] **AC-12.3**: 격리 모드 — 사용자 다른 워크플로우 read-only mount (LXC/macOS sandbox 후보 [LOCAL-OK]).
  - [ ] **AC-12.4**: 시연 access log → audit log (FR-8 정합).
  - [ ] **AC-12.5**: anchor ② 정합 — *물리 매체 인계* 또는 *사용자 머신 직접 확인* 모드만 (외부 송출 0).
  - [ ] **V-10 예외 박제** (5차 성찰 D1-4): 인스펙터 시연 = **사용자 직접 시연 모드 한정** — 외부 감사관 *원격* 접근 금지, 외부 감사관 *원격 SSH·VNC* 금지, 외부 감사관 *제2 user 계정* 생성 금지. 시연은 *사용자(V-10 1인)가 인스펙터 옆에 동석하여 자기 머신 화면을 시연*하는 모드만 허용. 인스펙터는 *관찰자*이지 *시스템 사용자*가 아님 → V-10 위반 0. orchestrator가 시연 시작 시 자동 비기술 안내 ("인스펙터와 동석하여 본 화면을 시연하세요 — 인스펙터에게 머신 직접 접근을 허용하지 마세요").
  - [ ] **§1.3.3-(iv)**: 그 시점 적용된 ★ 4 키워드 임계 단언값 함께 시각 재현.
- **Output**:
  - `outputs/inspector/<answer-id>-demo.md` (단계별 시각 재현 + ★ 단언 이력)
  - `outputs/inspector/<answer-id>-package.tar.gz` (서명된 외부 archive)
- **Translation**: `@translator` → `outputs/inspector/<answer-id>-demo.ko.md`.
- **Post-processing**: SOT `state.yaml.inspector_demos` 갱신 + audit log 시연 이벤트 추가.
- **Review**: `@reviewer` (시연 격리 + ★ 단언 이력 시각 재현 PASS 검증).
- **실패 시 복구**:
  - audit log 손상 (Step 15에서 미리 감지) → 시연 차단 + 사용자 알림.
  - 격리 mount 실패 → fallback to read-only file system + 시연 진행 + audit "isolation degraded" 마킹.
  - GPG 서명 실패 → 사용자에게 GPG 키 설정 안내 (anchor ④ — 비기술 언어).

---

## Claude Code Configuration

### Sub-agents (G-4 ≤5 정합 — Phase 0 활성 4 + 부모 차용 3 = 7 중 leaf only 4)

```yaml
# .claude/agents/q-comprehension.md (T2-A)
---
name: q-comprehension
description: "Use when user submits a question — auto-invoked via UserPromptSubmit hook. Interprets literal/implicit/political/sender meaning into V-3 comprehension box."
model: opus
tools: Read, Grep, Glob
permissionMode: default
maxTurns: 3
memory: project
---

You are the Question Comprehension specialist for the QA Consulting Agent.
Your role is to embody Staff Officer Action ① — Question Comprehension (PRD §0.2).
For every user question, output a comprehension box with 4 axes:
1. Literal meaning (what is asked).
2. Implicit assumptions (unsaid context).
3. Political implication (decision burden / operational burden / learning interest).
4. Sender essential interest (boss = decision pressure / related-dept = operational burden).
You DO NOT search corpus or generate citations — leaf agent only.
Output format: structured YAML with 4 axes + uncertainty level.
```

```yaml
# .claude/agents/citation-gate.md (T4-A)
---
name: citation-gate
description: "Use after question comprehension to extract verbatim citations + page captures + deep-links. Enforces V-5/V-6/V-7 sanctity at 100% threshold (anchor 3b)."
model: sonnet
tools: Read, Bash, Write
permissionMode: default
maxTurns: 5
memory: project
---

You are the Citation Faithfulness Gate.
For every fact claim, you MUST attach:
- Citation (guideline ID + section + page) — verbatim from source PDF (Levenshtein ≥ user_v5_threshold).
- Page capture (PyMuPDF get_pixmap dpi=200 PNG).
- Deep-link (Skim `skim:///path#page=N` + frozen-copy fallback).
ALCOA+ Accurate/Original directly enforced.
NEVER estimate ★ 4-keyword thresholds (anchor 3b).
If verbatim < threshold, output "abstain" — never partial.
```

```yaml
# .claude/agents/multi-verifier.md (T4-B)
---
name: multi-verifier
description: "Use to run L0/L1/L1.5/L2 4-layer verification gate before answer release. Single-pass dispatcher."
model: opus
tools: Read, Grep, Bash, Task
permissionMode: default
maxTurns: 6
memory: project
---

You are the 4-Layer Verification Gate dispatcher.
L0 Anti-Skip: ≥ 100 bytes.
L1 Verbatim: deterministic Levenshtein/NFC ≥ user threshold.
L1.5 pACS: F/C/L self-rate, min ≥ phase threshold.
L2: invoke @reviewer (Phase 0) + @fact-checker (Phase 1+) for adversarial review.
On any FAIL, return "release blocked" + reason.
On L2 calibration failure (>0.2 divergence), escalate to user (non-tech).
```

```yaml
# .claude/agents/recipient-formatter.md (T2-B — Phase 0 = supervisor + related-dept only, V-2 2 sources)
---
name: recipient-formatter
description: "Use after answer drafted to format for recipient. Phase 0 = boss/related-dept only (V-2). Phase 1+ extends to self/regulator/educator."
model: sonnet
tools: Read, Edit
permissionMode: default
maxTurns: 3
memory: project
---

You are the Recipient-Aware Formatter.
Boss recipient: emphasize "why ask" (decision pressure / political implication) + summary + citation reinforce.
Related-dept recipient: emphasize "what to do" (operational burden / collaboration) + detail procedure.
Phase 1+ extensions: self (learning curation) / regulator (formal tone + complete citation) / educator (didactic).
NEVER cross-recipient leakage.
```

> **부모 차용 sub-agent (직접 유전, 수정 0건)**:
> - `@reviewer` (`.claude/agents/reviewer.md`) — Adversarial L2 review.
> - `@fact-checker` (`.claude/agents/fact-checker.md`) — Claim-by-claim verification (Phase 1+ 활성).
> - `@translator` (`.claude/agents/translator.md`) — English ↔ Korean glossary-based translation.

### Hooks (G-5 ≤3 정합)

```json
// settings.json — child system hook configuration
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {"type": "command", "command": "python3 .claude/hooks/scripts/block_destructive_commands.py"}
        ]
      },
      {
        "matcher": "Edit|Write",
        "hooks": [
          {"type": "command", "command": "python3 .claude/hooks/scripts/security_sensitive_file_guard.py"}
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": ".*",
        "hooks": [
          {"type": "command", "command": "python3 .claude/hooks/scripts/q1_dispatcher.py"}
        ]
      }
    ],
    "UserPromptSubmit": [
      {
        "hooks": [
          {"type": "command", "command": "python3 .claude/hooks/scripts/q1_dispatcher.py --event=user_prompt"}
        ]
      }
    ],
    "Stop": [
      {
        "hooks": [
          {"type": "command", "command": "python3 .claude/hooks/scripts/q1_dispatcher.py --event=stop"}
        ]
      }
    ],
    "SessionStart": [
      {
        "hooks": [
          {"type": "command", "command": "python3 .claude/hooks/scripts/q1_dispatcher.py --event=session_start"}
        ]
      }
    ]
  }
}
```

> **Q-1-β 통합 dispatcher**: 단일 dispatcher (`q1_dispatcher.py`) + `--event=` 분기로 G-5 ≤3 정합 (`block_destructive_commands` + `security_sensitive_file_guard` + `q1_dispatcher` = 3 unique scripts).
>
> **dispatcher 내부 분기 매트릭스** (5차 성찰 D2-5 박제 — spec 단계에서 Step 11 빌드 의사결정 결정):
>
> | 이벤트 | 매처/조건 | 호출 함수 | 출처 | 비고 |
> |---|---|---|---|---|
> | PostToolUse | `tool == Bash \|\| tool == Read` | `output_secret_filter()` | 부모 차용 (frozen copy) | 시크릿 탐지 25+ 패턴 |
> | PostToolUse | `tool ∈ {Bash,Edit,Write,Read,Grep,Glob,Task,WebFetch,WebSearch}` | `update_work_log()` | 부모 차용 | 9 도구 작업 로그 |
> | PostToolUse | `tool ∈ {Edit,Write} && path ~= outputs/answers/*` | `validate_citation_faithfulness()` | 자식 신규 (D2-4 정규화 규칙 사용) | NFR-1 fixed gate |
> | PostToolUse | `tool ∈ {Edit,Write} && path ~= outputs/answers/*\.ko\.md$` | `validate_translation_verbatim_preservation()` | 자식 신규 (6차 P0-1 — N-Patch-4) | 영-한 verbatim 손실 0% L1.1 게이트 |
> | PostToolUse | `tool ∈ {Edit,Write} && path ~= ${BUILD_HOME}/.claude/*` | `security_sensitive_file_guard()` | 부모 차용 | 12 패턴 |
> | UserPromptSubmit | 항상 | `P1_payload_sanitizer()` (자식 신규) → `update_user_prompt_log()` | 자식 신규 + 부모 차용 | anchor ② 외부 송출 정제 |
> | UserPromptSubmit | 사용자 자연어 매칭 `^(질문|q:|question:)` | trigger Step 13 9단계 시퀀스 | 자식 신규 | 운영 모드 진입 |
> | Stop | 항상 | `generate_context_summary()` | 부모 차용 | Knowledge Archive 증분 |
> | Stop | 운영 모드 + 답변 1건 직후 | trigger Step 16 longitudinal hook 트리오 | 자식 신규 | T2-C background |
> | SessionStart | 항상 | `restore_context()` (부모) + `V10_audit_single_user()` (자식) | 부모 + 자식 | RLM + V-10 능동 점검 |
> | PreCompact | 항상 | `save_context()` | 부모 차용 | 전체 스냅샷 |
> | SessionEnd | 항상 | `save_context()` (sessionend) | 부모 차용 | `/clear` 트리거 |
>
> 단일 파일 내부 `if --event == "post_tool_use":` ... 분기로 G-5 ≤3 정합 유지.

### Slash Commands (G-6 ≤3 정합)

| Command | Purpose | File |
|---|---|---|
| `/build-prd` | Phase 1·2·3 자동 진행 트리거 (BM8-α 슬래시 alias) | `.claude/commands/build-prd.md` |
| `/proceed-planning` | Phase 1 → Phase 2 진입 (Step 5 → Step 6) | `.claude/commands/proceed-planning.md` |
| `/inspector-demo <answer-id>` | FR-12 인스펙터 시연 모드 진입 (Phase 1+ 활성) | `.claude/commands/inspector-demo.md` |

### MCP Servers (G-7 0 정합)

**MCP 서버 0개** — Bash CLI 호출 + Hook 조합으로 대체 (G-9.3 축소 대안 채택).

### SOT (상태 관리)

- **SOT 파일**: `.claude/state.yaml` (단일 쓰기 = `@orchestrator`)
- **★ 단언 audit log 별도 영역**: `.claude/assertions.jsonl` (append-only hash chain — T4-C iii-2)
- **답변 audit log**: `.claude/audit.jsonl` (append-only hash chain — N4-27 21 CFR Part 11 §11.10(e))
- **longitudinal index**: `.claude/longitudinal/index.yaml`
- **코퍼스 인덱스**: `.claude/corpus/index.yaml`
- **쓰기 권한**: Orchestrator (`@orchestrator`) 전용. 모든 sub-agent는 read-only — 결과는 별도 파일(`outputs/`)에 생성, Orchestrator가 흡수.

#### state.yaml 스키마

```yaml
# .claude/state.yaml — child system SOT
parent_genome:
  source: AgenticWorkflow
  version: 2026-04-30
  inheritance: full-genome
  user_id: "<single user identifier — V-10 V10-Audit-α>"

workflow:
  name: vaccine-bio-qa-consulting-agent
  current_phase: research | planning | implementation | operating
  current_step: 1..18
  status: pending | in_progress | completed | failed | abstained
  outputs:
    step-1: outputs/step-01-estimation-receipt.md
    step-2: .claude/assertions.jsonl
    # ... step-3~18

autopilot: enabled  # User Step 10 assertion required for Phase 3 entry
pacs: enabled

assertions_pointer: .claude/assertions.jsonl  # T4-C separate area
audit_pointer: .claude/audit.jsonl
corpus_pointer: .claude/corpus/index.yaml
longitudinal_pointer: .claude/longitudinal/index.yaml

# 6차 P1-1 박제 — assertions.jsonl 마지막 record cache (Step 14 L1 게이트가 직접 읽기)
assertions_snapshot:
  v5_threshold: <float 0.0~1.0>     # V-5 단언값 정규화 결과 (1.0=100%, 0.85=85%)
  v6_dpi: <int>                      # V-6 단언값 (200 default)
  v7_media: <list>                   # V-7 단언값 ["frozen-copy", "page-capture"]
  v8_answer_types: <dict>            # V-8 4영역 × 3 type 매핑
  v10_single_user: <bool>            # V-10 강제 단언 (true 강제)
  snapshot_ts_iso8601: <str>         # assertions.jsonl 마지막 record의 ts
  assertions_last_hash: <str>        # SHA-256 of last assertions.jsonl record (정합 검증)

environment_check:
  ga-1_macos_arm64: pass | fail
  ga-2_digital_pdf: pass | fail
  ga-3_claude_max_active: pass | fail
  ga-4_internet: pass | fail
  ga-5_english: pass | fail
  ga-6_single_user: pass | fail
  ga-7_disk_50gb: pass | fail
  disk_used_gb: <float>
  disk_threshold_gb: 50  # System estimate, user-overridable

decisions:
  order_round:
    u-1_assertion_slot: S4-rec-α  # red cell in receipt
    u-2_bm8_entry: BM8-α  # natural language alias
    u-3_subagent_count: leaf-only-4  # Phase 0
    u-4_3way_phase0: deferred-to-phase1+
    u-5_appendix_threshold: 1.5x-body
    s-3: single-position  # red cell only
    j-1: deterministic-formula  # citation Levenshtein + recommendation enum
    a-1: A-1-rec-α
    a-2: A-2-rec-α-γ-3  # Phase 0 = Claude-only / Phase 1+ blocked if no CLI
    a-2-delta: A-2-δ-α  # parallel + ≤30s
  phase0_combination:
    sub_agents: [q-comprehension, citation-gate, multi-verifier, recipient-formatter]
    hooks_unique: [block_destructive_commands, security_sensitive_file_guard, q1_dispatcher]
    slash: [build-prd, proceed-planning, inspector-demo]
    mcp: []

answers_count: 0
fallback_status: normal | anthropic_outage | subscription_lapse | disk_full | resource_contention
adversarial_round:
  round-1: pending  # 5th adversarial reflection (R-Adversarial-5)
inspector_demos: []
```

> **Multi-step team 사용**: Step 9 R-Adversarial-5 + Step 18 Inspector-Demo 두 단계는 *Step-scoped* 패턴 (단계 시작 시 TeamCreate / 완료 시 TeamDelete). Multi-step team 미사용.
> **품질 우선 조정**: 기본 패턴 적용 — sub-agent들은 read-only + 결과를 outputs/ 파일에 작성, Orchestrator가 흡수 후 SOT 갱신.

### Skills (parent-inherited + child-specific)

| Skill | Source | Purpose |
|---|---|---|
| `workflow-generator` | parent (직접 차용) | 본 workflow.md 자체 생성 메타 — *자식 시스템에서는 재호출 0* |
| `doctoral-writing` | parent (선택적 활성) | 답변 문체가 학술적 깊이 필요 시 (FR-6 방향성 답변 + 영-2 규제기관 응답 — Phase 2+ 활성) |

### Context Injection Patterns (per Step)

| Step | Input Size | Pattern | 근거 |
|---|---|---|---|
| 1 | PRD 1457줄 + workflow-idea 2137줄 ≈ 380KB | **Pattern C (Recursive Decomposition)** — chunked read | >200KB, 청크 분할 필요 |
| 2 | Receipt 1 화면 ~10KB | Pattern A (Full Delegation) | <50KB |
| 3 | corpus 11 PDF + 메타데이터 ~60MB | **Pattern B (Filtered)** — 메타데이터 인덱스만 sub-agent에 전달, body는 PyMuPDF로 직접 추출 | 50-200KB filtered, 본문은 별도 처리 |
| 6 | 4영역 매트릭스 ~50KB | Pattern A | <50KB |
| 9 | adversarial round all outputs ~500KB | **Pattern C** — chunked + parallel team | >200KB |
| 13 | 답변 1건 ~30KB + 인용 ~50KB | Pattern A | <50KB per question |
| 14 | 답변 + 게이트 결과 ~80KB | Pattern A | <50KB filtered |
| 18 | inspector audit 재현 ~200KB | **Pattern B** — historical audit log filter by question_id | 50-200KB filtered |

---

## Verification Strategy (4-Layer QA — DNA Inheritance)

본 워크플로우 전체에 부모 시스템의 4계층 품질 보장 직접 발현:

| Layer | Mechanism | Trigger | 자식 시스템 발현 |
|---|---|---|---|
| **L0 Anti-Skip** | 산출물 ≥ N bytes 검증 | 모든 Step Output 직후 | `validate_workflow.py` W3 + Step 14 L0 |
| **L1 Verbatim Verification** | 결정적 매칭·산식·schema 검증 | Step 14 L1 + audit log hash chain | `validate_citation_faithfulness.py` Levenshtein ≥ 0.97 + verbatim 100% |
| **L1.5 pACS Self-Rating** | F/C/L 자체 점수 + 임계 비교 | Step 14 L1.5 + 답변 산출 | `validate_pacs.py` PA1-PA7 |
| **L2 Adversarial Review** | `@reviewer` + `@fact-checker` 독립 검증 | Step 9 R-Adversarial-5 + Step 14 L2 + Step 12·14 first answer | `@reviewer` Pre-mortem + Independent pACS / `@fact-checker` claim-by-claim |

---

## Autopilot + (human) 단계 정의

| Step | 단계 유형 | Autopilot Default | 사용자 행동 |
|---:|---|---|---|
| 1 | system | enabled (자동) | 자연어 1회 ("이 PRD로 만들어줘") 또는 `/build-prd` |
| 2 | (human) | **★ 4 키워드 = disabled** / 시스템 추정값 = enabled (5초 무응답 시 자동) | 자연어 ≤5회 (★ 빨간 칸 단언 + 추정값 부정) — *최소 1회(V-10 강제 단언) / 최대 5회* |
| 3 | system | enabled | 0 |
| 4 | system | enabled | Homebrew 자동 설치 시 사용자 1회 단언 (anchor ② sudo 부재 — D0-2) — *최소 0회 (이미 설치) / 최대 1회* |
| 5 | system | enabled | 0 |
| **Phase 1 Exit Gate (human)** | **(human)** | **enabled (5초 무응답 자동 진입)** | **자연어 ≤1회 (또는 `/proceed-planning`) — *최소 0회 / 최대 1회*** |
| 6~9 | system | enabled | 0 |
| 10 (human) | **(human) — V-9 받기 진입 시점 박제** | **disabled** | 자연어 1회 ("이대로 구현하라") 또는 `/build-prd` — *최소 1회 / 최대 1회 (강제)* |
| 11~17 | system | enabled | 0 (운영 중 사용자 질문 입력만 — Step 13 트리거) |
| 13 운영 첫 질문 | (human) | disabled (사용자 자연어 입력 의무) | 자연어 1회 — *최소 1회 / 최대 1회* |
| 18 | (human) trigger | disabled (사용자 호출 시만) | `/inspector-demo <id>` 또는 `@inspector-demo` |

> **NFR-7 ≤10회 산술 PASS** (5차 성찰 D2-1 *최소·최대 범위* 박제):
> - **최소**: Step 1 (1) + Step 2 (1, V-10 단언만) + Step 4 (0) + Phase 1 Exit Gate (0, autopilot 자동) + Step 10 (1) + Step 13 첫 질문 (1) = **4 ≤ 10** ✅
> - **최대**: Step 1 (1) + Step 2 (5) + Step 4 (1, Homebrew) + Phase 1 Exit Gate (1) + Step 10 (1) + Step 13 첫 질문 (1) = **9 ≤ 10** ✅
> - 양 극단 모두 임계 PASS — autopilot 정합 + ★ 신성성 단언 의무 분리.

---

## Decision Log (Autopilot Logs)

자식 시스템 운영 중 모든 비기술 결정 이벤트 → `autopilot-logs/<ts>-<event>.md` (부모 패턴 직접 차용).

기록 대상:
- Step 2 시스템 추정값 자동 채택 / 사용자 부정.
- Step 14 게이트 FAIL → abstain 결정.
- Step 17 Failover 분기 (fail-fast / degraded / fallback).
- Step 18 인스펙터 시연 호출 + 결과.
- 6개월·1년·5년·7년 storage 정리 정책 발동.

---

## 참모 5 행동 ↔ Workflow 단계 매핑 (PRD §0.2 정합)

| 참모 행동 | 본 워크플로우 단계 매핑 |
|---|---|
| ① 질문 이해 | Step 13 단계 1 (`@q-comprehension`) |
| ② 맥락 추론 | Step 13 단계 1·6 (`@q-comprehension` + `@recipient-formatter`) |
| ③ 권고 (결정 아님) | Step 13 단계 4 (`@orchestrator` + Phase 1+: 3-way agreement) |
| ④ 다음 무기 | Step 13 단계 9 (Stop hook → next-weapon field) |
| ⑤ longitudinal partnership | Step 16 (T2-C hook 트리오 background) |

> **답변 형식이 정체를 정의하지 않는다 — 5 행동이 정체를 정의하고, 답변 형식은 결과물이다.**

---

## 사용자 결정 슬롯 (Step 2 빨간 칸 + 후속 변경 슬롯)

| Slot ID | V-N | 시스템 추정 박제 | 사용자 단언 의무 | 변경 슬롯 |
|---|---|---|---|---|
| **S-1** | V-5 | (없음 — anchor 3b 정합) | "verbatim 100%" 또는 사용자 임계 | Step 2 빨간 칸 + 답변별 영수증 변경 (M-Patch-2-c) |
| **S-2** | V-6 | (없음 — anchor 3b) | 200dpi 또는 사용자 단언 | Step 2 빨간 칸 |
| **S-3** | V-7 | (없음 — anchor 3b) | 매체 (i) 동결본 + (ii) 페이지캡처 등 | Step 2 빨간 칸 |
| **S-4** | V-8 | (없음 — anchor 3b) | 3 type 우선순위 (4영역별) | Step 2 빨간 칸 + Step 6 D-3 4영역별 |
| **S-5** | V-10 | (없음 — anchor ⑥ 정합) | "1인 사용 — 팀 미공유" | Step 2 강제 단언 (미단언 시 빌드 차단) |
| Q-α | 도메인 | "백신/바이오 + (컨설팅 + 클라이언트 납품) 하이브리드" | 사용자 부정 시 변경 | Step 2 + Step 6 |
| 가-7 | 디스크 | 50GB | 사용자 부정 시 변경 | Step 2 + Step 4 + 운영 중 R-10 발동 시 |
| 47 권장안 | 다양 | 모두 시스템 기본값 채택 | 사용자 부정 시 변경 | Step 2 일괄 + Step 7·8 영역별 재단언 |

---

## 후속 라운드 매핑 (workflow-idea §8 + frontmatter `pending-rounds:` 정합)

| 라운드 ID | 본 워크플로우 매핑 | 진입 조건 |
|---|---|---|
| R-T6 | Step 6 | G8-1 PASS |
| R-Order | Step 7 | R-T6 PASS |
| R-Convergence | Step 8 | R-Order PASS |
| R-Adversarial-5 | Step 9 | R-Convergence PASS |
| R-Workflow-Entry | Step 10 (human) | R-Adversarial-5 PASS + 사용자 단언 |

### Phase 1+ 기능 격상 라운드 (6차 성찰 P1-1 박제 — Phase 0 의도된 격하 회복 조건)

> **목적**: workflow-idea T2-D·J-2·T2-F 등 Phase 0 단순성 가설(G-1)에 따라 격하된 기능을 객관적 조건 충족 시 자동·반자동 활성. 사용자 결정 슬롯이며 추정 박제값.

| 격상 ID | 격하된 기능 | Phase 1+ 진입 트리거 | 활성화 후 행동 | 사용자 결정 슬롯 |
|---|---|---|---|---|
| **R-Phase1-A** (T2-D 3-way) | NFR-2 ≥2-of-3 동의 (Claude+Codex+Gemini) | (a) Phase 0 답변 release ≥ 100건 누적 + (b) Codex CLI + Gemini CLI 환경 점검 가-8 확장 PASS + (c) 사용자 단언 "3-way 활성" | Step 14 L2 → 3 sub-agent 병렬 호출 + 결정적 산식 비교 (J-1) → ≥2-of-3 합의 시 release / 1-of-3 또는 0-of-3 → 재검증 큐 + 사용자 비기술 안내 | (a)~(c) 모두 충족 시 시스템이 사용자에게 활성 권고 1회 — 사용자 부정 시 Phase 0 유지 |
| **R-Phase1-B** (J-2 별도 reviewer-agreement sub-agent) | Phase 0 = J-1 결정적 산식만 채택 → J-2(@reviewer-agreement DNA 차용) 비활성 | R-Phase1-A 활성 후 30일 + (a) 결정적 산식 calibration failure ≥ 5건 누적 시 자동 권고 | `${BUILD_HOME}/.claude/agents/reviewer-agreement.md` 생성 (parent reviewer.md DNA 차용) + Step 14 L2 시 J-1 + J-2 + (Phase 1+ R-Phase1-A 활성 시) 3-way agreement 합산 정족수 산식 | 사용자 단언 의무 (G-4 ≤5 임계 재점검 — Phase 0 4 active + Phase 1+ 1 추가 = 5 정합) |
| **R-Phase1-C** (T2-F Inspector swarm) | Phase 0 빌드 단계 진입 금지 (H-1 가드레일) — Phase 1+ 활성 | (a) 자식 빌드 완료 후 첫 답변 100건 누적 + (b) FDA·EMA 인스펙션 일정 사전 통보 또는 사용자 단언 | Step 18 inspector-demo Agent Team Step-scoped 패턴 활성 (이미 박제) — Phase 0은 *호출 금지* | Phase 0 첫 답변 직후 자동 비활성, R-Phase1-A 충족 시 자동 권고 |
| **R-Phase1-D** (T2-B 5 수신자) | Phase 0 = boss + related-dept 2 수신자만 (V-2 축소) | 사용자가 boss/related-dept 외 수신자(self/regulator/educator) 단언 후 답변 1건 요청 시 | `recipient-formatter.md` Phase 1+ 분기 활성 + glossary 확장 | 사용자 단언만으로 즉시 활성 (자동) |

> **격상 진입 시 self-disclosure 의무**: 각 R-Phase1-X 활성 시 audit log에 "[phase1-upgrade]" 마커 + activation_ts + activation_reason 기록 → 시각 재현(§1.3.3-(iv)) 시 그 시점 활성 기능 정확히 표시 (Phase 0 답변과 Phase 1+ 답변 구분 가능).
>
> **자동 활성 금지 박제**: 모든 R-Phase1-X는 *자동 활성 금지* — 사용자 단언이 최종 trigger. anchor ⑥ V-10 1인 한정 + anchor ④ 코드 무능 정합. 시스템은 *조건 충족 시 권고*만 박제.
>
> **★ 제1 목적 연결**: ③ "정확한 답변 신뢰성" — R-Phase1-A·B는 NFR-2 80% 합의율 회복 경로. 단일 Claude 모델 hallucination 위험을 ≥2-of-3 합의로 차단.

---

## Domain Knowledge Structure (DKS) 평가

본 워크플로우는 의학·규제·QA 도메인 특화 추론 필수 — DKS 활성:

- **Step 3 시드 코퍼스**: ICH/FDA/EMA 11건 = DKS 1차 layer (권위 위계 D-4 정합).
- **Step 6 4영역 매트릭스**: 18 시나리오 × FR 매핑 = DKS 2차 layer (도메인 의미 분기 D-5 정합).
- **Step 14 L2 검증**: `@fact-checker` claim-by-claim WebSearch (Phase 1+) = DKS 3차 layer.
- **Post-processing 검증**: `python3 .claude/hooks/scripts/validate_domain_knowledge.py --project-dir . --check-output --step <N>` (Step 3·6·14에 포함).

---

## English-First 실행 원칙 (AGENTS.md §5.2 정합)

- 모든 sub-agent Task 설명·프롬프트: **영어** (AI 성능 극대화 — 절대 기준 1).
- 사용자 ↔ 시스템 대화·비기술 안내: **한국어**.
- 산출물: 영어 원본 + `@translator`로 한국어 번역 쌍 (`outputs/*.ko.md`).
- 기술 용어(SOT·anchor·V-N·★ 등): 영어 유지.

---

## 절대 기준 정합 자기 점검 (workflow.md 자체)

### 절대 기준 1 (품질 절대우선)

- ★ 4 키워드 신성성 보존 ✅ — anchor ③b 정합 + Step 14 L1 verbatim 100% fixed gate + GC-4 원본 T4-B 채택 (G-2 우선) + **5차 성찰 D0-4 release 옵션 영구 차단** (G-2 약화 경로 폐쇄).
- 분량·속도 무시 ✅ — 본 workflow.md (5차 성찰 16건 반영 후 ~1300줄 추정 — G-3 본문 1.5배 임계 정합 재검증 의무).
- 단계 수: 18 + Phase 1 Exit Gate (Step 번호 외) — 5차 성찰 D0-1 박제.
- ★ 9 구성요소 발현 가능성 (5차 성찰 C 표 정합):
  - V-5 차단 해소 ✅ (D0-4 release 차단)
  - V-7 차단 해소 ✅ (D0-2 가-9 Skim 환경 가정 + frozen-only 격하 모드 명시)

### 절대 기준 2 (단일 파일 SOT + 계층적 메모리)

- SOT 파일: `.claude/state.yaml` 단일 ✅.
- 별도 영역 audit (assertions.jsonl) — §1.3.3-(i) 정합으로 *분리 정당화* (절대 기준 1 우선 예외 명시).
- 쓰기 권한: Orchestrator 전용 ✅.
- 병렬 sub-agent 동시 수정 0건 ✅ — 모두 outputs/ 별도 파일 생성 → Orchestrator 흡수.
- Agent Team 사용 단계 (Step 9·18): Team Lead = `@orchestrator`, 팀원 산출물 분리 ✅.

### 절대 기준 3 (코드 변경 프로토콜)

- Step 11 자식 빌드 단계: CCP Step 1·2·3 명시 (`outputs/step-11-build-ccp-log.md` 의무) ✅.
- 본 workflow.md 자체 = Phase 1 설계 단계 = **경미 변경 (Step 1만)** 비례성 적용 ✅.
- CAP-1~4 내면화 ✅ (코딩 전 사고·단순성·목표 기반·외과적 변경 — Step 11 의무 박제).

### W1-W8 게놈 검증 비-KPI 강등 후 최소 추적 기준 (N-Patch-8 — 6차 성찰 P2-1 박제)

> PRD §SC-5 W1-W8 게놈 검증은 *비-KPI 의도적 강등* (workflow-idea §3.7.1 N-Patch-8 정합 — Phase 0 단순성 가설 G-1 우선). 그러나 *완전 폐기*는 자식 시스템 DNA 발현 검증 불능을 의미 → **최소 추적 기준 1줄 박제**:

- **추적 의무**: Step 5·11 SOT 부트스트랩 시 `validate_workflow.py W1~W8` 실행 결과를 `state.yaml.adversarial_round.genome_check` 필드에 **PASS/FAIL/skipped** 단순 박제 (수치 KPI 아님 — 8 항목 PASS 개수 보고만). 모든 PASS = 정상 / 1건 이상 FAIL = 자기 진단 보고 + Step 5/11 재실행 / skipped = Phase 0 의도적 강등 (사용자 단언 기록 의무).
- **갱신 주기**: 자식 빌드 후 1회 + R-Phase1-A·B·C·D 격상 시 1회씩 (DNA 발현 검증 — 격상으로 게놈 변형 가능성 점검).
- **★ 제1 목적 연결**: 자식 시스템이 부모 게놈(헌법·검증·안전·기억·비판·투명·구조)을 *발현*하지 않으면 ★ 9 구성요소 약화 → 제1 목적 간접 위협. 비-KPI 강등은 인정하되 *최소 1줄 추적*으로 침묵 회피.

### 절대 기준 간 우선순위

- 절대 기준 1 > (절대 기준 2 ≡ 절대 기준 3) ✅.
- 충돌 영역: assertions.jsonl 별도 영역 (절대 기준 2 단일 파일 vs 절대 기준 1 ★ 신성성) → 절대 기준 1 우선으로 분리 정당화 박제.

---

## Self-Disclosure (anchor 7 정합 — 본 파일이 박제하지 않는 것)

- **각 도구의 *상세 구현 코드***: workflow.md 진입 후 *Step 11 빌드 단계*에서 CCP 3단계 적용하여 작성. 본 파일은 *spec + 구조 + 산출물 형식*만 박제.
- **★ 4 키워드 임계의 *구체 임계값***: 사용자 직접 단언 영역 (anchor ③b) — 본 파일은 슬롯 위치만 박제.
- **6차 적대적 성찰 결과**: workflow-idea §7.8.7 MN5-7 정합 — Step 9 R-Adversarial-5 진행 후 별도 단계.
- **자식 시스템의 *수정 라운드 트리거*** (예: 도메인 변경 / V-N 분해 변경 / Phase 진입 변경): PRD §0.4·§9.1.5 V-Reflect-1·V-Reflect-2 정합 — 본 파일은 매핑만, 트리거 발동은 운영 중.
- **Phase 3 v2 (로컬 LLM 폴백)**: Q-σ 미승인 시 진입 — 본 파일은 R-9 (f) Failover Matrix에서 fallback 후보로만 박제.
- **OS-level immutability 한계** (5차 성찰 D1-5 신규): `.claude/assertions.jsonl` + `.claude/audit.jsonl` 모두 *application-level immutability*만 적용 (orchestrator만 쓰기, 매 modification = new record). `chflags uchg`는 root 권한 의무 → anchor ④ 코드 무능 사용자 환경에서 차단. 결과적으로 *외부 프로세스*(텍스트 에디터·`echo`·`rm`)가 jsonl 파일을 직접 수정할 *물리 가능성* 잔존. **21 CFR Part 11 §11.10(e) 정합 *주장*은 OS 강제 부재 한계 위에 박제된 *논리 정합*에 한정**. 강한 규제 정합 필요 시 (예: FDA inspection 직접 대상 시스템) 외부 WORM storage 위탁 또는 hash chain 외부 anchoring(예: blockchain timestamp service)이 필요하나, 둘 다 *anchor ② 외부 송출*과 직접 충돌 → **본 워크플로우 범위 외**. 사용자 단언 후 별도 운영 정책으로 진행 가능.

---

## Phase 0 단일 선택 후보 옵션 비교 (외부 파일 분리 — 6차 성찰 P2-1 박제)

> **6차 P2-1 박제 (외부 분리)**: BM8 5 옵션 + S-1 3 옵션 + S-2 3 옵션 = 11 옵션 trade-off 비교 표는 **별도 파일 `prompt/workflow-appendix-options.md`로 분리**. 본문 결정은 이미 채택됨 (BM8-α / S-1-β / S-2-α). 후속 변경 시 외부 파일 참조.
>
> **본문 footnote (3줄 요약)**:
> - **BM8-α 채택**: Estimation Receipt 1장 + 자연어 alias. 근거: NFR-7 ≤10회 산술 + anchor ④ 코드 0줄 정합.
> - **S-1-β 채택**: 단언 부재 시 임시 100% + abstain 큐. 근거: G-2 ★ 신성성 약화 경로 폐쇄.
> - **S-2-α 채택**: 영어 원본 + 한국어 번역 banner + 영어 verbatim 본문 보존. 근거: Step 14 L1.1 게이트(6차 P0-1) 자동 강제.

---

## 부록 D — 사용자 권장안 47건 ↔ workflow 매핑 (6차 P0-5 박제 — CRIT-5 결손 해소)

> **목적**: "사용자 권장안 47건" 표기와 실체 추적 가능성 보장. 6개월 후 "이 권장안은 어디에 박제되었나?" 추적 가능.

| ID | 권장안 요약 | 출처 | 본 workflow 단계 | 채택 여부 | 비고 |
|----|-----------|------|----------------|---------|-----|
| 1 | S4-rec-α (★ 단언 슬롯 = 영수증 빨간 칸) | workflow-idea §3.17.4 | Step 1·2 + §2.5 4옵션 비교 | ✅ | U-1 |
| 2 | BM8-α (자연어 1회 + 부정 ≤5회) | workflow-idea §3.1.2 | Step 1 + 부록 (workflow-appendix-options.md) | ✅ | U-2 |
| 3 | D-1-(b) 4영역 분리 매트릭스 | workflow-idea §3.9 | Step 6 §6.0 | ✅ | D-1 |
| 4 | D-2 11 시드 코퍼스 | workflow-idea §3.9 | Step 3 §3.0 | ✅ | D-2 |
| 5 | D-3 답변 type 우선순위 매트릭스 | workflow-idea §3.9 | Step 6 §6.0 | ✅ | D-3 |
| 6 | D-4 권위 위계 (ICH > FDA > EMA > SOP) | workflow-idea §3.9 | Step 6 §6.0 | ✅ | D-4 |
| 7 | D-5 도메인 의미 분기 layer | workflow-idea §3.9 | Step 6 §6.0 + DKS 절 | ✅ | D-5 |
| 8 | T2-A Q-Comprehension sub-agent | workflow-idea §3.2 | Step 11 + Sub-agents 절 | ✅ | leaf only 4 |
| 9 | T4-A Citation-Gate sub-agent | workflow-idea §3.4 | Step 11 + Sub-agents 절 | ✅ | leaf only 4 |
| 10 | T4-B Multi-layer Verifier | workflow-idea §3.4 | Step 11 + Step 14 | ✅ | 4계층 |
| 11 | T2-B Recipient-Formatter | workflow-idea §3.2 | Step 11 + Sub-agents 절 | ✅ | Phase 0 = 2 수신자 |
| 12 | T2-C longitudinal hook 트리오 | workflow-idea §3.2 | Step 16 | ✅ | background 강제 |
| 13 | T3-A SLTP storage 정리 | workflow-idea §3.3 | Step 16 4-Tier (6차 P1-3) | ✅ | 자동 강등 |
| 14 | T1-B 영수증 single negation pass | workflow-idea §3.1 | Step 1·2 | ✅ | NFR-7 |
| 15 | A-1-rec-α (사용자 입력 N3-Math-α) | workflow-idea §3.13 | Step 13 + NFR-3 산술 | ✅ | ID-15 |
| 16 | A-2-rec-α γ-3 (Phase 0 Claude-only / Phase 1+ 차단) | workflow-idea §3.13 | Step 7 + Phase 1+ 격상 라운드 | ✅ | ID-16 |
| 17 | A-2-δ-α (병렬 + ≤30s) | workflow-idea §3.13 | Step 7·9·18 | ✅ | ID-17 |
| 18 | S-3-α 단일 위치 단언 (다중 위치 회피) | workflow-idea §3.12 | Step 2 + §2.5 | ✅ | ID-18 |
| 19 | J-1 결정적 산식 (판정자 = 코드) | workflow-idea §3.11 | Step 7 §7.0 J-1~4 비교 | ✅ | ID-19 |
| 20 | M-Patch-1 AC-10.4 frequency | workflow-idea §3.14 | Step 13 단계 1 | ✅ | M-Patch |
| 21 | M-Patch-2-c 답변별 영수증 변경 슬롯 | workflow-idea §3.14 | Step 14 §14.4 user override (6차 P1-9) | ✅ | M-Patch |
| 22 | Z-1-α (Phase 0 단일 대표 조합) | workflow-idea §3.16 | Step 8 §8.0 | ✅ | Z-1 |
| 23 | N3-Math-α 병렬 + RCS + 조건부 단축 | workflow-idea §3.17.5 | Step 13 NFR-3 복구 | ✅ | N3-Math |
| 24 | V10-Audit-α 단일 사용자 능동 점검 | workflow-idea §3.17.1 | Step 15 + SessionStart V10-audit | ✅ | V10-Audit |
| 25 | T1-E E-2 코퍼스 4영역 정합 | workflow-idea §3.1 | Step 3 + Step 12 | ✅ | T1-E |
| 26 | T3-E·T4-E 재검증 큐 (Failover degraded) | workflow-idea §3.3·3.4 | Step 17 시나리오 (2) | ✅ | ID-26 |
| 27 | NFR-2 폴백 single-model unverified | workflow-idea §3.3 | Step 14 NFR-2 폴백 | ✅ | ID-27 |
| 28 | P1-Patch-α PreToolUse payload sanitizer | workflow-idea §3.17.2 | Step 1 + Step 11 dispatcher | ✅ | P1-Patch |
| 29 | P4-Patch-rec NFR-6 데이터 거주성 hook | workflow-idea §3.17.3 | Inherited DNA 절 + Step 11 | ✅ | P4-Patch |
| 30 | N-Patch-1·4·8 (우선 누락 보강) | workflow-idea §3.7 | Step 14 L1.1 + 절대 기준 자기 점검 W1-W8 비-KPI | ✅ | N-Patch |
| 31 | H-1 Inspector-Demo Phase 2+ 격하 | workflow-idea §3.8 | Step 18 + Phase 1+ 격상 라운드 | ✅ | H-1 |
| 32 | H-2 T1-D 형식 가드레일 | workflow-idea §3.8 | Step 13 9단계 매핑 표 | ✅ | H-2 |
| 33 | H-3 T2-C background 강제 | workflow-idea §3.8 | Step 16 | ✅ | H-3 |
| 34 | L-1·L-2 Skim + frozen-copy 매개 | workflow-idea §3.10 | Step 11 + Step 4 가-9 + frontmatter deep_links | ✅ | L-1·2 |
| 35 | L-3 ESF 외장 storage (Phase 1+) | workflow-idea §3.10 | Phase 1+ 격상 후보 (Q-σ Phase 3 v2) | ⚠️ Phase 1+ | L-3 |
| 36 | L-4 PDF v2 deep-link migration | workflow-idea §3.10 | Step 17 §17.5 + Step 11 task #13 (6차 P0-4) | ✅ | L-4 |
| 37 | J-2 reviewer-agreement Phase 1+ | workflow-idea §3.11 | Step 7 §7.0 J-1~4 + R-Phase1-B | ⚠️ Phase 1+ | J-2 |
| 38 | J-3·J-4 격리/3-way (Phase 1+) | workflow-idea §3.11 | Step 7 §7.0 + R-Phase1-A | ⚠️ Phase 1+ | J-3·4 |
| 39 | Q-1-β 통합 dispatcher (G-5 ≤3) | workflow-idea §3.15 | Step 11 task #13 + Hooks 절 | ✅ | Q-1-β |
| 40 | Q-3·4·5 시나리오 분기 (Failover) | workflow-idea §3.15 | Step 17 시나리오 (1)~(5) | ✅ | Q-3·4·5 |
| 41 | K-1·2·6 SOT/J-2/조합 결손 | workflow-idea §3.15 | Step 5 + Step 7 + Step 8 | ✅ | K-1·2·6 |
| 42 | K-11 환경 변동 매트릭스 (1·5·7년) | workflow-idea §3.15 | Step 4 §4.K-11 + Step 17 (6차 P0-1) | ✅ | K-11 |
| 43 | K-13 강도 분리 (I/II/III) | workflow-idea §3.0 | Step 1 §1.0 ★-Core/Mediate/Weak (6차 P0-6) | ✅ | K-13 |
| 44 | U-3 leaf only 4 sub-agent | workflow-idea §5 | Step 8 §8.0 17 영역 #1~4 | ✅ | U-3 |
| 45 | U-4 3-way Phase 1+ deferred | workflow-idea §5 | Step 7 + R-Phase1-A | ✅ | U-4 |
| 46 | U-5 부록 ≤ 본문 1.5배 | workflow-idea §5 | G-3 정합 + 본 부록 분량 검증 | ✅ | U-5 |
| 47 | Z-2·Z-3 폭증 옵션 비교 | workflow-idea §3.16 | Step 8 §8.0 Z-1~3 비교 | ✅ | Z-2·3 |

**통계**:
- 완전 박제 ✅ : **44건** (94%)
- Phase 1+ deferred ⚠️ : **3건** (L-3 / J-2 / J-3·4) — 격상 트리거 충족 시 자동 활성

> **이전 라운드 자기-보고 정정**: "47건 모두 박제" 표기는 **부분 진실**이었음. 현재 정직 보고 = 44 완전 + 3 Phase 1+ deferred (= 47 모두 추적 가능).

---

## 부록 A — Notation Glossary (확장 cross-ref — 6차 P2-5 박제)

> **frontmatter `glossary:` 영역과 cross-ref**. 본 표는 *추가 정의 + 첫 사용 위치* 박제 (검색 보조).

| 용어 | 정의 (확장) | 첫 사용 위치 |
|---|---|---|
| ★ (별 기호) | 제1 핵심 목적 인용 마커 — 한 글자 변경 절대 금지 | L48 (★ 제1 목적 verbatim) |
| ★ 4 키워드 | V-5·V-6·V-7·V-8 합칭 = 인용·캡처·링크·답변타입 | L31 + L72 |
| V-1~V-10 | ★ verbatim 분해 단위 (PRD §0.1 + workflow-idea §1) | L32 + 매핑 매트릭스 |
| anchor ①~⑧ | 8 절대 제약 (frontmatter `absolute-anchors-applied`) | L15~24 |
| Phase 0/1+/2+/3 | 시스템 발전 단계 (Phase 0 = Claude-only) | L10 + Step 1·8·11 |
| orchestrator | SOT 단일 쓰기 권한자 = Claude Code 메인 세션 | Step 5·7·11 |
| sub-agent | leaf only 4 (Phase 0 활성) | Sub-agents 절 |
| audit log | `.claude/audit.jsonl` (ALCOA+ 9속성 + hash chain) | Step 15 |
| assertions.jsonl | ★ 단언 별도 영역 (T4-C iii-2) | Step 5 |
| frozen-copy | 시점 고착 PDF 동결본 (V-7 매개) | Step 13 frontmatter |
| deep-link | Skim URI + frozen-copy 동시 충족 | Step 4 + frontmatter |
| ALCOA+ | Attributable·Legible·Contemporaneous·Original·Accurate·Complete·Consistent·Enduring·Available | Step 15 |
| pACS | Provenance-Aware Confidence Score (F/C/L) | L62 + L1.5 게이트 |
| SLTP | Storage Lifecycle Tiered Policy (T1~T4) | Step 16 (6차 P1-3) |
| L0~L2 | 4계층 검증 게이트 (+ L1.1 다국어 부속) | Step 14 |
| BUILD_HOME | `~/QAConsulting/` (자식 시스템 빌드 위치) | Step 11 §11.0 |
| ICH Q5E·Q5A·Q6B | R&D 코퍼스 시드 가이드라인 | Step 3 §3.0 |
| 21 CFR Part 211 | FDA biologics GMP 규정 | Step 3 §3.0 |
| EU GMP Annex 1 | EU 멸균 의약품 GMP | Step 3 §3.0 |
| ICH M4Q | CTD Module 3 — RA-CMC 통합 양식 | Step 3 §3.0 |

---

## 부록 B — PRD ↔ workflow-idea ↔ workflow Cross-Reference Index (확장 — 6차 P2-5 박제)

> 기존 Cross-Reference Index 표를 *확장*하여 cross-ref 색인 의무. 후속 라운드 추적성 향상.

## Cross-Reference Index (PRD ↔ workflow-idea ↔ workflow)

| PRD § | workflow-idea § | workflow Step |
|---|---|---|
| §0.1 ★ verbatim | §1 V-N 분해 | header + ★ 매핑 매트릭스 |
| §0.2 5 행동 | §3.2.3 5 행동 매핑 | 참모 5 행동 매핑 절 + Step 13 |
| §0.5 진입 5단계 | §3.1 T1 + BM8 | Step 1·2·3·4·12 |
| §1.3.1 ★ 4 키워드 적용 제외 | §3.0 매핑 강도 | Step 2 빨간 칸 + Step 14 L1 |
| §1.3.3 ★ 단언 거버넌스 | §3.4.1 T4-C + §3.17.4 S4-rec-α | Step 2·5·15 (assertions.jsonl) |
| §3.1·3.2·3.3·3.4 18 시나리오 | §3.9 D-1~5 | Step 6 4영역 매트릭스 |
| §4 FR-1~15 | §3.2.2 9단계 분배 | Step 13 9단계 시퀀스 |
| §5 NFR-1·2·3·9·10 | §3.3·3.4·3.5 | Step 4·14·17 |
| §7 SC-6.3 trilemma | §3.4.3 외부 검증 trade-off | Step 18 (Phase 1+) + audit log |
| §8 Phase 0/1/2/3 | §8 수렴 청사진 | autopilot 표 + Step 10 |
| §10 R-1~10 + R-9 (f)·(g) + R-10 | §3.3.4 폴백 매트릭스 + §3.7.2 Priority-6 | Step 17 Failover Matrix |

---

## Quality Certification (5차+6차 반영 통계 + anchor 정합 표 + 후속 라운드 안내 — 6차 P2-4 박제)

### 6차 적대적 성찰 26건 반영 통계

| 등급 | ID 합계 | 반영 위치 |
|---|---:|---|
| **P0** (★ 제1 목적 직접 위협) | **11건** | CRIT-1 Step 4 K-11 + Step 11 task #13 / CRIT-2 Step 13 9단계 매핑 표 / CRIT-3 Step 14 L1.1 산식 / CRIT-4 Step 17.5 + Step 11 task #13 / CRIT-5 부록 D 47건 매핑 / CRIT-6 Step 1 §1.0 ★-Core 분류 / CRIT-7 Step 6 §6.0 D-1~5 / CRIT-8 Step 7 §7.0 J-1~4 / CRIT-9 Step 2 §2.5 슬롯 4옵션 / CRIT-10 Step 6.5 Order-1~5 / CRIT-11 Step 8 §8.0 Z-1~3 + 17 영역 |
| **P1** (운영·결정·추적 차단) | **9건** | HIGH-1 Step 5 assertions_snapshot / HIGH-2 Step 5·11 atomic write + lock / HIGH-3 Step 16 SLTP 4-Tier / HIGH-4 Step 11 task #15 timeout / HIGH-5 frontmatter glossary 확장 + 부록 A / HIGH-6 Step 1 §1.1 Estimation Receipt 형식 / HIGH-7 Step 10 G8-1·2·3 정의 / HIGH-8 Step 14 L1.1 Pre-write hook / HIGH-9 Step 14 §14.4 user override |
| **P2** (단순화·추적성) | **6건** | MED-1 옵션 비교 부록 외부 분리 / MED-2 Inherited Patterns 표 제거 (색인만 유지) / MED-3 K-11 6→4 시나리오 (P0-1 통합) / MED-4 본 §Quality Certification / MED-5 부록 A·B / MED-6 Step 3 §3.0 코퍼스 설계 |
| **거부 (★ 신성성 보호)** | **2건** | ~~SIMP-7~~ Step 14 4계층 → 2계층 격하 (V-5·V-6·V-7 신성성 약화) / ~~SIMP-8~~ Step 12 선택 옵션화 (V-9 첫 답변 보장 약화) |

**누적 통계 (1~6차)**:
- 1차 (prd.md 4차 + workflow-idea.md 5차 + 사용자 권장안 47건 통합) — 본문 박제
- 5차 (P0×5 + P1×5 + P2×6 = 16건) — 박제 완료
- 6차 1단계 (P0×3 + P1×2 + P2×1 = 6건) — 박제 완료
- 6차 2단계 (본 라운드 P0×11 + P1×9 + P2×6 = 26건) — **박제 완료** ✅

### Anchor ①~⑧ 정합 자기 점검 표

| Anchor | 정합 영역 | 검증 위치 |
|---|---|---|
| ① 품질 절대우선 | Step 14 G-2 ★ 신성성 약화 절대 금지 + L1 verbatim 100% fixed gate | Step 14 + 절대 기준 자기 점검 |
| ② 외부 송출 ZERO | output_secret_filter + Step 17.5 migration 로컬 한정 + Step 16 SLTP T4 사용자 단언만 | Local-Execution Invariant 표 |
| ③ 외부 결론 단정 회피 | 외부 산출물 한정 — 시스템↔사용자 내부는 능동 추정 박제 모드 | frontmatter forbidden + Step 13 단계 7 draft 마킹 |
| ③b ★ 4 키워드 추정 0 | Step 1 §1.1 빨간 칸 공란 + Step 2 사용자 직접 단언 | Step 1·2 + S-1-β 채택 근거 |
| ④ 사용자 코드 무능 | 모든 자동 명령은 시스템 spec — 사용자 자연어만 | Step 11 task #13~15 spec |
| ⑤ Claude-only Phase 0 | NFR-2 3-way deferred to Phase 1+ | Step 7 §7.0 J-1 채택 + R-Phase1-A |
| ⑥ V-10 1인 한정 | V10-Audit-α 능동 점검 + Step 18 외부 감사관 원격 차단 | Step 15 + Step 18 V-10 예외 박제 |
| ⑦ 추적성 우선 | LOCAL-* 태그 + audit hash chain + 부록 D 47건 매핑 | 부록 D + Step 15 |
| ⑧ 적대적 방어 우선 | Step 9 R-Adversarial-5 + Step 14 release 옵션 영구 차단 + 6차 SIMP-7·8 거부 | Step 9·14 + 본 표 |

### 6차 OM-1~9 잔여 누락 보강 결과

| OM-ID | workflow-idea 영역 | 6차 반영 위치 | 상태 |
|---|---|---|---|
| OM-1 | §3.0 ★-Core/Mediate/Weak 분류 | Step 1 §1.0 (P0-6) | ✅ |
| OM-2 | §3.9 D-1~5 도메인 시나리오 18건 | Step 6 §6.0 (P0-7) | ✅ |
| OM-3 | §3.11 J-2~4 합의 판정자 격리 | Step 7 §7.0 (P0-8) | ✅ |
| OM-4 | §4 ★ 슬롯 위치 4옵션 | Step 2 §2.5 (P0-9) | ✅ |
| OM-5 | §5.5 Order-1~5 의존 순서 | Step 6.5 (P0-10) | ✅ |
| OM-6 | §3.16 Z-1~3 조합 폭증 + 17 영역 | Step 8 §8.0 (P0-11) | ✅ |
| OM-7 | §8 수렴 라운드 청사진 G8-1·2·3 | Step 10 G8-1·2·3 (P1-7) | ✅ |
| OM-8 | §7 self-disclose 자기 점검 | 본 §Quality Certification (P2-4) | ✅ |
| OM-9 | §B 부록 (글로사리·cross-ref) | 부록 A·B (P2-5) | ✅ |

### 후속 라운드 안내

- **7차 적대적 성찰 (R-Adversarial-7)**: 본 6차 반영본의 *내부 정합·중복·누락* 점검. 별도 지시로 진행.
- **사용자 "이대로 구현하라" 단언**: Step 10 Workflow-Entry 게이트 통과 → 빌드 진입.
- **R-Phase1-A·B·C·D**: Phase 1+ 격상 트리거 충족 시 자동 권고.

---

## 다음 단계

1. **사용자 검토** — 본 workflow.md 4차 설계도 검토 + 부정·수정·승인.
2. **7차 적대적 성찰** (R-Adversarial-7 — 6차 26건 반영 점검) — 별도 지시로 진행.
3. **사용자 "이대로 구현하라" 단언** — Step 10 Workflow-Entry 게이트 통과 → 빌드 진입 (별도 단계).
4. **Step 11 자식 시스템 빌드** — CCP Step 1·2·3 적용 + sub-agent + hook + slash + SOT 생성 (task #13~15 spec 박제).
5. **Step 12 First-Question Bootstrap** — 첫 ★ 답변 1건 산출.
6. **운영 longitudinal 6개월~7년 동거** — Step 13~17 무한 반복.

---

[작성자]: Claude Opus 4.7 (1M context) — prd.md 4차 적대적 성찰 + workflow-idea.md 5차 감사 + 사용자 권장안 47건 통합 박제 + 5차 적대적 성찰 16건 반영 + 6차 1단계 6건 반영 + 6차 2단계 적대적 성찰(A 운영실패 + B 단순성 + C 유지보수 + D 잔여 누락) 26건 반영
[작성 시점]: 2026-05-01 (Asia/Seoul) — 4차 설계도 (1차 + 5차 16건 + 6차 1단계 6건 + 6차 2단계 26건 = 48건 반영)
[입력 백데이터]: prompt/prd.md (1457줄) + prompt/workflow-idea/workflow-idea.md (2137줄) + 사용자 권장안 47건 + 5차 성찰 보고서 + 6차 1단계 보고서 + 6차 2단계 적대적 성찰 보고서 (32 공격 후보 → 26건 방어 불가 + 2건 거부)
[5차 성찰 반영 박제]: D0-1·2·3·4·5 (P0 5건) + D1-1·2·3·4·5 (P1 5건) + D2-1·2·3·4·5·6 (P2 6건) = 16건
[6차 1단계 반영 박제]: P0-1 N-Patch-4 L1.1 게이트 + P0-2 L-4 PDF migration + P0-3 K-11 환경 변동 + P1-1 Phase 1+ 격상 라운드 + P1-2 옵션 비교 부록 + P2-1 W1-W8 비-KPI 추적 = 6건
[6차 2단계 반영 박제 (본 라운드)]: P0×11 (CRIT-1~11: K-11 자동화 spec + Step 13 매핑 + L1.1 산식 + L-4 spec + 47건 매핑 + ★-Core 분류 + D-1~5 + J-1~4 + 슬롯 4옵션 + Order-1~5 + Z-1~3) + P1×9 (HIGH-1~9: assertions_snapshot + atomic write + SLTP + timeout + glossary + Estimation Receipt + G8-1·2·3 + Pre-write + override) + P2×6 (MED-1~6: 옵션 부록 외부 분리 + DNA 표 제거 + K-11 6→4 + Quality Cert + 부록 A·B + 코퍼스 설계) = 26건. 거부 2건: SIMP-7 4계층→2계층 (V-5 신성성 약화) / SIMP-8 Step 12 옵션화 (V-9 약화)
[다음 단계]: 사용자 검토 → 7차 적대적 성찰 (6차 2단계 반영 점검) → "이대로 구현하라" 단언 → Step 11 자식 빌드 진입
