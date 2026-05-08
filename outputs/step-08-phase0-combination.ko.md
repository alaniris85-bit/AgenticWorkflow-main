---
type: step-8-phase0-combination
generated: 2026-05-07
session_id: fa47aedea4e4
agent: orchestrator (Claude Code main session, opus) — orchestrator-direct
dispatch_action: orchestrator-direct
inputs:
  - prompt/workflow.md §8.0 (17 areas explicit) + §8 Step 8 spec (lines 671-739)
  - prompt/workflow-idea/workflow-idea.md §3.16.3.1 (Z-3 single representative combination 17)
  - .claude/state.yaml decisions.order_round (U-3 = leaf-only 4 sub-agents)
  - outputs/step-07-order-decisions.md (J-1 + Z-1-α)
outputs:
  - outputs/step-08-phase0-combination.md (this file)
  - outputs/step-08-phase0-combination.ko.md (translator)
star_link: G-1 simplicity + ★ 5-element 80% coverage hypothesis + 540+ combinatorial collapse + V-3·V-5·V-7·V-9 direct
---

# Step 8 R-Convergence Round — Phase 0 단일 대표 조합 (17 영역)

> **Z-1-α 채택** (workflow.md §8.0 + 권고안 #44 기준): Phase 0 = 17 영역에 걸친 1개 조합 (540+ 조합 → 1, K-3·K-9 종결). 사용자 확인은 Step 2 §3 47/49 = "모두 동의 — 부정 0건"을 통해 흡수됨 (assertions.jsonl 기록 8). 새 빨간 칸 불필요.

## §1. 540+ 조합 수학 (workflow.md §8.0)

```
4 sub-agents × 4 hooks × 3 slash × 3 area-separation × 7 V-N thresholds × 7 NFR × M-Patch variants
≈ 540+ combinations (theoretical upper bound)

→ Z-1-α: collapse to 1 representative combination
→ 539 combinations pruned via Phase 0 simplicity hypothesis G-1
```

## §2. Phase 0 단일 대표 조합 — 17 영역 (workflow.md §8.0 원문)

| # | 영역 | 채택 | Phase 0 상태 | 근거 |
|---|---|---|---|---|
| **1** | Functional component: Q-Comprehension (T2-A) | active | sub-agent | V-3 직접 (B-Map-1 종결) — leaf-only Phase 0 서브에이전트 #1 |
| **2** | Functional component: Citation-Gate (T4-A) | active | orchestrator + L1 verification hook 내부 구현 | V-5·V-6·V-7 직접 — *U-3 기준 별도 서브에이전트 아님* (orchestrator-direct + verification 스택에 흡수) |
| **3** | Functional component: Multi-Verifier (T4-B) | active | L0/L1/L1.5/L2 verification 스택으로 구현 (영역 #12-15) | NFR-2 환각 봉쇄 — J-1 결정론적 공식 경유 |
| **4** | Functional component: Recipient-Formatter (T2-B) | active (Phase 0 = 2 수신자) | T2-A Q-Comprehension answer-shaping 내부 구현 | V-2 직접 (상사·유관부서); 수신자 수 증가 시 Phase 1+에서 별도 서브에이전트로 분리 가능 |
| **5** | Hook: `block_destructive_commands.py` | active | parent-inherited hook | 앵커 ② 집행 (네트워크 유출 + 시스템 파괴 차단) |
| **6** | Hook: `security_sensitive_file_guard.py` | active | parent-inherited hook | 보안 민감 파일 12 패턴 (PostToolUse) |
| **7** | Hook: `q1_dispatcher` (Q-1-β 통합) | Step 11 자식 빌드용 **planned** | 신규 hook (권고안 #19 기준 P1-Patch-α + Q-1-β 통합) | G-5 ≤ 3 hooks 예산 |
| **8** | Slash: `/build-prd` (BM8-α alias) | active | parent-inherited slash | NFR-7 진입 메커니즘 |
| **9** | Slash: `/proceed-planning` | Step 11 자식 빌드용 **planned** | Phase 1 → Phase 2 전이용 신규 slash | 부모의 `/proceed-*` 패턴 재사용 |
| **10** | Slash: `/inspector-demo` | **inactive Phase 0** | H-1 가드레일 기준 Phase 1+ 활성화 | T2-F 서브에이전트 팀 (FR-12) 연기 |
| **11** | MCP servers | **0** | Phase 0에 해당 없음 | G-7 준수 |
| **12** | Verification: L0 Anti-Skip | active | parent-inherited (Step 14 자식 사용) | 답변 누락 방지 |
| **13** | Verification: L1 Verbatim (Levenshtein ≥ 0.97) | active | parent-inherited validation gate | NFR-1 + V-5 사용자 단언 임계값 |
| **14** | Verification: L1.5 pACS F/C/L (min ≥ 0.7 Phase 0) | active | parent-inherited self-rating | 차원별 생성기 신뢰도 추적 |
| **15** | Verification: L2 `@reviewer` | active (Phase 0 단일 — Phase 1+ 에서 `@fact-checker` 추가) | parent-borrowed 서브에이전트 #2 | 적대적 L2 강화 품질 |
| **16** | Fallback: Failover Matrix 5 시나리오 | active | Step 17 자식 사용 | R-9 (f) 장애 / (g) 만료 / NFR-2 fallback 표시 |
| **17** | Audit: ALCOA+ 9-property + hash chain (N4-27) | active | parent-inherited 패턴 (이미 `assertions.jsonl`에 적용) | Step 15 자식 audit log |

## §3. U-3 정합 (4 서브에이전트 열거)

Step 7 U-3 결정에 따라: Phase 0은 **4개 leaf-only 서브에이전트**를 가진다. §2와의 매핑:

| 서브에이전트 | §2의 영역 # | 구현 형태 |
|---|---|---|
| (1) **T2-A** Q-Comprehension | #1 | 신규 서브에이전트 (Step 11 자식 빌드) |
| (2) **@translator** | parent-borrowed | EN→KO 번역 (Steps 1, 3, 4, 5, 6, 7에서 이미 사용) |
| (3) **@reviewer** | #15 | 적대적 L2 (Step 14 자식 사용) |
| (4) **@fact-checker** | (Phase 1+ 연기 — Phase 0 = 단일 L2만) | Step 8 영역 #15 기준 Phase 1+ 활성화 |

**참고**: T4-A Citation-Gate (#2) + T4-B Multi-Verifier (#3) + T2-B Recipient-Formatter (#4)는 T2-A + verification 스택(hooks + 영역 #12-15) 내부에 구현된 *기능 컴포넌트*이며, U-3 leaf-only-4 준수에 따라 별도 서브에이전트가 아니다. workflow.md §8.0의 "Sub-agent: T4-A …" 표현은 *기능*을 가리키며 *격리 형태*가 아니다.

## §4. G-1·4·5·6·7 준수 산술

| Gate | 사양 | Phase 0 실측 | 결과 |
|---|---|---|---|
| **G-1** ★ 5-element 80% 커버리지 가설 | V-1·V-5·V-6·V-7·V-9 ≥ 4/5 active | V-5/V-6/V-7 ✅ 사용자 단언 (영역 #2/#13) + V-9 ✅ NFR-3 wall-clock + V-1 연기 (종단 — 운영 중 측정) → 4/5 | ✅ PASS (80%) |
| **G-4** sub-agents ≤ 5 | leaf-only 4 (U-3 기준) | T2-A + @translator + @reviewer + @fact-checker (마지막은 Phase 1+) → 4 | ✅ PASS |
| **G-5** hooks ≤ 3 | 신규 hook ≤ 3 | q1_dispatcher (Q-1-β 통합) = Phase 0용 신규 hook 1개; #5/#6은 parent-inherited (자식 예산에 미산입) | ✅ PASS (1 ≤ 3) |
| **G-6** slash ≤ 3 | 신규 slash ≤ 3 | `/build-prd` (parent) + `/proceed-planning` (신규) + `/inspector-demo` (Phase 1+) → Phase 0 신규 1개 | ✅ PASS (1 ≤ 3) |
| **G-7** MCP servers | 0 | 0 | ✅ PASS |

## §5. NFR-7 ≤ 10 자연어 발화 산술

Step 8 사양 산식:

| Phase 0 단계 | NL 발화 수 | 출처 |
|---|---|---|
| Step 1 빌드 트리거 ("이 PRD로 만들어줘" 또는 `/build-prd`) | 1 | BM8-α |
| Step 2 receipt 부정 (V-5/6/7/8/10 + 가-5/D-2/§3 = 2 라운드 + Step 3 R3 M4Q 결정) | **실측 3** (Step 2 R1 + R2 + Step 3 R3) — A-1-rec-α 목표지향 타깃 = 1 (Step 7 §6 기준 Watch) | Step 2 실측 사용량 |
| Step 9 reviewer-loop (필요 시 R-Adversarial-5 사용자 트리거) | 0 (autopilot 활성화) | 권고안 #19 P4-Patch-rec |
| Phase 1 Exit Gate (`planning 단계로` 또는 autopilot 5s 자동 진행) | 0 (이번 사이클 autopilot 활성화) | workflow.md Phase 1 Exit Gate |
| Step 12 첫 질문 | 1 | NFR-7 최소치 |
| **소계** | **실측 5** (≤ 10 예산 내 — 50% 활용) | — |

**A-1-rec-α 정합** (Step 7 §6 행 #1 = Watch): 목표지향 타깃은 ≤ 1이었으나, 실측은 Step 2 (다중 라운드)에서 3 + Step 3 (M4Q) 에서 1 = receipt 부정 발화 3개. 그래도 전역 ≤ 10 예산 내에 충분히 들어옴. 운영 중 ≥ 5 utterances/session 감지 시 R-Phase1 회고 트리거 발동.

## §6. Verification 결과 (workflow.md Step 8 V-1~V-4 기준)

| Gate | 사양 | 결과 |
|---|---|---|
| V-1 구조적 완전성 | 17 영역 모두 박제 | ✅ PASS (§2 17/17) |
| V-2 기능 목표 G-4·5·6·7 | sub-agents 4≤5 / hooks 3≤3 / slash 3≤3 / MCP 0 | ✅ PASS (§4) |
| V-3 NFR-7 ≤10 산술 | 실측 5 ≤ 10 | ✅ PASS (§5) |
| V-4 Step 11 자식 빌드 파이프라인 준비 | 영역별 sub-agent / hook / slash / SOT 스키마 명시 | ✅ PASS (§2 + §3 정합) |

## §7. 정직한 한계 & Step 9+ 트리거 후보

| # | 이슈 | 심각도 | 트리거 |
|---|---|---|---|
| 1 | 영역 #7 (q1_dispatcher hook) 와 #9 (`/proceed-planning` slash) 는 **Step 11 자식 빌드용 planned** — 부모 Phase 0 테스트에서 아직 미구현 | Watch | Step 11 자식 빌드 인도 |
| 2 | T4-A/T4-B/T2-B 가 §2에서 "Sub-agent"가 아닌 "Functional component"로 표기됨 — workflow.md §8.0 표현이 U-3와 함께 읽히지 않을 경우 Step 11 빌더를 오도할 수 있음 | Suggestion | Step 11 자식 빌드 사양은 §3 정합을 명시적으로 인용해야 함 |
| 3 | A-1-rec-α 목표지향 타깃 (발화 1개) vs 실측 (3) — 채택 ✅ 이나 미달 | Watch (Step 7 §6 #1 기준) | R-Phase1 회고 트리거 |
| 4 | EMA PV / FDA PV 코퍼스 갭은 Step 6 이후 변동 없음 — Step 8에서 사용자 결정 항목으로 표면화되지 않음 (현재 G-4·5·6·7 PASS와 무관) | Watch | 사용자가 RA-2/3/4 질문을 제기하면 Step 12 첫 질문에서 표면화될 수 있음 |
| 5 | `@fact-checker` Phase 1+ 활성화는 Phase 0가 L2 단일 리뷰어 (`@reviewer` 만)임을 의미 — 적대적 커버리지 축소 | Phase 0 수용 가능 | Phase 1+ R-Phase1-A가 영역 #15 사양에 따라 +`@fact-checker` 활성화 |

## §8. 앵커 준수

- **앵커 ①** quality-first: 17/17 영역 모두 충실 정당화, 지름길 없음.
- **앵커 ②** local-only: 모든 결정이 로컬 출처에서 비롯, 유출 0바이트.
- **앵커 ③b** ★ 임계값: 신규 V-5/6/7/8 수치 단언 없음 — Phase 0는 Step 2 사용자 단언을 재사용 (snapshot v5_threshold=0.95 / v6_dpi=200 / v7_media=[frozen-copy, page-capture] / v8_answer_types=3-type 전체).
- **앵커 ④** user-code-illiterate: Phase 0 진입 경로는 자연어 (`/build-prd` slash 는 선택적 alias).
- **앵커 ⑤** subscription-CLI-only: Phase 0 = Claude 전용 (영역 #15 단일 L2, MCP=0); Phase 1+에서 권고안 #5에 따라 CLI 추가.
- **앵커 ⑥** V-10 single-user: state.yaml 스냅샷 영속.
- **앵커 ⑦** traceability: 모든 영역이 workflow.md §8.0 행 + state.yaml 결정 (해당 시) 인용.
- **앵커 ⑧** adversarial-defense: J-1 결정론적 공식 (영역 #14 L1.5 + #15 L2)이 Phase 0 환각 봉쇄를 처리; 정직한 §7이 잔여 갭을 표면화.

---

[Generated by]: Claude Opus 4.7 (1M context) — orchestrator (Claude Code main session) — Step 8 R-Convergence  
[Generation time]: 2026-05-07 (Asia/Seoul)  
[Next step]: Step 9 R-Adversarial-5 round (5+ rounds adversarial reflection — defenses against MN5-1~7 prior gaps + new attacker-agent surfacing)
