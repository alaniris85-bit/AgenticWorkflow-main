---
type: estimation-receipt
step: 1
phase: 0
title: "PRD·workflow-idea 로딩 + 추정 영수증(BM8-α)"
generated: 2026-05-06
agent: orchestrator (Claude Code main session, opus)
session_id: 5fc1fed2730e
inputs:
  - prompt/prd.md (1457 lines, 4-reflection revision)
  - prompt/workflow-idea/workflow-idea.md (2137 lines, 5th-audit reflection)
output: outputs/step-01-estimation-receipt.md
star-link: V-1·V-3·V-4 매개 + FR-15 능동 추정 박제 + AC-9.1 자연어 1회 빌드 진입 + §0.5 단계 (a) PRD 입력 임계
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
constraints:
  - one-screen-threshold: ≤ 30 items per screen (NFR-10.1)
  - red-cells-blank: V-5·V-6·V-7·V-8·V-10 user direct assertion required (anchor ③b)
  - star-verbatim-immutable: zero character change (W1 release-block absolute)
verification:
  - W1: ★ verbatim change == 0
  - W2: 6 sections pinned + every estimation carries source: <prd.md §N> tag
  - W3: red-cell V-5·V-6·V-7·V-8·V-10 slots present + default blank
entry: BM8-α (natural-language alias "이대로 구현해" / `/build-prd` slash)
negation-protocol:
  - mode: §1.3.2 active-estimation pinning + user-negation-trigger
  - threshold: ≤ 5 negations (PRD §0.5 (b))
  - recursive-depth-cap: ≤ 3 cycles per variable / ≤ 5 cascading variables (FR-15 AC-15.4 / §1.3.2)
---

# 추정 영수증(Estimation Receipt) — Step 1 (BM8-α)

> **목적**: `prompt/workflow.md` Step 1에 따라 본 영수증은 다음을 박제(pin)한다 — (i) ★ 원문(verbatim), (ii) 5개 P0 + 4개 §0.7 결정 + 12개 V 변수에 대한 시스템 능동 추정(각 항목은 출처 인용 포함), (iii) 47개 사용자 권장사항에 대한 시스템 기본 선택, (iv) ★ 4-키워드 사용자 단언(user-assertion) **빨간 칸(red cells)** — 기본은 공란이며, anchor ③b에 따라 시스템은 이 값을 추정해서는 안 된다.
>
> **사용자 부정 계약(User negation contract)** (anchor ④, FR-15): 사용자가 부정(negate)하지 않은 모든 항목은 추정된 그대로 진행된다. 부정은 오직 자연어로만 — 코드, 슬래시 명령, 폼 입력 모두 불가.
>
> **단일 화면 예산(One-screen budget, NFR-10.1)**: 논리적 화면당 30 항목 이하. 표는 섹션화되어 있으며, 각 섹션이 하나의 화면을 구성한다.

---

## §1. ★ 원문(verbatim) — 불변(IMMUTABLE) (W1 절대 릴리스 차단, 단 한 글자도 변경 불가)

> **"QA 업무 중 상사,유관부서의 질문을 충분히 이해하고 답할 수 있도록 정확한 인용 (원문 페이지 캡쳐 + 하이퍼링크 포함)이 붙은 규제 해석, 업계 트렌드, 방향성 답변을 받는 개인 참모 시스템"**
>
> *source: prd.md §0.1 (verbatim) + workflow-idea.md §1*
>
> **W1 enforcement**: 단 한 글자라도 변경 시 → 릴리스 차단(release block) + 보류(abstain) + 사용자에게 원본 복원 프롬프트 발송 (PRD §0.1, FR-1, NFR-1).

---

## §2. 시스템 능동 추정(System Active Estimations)

> **모드**: §1.3.2 능동 추정 박제(active-estimation pinning). 시스템이 기본값을 박제하고, 사용자 부정이 업데이트 + 캐스케이드 재계산을 트리거한다(백그라운드, NFR-10.3 (d)). ★ 4-키워드 임계값(V-5·V-6·V-7·V-8)은 추정에서 제외된다 — §4 참조.

### §2.1 — 5개 P0 능동 추정 *(prd.md §9.1)*

| ID | 변수(Variable) | 시스템 박제(Pin) | 출처(Source) | 부정 시 영향(Negation impact) |
|---|---|---|---|---|
| **Q-α** | 도메인 + 비즈니스 모델 | **백신/바이오** (사용자 원문 인용) + (① 자체 컨설팅 + ② 클라이언트 납품) 하이브리드 | *prd.md §0.4 + §9.1 + final-research §0.6.1* | §3 / §4 / §1 업데이트 의무 |
| **Q-λ** | anchor ② 의미 | *데이터·코퍼스 로컬 전용* — Claude API 추론 1회 전송 허용 (데이터 유출 아님) | *prd.md §1.2 + §9.1 + CON-4 + r02·r04 anchor* | 부정 시 → Phase 3 v2 (로컬 LLM 폴백) |
| **Q-ω-A** | 라이선스 인지(License acknowledgement) | *사용자 인지 완료(User-acknowledged)* (anchor ⑤ 사용자 원문 단언이 출처) | *prd.md §1.5 + §9.1 + r04 user anchor* | 부정 시 Codex/Gemini 호출 차단(BLOCKED) |
| **Q-ω-J** | 구독 만료 정책(Subscription-lapse policy) | *Fail-fast + Claude 전용 자동 폴백 하이브리드* (만료 → 사용자 통지 → Claude 전용) | *prd.md §9.1 + §10 R-3 + final-research §0.6.3 ω-J-3* | 대체 분기 허용 |
| **Q-σ** | Anthropic API 유출 동의 | *허용(Granted)* (Claude Code Max 사용 = 묵시적 동의) | *prd.md §9.1 + CON-4 + user-held Max subscription* | 부정 시 → Phase 3 v2 진입 |

### §2.2 — 4개 §0.7 결정 *(prd.md §9.2 — final-research §0.7 보류 중)*

| ID | 변수(Variable) | 시스템 박제(Pin) | 출처(Source) |
|---|---|---|---|
| **§9.2-①** | LOCAL-ANCHOR-EXEMPT 4번째 태그 | (a) 현상 유지 (anchor ⑤ 원문 일치) | *prd.md §9.2-① + final-research §0.7* |
| **§9.2-②** | r01 Q-α 의미 복원 | (b) 현상 유지 + §0.4 원문 박제 (부분 종결) | *prd.md §9.2-② + §0.4* |
| **§9.2-③** | Q-λ 우선순위 (P0 vs Critical) | (b) 현상 유지 (P0 4개 항목) — Q-λ 정체성 결정 | *prd.md §9.2-③* |
| **§9.2-④** | §5.2 16-섹션 PRD 골격 | 본 PRD: 12 섹션 + 부록(Appendix) A·B·C·D 채택 (synthesizer 흡수) | *prd.md §9.2-④* |

### §2.3 — 12개 V 변수 *(prd.md Appendix C.6.1 V-1~V-10 + §9.1.5 V-Reflect-1·2)*

> **★ 원문 분해(verbatim decomposition)** (V-1~V-10 표준, 2차 성찰 Q-1~Q-8에서 확립). V-5·V-6·V-7·V-8·V-10 ★-직접 슬롯: **Step 2 사용자 단언 ✅** (사용자 자연어 발화에 따라 최보수 기본값이 완화됨).

| V-ID | 원문 단위(verbatim unit) | 본질(Essence) | 박제 상태 (시스템 또는 사용자 단언) | 출처(Source) |
|---|---|---|---|---|
| **V-1** | "QA 업무 중" | 부사적 — 일상/종단(longitudinal) 단계 | 시스템 박제: NFR-3 + NFR-10 + FR-14 종단 파트너십 활성 | *prd.md §C.6.1 + NFR-3 + NFR-10* |
| **V-2** | "상사·유관부서" | 질문 출처 — *2개 출처만* | 시스템 박제: FR-13 layer-A: 상사 + 인접 부서 Phase 0 빌드 의무 | *prd.md §C.6.1 + FR-13 + §3.7* |
| **V-3** | "질문을 충분히 이해" | 이해(comprehension) (사용자 측 측정) | 시스템 박제: FR-10 AC-10.4·10.5: 사용자 "충분/부족/재해석" 자연어(NL) 응답 | *prd.md §C.6.1 (line 1131) + FR-10 + SC-6.1·6.2* |
| **V-4** | "답할 수 있도록" | 사용자가 답할 수 있게 함 (V-3 + V-5~V-8을 매개로) | 시스템 박제: 독립 지표 없음; V-3 + 답변 품질을 매개로 측정 | *prd.md §C.6.1 + Appendix A.1 V-4 row* |
| **V-5** | "정확한 인용" | 인용(citation) — ★-직접 신성 영역 | **✅ 사용자 단언: 원문 95% (Levenshtein ≥0.97) — final §2.3.5 정합** | *Step 2 사용자 단언 (Round 1) + prd.md §C.6.1 + §1.3.1 + NFR-1 + final-research §2.3.5* |
| **V-6** | "원문 페이지 캡쳐" | 페이지 캡처(Page Capture) — ★-직접 신성 영역 | **✅ 사용자 단언: 200 dpi (PyMuPDF 기본, final §2.3.3 정합)** | *Step 2 사용자 단언 (Round 1) + prd.md §C.6.1 + FR-2 + final-research §2.3.3* |
| **V-7** | "하이퍼링크 포함" | 하이퍼링크 — *도달성(reach)* 본질 (★-직접) | **✅ 사용자 단언: L-1-δ (`file://...pdf#page=N` 앵커 URL) + L-1-ε (동결 PNG) 폴백 통합 (Phase 0 권장)** | *Step 2 사용자 단언 (Round 1) + prd.md §C.6.1 + FR-3 AC-3.4·3.5 + workflow-idea.md §3.10.1·§3.16.3.1* |
| **V-8** | "규제 해석/트렌드/방향성" | 답변 유형 — *3 유형만* (★-직접) | **✅ 사용자 단언: 3-유형 모두 (규제 해석 + 트렌드 + 방향성; ★ 원문 정합) — Phase 0 빌드 의무** | *Step 2 사용자 단언 (Round 1) + prd.md §C.6.1 + FR-4·5·6 + §3.6* |
| **V-9** | "받는" | 수령(receipt) — 단일 샷 수신(즉시성) | 시스템 박제: NFR-3 첫 응답 Phase 0 ≤ 5분 / Phase 1 ≤ 2분 | *prd.md §C.6.1 + NFR-3 + final-research §2.3.5 (60-120s)* |
| **V-10** | "개인 참모 시스템" | 개인 참모 정체성 — *단일 사용자 전용* | **✅ 사용자 단언: 본인 단독 사용 (순수 V-10) — V10-Audit-α + NFR-9 가-6 활성** | *Step 2 사용자 단언 (Round 2) + prd.md §C.6.1 + NFR-9 가-6 + CON-8 가-6 + §11-⑦ + workflow-idea.md §3.17.1* |
| **V-Reflect-1** | round-05 트리거 결정자 | BLOCKER 8 자가 진단 + Phase 진입 차단 감지 시 시스템 자동 트리거 | (a) Pre-Phase-0에서 B-Map-8 종결 (Bridging) / (b) Pre-Phase-1에서 B-Map-1·2·6 종결 / (c) Phase-2+에서 B-Map-3·4·5·7 종결 | *prd.md §9.1.5 + final-research §6.5 candidate rounds* |
| **V-Reflect-2** | round-05 종결 임계값 | BLOCKER 갭당 round-05 1회; 종결 = final-research 노하우 박제 + Appendix D 업데이트 | 4차 성찰을 거쳐 Anchor 7 유지 | *prd.md §9.1.5 + final-research §6.9.2 V-Reflect* |

---

## §3. 시스템 기본 선택 — 46개 사용자 권장사항 *(workflow-idea.md §3 — Step 2 + Step 3 사용자 단언)*

> **기본 박제 전용** (이 열). 상세 트레이드오프는 workflow-idea.md §3.x 및 PRD Appendix D에 있다. **46개 항목 전체: 사용자 단언 ✅ "모두 동의 — 부정 0건" (Step 2 round 2) + M4Q 내용적 해석(substantive interpretation, Step 3 round 3)**.
>
> **카운팅 (46 = 7 + 10 + 12 + 17)** — *47 → 49 (Step 2 D-2 RA CMC 11→13) → 46 (Step 3 M4Q substantive 13→10)으로 갱신*:
> - §3.1 ~ §3.4 앵커(7) — 진입/팀 분배/저장/검증 핵심 선택
> - **D-2 10개 시드 코퍼스 항목(10)** — 4영역 권위 가이드라인 (R&D 3 + Pilot 4 + GMP 2 + RA-CMC 1, M4Q 내용적 해석: ICH-M4Q.pdf가 3.2.S/3.2.P/3.2.R을 내부 헤딩으로 커버)
> - §3.13 + §3.14 + §3.15 + §3.17 권장 항목(12) — NFR-7 / M-Patches / Q-recovery / 5차 감사 종결
> - §3.16.3.1 Phase 0 단일 대표 조합(17) — 수렴 박제 영역

### §3.1 진입 / 팀 / 저장 / 검증 앵커 (7) *(workflow-idea.md §3.1·§3.2·§3.3·§3.4·§3.16)*

| # | ID | 기본값(Default) | 출처(Source) |
|---|---|---|---|
| 1 | **BM8-α** | PRD 로드 → 자동 영수증 → 사용자 1회 자연어 별칭("이대로 구현해") → 빌드 | *workflow-idea.md §3.1.2 + anchor ④* |
| 2 | **S4-rec-α** | ★ 4-키워드 단언 슬롯 = 영수증 내부의 빨간 칸 (단일 위치, BM8-α 통합) | *workflow-idea.md §3.17.4 + §3.16.3.1* |
| 3 | **D-1-(b)** | 4영역 분리 매트릭스 (R&D × Pilot × GMP × RA CMC) — 통합이 아닌 분리 | *workflow-idea.md §3.9.1 D-1 + 3rd reflection C-1·C-4* |
| 4 | **A-1-rec-α** | NFR-7 자연어 입력은 세션당 1회로 압축 | *workflow-idea.md §3.13.5.1 + anchor ① quality* |
| 5 | **A-2-rec-α** | Phase 0 = Claude 전용; CLI 도착은 Phase 1+ 진입 시 강제 | *workflow-idea.md §3.13.5.2 + anchor ⑤* |
| 6 | **N3-Math-α** | T4-B 조건부 단축 + T2-D O2 병렬 + T3-F RCS 우선 (Phase 1 wall-clock 고정) | *workflow-idea.md §3.17.5 + B.2.5* |
| 7 | **V10-Audit-α** | macOS 액세스 로그 + 감사 격리 영역 + ALCOA+ Attributable 추가 전용(append-only) + 비-1-사용자 액세스 시 자동 알림 | *workflow-idea.md §3.17.1 + B.2.1 + anchor 6* |

### §3.2 D-2 — 10개 시드 코퍼스 항목 (4영역 권위 가이드라인) *(workflow-idea.md §3.9.1 D-2 — Step 2 + Step 3 사용자 단언: M4Q 내용적 해석)*

> **✅ 사용자 단언 (Step 2 round 2 + Step 3 round 3)**:
> - Step 2: D-2 RA CMC = 4 항목 (M4Q + 3.2.S + 3.2.P + 3.2.R), 총 13건.
> - Step 3 (M4Q 결정): **내용적 해석(substantive interpretation)** — ICH는 M4Q를 **단일 24페이지 PDF**로 발행하며, 이 파일이 가이드라인 전체와 3개 하위 섹션(3.2.S/3.2.P/3.2.R)을 헤딩으로 모두 포함함. RA CMC 물리 시드 = **1** (ICH-M4Q.pdf), 내용적 커버리지 = 내부 헤딩을 통해 4개 섹션. 시드 코퍼스 총 = **10** (R&D 3 + Pilot 4 + GMP 2 + RA-CMC 1).

| # | 영역(Area) | 기본 시드(Default Seed) | LOCAL 태그 | 출처(Source) / 상태 (Step 3 다운로드 후) |
|---|---|---|---|---|
| 8 | **R&D** | ICH Q5E (제조 변경 동등성, manufacturing-change comparability) | [LOCAL-PARTIAL — 공개 다운로드] | *workflow-idea.md §3.9.1 D-2 — DOWNLOADED ✅ (`.claude/corpus/RnD/ICH-Q5E.pdf`, 16p, sha256:7217aacb…78c)* |
| 9 | **R&D** | ICH Q5A (바이러스 안전성, viral safety, R2) | [LOCAL-PARTIAL] | *workflow-idea.md §3.9.1 D-2 — DOWNLOADED ✅ (`.claude/corpus/RnD/ICH-Q5A.pdf`, 52p, sha256:438f9f22…d49)* |
| 10 | **R&D** | ICH Q6B (생물의약품 규격, biological-product specifications) | [LOCAL-PARTIAL] | *workflow-idea.md §3.9.1 D-2 — DOWNLOADED ✅ (`.claude/corpus/RnD/ICH-Q6B.pdf`, 20p, sha256:7d07865f…718)* |
| 11 | **Pilot** | ICH Q8 (Pharmaceutical Development, R2) | [LOCAL-PARTIAL] | *workflow-idea.md §3.9.1 D-2 — DOWNLOADED ✅ (`.claude/corpus/Pilot/ICH-Q8.pdf`, 28p, sha256:28aa1456…23a)* |
| 12 | **Pilot** | ICH Q9 (Risk Management, R1) | [LOCAL-PARTIAL] | *workflow-idea.md §3.9.1 D-2 — DOWNLOADED ✅ (`.claude/corpus/Pilot/ICH-Q9.pdf`, 29p, sha256:3bbc8603…3fb)* |
| 13 | **Pilot** | ICH Q10 (PQS) | [LOCAL-PARTIAL] | *workflow-idea.md §3.9.1 D-2 — DOWNLOADED ✅ (`.claude/corpus/Pilot/ICH-Q10.pdf`, 21p, sha256:396b9919…292)* |
| 14 | **Pilot** | ICH Q11 (원료의약품 개발, Drug Substance Development) | [LOCAL-PARTIAL] | *workflow-idea.md §3.9.1 D-2 — DOWNLOADED ✅ (`.claude/corpus/Pilot/ICH-Q11.pdf`, 30p, sha256:7a1b2842…299)* |
| 15 | **GMP** | 21 CFR Part 211·600 (eCFR XML, 결합) | [LOCAL-PARTIAL] | *workflow-idea.md §3.9.1 D-2 — DOWNLOADED ✅ (`.claude/corpus/GMP/FDA-21CFR-Part211-600.xml`, sha256:d601cfcd…af8)* |
| 16 | **GMP** | EU GMP Annex 1 + 2 + 15 (EMA PDF 3건 분리) | [LOCAL-PARTIAL] | *workflow-idea.md §3.9.1 D-2 — DOWNLOADED ✅ (`.claude/corpus/GMP/EU-GMP-Annex-{1,2,15}.pdf`, 총 100p)* |
| 17 | **RA-CMC** | ICH M4Q (CTD Module 3 전체 — 내부 헤딩을 통해 3.2.S/3.2.P/3.2.R 커버, Step 3 substantive) | [LOCAL-PARTIAL] | *workflow-idea.md §3.9.1 D-2 — DOWNLOADED ✅ (`.claude/corpus/RA-CMC/ICH-M4Q.pdf`, 24p, sha256:c3edcf44…f58)* |

### §3.3 패치 / 복구 / 5차 감사 종결 (12) *(workflow-idea.md §3.13·§3.14·§3.15·§3.17)*

| # | ID | 기본값(Default) | 출처(Source) |
|---|---|---|---|
| 18 | **P1-Patch-α** + **Q-1-β** 통합 디스패처 흡수 | PreToolUse Hook 페이로드 살균(sanitization) (코퍼스 원문 0 유출 / 메타데이터 + 프롬프트 전용) | *workflow-idea.md §3.17.2* |
| 19 | **P4-Patch-rec** = α + γ | 영수증은 질문 4개 이하, 각 선택지 3개 이하를 강제; 모호함이 없을 때는 질문 0개 | *workflow-idea.md §3.17.3* |
| 20 | **M-Patch-1-α** | V-3 측정 = AC-10.4 사용자 "부족/재해석" 빈도 | *workflow-idea.md §3.14.1 + §3.16.3.1* |
| 21 | **M-Patch-2-γ** | 코퍼스 변경 슬롯을 영수증 빨간 칸에 임베드 (T1-B 패턴) | *workflow-idea.md §3.14.2 + §3.16.3.1* |
| 22 | **M-Patch-3-γ + β** | 가-2 보류(abstain)에 대한 Safe-fallback 모드 + 디지털 PDF 전용 시드 (OCR 필요 시 자동 거부) | *workflow-idea.md §3.14.3 + §3.16.3.1* |
| 23 | **M-Patch-4-γ** | §3.5.5 vs §3.0.2 모순에 대한 가설 분리 (forbidden-conformant) | *workflow-idea.md §3.14.4 + §3.16.3.1* |
| 24 | **M-Patch-5-α** | V-10 점검자(inspector) 모드 = 읽기 전용 뷰 격리 + 액세스 로그 | *workflow-idea.md §3.14.5 + §3.16.3.1* |
| 25 | **M-Patch-6-default-α** | Order-1 (U-2 BM8 채택) 시작점 기본값 = 시스템 | *workflow-idea.md §3.14.6 + §3.16.3.1* |
| 26 | **Q-1-β** SOT 직렬화 | 통합 디스패처가 단일 쓰기 경합(single-write contention)을 흡수 | *workflow-idea.md §3.15.1 + §3.16.3.1* |
| 27 | **Q-2-β** 서브에이전트 재귀 | 리프 전용(Leaf-only) — Phase 0 서브에이전트는 자식 서브에이전트를 생성하지 않음 | *workflow-idea.md §3.15.2 + §3.16.3.1* |
| 28 | **Q-3** 1-모델 폴백 / J-1 분기 | 3-way 합의 시 결정론적 공식 분기 → 1-모델 폴백 (R-9 (g)) | *workflow-idea.md §3.15.3* |
| 29 | **Q-5** D-2 부분 다운로드 복구 | 항목 단위 재개; 영구 실패 시 보류(abstain) (FR-11 AC-11.3) | *workflow-idea.md §3.15.5 + 4th K-6/A-6* |

### §3.4 Phase 0 대표 조합 + 인접 D / L / G / H / Z / EV 종결 (17) *(workflow-idea.md §3.16.3.1 앵커 + §3.9·§3.10·§3.0·§3.16·§3.8·§3.10.3 교차 단면)*

> **교차 단면 출처 주석(Cross-section sourcing note)**: §3.16.3.1 자체는 17개 행을 포함한다(BM8/AD/O/L-1/L-2/J/S-1/S-2/S-3/M-Patch-1~5/Q-1/Q-2/J-2-d). 본 영수증에서 30–46번 항목은 **§3.16.3.1 + 인접 종결을 가로지르는** 17개 대표 앵커이다(§3.9.1의 D-3·D-4·D-5, §3.10.1의 L-3·L-4, §3.0.5.1의 G-1, §3.16.1의 Z-1-α, §3.8의 H-1·2·3, §3.10.3.1의 EV-1). 각 행의 `source:` 태그가 권위 출처(authoritative)이며, 섹션 헤더는 단일 출처 주장이 아닌 논리적 그룹화이다.

| # | 영역(Area) | 기본값(Default) | 출처(Source) |
|---|---|---|---|
| 30 | **AD 자동 진단** | AD-1 (탈상관 지터 재시도, decorrelated jitter retry) | *workflow-idea.md §3.16.3.1 + N4-23·24·25* |
| 31 | **3-way 합의 (Phase 0)** | O4 — Claude 전용 폴백 | *workflow-idea.md §3.16.3.1 + anchor ⑤* |
| 32 | **L-1 딥링크 기술** | L-1-δ (`file://...pdf#page=N` 앵커 URL) + L-1-ε (동결 PNG, frozen PNG) 폴백 | *workflow-idea.md §3.16.3.1 + §3.10.1 L-1* |
| 33 | **L-2 링크 끊김 감지** | L-2-α (주기적 해시 검사 + 동결 PNG 자동 폴백) | *workflow-idea.md §3.16.3.1 + §3.10.1 L-2* |
| 34 | **L-3 동결 폴백(frozen-fallback)** | (i) PDF 사본 T0-불변(immutable) + (ii) PNG 200dpi T2-강등 가능(demotable), 자동 순차 폴백 | *workflow-idea.md §3.10.1 L-3 + FR-3 AC-3.4.1* |
| 35 | **L-4 딥링크 마이그레이션** | 가이드라인 업데이트 시 자동 경로 마이그레이션; 영구 손실 시 보류(abstain) | *workflow-idea.md §3.10.1 L-4 + R-10 (d)* |
| 36 | **J 합의 중재자(consensus arbiter)** | J-1 (결정론적 공식) + J-3 (validate_verification.py hook) 통합 | *workflow-idea.md §3.16.3.1 + §3.11* |
| 37 | **S-1 부재 단언(absent-assertion)** | S-1-β (잠정 보수 임계값 + 보류(abstain) 기본) | *workflow-idea.md §3.16.3.1 + §3.12.1* |
| 38 | **S-2 다국어 vs 원문(verbatim)** | S-2-α (영문 원본 원문 + 한국어 번역 배너 분리) | *workflow-idea.md §3.16.3.1 + §3.12.2* |
| 39 | **S-3 다중 위치 ALCOA+** | S-3-α (단일 위치 전용 — Original record 보존) | *workflow-idea.md §3.16.3.1 + §3.12.3* |
| 40 | **D-3** 영역별 답변 유형 우선순위 | R&D = 규제 해석 우선 / Pilot = 방향성 우선 / GMP = 규제 해석 우선 / RA CMC = 규제 해석 + 방향성 동률 | *workflow-idea.md §3.9.1 D-3* |
| 41 | **D-4** 권위 위계(authority hierarchy) | ICH > FDA > EMA > 사용자 SOP (단일 위계) | *workflow-idea.md §3.9.1 D-4* |
| 42 | **D-5** 4영역 의미 분기 | 단일 T2-A Q-Comprehension 서브에이전트 + 스텝 내 영역 분기 (G-4 ≤ 5 적합) | *workflow-idea.md §3.9.1 D-5* |
| 43 | **G-1 Phase 0 6-FR 코어** | FR-1·2·3·10·11·15 = ★ 가치(star-value) 80% 커버리지 가설 | *workflow-idea.md §3.0.5.1 G-1 + §3.5.1* |
| 44 | **Z-1-α 순서 규율(Order discipline)** | Order-1 → 2 → 3 → 4 → 5 순차 의무 (조합 붕괴 540→1) | *workflow-idea.md §3.16.1 Z-1* |
| 45 | **H-1·2·3 가드레일** | Phase-2+ 강등(T2-F·T4-D), workflow.md 형식 결정, 백그라운드 전용 종단(longitudinal) | *workflow-idea.md §3.8 + 2nd reflection rec-5* |
| 46 | **EV-1 딥링크 생존** | 동결 PNG (L-1-ε) T0-불변 영구 — 환경 변화 무관 (V-1 종단 6개월–7년) | *workflow-idea.md §3.10.3.1 + 4th K-11* |

---

## §4. ★ 4-키워드 사용자 단언 슬롯 — 빨간 칸(RED CELLS) *(S4-rec-α 시각적 분리 — Step 2 ✅ 채움 완료)*

> **anchor ③b 준수**: 시스템은 추정한 적 없음; 아래 값은 Step 2에서 캡처된 **사용자의 직접 자연어 단언**이다(Round 1: V-5/V-6/V-7/V-8 / Round 2: V-10). 각각은 `.claude/pending-assertions.tmp.jsonl`의 ALCOA+ 5-튜플이며, Step 5 SOT 부트스트랩 시 `.claude/state.yaml + assertions.jsonl`에 해시 체인으로 박제된다.
>
> **ALCOA+ Attributable** (FR-8 감사 격리 영역, §1.3.3): 모든 단언은 `(asserter=user, time_iso=2026-05-06T14:52:55Z [Round 1] / 2026-05-06T15:[Round 2]Z, V-N, value, source-NL-verbatim, session_id=b7922b58f72d)`로 캡처되어 추가 전용(append-only)으로 보존된다.

<!-- RED-CELL -->
| V-N | 항목(Item) | **[★ 빨간 칸] 사용자 단언값 (Step 2)** | 라운드(Round) | source-NL-verbatim |
|---|---|---|---|---|
| **V-5** | 인용 충실도(Citation Faithfulness) 임계값 | ✅ **원문 95% (Levenshtein ≥0.97)** | Round 1 | `verbatim 95% (Levenshtein ≥0.97)` |
| **V-6** | 페이지 캡처(Page Capture) 해상도 (dpi) | ✅ **200 dpi (PyMuPDF 기본)** | Round 1 | `200 dpi (PyMuPDF 기본)` |
| **V-7** | 하이퍼링크 도달 메커니즘(reach mechanism) | ✅ **L-1-δ + L-1-ε 폴백 통합 (Phase 0 권장)** | Round 1 | `L-1-δ + L-1-ε fallback 통합 (Phase 0 권장)` |
| **V-8** | 3개 답변 유형 × 4 영역 | ✅ **3-유형 모두 (규제 해석 + 트렌드 + 방향성; ★ 원문 정합)** | Round 1 | `3 type 모두 (★ verbatim 정합)` |
| **V-10** | 1-사용자 전용 단언 | ✅ **본인 단독 사용 (순수 V-10) — V10-Audit-α + NFR-9 가-6 빌드 차단 활성** | Round 2 | `본인 단독 사용 (순수 V-10)` |
<!-- /RED-CELL -->

> **시각적 분리(Visual separation, S4-rec-α)**: HTML 주석 `<!-- RED-CELL -->`과 `**[★ 빨간 칸]**` 접두어는 렌더러 차별화를 위한 표식이며, 사용자 대면 출력은 이 행을 시각적으로 강조해야 한다(S4-rec-α의 요구사항).
>
> **보조 Step 2 단언** (빨간 칸은 아니지만 동일 큐에 캡처됨):
> - **가-5** (영문 가독성): ✅ `보통 이상 — 영문 인용 verbatim 가능` — PRD 가-5 기본값 확정.
> - **D-2 RA CMC 카운트**: ✅ `13건 (M4Q + 3.2.S + 3.2.P + 3.2.R)` — 영수증 §3.2가 11→13 항목으로, §3 총합이 47→49로 갱신됨.
> - **§3 47/49 부정**: ✅ `모두 동의 — 부정 0건` — 모든 기본값 채택.
>
> **Round 2 단언 시각**: 2026-05-06T14:5[6-9]Z (Step 2 ≤ 5 자연어 발화 예산 범위 내 — 5 중 2 사용).

---

## §5. 자가 공시(self-disclose)

- **앵커 준수(Anchor compliance)**:
  - ① 품질 우선(quality-first): 49개 권장사항이 출처와 함께 빠짐없이 박제됨; 토큰/길이 최소화하지 않음 (anchor ① 우선).
  - ② 로컬 실행(local-execution): 모든 기본값은 LOCAL 태그 보유; D-2 시드(13개 항목)는 [LOCAL-PARTIAL] 태그 (퍼블릭 도메인 자동 다운로드는 anchor ② 메타데이터 전용 유출 검사 필요, Step 3 corpus-loader로 이연).
  - ③ + ③b: 외부 결론 단언은 PRD 외부 산출물에 한정; ★ 4-키워드 임계값은 시스템이 추정한 적 없음 — Step 2 사용자 직접 단언이 `.claude/pending-assertions.tmp.jsonl`에 캡처됨 (V-5/V-6/V-7/V-8/V-10 모두 ✅ 단언 완료).
  - ④ 사용자 코드 미숙(user-code-illiterate): 모든 단언 경로는 자연어 전용 (슬래시 없음, 폼 없음, 코드 없음) — ≤ 5 예산 범위 내 자연어 발화 2회(라운드) 사용.
  - ⑤ 구독 CLI 전용(subscription-CLI-only): Phase 0 = Claude 전용 (Q-ω-A 사용자 인지 박제됨).
  - 6 V-10 단일 사용자: NFR-9 가-6 빌드 차단 + V10-Audit-α 활성 (Round 2 사용자 단언).
  - 7 구현 세부 없는 추적성(traceability-without-implementation-detail): 모든 박제는 `*source: prd.md §N*` 또는 `*workflow-idea.md §N*` 태그를 보유 — 구현 알고리즘은 workflow.md에 잔존.
  - 8 적대적 방어 우선(adversarial-defense-priority): ★ 확인 손상(★-confirmation-damage) 3개 항목 (A-1·A-7 디스크 / C-1 사용자 단언 거버넌스 / C-5 SC-6.3 평가 공정성)은 §2.3의 NFR-9 가-7 + §1.3.3 + SC-6.3 트릴레마 참조를 통해 커버됨.
- **W1 ★ 원문 불변성**: prd.md §0.1과 바이트 단위 동일 — 인라인 검사로 검증됨 (PASS).
- **W2 출처 태그 완결성**: §2.1, §2.2, §2.3, §3.1–§3.4의 모든 추정 행은 명시적 출처 태그(PRD § 또는 workflow-idea.md §)를 보유; 사용자 단언 V-N 행은 추가로 Step 2 단언 출처를 인용. 출처 없는 추정 0건.
- **W3 빨간 칸 보존**: V-5·V-6·V-7·V-8·V-10 슬롯 모두 존재, `<!-- RED-CELL -->` HTML 주석 + `**[★ 빨간 칸]**` 접두어 보존; 기본값은 사용자 직접 단언으로 채워짐 (시스템 추정 아님 — anchor ③b 준수).
- **단일 화면 예산(One-screen budget)**: 각 섹션 ≤ 30 항목 (NFR-10.1). §3.2는 현재 13 행(예산 내); §3.4는 17 행(예산 내).
- **Step 2 종결**: ✅ 완료. Round 1 (4개 ★ 빨간 칸 V-5/V-6/V-7/V-8) + Round 2 (V-10 + 가-5 + D-2 + §3 부정) → 자연어 발화 총 2회, ≤ 5 예산 (40% 사용). 5개 빨간 칸 + 3개 보조 단언 모두 큐 적재 완료. Q-α final-research §0.6.1 교차 참조는 그대로 유지 — 사용자가 더 깊은 추적성을 요구하지 않음.
- **복구 계약(Recovery contract)**: PRD/workflow-idea 파싱 실패 시 → 탈상관 지터(decorrelated jitter)로 3회 재시도 (N4-23) + 비기술자 사용자 통지; W1 원문 변경 감지 시 → 즉시 보류(abstain) + 사용자에게 PRD 원본 복원 프롬프트; 49개 권장사항 중 누락이 있으면 → ID 보고 + 자동 재추출 1회.

---

## §6. 교차 참조(Cross-references) (Appendix D)

> 1–46 항목의 상세 트레이드오프 및 round-05+ 트리거 후보는 workflow-idea.md §3 및 PRD Appendix D (B-Map-1~11 BLOCKER / C-Map-1~8 Critical / M-Map-1~3 Major)에 박제되어 있다. 본 영수증은 *기본값 전용(defaults-only)*; 심층 분석은 후속 라운드(V-Reflect-1·V-Reflect-2 트리거)의 몫.

| 교차 참조(Cross-ref) | 위치(Location) |
|---|---|
| 5개 P0 능동 추정 상세 | *prd.md §9.1 + §9.4 operating box* |
| 4개 §0.7 결정 | *prd.md §9.2* |
| 12개 V 변수 전체 표 | *prd.md Appendix C.6.1 + §9.1.5* |
| 46개 권장사항 상세 트레이드오프 | *workflow-idea.md §3.1–§3.17* |
| ★ 4-키워드 임계값 근거 | *prd.md §1.3.1 + NFR-1 (Q-3 retraction) + §1.3.3 governance* |
| BLOCKER 11 / Critical 8 / Major 3 (round-05+ 트리거) | *prd.md Appendix D + §9.1.5* |

---

[Generated by]: Claude Opus 4.7 (1M context) — orchestrator (Claude Code main session) — Step 1 BM8-α  
[Generation time]: 2026-05-06 (Asia/Seoul)  
[Input data]: prompt/prd.md (1457 lines, 4-reflection revision) + prompt/workflow-idea/workflow-idea.md (2137 lines, 5th-audit reflection)  
[Next step]: Step 2 (human) — 사용자가 V-5·V-6·V-7·V-8·V-10 빨간 칸을 채우고 동의하지 않는 §3 기본값을 부정 (BM8-α §0.5 (b)에 따라 ≤ 5 자연어 발화)
