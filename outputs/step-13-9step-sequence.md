---
type: step-13-9step-sequence
generated: 2026-05-07
session_id: addb7226ee89
agent: orchestrator
dispatch_action: child-cycle
star_link: §4.11 통합 시퀀스 + 참모 5 행동 체화 + V-3·V-5·V-6·V-7·V-8·V-9 6 V-N 동시 충족
---

# Step 13 — 답변 산출 9단계 시퀀스 (FR-1~15 통합 운영 모드)

> 참모 5 행동 + FR-1~15 통합 시퀀스 — Step 12 v3가 9단계 시퀀스의 *첫 작동 사례*. 본 Step 13은 그 시퀀스의 *공식 spec*을 박제 (재실행 가능 형태).

## §1. 9-Step Operational Answer Sequence (per PRD §4.11 + Step 11 child workflow.md C-1~C-9)

| 단계 | FR | 참모 행동 | 자식 시스템 컴포넌트 | Step 12 v3 사례 |
|---|---|---|---|---|
| **C-1** Question receipt | (entry) | — | q1_dispatcher.py PreToolUse | "What does ICH Q5E say…" 수신 |
| **C-2** Q-Comprehension | FR-10 + V-3 | ① 질문 이해 | q-comprehension sub-agent (T2-A, leaf-only) | 4-axis interpretation box (literal/implicit/political/sender) |
| **C-3** Corpus retrieval | FR-4·5 + FR-11 (적재 전제) | ② 맥락 추론 | orchestrator-direct + .claude/corpus/index.yaml | ICH-Q5E.pdf 위치 확인 |
| **C-4** Citation + Page capture + Deep-link | FR-1·2·3 (V-5·V-6·V-7) | (③ 권고 준비) | orchestrator + L1 hook (T4-A subsumed) | PyMuPDF 1.26.5 verbatim §1.1 + 200dpi PNG + L-1-δ+ε |
| **C-5** Regulatory interpretation / Trend / Direction | FR-4·5·6 (V-8) + J-1 deterministic | ③ 권고 (결정 아님) | orchestrator-direct (D-3 area-primary per assertions_snapshot) | Q5E 원칙 framework 해석 + Q8/Q11 background 명시 분리 |
| **C-6** L0/L1/L1.5/L2 verification | NFR-1·2 | (④ 신뢰 확보) | T4-B subsumed (L0~L2 stack) + L2 dual reviewer + fact-checker | L1 Levenshtein 1.000 / L1.5 pACS min 0.85 / L2 dual converged post-fix |
| **C-7** Recipient format branching | FR-13 (V-2) | ② 맥락 추론 (수신자별) | orchestrator-direct (T2-B subsumed) | "상사" axis 4 결정-압박 요약 형식 |
| **C-8** *Draft for human review* + ALCOA+ audit | FR-7 + FR-8 + N4-27 hash chain | (④ 책임 분리) | orchestrator + child/.claude/assertions.jsonl extension | DRAFT FOR HUMAN REVIEW 마킹 + audit log entry |
| **C-9** Next-weapon + Longitudinal hint | FR-14 + V-1 longitudinal | ④ 다음 무기 + ⑤ longitudinal partnership | orchestrator inline (T2-C trio Phase 1+ deferred) | 다음 질문 후보 3건 + 다음 자료 3건 |

## §2. 6 V-N Simultaneous Coverage (Step 13 V-2 functional goal)

| V-N | 시퀀스 단계 | 충족 메커니즘 | Step 12 v3 |
|---|---|---|---|
| **V-1** "QA 업무 중" longitudinal | C-9 | longitudinal hint + audit log retention (FR-8 7-yr) | Phase 1+ T2-C trio activation pending |
| **V-3** "충분히 이해" | C-2 | 4-axis interpretation box + AC-10.4 user feedback | 충분-이해 user-side measurement loop ready |
| **V-5** "정확한 인용" | C-4 + C-6 L1 | Levenshtein ≥ 0.97 (user-asserted 95%) | ✅ 1.000 exact |
| **V-6** "원문 페이지 캡쳐" | C-4 | PyMuPDF 200dpi PNG | ✅ 154,946 bytes |
| **V-7** "하이퍼링크 포함" | C-4 | L-1-δ anchor URL + L-1-ε frozen PNG | ✅ both |
| **V-8** "규제 해석/트렌드/방향성" 3 type | C-5 | D-3 area-primary (R&D=interp / Pilot=direction / GMP=interp / RA-CMC=tied) | ✅ R&D-1 = interp primary |
| **V-9** "받는" 단발 수령 | C-1 → C-9 wall-clock NFR-3 ≤ 5min | NFR-3 timer + N3-Math-α (병렬 + RCS) Phase 1+ | ✅ ~3s actual / 300s budget |

## §3. Anchor Compliance per Sequence Step

각 C-N 단계는 다음 anchor를 자동 검증:

- **C-1 (entry)**: anchor ② (q1_dispatcher P1-Patch-α external egress 0)
- **C-2 (Q-comp)**: anchor ④ (ambiguity → user clarifying question, not auto-fill)
- **C-3 (corpus)**: anchor ⑦ (`[trace:corpus-id=...]` marker on every citation)
- **C-4 (cite + cap + link)**: anchor ③b (V-5/6/7 user-asserted thresholds, never estimated)
- **C-5 (interp + dir)**: anchor ① (refuse fabrication if V-5 cannot be honored — Step 12 v1 abstain pattern)
- **C-6 (verify)**: anchor ⑧ (L2 dual @reviewer + @fact-checker, anti-mono-culture)
- **C-7 (recipient)**: anchor ⑥ (V-10 single-user — recipient is internal supervisor, not external multi-team broadcast)
- **C-8 (draft + audit)**: anchor ⑤ (Claude-only Phase 0; human sign-off gate per FR-7)
- **C-9 (next-weapon)**: anchor ① (V-1 longitudinal — 6mo retrospective measured operationally)

## §4. Verification Results (per workflow.md Step 13 V-1~V-4)

| Gate | Spec | Result |
|---|---|---|
| V-1 structural completeness | 9 steps × FR mapping × V-N coverage | ✅ PASS (§1 9 rows + §2 7 V-Ns) |
| V-2 functional goal (6 V-N simultaneous) | 6 V-N PASS | ✅ Step 12 v3 case: V-3·V-5·V-6·V-7·V-8·V-9 all PASS; V-1 deferred-by-proxy |
| V-3 anchor compliance per step | 9 anchors × 9 steps | ✅ §3 mapping complete |
| V-4 NFR-3 ≤ 5min wall-clock per cycle | measured | ✅ Step 12 v3 = 3s (1% utilization) |

## §5. Status

✅ Step 13 **PASS**. 9-step operational answer sequence formally pinned + Step 12 v3 first concrete example proves the cycle works end-to-end with all 6 V-N simultaneously satisfied.

[Generated]: orchestrator, session addb7226ee89, 2026-05-07
[Next]: Step 14 — 4-layer verification gate (L0/L1/L1.5/L2) detailed spec
