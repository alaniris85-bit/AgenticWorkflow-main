---
type: cross-cutting
analysis-kind: framework-deviation
round: round-03
sources:
  - ../../../Coding_Implementation_DeepDive_PRD_Teammate_Executable.md
  - ../00-context/teammate-config.md
  - ../00-context/assumption-axis.md
created: 2026-04-27
purpose: framework 원본 (5 teammate × Branch X.1+X.2 = 10 sub-Branch)와 본 라운드 실행 (8 teammate 변형)의 차이를 박제. 사용자 사전 보고 사항 기록
local-execution-conflict: false
---

# Round 03 — Framework Deviation Audit

> 사전 보고 사항: 본 라운드는 framework 원본을 그대로 따르지 않고 **8 teammate 변형**으로 실행됨. 본 파일은 그 변형 사유·영향·정합성을 박제. 절대 기준 ① (재사용성) + ③ (승인 후 산출) 정합 확보용.

## 1. Framework 원본 (`Coding_Implementation_DeepDive_PRD_Teammate_Executable.md` PHASE 1)

원본 구성: **5 teammate × Branch X.1+X.2 = 10 sub-Branch**

| Teammate | Branch X.1 | Branch X.2 |
|---|---|---|
| Workflow Script Architect | 1.1 Declarative | 1.2 Procedural |
| Agent Orchestration Coder | 2.1 Centralized | 2.2 Distributed |
| Skills & Hooks Developer | 3.1 General-Purpose | 3.2 Workflow-Specific |
| Verification & Quality Coder | 4.1 Strict | 4.2 Selective |
| State & Recovery Coder | 5.1 File-Based | 5.2 Structured State Machine |

원본 PHASE 1 외: PHASE 2 (4 토론), PHASE 3 (3 시나리오), PHASE 4 (통합) — 본 라운드 모두 미실행 (1·2차 패턴 동일).

## 2. 본 라운드 실행 (8 Teammate 변형)

| ID | Teammate | Framework 매핑 | 변형 사유 |
|---|---|---|---|
| 1 | Workflow + Orchestration Architect | **결합** Branch 1.1+1.2+2.1+2.2 (4 → 1) | workflow.md 결정과 오케스트레이션 결정이 강결합 (workflow.md가 오케스트레이션을 명시). 분리 시 동일 도메인 두 번 분석 → 토큰·시간 낭비 + 통합 결론 늦어짐 |
| 2 | Local RAG Specialist | **NEW (framework 외)** | framework 5 teammate 만으로는 *페이지 정확 인용*의 핵심 차별점(코퍼스 인입+임베딩+검색)을 깊이 다룰 수 없음. 도메인 임계 |
| 3 | Citation & Page-Capture Specialist | **NEW (framework 외)** | 동일 사유 — *페이지 캡처+하이라이트+하이퍼링크+verbatim 검증*의 코드 수준 깊이 |
| 4 | Skills/Hooks/Commands Developer | Branch 3.1+3.2 결합 | framework 패턴 그대로 (양 극단 동시 책임) |
| 5 | Verification & Quality Coder | Branch 4.1+4.2 결합 | framework 패턴 그대로 |
| 6 | State & Recovery Coder | Branch 5.1+5.2 결합 | framework 패턴 그대로 |
| 7 | Web Research Integrator | **NEW (framework 외)** | "산업 트렌드"가 시스템 핵심 요구. framework 5명 어디에도 명시 없음 |
| 8 | Adversarial Coverage-Gap Auditor | **NEW (framework PHASE 4 역할 별도 teammate화)** | framework 원본은 PHASE 4 통합에서 역방향 점검을 내포. 본 라운드는 1·2차 자기 점검 3층위 패턴(역방향) 정합성 위해 별도 teammate화. anchor ① (품질) 강화 |

## 3. 변형의 영향

### 3.1. 깊이 측면 (절대 기준 ① 정합)

- **+이득**: 도메인 임계 분기 3개(RAG/Citation/Web) 추가로 *페이지 정확 인용 + 산업 트렌드*에 대한 코드 수준 깊이 확보. framework 원본만 실행했다면 PRD 작성 시 도메인 답변 부재로 재실행 필요했을 것.
- **+이득**: 역방향 분기(T8) 별도화로 다른 7 teammate가 놓친 20개 갭 식별 — 1·2차 자기 점검 3층위 정합.
- **-손실**: framework 원본의 5×2=10 sub-Branch 양 극단 동시 책임 패턴이 일부 깨짐 — T2(RAG)/T3(Citation)/T7(Web)/T8(Adversarial)은 단일 영역 깊이만 (양 극단 비교 없음). 단 본 영역들은 *대안 탐색*보다 *통합 스택 결정*이 의미 있음 (T2 결정적 RAG 스택 권고 vs 비결정적 RAG 스택 비교는 의미 적음).

### 3.2. 비교 가능성 (절대 기준 ① 재사용성)

- **+이득**: T1, T4, T5, T6은 framework Branch X.1+X.2 결합으로 본 라운드 4개 + framework 원본 5개와 매핑 가능 (정합 1:1).
- **-손실**: T2, T3, T7, T8 4개는 framework 매핑 부재 — 원본 framework 5×2 그대로 재실행 시 본 라운드 결과 직접 비교 불가능.

### 3.3. 종합 단계 영향

- **단순화**: 8 teammate 결과를 그대로 종합 입력으로 사용. framework 원본 매핑 시 T2/T3/T7/T8을 어디에 매핑할지 결정 필요 — 종합 단계 추가 작업.
- **확장 가능**: 4-5차에서 framework 원본 그대로 5×2 재실행 시, 본 라운드 8개와 비교하여 변형의 valid/invalid 검증 가능.

## 4. 임의 변경 금지 원칙 (절대 기준 ③) 준수 확인

본 파일이 박제하는 것은 **framework 원본을 임의 수정한 것이 아니라**, framework 원본의 *PHASE 1 패턴*을 *부분 채택* + *부분 확장* 한 결정이다.

- ✅ **Framework 원본 변경 없음**: `Coding_Implementation_DeepDive_PRD_Teammate_Executable.md` 파일 자체는 수정하지 않음.
- ✅ **저장 규칙 변경 없음**: `_meta/naming-convention.md` + `_meta/manifest.yaml` 스키마 모두 그대로 적용 (teammate-id 1-8은 1자리 숫자 규칙 내).
- ⚠️ **Framework PHASE 1 5×2 패턴 부분 미준수**: T2/T3/T7/T8 4개는 양 극단 sub-Branch 동시 책임 미적용. 본 라운드 README + assumption-axis + 본 파일에서 명시 박제.

## 5. 사용자 권장 결정 (PRD 진입 전)

본 변형을 *수용*할지 *재실행 (framework 원본 5×2 그대로)*할지 사용자 결정:

| 옵션 | 비용 | 영향 |
|---|---|---|
| **수용** (현 8 teammate 변형 유지) | 추가 비용 0 | 종합 단계 진입 가능. T2/T3/T7/T8 framework 매핑 부재는 종합 시 추가 작업 |
| **재실행** (framework 원본 5×2 = 10 sub-Branch) | round-04 트리거 + 5 teammate 추가 실행 | framework 정합 확보. 본 라운드 결과는 *비교 baseline*으로 활용 |
| **부분 재실행** (T2/T3/T7/T8을 framework Branch X.1+X.2 형태로 재구성) | round-04 트리거 + 4 teammate 재실행 | 절충 — framework 정합 + 도메인 깊이 모두 확보 |

본 라운드 저장은 **수용 가정** 하에 완료. 사용자가 *재실행* 또는 *부분 재실행*을 선택하면 별도 라운드 트리거 진행.

## 6. 4-5차 라운드에 미치는 영향

- **round-04 PHASE 2 토론** 트리거 시: 본 8 teammate 결과를 토론 입력으로 사용 (framework Branch 2.A-D 4개 가치관에 본 8 teammate 결과 매핑).
- **round-05 PHASE 3 시나리오** 트리거 시: Full-Defensive / Balanced / Rapid-Prototype 3개 시나리오에 본 8 teammate 권고 적용.
- **framework 원본 5×2 재실행** 트리거 시: 본 라운드와 별도 round-N 진입.
