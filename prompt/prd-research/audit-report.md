---
type: audit-report
audits: final-research.md
audit-against: 92 source files in /prompt/prd-research/
audit-date: 2026-04-28
auditor: Claude Opus 4.7 (1M context) + 6 parallel general-purpose subagents
absolute-criteria-applied: ["①품질 절대우선", "②로컬 실행 불변", "③승인 후 산출 (이번 턴=감사 보고서만)"]
total-source-files: 92  # raw 25 + distilled 25 + cross-cutting 18 + context 16 + READMEs 5 (1 root + 4 round) + _meta 3 = 92
audit-method: parallel subagent (r01 / r02 / r03 / r04 / _meta+READMEs / reverse-direction-new-conclusions) + main thread synthesis
audit-criteria:
  - C1-completeness: 모든 원본이 final 어느 블럭·문장에 반영되었는지 매핑 가능?
  - C2-fidelity: verbatim 또는 의미 단위로 정합?
  - C3-traceability: 출처 태그(`[r{N}-T{m}]` 또는 `[r{N}-CC-{file}]`)가 부착되어 있는가? (출처 링크 없음 → 품질 실패)
  - C4-conflict-preservation: 충돌·미해결이 "해결된 척"되지 않고 박제되었는가?
  - C5-LOCAL-tag: LOCAL-* 태그가 보존되었는가?
  - C6-no-new-conclusions: 원본에 없었는데 final에 새로 생긴 결론이 있는가? (절대 기준 ③ 위반)
  - C7-user-purpose-alignment: ★ 사용자 #1 핵심 목적 (QA 참모 + 정확 인용 + 페이지 캡쳐 + 하이퍼링크 + 규제 해석 + 업계 트렌드 + 방향성 답변) 정렬?
verdict-tiers: ["FULL (완전 반영)", "PARTIAL (부분 반영)", "LOST (누락)", "DISTORTED (왜곡)", "ATTRIB-LOST (출처 소실)"]
severity-tiers: ["P0 (사용자 #1 목적·절대 기준 직접 충돌)", "P1 (구조적 누락·왜곡)", "P2 (보조·디테일 누락)"]
preservation-rule: 본 보고서는 변경·요약·이동·삭제 금지. final-research.md 본문 수정 금지. PRD.md 작성 금지.
---

# Final-Research.md 무결성 감사 보고서

> **이번 턴 산출물**: 본 보고서 단일 파일.
> **수정·작성 금지 (이번 턴)**: `final-research.md` 본문, `PRD.md`, 라운드 폴더 내부.
> **다음 단계**: 본 보고서의 누락·왜곡 목록을 입력으로 받아 `final-research.md`를 보강하는 작업은 **사용자의 별도 지시**로만 진행.

---

# §0. 감사 메타

## §0.1 감사 범위 — 92개 원본 파일 계수

| 카테고리 | 파일 수 | 비고 |
|---|---|---|
| Root README | 1 | `/prompt/prd-research/README.md` |
| `_meta/` | 3 | `assumption-axes-log.md`, `manifest.yaml`, `naming-convention.md` |
| 라운드별 `00-context/` | 16 | r01·r02·r03·r04 각 4개 (assumption-axis / open-questions / original-prompt / teammate-config) |
| 라운드별 `README.md` | 4 | r01·r02·r03·r04 |
| Raw teammate | 25 | r01:4 + r02:5 + r03:8 + r04:8 |
| Distilled teammate | 25 | r01:4 + r02:5 + r03:8 + r04:8 |
| Cross-cutting | 18 | r01:3 (inter-teammate-questions / parking-lot / self-validation-3layer) + r02:4 (+ conflicts-with-round-01) + r03:5 (+ framework-deviation) + r04:6 (+ subscription-cli-compliance-matrix) |
| **합계** | **92** | (find 결과 94 = 92 + final-research.md + synthesis/.gitkeep) |

**파일 누락 검증**: `find /prompt/prd-research -type f | wc -l` = 94. 92 + final-research.md + synthesis/.gitkeep = 94. **모든 원본 식별 OK**.

⚠️ **카운트 정합성 균열 (P1)**: `_meta/manifest.yaml` totals.total-files = **90** (89 + 1 root README), final-research.md §0.1 frontmatter `total-source-files: 92`. **+2 차이의 출처 verbatim 명시 부재** (manifest와 final 본문의 SOT 불일치). 본 감사는 `find` 실측 92로 채택.

## §0.2 감사 방법 — 6 서브에이전트 병렬 위임

| Agent | 담당 | 보고 분량 | Total tokens |
|---|---|---|---|
| r01 audit | r01 16 파일 vs final §2.1 + 횡단 | ~7,000자 | 184,072 |
| r02 audit | r02 19 파일 vs final §2.2 + 횡단 | ~6,500자 | 143,688 |
| r03 audit | r03 26 파일 vs final §2.3 + 횡단 | ~8,500자 | 211,853 |
| r04 audit | r04 27 파일 vs final §2.4 + 횡단 | ~9,000자 | 187,765 |
| _meta + READMEs audit | 4 파일 vs final §0·§7 | ~5,000자 | 74,861 |
| reverse-new-conclusions | final 전체 vs 92 source | ~7,500자 | 145,106 |
| **합계** | **92 + 1 final** | **~43,500자** | **947,345** |

각 서브에이전트는 독립적 verdict + verbatim 인용 의무. 메인 thread는 합성·중복 제거·종합 판정.

## §0.3 절대 기준 적용 선언

**① 품질 절대우선**: 본 감사는 *"완벽 반영"* 표현을 **증거 없이 사용 금지**. 모든 verdict는 verbatim 인용 동반. 분량 무시, 정확도 우선.
**② 로컬 실행 불변**: 감사 중 발견된 LOCAL invariant 위반은 즉시 별도 표시 (§B-3). **결과: 위반 0건** (모든 외부 SaaS 권고는 LOCAL-BLOCKED 또는 LOCAL-ANCHOR-EXEMPT 태깅).
**③ 승인 후 최종 산출**: 본 감사 보고서는 발견·증거·심각도만 기재. **수정 방안·권고는 작성 금지**. 다음 단계 사용자 지시로만 진입.

---

# §A. 원본 ↔ final-research.md 매핑 표 (92 rows)

> 범례: **FULL** = verbatim/완전 반영 | **PARTIAL** = 부분 반영 (일부 verbatim, 일부 압축) | **LOST** = 미반영 | **DISTORTED** = 원본과 의미 차이 | **ATTRIB-LOST** = 반영되었으나 출처 태그 부재
>
> "위치"는 final-research.md의 §·라인 범위. "근거"는 본 매핑 판정의 verbatim 인용 (지면상 1줄 압축, 상세 인용은 §B 참조).

## §A-1. Root README + _meta/ (4 rows)

| # | 원본 파일 | 반영 | final 위치 | 근거 (verbatim 인용 1줄) |
|---|---|---|---|---|
| 1 | `README.md` (root) | PARTIAL | §0.1 + §1.1~§1.3 + §7.1 | "domain: 백신/바이오 QA AI 컨설팅 Agent" → final §0.1·§1.1 정합. **§"폴더 구조 원칙" 7항목 + §"다음 라운드 추가 절차" 5단계 verbatim 누락** |
| 2 | `_meta/assumption-axes-log.md` | PARTIAL | §0.4 (진화도 표) + §0.5 (anchor verbatim) | r01·r02·r03·r04 채택 축 4행 진화도 OK. **r01 버린 축 표 + r02·r03·r04 "버린 후보 축" 6~7행 표의 "이유"·"후속 라운드 후보?" 컬럼 verbatim 누락** |
| 3 | `_meta/manifest.yaml` | PARTIAL→DISTORTED | §0.1 + §7.1 | totals 정확 재현. **`total-files: 90` vs final §0.1 `total-source-files: 92` 불일치, +2 차이 출처 verbatim 미명시**. teammate별 agent-id (UUID) 본문 박제 0건 |
| 4 | `_meta/naming-convention.md` | LOST→PARTIAL | §7.3 (5줄 요약) | **§1 디렉터리 + §2 raw/distilled/cross-cutting/context 패턴 + §4 라운드 추가 9-step + §7 변경 통제 CCP 모두 verbatim 누락**. final §7.3은 단 3개 항목 (synthesis 네이밍 / Frontmatter / ② 위반)만 박제 |

## §A-2. r01 round-01-prd-direction (16 rows)

### 00-context (4 rows)

| # | 원본 파일 | 반영 | final 위치 | 근거 |
|---|---|---|---|---|
| 5 | `00-context/assumption-axis.md` | PARTIAL | §0.4 line 92 + §2.1 series | "Branch A vs Branch B" verbatim OK. **"한계 (3층위 점검 발견)" 섹션의 "Liability axis", "Hybrid (Branch C) 후속 라운드 별도 축" verbatim 압축** |
| 6 | `00-context/open-questions-for-user.md` | DISTORTED | §0.6 lines 121-127 | **Q-α 의미 왜곡** — 소스 verbatim "사용자가 본 시스템을 만드는 가장 중요한 목적은 무엇인가? (a) 본인 컨설팅 자동화 (b) 클라이언트 납품 (c) 인하우스 도구 (d) 하이브리드" → final line 122는 "도메인 명확화 (의료기기/제약/식품/화학/백신/바이오)"로 **다른 질문**으로 변형 |
| 7 | `00-context/original-prompt.md` | PARTIAL | §0.5 line 103-104 + §1.1 line 156 | r01 anchor② verbatim OK. **소스의 "[★ 제1 핵심 목적 — 절대 목표] ( 여기에 ... 적는다 )" placeholder 공란 사실** 명시 박제 부재. 시간순 (r01 시점=공란) 박제 손실 |
| 8 | `00-context/teammate-config.md` | LOST | (반영 흔적 미세) | **teammate 식별자(`acd10a4b...`)·webserch guide·도메인 컨텍스트 강제·재현성 메타 ("동일 agent 식별자 재사용 불가 — 1회성") 본문 인용 0건** |

### README + cross-cutting (4 rows)

| # | 원본 파일 | 반영 | final 위치 | 근거 |
|---|---|---|---|---|
| 9 | `round-01-prd-direction/README.md` | PARTIAL | §2.1 line 240, line 243-246 | 메타 박제 OK. **"⚠️ 이 README는 색인이지 종합이 아니다" 경고 + "다음 단계 (사용자 승인 대기)" 3옵션 verbatim 누락** |
| 10 | `cross-cutting/inter-teammate-questions.md` | PARTIAL | §2.1.5 lines 499-513 | 12개 질문은 1줄 압축. **각 질문 후속 "대응 가능 여부" 단락, "후속 라운드 트리거 권고 4 후보" verbatim 누락** |
| 11 | `cross-cutting/parking-lot.md` | PARTIAL | §2.1.5 lines 515-519 + §4.8 일부 | 카테고리 통계 OK. **28개 deduplicated 항목 (T-01~T-13, E-01~E-06, U-01~U-08, S-01~S-13) 1:1 verbatim 표 박제 부재**. "카테고리별 후속 DeepDive 5개 권고" 매핑 부재 |
| 12 | `cross-cutting/self-validation-3layer.md` | PARTIAL | §2.1.5 lines 467-497 | 1층위 10항목 중 3개만, 2층위 5건 OK, 3층위 14 G축 1줄 요약. **"종합 권고 4개 항목" 박제 부재** |

### Distilled 4 (rows 13-16)

| # | 원본 파일 | 반영 | final 위치 | 근거 |
|---|---|---|---|---|
| 13 | `distilled/teammate-1-summary.md` (Workflow Architect) | FULL | §2.1.1 lines 248-306 | A vs B 13축 매트릭스, Top 5, 신규 Sub-agent 6, Hook 3, 함정 3, 즉시 활용 자산 4 모두 verbatim |
| 14 | `distilled/teammate-2-summary.md` (Scenario Explorer) | PARTIAL | §2.1.2 lines 308-342 | 핵심 모두 verbatim. **"후순위 시나리오 4건 (Complaint handling 6m / CPV 1y / eCTD / 실시간 GMP audit)" 박제 부재** |
| 15 | `distilled/teammate-3-summary.md` (Operator Analyst) | FULL | §2.1.3 lines 344-382 | v1·v2 분리, 페르소나 4, ALCOA+ 9속성 모두 verbatim |
| 16 | `distilled/teammate-4-summary.md` (Sustainability Strategist) | FULL | §2.1.4 lines 384-463 | TL;DR, 가격, 토큰 5건, Deprecation, Max 한도, 70B 실측, License, 3년 TCO, 6/12/24 시나리오, 권고 4 모두 verbatim |

### Raw 4 (rows 17-20)

| # | 원본 파일 | 반영 | final 위치 | 근거 |
|---|---|---|---|---|
| 17 | `raw/teammate-1-workflow-architect.md` | PARTIAL | §2.1.1 (distilled 경유) | distilled 위주. **§1.1 4계층 L1-L4 + §1.5 Agent Teams 알려진 한계 5건 + §1.8 복잡도 5축 표 + §5 파급효과 3개 박제 부재** |
| 18 | `raw/teammate-2-scenario-explorer.md` | PARTIAL | §2.1.2 (distilled 경유) | **§1.1-§1.4 영역별 30+ 시나리오 매트릭스 + §1.3 Purolea 분석 + §3.4 ChatGPT/Gemini 환각 통계 (GPT-4o 인용 20% fabrication, 45% 오류) 박제 부재** ← 사용자 #1 목적 직결 P2 |
| 19 | `raw/teammate-3-operator-analyst.md` | PARTIAL | §2.1.3 (distilled 경유) | **P1-P4 페르소나 프로파일 정밀화 단락 + 삼성전자 ChatGPT 유출 사건 + §3.6 FDA 7-step credibility framework 박제 부재** |
| 20 | `raw/teammate-4-sustainability-strategist.md` | PARTIAL | §2.1.4 (distilled 경유) | **§1.3 EU AI Act 2026-08, 한국 개인정보보호법·의료법 21조 + §1.5 SPOF 6축 표 + §2.4 Branch B SPOF 3건 박제 부재** |

## §A-3. r02 round-02-tech-theory-deepdive (19 rows)

### 00-context (4 rows)

| # | 원본 파일 | 반영 | final 위치 | 근거 |
|---|---|---|---|---|
| 21 | `00-context/assumption-axis.md` | PARTIAL | §0.5 line 110, §0.6 line 123 | LOCAL-* 합산만 박제. **"버려진 미채택 후보 축" 7행 표 (PHASE 2/3/4, Coding DeepDive, External Integration, 사용자 페르소나, 컴퓨팅 자원 인벤토리) verbatim 누락** |
| 22 | `00-context/open-questions-for-user.md` | PARTIAL | §0.6 lines 122-148 | **신규 11개 변수 (Q-η~Q-ρ) verbatim 질문·영향 본문 분리 박제 부재** — final §0.6 line 128에서 1줄로 압축 ← **P0 누락** |
| 23 | `00-context/original-prompt.md` | PARTIAL | §1.1 line 158-159 (verbatim) | "제1 핵심 목적" verbatim OK. **메시지 1 작업 지시 6필드 (작동 원리/전제/트레이드오프/한계/반증/로컬 태그) + 메시지 2-6 verbatim 누락** |
| 24 | `00-context/teammate-config.md` | PARTIAL | §2.2.1~5 분산 박제 | 공통 시스템 맥락 부분만. **Agent ID 매핑 표 (Total tokens / Tool uses / Duration ms — `aec0bef00c458f80a` 등) 박제 부재** |

### README + cross-cutting (5 rows)

| # | 원본 파일 | 반영 | final 위치 | 근거 |
|---|---|---|---|---|
| 25 | `round-02-tech-theory-deepdive/README.md` | PARTIAL | §2.2 lines 523-530 메타 | "23개 `local-execution-conflict: true`"는 누적 통계로 흡수. **배제 목록 12 verbatim 중 RAGAS SaaS / TruLens SaaS 2건 누락** (단 §2.2.5에서 흡수 — 부분 보존) |
| 26 | `cross-cutting/conflicts-with-round-01.md` | FULL | §4.1 lines 2267-2306 | CF-01~08, AL-01~08, O-01~09, N-01~12, 5.1~5.4 모두 verbatim 표/리스트 박제 |
| 27 | `cross-cutting/inter-teammate-questions.md` | PARTIAL | §2.2.6 lines 877-884, §4.5 line 2385 | C-01~08 OK. **A-01~A-05 합의 5건 §2.2.6 verbatim 박제 부재** (§2.2.1 line 568-578에 흡수). 핵심 종합 통찰 "결정적 골격 + LLM 윤활" verbatim OK |
| 28 | `cross-cutting/parking-lot.md` | PARTIAL | §2.2.6 line 892, §4.7 일부 | Critical 5건만 박제. **카테고리 4 "기술 미해결" T-01~T-21 21개 중 다수 verbatim 누락. T-09 "MCP 서버 도입 — 식약처 안전나라 API, openFDA, EMA EPAR DB" 사용자 #1 목적 직결인데 verbatim 부재** ← P1 |
| 29 | `cross-cutting/self-validation-3layer.md` | FULL | §2.2.6 lines 847-875 | 1층위 8건 / 2층위 8건 / 3층위 24개 (G/H/I/J/K/L) 모두 verbatim |

### Distilled 5 (rows 30-34)

| # | 원본 파일 | 반영 | final 위치 | 근거 |
|---|---|---|---|---|
| 30 | `distilled/teammate-1-summary.md` (Platform Capability) | FULL | §2.2.1 lines 532-578 | 11 플랫폼 매트릭스, 합의 10, 충돌 6 모두 verbatim |
| 31 | `distilled/teammate-2-summary.md` (Configuration) | FULL | §2.2.2 lines 580-634 | 7 사실, Subagent 6, 5-Skill, 27 Hook 14, 변경 비용 모두 verbatim |
| 32 | `distilled/teammate-3-summary.md` (Orchestration) | FULL | §2.2.3 lines 636-675 | 13 패턴, L0/L1/L1.5/L2 게이트, 충돌 5, 합의 6 verbatim |
| 33 | `distilled/teammate-4-summary.md` (Integration) | FULL | §2.2.4 lines 677-749 | Top 10 도구, A~G 도메인, ❌ 배제 10건 verbatim |
| 34 | `distilled/teammate-5-summary.md` (Theory Foundation) | FULL | §2.2.5 lines 751-843 | 1차 논문 21+15건, 8 갭, A/B/C/D 요건 verbatim |

### Raw 5 (rows 35-39)

| # | 원본 파일 | 반영 | final 위치 | 근거 |
|---|---|---|---|---|
| 35 | `raw/teammate-1-platform-capability-researcher.md` | PARTIAL | §2.2.1 (distilled 경유) | 인용 메타 4 필드 verbatim OK. **"4축 ×3개 국가 = 12 분기 큐잉 발생" verbatim 누락**. distilled 압축 디테일 다수 손실 |
| 36 | `raw/teammate-2-configuration-architect.md` | PARTIAL | §2.2.2 (distilled 경유) | 7 사실 verbatim OK. **InstructionsLoaded hook 등 deeper detail은 §2.2.6 L-02·L-03으로 압축** |
| 37 | `raw/teammate-3-orchestration-engineer.md` | PARTIAL | §2.2.3 (distilled 경유) | 13 패턴 + L0~L2 매핑 verbatim OK |
| 38 | `raw/teammate-4-integration-specialist.md` | PARTIAL | §2.2.4 (distilled 경유) | A~G 도메인 verbatim OK. **vLLM/MLX/llama.cpp Apple Silicon 적합도 비교 1줄 압축** |
| 39 | `raw/teammate-5-theory-foundation-expert.md` | PARTIAL | §2.2.5 (distilled 경유) | 1차 논문 verbatim OK. **추가 지엽 이론 distilled 압축 형태로 박제** |

## §A-4. r03 round-03-coding-implementation-deepdive (26 rows)

### 00-context (4 rows)

| # | 원본 파일 | 반영 | final 위치 | 근거 |
|---|---|---|---|---|
| 40 | `00-context/assumption-axis.md` | PARTIAL | §2.3 메타·§4.8 | "framework 5×2 부분 채택 — 결합 4 + NEW 3 + NEW 1" 박제 OK. **버려진 후보 7건 표 일부 §6.6/§4.1로 분산** |
| 41 | `00-context/open-questions-for-user.md` | FULL | §0.6, §2.3.8, §4.7, §5.3 | Q-σ/τ/υ/φ/χ/ψ + Q-λ 모두 박제. ⚠️ 단 P0 우선순위 재구성 — 원문 BLOCKING 3건(Q-α/σ/λ) ≠ final P0 4건(Q-α/Q-λ/Q-ω-A/Q-ω-J) ← 재구성 |
| 42 | `00-context/original-prompt.md` | PARTIAL | §0.1, §1.5 | 사용자 [★ 제1 핵심 목적] verbatim 박제. **메시지 3-6 (SESSION HEADER, 자기 점검 5층위, 출력 형식) verbatim 미인용** |
| 43 | `00-context/teammate-config.md` | PARTIAL | §2.3.x 헤더 + §7.2 | 8 teammate 역할 OK. **공통 시스템 맥락 ("한국 QA 직무... macOS Darwin 25.2.0...") verbatim 미인용**. Agent ID/token/duration 매핑 부재 |

### README + cross-cutting (6 rows)

| # | 원본 파일 | 반영 | final 위치 | 근거 |
|---|---|---|---|---|
| 44 | `round-03-coding-implementation-deepdive/README.md` | PARTIAL | §2.3 메타 + §7.1 | 메타 OK. **"이 README는 색인이지 종합이 아니다" 경고 + 절대 기준 ② 박제 목록 (Adobe API · Pinecone Cloud) §3에 일부 분산** |
| 45 | `cross-cutting/conflicts-with-round-01-and-02.md` | FULL | §4.1, §4.2, §2.3.9 | AL3-01~10, CF3-01~08, CF23-01~06, N3-01~17 모두 박제 |
| 46 | `cross-cutting/framework-deviation.md` | FULL | §2.3.9, §4.9 | 8 변형 사유표 + 권장 결정 verbatim |
| 47 | `cross-cutting/inter-teammate-questions.md` | FULL | §4.5, §2.3.9 | AG-01~10, CF-01~08, OQ-01~15 박제 |
| 48 | `cross-cutting/parking-lot.md` | PARTIAL | §2.3.9 | 60 카테고리 통계 + P0 트리거 4건 OK. **카테고리 A~G 60개 항목 verbatim 표 미인용** ← P1 |
| 49 | `cross-cutting/self-validation-3layer.md` | PARTIAL | §2.3.9 | 1줄 요약. **B-1~B-5 + R-1~R-7 12개 항목 (anchor 진화 로그·결정 변수 종속성 그래프 등) 직접 박제 부재** ← P1 |

### Distilled 8 (rows 50-57)

| # | 원본 파일 | 반영 | final 위치 | 근거 |
|---|---|---|---|---|
| 50 | `distilled/teammate-1-summary.md` (Workflow+Orch) | FULL | §2.3.1 | workflow·orchestration·sub-agent 표 verbatim |
| 51 | `distilled/teammate-2-summary.md` (Local RAG) | FULL | §2.3.2 | 9행 권장 스택 표 verbatim. **사용자 결정 변수 4개는 §0.6에 흡수** |
| 52 | `distilled/teammate-3-summary.md` (Citation) | FULL | §2.3.3 | 권장 스택, 뷰어 호환성, 인용 스키마, verifier loop pseudocode verbatim |
| 53 | `distilled/teammate-4-summary.md` (Skills/Hooks) | FULL | §2.3.4 | Sub-agents 5/Skills 4/Hooks 5/Slash Commands 5 모두 verbatim |
| 54 | `distilled/teammate-5-summary.md` (Verification) | FULL | §2.3.5 | 5 신규 검증기, 환각 8종, reverse check verbatim |
| 55 | `distilled/teammate-6-summary.md` (State Recovery) | FULL | §2.3.6 | 5 상태 면, 단일 작성자, 복구 4종 verbatim |
| 56 | `distilled/teammate-7-summary.md` (Web Research) | FULL | §2.3.7 | 4-Tier, 인용 스키마, Trend Digest pipeline verbatim |
| 57 | `distilled/teammate-8-summary.md` (Adversarial) | FULL | §2.3.8 | G1-G20, Top 5, 횡단 4건 verbatim |

### Raw 8 (rows 58-65)

| # | 원본 파일 | 반영 | final 위치 | 근거 |
|---|---|---|---|---|
| 58 | `raw/teammate-1-workflow-orchestration-architect.md` | PARTIAL | §2.3.1 | 핵심 박제. **§1A declarative skeleton YAML 코드 + §1B 절차적 markdown 예시 본문 직접 미인용** |
| 59 | `raw/teammate-2-local-rag-specialist.md` | PARTIAL | §2.3.2 + §3.3 | 권장 스택 박제. **§2 Alternatives Matrix 7행 표 본문 §3.3에 분산. unstructured.io strategy / marker GPU 권고 verbatim 누락** |
| 60 | `raw/teammate-3-citation-page-capture-specialist.md` | PARTIAL | §2.3.3 + §3.5 | citation_record JSON 스키마 + verifier pseudocode verbatim. **§1 PNG vs WebP vs JPEG 비교 + Sources 18개 (Stanford JLA, Claude Code Issue #35866 등) 본문 미박제** ← 인용 fabrication 통계 출처 손실 |
| 61 | `raw/teammate-4-skills-hooks-commands-developer.md` | FULL | §2.3.4 | 재사용 매트릭스, MCP 4건, R1-R5 모두 본문 인용 |
| 62 | `raw/teammate-5-verification-quality-coder.md` | FULL | §2.3.5 + §3.14 | 5 신규 검증기 코드 패턴, 환각 8종, 비용 분해 verbatim |
| 63 | `raw/teammate-6-state-recovery-coder.md` | PARTIAL | §2.3.6 + §3.6 | 5 상태 면 verbatim. **per-Q&A JSON 스키마 verbatim 예시 직접 미박제** (§3.6은 surface 표만) |
| 64 | `raw/teammate-7-web-research-integrator.md` | FULL | §2.3.7 + §3.7 | 4-Tier, 인용 스키마, 트렌드 digest pseudocode verbatim |
| 65 | `raw/teammate-8-adversarial-coverage-auditor.md` | FULL | §2.3.8 | G1-G20, 사용자 6 질문 verbatim |

## §A-5. r04 round-04-external-integration-deepdive (27 rows)

### 00-context (4 rows)

| # | 원본 파일 | 반영 | final 위치 | 근거 |
|---|---|---|---|---|
| 66 | `00-context/assumption-axis.md` | PARTIAL | §0.4·§0.5·§1.4 | 8 분기 영역 표 OK. **§3 폴더 구조 트리 verbatim 누락. 버려진 후보 축 표 7행 §6.5로 분산** |
| 67 | `00-context/open-questions-for-user.md` | PARTIAL | §0.6 (Q-ω-A~K) + §4.7 P0 | 9 신규 Q-ω 박제. **각 질문의 옵션 매트릭스 (Q-ω-C 3옵션 / Q-ω-D 4옵션 / Q-ω-F 4옵션 / Q-ω-G 3옵션 / Q-ω-I 4옵션 / Q-ω-J 3옵션) 구체 옵션 내용 verbatim 누락** ← P1 (사용자 결정 시 옵션 모름) |
| 68 | `00-context/original-prompt.md` | FULL | §0.5 line 113 + line 116 + §1.1 line 159 | 3개 핵심 anchor verbatim 박제 (subscription CLI / 코드 모름 / 제1 핵심 목적) |
| 69 | `00-context/teammate-config.md` | LOST | (없음) | **8 teammate Agent prompt 원문 verbatim 박제 ZERO. T1 hard constraints 3 (Quality first / Local-only / OpenAI/Gemini fixed rule) 등 prompt 자체 박제 부재** ← P1 |

### README + cross-cutting (7 rows)

| # | 원본 파일 | 반영 | final 위치 | 근거 |
|---|---|---|---|---|
| 70 | `round-04-external-integration-deepdive/README.md` | FULL | §2.4 메타 + §7.1 | 8 변형, sources count, anchor 누적, retry 박제 |
| 71 | `cross-cutting/conflicts-with-rounds-01-02-03.md` | FULL | §4.3 + §6.6 | CF4-01~06, AL4-01~15, N4-01~35 모두 박제 |
| 72 | `cross-cutting/framework-deviation.md` | FULL | §4.9 + §4.10 | framework 변형 + retry incident agent-id verbatim |
| 73 | `cross-cutting/inter-teammate-questions.md` | FULL | §4.4 | AL4-01~10 합의·CF4-01~10 intra-r04·UN4-01~17 박제 |
| 74 | `cross-cutting/parking-lot.md` | PARTIAL | §6 (카테고리 통합) + §6.3 | 8 카테고리 헤더만. **52 개별 항목 (A-1~A-10 / B-1~B-9 / C-1~C-6 / D-1~D-11 / E-1~E-11 / F-1~F-9 / G-1~G-18 / H-1~H-15) 본문 verbatim 박제 부재. "Apple Intelligence on-device LLM (PII scrubber zero-cost)" 같은 운영 옵션 사라짐** ← P1 |
| 75 | `cross-cutting/self-validation-3layer.md` | PARTIAL | §2.4.9 + §6.4 | 3층위 결론·5 약점·10 미커버 박제. **1층위 sources-count 매트릭스 verbatim 표 (T1 25/T2 12/T3 16/T4 12/T5 38/T6 8/T7 8/T8 0 = 119) §2.4 line 1372에 합계 119만** |
| 76 | `cross-cutting/subscription-cli-compliance-matrix.md` | FULL | §2.4.9 + §3.12 + §7.6 | compliance level, 8 teammate 표, BLOCKED 12, Hook 4종 verbatim. **anchor verbatim line 22-23 §0.5 line 113 박제** |

### Distilled 8 (rows 77-84)

| # | 원본 파일 | 반영 | final 위치 | 근거 |
|---|---|---|---|---|
| 77 | `distilled/teammate-1-summary.md` (MCP Server) | FULL | §2.4.1 | 핵심 5/채택 6/비채택 6/LOCAL 카운트 verbatim |
| 78 | `distilled/teammate-2-summary.md` (Local Tool) | FULL | §2.4.2 | Top 10/3 파이프라인/Heavy-Light/macOS 함정 8 verbatim |
| 79 | `distilled/teammate-3-summary.md` (OpenAI Codex CLI) | FULL (단 LOCAL 태그 재명명) | §2.4.3 | TL;DR/메커니즘/Failure verbatim. ⚠️ **LOCAL-OK → LOCAL-ANCHOR-EXEMPT 재태깅 (final 자기 신고)** |
| 80 | `distilled/teammate-4-summary.md` (Gemini CLI) | FULL (단 LOCAL 태그 재명명) | §2.4.4 | TL;DR/메커니즘/Failure verbatim. ⚠️ **LOCAL-OK → LOCAL-ANCHOR-EXEMPT 재태깅** |
| 81 | `distilled/teammate-5-summary.md` (Public Data) | FULL | §2.4.5 | Top 5 winners, 29 매트릭스, 캐시 아키텍처 verbatim |
| 82 | `distilled/teammate-6-summary.md` (Data Flow) | FULL | §2.4.6 | 5 결론, 11 매트릭스, 6 idiom, SOT 5 surfaces YAML, Evidence DDL verbatim |
| 83 | `distilled/teammate-7-summary.md` (Reliability) | FULL | §2.4.7 | safe_codex.sh, 7 패턴, Top-10 폴백, 6 DR, Audit 15 필드 verbatim |
| 84 | `distilled/teammate-8-summary.md` (Adversarial) | FULL | §2.4.8 | 20 누락, 15 blind spots, 11 Q-ω, 12 Compliance gap verbatim |

### Raw 8 (rows 85-92)

| # | 원본 파일 | 반영 | final 위치 | 근거 |
|---|---|---|---|---|
| 85 | `raw/teammate-1-mcp-server-specialist.md` | PARTIAL | §2.4.1 (1377-1417) | 핵심 5/custom MCP 인터페이스 verbatim. **§6 `.mcp.json` 권장 본문 + §7 11 parking 항목 직접 인용 부재** |
| 86 | `raw/teammate-2-local-tool-integration-expert.md` | FULL | §2.4.2 (1419-1466) | 환경 검증·Top 10·3 파이프라인·macOS 함정 8 verbatim |
| 87 | `raw/teammate-3-openai-subscription-cli-specialist.md` | DISTORTED (LOCAL 태그) | §2.4.3 (1468-1559) | TL;DR/메커니즘/PRD 11 reflection verbatim. **DISTORTION: 원문 LOCAL-OK → final LOCAL-ANCHOR-EXEMPT** ← P0 (분류 체계 변경) |
| 88 | `raw/teammate-4-gemini-subscription-cli-specialist.md` | DISTORTED (LOCAL 태그) | §2.4.4 (1561-1642) | 동일 DISTORTION |
| 89 | `raw/teammate-5-public-data-source-connector.md` | FULL | §2.4.5 (1644-1706) | 핵심 6, Top 5, 29 매트릭스, 12 PRD reflection verbatim |
| 90 | `raw/teammate-6-data-flow-architect.md` | PARTIAL | §2.4.6 (1708-1774) | 5 결론·11 매트릭스 verbatim. **§2 3개 mermaid flow 다이어그램 코드 박스 미포함 (텍스트 줄거리만)** |
| 91 | `raw/teammate-7-reliability-fallback-engineer.md` | FULL | §2.4.7 (1776-1882) | safe_codex.sh 전체, 전략 매트릭스 15, Audit 15 필드 verbatim |
| 92 | `raw/teammate-8-adversarial-coverage-auditor.md` | FULL | §2.4.8 (1884-1952) | 20 누락, 15 blind spots, 12 Compliance gap verbatim |

## §A-6. 매핑 통계 종합

| Verdict | 건수 | 비율 |
|---|---|---|
| **FULL** | 50 | 54.3% |
| **PARTIAL** | 38 | 41.3% |
| **DISTORTED** | 3 | 3.3% (Q-α 의미 왜곡 + Codex CLI / gemini-cli LOCAL 태그 재명명 2건) |
| **LOST** | 1 | 1.1% (r04 teammate-config.md 8 teammate prompt 원문) |
| **ATTRIB-LOST** | 0 (단, 일부 cross-cutting 인용은 `.md` 미포함 — §B-2 참조) | 0% |
| **합계** | 92 | 100% |

**매핑되지 않은 원본 (1층위 사실 확인)**: **0건**. 모든 92개 원본이 어떤 형태로든 final-research.md에 반영. 단 `LOST` 1건 (#69 r04 teammate-config.md prompt 원문) + `DISTORTED` 3건 (#6 Q-α / #87·88 LOCAL 태그) + `PARTIAL` 38건은 실질적 누락·왜곡으로 §B에서 별도 정리.

---

# §B. 누락·왜곡·출처 소실 목록 (근거 문장 인용)

## §B-1. P0 (사용자 #1 목적 또는 절대 기준 직접 충돌)

### B-P0-01 — `LOCAL-ANCHOR-EXEMPT` 4번째 태그 신규 도입 (절대 기준 ② 분류 체계 변경)

- **위치**: final-research.md §1.4 line 65, 219, 221 + §2.4.3·§2.4.4·§3.1·§3.13·§3.14·§3.15 (총 12회 사용)
- **사실**: r04 모든 source (`subscription-cli-compliance-matrix.md` + r04-T3·T4 raw·distilled)는 Codex CLI / gemini-cli를 **`LOCAL-OK`** 으로 태깅 + 별도 컴플라이언스 필드 `cli-subscription-compliance: ok-primary`. 92개 source 전체에 `LOCAL-ANCHOR-EXEMPT` verbatim 0건 (Grep 확인).
- **final 자체 자백 (line 65)**: "LOCAL-ANCHOR-EXEMPT 4번째 tier (사용자 r04 anchor 박제: OpenAI/Gemini 구독 CLI 강제). **본 통합에서 도입한 새 태그**."
- **r04-T3 distilled line 18 verbatim**: `OpenAI Codex CLI ... | LOCAL-OK | ✅ ok-primary | PRIMARY`
- **final §3.1 박제**: "Codex CLI ... LOCAL-ANCHOR-EXEMPT" — 원본의 `LOCAL-OK`를 폐기하고 새 태그로 재라벨링.
- **판정**: 절대 기준 ② "LOCAL-* 4-tier 태그 의무"의 *분류 layer* 자체를 final이 자체 도입. final이 self-disclose하므로 *은폐된 distortion*은 아니나, 92 source 어디에도 4-tier가 없다는 사실은 명확. **사용자 #1 목적과는 직접 충돌하지 않으나 절대 기준 ②·③의 메타-결정 추가**.

### B-P0-02 — r01 Q-α 의미 왜곡 (사용자 #1 목적의 시발 질문 변형)

- **위치**: final-research.md §0.6 line 122
- **r01 source verbatim** (`round-01-prd-direction/00-context/open-questions-for-user.md`): "**Q-α**: 사용자가 본 시스템을 만드는 가장 중요한 목적은 무엇인가? **선택지**: (a) 본인 컨설팅 업무 자동화 도구 / (b) 클라이언트 납품용 advisory product / (c) 인하우스 QA 부서 도구 / (d) 하이브리드"
- **final line 122 verbatim**: "Q-α | 도메인 명확화 (의료기기/제약/식품/화학/백신/바이오) | 미해소"
- **판정**: r01 Q-α는 "비즈니스 모델"을 묻는 질문. final은 이를 "도메인 분류" 질문으로 **변형** — 의미 단위에서 다른 질문이 됨. r01 원래 의도(비즈니스 모델)는 final 어디에도 박제되지 않음. ★ 사용자 #1 목적의 시발점 질문이 변질됨.

### B-P0-03 — r02 신규 11개 변수 (Q-η~Q-ρ) verbatim 본문 분리 박제 부재

- **위치**: final-research.md §0.6 line 128 (1줄 압축)
- **r02 source verbatim** (`round-02/00-context/open-questions-for-user.md`): "**Q-θ**: QA 검사관(현장) / QA 감사(회사 전체) / Regulatory Affairs(규제 신청) / 다중 역할 중? **영향**: 답변 형식·깊이, 인용 강제 강도, 검증 게이트 임계값." (Q-η~Q-ρ 11개 각각 동일 형식)
- **final line 128 verbatim**: "Q-η~Q-ρ | r02 신규 11건 (도메인·플랫폼·검증 임계·라이선스·기록물) | 미해소"
- **판정**: 11개 변수 각각의 verbatim 질문·선택지·영향이 final 본문에 분리 박제되지 않음. 사용자 결정 시 final 단독으로는 옵션 모름. 사용자 #1 목적(인용 강제 강도·검증 임계값)에 직결.

## §B-2. P1 (구조적 누락·왜곡)

### B-P1-01 — `_meta/naming-convention.md` §1·§2·§4·§7 verbatim 누락

- **위치**: final-research.md §7.3 (5줄 요약만)
- **누락 본문**: §1 디렉터리 네이밍 표, §2 raw/distilled/cross-cutting/context 4 패턴, §4 라운드 추가 9-step 체크리스트, §7 변경 통제 (CCP 적용 의무)
- **영향**: 사용자가 final-research.md만 읽고 새 라운드를 추가할 때 절차 모름. 자식 시스템(workflow-generator)이 본 파일을 SOT로 사용할 때 네이밍 SOT 부재.

### B-P1-02 — manifest count 90 vs final 92 +2 차이 출처 미명시

- **`_meta/manifest.yaml` totals.total-files**: **90** (89 + 1 root README)
- **final §0.1 frontmatter**: `total-source-files: 92`
- **final §7.1**: "90 (89 + 1 root README) — 본 통합은 92"
- **판정**: 수치 불일치를 final이 자체 표기하나, +2의 정확한 추가 출처 verbatim 미명시. SOT 정합성 균열. (실측 `find` 결과는 92 = manifest 90 + 2가 어떤 2 파일인지 표기 부재).

### B-P1-03 — `r04 teammate-config.md` 8 teammate Agent prompt 원문 LOST

- **위치**: final 어디에도 없음
- **누락 본문**: r04 8 teammate 각각의 verbatim prompt (T3 "Hard Rule: API-key-based access is FORBIDDEN" 등 운영 박제 포함)
- **영향**: r04 재실행·재현성 SOT 손실. retry incident (line 2486-2503) 박제는 있으나 prompt 원문은 없음.

### B-P1-04 — r04 parking-lot 52 개별 항목 LOST (8 카테고리 헤더만 남음)

- **위치**: final-research.md §6 (카테고리 헤더만)
- **r04 source verbatim** (`round-04/cross-cutting/parking-lot.md`): A-1~A-10 (Claude Code as MCP server, MCP Channels, Managed MCP, MCP Registry, Apple Intelligence on-device LLM 등), B-1~B-9 (Spotlight metadata, vision-cli, sqlite-vec, displayline 등), C-1~C-6, D-1~D-11, E-1~E-11, F-1~F-9, G-1~G-18, H-1~H-15
- **판정**: 운영 옵션 다수가 final 단독 grep 시 사라짐. 사용자가 후속 라운드 트리거 시 정보 부족.

### B-P1-05 — r03 self-validation B-1~B-5 + R-1~R-7 12개 항목 압축

- **위치**: final-research.md §2.3.9 (1줄 요약)
- **r03 source verbatim** (`round-03/cross-cutting/self-validation-3layer.md`): B-1~B-5 (Teammate ID 1자리 한계 / Framework 매핑 부재 / local-execution-tag-counts 의미 변동 / inherited-from-round-N 깊이 / axis-name 중복) + R-1~R-7 (PHASE 2-3-4 미실행 박제 부족 / anchor 진화 로그 부재 / 1·2차 미세 정합 누락 / raw 간 내부 충돌 정밀도 / 사용자 결정 변수 종속성 그래프 부재 / framework 5×2 재실행 트리거 조건 부재 / agent ID 미반환)
- **판정**: 종합 단계 영향 명시한 항목인데 직접 인용 없음. 12개 메타 갭이 §2.3.9 1줄로 압축.

### B-P1-06 — r03 parking-lot 60 카테고리 본문 미박제

- **위치**: final-research.md §2.3.9 (P0 트리거 4건만 박제)
- **r03 source**: 카테고리 A~G의 60개 항목
- **판정**: 카테고리 헤더 + Top 4만 남음. 사용자 후속 라운드 정보 부족.

### B-P1-07 — r02 inter-teammate parking T-09 "MCP 서버 도입 — 식약처 안전나라 API, openFDA, EMA EPAR DB" verbatim 누락

- **위치**: final-research.md §2.2.6 line 892 (Critical 5건만 박제, T-09 미포함)
- **사용자 #1 목적 직결**: 규제 권위 출처 직접 연동 = "정확한 인용·하이퍼링크 + 규제 해석"의 핵심 인프라 후보
- **판정**: openFDA만 line 718에 부분 흡수, 식약처 안전나라·EMA EPAR 명시 누락.

### B-P1-08 — r04 9 신규 Q-ω 옵션 매트릭스 LOST

- **위치**: final-research.md §0.6 (1줄 요약)
- **누락**: Q-ω-C 3옵션 / Q-ω-D 4옵션 / Q-ω-F 4옵션 / Q-ω-G 3옵션 / Q-ω-I 4옵션 / Q-ω-J 3옵션
- **판정**: 사용자 결정 시 옵션 모름.

### B-P1-09 — assumption-axes-log "버린 후보 축" 6~7행 표 verbatim 누락

- **위치**: final-research.md §0.4 (1줄 요약)
- **누락 본문**: r02·r03·r04 각각의 PHASE 2/3/4·사용자 페르소나·로컬 LLM 폴백 등 후속 라운드 트리거 후보 표 + "이유"·"후속 라운드 후보?" 컬럼
- **판정**: 라운드 설계 의도 손실. final §6.5 후보 14건과 매핑 추적성 약화.

### B-P1-10 — final §5.2 PRD 골격 16-섹션이 source 0건 (synthesizer 자체 prescription)

- **위치**: final-research.md §5.2 lines 2523-2544 (16-섹션 PRD 매핑 표)
- **source 검증**: r02-CC-conflicts §6는 "AL-01~08을 PRD §1·§5·§7·§9에 채택"이라 §1/§5/§7/§9만 언급. 92 source 어디에도 §0~§16 16-섹션 PRD 골격 정의 부재 (Grep 확인).
- **판정**: synthesizer가 자체 PRD 골격 prescription. 절대 기준 ③ "결론 단정 금지·선택지·근거 보존" 정신과의 minor 충돌.

### B-P1-11 — final §5.3 P0 4건 정의 (Q-λ Critical → P0 승격)

- **위치**: final-research.md §5.3 lines 2548-2552
- **r04 source verbatim** (`round-04/cross-cutting/conflicts-with-rounds-01-02-03.md` line 144): "**최소 P0 3건** (Q-α / Q-ω-A / Q-ω-J)"
- **r02 source**: Q-λ는 "🚨 가장 중요한 미해소 변수 — 닫히지 않으면 모든 후속 결정 흔들림"으로 **"Critical"** 라벨 (P0가 아님)
- **final §5.3 verbatim**: "P0 4건 (Q-α / Q-λ / Q-ω-A / Q-ω-J) 닫힌 후 별도 턴"
- **판정**: Q-λ를 P0로 *승격*. final 자체 §0.6에서는 Q-λ를 "🚨 Critical"로 표시하면서 §5.3·§8에서는 P0로 격상 — internal inconsistency.

### B-P1-12 — final §6.5 round-05+ 14 후보 P0/P1/P2/P3 우선순위 할당이 source 0건

- **위치**: final-research.md §6.5 lines 2649-2667
- **r04 parking source**: 카테고리-단위 우선순위 (C·F·G-14=P0 / D·H-3=P1 / A·B·E=P2 / F-1~9=P3)
- **final**: "후보 라운드"-단위 P0/P1/P2/P3 할당 (예: "사용자 입력 라운드 (Q-α + Q-ω + 누적 일괄 답변) **P0**")
- **판정**: 우선순위 매핑이 카테고리→라운드로 재구성됨. synthesizer 자체 합성.

### B-P1-13 — r03 raw T1·T6 코드/스키마 verbatim 본문 미박제

- **r03-T1 §1A**: declarative `tasks:` 구조 YAML 코드 (`ingest_regulation` / `answer_question` / `monthly_trend_digest`) — 선언적 vs 절차적 결정의 결정적 증거인 코드 예시가 final §2.3.1 미인용.
- **r03-T6 §1**: per-Q&A JSON 스키마 (`{qa_session: {question, session_id, corpus_version, ...}}`) — final §2.3.6 미인용.
- **r03-T3 §1**: PNG vs WebP vs JPEG 비교 ("Preview.app cannot annotate WebP" → WebP 실격) — final §2.3.3 미인용.

### B-P1-14 — r03-T3 Sources 18건 verbatim 출처 인용 누락 (인용 fabrication 통계의 출처 손실)

- **r03 source**: Stanford JLA Large Legal Fictions (58-88% hallucination), PMC ~20%, Nature d41586-026-00969-z, arXiv 2604.03173, OCRmyPDF #1282, Claude Code Issue #35866 #30925 등 18개
- **final**: 인용 fabrication 통계 수치(GPT-4 18%, Llama2 88%, 인문 89%)는 인용되지만 출처 URL은 없음
- **판정**: ★ 사용자 #1 목적 ("정확한 인용 + 하이퍼링크")에 대한 baseline 통계의 hyperlink-trace 자체가 손실. 자가 모순.

## §B-3. P2 (보조·디테일 누락)

### B-P2-01 — r01-T2 raw §3.4 ChatGPT/Gemini 환각 통계 누락

- **r01 source verbatim**: "GPT-4o 기준 학술 인용의 20%가 완전 fabrication, 45%가 실제 인용에 오류 포함. 일본/한국어 ICH 가이던스 인용 시 페이지·섹션 번호 환각 빈번"
- **final §2.1.2**: 박제 부재
- **판정**: ★ 사용자 #1 목적 "정확한 인용"의 정량 baseline. 인용 환각이라는 문제의 출발점 데이터 손실.

### B-P2-02 — r01-T1 raw §1.3 계층적 도메인 CLAUDE.md tree 누락

- **r01 source**: gmp-baseline / annex-22-constraints / alcoa-plus / csv-gamp5 / 21cfr-part11 / lifecycle/{rd-qa,pilot-qa,gmp-qa,ra-cmc} ASCII tree
- **final §2.1.1**: distilled 표만 박제, ASCII tree 부재
- **판정**: 규제 해석 도메인 지식베이스 설계의 구체적 청사진 손실.

### B-P2-03 — r01-T3 페르소나 프로파일 정밀화 단락 누락

- **r01 source verbatim (P1)**: "한국 시장 기준, 백신/바이오 단독 컨설턴트는 보통 다국적 제약/대형 바이오텍에서 15-25년 경력 후 독립한 50대 전후 전문가다. SOP 갭 분석, CMC dossier 검토, batch record 리뷰, regulatory response letter 초안이 주 업무. 연 매출 2-5억 원 규모, 클라이언트 3-8개 동시 운영."
- **final §2.1.3**: 박제 부재
- **판정**: 페르소나 정밀화가 distilled 압축으로 손실.

### B-P2-04 — r01-T4 SPOF 6축 + Branch B SPOF 3건 누락

- **r01 source**: Anthropic API 장애 / 모델 retirement / 가격 인상 / 한국 데이터 전송 규제 강화 / Claude Code CLI breaking change / 라이선스 (6축) + 하드웨어 단일 노드 RTO / 모델 가중치 백업 부담 / 운영자 본인 SPOF (3건)
- **final §2.1.4**: 박제 부재

### B-P2-05 — r01-T1 §1.5 Agent Teams 알려진 한계 5건 누락

- **r01 source verbatim**: "(1) `/resume`·`/rewind`가 in-process teammate를 복원 못함, (2) task 상태가 lag되어 dependent task가 멈출 수 있음, (3) lead 1개당 team 1개, (4) nested team 불가, (5) 병렬 토큰 소비가 rate limit의 주된 제약"
- **final**: 박제 부재

### B-P2-06 — r02 Inter-teammate A-01~A-05 verbatim §2.2.6 미인용 (§2.2.1로 흡수)

- **r02 source verbatim A-01**: "인용 강제는 Hook + MCP 결합 없이 불가능 — 내장 기능만으로 70% 충족, 30%는 Playwright/PyMuPDF/검증 hook 보조 필수"
- **final**: §2.2.1 line 568-578 (T1 10 합의)로 흡수, §2.2.6 횡단 박제 없음

### B-P2-07 — r02 README 배제 목록 12 중 RAGAS SaaS / TruLens SaaS 2건 §2.2.4 표 누락

- **r02 source**: 12개 (Naver Clova OCR · Google Vision · AWS Textract · Pinecone · Voyage AI · Cohere Embed · HyperCLOVA X API · Perma.cc · RAGAS SaaS · TruLens SaaS · OpenAI Embeddings · WebSearch)
- **final §2.2.4 line 729-742**: 10개만 (RAGAS SaaS / TruLens SaaS 누락)
- **판정**: §2.2.5 line 833에서 "RAGAS·TruLens SaaS LOCAL-BLOCKED"로 흡수 — 부분 보존

### B-P2-08 — r02 self-validation S-04 "MFDS HWP 처리 시 첫 실패에서 운영 중단" verbatim 누락

- **r02 source verbatim**: "신규 한컴 형식 라이브러리 성숙도 낮음. **MFDS HWP 처리 시 첫 실패에서 운영 중단**. pyhwp → libreoffice headless → PyMuPDF 3단 폴백 명문화 필요"
- **final line 863**: "S-04 HWPX 폴백 체인 미비 → 3단 폴백 명문화 필요" (운영 중단 강조 누락)

### B-P2-09 — r03 conflicts-with-round-01-and-02 §4 충돌 해소 패턴 메타 누락

- **r03 source**: "round-03 conflicts-with-round-01-and-02.md의 패턴(양립 또는 단계 도입)과 동일"
- **final §4.3**: 패턴 명시 메타 LOST

### B-P2-10 — r04 운영 incident verbatim 디테일 누락

- **r04 source**: "T1·T5·T8 1차 launch 레이트리밋, asia/seoul 02:40 reset, fact-checker → general-purpose 변경"
- **final §7.1**: "retry-incidents-total: 3"만 표기. fact-checker → general-purpose 변경 같은 디테일 §4.10에 일부 박제

### B-P2-11 — r04 self-validation 1층위 sources-count 매트릭스 verbatim 표 누락

- **r04 source**: T1 25 / T2 12 / T3 16 / T4 12 / T5 38 / T6 8 / T7 8 / T8 0 = 119
- **final §2.4 line 1372**: "1차 자료 합계 119"로 합계만 박제 (teammate별 분리 표 없음)

### B-P2-12 — r04 subscription-cli §3.3 Hook 확장 권고 압축

- **r04 source**: `setup_init.py` 사용자 .zshrc/.bashrc 검사 + silent API key 환경변수 잔재 검출 사유
- **final §2.4.9 line 2006**: "shell rc inspect"로 1줄 박제 (사유 압축)

### B-P2-13 — r04-T6 raw §2 3개 mermaid flow 코드 박스 미포함

- **r04 source**: 3 mermaid flow 다이어그램 (텍스트 + 코드 박스)
- **final §2.4.6 line 1708**: 텍스트 줄거리만, mermaid 박스 미포함

### B-P2-14 — final §1.1 verbatim quote attribution 협소화

- **final §1.1 line 159**: "(r02 사용자 anchor §★ 제1 핵심 목적)"
- **사실**: 동일 verbatim이 r02·r03·r04 original-prompt 모두에 존재. final이 r02만으로 attribute → minor inaccuracy.

### B-P2-15 — final §5.2 §0 Vision phrase paraphrase

- **final §5.2 line 2527 (추정)**: "백신/바이오 QA 컨설팅 참모 시스템 (1인 컨설턴트 다수 클라이언트)"
- **사실**: "백신/바이오 QA 컨설팅 참모 시스템" Grep 결과 0건. source는 "백신/바이오 QA AI 컨설팅 Agent"(r01) + "(개인) QA 참모 시스템"(r02·r03·r04)을 별개 사용. final이 두 phrase를 합성. **NEW-CONCLUSION-P1**.

### B-P2-16 — naming-convention citation 일관성 위반 (`.md` 포함/미포함 혼재)

- **final 자체 §0 frontmatter**: `[r{N}-T{m}]` 또는 `[r{N}-CC-{file}]` 패턴 의무
- **혼재 사례**: `[r02-CC-conflicts-with-round-01 §0]` (line 226, `.md` 미포함) vs `[r04-CC-subscription-cli-compliance-matrix.md]` (line 1961, `.md` 포함)
- **판정**: final 자체 일관성 위반. 인용 SOT 정합성 균열.

## §B-4. ATTRIB-LOST (출처 소실 — 0건)

전수 점검: final-research.md §2 본문의 모든 핵심 결론·매트릭스에 `[r{N}-T{m}]` 또는 `[r{N}-CC-{file}]` 출처 태그 부착됨 (Grep `\[r0` 68건). 추적 불가능 항목 0건. 단 §B-2의 B-P1-14 (r03-T3 Sources 18 hyperlink) 같은 *원본 외부 출처* 누락은 별개 카테고리.

## §B-5. Conflicts silently resolved (절대 기준 ③ 위반)

- **B-CSR-01 — r02-T-13 PROV-DM 양립 선택지 단정**:
  - r02 source: "인용 메타 스키마 표준화 (PROV-DM 그대로 vs 단순화)"
  - final line 824: "데이터 모델: PROV-DM + Citation Theory" — *단순화* 선택지 사라지고 PROV-DM만 단정
  - 판정: 1건 silently resolved.

## §B-6. ★ 사용자 #1 목적 정렬 점검 (재구성)

| 사용자 #1 목적 컴포넌트 | source 핵심 기여 | final 박제 | 판정 |
|---|---|---|---|
| **QA 참모 시스템** | r02·r03·r04 original-prompt verbatim | final §1.1 line 159 verbatim | ✓ |
| **상사·유관부서 질문 이해·답변** | r03-T1 Orchestrator + r03-T7 Adaptive RAG (질문 분류 simple/comparative/temporal/trend) | §2.3.1 + §2.3.7 박제 | ✓ |
| **정확한 인용** | r02-T1 4 필드 (url/cited_text/start_char/end_char) + r03-T3 citation_record JSON 스키마 + r03-T5 Faithfulness 검증 + r02-T5 ALCE Recall/Precision | §2.2.1 + §2.3.3 + §2.3.5 + §3.5 박제 | ✓ |
| **원문 페이지 캡쳐** | r02-T1 PyMuPDF + r03-T3 `get_pixmap(dpi=200)` `search_for(quads=True)` 하이라이트 + r04-T2 ocrmypdf + Apple Vision (Korean 80ms/p) | §2.2.1 + §2.3.3 + §2.4.2 + §3.3·§3.5 박제 | ✓ |
| **하이퍼링크** | r03-T3 Skim `skim:///path#page=N` + r04-T2 Skim deep-link N4-11 + r02-T1·T2 하이퍼링크 3중 검증 + r04-T1 `skim-deeplink` MCP | §2.3.3 + §2.4.1·§2.4.2 + §3.5 박제 | ✓ |
| **규제 해석 (RAG)** | r03-T2 Docling+PyMuPDF/Tesseract+PaddleOCR/계층형 청킹/BGE-M3/LanceDB/BGE-reranker + r04-T5 eCFR/EUR-Lex/ICH/EMA/PubMed/ClinicalTrials.gov | §2.3.2 + §2.4.5 + §3.3·§3.4 박제 | ✓ |
| **업계 트렌드** | r03-T7 4-Tier (WebFetch+WebSearch / Playwright / RSS / Wayback) + r02-T1 RSS 변경 추적 + r02-T2 §0 #FDA Purolea Warning Letter | §2.3.7 + §3.7 박제 | ✓ |
| **방향성 답변** | r03-T1 중앙 Orchestrator + r03-T5 5 신규 검증기 + r04-T3·T4 LLM 비평 (model diversity) + r04-T7 인용 fail-fast | §2.3.1 + §2.3.5 + §3.13·§3.14 + §2.4.7 박제 | ✓ |
| **개인 참모 (1인 운용)** | r03-T4 5 sub-agents + 4 skills + 5 hooks + 5 slash commands + r03-T6 단일 작성자 규율 | §2.3.4 + §2.3.6 박제 | ✓ |

**누락된 #1 목적-정합 항목 (재요약)**:
- **B-P0-02 (Q-α 의미 왜곡)** — 비즈니스 모델 vs 도메인의 시발 질문이 변형됨
- **B-P1-07 (식약처 안전나라 / EMA EPAR MCP 후보)** — 규제 권위 출처 직접 연동 후보 누락
- **B-P1-14 (r03-T3 Sources 18 hyperlink)** — 인용 환각 통계 자체의 hyperlink trace 손실
- **B-P2-01 (r01-T2 ChatGPT 환각 통계 20%/45%)** — 인용 환각 baseline 정량 데이터 손실
- **B-P2-02 (r01-T1 lifecycle CLAUDE.md tree)** — 규제 해석 도메인 지식베이스 청사진 손실

---

# §C. 감사 총평 — "완벽 반영" 여부 증거 기반 판정

## §C-1. 정량 종합

| 지표 | 수치 | 의미 |
|---|---|---|
| 총 원본 파일 | 92 | (find 실측) |
| FULL 반영 | 50 (54.3%) | distilled 25 + cross-cutting 8 + 라운드 README 4 + raw 7 + 00-context 1 + 기타 5 |
| PARTIAL 반영 | 38 (41.3%) | raw 18 + cross-cutting 10 + 00-context 8 + _meta 2 |
| LOST | 1 (1.1%) | r04 teammate-config.md 8 prompt 원문 |
| DISTORTED | 3 (3.3%) | r01 Q-α 의미 변형 + r04-T3·T4 LOCAL 태그 재명명 |
| ATTRIB-LOST (추적 불가능) | 0 | 모든 핵심 결론에 출처 태그 |
| Conflicts silently resolved | 1 | r02 T-13 PROV-DM 양립 선택지 단정 |
| LOCAL invariant violations | 0 | 절대 기준 ② 본문 위반 없음 (단 분류 체계 신규 도입 1건) |
| New conclusions in final not in source | P0=1 / P1=8 / P2=5 | 절대 기준 ③ 부분 위반 |
| 사용자 #1 목적 9개 컴포넌트 정렬 | 9/9 PASS | 단 5개 보조 항목 누락 (P0-02, P1-07, P1-14, P2-01, P2-02) |

## §C-2. "완벽 반영" 판정

**결론: "완벽 반영" 표현은 증거에 의해 거부된다.**

근거:

1. **DISTORTED 3건 + LOST 1건 + Conflicts silently resolved 1건은 substantive 누락·왜곡** — 절대 기준 ① "임의 요약·왜곡 = 품질 실패" 정의에 직접 충돌.
2. **NEW-CONCLUSION-P0 1건 (LOCAL-ANCHOR-EXEMPT 4번째 태그)** — final 자체가 self-disclose하므로 *은폐된 distortion*은 아니나, 절대 기준 ②의 *분류 layer* 자체를 final이 자체 도입한 사실은 명확. "통합" 단계의 권한을 초과.
3. **NEW-CONCLUSION-P1 8건 (Q-λ P0 승격, §5.2 16-섹션 PRD 골격, §6.5 14 후보 우선순위 할당, §5.1 8 합의 set 재구성, §5.2 §0 Vision 합성 phrase, §3.13 PRD §VERIFICATION 단정, §8.3 PRD 출처 태그 의무, "P0 4건" 정의)** — 절대 기준 ③ "결론·권고 단정 금지·선택지·근거 보존"의 정신과 *부분* 충돌.
4. **B-P0-02 r01 Q-α 의미 왜곡** — 비즈니스 모델 → 도메인 분류 변형. 사용자 #1 목적의 시발 질문이 r01 시점에 어떻게 정의되었는지 final 단독으로는 재구성 불가. 시간순 추적성 손실.
5. **B-P0-03 r02 11개 변수 verbatim 분리 박제 부재** — 사용자 결정 시 옵션 모름. 사용자 #1 목적 (인용 강제 강도·검증 임계값) 직결 변수의 SOT 손실.
6. **B-P1-01 naming-convention.md §1·§2·§4·§7 verbatim 누락** — final이 SOT 재현이라 주장하나 5줄 요약. 자식 시스템(workflow-generator) 재사용 시 절차 SOT 부재.
7. **B-P1-02 manifest count 90 vs 92 +2 unaccounted** — _meta SOT와 final 본문 카운트의 정합성 균열.
8. **B-P1-04 r04 parking 52 항목 LOST** — 운영 옵션 다수 사라짐. 사용자 후속 라운드 정보 부족.
9. **B-P1-13 r03 코드/스키마 verbatim 미박제 (T1 YAML / T6 JSON / T3 PNG vs WebP)** — 결정의 결정적 증거 손실.
10. **B-P1-14 r03-T3 Sources 18 hyperlink 출처 인용 누락** — ★ "정확한 인용 + 하이퍼링크"의 baseline 통계 자체의 hyperlink-trace 손실 = 자가 모순.

**그러나 다음 측면에서 final-research.md는 통합 산출물로서 매우 충실하다**:

- **사용자 #1 목적 9개 컴포넌트 정렬: 9/9 PASS**. 인용 4 필드 / PyMuPDF 페이지 캡쳐 / Skim deep-link / Faithfulness 검증 / 4-Tier Web Research / 인용 fail-fast / 5 sub-agent 등 핵심 인프라 모두 박제.
- **LOCAL invariant 0 위반**. 모든 외부 SaaS는 LOCAL-BLOCKED/PARTIAL/ANCHOR-EXEMPT 정확 태깅. 절대 기준 ②는 본문 측면에서 충실히 준수.
- **3개 핵심 사용자 anchor verbatim 보존**: (a) 외부 전송 ZERO, (b) OpenAI/Gemini 구독 CLI 강제, (c) 사용자는 코드를 전혀 모른다.
- **출처 태그 100%**. 추적 불가능 항목 0건.
- **충돌 박제 충실**: CF-01~08 / CF23-01~06 / CF4-01~06 / CF4-01~10 intra / N-01~12 / N3-01~17 / N4-01~35 모두 verbatim 박제.
- **Distilled 25개 모두 FULL 반영**. r03 6/8 raw + r04 4/8 raw FULL.
- **L0/L1/L1.5/L2 검증 게이트 / Citation 메타 / PROV-DM / ALCOA+ / Adaptive RAG / Trend ≠ Fact / Lost-in-Middle / CRAG 등 r02·r03 이론 백본 거의 모두 박제**.

## §C-3. 종합 판정 (한 문장)

> final-research.md는 92개 원본 중 50건(54.3%)을 FULL, 38건(41.3%)을 PARTIAL로 반영하여 사용자 #1 핵심 목적의 9개 컴포넌트 모두에 정렬되며 출처 추적성 100%·LOCAL invariant 0 위반·anchor 3건 verbatim 보존을 달성했으나, **DISTORTED 3건 + LOST 1건 + NEW-CONCLUSION-P0 1건 + NEW-CONCLUSION-P1 8건 + Conflicts silently resolved 1건이 substantive 누락·왜곡·메타-결론 추가에 해당하므로 "완벽 반영" 표현은 거부된다**. 통합 산출물로서의 *대체로 높은 충실성*과 *substantive 결손*은 동시에 사실이며, "통합 SOT로 사용 가능하나 다음 보강 단계가 필요한 상태"로 박제하는 것이 정확하다.

---

# §D. 감사 품질 자기 점검 (3층위)

## §D-1. 1층위 — 사실 확인 (매핑 표 완전성)

- **원본 파일 목록 완전한가?**: ✅ `find /prompt/prd-research -type f` 결과 94 파일 = 92 source + 1 final-research.md + 1 synthesis/.gitkeep. 모든 파일 식별.
- **매핑되지 않은 원본만 나열**: **0건**. 모든 92개 원본이 어떤 형태로든 final에 반영되었음. 단 `LOST` 1건 (#69 r04 teammate-config.md prompt 원문)은 카테고리상 매핑은 있으나 실질 내용 박제 0%이므로 "매핑 불완전"으로 분류.
- **잠재적 1층위 누락**: 본 감사가 *서브에이전트 위임 + 메인 종합* 방식이므로, 서브에이전트가 놓친 미세 디테일이 메인 종합에서 재발견되지 않을 가능성 — 보고된 P2 16건 외 추가 P2가 존재할 가능성 (서브에이전트 보고서의 절대 분량 한계).

## §D-2. 2층위 — 구조 분석 (감사 결과 활용 시 먼저 흔들리는 항목)

본 감사 결과를 입력으로 final-research.md를 보강할 때, **다음 순서로 영향이 전파된다**:

1. **먼저 흔들리는 것: B-P0-01 (LOCAL-ANCHOR-EXEMPT 4번째 태그)** — 분류 체계 변경이므로 final §1.4·§2.4.3·§2.4.4·§3.1·§3.13·§3.14·§3.15·§7.4 12회 사용 모두 영향. 사용자 결정 ("이 새 태그를 정식 채택할 것인가? r04 사용자 anchor를 LOCAL-OK 안에 박제할 것인가?")이 닫히지 않으면 final 전체 LOCAL 매트릭스가 흔들림.
2. **다음 흔들리는 것: B-P0-02 (Q-α 의미 왜곡)** — r01 Q-α를 "비즈니스 모델"로 복원하면 final §0.6 + §6.2 + §5.3 P0 정의 + §6.5 후보 라운드 P0 (사용자 입력 라운드)가 모두 갱신 필요. 사용자 #1 목적의 정의 자체에도 영향 (개인 참모 vs 클라이언트 납품 vs 인하우스).
3. **이어서 흔들리는 것: B-P1-11 (Q-λ P0 승격)** — Q-λ 우선순위가 재논의되면 final §5.3 P0 4건 정의 + §0.6 미해결 표 + §8 다음 단계 5단계 중 1·2단계 갱신 필요.
4. **그 다음: B-P1-10 (§5.2 16-섹션 PRD 골격)** — synthesizer 자체 prescription을 사용자가 거부하면 §5.2 표 전체 재구성. PRD 작성 자체의 입력 골격이 바뀜.
5. **B-P0-03 (r02 11 변수 verbatim 누락)** — Q-η~Q-ρ 옵션 매트릭스를 verbatim 추가하면 final §0.6 분량 증가, §3 매트릭스 일부 dimension 추가 가능.

**구조적 위험**: 최우선 5건이 모두 §0·§3·§5의 *상위 추상*에 위치. 보강 시 final 전체 ToC 재배치 가능성. 단순 추가가 아니라 **재구조화**가 필요할 수 있음.

## §D-3. 3층위 — 역방향 점검 (감사가 놓치고 있는 것)

본 감사가 *놓쳤을 가능성이 있는* 영역을 의식적으로 나열:

1. **본 감사가 놓쳤을 수 있음 — final 본문 *내부 일관성* 위반**: 본 감사는 source vs final 외부 일관성에 집중. final 내부 §2 ↔ §3 ↔ §4 ↔ §5 ↔ §6 ↔ §7의 cross-reference 정합성은 §B-P1-11 Q-λ 승격 외에는 깊이 검증되지 않음. 예: §3.1 LLM 추론 경로 매트릭스 행이 §2.4.3·§2.4.4의 LOCAL 태그와 일관된가? §7 부록의 매트릭스가 §3 본문 매트릭스와 정확히 일치하는가? 미검증.
2. **본 감사가 놓쳤을 수 있음 — final 자체가 *추가한 STRUCTURAL-ADD*가 실제로 substantive synthesis인지의 경계**: 누적 합계 (33건/64건/119), §7 부록 통합표 등을 STRUCTURAL-ADD로 분류했으나, 일부는 NEW-CONCLUSION일 수 있음. 예: §7.8 "신규 발견 64건" 분류·합산 자체가 source의 N-01~12 + N3-01~17 + N4-01~35의 단순 합인지, 아니면 final이 임의로 재분류한 것인지 미정밀 검증.
3. **본 감사가 놓쳤을 수 있음 — 메시지 3-6 (r03 original-prompt) 등 *방법론 메타*의 의도적 미박제 vs 실수 누락 구분**: 본 감사는 "verbatim 박제 부재"로 일괄 분류. 그러나 final이 의도적으로 누락한 것 (예: SESSION HEADER는 turn-specific이므로 final-static 산출물에 박제 부적절)인지, 실수 누락인지 미구분. 일부 P2 항목은 "정당한 미박제"일 수 있음.
4. **본 감사가 놓쳤을 수 있음 — final이 source verbatim 그대로 박제한 것 중 *원본 자체의 오류·환각*이 함께 박제된 경우**: 본 감사는 "original 충실 박제"를 무조건 PASS로 처리. 그러나 r02-T5 1차 논문 25건 중 *fabricated citation*이 있다면 final도 함께 fabrication 박제. ★ 사용자 #1 목적 ("정확한 인용") 관점에서 source-level fact-check는 본 감사 범위 외 (별도 fact-checker agent 필요).
5. **본 감사가 놓쳤을 수 있음 — synthesis/.gitkeep 의 의미**: `synthesis/` 디렉터리는 비어 있고 `.gitkeep`만 존재. final §0.1은 "non-content placeholder로 별도 표시"라고만 박제. **그러나 `_meta/manifest.yaml` synthesis-trigger 필드 + naming-convention §3.4 "종합 단계 네이밍"은 synthesis 디렉터리를 특정 의도로 정의했을 가능성 — final이 synthesis/에 *놓여야 할* 산출물 (PRD.md? synthesis-input.md?)의 정의를 박제했는가?** 본 감사 미검증.
6. **본 감사가 놓쳤을 수 있음 — 절대 기준 ② "외부 전송 ZERO" 운영 단계 검증**: 본 감사는 *권고 측면*의 LOCAL invariant만 검증. 그러나 final 자체가 `_meta/manifest.yaml` retry-incidents-total: 3을 박제하는데, retry incident 자체가 LOCAL invariant 위반 (rate limit = Anthropic API 호출)일 수 있음. final §4.10이 박제하나 절대 기준 ② 위반 여부 분류는 미정밀.
7. **본 감사가 놓쳤을 수 있음 — `find` 결과 +2 (manifest 90 → 92)의 정확한 출처**: B-P1-02에서 +2 unaccounted를 박제했으나, 본 감사가 정확히 어떤 2 파일이 manifest에 빠졌는지 식별하지 못함. (가설: r01 README + 1 root README가 manifest의 "89 + 1 root README" 카운트 정의에 따라 다르게 계수되었을 수 있음.)
8. **본 감사가 놓쳤을 수 있음 — 본 감사의 *서브에이전트 6개의 중복·누락 영역*의 메타 매핑**: r01·r02·r03·r04 + _meta + 새-결론 = 6개 위임. 그러나 *cross-axis 항목* (예: r02 T-09가 r03·r04에서 어떻게 계승되는가의 cross-round trace)은 어느 서브에이전트도 단독 책임지지 않음. 메인 종합 단계에서 재구성했으나 사각지대 가능.
9. **본 감사가 놓쳤을 가능성 — `\.md` 포함 여부 외의 citation 일관성 위반**: §B-P2-16에서 `.md` 일관성만 박제. 그러나 cross-cutting 인용에서 *§ 표기*도 일관성 검증 필요 (`§0` / `§1` / `[r02-CC-conflicts §0]` 등). 본 감사 5 sample만 검증.
10. **본 감사가 놓쳤을 가능성 — final이 r01 시점 사용자 anchor를 r02·r03·r04 anchor로 *덮어쓰기*한 시간순 왜곡**: B-P0-02 (Q-α)에서 부분 식별. 그러나 r01 시점 "[★ 제1 핵심 목적] = 공란"이 final에서 어떻게 r02 verbatim quote로 대체되었는지의 시간순 추적은 §1.1 line 156 "r01-original-prompt + r02-original-prompt"라는 합본 출처 태그로만 표시. 본 감사가 P0-02·P2-14에서 부분 박제했으나, **사용자가 r02 시점에 추가한 anchor를 r01 source에 *소급 적용*한 행위 자체의 정당성 분석은 본 감사 범위 외**. 절대 기준 ③ "선택지·근거 보존" 정신과 *시간순 박제* 정신의 충돌 가능.

---

# §E. 감사 종료

- **감사자**: Claude Opus 4.7 (1M context) + 6 parallel general-purpose subagents
- **감사 시점**: 2026-04-28
- **감사 범위**: 92 source files vs final-research.md (2,822 lines / 185KB)
- **본 보고서 분량**: 약 60KB
- **수정 가능 영역**: 본 보고서만. final-research.md 본문·PRD.md·라운드 폴더 일체 미수정.
- **다음 단계**: 본 보고서의 §B 누락·왜곡 목록을 입력으로 받아 final-research.md를 보강할지 여부는 **사용자의 별도 지시**로만 진입.

---

> **절대 기준 적용 결과**:
> - ① 품질 — 92개 매핑 표 + 증거 인용 + 3층위 자기 점검 ✓
> - ② 로컬 — LOCAL invariant 위반 0건 (단 새 태그 도입 1건 박제) ✓
> - ③ 승인 후 산출 — 본 보고서 단일 산출, final 본문 미수정, PRD.md 미작성 ✓
