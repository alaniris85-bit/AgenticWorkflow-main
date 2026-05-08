---
type: step-7-order-decisions
generated: 2026-05-07
session_id: 870157353269
agent: orchestrator (Claude Code main session, opus) — orchestrator-direct (Order決定 is orchestrator responsibility per workflow.md Step 7 spec)
dispatch_action: orchestrator-direct
inputs:
  - prompt/workflow.md §6.5 (Order-1~5 dependency graph) + §7 (Step 7 spec lines 619-668)
  - prompt/workflow-idea/workflow-idea.md §5.5 + §3.11 + §3.13.5 + §3.16
  - .claude/state.yaml (assertions_snapshot — Step 2 §3-negation:all = "모두 동의 — 부정 0건")
  - outputs/step-01-estimation-receipt.md (§3 47/49 → 46 user recommendations all adopted)
outputs:
  - outputs/step-07-order-decisions.md (this file)
  - outputs/step-07-order-decisions.ko.md (translator)
star_link: §1.3.3 audit closure + NFR-2 deterministic-formula isolation + V-5~V-8 assertion location + V-9 immediacy + user recommendations ID-1·2·15·16·17 direct application
---

# Step 7 R-Order Round — U-1~5 결정 + 권고안 채택

> **종결 모드**: 5개 U-결정(U-1, U-2, U-3, U-4, U-5)은 모두 Step 2 §3 47/49 사용자 단언 `"모두 동의 — 부정 0건"`(assertions.jsonl 레코드 8)에 의해 **사전 결정**된 상태다. 이 Step 7 라운드는 결정을 공식적으로 구체화하고 ⓡ근거 + 제외된 대안을 기록한다. 신규 사용자 입력은 필요 없다.

## §1. U-1~U-5 결정표

| U-id | 결정 영역 | 채택안 | 출처 권고안 | 제외된 대안 | 근거 |
|---|---|---|---|---|---|
| **U-1** | ★ 단언 슬롯 위치 | **S4-rec-α — 추정 영수증 내부 빨간 칸 (단일 위치)** | recommendation #2 (S4-rec-α), Step 2 사용자 단언 | S4-rec-β (별도 게이트) / S4-rec-γ (첫 질문 직전) / 다중 위치 | 단일 위치는 ALCOA+ Original(단일 레코드) + S-3-α 부합 + NFR-7 예산 0(이미 영수증 내부)을 보존한다. Step 1에서 이미 구현됨. |
| **U-2** | BM8 진입 메커니즘 | **BM8-α — 영수증 + 자연어 별칭 ("이대로 구현해")** | recommendation #1 (BM8-α), Step 2 사용자 단언 | BM8-β (slash-command 우선) / BM8-γ (시스템 자가 판단) / BM8-δ (TUI) / BM8-ε (macOS 알림 딥링크) | 앵커 ④ (사용자 코드 비숙련) → 자연어가 slash보다 우선. Step 1에서 이미 구현됨. |
| **U-3** | 서브에이전트 수 (Phase 0) | **leaf only 4 서브에이전트 (G-4 ≤ 5 부합)** | workflow-idea §3.16.3.2 "G-4 sub-agent 수 점검: T2-A + T1-D + 기존 3 = 4 ≤ 5 ✅" | T6 스타일 6+ 서브에이전트 / 단일 메가 Orchestrator | Phase 0 단순성(G-4) + Q-2-β leaf-only 재귀 0. Phase 1+에서는 R-Phase1-A·B 트리거에 따라 증가 가능. |
| **U-4** | 3-way 합의 Phase 0 진입 | **Phase 1+로 연기 (Phase 0 = Claude 단독 — 앵커 ⑤ no-op)** | recommendation #5 (A-2-rec-α γ-3) Phase 0=Claude 단독/Phase 1+ 진입 차단, Step 2 사용자 단언 | O1 직렬 CLI 체인 / O2 병렬 / O3 Agent Team 스웜 — 모두 Codex/Gemini CLI 존재 필요 | Phase 0 = 단일 모델 (Q-ω-A 사용자 인지). Phase 1+ 진입은 R-Phase1-A에 따라 3-way를 트리거한다. NFR-2 환각 봉쇄는 **J-1 결정론적 공식**(§2 참조)으로 달성. |
| **U-5** | 부록 크기 임계값 | **≤ 본문 1.5배 (G-3 부합)** | workflow-idea §3.5 G-3 + §3.16 앵커 | 1.0배 (지나치게 빡빡 — 추적성 훼손) / 1.2배 (중간) / 무제한 (M-Map-3 리스크) | G-3은 본문↔부록 균형 + 앵커 7(구현 드리프트 없는 추적성)을 유지한다. M-Map-3에 따라 Round-05+ 자가 점검 의무. |

## §2. J-1~4 합의 중재자 (NFR-2 환각 봉쇄) — Phase 0 채택

> workflow.md Step 7 §7.0 (619-639행) + workflow-idea §3.11 기준.

| 옵션 | 중재자 | NFR-2 공식 | Phase 0 적합도 | 봉쇄력 | 채택 |
|---|---|---|---|---|---|
| **J-1** | **결정론적 공식 (코드)** — Levenshtein + enum 비교 | 공식 PASS = 합의 PASS | Claude 단독 단일 모델 + 공식 단독 검증 | ★ 강함 (공식 명시, LLM 의존 없음) | **✅ Phase 0** |
| J-2 | 별도 reviewer-agreement 서브에이전트 (부모 reviewer.md DNA) | 서브에이전트 의견 + 공식 | Phase 0에서 G-4 ≤5 위반 | ★★ 중간 | ❌ Phase 1+ R-Phase1-B로 연기 |
| J-3 | 격리된 외부 LLM (Codex / Gemini) | 외부 LLM 의견 | 앵커 ⑤ Phase 0 = Claude 단독 위반 | ★★ 중간 | ❌ |
| J-4 | 3-way 병렬 ≥ 2-of-3 | 다중 모델 합의 | Codex/Gemini 환경 필요 | ★★★ 강함 | ❌ Phase 1+ R-Phase1-A로 연기 |

**J-2-d 재귀 깊이 (Phase 1+ R-Phase1-B 활성화 시)**: ≤ 1회 단일 패스 (α/β/γ 중 β 옵션). 무한 재귀를 방지하면서 NFR-3 5분 예산을 충족.

## §3. 하위 권고안 채택 (Step 2 §3 47/49 = "모두 동의")

| 하위 권고안 | 채택 상태 | 영수증 항목 # | 근거 |
|---|---|---|---|
| **S-3-α** 단일 위치 단언 | ✅ 채택 | #39 | ALCOA+ Original 보존, 다중 위치 대안 기각 |
| **J-1** 결정론적 공식 | ✅ 채택 (Phase 0) | #36 | NFR-2 + 앵커 ⑤ + G-4 동시 PASS |
| **A-1-rec-α** NFR-7 세션 압축 1 발화 | ✅ 채택 | #4 | 품질 우선 + ★ 키워드 임계값 보존; 현재 Step-2/3 실제 사용 = 3 발화 (≤ 5 예산 내)이므로 1 발화 압축은 상한 지향 목표 |
| **A-2-rec-α γ-3** Phase 0 Claude 단독 / Phase 1+ CLI 필수 | ✅ 채택 | #5 | 앵커 ⑤ + Phase 0 진입 미차단 |
| **A-2-δ-α** 병렬 + ≤30s | ✅ 채택 (Phase 1+ 활성화) | (A-2-rec-α에 포함) | NFR-3 wall-clock 하 지연 |
| **M-Patch-1-α** V-3 측정 = AC-10.4 사용자 빈도 | ✅ 채택 | #20 | 영수증 §2.3 V-3 행이 이미 AC-10.4를 인용 |
| **M-Patch-2-γ** 영수증 빨간 칸의 corpus-change 슬롯 | ✅ 채택 | #21 | T1-B 영수증 패턴; 향후 재수집 경로 |
| **Z-1-α** Order-1 → 2 → 3 → 4 → 5 순차 강제 | ✅ 채택 | #44 | 조합 폭발 540 → 1로 축소(K-3 종결); 본 Step 7 자체가 이 순서를 준수 |
| **전체 46건 (49→46) 권고안** | ✅ "모두 동의 — 부정 0건" | §3 47/49 | Step 2 R2 사용자 단언 |

## §4. Order 의존 그래프 부합 (workflow.md §6.5)

> Step 6.5 앵커 기준: Order-1 → Order-2 → Order-3 → Order-4 → Order-5 순차.

| Order | U-id | 상태 | 트리거 |
|---|---|---|---|
| Order-1 | U-2 (BM8 진입) | ✅ Step 1에서 COMPLETED (BM8-α 채택) | M-Patch-6-default-α (recommendation #25) |
| Order-2 | U-1 (★ 슬롯 위치) | ✅ Step 2에서 COMPLETED (S4-rec-α 빨간 칸 사용자 1라운드에서 채움) | Order-1 이후 (BM8-α가 영수증을 운반체로 결정) |
| Order-3 | U-4 (Phase 0의 3-way) | ✅ Step 7에서 COMPLETED (Phase 1+로 연기) | Order-1·2 이후 (Phase 0 서브에이전트 예산 확정) |
| Order-4 | U-3 (서브에이전트 수) | ✅ Step 7에서 COMPLETED (leaf-only 4) | Order-3 이후 (3-way 활성화 상태 확정) |
| Order-5 | U-5 (부록 임계값) | ✅ Step 7에서 COMPLETED (≤ 본문 1.5배) | Order-4 이후 (workflow.md 크기 추정 가능) |

**순차 규율 점검**: 5개 Order 모두 의존 순서대로 종결됨. ✅ Z-1-α PASS.

## §5. 검증 결과 (workflow.md Step 7 V-1~V-4 기준)

| 게이트 | 사양 | 결과 |
|---|---|---|
| V-1 구조적 완전성 | U-1~5 5/5 종결 | ✅ PASS |
| V-2 기능 목표 | 5개 결정 모두 사양 부합 | ✅ PASS (S4-rec-α / BM8-α / leaf-only-4 / Phase 1+ 연기 / 본문 1.5배) |
| V-3 데이터 일관성 S-3 | 단일 위치 채택 | ✅ PASS (S-3-α 채택) |
| V-4 단계 간 추적성 | J-1 + A-1-rec-α + A-2-rec-α γ-3 + A-2-δ-α 모두 박제 | ✅ PASS (§§2-3 명시) |

## §6. 정직한 한계 및 Step 8+ 트리거 후보

| # | 이슈 | 심각도 | 트리거 |
|---|---|---|---|
| 1 | A-1-rec-α "NFR-7 ≤ 1 발화/세션"은 지향 목표; 실제 Step 2 + 3은 3 발화 사용 (≤ 5 예산 내) | 제안 | Step 13 (운영 응답 사이클) → 라이브 측정; ≥ 5 빈도 감지 시 R-Phase1 회고 트리거 |
| 2 | J-2-d 깊이 ≤ 1을 Phase 1+로 연기 — Phase 0은 재귀 0이라 다소 엄격하지만 앵커 ⑤ + Q-2-β 안전 | 수용 가능 | Phase 1+ R-Phase1-B 활성화 |
| 3 | U-4 Phase 1+ 연기로 NFR-2를 J-1 결정론적 공식 단독에 의존; J-1이 미묘한 환각 유형을 놓치면 두 번째 시야 부재 | 주시 | Step 14 다층 게이트 L1.5 pACS 포착 + reviewer 에이전트 (필요 시) |
| 4 | EMA PV / FDA PV 코퍼스 공백 (Step 6에서 이월) — Step 7 확장 미승인 (D-2 사용자 단언 10 → 12 변경 필요, 사용자 입력 요구) | 주시 | Phase 0 빌드가 이 부분에서 걸리면 Step 8 R-Convergence에서 사용자 결정 항목으로 표면화 가능 |

## §7. 앵커 부합

- **앵커 ①** 품질 우선: 5건 + 하위 권고안 채택 모두 정당화, 지름길 없음.
- **앵커 ②** 로컬 한정: 결정표는 로컬 출처(workflow.md, workflow-idea, state.yaml, 영수증)에서 생성 — 외부 송출 0바이트.
- **앵커 ③b** ★ 임계값: 신규 V-5/6/7/8 수치 단언 없음 — 해당 단언은 assertions_snapshot에 사용자 단언으로 남음.
- **앵커 ④** 사용자 코드 비숙련: 모든 결정은 사용자 자연어 단언(Step 2)을 참조하며 slash/form 요구가 없음.
- **앵커 ⑤** 구독 CLI 한정: Phase 0 = Claude 단독 확인 (U-4 연기); Phase 1+ 진입 = CLI 필수 (A-2-rec-α γ-3).
- **앵커 ⑥** V-10 단일 사용자: 스냅샷 박제 유지.
- **앵커 ⑦** 추적성: 모든 채택이 출처 권고안 # + Step 2 단언 + workflow.md/workflow-idea § 앵커를 인용.
- **앵커 ⑧** 적대적 방어: J-1 결정론적 공식이 단일 모델 환각 공모를 방지; §6 정직한 한계가 잔여 공백을 표면화.

---

[Generated by]: Claude Opus 4.7 (1M context) — orchestrator (Claude Code main session) — Step 7 R-Order  
[Generation time]: 2026-05-07 (Asia/Seoul)  
[Next step]: Step 8 R-Convergence 라운드 — Phase 0 단일 대표 조합 17개 영역 사용자 확인 (영수증 §3.4 항목 30–46에 이미 사전 박제됨)
