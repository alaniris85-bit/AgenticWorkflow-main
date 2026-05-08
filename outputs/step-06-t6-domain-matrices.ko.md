---
type: step-6-t6-domain-matrices
generated: 2026-05-07
session_id: ef4421fcd1cb
agent: orchestrator (Claude Code main session, opus) — `@domain-architect` sub-agent NOT registered, orchestrator-direct fallback applied
dispatch_action: orchestrator-direct
inputs:
  - prompt/prd.md §3.1~§3.4 (18 scenarios across R&D, Pilot, GMP, RA-CMC)
  - prompt/workflow.md §6.0 (D-1~D-5 matrix anchor + 18-scenario seed-corpus mapping table)
  - .claude/corpus/index.yaml (10 records post-Step 3 substantive)
  - .claude/state.yaml (assertions_snapshot — D-3 primary per area, D-4 hierarchy)
outputs:
  - outputs/step-06-t6-domain-matrices.md (this file — 4 separated matrices per D-1-(b))
  - outputs/step-06-t6-domain-matrices.ko.md (translator)
star_link: 사용자 목적 1 verbatim "4영역 모두" 직접 + V-1·V-8 4영역 공통 본질 + C-1·C-4 ★ 확정 훼손 닫음
---

# Step 6 R-T6 라운드 — 4영역 분리 FR 매핑 매트릭스 (D-1-(b))

> **목적**: workflow.md Step 6 및 사용자 권고 ID-3(D-1-(b) 4영역 분리, 통합 아님)에 따라, 본 라운드는 영역별로 매트릭스 1개씩(R&D / Pilot / GMP / RA-CMC)을 산출하며 각 매트릭스는 시나리오 × FR-1~15로 구성된다. 산출물은 4개의 별도 표다. 권위 위계(D-4)와 답변 유형 우선순위(D-3)는 assertions_snapshot에 따라 박제되어 있다.

## §0. D-1 ~ D-5 결정 앵커 (Phase 0 채택)

| ID | 결정 | Phase 0 채택안 |
|---|---|---|
| **D-1** | 영역 분리 정책 | **(b) 4영역 분리 매트릭스(표 4개)** — 사용자 권고 ID-3 |
| **D-2** | 시드 코퍼스 수 | 10건 substantive (Step 3 round 3) — R&D 3 + Pilot 4 + GMP 2 + RA-CMC 1 |
| **D-3** | 영역별 답변 유형 우선순위 | R&D=interp / Pilot=direction / GMP=interp / RA-CMC=[interp, direction] (assertions_snapshot v8_primary_per_area) |
| **D-4** | 권위 위계 | ICH > FDA > EMA > 사용자 SOP (기본값 — 재정의 가능) |
| **D-5** | 도메인 의미 분할 계층 | Step 6 = 2계층(시나리오 분기) / Step 14 = 3계층(`@fact-checker` Phase 1+) |

## §1. R&D 영역 매트릭스 (5 시나리오 × FR-1~15)

> **주 답변 유형(D-3)**: `interp`(규제 해석)
> **시드 코퍼스**: ICH-Q5E, ICH-Q5A, ICH-Q6B (PDF 3건, .claude/corpus/RnD/)

| 시나리오 ID | 시나리오 | 답변 유형 | 호출되는 FR(주) | 호출되는 FR(부) | 시드 코퍼스 | Trace |
|---|---|---|---|---|---|---|
| **R&D-1** | 동등성 평가(배치/공정 변경) | interp | FR-4 (규제 해석) + FR-1·2·3 (인용·페이지·딥링크) | FR-10 (질문 이해), FR-13 (수신자: 상사·유관부서) | ICH-Q5E | `[trace:step-3 corpus-id=ICH-Q5E]` |
| **R&D-2** | 바이러스 안전성 시험 설계 | interp | FR-4 + FR-1·2·3 | FR-10, FR-13, FR-15 (PRD/리스크 변수에 대한 능동 추정) | ICH-Q5A | `[trace:step-3 corpus-id=ICH-Q5A]` |
| **R&D-3** | 생물의약품 규격 설정 | interp | FR-4 + FR-1·2·3 | FR-10, FR-14 (종단 — 배치 간 규격 드리프트) | ICH-Q6B | `[trace:step-3 corpus-id=ICH-Q6B]` |
| **R&D-4** | 원자재 변경 영향 평가 | interp + direction | FR-4 + FR-6 (direction) + FR-1·2·3 | FR-10, FR-13, FR-15 | ICH-Q5E + ICH-Q6B | `[trace:step-3 corpus-id=ICH-Q5E,ICH-Q6B]` |
| **R&D-5** | 안정성 시험 설계 | direction | FR-6 (direction 주) + FR-1·2·3 + FR-4 (interp 부) | FR-10, FR-14 | ICH-Q5A + ICH-Q6B | `[trace:step-3 corpus-id=ICH-Q5A,ICH-Q6B]` |

**커버리지**: 5/5 ✅. 모든 시나리오가 시드 코퍼스 1건 이상에 매핑된다.

## §2. Pilot 영역 매트릭스 (4 시나리오 × FR-1~15)

> **주 답변 유형(D-3)**: `direction`
> **시드 코퍼스**: ICH-Q8, ICH-Q9, ICH-Q10, ICH-Q11 (PDF 4건, .claude/corpus/Pilot/)

| 시나리오 ID | 시나리오 | 답변 유형 | 호출되는 FR(주) | 호출되는 FR(부) | 시드 코퍼스 | Trace |
|---|---|---|---|---|---|---|
| **Pilot-1** | 스케일업 설계 | direction | FR-6 + FR-1·2·3 | FR-10, FR-13 (수신자=유관부서) | ICH-Q8 | `[trace:step-3 corpus-id=ICH-Q8]` |
| **Pilot-2** | 리스크 분석 (FMEA/FTA) | direction | FR-6 + FR-1·2·3 + FR-4 | FR-10, FR-15 (리스크 모델 능동 추정) | ICH-Q9 | `[trace:step-3 corpus-id=ICH-Q9]` |
| **Pilot-3** | 품질경영시스템 (PQS) | direction | FR-6 + FR-1·2·3 + FR-4 | FR-10, FR-13, FR-14 | ICH-Q10 | `[trace:step-3 corpus-id=ICH-Q10]` |
| **Pilot-4** | 공정 변경 관리 | interp + direction | FR-4 + FR-6 + FR-1·2·3 | FR-10, FR-13, FR-15 | ICH-Q8 + ICH-Q10 | `[trace:step-3 corpus-id=ICH-Q8,ICH-Q10]` |

**커버리지**: 4/4 ✅. ICH-Q11(원료의약품 개발)은 코퍼스에 상주하지만 PRD §3.2의 Pilot 시나리오에 직접 결합되지 않으며, R&D-3(규격 설정)과 RA-1(CTD M3) 중첩 영역에서의 영역 간 인용을 위해 보류해 둔다.

## §3. GMP 영역 매트릭스 (5 시나리오 × FR-1~15)

> **주 답변 유형(D-3)**: `interp`
> **시드 코퍼스**: 21 CFR Part 211/600 (FDA-21CFR-Part211-600.xml) + EU GMP Annex 1/2/15 (PDF 3건, .claude/corpus/GMP/)

| 시나리오 ID | 시나리오 | 답변 유형 | 호출되는 FR(주) | 호출되는 FR(부) | 시드 코퍼스 | Trace |
|---|---|---|---|---|---|---|
| **GMP-1** | 미국 제조 GMP 컴플라이언스 | interp | FR-4 + FR-1·2·3 | FR-10, FR-13 (수신자=상사) | 21 CFR Part 211 | `[trace:step-3 corpus-id=FDA-21CFR-Part211-600]` |
| **GMP-2** | EU 무균 의약품 GMP | interp | FR-4 + FR-1·2·3 | FR-10, FR-13 | EU GMP Annex 1 | `[trace:step-3 corpus-id=EU-GMP-Annex-1-2-15 → Annex-1.pdf]` |
| **GMP-3** | 배치 제조 기록(BPR) 작성 | interp | FR-4 + FR-1·2·3 + FR-7 (사람 사인오프) | FR-10, FR-13, FR-8 (audit) | 21 CFR Part 211 | `[trace:step-3 corpus-id=FDA-21CFR-Part211-600]` |
| **GMP-4** | 일탈 / CAPA 처리 | interp + direction | FR-4 + FR-6 + FR-1·2·3 + FR-7 | FR-10, FR-13, FR-8, FR-15 | 21 CFR Part 211 + EU GMP Annex 1 | `[trace:step-3 corpus-id=FDA-21CFR-Part211-600,EU-GMP-Annex-1-2-15]` |
| **GMP-5** | 클린룸 등급 관리 | interp | FR-4 + FR-1·2·3 | FR-10, FR-13, FR-14 (종단 — 환경 모니터링 추세) | EU GMP Annex 1 | `[trace:step-3 corpus-id=EU-GMP-Annex-1-2-15 → Annex-1.pdf]` |

**커버리지**: 5/5 ✅. EU GMP Annex 2(생물학적 제제)와 Annex 15(qualification & validation)는 코퍼스에 상주하며, 호출 시 R&D-2(바이러스 안전성, Annex 2)와 Pilot-3(PQS validation, Annex 15)의 영역 간 인용을 위해 보류한다.

## §4. RA-CMC 영역 매트릭스 (4 시나리오 × FR-1~15)

> **주 답변 유형(D-3)**: `[interp, direction]` (동률 — 둘 다 주)
> **시드 코퍼스**: ICH M4Q overall (내부 헤딩을 통해 Module 3.2.S, 3.2.P, 3.2.R 포함 — Step 3 substantive, .claude/corpus/RA-CMC/)

| 시나리오 ID | 시나리오 | 답변 유형 | 호출되는 FR(주) | 호출되는 FR(부) | 시드 코퍼스 | Trace |
|---|---|---|---|---|---|---|
| **RA-1** | CTD M3 작성 (3.2.S / 3.2.P) | interp | FR-4 + FR-1·2·3 + FR-7 | FR-10, FR-13 (수신자=규제기관 → workflow-idea §3.7 layer-B에 따라 Phase 2+) | ICH-M4Q (sections 3.2.S + 3.2.P) | `[trace:step-3 corpus-id=ICH-M4Q section_anchor=3.2.S/3.2.P]` |
| **RA-2** | EMA 공정 밸리데이션 심사 응답 | interp | FR-4 + FR-1·2·3 + FR-7 | FR-10, FR-13 (Phase 2+ 수신자), FR-15 (지연 — EMA PV Guideline은 현재 코퍼스 부재) | ICH-M4Q (overall) ⚠ EMA PV Guideline 코퍼스 부재 — abstain 또는 overall M4Q 폴백 | `[trace:step-3 corpus-id=ICH-M4Q + DEFERRED:EMA-PV-Guideline]` |
| **RA-3** | FDA 공정 밸리데이션 (3-batch validation) | interp + direction | FR-4 + FR-6 + FR-1·2·3 + FR-7 | FR-10, FR-13, FR-15 (지연 — FDA PV Guidance는 현재 코퍼스 부재) | 21 CFR Part 211 (GMP에서 영역 간) ⚠ FDA PV Guidance 코퍼스 부재 — abstain 또는 폴백 | `[trace:step-3 corpus-id=FDA-21CFR-Part211-600 + DEFERRED:FDA-PV-Guidance]` |
| **RA-4** | 변경 관리 (승인 후) | interp + direction | FR-4 + FR-6 + FR-1·2·3 + FR-7 + FR-15 | FR-10, FR-13, FR-14 (종단 — 변경 이력) | ICH-M4Q (section_anchor 3.2.R Regional Information) ⚠ EMA PV Guideline 코퍼스 부재 — abstain | `[trace:step-3 corpus-id=ICH-M4Q section_anchor=3.2.R + DEFERRED:EMA-PV-Guideline]` |

**커버리지**: 4/4, 단 ⚠ 플래그 2건. RA-2와 RA-4는 "EMA PV Guideline"을, RA-3는 "FDA PV Guidance"를 인용한다 — 이들은 workflow.md §6.0 앵커 표에 열거되었으나 Step 3에서 다운로드되지 않았다(D-2 사용자 단언 시드 목록이 M4Q 하위 섹션을 PDF 1건으로 축약했고, PV 특화 가이드라인은 Step 2 사용자 단언 매트릭스에 애초에 포함되지 않았다).

**정직한 공시 (앵커 ① 품질 + ⑦ 추적성)**: 아래 §6 섹션은 이 코퍼스 부재를 Step 7+ 트리거 후보로 문서화한다.

## §5. 영역 간 인용 맵 (D-5 layer-2 시나리오 분기)

한 영역의 시나리오가 다른 영역 코퍼스의 증거를 요구할 때:

| 발신 영역 | 발신 시나리오 | 영역 간 인용처 | 인용 코퍼스 | 사유 |
|---|---|---|---|---|
| Pilot | Pilot-3 (PQS) | GMP | EU GMP Annex 15 (Qualification & Validation) | PQS 밸리데이션 요구사항 |
| RA-CMC | RA-1 (CTD M3) | R&D | ICH Q6B (specifications) | M3.2.S.4 규격 교차 참조 |
| RA-CMC | RA-3 (FDA PV) | GMP | 21 CFR Part 211 §211.110 (process validation) | FDA PV 법적 앵커 |
| R&D | R&D-3 (specifications) | Pilot | ICH Q11 (drug substance development) | 규격 근거가 Q11에서 도출 |

**Step 13/14 의무사항**(하류용 기록): 모든 답변은 어느 영역의 코퍼스에 근거하는지 선언해야 한다. 영역 간 인용은 trace에 *양쪽* 코퍼스 ID 모두를 요구한다.

## §6. 정직한 한계 및 Step 7+ 트리거 후보

| # | 이슈 | 심각도 | Step 7+ 트리거 |
|---|---|---|---|
| 1 | EMA PV Guideline + FDA PV Guidance가 Step 3 코퍼스에 부재 (RA-2 / RA-3 / RA-4 부분) | Warning | Step 7 R-Order에서 D-2를 12 시드(PV 가이드라인 2건 추가)로 확장하는 협상 가능 — Step 2 사용자 단언 매트릭스에 미포함이므로 사용자 입력 필요 |
| 2 | ICH-Q11이 코퍼스 상주이나 직접 매핑되는 Pilot 시나리오 없음 | Suggestion | D-5 영역 간 인용 맵(§5)이 이를 커버; 즉각 수정 불필요 |
| 3 | EU GMP Annex 2(생물학적 제제) + Annex 15(밸리데이션)가 코퍼스 상주이나 부수적 사용에 한정 | Suggestion | #2와 동일 — D-5 §5에서 영역 간 처리 |
| 4 | `@domain-architect` 서브에이전트 미등록 (workflow.md 사양은 등록 가정) | Warning | Step 3·4와 동일 패턴(corpus-loader/health-check 미등록): orchestrator-direct 폴백 적용; Phase 2+의 무거운 도메인 추론을 위해서는 세션 재시작 또는 범용 폴백 유지 고려 |

## §7. 검증 결과 (workflow.md Step 6 V-1~V-5 기준)

| 게이트 | 사양 | 결과 |
|---|---|---|
| V-1 구조적 완전성 | 4영역 × FR 매핑, 18 시나리오 | ✅ PASS (R&D 5 + Pilot 4 + GMP 5 + RA-CMC 4 = 18) |
| V-2 기능적 목표 | D-1-(b) 4영역 분리 매트릭스(표 4개) | ✅ PASS (§1·§2·§3·§4의 별도 표 4개, 통합 표 아님) |
| V-3 데이터 일관성 (D-3) | R&D=interp / Pilot=direction / GMP=interp / RA-CMC=interp+direction | ✅ PASS (assertions_snapshot.v8_primary_per_area에 따름) |
| V-4 단계 간 추적성 | 각 시나리오가 `[trace:step-3 corpus-id=...]`를 보유 | ✅ PASS (18/18 trace, ⚠ DEFERRED 마커 3건은 정직하게 플래그) |
| V-5 사용자 권고 ID-3 (D-1-(b)) | 직접 적용 | ✅ PASS (헤더 + §0 D-1 행) |

## §8. 앵커 준수

- **앵커 ①** quality-first: 4개의 분리된 전체 내용 매트릭스(축약 없음), DEFERRED 마커는 정직하게 공시.
- **앵커 ②** local-only: 입력은 `.claude/corpus/index.yaml` 및 PRD에 한정 — 외부 유출 0바이트.
- **앵커 ③b** ★-키워드 임계값 미추정: 본 매트릭스에 V-5/6/7/8 임계값 단언 없음.
- **앵커 ④** user-code-illiterate: 설치 없음, 슬래시 명령 요구 없음.
- **앵커 ⑥** V-10 단일 사용자: 매트릭스는 한 사용자의 QA 직무용.
- **앵커 ⑦** traceability: 모든 시나리오가 Step 3 코퍼스 ID에 결합된 `[trace:...]` 마커를 보유.
- **앵커 ⑧** adversarial-defense: 코퍼스 부재(RA-2/3/4 ⚠)를 날조하지 않고 정직하게 표면화.

---

[Generated by]: Claude Opus 4.7 (1M context) — orchestrator (Claude Code main session) — Step 6 R-T6 (orchestrator-direct fallback for unregistered `@domain-architect`)
[Generation time]: 2026-05-07 (Asia/Seoul)
[Next step]: Step 6.5 Order-1~5 dependency graph (이미 workflow.md 사양에 포함 — 별도 산출 파일 없음) → Step 7 R-Order 라운드 (U-1~5 결정 + 권고 채택)
