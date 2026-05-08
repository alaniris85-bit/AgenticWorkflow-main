---
type: workflow-idea-draft
created: 2026-04-30
revised: 2026-04-30 (1차 회의 + 2차 성찰 권고 6건 + 3차 치명적 결함 성찰 [치명 4 / 위험 11] + 4차 적대적 성찰 [방어 불가 15 / 누락 6 / 권장 K-1~15·O-1~6] + 5차 감사 반영 [부분 4 + 잠재 누락 5 + 3층위 사각 4 / 권장 V10-Audit·P1-Patch·P4-Patch·S4-rec·N3-Math] 반영본 — ★ 매핑 강도 분류 + T6 도메인 분배 축 후보 + 누락 9 항목 보강 + 위협 영역 가드레일 3건 + U 의존 순서 + [3차 신규] 도메인 본질·V-7 deep-link 메커니즘·NFR-2 합의 판정자 격리·★ 신성성 작동 결정·NFR-7 자연어 산술·메커니즘 보강 박제 + §7.4 자기 평가 정직화 + [4차 신규] 운영 실패 복구·SOT 잠금·조합 폭증 해소·수렴 라운드 청사진·notation 글로사리·PRD cross-ref·N-Patch-Priority-5·6·시간 좌표 슬롯 + [5차 신규] anchor 6 V-10 능동 점검·P1 정확도 정제 hook·P4 질문 설계 임계·§4 단언 슬롯 위치 권장·NFR-3 통합 산술·3층위 사각 박제)
status: |
  draft (이전 단계 — prd.md 4차 적대적 성찰 반영본 / 본 단계 — workflow.md 제작을 위한 *아이디어 회의* 결과 박제)
  본 파일은 *확정 설계가 아닌 후보 매트릭스 + 트레이드오프 + 미결정 지점 + 가드레일 박제*이다.
  이후 추가 성찰·수정·라운드가 계속되며, 본 파일을 기반으로 후속 단계에서 사용자 결정·시스템 능동 추정 박제 후 workflow.md 본문 작성.
  + 2차 성찰 반영 — 권고 1~6 (권고 1·2 후속 라운드 후보 박제·권고 3 누락 9 항목 + 차단 영향 4건 우선 보강·권고 4 ★ 매핑 강도 분류 직접 코어 8 / 매개 11 / 약 6·권고 5 위협 영역 가드레일 H-1~3·권고 6 U 의존 순서 Order-1~5) — 본문 §3·§5 변경 발생, anchor ① 품질 절대우선 적용으로 정당화.
  + 3차 치명적 결함 성찰 반영 — 치명 4(C-1 도메인 본질 박제 0 / C-2 V-7 deep-link 메커니즘 박제 0 / C-3 NFR-2 합의 판정자 trilemma 위반 / C-4 사용자 목적 1 4영역 중 Pilot·RA CMC 박제 사실상 0) + 위험 11(R-1~R-11) 권장 조치 박제 — §3.9 도메인+4영역 / §3.10 V-7 메커니즘 / §3.11 합의 판정자 격리 / §3.12 ★ 신성성 작동 / §3.13 NFR-7 산술+CLI 가용성 / §3.14 메커니즘 보강 6 신규 §·§7.4 자기 평가 정직화·§7.6 신규. 본 반영은 *후보·trade-off·LOCAL-* 태그 보존* 형식 유지 (forbidden 정합) + anchor 7 정합 (닫음은 후속 라운드 위임).
  + 4차 적대적 성찰 반영 — 방어 불가 15(A 5 운영 실패 + B 5 단순성 + C 5 유지보수) + 누락 6(N-Patch-5·6 + anchor 4·5 미해소 + 시간 좌표 부재 + M-4 회의 적대적 성찰) 권장 조치 박제 — §3.0.5 Phase 0 진입 6 후보 분리 / §3.5.6 G-9 vs 원본 비교 매트릭스 / §3.7 N-Patch-Priority-5·6 격상 / §3.10.3 Skim 환경 변동 가설 / §3.11.1 J-2 재귀 깊이 박제 / §3.13.5 A-1·A-2 추천 후보 + A-2-δ 시간 budget / §3.14.6 M-Patch-6 기본값 박제 / §3.15 운영 실패 복구 + SOT 잠금 (K-1·2·6) / §3.16 조합 폭증 해소 + 수렴 권장 (K-3·9) / §7.7 4차 반영 자기 점검 / §8 수렴 라운드 청사진 (K-15) / §B 부록 — notation 글로사리 + PRD cross-ref 색인 (K-12·14) / frontmatter `pending-rounds:` + `next-round-due:` 슬롯 (K-4·O-5). 본 반영도 *후보·trade-off·LOCAL-* 태그 보존* 형식 유지 (forbidden 정합) + anchor 7 정합 + ★ verbatim 박제 변경 0건.
  + 5차 감사 반영 — 부분 반영 정직화 4건(B.1.1~4 권고 1·C-1·C-4·N-Patch-Priority-2·3·6) + 잠재 누락 5건(B.2.1 anchor 6 V-10 능동 점검 / B.2.2 P1 직접 박제 / B.2.3 P4 임계 매핑 / B.2.4 §4 단언 슬롯 권장 / B.2.5 NFR-3 통합 산술) + 3층위 사각 4건 권장 조치 박제 — §3.17 5차 직접 박제 영역 (V10-Audit·P1-Patch·P4-Patch·S4-rec·N3-Math) / §7.8 5차 반영 자기 점검 / §B.1 글로사리 5차 차수 추가 / §B.2 cross-ref 갱신 / 목차 갱신. 본 반영도 *후보·trade-off·LOCAL-* 태그 보존* 형식 유지 (forbidden 정합) + anchor 7 정합 + ★ verbatim 박제 변경 0건 + 정직화 정신 계승.
parent-prd: prompt/prd.md (1457줄, 4차 적대적 성찰 반영본 — A·B·C 23 공격 / ★ 확정 훼손 3건 본문 박제 + 가능 훼손 3건 + 부분 방어 10건 박제)
meeting-session:
  date: 2026-04-30 (Asia/Seoul)
  participants: T1·T2·T3·T4·T5 (5 teammate 병렬)
  format: "아이디어 탐색 (확정 단정 금지) / 각 teammate 전담 영역 분담"
absolute-anchors-applied:
  - 1-quality-first  # 선택지·근거·트레이드오프 손실 없는 박제
  - 2-local-execution-zero-egress  # 모든 후보에 LOCAL-* 태그 부착
  - 3-no-conclusion-assertion-EXTERNAL-ONLY  # 본 파일은 *내부 작업 산출물* — 외부 결론 단정 회피 정합
  - 3b-star-keyword-thresholds-NO-ESTIMATION  # ★ 4 키워드 임계 시스템 추정 박제 0건 — 모든 후보에서 사용자 직접 단언 슬롯 보존
  - 4-user-code-illiterate  # 모든 후보가 사용자 자연어 ≤10회·코드 0줄 임계 자기 점검 대상
  - 5-subscription-cli-only-for-openai-gemini  # T2-D 3-way agreement 정합 명시
  - 6-V10-individual-only  # NFR-9 가-6 / CON-8 가-6 정합 박제 유지
  - 7-traceability-without-implementation-detail  # 본 파일은 *닫힘 경로 후보*만 박제, *닫는 방법*은 박제하지 않음
  - 8-adversarial-defense-priority-over-traceability  # ★ 확정 훼손 3건(A-1·A-7·C-1·C-5) 영역의 본문 박제 유지 정합
notation:
  "T1·T2·T3·T4·T5": "회의 teammate ID — 전담 영역 분담"
  "T1-A~E / T2-A~F / T3-A~F / T4-A~F": "각 teammate 산출 아이디어 ID"
  "BM8-α~ε": "T1 — B-Map-8 (B1+B6+B7) 닫는 진입 메커니즘 후보"
  "AD-1~3": "T1 — 단계 (d) 자동 진단 옵션"
  "O1~O4": "T2-D — 3-way model agreement 4 호출 옵션"
  "G-1~G-7 / G-9.1~9.4": "T5 — 단순성 가드레일 + 축소 대안"
  "U-1~U-5": "회의 미결정 5건 — 다음 라운드 사용자 결정 또는 능동 추정 박제 대상"
  "T6": "2차 성찰 권고-2 — 도메인 분배 축 후보 (4영역 R&D/Pilot/GMP/RA CMC × PRD §3 시나리오 18건 분배) — 다음 라운드 진입 후보"
  "★-Core / ★-Mediate / ★-Weak": "2차 성찰 권고-4 — 25+ 아이디어 ★ 매핑 강도 분류 (직접 코어 8 / 매개 11 / 약 6)"
  "N-Patch-1~9 / N-Patch-Priority-1~4": "2차 성찰 권고-3 — 회의 누락 9 항목 박제 + 차단 영향 4건 우선 보강 후보 ID"
  "H-1~3": "2차 성찰 권고-5 — 위협 영역 가드레일 (H-1 T2-F Phase 2+ 격하 / H-2 T1-D 형식 결정 workflow.md 영역 / H-3 T2-C background 강제)"
  "Order-1~5": "2차 성찰 권고-6 — U-1~U-5 의존 순서 후보 (Order-1 = U-2 BM8 채택 / Order-2 = U-1 단언 슬롯 위치 / Order-3 = U-4 3-way Phase 0 진입 / Order-4 = U-3 sub-agent 수 / Order-5 = U-5 부록 임계)"
  "C-1~4 / R-1~11": "3차 치명적 결함 성찰 — 치명 4(C-1 도메인 부재·C-2 V-7 메커니즘·C-3 합의 판정자 trilemma·C-4 4영역 박제 0) / 위험 11(R-1~R-11) ID"
  "D-1~5": "C-1·C-4 닫음 후보 — 도메인 본질·4영역 시나리오 분배 박제 ID (§3.9 — T6 본격 회의 별도 라운드 진입 전제)"
  "L-1~4": "C-2 닫음 후보 — V-7 deep-link 메커니즘 박제 ID (§3.10 — 기술 채택은 workflow.md 영역 위임)"
  "J-1~4": "C-3 닫음 후보 — NFR-2 합의 판정자 격리 박제 ID (§3.11 — trilemma 면-① 자기 평가 회로 차단)"
  "S-1·S-2·S-3 (각 α/β/γ)": "R-1·R-3·R-7 ★ 신성성 작동 결정 영역 박제 ID (§3.12 — 단언 부재 / 다국어 충돌 / 다중 위치 ALCOA+)"
  "A-1~3": "R-4·R-5 NFR-7 자연어 횟수 산술 + CLI 가용성 박제 ID (§3.13)"
  "M-Patch-1~6": "R-2·R-6·R-8·R-9·R-10·R-11 메커니즘 보강 박제 ID (§3.14)"
  "K-1~K-15": "4차 적대적 성찰 — 치명 5(K-1~5: SOT 잠금·J-2 재귀·540 조합 폭증·시간 좌표·결정 주체 재귀) + 위험 10(K-6~15: 운영 복구·BM8-γ 종료·G-1 정합·수렴 권장·G-9 비교·Skim 환경·notation 글로사리·강도 분리·PRD cross-ref·수렴 청사진) 권장 조치 ID"
  "O-1~O-6": "4차 누락 감사 — 6 누락 권장 조치 ID (O-1 N-Patch-5 NFR-6 / O-2 N-Patch-6 PRD R-1~8 / O-3 anchor 4 11-15회 / O-4 anchor 5 항구 작동 / O-5 시간 좌표 슬롯 / O-6 M-4 적대적 성찰)"
  "R-T6 / R-Order / R-Convergence / R-Adversarial-5 / R-Workflow-Entry": "frontmatter pending-rounds: 후속 라운드 ID — 시점 박제 슬롯(K-4·O-5)"
  "V10-Audit / P1-Patch / P4-Patch / S4-rec / N3-Math": "5차 감사 잠재 누락 5건 닫음 후보 ID — anchor 6 V-10 능동 점검 / CLAUDE.md P1 정확도 정제 직접 hook / CLAUDE.md P4 질문 설계 임계 매핑 / §4 ★ 단언 슬롯 위치 권장 / NFR-3 즉답성 통합 산술 (§3.17)"
  "B.1.1~4 / B.2.1~5 / 5차 사각 4건": "5차 감사 보고서 식별 ID — 부분 반영 4 + 잠재 누락 5 + 3층위 사각(cross-ref·우선순위·외부 1:1·시점) (§7.8)"
  "[LOCAL-OK / LOCAL-PARTIAL / LOCAL-BLOCKED / LOCAL-FALLBACK / LOCAL-CLI-CANDIDATE / LOCAL-MCP-CANDIDATE / LOCAL-AMBIG / LOCAL-ANCHOR-EXEMPT]": "로컬 실행 적합성 태그 — anchor ② 정합 검증 결과"
output-rule: |
  본 파일은 "어떤 후보가 있는가 + 각 후보의 트레이드오프는 무엇인가 + 무엇이 미결정인가"만 박제한다.
  "어떻게 만들 것인가"의 *확정 설계*는 다루지 않는다 — 그것은 후속 workflow.md 단계의 책임이다.
  본 파일의 모든 후보·매트릭스·옵션은 *후속 라운드의 입력*이며, 어느 항목도 *최종 채택*이 아니다.
forbidden:
  - 확정 단정 (예: "X로 한다", "Y가 정답이다", "Z를 채택")
  - workflow.md 본문 작성
  - ★ 4 키워드 임계(V-5 인용·V-6 페이지캡처·V-7 하이퍼링크·V-8 3 답변 type) 시스템 추정값 박제
  - LOCAL-* 태그 누락 (모든 도구·라이브러리·메커니즘 후보)
pending-rounds:  # 4차 K-4·O-5 — 시간 좌표 박제 슬롯 (사용자 단언 영역)
  R-T6: "T6 도메인 분배 축 본격 회의 — C-1·C-4 닫음 + N-Patch-Priority-1·4 실질 차단 해소"
  R-Order: "U-1~U-5 능동 추정 박제 또는 사용자 단언 — §5.5 Order-1~5 + S-3·J-1·A-2 후보 정합"
  R-Convergence: "수렴 라운드 — α/β/γ 폭증 해소 (§8 청사진 정합) + M-Patch·S·J 추천 후보 채택 라운드"
  R-Adversarial-5: "5차+ 적대적 성찰 — 4차 잔존 누락 점검 + N-Patch-Priority-2·3 차단 보강"
  R-Workflow-Entry: "workflow.md 본문 작성 진입 — C-1·C-2·C-3 닫음 + K-1~5 치명 박제 후"
next-round-due: "사용자 단언 영역 (시점 박제 슬롯) — 본 슬롯이 비어 있으면 후속 라운드 시점 *시스템 능동 추정 박제 우선* 가설(anchor ④ 정합)"
---

# Workflow-Idea — workflow.md 제작을 위한 1차 아이디어 회의 결과 박제본

> **★ 제1 핵심 목적 (verbatim 박제 — 한 글자 보존)**
>
> **"QA 업무 중 상사,유관부서의 질문을 충분히 이해하고 답할 수 있도록 정확한 인용 (원문 페이지 캡쳐 + 하이퍼링크 포함)이 붙은 규제 해석, 업계 트렌드, 방향성 답변을 받는 개인 참모 시스템"**

> **본 파일의 위치**: `prompt/prd.md`(WHAT 박제) → **`prompt/workflow-idea/workflow-idea.md`(본 파일 — 후보·트레이드오프·미결정 박제)** → `workflow.md`(HOW 확정 — 본 파일 *후속 라운드*에서 작성). 본 파일은 *중간 작업 산출물*이며 어느 후보도 최종 채택이 아니다.

---

## 목차

- **§0** 회의 메타 (참가자·전제·산출 형식)
- **§1** ★ verbatim 박제 + V-1~V-10 분해 (PRD §0.1·C.6.1 정합)
- **§2** 회의 주요 축과 teammate 구성
- **§3** 아이디어 매트릭스 (T1·T2·T3·T4·T5 — 25+ 후보 + 2차 성찰 신규 §3.0·§3.6·§3.7·§3.8)
  - **§3.0 ★ 매핑 강도 분류 [2차 성찰 권고-4 신규]** — 직접 코어 8 / 매개 11 / 약 6 (Phase 0 빌드 우선순위 결정 근거)
  - §3.1 T1 — Bridging Round (5 아이디어 + BM8 5 옵션 + AD 3 옵션 + 진행 보고 4 매체 + 기본 코퍼스 3 옵션)
  - §3.2 T2 — 참모 5 행동 + FR 분배 (6 아이디어 + §4.11 9단계 분배 매트릭스 + 5 행동 매핑 + 3-way 4 옵션)
  - §3.3 T3 — 로컬 자원·Storage·즉답성·자가복구 (6 아이디어 + storage 누적 모델 + 즉답성 검증 + 폴백 매트릭스)
  - §3.4 T4 — 검증·감사·인스펙터·외부 검증 (6 아이디어 + 단언 거버넌스 옵션 + 다층 게이트 매핑 + 외부 검증 trade-off)
  - §3.5 T5 — 단순성 견제 (가드레일 G-1~G-7 + 축소 대안 G-9.1~9.4 + ★ 임계 점검 + 부록 분량 + ★-외 유혹 점검)
  - **§3.6 T6 — 도메인 분배 축 후보 [2차 성찰 권고-2 신규]** — 4영역(R&D/Pilot/GMP/RA CMC) × PRD §3 시나리오 18건 분배 (다음 라운드 진입 후보)
  - **§3.7 누락 9 항목 박제 [2차 성찰 권고-3 신규]** — N-Patch-1~9 + 차단 영향 4건 우선 N-Patch-Priority-1~4
  - **§3.8 위협 영역 가드레일 [2차 성찰 권고-5 신규]** — H-1·H-2·H-3 (T2-F·T1-D·T2-C 본질 위협 회피)
  - **§3.9 도메인 본질 + 4영역 시나리오 분배 [3차 치명 C-1·C-4 신규]** — D-1~5 후보 (T6 본격 회의 별도 라운드 진입 전제)
  - **§3.10 V-7 deep-link 메커니즘 [3차 치명 C-2 신규]** — L-1~4 후보 (★ 신성성 메커니즘 본질 공백 박제)
  - **§3.11 NFR-2 합의 판정자 격리 [3차 치명 C-3 신규]** — J-1~4 후보 (trilemma 면-① 자기 평가 회로 차단)
  - **§3.12 ★ 신성성 작동 결정 영역 [3차 위험 R-1·R-3·R-7 신규]** — S-1·S-2·S-3 후보 (단언 부재 / 다국어 / 다중 위치 ALCOA+)
  - **§3.13 NFR-7 자연어 산술 + CLI 가용성 [3차 위험 R-4·R-5 신규]** — A-1~3 후보
  - **§3.14 메커니즘 보강 [3차 위험 R-2·R-6·R-8·R-9·R-10·R-11 신규]** — M-Patch-1~6 후보
  - **§3.15 운영 실패 복구 + SOT 잠금 + sub-agent 재귀 [4차 치명 K-1·2·6 신규]** — Q-1~Q-7 후보 (운영 실패 분기·잠금 의미론·재귀 깊이)
  - **§3.16 조합 폭증 해소 + 수렴 권장 [4차 치명 K-3 + 위험 K-9 신규]** — Z-1~Z-3 후보 (Order 순차 강제·수렴 권장 박제·Phase 0 단일 조합)
  - **§3.17 5차 감사 직접 박제 영역 [5차 잠재 누락 5건 신규]** — V10-Audit·P1-Patch·P4-Patch·S4-rec·N3-Math 후보 (B.2.1~5)
- **§4** ★ 4 키워드 사용자 단언 슬롯 위치 후보 (회피 불가 결정 영역)
- **§5** 상충·미해결 지점 (3층위 검증 결과 + U-1~U-5 + **§5.5 U 의존 순서 [2차 성찰 권고-6 신규]**)
- **§6** 저장 품질 검증 (1·2·3층위 결과 박제)
- **§7** self-disclose (확정 금지·LOCAL 태그·anchor 정합·후속 라운드 안내 + **§7.7 4차 적대적 성찰 반영 자기 점검** + **§7.8 5차 감사 반영 자기 점검 [신규]**)
- **§8** 수렴 라운드 청사진 [4차 K-15 신규] — workflow.md 진입 게이트·Phase 별 채택 후보·후속 라운드 매핑
- **§B** 부록 [4차 K-12·14 신규] — notation 글로사리 + PRD cross-ref 색인 (anchor 7 정합 — 색인 부록 1단계 한정)

---

# §0 회의 메타

## §0.1 참가자

| ID | 전담 영역 | PRD 직접 매핑 | 산출 아이디어 수 |
|---|---|---|---|
| **T1** | Bridging Round — PRD→workflow.md→자동빌드 다리 | §0.5 진입 5단계 + B-Map-8 (B1+B6+B7) + R-6 + NFR-7 | 5 + BM8-α~ε 매트릭스 + AD-1~3 + 진행보고 4매체 + 기본코퍼스 3옵션 |
| **T2** | 참모 5 행동 + FR-1~15 통합 시퀀스 분배 | §0.2 + §4.11 9단계 + B-Map-1·2·3 | 6 + 9단계 분배 매트릭스 + 5 행동 매핑 + 3-way 4옵션 |
| **T3** | 로컬 자원·storage·즉답성·자가복구 | NFR-3·9·10 + R-9·R-10 + B-Map-5·7·9 + FR-9 AC-9.4 | 6 + storage 누적 모델 + 즉답성 검증 + 폴백 매트릭스 |
| **T4** | 검증·감사·인스펙터·외부 검증 | §1.3.3 + SC-6.3 trilemma + FR-7·8·12 + B-Map-4·6·10·11 + NFR-1·2 | 6 + 단언 거버넌스 옵션 + 다층 게이트 매핑 + 외부 검증 trade-off |
| **T5** | 단순성 견제 (오버엔지 방어) | Agent B 7 공격 + M-Map-3 + CAP-2 | 가드레일 G-1~G-7 + 축소 대안 G-9.1~9.4 |

## §0.2 회의 전제

- **사용자 코드 능력 0** — Claude Code가 로컬(macOS Apple Silicon 단일 머신, N3-16) 완벽 자동 구현. anchor ④ 정합.
- **SaaS 금지** — 모든 후보에 LOCAL-* 태그 부착 의무. 외부 *저장* 송출 ZERO + 추론용 1회 송신만 예외(Q-λ 능동 추정 박제).
- **★ 4 키워드 임계는 시스템 추정 절대 금지** — V-5/6/7/8 임계는 *사용자 직접 단언* 영역(§1.3.1 적용 제외). 본 파일 모든 후보가 *사용자 단언 슬롯*을 별도 박제.
- **본 회의 = 아이디어 탐색** — 확정 단정·workflow.md 본문 작성 0건.

## §0.3 산출 형식 박제

각 아이디어 = **(이름 / 핵심 / ★ 제1 목적 연결 [V-N·FR-N·NFR-N·SC-N·B-Map ID 명시] / 트레이드오프 / 로컬 실행 적합성 [LOCAL-* 태그] / 출처 [회의 teammate ID])**.

매트릭스 = 후보 옵션 2~3개씩 보존, 단정 회피.

---

# §1 ★ verbatim + V-N 분해 박제 (PRD §0.1·C.6.1 verbatim 정합)

| ID | verbatim 단위 | 본질 |
|---|---|---|
| **V-1** | "QA 업무 중" | 무대(부사구) — 일상의 사건 |
| **V-2** | "상사·유관부서" | 질문 출처 *2종 한정* |
| **V-3** | "질문을 충분히 이해" | 시스템 행위 1 — 이해 (사용자측 측정) |
| **V-4** | "답할 수 있도록" | 시스템 행위 2 — 사용자가 답하게 보조 |
| **V-5** | "정확한 인용" | 답변 품질 속성 1 (★ 직접 임계 신성성) |
| **V-6** | "원문 페이지 캡쳐" | 답변 품질 속성 2 (★ 직접 임계 신성성) |
| **V-7** | "하이퍼링크 포함" | 답변 품질 속성 3 — *도달*이 본질 |
| **V-8** | "규제 해석 / 업계 트렌드 / 방향성" | 답변 type *3종 한정* |
| **V-9** | "받는" | 사용자 행위 — *수령* (1회·단발 / 즉답성) |
| **V-10** | "개인 참모 시스템" | 시스템 정체 (1인 한정) |

> **본 V-N 분해는 PRD에서 박제됐으며 본 파일에서는 *변경 불가 정합 박제*** — 모든 아이디어의 ★ 제1 목적 연결은 V-N ID를 직접 인용한다.

---

# §2 회의 주요 축

```
[T1: Bridging]    →   PRD 적재 → 영수증 → "이대로 구현하라" → 빌드 → 첫 답변
       │
[T2: 5 행동·FR]   →   §4.11 9단계 시퀀스 분해 → sub-agent / hook / skill / slash / MCP / Agent Team 매핑
       │
[T3: 자원·운영]   →   6개월~7년 storage 지속 + 즉답성 임계 정합 + 자가복구·폴백
       │
[T4: 검증·감사]   →   verbatim 100% + 다층 검증 게이트 + 사용자 단언 audit + 인스펙터 시연 + 외부 검증
       │
[T5: 단순성]      →   가드레일 7 + 축소 대안 4 + ★ 임계 점검 + 부록 분량 + ★-외 기능 침범 방어
```

**분담 원칙**: T1~T4가 *닫힘 경로 후보*를 제시하고 T5가 *임계·가드레일*을 박제하여 견제. 어떤 teammate도 ★ 4 키워드 임계는 추정하지 않음.

---

# §3 아이디어 매트릭스

## §3.0 ★ 매핑 강도 분류 (2차 성찰 권고-4 신규)

> **본 §3.0의 위치**: 2차 성찰 1층위 매핑 결과를 기반으로 25+ 아이디어를 *★ 제1 목적 5요소(V-1~V-10) 직접 연결 강도*에 따라 3등급 분류. *Phase 0 빌드 우선순위 결정 근거*. 본 분류는 *작업 가설*이며 후속 라운드에서 갱신 가능.
>
> **anchor 7 정합**: 본 §3.0은 *분류 색인*만 박제. *닫는 방법·구현 절차*는 박제하지 않음.

### §3.0.1 ★-Core (직접 코어 8건) — Phase 0 빌드 1순위 후보

★ verbatim 5요소(V-3 충분히 이해 / V-5 정확한 인용 / V-6 페이지캡처 / V-7 하이퍼링크 / V-9 받기) 중 *2개 이상 직접* 충족.

| ID | 직접 충족 V-N | 1순위 사유 |
|---|---|---|
| **T1-B** Estimation Receipt + Single Negation | V-1·V-3·V-4 매개 + 80 변수 떠넘기기 회피 | §1.3.2 능동 추정 박제 직박제 — anchor ④ 코드 무능 정합 강제 |
| **T2-A** Q-Comprehension sub-agent | **V-3 "충분히 이해" 직접** | §0.2 행동 ① + FR-10 직접 — ★ 5요소의 *동사구* 본질 |
| **T3-A** SLTP 4-tier Storage | **V-1 longitudinal 6개월~7년 지속** | ★ "QA 업무 *중*" longitudinal 본질 + R-10 본문 박제 직접 |
| **T3-B** Disk Watermark 3-Stage | V-1 + ★ 받기 비방해 | NFR-9 가-7 + R-10 자동 강제 — 빌드 진입 전제 |
| **T3-C** LBSA 즉답성 자기 점검 | **V-9 "받는다" 단발 수령** | NFR-3 임계 vs final 60-120s 정합 — ★ 받기 즉답성 본질 |
| **T4-A** verbatim-100% Citation Gate | **V-5 "정확한 인용" 신성성** | NFR-1 fixed 100% + §1.3.1 적용 제외 영역 직접 |
| **T4-B** 다층 게이트 L0/L1/L1.5/L2 | **V-5·V-6·V-7 신성성 + NFR-2** | §4.11 5단계 다층 검증 직접 매핑 |
| **T4-C** 사용자 단언 별도 audit log | **V-5·V-6·V-7·V-8 4 키워드 신성성** | §1.3.3 ★ 확정 훼손 본문 박제 직접 해소 (B-Map-10) |

### §3.0.2 ★-Mediate (매개 11건) — Phase 0/1 진입 검토

★ 5요소를 *간접 매개*하거나 *지원 인프라*. Phase 0 진입 여부는 G-1·G-4 단순성 가드레일과 *NFR-3 산술 정합*으로 결정.

| ID | 매개 V-N·요소 | 매개 사유 |
|---|---|---|
| **T1-A** Two-Command Skill Hook | V-9 진입 매개 | 두 번째 명령 트리거 — §0.5 (a)~(c) 매개 |
| **T1-C** Health-Check Gate (NFR-9 7가정) | V-1 longitudinal 전제 | 빌드 진입 전제 인프라 |
| **T1-E** First-Question Bootstrap | V-9 받기 진입 | 첫 답변 1회 보장 — Phase 0 진입 후 발동 |
| **T2-B** Recipient-Schema slash | **V-2 "상사·유관부서" 2 출처 한정** | V-2 직접이지만 빌드 우선순위는 Phase 1+ 검토(B-Map-2) |
| **T2-D** 3-Way Agreement skill | V-8 + NFR-2 | Phase 0 = Claude-only 정합 (anchor ⑤ Phase 1+) |
| **T2-E** FR-15 Active-Estimation hook | V-N 거버넌스 매개 | T1-B와 결합 시 직접 효과 |
| **T3-D** ESF External Storage | V-1 longitudinal 출구 | T3-A·B 한계 시 발동 |
| **T3-E** Failover Matrix 4-시나리오 | V-1 + ★ 받기 연속성 | R-9 (f)·(g) 직접 |
| **T3-F** RCS Resource Scheduler | NFR-10 비방해 | T2-A·B·C·D·E·F 누적 시 활성화 |
| **T4-E** NFR-2 폴백 재검증 큐 | V-5·V-7 폴백 가시화 | R-9 (g) 직접 |
| **T5 G-1~G-7** 단순성 가드레일 | ★ 임계 약화 방어(G-2) 직접 | 모든 후보의 *내부 채점 기준* |

### §3.0.3 ★-Weak (약 연결 6건) — Phase 0 OOS 후보 / 위협 영역

★ 5요소 *직접* 부재 또는 *충돌 가능*. §3.8 가드레일 박제 대상.

> **4차 K-13 강도 분리 박제**: 본 §3.0.3 "Phase 0 OOS 후보"와 §3.8.1 H-1 "Phase 0 진입 *금지*" 표현 충돌 해소. *처리 강도* 3등급 분리 — **(I) 후보 보존 (Phase 2+ 격하)** / **(II) Phase 0 진입 *금지* (가드레일 발동 시 즉시 격하 의무)** / **(III) workflow.md 형식 결정 위임**. 본 §3.0.3은 *후보 보존 + 강도 라벨* 박제만, *닫는 방법*은 박제하지 않음.

| ID | 약 연결 사유 | Phase 0 처리 | 강도 라벨 (4차 K-13) |
|---|---|---|---|
| **T1-D** Progress Narrator | NFR-10.2 컨텍스트 차단 *위협 가능* | H-2 가드레일 — 형식 결정 workflow.md 영역 | **(III)** 형식 위임 |
| **T2-C** Longitudinal Hook 트리오 | 🔴 V-9 단발 vs FR-14 longitudinal 긴장 | H-3 가드레일 — background 강제 | **(III)** 형식 위임 + (II) NFR-3 위반 시 |
| **T2-F** Inspector-Demo Agent Team | △ FR-12 영역 — ★ 5요소 직접 부재 | H-1 가드레일 — Phase 2+ 격하 | **(II)** Phase 0 진입 *금지* |
| **T4-D** FR-12 시간여행 + 격리 | △ FR-12 영역 — Phase 2+ 후순위 | H-1 정합 | **(II)** Phase 0 진입 *금지* |
| **T4-F** SC-6.3 면-③ 외부 검증 | △ SC 영역 — anchor ② 충돌 가능 | T4-F 내부 trade-off로 보존 | **(I)** 후보 보존 (Phase 2+ 격하) |
| **T5 G-9.1~G-9.4** 축소 대안 | △ 메타 영역 | T5 G-1~G-7 가드레일에 흡수 | **(I)** 후보 보존 (G-1~7 흡수 후) |

### §3.0.4 분류 자기 점검

- **분류 합계**: 8 + 11 + 6 = 25 (회의 산출 25 후보 100% 분류). 매트릭스·옵션·가드레일 등 메타 항목은 분류 외.
- **분류 변경 의무**: 후속 라운드에서 사용자 단언·시스템 능동 추정·5차+ 적대적 성찰 결과로 강도 변경 시 본 §3.0 갱신 의무.
- **anchor ① 품질 우선 정합**: 본 분류가 *★ 직접 5요소* 우선 박제로 작동 — 사용자 목적 1·2 정합 강제.

### §3.0.5 Phase 0 진입 후보 분리 (4차 위험 K-8 신규)

> **본 §3.0.5의 위치**: 4차 적대적 성찰 B-1 (§3.0 25 분류 vs G-1 6 FR — 분류 80%(19건)가 Phase 0 OOS) 닫음 후보 박제. *25 분류를 그대로 두되*, G-1 정합 *Phase 0 진입 6 후보*만 별도 분리 박제하여 workflow.md 작성 시 진입 우선순위 직접 도출.
>
> **anchor 7 정합**: 본 §3.0.5는 *진입 색인*만 박제. *닫는 방법*은 박제하지 않음.

#### §3.0.5.1 G-1 정합 Phase 0 진입 6 후보

G-1 가설 = "Phase 0 = FR-1·2·3·10·11·15 6 FR로 ★의 약 80% 가치 충족". 이에 직접 매핑되는 ★-Core 후보 우선 진입.

| 진입 우선순위 | ID | G-1 매핑 FR | ★ 직접 충족 V-N |
|---:|---|---|---|
| 1 | **T2-A** Q-Comprehension sub-agent | FR-10 | V-3 |
| 2 | **T4-A** verbatim-100% Citation Gate | FR-1 | V-5 |
| 3 | **T1-E** First-Question Bootstrap (시드 코퍼스 1건) | FR-11 | V-9 진입 |
| 4 | **T1-B** Estimation Receipt | FR-15 | V-1·V-3·V-4 매개 |
| 5 | **T3-A** SLTP 4-tier Storage (FR-3 페이지캡처·동결본 storage 전제) | FR-3 (지원) | V-1 longitudinal |
| 6 | **T3-B** Disk Watermark 3-Stage (R-10 storage 누적) | FR-2 (지원) | V-1 + V-9 비방해 |

> **자기 점검**: 6 후보 중 5 = ★-Core 직접 코어(§3.0.1) / 1 (T1-E) = ★-Mediate. 매개 11 + 약 6 = 19 후보는 *Phase 0 진입 OOS 후보*.

#### §3.0.5.2 Phase 1+ 진입 19 후보 색인

| 강도 | 후보 ID | Phase 1+ 진입 시점 후보 |
|---|---|---|
| ★-Mediate (10건 — T1-E 제외) | T1-A·T1-C·T2-B·T2-D·T2-E·T3-D·T3-E·T3-F·T4-E·T5 G-1~G-7 | NFR-3 즉답성 임계 측정 후 / 구독 CLI 도착 후 / Phase 0 안정화 후 |
| ★-Weak (6건) | T1-D·T2-C·T2-F·T4-D·T4-F·G-9.1~9.4 | §3.8 가드레일 H-1·2·3 정합 — Phase 2+ 격하 후보 / 형식 결정 workflow.md 영역 |

#### §3.0.5.3 ★ 제1 목적 연결 + LOCAL 태그

- **anchor ① 품질 정합**: G-1 단순성 가설 정합 + ★ 직접 5요소 80% 충족 가설.
- **★-Core 8 vs Phase 0 진입 6 차이**: T2-B(★-Mediate) 격상 vs T4-B·T4-C 우선순위 가설 — *수렴 라운드(§8)에서 채택*. 본 §3.0.5는 *진입 후보 좁힘*만, *최종 채택은 후속 라운드*.
- **로컬 실행**: 6 후보 모두 [LOCAL-OK].
- **출처**: 4차 적대적 성찰 B-1 / K-8.

---

## §3.1 T1 — Bridging Round

> **전담 영역**: PRD §0.5 진입 5단계 (a)~(e) + Appendix D B-Map-8 (B1+B6+B7) — *PRD → workflow.md → 자동 빌드 → 첫 질문 진입*의 다리. "두 번째 명령(이대로 구현하라)" 트리거 부재 해소.

### §3.1.1 T1 아이디어 5건

#### **T1-A — Two-Command Skill Hook (PRD-as-input + Build-Trigger 슬래시)**
- **핵심**: `workflow-generator` 스킬을 확장 → 사용자가 (명령1) "이 prd.md로 만들어줘" 자연어 1회 / 시스템이 PRD 자동 적재·12 V-변수 통합 추정 박제·5분 내 *추정 보고서 1건 생성* / 사용자가 (명령2) `/build-prd` 슬래시 또는 자연어 "이대로 구현하라" 1회로 빌드 진입.
- **★ 제1 목적 연결**: §0.5 (a)→(b)→(c) 경로 직접 박제 + FR-15 능동 추정 박제 모드 + R-6 자동 구현 진입 메커니즘.
- **트레이드오프**: (+) 슬래시는 결정적·재현적 → FR-12 시연 모드와 정합. (−) 슬래시 자체가 *코드처럼 느껴질* 위험(anchor ④ 표면 충돌) — 자연어 alias("이대로 구현해") 동시 허용으로 완화.
- **로컬 실행 적합성**: **[LOCAL-OK]** (Claude Code 내장).
- **출처**: T1.

#### **T1-B — Estimation Receipt + Single Negation Pass**
- **핵심**: 시스템이 PRD 적재 후 *추정 영수증* (5 P0 + §0.7 4 결정 + §6.9 12 V 변수 표 1장) 자동 생성 → 사용자는 자연어 1~5회 *부정/수정만* 입력 → 미부정 영역은 추정으로 자동 진행. (b) 단계 ≤5회 임계 통과 메커니즘.
- **★ 제1 목적 연결**: §1.3.2 능동 추정 박제 모드 + AC-9.3 + V-1·2·3·4 사용자 단언 슬롯을 *영수증 내 별도 빨간 칸*으로 분리(§1.3.1 적용 제외 영역 보존).
- **트레이드오프**: (+) 80 변수 떠넘기기 회피·anchor ④ 정합. (−) 영수증이 너무 길면 사용자 인지 부담↑ — 1 화면 ≤ N 항목 임계 추정 박제 필요(C-Map-8 재귀 깊이와 충돌 가능).
- **로컬 실행 적합성**: **[LOCAL-OK]**.
- **출처**: T1.

#### **T1-C — Health-Check Gate Before Build (NFR-9 가-1~가-7 자기 점검)**
- **핵심**: 빌드 진입 직전 7 가정(macOS Apple Silicon / 코퍼스 PDF / Claude Max 구독 / 인터넷 / 영어 가독 / 1인 한정 / 디스크 N GB) 자동 자기 점검 → PASS 시만 빌드 시작 / FAIL 시 비기술 안내 + 자동 재시도 (단계 (d) 정합).
- **★ 제1 목적 연결**: NFR-9 + AC-9.4 + 가-7(B-Map-9) 묶어서 한 번에 닫음. "디스크 5GB 부족 → 정리 후 재시도" 형식.
- **트레이드오프**: (+) 빌드 도중 실패 차단·완-3 자율 자가복구 정합. (−) 점검 자체가 자원 소비 → NFR-3 첫 응답 5분 임계와 충돌 가능 — 점검 시간 임계 추정 박제 필요.
- **로컬 실행 적합성**: **[LOCAL-OK]** (`system_profiler`·`df`·구독 토큰 검사 [LOCAL-OK macOS only]).
- **출처**: T1.

#### **T1-D — Progress Narrator Sub-Agent (단계 (c) 빌드 진행 보고)**
- **핵심**: 빌드 도중 시스템이 자연어 진행률 보고(예: "FR-1~3 인용 파이프라인 구축 중 — 30%") + *비기술 결정만* 사용자 trade-off 1회 제시(단계 (c) ≤3회 임계). Claude Code의 PostToolUse hook으로 단계 전이 시 자동 한국어 narration.
- **★ 제1 목적 연결**: §0.5 (c) + NFR-10.2 비방해성 + §0.3 예외(iii) 형식 결정 영역.
- **트레이드오프**: (+) 사용자 안심·완-4 영구 정체 0건 인지. (−) 보고 빈도 과다 → NFR-10.2 작업 컨텍스트 차단 위험 — 보고 매체(파일 기록 vs 즉시 표시)는 본 회의 *확정 금지 영역*.
- **로컬 실행 적합성**: **[LOCAL-OK]** (Hook + sub-agent).
- **출처**: T1.

#### **T1-E — First-Question Bootstrap (단계 (e) — 코퍼스 0건 상태에서 첫 답변)**
- **핵심**: 빌드 완료 시점에 *최소 코퍼스 1건* 기본 적재(예: ICH Q5E + 21 CFR Part 11 PDF — 사용자 단언 시 변경) → 첫 질문 입력 시 즉시 FR-1~15 통합 시퀀스 작동 가능. 코퍼스 적재 미완 상태에서 첫 질문 차단 회피.
- **★ 제1 목적 연결**: §0.5 (e) ≤1회 임계 + FR-11 AC-11.1 + AC-9.1.
- **트레이드오프**: (+) 첫 답변까지 사용자 행동 1회 보장. (−) 기본 코퍼스 선정 자체가 *능동 추정* — 도메인(백신/바이오) 정합 PASS 필수, 사용자 부정 시 v2로 변경.
- **로컬 실행 적합성**: **[LOCAL-PARTIAL]** (PDF 자동 다운로드는 anchor ② 메타데이터·공개 자료 한정 정합 검증 필요 — FR-11 AC-11.1).
- **출처**: T1.

### §3.1.2 BM8 닫는 후보 매트릭스 (B-Map-8 진입 메커니즘 5 옵션)

| 옵션 ID | 진입 메커니즘 | 두 번째 명령 형식 | (b) 응답 임계 | (d) 자동 진단 | LOCAL |
|---|---|---|---|---|---|
| **BM8-α** | PRD 적재 → 영수증 자동 생성 → 사용자 1회 자연어 → 빌드 | 자연어 alias만 ("이대로 구현해") | 영수증 부정 횟수 ≤5 | NFR-9 7 가정 + 재시도 jitter | [LOCAL-OK] |
| **BM8-β** | PRD 적재 → 영수증 + `/build-prd` 슬래시 노출 → 사용자 슬래시 1회 | 슬래시 결정적 (자연어 alias 보조) | 영수증 부정 횟수 ≤5 | 동일 | [LOCAL-OK] |
| **BM8-γ** | PRD 적재 → 자연어 대화 진행 → 사용자 누적 응답 후 시스템이 *자체 판정*으로 빌드 진입 | 명시 명령 *없음* (시스템 판정) | 자연어 대화 ≤5 | 동일 | [LOCAL-OK] |
| **BM8-δ** | TUI/메뉴 1단계 클릭 → 빌드 | TUI 버튼 1회 | TUI 응답 ≤5 | 동일 | **[LOCAL-PARTIAL]** (TUI 라이브러리 의존 [예: textual / fzf — LOCAL-OK]) |
| **BM8-ε** | macOS 알림+딥링크 (예: Skim deep-link [LOCAL-OK macOS only]) | 알림 클릭 1회 | 알림 응답 ≤5 | 동일 | [LOCAL-PARTIAL] |

### §3.1.3 단계 (d) 자동 진단 옵션 (AD-1~3)

- **AD-1**: 컴포넌트별 실패 분기 + decorrelated jitter 재시도 (PRD §3.16.3 / N4-23·24·25 직접 매핑) — **[LOCAL-OK]**
- **AD-2**: Hystrix 3-state 회로 차단기 — **[LOCAL-OK]** (in-process)
- **AD-3**: 사용자 비기술 안내만(자동 재시도 0) — anchor ④ 부담↑ 위험

### §3.1.4 단계 (c) 진행 보고 매체 옵션 (※ 형식 확정은 §0.3 예외 (iii) workflow.md 책임 — 후보만 보존)

- 파일 append (snapshot.md) / Hook 실시간 / sub-agent 보고 / TUI 진행 바 — 모두 **[LOCAL-OK]** 후보군.

### §3.1.5 단계 (e) 기본 코퍼스 옵션

- **E-1**: 0건(사용자 적재 강제) — 임계 1회 미준수 위험.
- **E-2**: 핵심 가이드라인 N건 자동 적재(공개 자료) — anchor ② 예외 박제 필요.
- **E-3**: 이전 세션 archive 복원(R-9) — Phase 0에는 부적용.

---

## §3.2 T2 — 참모 5 행동 + FR-1~15 통합 시퀀스 분배

> **전담 영역**: PRD §0.2 참모 5 행동 + §4.11 FR 통합 시퀀스 9단계 + FR-1~FR-15 15개를 *Claude Code의 sub-agent / hook / skill / slash command / MCP / Agent Team* 구조로 어떻게 분해할지. 특히 B-Map-1·2·3.

### §3.2.1 T2 아이디어 6건

#### **T2-A — Q-Comprehension sub-agent (질문이해 전담)**
- **핵심**: PRD §0.2 행동 1 + FR-10을 단일 sub-agent로 격리. 질문 입력 시 *문자/암묵/정치/발신자 관심사* 4축 사전 해석을 *해석 박스* 산출물로 박제.
- **★ 제1 목적 연결**: V-3("충분히 이해") · FR-10 · 참모 행동 1 · B-Map-1 닫힘 경로 후보.
- **트레이드오프**: prompt token 증가·sub-agent 호출 latency vs NFR-3 즉답성. 단일 에이전트화로 V-3 사용자측 측정(AC-10.4)이 명확해지나 첫 응답 5분(Phase 0)/2분(Phase 1) 임계 압박.
- **로컬 실행 적합성**: **[LOCAL-OK]** — Claude Code sub-agent는 in-process. **[LOCAL-AMBIG]** — Claude API 사용 시 anchor ② 검증 필요(구독 CLI는 LOCAL-OK 정합).
- **출처**: T2.

#### **T2-B — Recipient-Schema slash command (수신자 분기 시연 도구)**
- **핵심**: `/recipient` 같은 슬래시 명령으로 *상사/유관부서/자기/규제기관/피교육자* 5종 답변 변형을 동일 인용 셋에서 강제 재산출. B-Map-2(answer schema·역할 메타) 닫힘 경로의 *최소 시연 표면*.
- **★ 제1 목적 연결**: V-2 · FR-13 · 참모 행동 2(맥락 추론) · B-Map-2.
- **트레이드오프**: 슬래시는 사용자 명시 호출 — NFR-7 자동성과 충돌. 그러나 FR-12 인스펙터 시연 모드와 직결되어 audit 가치 큼.
- **로컬 실행 적합성**: **[LOCAL-OK]**.
- **출처**: T2.

#### **T2-C — Longitudinal Hook 트리오 (PostToolUse·Stop·SessionStart)**
- **핵심**: B-Map-3 닫힘 경로 후보. (i) PostToolUse hook이 답변 산출 직후 *질문 패턴·수신자·★ 4 키워드 충족 여부*를 SOT의 longitudinal index에 누적. (ii) Stop hook이 *trend digest* 증분 갱신. (iii) SessionStart hook이 *어제의 답변 인덱스*를 RLM 포인터로 복원. AGENTS.md의 Context Preservation System 패턴 직접 차용.
- **★ 제1 목적 연결**: V-1("QA 업무 중") · FR-14 · 참모 행동 4·5 · B-Map-3.
- **트레이드오프**: NFR-10.3 비방해성과 정면 충돌 — hook이 background로 동작해야 ★ 첫 응답 차단 0건 충족. SOT 단일 쓰기(절대 기준 2)와 longitudinal 누적의 동시성 제어 부담.
- **로컬 실행 적합성**: **[LOCAL-OK]** — 모든 hook은 로컬 Python 스크립트.
- **출처**: T2.

#### **T2-D — 3-Way Agreement skill (Claude+Codex+Gemini 합의 스킬)**
- **핵심**: skill로 캡슐화된 합의 절차. 입력=인용+권고 후보 → 단계 (1) Claude(in-session) 1차 산출 → (2) `codex` CLI [LOCAL-CLI-CANDIDATE] 호출로 2차 의견 → (3) `gemini` CLI [LOCAL-CLI-CANDIDATE] 호출로 3차 의견 → (4) ≥2-of-3 동의 게이트. anchor ⑤ "구독 CLI only" 정합. final-research §3.13·r04-CC-parking F-4 직접 차용.
- **★ 제1 목적 연결**: V-8(방향성 답변) · FR-6 · NFR-2.
- **트레이드오프**: 즉답성(NFR-3) 직격 — 3 모델 직렬 호출 시 60-120초 한도 초과 위험. 폴백(Claude-only 1-model + *single-model unverified* 마킹, R-9 (g)) 필수.
- **로컬 실행 적합성**: **[LOCAL-OK]** (구독 CLI 로그인 상태 가정 시) / **[LOCAL-FALLBACK]** (lapse 시 Claude-only 자동 전환).
- **출처**: T2.

#### **T2-E — FR-15 Active-Estimation hook (능동 추정 박제 + 부정 트리거)**
- **핵심**: PreToolUse/UserPromptSubmit hook으로 *모든 미해결 변수에 추정값 박제*. 사용자 자연어 부정 시 SOT 갱신 + 영향 §·FR·NFR·SC·CON 자동 재계산을 background에서 수행 (NFR-10.3 (d) 정합). §1.3.2 재귀 깊이 임계(≤3·≤5)는 hook 자체 내부 카운터로 강제.
- **★ 제1 목적 연결**: V-N 거버넌스 · FR-15 · 참모 행동 3(권고) · §1.3.2 재귀 임계 · C-Map-8.
- **트레이드오프**: hook이 사용자 입력에 매번 개입 → NFR-10.1 입력 부담 증가 위험. 재계산 깊이 ≤5 임계 도달 시 *명시 trade-off 제시 모드 강제 전환*(AC-15.4)이 깔끔하게 매핑됨.
- **로컬 실행 적합성**: **[LOCAL-OK]**.
- **출처**: T2.

#### **T2-F — Inspector-Demo Agent Team (FR-12 시연 격리 swarm)**
- **핵심**: AGENTS.md의 P2(전문성 기반 위임 구조)·Agent Team 프로토콜 차용. 인스펙터 응대 시 *질의 → 인용 → 검증 → sign-off → release* 5 sub-agent를 *격리 worktree* [LOCAL-OK]에서 재현. ALCOA+ Attributable 별도 영역(B-Map-10)을 swarm SOT에 박제.
- **★ 제1 목적 연결**: ★ "QA 업무" 외부 검증 가능성 · FR-12 · SC-7 · B-Map-4.
- **트레이드오프**: swarm 띄우는 동안 사용자 본 워크플로우 비방해(AC-12.3 격리) PASS 가능. 그러나 swarm SOT와 본 SOT의 cross-ref 일관성 자체가 신규 BLOCKER 잉태 위험.
- **로컬 실행 적합성**: **[LOCAL-OK]**.
- **출처**: T2.

### §3.2.2 §4.11 9단계 시퀀스 분배 매트릭스 (옵션 2~3개씩)

| 단계 | 작동 FR | 후보 컴포넌트 (옵션 A / B / C) |
|---|---|---|
| 1 질문이해·맥락 추론 | FR-10 + FR-13 | A: T2-A Q-Comprehension sub-agent / B: skill (`/comprehend`) + slash / C: UserPromptSubmit hook으로 자동 호출 |
| 2 코퍼스 검색·가이드라인 식별 | FR-4·5 + FR-11 | A: 전용 retrieval sub-agent / B: skill 캡슐화 / C: MCP server [LOCAL-MCP-CANDIDATE — 로컬 PDF 코퍼스 매개] |
| 3 인용·페이지 캡처·deep-link | FR-1·2·3 | A: PostToolUse hook (`output_secret_filter` 패턴 차용) / B: 전용 evidence sub-agent / C: skill |
| 4 분류·권고 또는 트렌드 | FR-6 또는 FR-5 | A: T2-D 3-Way Agreement skill / B: Claude-only sub-agent (Phase 0) / C: agent team (방향성 답변에 한해) |
| 5 다층 검증 (verbatim·교차·인간 게이트) | NFR-2 | A: validate_verification.py 패턴 hook / B: T2-D skill 통합 / C: reviewer sub-agent (`.claude/agents/reviewer.md` 차용) |
| 6 수신자 양식 분기 | FR-13 | A: T2-B Recipient-Schema slash / B: 답변 후처리 sub-agent / C: skill |
| 7 *draft for human review* 마킹 | FR-7 | A: PostToolUse hook 자동 부착 / B: skill 마지막 단계 / C: 답변 산출 sub-agent 내부 의무 |
| 8 ALCOA+ 감사 진입 | FR-8 | A: PostToolUse hook (`work_log` 패턴 차용) / B: T2-F Inspector-Demo team의 audit sub-agent / C: SQLite WAL append 직접 hook |
| 9 다음 무기 + 학습 흡수 | FR-14 | A: T2-C Longitudinal Hook 트리오 / B: Stop hook + Knowledge Archive 패턴 / C: 별도 skill (`/next-weapon`) |
| (병렬) 능동 추정 박제 | FR-15 | A: T2-E FR-15 hook / B: skill / C: orchestrator 직접 처리 |
| (병렬) 인스펙터 시연 | FR-12 | A: T2-F swarm / B: slash command (`/inspector-demo`) / C: skill |

### §3.2.3 참모 5 행동 ↔ Claude Code 메커니즘 매핑

| 행동 | 후보 매핑 |
|---|---|
| ① 질문 이해 | sub-agent 위임(T2-A 우선) / UserPromptSubmit hook 자동 트리거 / SOT의 *해석 박스* 필드 갱신 |
| ② 맥락 추론 | sub-agent 내 *수신자 메타 enum* 박제 / FR-10·FR-13 통합 prompt 패턴 / SOT의 *recipient* 필드 |
| ③ 권고 (결정 아님) | T2-D 3-Way Agreement skill / `reviewer.md` 적대적 검증 sub-agent / FR-15 능동 추정 박제 hook |
| ④ 다음 무기 | Stop hook 증분 갱신 / Knowledge Archive 패턴 / SOT의 *next-weapon* 필드 |
| ⑤ longitudinal | T2-C hook 트리오 / SessionStart RLM 복원 / Trend Digest skill 정기 호출(일/주 단위) |

> 각 행동의 산출물은 *모두 단일 SOT*(예: `state.yaml`)에 누적 — 절대 기준 2 정합. SOT 쓰기는 Orchestrator만 — sub-agent들은 read만, 결과는 Orchestrator가 흡수.

### §3.2.4 3-way model agreement 4 옵션 (anchor ⑤ 구독 CLI only)

| 옵션 | 호출 방식 | 합의 메커니즘 | LOCAL 태그 |
|---|---|---|---|
| **O1: 직렬 CLI 체인** | Claude in-session → Bash로 `codex` CLI [LOCAL-CLI-CANDIDATE] → Bash로 `gemini` CLI [LOCAL-CLI-CANDIDATE] | T2-D skill 내부 결정적 비교 (인용 verbatim 일치 + 권고 enum 매칭) | [LOCAL-OK] 단, 2개 외부 CLI 로그인 가정 |
| **O2: 병렬 호출 (Bash run_in_background)** | 3 모델 동시 실행 후 Monitor로 수렴 | ≥2-of-3 동의 게이트, 미달 시 인간 게이트 격상 | [LOCAL-OK] — 즉답성 유리 |
| **O3: Agent Team swarm** | 3 sub-agent (각각 Claude/Codex-CLI proxy/Gemini-CLI proxy)로 swarm | Team Lead가 합의 판정 + SOT 박제 | [LOCAL-OK] — AGENTS.md P2 패턴 직접 차용 |
| **O4: 폴백 단일 모드** | Claude-only | *single-model unverified* 마킹 + 재검증 큐 등록 (R-9 (g)) | [LOCAL-FALLBACK] — 구독 lapse 시 자동 전환 |

> **추가 후보**: [LOCAL-MCP-CANDIDATE] MCP server로 외부 CLI를 추상화하면 sub-agent 인터페이스 통일 가능 — 다만 anchor ⑤ 정합성(MCP가 SaaS 아닌 로컬 프로세스인지) 사용자 단언 필요.

---

## §3.3 T3 — 로컬 자원·Storage·즉답성·자가복구

> **전담 영역**: PRD NFR-9 가-7 + R-10 (storage 누적·정리, ★ 확정 훼손) + NFR-3 즉답성(B-Map-7) + NFR-10 비방해성(B-Map-5) + R-9 (f) outage / (g) 구독 lapse 폴백 + FR-9 AC-9.4 자율 자가복구.

### §3.3.1 T3 아이디어 6건

#### **T3-A — Storage Lifecycle Tiered Policy (SLTP)**
- **핵심**: 5종 자산(코퍼스 PDF / 페이지캡처 PNG / 동결본 / audit log / FR-14 학습 데이터)을 *법정 보존 등급*에 따라 4-tier 분류 (T0 절대불변 / T1 무손실 압축 / T2 손실 압축 / T3 정리 가능). audit log·동결본은 T0 고정, 페이지캡처는 deep-link 생존 시 T2 강등 후보.
- **★ 제1 목적 연결**: ★ "QA 업무 *중*" V-1 longitudinal 동거 6개월~7년 *지속 가능성* + R-10 본문 박제. 디스크 고갈 = ★ 받기 차단.
- **트레이드오프**: T2 손실 압축이 FR-12 인스펙터 시연 시 *과거 답변 단계별 흐름 시각 재현 PASS* 의무 (R-10 (d))와 충돌 가능 → 인용 본문 가독성 PASS 임계 단언 필수.
- **로컬 실행 적합성**: **[LOCAL-OK]**.
- **출처**: T3.

#### **T3-B — Disk Watermark 3-Stage Trigger**
- **핵심**: macOS `df` 기반 watermark 3-stage — *Green / Yellow(임계 N% 도달, 사용자 비기술 안내) / Red(임계 미달, 신규 적재 차단·답변 산출만 유지)*. NFR-9 가-7 빌드 진입 점검 + R-10 (b) 운영 중 주기 점검 통합.
- **★ 제1 목적 연결**: NFR-10.3 (b) "1만 페이지 적재 중 ★ 답변 산출 우선 의무" 자동 강제 + B-Map-9.
- **트레이드오프**: 임계값 N%는 ★ 4 키워드 임계와 동급 *사용자 직접 단언* 영역 — 시스템 추정 금지. workflow.md에서 사용자 단언 입력 UX 필요.
- **로컬 실행 적합성**: **[LOCAL-OK]**.
- **출처**: T3.

#### **T3-C — Latency Budget Self-Audit Loop (LBSA)**
- **핵심**: NFR-3 5분/30분(Phase 0)·2분/10분(Phase 1) 추정값과 final §2.3.5 *60-120s wall-clock + 40-60K tokens* 정합을 빌드 진입 시 + 일일 재검증. 미정합 시 사용자에게 비기술 trade-off 제시 (NFR-3 본문 박제 정합).
- **★ 제1 목적 연결**: ★ "받는" 단발 수령(V-9) 본질 — 첫 응답 임계 미달 시 ★ 가치 0 + B-Map-7.
- **트레이드오프**: 자기 점검 자체가 자원 소모 → NFR-10.3 (a)(b) 비방해 의무 위반 우려. 점검 주기·시점 단언 필요.
- **로컬 실행 적합성**: **[LOCAL-OK]**.
- **출처**: T3.

#### **T3-D — External Storage Failover (ESF)**
- **핵심**: 외장 HDD·NAS *수신* 한정 (anchor ② 정합 — 송출 아닌 사용자 자산). Red watermark 도달 시 사용자에게 외부 storage 마운트 안내 + symlink-based migration. 클라우드 BLOCKED.
- **★ 제1 목적 연결**: 정리 정책 vs 7년 보존 충돌 시 *제3 옵션* + V-1 longitudinal 연속성 + R-10 (e).
- **트레이드오프**: NAS 마운트 끊김 시 deep-link 사망 위험 — FR-3 AC-3.4.1 (i) 동결본 도달 보존과 정합 검증 필수. 외장 매체 실패 시 fallback 매체 단언 필요.
- **로컬 실행 적합성**: **[LOCAL-OK]** (클라우드 **[LOCAL-BLOCKED]**).
- **출처**: T3.

#### **T3-E — Failover Matrix 4-Scenario**
- **핵심**: 4 운영 실패 시나리오별 fail-fast vs fallback vs degraded 분기 단언:
  - (1) Anthropic outage (R-9 (f)) — fallback: 사용자 비기술 안내 + Phase 3 로컬 LLM 후보 / fail-fast: 수동 재시도 안내
  - (2) 구독 lapse (R-9 (g)) — degraded: Claude-only single-model + *unverified* 마킹 + 재검증 큐
  - (3) 디스크 풀 (R-10) — degraded: 적재 차단 + 답변 산출 유지 / fail-fast: 시스템 정지
  - (4) 적재 자원 경합 (NFR-10.3 (b)) — fallback: 적재 일시 중단 + 답변 자원 우선
- **★ 제1 목적 연결**: ★ longitudinal 동거 6개월~7년 *연속성* + ★ "받기" 비방해.
- **트레이드오프**: degraded 모드의 답변 품질 vs fail-fast의 즉시 인지. NFR-2 임시 약화 박제(R-9 (g))와의 정합 자기 점검 의무.
- **로컬 실행 적합성**: **[LOCAL-OK]**.
- **출처**: T3.

#### **T3-F — Resource Contention Scheduler (RCS)**
- **핵심**: macOS `nice`·QoS·CPU affinity 기반 우선순위 — *답변 산출 = real-time class / 적재·압축·정리 = background class*. NFR-10.3 (a)~(d) 4 자원 경합 항목 통합 강제.
- **★ 제1 목적 연결**: NFR-10 비방해성 본질 — 사용자 ★ 답변 1건 수령이 시스템 내부 행위에 차단되지 않음.
- **트레이드오프**: scheduler 자체 오버헤드 vs 비방해 본질. Apple Silicon Metal/CoreML 처리와 nice priority 정합 미검증.
- **로컬 실행 적합성**: **[LOCAL-OK]**.
- **출처**: T3.

### §3.3.2 6개월~7년 Storage 누적 추정 모델 (자산별 trigger 임계 후보)

| 자산 | 6개월 | 1년 | 5년 | 7년 | 정리 trigger 임계 후보 |
|------|------|-----|-----|-----|----------------------|
| **PDF 코퍼스** | 초기 1만 페이지 (~5-15GB) | +갱신분 누적 | 동일 + deprecation 정리 | 동일 | FR-11 갱신 시 deprecated 버전 *동결본만 유지·작업 사본 정리* |
| **페이지캡처 PNG** (FR-2, 200dpi) | 답변별 N매 × 일일 답변 수 (추정 회피) | 선형 증가 | 누적 임계 도달 | 동일 | **deep-link 생존 시 손실 압축(WebP) 강등**. 사망 시 T0 무손실 유지 (FR-3 AC-3.4.1 (ii) fallback 본질) |
| **동결본** (AC-3.4.1 (i)) | 인용 횟수 비례 | 동일 | 누적 | 동일 | **T0 절대불변** — 정리 금지 (★ 도달 보존 의무) |
| **Audit log** (FR-8/NFR-8) | 모든 액션 hash chain | 선형 | 5년 누적 | **7년 = 절대 보존** | **T0 절대불변** — 7년 미달 시 정리 금지 (FDA biologics) |
| **FR-14 학습 데이터** | 패턴·피드백 누적 | 동일 | 임계 도달 가능 | 동일 | **6개월 미참조 패턴 = T2 강등 후보** / 1년 미참조 = T3 정리 후보 (사용자 단언 필수) |

> **단정 회피**: 구체 GB값은 ★ 4 키워드 임계와 동급 사용자 단언 영역. 시스템 추정 금지 (Appendix D N4-1 정합).

### §3.3.3 즉답성 임계 정합 검증 의무 후보

- **(a) 빌드 진입 1회 점검**: NFR-3 임계(5분/2분, 30분/10분) ↔ final §2.3.5 60-120s wall-clock + 40-60K tokens + N4-25 timeout budget(research 300s/planning 120s/implementation 900s) 정합 PASS/FAIL 보고.
- **(b) 운영 중 주기 점검**: 7일 이동평균 첫 응답 시간 vs 임계. 미달 시 사용자에게 *임계 변경 권고 / 그대로 사용* 비기술 trade-off 제시.
- **(c) 자기 진단 트리거**: FR-10 AC-10.5 *부족·재해석 응답 5회/주 초과*와 정합 통합 — 임계 미달이 답변 품질 하락의 근본 원인인지 분리 진단.

### §3.3.4 자가복구·폴백 매트릭스

| 시나리오 | fail-fast | fallback | degraded | 트레이드오프 |
|---------|----------|----------|----------|------------|
| **Anthropic outage** | 즉시 정지 + 사용자 알림 | Phase 3 로컬 LLM (★ 4 키워드 충족 PASS 의무) | — | fail-fast = ★ 즉답성 차단 / fallback = Phase 3 빌드 부담 |
| **구독 lapse** (R-9 (g)) | 정지 | — | Claude-only + *unverified* 마킹 + 재검증 큐 | degraded = NFR-2 임시 약화 박제 / fail-fast = ★ 받기 차단 |
| **디스크 풀** (R-10) | 시스템 정지 | 외부 storage 수신 | 적재 차단·답변 산출 유지 | degraded = ★ 답변 산출 우선 / fail-fast = 안전하지만 ★ 차단 |
| **적재 자원 경합** | — | 적재 일시 중단 | RCS 우선순위 분배 | fallback = NFR-10.3 (b) 박제 정합 / degraded = scheduler 오버헤드 |

---

## §3.4 T4 — 검증·감사·인스펙터·외부 검증

> **전담 영역**: PRD §1.3.3 사용자 단언 거버넌스 (B-Map-10 ★ 확정 훼손) + SC-6.3 ★ 측정 3중 trilemma (B-Map-11 ★ 확정 훼손) + FR-7 인간 검토 + FR-8 audit + FR-12 인스펙터 시연 (B-Map-4) + NFR-1·2 인용 정확도·환각 봉쇄 + §4.11 5단계 다층 검증 + AC-3.4 도달 보존 + R-9 (g) 재검증 큐.

### §3.4.1 T4 아이디어 6건

#### **T4-A — verbatim-100% 결정적 검증 게이트 (Citation Faithfulness Gate)**
- **핵심**: 답변 release 직전 *모든 인용 문자열* 대 *원문 PDF 추출 텍스트*를 결정적 매칭(Levenshtein·NFC 정규화 후 ≥ 0.97 + 결정적 최보수=1.0). 미달 1건이라도 발견 시 release 차단.
- **★ 제1 목적 연결**: V-5 "정확한 인용" 신성성 + NFR-1 fixed 100% 임계 + §1.3.1 ★ 4 키워드 *능동 추정 박제 모드 적용 제외* 정합 + ALCOA+ Accurate·Original 직접 충족.
- **트레이드오프**: OCR 노이즈가 있는 스캔 PDF 시 false-FAIL → 답변 abstain 빈발 가능. NFR-9 가-2 "디지털 PDF" 가정 위반 시 시나리오 무너짐.
- **로컬 실행 적합성**: **[LOCAL-OK]** (PyMuPDF·Apple Vision OCR 로컬 후보).
- **출처**: T4.

#### **T4-B — 다층 검증 게이트 (L0 → L1 → L1.5 → L2) ↔ §4.11 5단계 통합**
- **핵심**: CLAUDE.md의 4계층 품질 보장(L0 Anti-Skip / L1 Verification / L1.5 pACS Self-Rating / L2 Calibration·Reviewer)을 §4.11 "5단계 다층 검증"에 매핑 — *5단계 = L0 anti-skip + L1 결정적 verbatim + L1.5 self-rating(F/C/L) + L2 @reviewer + L2′ @fact-checker*. 각 단계별 PASS/FAIL 게이트가 SOT audit log에 박제.
- **★ 제1 목적 연결**: NFR-2 "1차 차단 100% / 2차 차단 80%" + V-5·V-6·V-7 신성성 + `fact-checker.md`의 *claim-by-claim 독립 검증* DNA 그대로 흡수.
- **트레이드오프**: 4계층 통과 = 답변당 1건 60-120초 wall-clock × 4배 = 즉답성(NFR-3 Phase 0 5분 / Phase 1 2분) 임계 압박. 폴백 필요.
- **로컬 실행 적합성**: **[LOCAL-OK]** (검증기 자체) / **[LOCAL-PARTIAL]** (3-way model agreement = OpenAI/Gemini 구독 CLI 호출 발생).
- **출처**: T4.

#### **T4-C — 사용자 단언 거버넌스 *별도 영역 audit log* (§1.3.3 직접 박제)**
- **핵심**: ★ 4 키워드 임계 사용자 직접 단언(V-5·V-6·V-7·V-8)을 일반 audit log와 *물리 분리된 별도 영역*에 append-only 박제. 단언자(=사용자)·시각·변수ID(V-N)·단언값·자연어 원문 verbatim 5-tuple. 덮어쓰기 금지·이력 보존.
- **★ 제1 목적 연결**: §1.3.3 ★ 확정 훼손 본문 박제 직접 해소 + ALCOA+ 9속성 모두 (Attributable·Legible·Contemporaneous·Original·Accurate·Complete·Consistent·Enduring·Available) 충족 + ★ "정확한 인용" 신성성이 6개월·1년·5년 후에도 invisible화되지 않음 + B-Map-10.
- **트레이드오프**: 별도 영역 추가 = NFR-9 가-7 디스크 누적 가속 (R-10 정리 정책 부담). FR-12 시연 시 *2개 영역 cross-join* 시각 재현 복잡도.
- **로컬 실행 적합성**: **[LOCAL-OK]**.
- **출처**: T4.

#### **T4-D — FR-12 인스펙터 시연 모드 *시간여행 재현* + 격리 컨테이너**
- **핵심**: 과거 답변 1건의 *그 시점 SOT 스냅샷*(질의·인용·검증 게이트 PASS·sign-off·release·★ 임계 단언값)을 단계별로 시각 재현. 시연 동안 사용자 *다른 워크플로우*는 read-only mount로 격리(B-Map-4). 시연 자체의 access log를 ALCOA+로 기록(FR-12 AC-12.4).
- **★ 제1 목적 연결**: §1.3.3-(iv) "단언 이력 시각 재현 의무" + SC-7 외부 검증 가능성 + V-9 "받기" 비방해(NFR-10.3 (c) — 시연 중에도 ★ 답변 수령 차단 금지).
- **트레이드오프**: 격리 컨테이너 = 자원 2배. NFR-3 즉답성과 자원 경합. 시연 중 새 ★ 답변 산출 시 *시연 SOT 스냅샷이 stale*되는 경계 사례.
- **로컬 실행 적합성**: **[LOCAL-OK]** (LXC/macOS sandbox 후보) / **[LOCAL-ANCHOR-EXEMPT]** (시연 결과 외부 export 시).
- **출처**: T4.

#### **T4-E — NFR-2 폴백 *재검증 큐* 자동 등록 + 임시 약화 박제**
- **핵심**: 구독 lapse·외부 outage(R-9 (f)·(g))로 *3-way agreement → Claude-only 1-model* 폴백 시 답변에 `single-model unverified` 마킹 + audit log "폴백 모드" 별도 표시 + 정상 모드 복귀 시 자동 *재검증 큐* 처리. 재검증 결과가 원본과 분기 시 사용자 알림 + 답변 수정·철회 트리거.
- **★ 제1 목적 연결**: NFR-2 임시 약화 박제 (★ 80% 임계 lapse 기간 한정 약화) + V-5·V-7 신성성 보존 — 폴백 기간도 *가시적 약화 표시*로 사용자가 인지 가능 + R-9 (g) 직접 박제.
- **트레이드오프**: 큐 누적 시 정상 복귀 후 일시적 자원 폭증 → NFR-3 즉답성 영향. 재검증 결과 *번복* 시 사용자 신뢰도 충격(특히 이미 외부 release된 답변).
- **로컬 실행 적합성**: **[LOCAL-OK]** (큐 자체) / **[LOCAL-PARTIAL]** (재검증 시 3-way 호출).
- **출처**: T4.

#### **T4-F — SC-6.3 면-③ *외부 검증 평가 체크리스트* 박제**
- **핵심**: 6개월 운영 후 *무작위 추출 답변 N건*에 대해 *★ verbatim 4 키워드 + 참모 5 행동* 체크리스트 30~50 항목 형식. 수행자·시기·기준 후보군 박제(아래 §3.4.3).
- **★ 제1 목적 연결**: SC-6.3 ★ 측정 3중 trilemma — 면-③ 부재 시 측정 무효 (anchor 8 본문 박제 정합) + B-Map-11.
- **트레이드오프**: 외부 평가자 의존 = anchor ② "외부 송출 ZERO" 충돌 가능 (위탁 시 사본 송출). 인스펙터 단독 의존 시 빈도 부족 → trilemma 면-② 정량 측정 의존도 상승.
- **로컬 실행 적합성**: **[LOCAL-PARTIAL]** (수행자 분기에 따라).
- **출처**: T4.

### §3.4.2 §1.3.3 사용자 단언 거버넌스 후보 매트릭스

#### (i) audit log 별도 영역 schema 옵션

- **i-1 (단일 SOT 내 namespace 분리)**: SOT 단일 파일 + `assertions:` 별도 namespace 박제. 절대 기준 2 SOT 단일 파일 정합 ✓.
- **i-2 (별도 SQLite WAL append-only DB)**: N4-22 정합. read-only view를 메인 SOT에서 join. 무결성·hash chain 직접.
- **i-3 (별도 ledger 파일 — JSONL append-only)**: 가장 단순, 인스펙터 시연 시 plain-text 가독성 ✓.

#### (ii) ALCOA+ Attributable 5-tuple 박제 매체

- **ii-1**: `{ user_id, ts_ISO8601_UTC, V_id, value, source_verbatim }` JSONL 1줄 = 1단언.
- **ii-2**: hash chain + 이전 record hash 포함 (N4-27 21 CFR Part 11 §11.10(e) 정합).
- **ii-3**: PROV-DM 기반 graph 표현 (N-10 정합, 그러나 *시각 재현*에 무거움 — anchor 7 정합 부담).

#### (iii) append-only 이력 보존 메커니즘

- **iii-1 (file-system level append-only)**: macOS `chflags uappend` flag — root 권한 필요, 사용자 환경(NFR-9 가-1) 충돌 가능.
- **iii-2 (application-level immutability + hash chain)**: 쓰기는 코드만, 변경 = 새 record + 이전 record 무효화 사유 박제. **anchor ④ 정합 (사용자 코드 무능)**.
- **iii-3 (write-once filesystem 별도 파티션)**: 과도. 1인 macOS 환경에 부적합.

#### (iv) FR-12 시연 시 시각 재현

- **iv-1**: 답변 ID로 그 시점 단언 ledger lookup → 인용·임계 *함께* 표시.
- **iv-2**: 답변 SOT record에 단언 ledger pointer 직접 박제 → cross-join 부담 회피.
- **iv-3**: 시연 모드에서 *답변+단언 통합 view*를 미리 materialize.

### §3.4.3 SC-6.3 면-③ 외부 검증 trade-off 매트릭스

| 차원 | 옵션 | 장점 | 단점 |
|---|---|---|---|
| **수행자** | 인스펙터 | 도메인 권위 | 6개월 1회 빈도 부족 / 비용 |
| | 사용자 위탁 외부 평가자 | 빈도 자유 | anchor ② 송출 충돌 / V-10 1인 한정 위반 가능 |
| | Claude Code 자기 평가 | 자동·즉시 | 면-① 자기평가 중복 = trilemma 무결성 훼손 |
| | 결합 (인스펙터 6개월 + Claude 분기 + 사용자 위탁 무작위) | trilemma 무결성 ✓ | 거버넌스 복잡 |
| **기준** | ★ verbatim 4 키워드 체크리스트 | 직접 정합 | 4 키워드 외 *참모 5 행동* 부재 위험 |
| | 참모 5 행동 체크리스트 | §0.2 정체 정합 | ★ 외연 확장 위험 (Q-7 약화 정신 위반 가능) |
| | 결합 (4 + 5 = 9 항목 체크리스트) | 균형 | 항목 30+ 시 평가 부담 |
| **시기** | 6개월 1회 | 안정적 | 초기 변동 포착 불가 |
| | 분기 | 변동 포착 | 자원 부담 |
| | 무작위 추출(월별 N건) | 통계적 sound | 시연 자원 분산 |

### §3.4.4 다층 검증 게이트 ↔ §4.11 5단계 매핑 옵션

| §4.11 5단계 | CLAUDE.md 4계층 매핑 후보 | NFR-2 폴백 약화 정합 |
|---|---|---|
| 5단계-(1) verbatim 매칭 | **L0 Anti-Skip + L1 Verification (결정적)** | 폴백 무관 — 결정적 |
| 5단계-(2) 다중 모델 교차 | **L1.5 pACS** + 3-way model agreement | 폴백 시 단일 model = 임계 80% 임시 약화 박제 (NFR-2 (i)) |
| 5단계-(3) fact-checker 독립 검증 | **L2 (`fact-checker.md` DNA)** — claim-by-claim WebSearch/WebFetch | 폴백 시 WebSearch 가능성 변동 |
| 5단계-(4) reviewer 적대적 검토 | **L2 (`reviewer.md` DNA)** — Pre-mortem + Independent pACS + min(F,C,L) | 폴백 무관 — Read-only 검증 |
| 5단계-(5) 인간 검토 임계 | **L2′ FR-7 sign-off gate** | 폴백 시 인간 sign-off *마킹 단계 추가* (single-model unverified) |

#### 통합 옵션 3가지

- **통합-A (직렬 5게이트)**: 1→2→3→4→5 순차. 모든 PASS 시 release. 즉답성 압박 큼.
- **통합-B (병렬 + 결과 합산)**: 1·2·3 병렬 → 4·5 직렬. 자원 소모 크나 wall-clock 단축.
- **통합-C (조건부 단축)**: ★ 직접 임계(V-5 100%) 미달 시 즉시 abstain — 5게이트 진입 차단. 자원 절약.

---

## §3.5 T5 — 단순성 견제 (Agent B 잔존 위협 방어)

> **역할**: T1·T2·T3·T4 아이디어가 *오버엔지니어링 / 추상화 폭발 / 부록 분량 무한 확장*으로 흐르지 않도록 견제. PRD 4차 적대적 성찰 Agent B 7 공격 정신 + M-Map-3 부록 분량 + CAP-2 단순성 직접 차용.

### §3.5.1 단순성 가드레일 G-1~G-7 (workflow.md 제작 시 *내부 채점 기준*)

- **G-1 (Phase 0 최소 viable 가설)**: Phase 0은 ★ verbatim 4 키워드(V-5·V-6·V-7·V-8)에 직접 닿는 FR만 진입 — *1차 hypothesis*: FR-1·2·3·10·11·15 6개로 ★의 약 80% 가치 충족 가능 (Agent B-2 7 공격 정합). 나머지 9 FR(특히 FR-12 인스펙터·FR-13 수신자 양식·FR-14 longitudinal·SC-7 인스펙터)은 Phase 1+ 후순위 후보로 *ROADMAP §8 정합 검증* 의무.
- **G-2 (★ 4 키워드 임계 약화 절대 금지)**: G-1의 단순화는 *FR 수 축소*에만 적용 — V-5/6/7/8 verbatim 100% / 부착 100% 임계는 §1.3.1 적용 제외 박제대로 *건드리지 않음*. 단순성을 위해 임계 약화는 B-3 공격 자기 부정.
- **G-3 (부록 ≤ 본문 1.5배 임계)**: workflow.md *본문 vs 부록* 비율 임계 후보 — *본문 1.5배 초과 시 부록 분할/외부화 의무*. PRD가 부록 ~45%로 측정된 점(M-Map-3) 정합. workflow.md 부록은 (i) 트레이드오프 매트릭스·(ii) 검증 체크리스트·(iii) Cross-ref 색인까지로 한정.
- **G-4 (sub-agent 수 임계)**: Claude Code sub-agent는 *5개 이하* 상한 가설 — `@translator·@reviewer·@fact-checker` 기존 3 + 새 2개까지. 5개 초과 제안 시 *통합 agent + prompt 패턴 분기*로 대안 검토 의무 (G-9.1).
- **G-5 (hook 수 임계)**: PostToolUse hook은 *3개 이하* 상한 가설 — `output_secret_filter / update_work_log / generate_context_summary` 기존 정합 정도. PreToolUse는 *2개 이하*(차단·경고).
- **G-6 (slash command 수 임계)**: 사용자 자연어 1회(§0.5 (b) ≤ 5회) 정신 정합 — slash command는 *3개 이하* 상한 가설 (`/install·/maintenance` 기존 + 1). 사용자가 외워야 하는 명령은 anchor ④ 위반이므로 자연어 호출 우선.
- **G-7 (MCP 서버 수 임계)**: 가설로 *1개 이하* — 가능하면 0개. Bash CLI 호출(예: PyMuPDF, Skim) + Hook 조합으로 대체 가능한 경우 MCP 서버 추가 거부. anchor ② 로컬 정합 + 설치 부담 회피.

### §3.5.2 축소 대안 G-9.1~G-9.4 (다른 teammate 복잡 후보의 단순 대안)

- **G-9.1 (sub-agent 5 분배 vs 1 통합 agent + 5 prompt 패턴)**: ★ 답변 산출 §4.11 9단계에 대해 단계별 sub-agent를 분리 배치하는 안 vs *1 통합 답변 agent + 단계별 prompt 변형 5종*으로 압축하는 안. 후자가 G-4 임계 정합·디버깅 단순. trade-off: sub-agent 분리는 사고 격리(reviewer 자기 부정 회피)에 유리.
- **G-9.2 (Hook 다층 vs PostToolUse 1개 통합 디스패처)**: AgenticWorkflow 본 프로젝트가 이미 `context_guard.py` 통합 디스패처 패턴을 채택한 정합 — workflow.md 자식 시스템도 *PostToolUse 단일 디스패처 + 분기*로 G-5 정합 가능. trade-off: 단일 디스패처는 단일 장애점, 분리는 책임 분리.
- **G-9.3 (MCP 서버 N개 vs Bash CLI 호출 N개)**: PyMuPDF·Skim deep-link·verbatim 매칭은 모두 Bash + Python 스크립트로 실행 가능 — MCP 서버 0개 가설(G-7) 견지. trade-off: MCP는 type-safe 호출 + 권한 일원화 이점.
- **G-9.4 (Phase 0 빌드 디버깅 0건을 위한 자가 진단 스크립트 1개 vs 다층 검증 게이트)**: §0.5 (d) "디버깅 0건"은 다층 검증보다 *빌드 진입 자기 점검 1개 스크립트(NFR-7·NFR-9 정합)*가 단순. trade-off: 단일 스크립트 실패 시 진단 어려움.

### §3.5.3 ★ 4 키워드 100% 임계 오버 위험 점검 (B-3 재점검)

- §1.3.1이 V-5/6/7/8 임계를 *사용자 직접 단언 도착 전까지 verbatim 100%·부착 100% 최보수* 박제 — *Phase 0 진입 차단 위험* 존재. 단순성 견제: workflow.md는 (a) Phase 0 입력 코퍼스를 *작은 시드 코퍼스* (예: 사용자 SOP 1~3건 + ICH Q9 1건)로 한정해 *100% 달성을 측정 가능 범위로 축소*하는 단순화 안 vs (b) Phase 0에서 *100% 미달 답변은 abstain*으로 처리해 임계 보존하면서 진입 가능하게 하는 안 둘을 워크플로우 설계 단계에서 trade-off로 보존. 단정 금지.
- **단순성 보호 한계**: 임계 약화로 진입 차단 회피 시도는 *G-2 위반*이므로 거부. ★ 영역에 한해 단순성보다 신성성 우선.

### §3.5.4 부록 분량 임계 후보 (M-Map-3 정합)

- **워크플로우.md 부록 분량 임계 가설**: *본문 1.5배 이하* (G-3). 초과 시 (i) 외부 reference 파일 분리 (`docs/protocols/<name>.md` 기존 패턴 정합) (ii) 부록 자체 분해.
- **부록 메타 깊이 1단계 한정 (B-5 정합)**: 부록 안에 *부록의 부록*(Appendix D.5 self-disclose 식)이 nested 되는 깊이는 1단계만 허용 — workflow.md는 자식 시스템 산출이므로 부모 PRD보다 *더 단순*해야 함.

### §3.5.5 ★-외 기능 유혹 점검 (Phase 0 빌드 침범 방지)

- **Phase 1·2+ 기능 가드레일**: 영-1 외부 클라이언트·영-2 규제기관·FR-12 인스펙터 시연·FR-13 수신자 양식 분기·FR-14 longitudinal partnership·SC-5 게놈 7건 모두 *Phase 0 빌드 *진입* 금지* 후보. 다른 teammate가 "한꺼번에 구현"을 제안하면 *G-1 자기 부정* 신호.
- **유혹 식별 기준**: 어떤 FR/NFR이 V-5·V-6·V-7·V-8 4 키워드 *직접 verbatim*에 닿지 않고 *지원·확장·미래 가치*에 닿으면 Phase 0 OOS 후보. 예: FR-14 longitudinal은 V-9 "받는다" 단발 수령 정신과 *긴장* 박제(NFR-3 cross-ref) — Phase 0에서 후순위.
- **anchor ④ 정합 견제**: 사용자가 코드 0줄로 동작해야 하므로 Phase 0 빌드는 *설치 명령 ≤ 1회*(G-1 정합)·*디버깅 0건*(§0.5 (d))·*자연어 입력 ≤ 10회*(NFR-7) 임계 PASS *측정 가능*하게 박제.

### §3.5.6 G-9.1~G-9.4 vs 원본 후보 head-to-head 비교 매트릭스 (4차 위험 K-10 신규)

> **본 §3.5.6의 위치**: 4차 적대적 성찰 B-5 (G-9.1~G-9.4 축소 대안이 원본 후보와 head-to-head 비교 부재) 닫음 후보 박제. *결정은 후속 라운드 위임* — 본 §3.5.6은 *비교 매트릭스* 박제만.
>
> **anchor 7 정합**: 본 §3.5.6은 *비교 점수*만 박제. *최종 채택*은 박제하지 않음.

| 비교 ID | 원본 | 축소 대안 | 단순성 (G-1·4·5) | 디버깅 단순성 | 사고 격리 | NFR-3 즉답성 영향 | 권장 후보 (anchor ① 품질) |
|---|---|---|---:|---:|---:|---:|---|
| **GC-1** | sub-agent 5 분배 (단계별 위임) | G-9.1: 1 통합 agent + 5 prompt 패턴 | 축소 +2 | 축소 +2 | 원본 +2 | 축소 +1 | **축소 G-9.1** (G-4 ≤5 정합 + Phase 0 단순성) |
| **GC-2** | Hook 다층 분리 | G-9.2: PostToolUse 단일 디스패처 + 분기 | 축소 +2 | 원본 +1 (책임 분리) | 원본 +1 | 동등 | **축소 G-9.2** (`context_guard.py` 기존 정합 + G-5 ≤3) |
| **GC-3** | MCP 서버 N개 | G-9.3: Bash CLI + Hook 조합 | 축소 +2 | 축소 +1 | 원본 +1 (type-safe) | 동등 | **축소 G-9.3** (G-7 0개 가설 + anchor ② 정합) |
| **GC-4** | 다층 검증 게이트 (T4-B 5게이트) | G-9.4: 빌드 진입 자가 진단 1 스크립트 | 축소 +2 | 원본 +2 (분리 점검) | 원본 +2 | 축소 +2 | **원본 T4-B** (★ 신성성 영역 — G-2 위반 회피) |

> **권장 후보 박제 사유**: anchor ① 품질 우선 정합 + ★ 4 키워드 신성성 보존 + G-1·4·5·7 단순성 가드레일 직접 충족. 단, **GC-4만 원본 T4-B 권장** — ★ 신성성 영역은 G-2 (★ 4 키워드 임계 약화 절대 금지)로 단순성보다 우선.
>
> **forbidden 정합**: 본 §3.5.6은 "권장 후보"만 박제, *채택 단정 0건*. 후속 라운드 (§8 수렴 라운드) 결정 위임.

#### §3.5.6.1 ★ 제1 목적 연결 + LOCAL 태그
- 단순성 가드레일 직접 충족으로 Phase 0 빌드 진입 차단 압력 완화 — V-9 "받기" 본질 작동 가속.
- **로컬 실행**: GC-1·2·3·4 모든 옵션 [LOCAL-OK].
- **출처**: 4차 적대적 성찰 B-5 / K-10.

---

## §3.6 T6 — 도메인 분배 축 후보 (2차 성찰 권고-2 신규 / 다음 라운드 진입 후보)

> **본 §3.6의 위치**: 2차 성찰 §C.1 "사용자 목적 1 4영역 모두 포함" 박제 부재 해소를 위한 *6번째 회의 축 후보 박제*. 본 §3.6은 *후보·가설 박제*이며 *실제 T6 회의는 다음 라운드 진입* — 본 박제는 후속 라운드 입력.
>
> **anchor 7 정합**: T6 회의가 닫을 영역(4영역 시나리오 18건 분배)을 박제하되, *닫는 방법*은 박제하지 않음.

### §3.6.1 T6 전담 영역 후보

| 영역 | PRD 직접 매핑 | 닫을 갭 |
|---|---|---|
| 4영역 시나리오 분배 | PRD §3.1 R&D-1~5 + §3.2 Pilot-1~4 + §3.3 GMP-1~5 + §3.4 RA-1~4 = 18 시나리오 | 회의 5축이 *공통 인프라* 중심으로 분담 → 도메인별 시나리오·자원·우선순위 박제 부재 |
| Phase 0 4영역 진입 여부 | G-1 (FR-1·2·3·10·11·15) × 4영역 정합 | Phase 0이 *암묵적으로 1영역 한정*으로 후퇴할 위험 (사용자 목적 1 직접 위반) |
| 영역별 코퍼스 시드 | T1-E 첫 답변 1회 보장 + 4영역 정합 | T1-E 시드 코퍼스 후보가 4영역 정합 *명시 박제 부재* |
| 영역별 답변 type 우선순위 | V-8 3 type × 4영역 = 12 셀 | PRD §3.6 ★-우선순위 계층 정합 검증 부재 |
| 영역별 사용자 학습 곡선 (FR-14) | longitudinal 6개월 동안 4영역 빈도 분포 | 사용자 시간 분배 박제 부재 |

### §3.6.2 T6 회의 산출 후보 형식 (다음 라운드 진입 시)

- **(α) 4영역 × FR-N 매핑 매트릭스**: PRD §3 시나리오 18건이 어느 FR을 어떻게 호출하는가 후보 박제.
- **(β) Phase 0 4영역 동시 진입 vs 1영역 우선 진입 trade-off**: 사용자 목적 1 정합 PASS·FAIL 자기 점검.
- **(γ) 영역별 시드 코퍼스 후보**: 예: R&D = ICH Q5E·Q5A / Pilot = ICH Q8·Q9·Q10 / GMP = 21 CFR Part 211·EU GMP Annex / RA CMC = ICH M4Q·Module 3.2.S/P (모두 사용자 단언 시 변경).
- **(δ) Phase 1+ 진입 시 영역별 트렌드 갱신 빈도**: FR-5 트렌드 답변의 4영역 분배.

### §3.6.3 T6 진입 트리거 후보

- **트리거 후보 1**: U-2(BM8 채택)·U-1(★ 단언 슬롯 위치) 결정 후 Phase 0 빌드 진입 *직전* 시행.
- **트리거 후보 2**: 권고 1·2·3 통합 라운드(2차 성찰 §C.2 ε)에서 5차 적대적 성찰과 동시 진행.
- **트리거 후보 3**: 본 워크플로우-아이디어 *수정 라운드*에서 §3.6 본격 박제 (다음 턴 별도 지시).

### §3.6.4 ★ 제1 목적 연결

- 사용자 목적 1 "4영역 모두" 직접 박제 — *회의 5축의 공백 영역 닫음*.
- ★ 5요소(V-1~V-10)는 4영역 모두에 동등 적용 — V-1 "QA 업무 중"·V-8 "규제 해석/트렌드/방향성"이 4영역 *공통* 본질.
- **로컬 실행 적합성**: T6 영역 자체는 *문서·인덱스 박제* 영역으로 [LOCAL-OK]. 영역별 코퍼스 시드 자동 다운로드는 [LOCAL-PARTIAL] (T1-E 정합).
- **출처**: 2차 성찰 권고-2.

---

## §3.7 누락 9 항목 박제 (2차 성찰 권고-3 신규)

> **본 §3.7의 위치**: 2차 성찰 §A.3 *연결 부재 9 항목* 박제. 차단 영향 4건은 N-Patch-Priority-1~4로 *우선 보강 후보* 격상.
>
> **anchor 7 정합**: 본 §3.7은 *누락 사실·차단 영향*만 박제. *닫는 방법*은 박제하지 않음 — 후속 라운드 위임.

### §3.7.1 N-Patch-1~9 누락 9 항목

| ID | 누락 항목 | PRD § | 차단 영향 |
|---|---|---|---|
| **N-Patch-1** | 사용자 목적 1 "4영역 모두" 분배 박제 | PRD §3.1~§3.4 | 🔴 사용자 목적 1 *직접 위반* 위험 → §3.6 T6 후보 박제로 부분 해소 |
| **N-Patch-2** | PRD §3 시나리오 18건의 회의 직접 인용 | PRD §3.1·§3.2·§3.3·§3.4 | 🔴 4영역 시나리오 *추상 박제*만 — workflow.md 진입 시 시나리오별 박제 근거 부족 |
| **N-Patch-3** | FR-7 인간 검토 게이트 sign-off UX 후보 | PRD §4 FR-7 | 🟡 T4-B 5단계-(5)에 부분 흡수 — 별도 박제 부재 |
| **N-Patch-4** | FR-A1 다국어 (NFR-4 흡수) banner·verbatim 손실 0% 임계 정합 | PRD §5 NFR-4 | 🟡 한국·영어 verbatim 손실 0% 박제 부재 |
| **N-Patch-5** | NFR-6 데이터 거주성 자체 점검 | PRD §5 NFR-6 / §6 CON-4 | 🟡 T2-D 3-way가 anchor ② 검토하나 NFR-6 *자체* 점검 부재 |
| **N-Patch-6** | R-1~R-8 8 위험 후보 박제 | PRD §10 R-1~R-8 | 🟡 회의가 R-9·R-10만 다룸 — R-1 모델 deprecation·R-2~R-8 미점검 |
| **N-Patch-7** | NFR-9 가-2 위반(스캔 PDF) 안전 abstain 경로 | PRD §5 NFR-9 가-2 + B-Map-9 인접 | 🔴 T4-A verbatim-100% false-FAIL → abstain 폭발 시나리오 닫음 부재 |
| **N-Patch-8** | SC-5 W1-W8 게놈 검증 (PRD 비-KPI 강등) | PRD §7 SC-5 | 🟢 Q-7 약화 정합으로 의도적 회피 가능 — 미박제 정당 |
| **N-Patch-9** | §0.2 참모 5 행동 ↔ V-3 사용자측 측정 임계 분해 | PRD §0.2 + FR-10 AC-10.4 | 🟡 T2-A가 행동 ① 흡수하나 *행동 5종 측정 분해* 박제 부재 |

### §3.7.2 N-Patch-Priority-1~4 차단 영향 4건 우선 보강 후보

| 우선순위 ID | 누락 ID | 차단 영향 | 닫음 후보 (다음 라운드 위임) |
|---|---|---|---|
| **N-Patch-Priority-1** | N-Patch-1 (4영역 분배) | 🔴 사용자 목적 1 직접 위반 | §3.6 T6 도메인 분배 축 회의 진행 |
| **N-Patch-Priority-2** | N-Patch-7 (가-2 안전 abstain) | 🔴 abstain 폭발 시나리오 | T4-A 확장 — OCR 후 단언 슬롯 격상 / 시드 코퍼스 디지털 PDF 한정 / 안전 fallback 모드 후보 |
| **N-Patch-Priority-3** | N-Patch-3 (FR-7 sign-off UX) | 🔴 외부 release 게이트 미작동 시 ★ 가치 0 | T4-B 통합 후보 — Hook + skill + slash 3 옵션 매트릭스 |
| **N-Patch-Priority-4** | N-Patch-2 (시나리오 18건 직접 인용) | 🔴 workflow.md 진입 시 시나리오별 박제 근거 부족 | §3.6 T6 산출 (β)·(γ)와 통합 |
| **N-Patch-Priority-5** [4차 O-1] | N-Patch-5 (NFR-6 데이터 거주성 자체 점검) | 🟡→🔴 격상 (CON-4 정합 자체 점검 부재 시 anchor ② 항구 위반 가능) | NFR-6 자체 점검 hook 후보 박제 — payload 정제(P1) + 수신처 메타데이터 화이트리스트 + 자기 점검 결과 SOT 박제 (T2-D 3-way 호출 직전·직후 검증) |
| **N-Patch-Priority-6** [4차 O-2] | N-Patch-6 (PRD R-1~R-8 위험 8건) | 🟡→🔴 격상 (8 위험 본문 박제 0 — workflow.md 진입 시 위험 회피 메커니즘 박제 근거 부족) | R-1 모델 deprecation·R-2~R-8 본문 후보 박제 의무 — 본 §3.7 N-Patch-Priority-6 *후속 라운드 진입 후보* (5차 적대적 성찰과 통합 가능) |

### §3.7.3 차단 영향 외 항목 처리 (4차 갱신)

- **N-Patch-4·9**: 후속 라운드 또는 *수정 라운드*에서 보강. 차단 영향 🟡 — Phase 0 진입 가능하지만 Phase 1+에서 닫음 의무.
- **N-Patch-5·6** [4차 O-1·O-2]: 🟡 → 🔴 격상 (§3.7.2 N-Patch-Priority-5·6).
- **N-Patch-8 (SC-5 W1-W8)**: 미박제 정당 (Q-7 약화 정합). 갱신 불필요.

### §3.7.4 ★ 제1 목적 연결

- N-Patch-1·2: 사용자 목적 1 *4영역* 정합 직접 강화.
- N-Patch-7: ★ "받는다(V-9)" 자체 차단 회피 — abstain 폭발 시나리오 닫음.
- N-Patch-3: ★ 외부 release 게이트 작동 — FR-7 정합.
- **로컬 실행 적합성**: 모든 9 항목 닫음 후보 [LOCAL-OK] (외부 자동 다운로드 시 [LOCAL-PARTIAL]).
- **출처**: 2차 성찰 권고-3.

---

## §3.8 위협 영역 가드레일 (2차 성찰 권고-5 신규)

> **본 §3.8의 위치**: 2차 성찰 §C.1 3층위 ""좋아 보이는" 3 영역 식별" 결과를 가드레일로 박제. *Phase 0 빌드 침범 방어 + ★ 본질 위협 회피*.
>
> **§3.0.3 ★-Weak 정합**: T1-D·T2-C·T2-F·T4-D 4 항목 중 H-1·H-2·H-3 3 가드레일이 직접 매핑.

### §3.8.1 H-1 — T2-F·T4-D Phase 2+ 격하 가드레일

- **가드레일 박제**: T2-F Inspector-Demo Agent Team + T4-D FR-12 시간여행 격리는 *FR-12 영역* — ★ 5요소 직접 부재. **Phase 0 빌드 진입 금지**, Phase 2+로 격하 박제.
- **★ 제1 목적 위협 사실**: FR-12 audit 가치가 *매력적*이지만 ★ "받는다(V-9)" 비방해 + V-2 2 출처 한정 직접 연결 △. Phase 0 진입 시 G-1 단순성 자기 부정.
- **PRD 정합**: §11-⑧ "★ 외 답변 유형·출처 — Phase 2+ 후순위" + Q-7 SC-5 비-KPI 강등 정신 정합.
- **닫음 임계**: T2-F·T4-D 후보가 Phase 0 빌드 매트릭스에 진입하면 *G-1 자기 부정 신호* — 즉시 격하 의무.
- **로컬 실행 적합성**: [LOCAL-OK] (가드레일 자체).
- **출처**: 2차 성찰 권고-5.

### §3.8.2 H-2 — T1-D 형식 결정 workflow.md 영역 박제 가드레일

- **가드레일 박제**: T1-D Progress Narrator의 *형식*(narration 매체·빈도·시점)은 PRD §0.3 예외 (iii) "사용자 입력 채널·답변 출력 매체"의 *workflow.md 책임 영역*. **본 §3.8.2는 형식 박제 회피 의무**.
- **★ 제1 목적 위협 사실**: "사용자 안심" 좋아 보이지만 NFR-10.2 컨텍스트 차단 위험. 매체·빈도 결정 시 ★ "QA 업무 *중*" V-1 비방해 본질 직접 위반 가능.
- **PRD 정합**: NFR-10.2 *비방해 본질의 negative space*만 박제 — 모달·전체 화면 등 형식 결정 회피 + B-7 공격 정합.
- **닫음 임계**: workflow.md 진입 시 (i) narration 매체 (파일 vs Hook vs sub-agent vs TUI) (ii) 빈도 임계 (단계 전이마다 vs N분 주기) (iii) 차단 형식 금지 박제 — 본 §3.8.2가 후속 라운드 *형식 결정 가드레일*로 작동.
- **로컬 실행 적합성**: [LOCAL-OK] (모든 매체 후보).
- **출처**: 2차 성찰 권고-5.

### §3.8.3 H-3 — T2-C Longitudinal Hook background 강제 가드레일

- **가드레일 박제**: T2-C Longitudinal Hook 트리오는 *모든 hook이 background로 동작* 강제 박제. 사용자 *★ 답변 1건 수령(V-9)* 시점에 longitudinal 학습·인덱스 누적·trend digest 갱신이 *어떤 형태로도* 차단·지연·재해석을 야기하지 않음.
- **★ 제1 목적 위협 사실**: PRD §0.2 행동 5 longitudinal 정합으로 좋아 보이지만 V-9 "받는다" 단발 즉답성 본질과 *긴장*. NFR-3 직격 시 ★ 가치 0.
- **PRD 정합**: NFR-10.3 (a) "FR-14 학습·패턴·다음 무기 제시 → 사용자 답변 1건 수령 차단 금지" 직접 박제 + V-9 단발 vs FR-14 종단 *★ 즉답성 우선* 박제.
- **닫음 임계**: workflow.md 진입 시 PostToolUse·Stop·SessionStart hook 모두 (i) async/background 강제 (ii) SOT 쓰기는 Orchestrator만 (절대 기준 2 정합) (iii) hook 작동 중 ★ 답변 산출 NFR-3 임계 자기 점검 PASS 의무.
- **로컬 실행 적합성**: [LOCAL-OK].
- **출처**: 2차 성찰 권고-5.

### §3.8.4 가드레일 통합 자기 점검 의무

| 가드레일 | 발동 시점 | 위반 시 결과 |
|---|---|---|
| H-1 | T2-F·T4-D 후보가 Phase 0 빌드 매트릭스 진입 시 | G-1 자기 부정 신호 — 즉시 격하 |
| H-2 | T1-D narration 형식 결정 시 | NFR-10.2 비방해 본질 위반 가능 — workflow.md 위임 |
| H-3 | T2-C hook 작동 시 NFR-3 임계 미달 | V-9 단발 즉답성 본질 위반 — 즉시 background 강제 |

---

## §3.9 도메인 본질 + 4영역 시나리오 분배 (3차 치명 C-1·C-4 신규)

> **본 §3.9의 위치**: 3차 치명 C-1(백신/바이오 QA 도메인 본질 박제 0건) + C-4(사용자 목적 1 4영역 중 Pilot·RA CMC 박제 사실상 0건) 닫음 후보 박제. *T6 본격 회의는 별도 라운드 진입 전제* — 본 §3.9는 T6이 닫을 후보·매트릭스를 사전 박제. anchor 7 정합 (역추적 vs 본문 침범 분리) 유지.
>
> **사용자 목적 1 직접 강화**: "백신/바이오 QA AI 컨설팅 Agent — R&D QA, Pilot, GMP QA, RA CMC를 *모두* 포함" verbatim 정합.

### §3.9.1 D-1~5 닫음 후보 박제

#### **D-1 — 4영역 × FR-N 매트릭스 후보**
- **핵심**: PRD §3.1 R&D-1~5 + §3.2 Pilot-1~4 + §3.3 GMP-1~5 + §3.4 RA-1~4 = 18 시나리오를 FR-1~15에 매핑하는 매트릭스 후보. 각 시나리오가 *어떤 FR을 어떻게 호출*하는가 박제.
- **★ 제1 목적 연결**: V-1 "QA 업무 *중*" 4영역 공통 + V-8 3 type × 4영역 = 12 답변 셀 + 사용자 목적 1 verbatim "모두 포함".
- **트레이드오프**: 단일 통합 매트릭스 = G-3 부록 1.5배 임계 압박 / 4영역 분리 매트릭스 = 영역 간 cross-ref 부담.
- **로컬 실행 적합성**: **[LOCAL-OK]** (매트릭스 자체).
- **출처**: 3차 치명 성찰 C-1·C-4 / 1차 N-Patch-Priority-1·4 격상.

#### **D-2 — 영역별 시드 코퍼스 후보 (T1-E E-2 정합)**
- **핵심**: 4영역 × 권위 가이드라인 후보 박제. *최종 채택은 사용자 단언* (T1-E 정합):
  - **R&D**: ICH Q5E (제조 변경 비교성) / Q5A (바이러스 안전성) / Q6B (생물제품 규격)
  - **Pilot**: ICH Q8 (Pharmaceutical Development) / Q9 (Risk Management) / Q10 (PQS) / Q11 (API 개발)
  - **GMP**: 21 CFR Part 211·600 (FDA biologics GMP) / EU GMP Annex 1·2·15
  - **RA CMC**: ICH M4Q (CTD Module 3) / 3.2.S (drug substance) / 3.2.P (drug product)
- **★ 제1 목적 연결**: V-7 "하이퍼링크" + V-5 "정확한 인용" 권위 출처 4영역 정합.
- **트레이드오프**: 광범위 시드 = NFR-9 가-7 디스크 누적 가속 / 한정 시드 = 영역별 답변 부족 가능.
- **로컬 실행 적합성**: **[LOCAL-PARTIAL]** (자동 다운로드 시 anchor ② 메타데이터·공개 자료 한정 정합 검증 필요 — FR-11 AC-11.1 정합).
- **출처**: 3차 치명 성찰 C-1.

#### **D-3 — 답변 type 우선순위 후보 (V-8 3 type × 4영역 = 12 셀)**
- **핵심**: V-8 "규제 해석 / 업계 트렌드 / 방향성" 3 type을 4영역별로 우선순위 분배 가설. 영역별 빈도·중요도 차이 박제 후보.
  - 가설 예: **R&D = 규제 해석 우선** / **Pilot = 방향성 우선** / **GMP = 규제 해석 우선** / **RA CMC = 규제 해석 + 방향성 동급**
- **★ 제1 목적 연결**: V-8 직접.
- **트레이드오프**: 우선순위 박제 = Phase 0 빌드 단순화·답변 type 모델 부담↓ / 동급 처리 = 답변 다양성·즉답성 영향.
- **로컬 실행 적합성**: **[LOCAL-OK]**.
- **출처**: 3차 치명 성찰 C-1.

#### **D-4 — 도메인 권위 PDF 분류 위계 후보**
- **핵심**: ICH > FDA > EMA > 사용자 SOP 후보 위계 박제 (또는 분야별 별도 위계). FR-4·5 가이드라인 식별 시 우선순위 결정 근거.
- **★ 제1 목적 연결**: V-7 "하이퍼링크" 권위 출처 + V-5 "정확한 인용" — 권위 미상 시 인용 신뢰도 0.
- **트레이드오프**: 단일 위계 = 단순 / 분야별 위계 = 정확하나 복잡. 위계 자체가 사용자 단언 영역 가능 (★ 4 키워드 임계와 동급?).
- **로컬 실행 적합성**: **[LOCAL-OK]**.
- **출처**: 3차 치명 성찰 C-1.

#### **D-5 — 4영역 답변 차이 본질 분해 후보 (GMP vs CMC vs RA 의미 분기)**
- **핵심**: T2-A Q-Comprehension sub-agent 내 *영역 분류 sub-step* 추가 후보. 동일 질문이 GMP 맥락 vs CMC 맥락에서 답변 차이를 *해석 박스*에 박제.
- **★ 제1 목적 연결**: V-3 "충분히 이해" — 영역 의미 구분 부재 시 V-3 본질 미작동.
- **트레이드오프**: T2-A 단일 sub-agent 내 분기 vs 영역별 sub-agent 4종 분리. 후자 = G-4 ≤5 임계 위반 가능.
- **로컬 실행 적합성**: **[LOCAL-OK]**.
- **출처**: 3차 치명 성찰 C-1·C-4.

### §3.9.2 차단 해소 진행 사실 박제 (R-8 정직화 정합)

- **본 §3.9는 후보·매트릭스 박제 단계** — *T6 본격 회의*가 D-1~5에 대해 사용자 단언·시스템 능동 추정·trade-off 결정을 *별도 라운드*에서 수행해야 차단 해소 완료.
- **2-단계 진행 명시**: §3.7 N-Patch-Priority-1·4 차단 해소는 **(1) 본 §3.9 후보 박제 → (2) T6 라운드 닫음**의 2-단계. 본 박제본만으로는 차단 *인식 + 후보 매트릭스 사전 박제*까지 (실질 닫음 ❌).

### §3.9.3 ★ 제1 목적 연결 + LOCAL 태그
- 사용자 목적 1 4영역 verbatim 직접 박제 — Pilot·RA CMC 시나리오 본 박제본 진입.
- V-3·V-7·V-8 직접 강화 (도메인 의미·권위·답변 type).
- **로컬 실행**: D-1·3·5 [LOCAL-OK] / D-2·4 [LOCAL-PARTIAL] (자동 다운로드·위계 단언 시).
- **출처**: 3차 치명 성찰 C-1·C-4.

---

## §3.10 V-7 deep-link 메커니즘 (3차 치명 C-2 신규)

> **본 §3.10의 위치**: 3차 치명 C-2(V-7 "하이퍼링크 포함" deep-link 본질 메커니즘 박제 0건) 닫음 후보 박제. ★ 5요소 신성성 영역 중 V-7만 메커니즘 공백 — 본 §3.10이 후보 박제로 메우되 *기술 결정 자체는 workflow.md 영역 위임* (anchor 7 정합).

### §3.10.1 L-1~4 닫음 후보 박제

#### **L-1 — PDF deep-link 기술 스택 trade-off 매트릭스**

| 옵션 | 매체 | 페이지 정밀도 | 단절 위험 | LOCAL |
|---|---|---|---|---|
| **L-1-α** Skim deep-link `skim://` | macOS Skim | 페이지 + 강조 영역 | Skim 미설치 시 사망 | [LOCAL-OK macOS only] |
| **L-1-β** Preview Quick Look | macOS Preview | 페이지 단위 | macOS 한정 — 다른 OS BLOCKED | [LOCAL-OK macOS only] |
| **L-1-γ** PDF.js + 로컬 server | 브라우저 | 페이지 + 좌표 + 텍스트 fragment | 로컬 server 의존 | [LOCAL-PARTIAL] (server 프로세스 추가) |
| **L-1-δ** PDF page anchor URL fragment (`file://...pdf#page=N`) | 시스템 기본 PDF reader | 페이지 단위 | reader별 호환성 변동 | [LOCAL-OK] |
| **L-1-ε** 동결본 PNG 직접 link (FR-3 AC-3.4.1 (ii) 정합) | 페이지캡처 PNG | 페이지 = PNG 1매 | 동결본 보존 시 영구 생존 | [LOCAL-OK] |

#### **L-2 — 단절 감지 메커니즘 후보**
- **L-2-α**: 정기 hash check (T3-A storage 정기 점검 통합) — 단절 시 자동 동결본 fallback (FR-3 AC-3.4.1 (i)).
- **L-2-β**: 답변 산출 *직전* link health verify — 즉답성 부담↑.
- **L-2-γ**: 사용자 클릭 fallback (사후 감지) — 사용자 부담↑·★ V-9 받기 본질 위반 가능.

#### **L-3 — 동결본 fallback 정합 (FR-3 AC-3.4.1 (i)+(ii))**
- 동결본 (i) = PDF 사본 (T0 절대불변 / T3-A SLTP 정합).
- 페이지캡처 (ii) = PNG 200dpi (T3-A T2 강등 후보 / L-1-ε 정합).
- 단절 시 자동 (i) → (ii) 순차 fallback. ★ V-7 "하이퍼링크" 본질이 *도달 보존*이므로 link 단절도 *도달 가능*하면 V-7 PASS.

#### **L-4 — PDF deprecation·재배치 시 deep-link migration**
- FR-11 가이드라인 갱신 시 *기존 deep-link 자동 갱신* 의무 (R-10 (d) 정합).
- 옵션: 자동 path migration / 사용자 알림 후 수동 / 동결본 영구 고정.

### §3.10.2 ★ 제1 목적 연결 + LOCAL 태그
- V-7 "하이퍼링크 포함" *작동 메커니즘* 직접 박제 — ★ 5요소 신성성 공백 해소.
- V-6 "원문 페이지 캡쳐"와 cross-ref (L-1-ε·L-3 (ii)).
- FR-3 AC-3.4.1 (i)+(ii) 도달 보존 직접 매핑.
- **로컬 실행**: L-1-α·β·δ·ε [LOCAL-OK macOS] / L-1-γ [LOCAL-PARTIAL] (server 부담).
- **출처**: 3차 치명 성찰 C-2.

### §3.10.3 환경 변동 가설 박제 (4차 위험 K-11 신규)

> **본 §3.10.3의 위치**: 4차 적대적 성찰 C-2 (L-1-α Skim macOS only — 1·5·7년 후 OS·머신 변경 시 deep-link 멸종 가설 0) 닫음 후보 박제. V-1 longitudinal 6개월~7년 본질 정합 — 환경 변동에 대한 *deep-link 생존 보장 메커니즘* 박제.

#### §3.10.3.1 환경 변동 시나리오별 deep-link 생존 가설

| 환경 변동 시나리오 | 영향 받는 옵션 | 생존 후보 | LOCAL |
|---|---|---|---|
| **EV-1** macOS 업그레이드 (Skim 호환성 변동) | L-1-α | L-1-δ (anchor URL) + L-1-ε (동결본 PNG) 자동 fallback | [LOCAL-OK] |
| **EV-2** OS 변경 (macOS → Linux/Windows) | L-1-α·β | L-1-γ (PDF.js + 로컬 server) + L-1-ε (동결본 PNG) | [LOCAL-PARTIAL] |
| **EV-3** 머신 변경 (M3→M5+ 칩 / 새 ARM) | 모든 L-1 옵션 | NAS·외장 HDD 마이그레이션(T3-D ESF 정합) + 동결본 (T3-A T0 절대불변) 영구 | [LOCAL-OK] |
| **EV-4** PDF reader 표준 변경 (PDF.js·시스템 reader) | L-1-γ·δ | 동결본 PNG (L-1-ε) — 표준 비의존 | [LOCAL-OK] |
| **EV-5** 외장 매체 deprecation (NAS·외장 HDD 단종) | T3-D ESF 의존 | 사용자 단언 매체 변경 (anchor ④ 정합 / 자연어 1회) | [LOCAL-OK] |

#### §3.10.3.2 V-7 항구 작동 보장 후보 박제

> **★ 5요소 V-7 본질**: "도달 보존" — 매체·기술 변경에도 *도달 가능*하면 V-7 PASS.

- **항구 작동 후보-α**: 동결본 PNG (L-1-ε) **T0 절대불변 영구 보존** + 모든 deep-link이 동결본 fallback 의무 박제. 환경 변동 무관.
- **항구 작동 후보-β**: deep-link 매체 *연 1회 health check* 의무 박제 — 단절 발견 시 자동 fallback 강등 (T3-A T2 → T1 격상).
- **항구 작동 후보-γ**: 환경 변동 발견 시 사용자 비기술 안내 ("Skim이 더 이상 호환되지 않습니다 — 시스템 reader로 자동 전환합니다.") + 자연어 1회 부정 시 변경.

#### §3.10.3.3 ★ 제1 목적 연결 + LOCAL 태그
- V-1 longitudinal 6개월~7년 *환경 변동 항구* 정합 + V-7 도달 보존.
- **로컬 실행**: 모든 환경 변동 후보 [LOCAL-OK] (외장 매체 변경 시 [LOCAL-PARTIAL]).
- **출처**: 4차 적대적 성찰 C-2 / K-11.

---

## §3.11 NFR-2 합의 판정자 격리 (3차 치명 C-3 신규)

> **본 §3.11의 위치**: 3차 치명 C-3(T2-D 3-way Agreement의 합의 판정자 자체가 trilemma 면-① 자기 평가 위반) 닫음 후보 박제. T2-D O1·O2·O3 어느 옵션 채택해도 *판정자 격리 메커니즘 부재* 시 NFR-2 80% 임계 자기 신뢰 회로화. SC-6.3 trilemma 면-① 직접 위협 해소.

### §3.11.1 J-1~4 닫음 후보 박제

#### **J-1 — 결정적 산식 비교 (판정자 = 코드)**
- **핵심**: 합의 판정을 *Claude in-session*이 아닌 *결정적 산식*이 수행. 인용 verbatim 일치(Levenshtein·NFC ≥0.97) + 권고 enum 매칭 + 신뢰도 점수 합산. 자기 평가 회로 차단.
- **★ 제1 목적 연결**: NFR-2 80% 작동 = trilemma 면-② 정량 측정 (자기평가 면-① 회피).
- **트레이드오프**: 결정적 산식 = 미묘한 의미 차이 포착 어려움 / 모델 간 동의어·표현 변형은 enum 일치 못할 수 있음.
- **로컬 실행 적합성**: **[LOCAL-OK]** (Python 산식).
- **출처**: 3차 치명 성찰 C-3.

#### **J-2 — 별도 sub-agent (reviewer.md DNA 차용)**
- **핵심**: 합의 판정을 *@reviewer-agreement* 신규 sub-agent 1종이 수행. T2-D O3 swarm의 Team Lead와 분리. AGENTS.md P2(전문성 기반 위임) 정합.
- **★ 제1 목적 연결**: NFR-2 + V-5/V-6/V-7 신성성.
- **트레이드오프**: sub-agent 추가 = G-4 ≤5 임계 압박 (기존 3 + T2-A·T2-F·T1-D + J-2 = 7 가능).
- **로컬 실행 적합성**: **[LOCAL-OK]**.
- **재귀 종료 박제 (4차 K-2 신규)**: J-2 sub-agent가 또다시 reviewer를 호출하는 *재귀 폭증* 회피 의무 — 가설 후보:
  - **J-2-d-α** *재귀 깊이 ≤1* 임계 박제 (1회 self-review 후 종료 — Sisyphus Persistence 정합).
  - **J-2-d-β** *재귀 0* — sub-agent 내부에서 다른 sub-agent 호출 *완전 금지*. 결정적 판정만.
  - **J-2-d-γ** *bounded retry escalation* (ULW I-3 정합) — 깊이 N도달 시 인간 게이트(J-4) 자동 격상.
- **출처**: 3차 치명 성찰 C-3 + 4차 적대적 성찰 A-2 / K-2.

#### **J-3 — validate_verification.py 패턴 (V1a-V1c hook)**
- **핵심**: AgenticWorkflow 본 프로젝트의 `validate_verification.py` 패턴 차용. PostToolUse hook이 답변 산출 직후 *검증 로그* 결정적 박제. Hook 자체가 sub-agent 외부 — 자기 평가 회로 차단.
- **★ 제1 목적 연결**: V-5 "정확한 인용" 신성성 + ALCOA+ Accurate.
- **트레이드오프**: hook 부담 = G-5 ≤3 임계 압박 (기존 3 + 신규 1 = 4 가능).
- **로컬 실행 적합성**: **[LOCAL-OK]** (Python hook).
- **출처**: 3차 치명 성찰 C-3.

#### **J-4 — 인간 게이트 강제 (≥2-of-3 미달 시 사용자 sign-off)**
- **핵심**: 합의 게이트 미달 시 자동으로 인간 sign-off 모드 격상. T4-B 5단계-(5) 인간 검토 게이트 + N-Patch-Priority-3 (FR-7 sign-off UX) 실질 보강 효과.
- **★ 제1 목적 연결**: NFR-2 본질 보존 (자동 통과 회피) + FR-7 외부 release 게이트.
- **트레이드오프**: 사용자 부담↑ — NFR-7 ≤10회 임계 압박. sign-off 빈도 임계 단언 필요.
- **로컬 실행 적합성**: **[LOCAL-OK]**.
- **출처**: 3차 치명 성찰 C-3 + N-Patch-Priority-3 부분 흡수.

### §3.11.2 통합 옵션 trade-off

- **단일 J-1**: 단순·결정적, 의미 차이 포착 한계.
- **J-1 + J-2 통합**: 결정적 산식 + sub-agent 보완 — 부담 중간.
- **J-1 + J-3 + J-4 통합**: hook + 산식 + 인간 게이트 — 가장 무거우나 trilemma 무결성 ✓.

### §3.11.3 ★ 제1 목적 연결 + LOCAL 태그
- NFR-2 80% 임계 *본질 작동* 보장 — Claude 자기 평가 회로 차단.
- V-5/V-6/V-7 신성성 + SC-6.3 trilemma 면-① 회피.
- **로컬 실행**: J-1·2·3·4 모두 [LOCAL-OK].
- **출처**: 3차 치명 성찰 C-3.

---

## §3.12 ★ 신성성 작동 결정 영역 (3차 위험 R-1·R-3·R-7 신규)

> **본 §3.12의 위치**: 3차 위험 R-1(단언 부재 시 동작 박제 0) + R-3(다국어 vs verbatim 100% 충돌 박제 부재) + R-7(다중 위치 단언 ALCOA+ Original 충돌) 닫음 후보 박제. ★ 신성성 작동 보장의 결정 영역.

### §3.12.1 S-1 — 단언 부재 시 동작 (R-1 닫음 후보)

| 옵션 | 동작 | ★ 영향 | LOCAL |
|---|---|---|---|
| **S-1-α** 시스템 정지 + 사용자 단언 강제 | 단언 도착 전 빌드/답변 산출 차단 | V-9 "받기" 차단 / 신성성 보존 | [LOCAL-OK] |
| **S-1-β** 임시 임계 보수치(verbatim 100%·부착 100%) + abstain 기본 | 미달 답변은 abstain, 단언 도착 시 임계 갱신 | V-9 부분 보존 / abstain 폭발 가능 | [LOCAL-OK] |
| **S-1-γ** 능동 추정 박제 + 사용자 부정 트리거 (§1.3.2 정합) | 시스템이 *최보수=1.0* 추정값 박제, 사용자 부정 시 변경 | T1-B 영수증 패턴 정합 / §1.3.1 적용 제외 위반 가능 | [LOCAL-OK] |

### §3.12.2 S-2 — 다국어 vs verbatim 100% 충돌 (R-3 닫음 후보)

> **본질 충돌**: V-5 "정확한 인용" verbatim 100% (T4-A) vs V-3 "충분히 이해" 한국어 가독성 (NFR-9 가-5 사용자 영어 가독 가정). 한국어 답변에서 영어 원문 인용 시 처리 결정 부재.

| 옵션 | 인용 형식 | ★ 영향 | LOCAL |
|---|---|---|---|
| **S-2-α** 영어 원문 verbatim + 한국어 번역 banner 별도 | 영어 인용 verbatim 100% / 별도 한국어 해석 박스 | V-5 신성성 보존 / V-3 가독성 PASS | [LOCAL-OK] |
| **S-2-β** 한국어 번역 + verbatim 손실 측정 (FR-A1 NFR-4) | @translator sub-agent 활용 / 손실 측정 가시화 | V-5 약화 가시화 / V-3 직접 | [LOCAL-OK] |
| **S-2-γ** 사용자 단언 (한국어 응답 vs 영어 응답) | 답변 언어 자체가 사용자 단언 영역 | 본질 충돌 *사용자에게 위임* | [LOCAL-OK] |

### §3.12.3 S-3 — 다중 위치 단언 ALCOA+ Original 정합 (R-7 닫음 후보)

> **R-7 사실**: §4 "다중 위치 (영수증 + 게이트 + 첫 질문)" 옵션 채택 시 동일 단언이 3 시점 박제 → ALCOA+ Original "이전 record 무효화 사유" 의무 미충족 가능.

| 옵션 | 다중 위치 처리 | ALCOA+ 정합 | LOCAL |
|---|---|---|---|
| **S-3-α** 단일 위치 한정 (다중 위치 후보 §4에서 비채택 후보) | 영수증·게이트·첫 질문 중 1 위치만 채택 후보 | Original 단일 record 보존 / 신성성 ✓ | [LOCAL-OK] |
| **S-3-β** 다중 위치 + 첫 위치만 Original 박제 + 나머지 cross-ref pointer | 첫 위치 = ALCOA+ Original / 나머지 = "이전 record 참조" pointer | Original 보존 / cross-join 부담 | [LOCAL-OK] |
| **S-3-γ** 다중 위치 + 각 위치 별 record + 통합 view materialize | 3 record 모두 Original / 통합 view에서 cross-join | record 폭증 / 신성성 시각 분리 ✓ | [LOCAL-OK] |

### §3.12.4 ★ 제1 목적 연결 + LOCAL 태그
- V-5/V-6/V-7/V-8 ★ 4 키워드 신성성 *작동 메커니즘* 결정.
- §1.3.1 적용 제외 영역 작동 결정 박제.
- **로컬 실행**: S-1·2·3 모든 옵션 [LOCAL-OK].
- **출처**: 3차 위험 성찰 R-1·R-3·R-7.

---

## §3.13 NFR-7 자연어 산술 + CLI 가용성 (3차 위험 R-4·R-5 신규)

> **본 §3.13의 위치**: 3차 위험 R-4(자연어 ≤10회 산술 검증 부재) + R-5(T2-D 구독 CLI 가용성 사전 검증 부재) 닫음 후보 박제. anchor ④ 코드 무능 정합 자기 점검 강제.

### §3.13.1 A-1 — 자연어 횟수 산술 점검 (R-4)

#### 산술 분해 후보 박제

| 영역 | 추정 횟수 | 출처 |
|---|---|---|
| 빌드 진입 (BM8) | 1-5회 | §3.1.2 BM8-α/β/γ/δ/ε 옵션별 |
| U-1~U-5 단언 | 5회 | §5.4 |
| 임계값 단언 (디스크 watermark / 즉답성 / 부록 / ★ 4 키워드) | 4-5회 | §3.3 T3-B / §3.3.3 / §3.5.4 / §1.3.1 적용 제외 |
| 운영 중 수정·trade-off | 미상 | T1-D narration / T1-C health check / R-9 outage |
| **합산** | **11-15+회** | NFR-7 ≤10회 임계 위반 가능 |

#### 합산 초과 시 trade-off 후보

- **A-1-α**: 임계 단언 일부를 능동 추정으로 격하 (단, ★ 4 키워드 임계는 적용 제외 영역 절대 보존).
- **A-1-β**: 단언 영역을 *세션 단위 1회*로 압축 (R-9 (g) 폴백·outage 포함).
- **A-1-γ**: NFR-7 임계 자체 변경 단언 (사용자 권한 — anchor ④ 정합 약화 위험).

### §3.13.2 A-2 — CLI 가용성 사전 검증 (R-5)

> **현 T1-C 7가정 한계**: Claude Max 구독 1건만 검증, codex/gemini CLI 사전 검증 부재. 처음부터 부재 시 NFR-2 80% 임계 *항구* 작동 불가.

#### T1-C 확장 후보 박제

- **A-2-α** T1-C 7가정 → **9가정 확장**: 가-8 codex CLI 설치·로그인 / 가-9 gemini CLI 설치·로그인 추가.
- **A-2-β** Phase 1+ 진입 시 *별도 health check 단계* 추가 (T1-C 분리).
- **A-2-γ** 부재 시 동작 분기:
  - **γ-1**: NFR-2 임계 영구 약화 박제 (Claude-only 1-model 항구 모드).
  - **γ-2**: 사용자 단언 (CLI 설치 강제 — anchor ④ 위반 가능 *vs* 임계 약화 수용).
  - **γ-3**: Phase 0 = Claude-only / Phase 1+ 진입 차단 (CLI 도착 전).

### §3.13.3 A-3 — 통합 자기 점검 의무

- **빌드 진입 시 1회 점검**: A-1 산술 + A-2 CLI 가용성 통합. 위반 시 사용자 비기술 trade-off 제시.
- **운영 중 주기 점검**: 자연어 입력 누적 횟수 7일 이동평균 측정 — NFR-7 임계 미달 시 알림.

### §3.13.4 ★ 제1 목적 연결 + LOCAL 태그
- anchor ④ 코드 무능 정합 자기 점검 강제 — V-9 "받기"가 *코드 부담 없이* 작동.
- NFR-2 80% 임계 *항구* 작동 보장.
- **로컬 실행**: A-1·2·3 모두 [LOCAL-OK].
- **출처**: 3차 위험 성찰 R-4·R-5.

### §3.13.5 4차 추천 후보 박제 (4차 누락 O-3·O-4 + 위험 K-7 신규)

> **본 §3.13.5의 위치**: 4차 적대적 성찰 누락 감사 O-3 (anchor 4 11-15회 — A-1 추천 채택 0) + O-4 (anchor 5 항구 작동 — A-2-γ 추천 채택 0) + K-7 (BM8-γ 종료 산식 + 9가정 시간 budget) 닫음 후보 박제. 본 §3.13.5는 *추천 후보 박제* — 채택 단정 0건, 후속 라운드 위임.

#### §3.13.5.1 A-1 추천 후보 박제 (O-3 정합)

> **anchor ④ 정합 강제 — NFR-7 ≤10회 항구 작동 보장 후보**.

| 추천 ID | 추천 후보 | 사유 (anchor ① 품질 정합) |
|---|---|---|
| **A-1-rec-α** | A-1-β (단언 영역을 *세션 단위 1회*로 압축) | NFR-7 ≤10회 *최강 정합* + ★ 4 키워드 임계 절대 보존(G-2) |
| **A-1-rec-β** [대체] | A-1-α + 임계 단언 *능동 추정 격하* (★ 4 키워드 외) | 사용자 단언 영역 *축소*가 anchor ④ 정합 본질 |
| **회피 단정** | A-1-γ (NFR-7 임계 자체 변경) | anchor ④ 정합 *약화* — 회피 |

> **forbidden 정합**: 본 추천도 *후보 박제*만, *최종 채택은 후속 라운드 (§8 수렴 라운드)*. 단, anchor ① 품질 우선 정합으로 A-1-rec-α 우선 권장.

#### §3.13.5.2 A-2 추천 후보 박제 (O-4 정합)

> **anchor ⑤ 구독 CLI only 정합 — NFR-2 80% 임계 항구 작동 보장 후보**.

| 추천 ID | 추천 후보 | 사유 (anchor ① 품질 정합) |
|---|---|---|
| **A-2-rec-α** | A-2-γ-3 (Phase 0 = Claude-only / Phase 1+ 진입 차단) | Phase 0 빌드 차단 회피 + Phase 1+ 진입 시 CLI 도착 강제 — anchor ⑤ 정합 *최강* |
| **A-2-rec-β** [대체] | A-2-γ-1 (NFR-2 임계 영구 약화 박제 — Claude-only 1-model 항구 모드) | T4-E "single-model unverified" 마킹 정합 / 사용자 부담 0 / NFR-2 80% *임시* 약화 |
| **회피 단정** | A-2-γ-2 (CLI 설치 강제) | anchor ④ 위반 가능 — 회피 |

#### §3.13.5.3 A-2-δ — 9가정 점검 시간 budget 후보 (K-7 정합)

> **K-7 사실**: T1-C 9가정 확장(7→9) 시 health check 자체 시간 증가 — NFR-3 5분/2분 첫 응답 임계 압박.

| 옵션 | 시간 budget 후보 | NFR-3 영향 | LOCAL |
|---|---|---|---|
| **A-2-δ-α** | 가-1~7 동시 점검(병렬) + 가-8·9 직렬 + ≤30초 타임아웃 | NFR-3 Phase 0 5분 임계 5% 소비 | [LOCAL-OK] |
| **A-2-δ-β** | 가-1~9 모두 직렬 + ≤60초 타임아웃 | NFR-3 Phase 1 2분 임계 50% 소비 — 임계 압박 | [LOCAL-OK] |
| **A-2-δ-γ** | 가-8·9는 *지연 점검* (Phase 1+ 진입 직전 1회만) | Phase 0 빌드 진입 시 가-8·9 0 — Phase 1+ 차단 가능 | [LOCAL-OK] |
| **A-2-δ-rec** | **A-2-δ-α 권장** (병렬 + 30초 타임아웃) | anchor ① 품질 정합 + NFR-3 임계 정합 | [LOCAL-OK] |

#### §3.13.5.4 BM8-γ 종료 산식 후보 (K-7 BM8-γ 부분)

> **K-7 사실**: BM8-γ "시스템 자체 판정" — 무한 "거의 준비" 상태 회피 종료 산식 박제 0.

| 옵션 | 종료 산식 후보 | LOCAL |
|---|---|---|
| **BM8-γ-1** | 자연어 대화 ≤5회 + 시스템 자기 confidence ≥ N% 임계 PASS 시 자동 진입 (사용자 부정 시 변경) | [LOCAL-OK] |
| **BM8-γ-2** | 자연어 5회 도달 시 *영수증 자동 생성* + 사용자 1회 확인 강제 (BM8-α/γ 혼합) | [LOCAL-OK] |
| **BM8-γ-3** | 자연어 N회 도달 시 *시스템이 trade-off 제시* + 사용자 1회 결정 (BM8-δ TUI 회피) | [LOCAL-OK] |

> **권장 후보**: BM8-γ-2 (NFR-7 ≤10회 정합 + anchor ④ 자연어 진입 본질 보존).

#### §3.13.5.5 ★ 제1 목적 연결 + LOCAL 태그
- anchor ④·⑤ *항구 작동 보장* 후보 박제 — V-9 "받기" 본질 작동 가속.
- **로컬 실행**: 모든 추천 후보 [LOCAL-OK].
- **출처**: 4차 적대적 성찰 누락 O-3·O-4 + 위험 K-7.

---

## §3.14 메커니즘 보강 (3차 위험 R-2·R-6·R-8·R-9·R-10·R-11 신규)

> **본 §3.14의 위치**: 3차 위험 6건의 메커니즘 보강 후보 박제. 단일 §로 통합하여 부록 분량 압박 회피(G-3 정합).

### §3.14.1 M-Patch-1 — T2-A V-3 사용자측 측정 메커니즘 (R-2)

> **R-2 사실**: T2-A는 *해석 박스 산출*만, 사용자가 V-3 "충분히 이해"를 *어떻게 측정하는가* 부재.

- **M-Patch-1-α**: AC-10.4 정합 — 사용자 *부족·재해석 응답 빈도* 자체가 측정 단위. 5회/주 초과 시 V-3 미작동 신호.
- **M-Patch-1-β**: 해석 박스에 *사용자 확인 1회* (자연어 "맞다/아니다") 측정 의무 추가. NFR-7 ≤10회 산술 영향(§3.13 A-1 재계산).
- **M-Patch-1-γ**: 사용자 측정 *생략* — V-3 측정은 시스템 자기 점검 (interpretation confidence ≥ N% 임계).

### §3.14.2 M-Patch-2 — T1-E 코퍼스 v2 변경 메커니즘 (R-6)

- **M-Patch-2-α**: 자연어 1회 ("ICH Q5E 대신 Q5A로 바꿔줘") + 시스템 자동 archive·재적재. NFR-7 1회 소비.
- **M-Patch-2-β**: 슬래시 `/corpus-swap` + 옵션 trade-off 제시 — 결정성↑ / NFR-7 부담.
- **M-Patch-2-γ**: 영수증(T1-B) 내 *코퍼스 빨간 칸*에 변경 슬롯 박제 — 빌드 진입 직전 1회 결정.
- **공통 archive 정책**: 기존 코퍼스 *deprecated* tag 후 T2 강등 (T3-A SLTP 정합) — T0 절대불변 ❌ (코퍼스는 audit 아님).

### §3.14.3 M-Patch-3 — N-Patch-Priority-2 가-2 abstain 실질 보강 (R-8)

> **R-8 사실**: T4-A 본 박제본 변경 0건이므로 N-Patch-Priority-2 *실질 보강 0*. 본 M-Patch-3에서 후보 격상.

- **M-Patch-3-α** OCR 후 단언 슬롯 격상: 스캔 PDF 발견 시 시스템이 *OCR 신뢰도 점수* 자동 박제 → 사용자 단언 (★ 4 키워드 임계와 동급 영역으로 격상).
- **M-Patch-3-β** 시드 코퍼스 디지털 PDF 한정: T1-E E-2·D-2 자동 적재 시 OCR 필요 PDF 자동 거부.
- **M-Patch-3-γ** 안전 fallback 모드: false-FAIL 폭발 시 abstain 통합 → 사용자 비기술 안내 ("이 PDF는 OCR이 필요합니다 — 디지털 PDF로 교체하거나 OCR 신뢰도 임계를 단언하시겠습니까?").

### §3.14.4 M-Patch-4 — §3.5.5 vs §3.0.2·§3.0.3 모순 해소 (R-9)

> **R-9 사실**: §3.5.5 "FR-13·FR-14 Phase 0 OOS 단호" vs §3.0.2 T2-B Phase 0/1 검토 / §3.0.3 T2-C Phase 0 진입 검토 가드레일.

- **M-Patch-4-α**: §3.5.5 단호 우선 — §3.0.2·§3.0.3 갱신 의무 (T2-B·T2-C Phase 0 OOS 박제로 강등).
- **M-Patch-4-β**: §3.0.2·§3.0.3 우선 — §3.5.5 약화 갱신 ("Phase 0 빌드 *주력* 외 후보로 강등 가능").
- **M-Patch-4-γ**: 가설 분리 — §3.5.5 = *G-1 단순성 가설*, §3.0.2·§3.0.3 = *★ 매핑 강도 분류 가설*. 가설 충돌 시 사용자 단언으로 결정.

### §3.14.5 M-Patch-5 — V-10 anchor 6 자기 점검 (R-10)

> **R-10 사실**: T2-F·T4-D 외부 인스펙터 접근 시 V-10 "1인 한정" 위반 가능. "Phase 2+ 격하"로만 처리, anchor 6 자기 점검 0.

- **M-Patch-5-α** 인스펙터 모드 = *읽기 전용 view 격리 + access log* — 시스템 정체 자체는 1인 유지, 외부 access는 *temporary read-only*.
- **M-Patch-5-β** 인스펙터 시연 시 *별도 빌드*(Phase 2+) — 본 시스템과 분리 운영 (anchor 6 정합 강화 / 자원 2배).
- **M-Patch-5-γ** Phase 0 빌드는 인스펙터 모드 *완전 부재* — Phase 2+ 진입 시 신규 가설로 재검토.

### §3.14.6 M-Patch-6 — §5.5 Order-1 결정 주체 후보 (R-11) + 기본값 박제 (4차 K-5)

> **R-11 사실**: Order-1 "U-2 BM8 채택" 시작점, 결정 주체 박제 0.
>
> **4차 K-5 사실**: M-Patch-6 자체가 α/β/γ 미결정 → *미결정의 결정 주체조차 미결정*(재귀). 본 §3.14.6에 *기본값 단언 후보* 박제로 재귀 종료.

- **M-Patch-6-α** 사용자 직접 단언 (영수증 빨간 칸 / 슬래시 / 자연어) — anchor ④ 정합 / NFR-7 영향.
- **M-Patch-6-β** 시스템 능동 추정 박제 (§1.3.2 정합) + 사용자 부정 트리거 — anchor ④ 강화 / 추정 부정 시 재계산.
- **M-Patch-6-γ** 회의 5축 통합 추천 (T1·T2·T3·T4·T5 합산 점수) → 사용자 1회 확인 — 결정 부담 최소.

#### §3.14.6.1 4차 K-5 기본값 단언 후보 박제 (재귀 종료)

> **재귀 종료 본질**: M-Patch-6 결정 주체 자체에 *기본값* 박제 — *기본값 부정 시 사용자 단언으로 변경* 형식. anchor ④ 정합으로 *시스템 능동 추정 박제 우선* 가설(권장).

| 기본값 후보 ID | 기본값 가설 | 사유 (anchor ① 품질 정합) | LOCAL |
|---|---|---|---|
| **M-Patch-6-default-α** [권장] | **M-Patch-6-β** (시스템 능동 추정 박제 + 사용자 부정 트리거) | anchor ④ "사용자 코드 무능" 정합 *최강* + §1.3.2 능동 추정 박제 모드 정합 + NFR-7 부담 최소 | [LOCAL-OK] |
| **M-Patch-6-default-β** | **M-Patch-6-γ** (회의 5축 합산 추천 + 사용자 1회 확인) | 결정 부담 최소 + 사용자 *단언* 보존 | [LOCAL-OK] |
| **M-Patch-6-default-γ** | **M-Patch-6-α** (사용자 직접 단언) | NFR-7 부담↑ — 회피 후보 | [LOCAL-OK] |

> **권장 기본값**: **M-Patch-6-default-α** (= M-Patch-6-β 채택). *권장은 사용자 부정 시 변경 가능* (forbidden 정합 — 단정 0건).
>
> **재귀 종료 정합 박제**: 본 §3.14.6.1 권장 기본값으로 *Order-1 결정 주체* 재귀 종료 — 후속 라운드(§8 수렴 라운드) 진입 가능.

- **출처**: 3차 위험 R-11 + 4차 적대적 성찰 C-7 / K-5.

### §3.14.7 ★ 제1 목적 연결 + LOCAL 태그
- 각 M-Patch는 V-N·FR-N 직접 매핑 (M-Patch-1 V-3 / M-Patch-2 V-1 longitudinal / M-Patch-3 V-5 / M-Patch-4 G-1 가설 / M-Patch-5 V-10 / M-Patch-6 NFR-7).
- **로컬 실행**: 모든 M-Patch [LOCAL-OK].
- **출처**: 3차 위험 성찰 R-2·R-6·R-8·R-9·R-10·R-11.

---

## §3.15 운영 실패 복구 + SOT 잠금 + sub-agent 재귀 (4차 치명 K-1·K-2·K-6 신규)

> **본 §3.15의 위치**: 4차 적대적 성찰 Agent A (운영 실패 전문가) 방어 불가 5건 닫음 후보 박제. *복구 분기 메커니즘 박제 부재*가 본질 — 본 §3.15는 *분기 매트릭스 + 잠금 의미론 + 재귀 종료 박제*. anchor 7 정합 (역추적 vs 본문 침범 분리) 유지 — 본 §3.15는 *닫힘 경로 후보*만 박제, *닫는 방법*은 후속 라운드(workflow.md)로 위임.
>
> **anchor 2 정합 강화**: SOT 단일 쓰기(절대 기준 2)의 *충돌 시 직렬화 메커니즘* 박제 부재 해소.

### §3.15.1 Q-1 — SOT 동시 쓰기 직렬화 메커니즘 후보 (K-1 닫음)

> **K-1 사실**: T2-C·T2-E·T1-B 3 hook의 SOT 동시 쓰기 — 잠금 의미론 박제 0. 절대 기준 2 "Orchestrator만"은 원칙, *충돌 시 직렬화 메커니즘* 박제 X.

| 옵션 | 잠금 메커니즘 | 트레이드오프 | LOCAL |
|---|---|---|---|
| **Q-1-α** Orchestrator 단일 쓰기 잠금 박제 신규 §·SOT 쓰기는 *Orchestrator의 single-thread queue*만 | 모든 hook이 Orchestrator에 *write request*만 전달 / Orchestrator가 직렬 처리 | 절대 기준 2 *최강 정합* / Orchestrator 부담↑ — Phase 0 단순성 G-1 압박 | [LOCAL-OK] |
| **Q-1-β** *PostToolUse·Stop·SessionStart hook 통합 dispatcher* (G-9.2 정합) — 단일 dispatcher 내부 직렬화 | 기존 `context_guard.py` 패턴 직접 차용 | G-5 ≤3 임계 정합 / 단일 장애점 | [LOCAL-OK] |
| **Q-1-γ** SOT을 *append-only ledger*로 변경 (T4-C audit log 패턴 차용) — 쓰기 충돌 자체 회피 | 모든 hook이 append만, read 시 누적 reduce | 절대 기준 2 *Orchestrator만* 정합 약화 가능 (다중 writer) / N4-22 SQLite WAL 정합 | [LOCAL-OK] |
| **Q-1-rec** | **Q-1-β 권장** (통합 dispatcher) | G-9.2 + G-5 + AgenticWorkflow 본 프로젝트 검증된 패턴 정합 | [LOCAL-OK] |

### §3.15.2 Q-2 — sub-agent 재귀 종료 박제 (K-2 닫음)

> **K-2 사실**: J-2 `@reviewer-agreement` sub-agent 재귀 종료 조건 부재. §3.11.1 J-2-d-α/β/γ에 *부분 박제*했으나 *전체 sub-agent 시스템* 재귀 종료 박제 부재.

| 옵션 | 재귀 종료 메커니즘 | 트레이드오프 | LOCAL |
|---|---|---|---|
| **Q-2-α** 모든 sub-agent에 *재귀 깊이 ≤1* 임계 박제 | 1회 self-review 후 종료 (Sisyphus Persistence 정합) | 깊이 1 = self-review 1회만, deep adversarial 약화 | [LOCAL-OK] |
| **Q-2-β** sub-agent 내부 *다른 sub-agent 호출 완전 금지* | sub-agent = leaf node only | 아키텍처 단순 / 복합 작업 불가 | [LOCAL-OK] |
| **Q-2-γ** *bounded retry escalation* (ULW I-3 정합) — 깊이 N도달 시 인간 게이트(J-4) 자동 격상 | 깊이 무한 회피 + 인간 게이트 자동 발동 | NFR-7 부담↑ (사용자 sign-off 자주) | [LOCAL-OK] |
| **Q-2-rec** | **Q-2-β 권장** (sub-agent leaf only) | 아키텍처 단순 + G-4 ≤5 임계 정합 + 디버깅 단순성 | [LOCAL-OK] |

### §3.15.3 Q-3 — 1-model 폴백 시 J-1 산식 분기 (K-6 / A-3 닫음)

> **A-3 사실**: J-1 결정적 산식이 R-9 (g) Claude-only 폴백 시 N/A (1-model에 verbatim 매칭 무의미).

| 옵션 | 1-model 분기 | LOCAL |
|---|---|---|
| **Q-3-α** 1-model 모드 = *J-1 산식 우회* + T4-E `single-model unverified` 마킹 + 재검증 큐 등록 (R-9 (g) 정합) | NFR-2 임시 약화 박제 | [LOCAL-OK] |
| **Q-3-β** 1-model 모드 = *J-4 인간 게이트 자동 격상* (J-2-d-γ 정합) | 사용자 sign-off 강제 | [LOCAL-OK] |
| **Q-3-γ** 1-model 모드 = *answer abstain* (★ V-9 받기 차단) | NFR-2 본질 보존 / V-9 직접 위반 | [LOCAL-OK] |
| **Q-3-rec** | **Q-3-α 권장** (마킹 + 재검증 큐) | T4-E 기존 정합 + NFR-2 *임시 약화 박제* + V-9 부분 보존 | [LOCAL-OK] |

### §3.15.4 Q-4 — NAS·외장 매체 부분 unmount 중 PDF 스트리밍 atomic guard (K-6 / A-4 닫음)

> **A-4 사실**: §3.10 L-3 "(i)→(ii) 순차 fallback"만, *부분 실패 중간 상태* 박제 0.

| 옵션 | atomic guard 메커니즘 | LOCAL |
|---|---|---|
| **Q-4-α** PDF 스트리밍 *전체 다운로드 후 처리* (atomic) — 부분 절단 시 폐기 후 재시도 | 자원·시간 부담 / NFR-3 압박 | [LOCAL-OK] |
| **Q-4-β** 스트리밍 도중 *checksum verify* + 실패 시 자동 동결본 PNG fallback (L-1-ε 정합) | 도달 보존 V-7 본질 정합 | [LOCAL-OK] |
| **Q-4-γ** *연결 끊김 감지 hook* + 자동 NAS 재마운트 시도 N회 (decorrelated jitter) → 실패 시 동결본 fallback | NFR-9 가-7 + AD-1 정합 | [LOCAL-OK] |
| **Q-4-rec** | **Q-4-β 권장** (checksum + 동결본 fallback) | V-7 도달 보존 본질 *최강 정합* + 자원 부담 최소 | [LOCAL-OK] |

### §3.15.5 Q-5 — D-2 시드 코퍼스 부분 다운로드 복구 (K-6 / A-6 닫음)

> **A-6 사실**: T1-C 가-4 인터넷 PASS만 / D-2 [LOCAL-PARTIAL] 태그만, *부분 다운로드 복구* 0.

| 옵션 | 부분 다운로드 복구 | LOCAL |
|---|---|---|
| **Q-5-α** 다운로드 실패 PDF별 *재시도 큐* + decorrelated jitter (AD-1 정합) | 자동 복구 + 사용자 비기술 안내 | [LOCAL-PARTIAL] |
| **Q-5-β** 부분 다운로드된 코퍼스로 *Phase 0 진입* + 누락 PDF는 background 다운로드 (NFR-10.3 정합) | 첫 답변 차단 회피 / 누락 PDF 답변 약화 가능 | [LOCAL-PARTIAL] |
| **Q-5-γ** 다운로드 0건 도달 시 *시스템 정지 + 사용자 안내* (T1-E 시드 코퍼스 부재 시 빌드 차단) | 안전 / V-9 차단 | [LOCAL-OK] |
| **Q-5-rec** | **Q-5-β 권장** (부분 진입 + background 보강) | V-9 받기 차단 회피 + NFR-10.3 비방해 정합 | [LOCAL-PARTIAL] |

### §3.15.6 Q-6 — BM8-γ 무한 "거의 준비" 상태 회피 (K-7 / A-5 닫음)

> **A-5 사실**: BM8-γ "시스템 자체 판정" — 무한 "거의 준비" 상태 회피 종료 산식 박제 0. §3.13.5.4 BM8-γ-1·2·3 종료 산식 후보 박제 정합.

§3.13.5.4 직접 cross-ref. *BM8-γ-2 권장* (자연어 5회 도달 시 영수증 자동 생성 + 사용자 1회 확인 강제).

### §3.15.7 Q-7 — 9가정 점검 시간 budget (K-7 / A-7 닫음)

§3.13.5.3 직접 cross-ref. *A-2-δ-α 권장* (병렬 + 30초 타임아웃).

### §3.15.8 ★ 제1 목적 연결 + LOCAL 태그
- 운영 실패 *복구 분기 메커니즘* 박제 — V-1 longitudinal 6개월~7년 *항구 작동* 보장.
- 절대 기준 2 SOT 단일 쓰기 *충돌 시 직렬화* 박제 강화.
- **로컬 실행**: Q-1·2·3·4·5·6·7 모두 [LOCAL-OK] (Q-4·Q-5는 환경 의존 [LOCAL-PARTIAL]).
- **출처**: 4차 적대적 성찰 Agent A 방어 불가 5건 + 부분 방어 2건 / K-1·2·6.

---

## §3.16 조합 폭증 해소 + 수렴 권장 (4차 치명 K-3 + 위험 K-9 신규)

> **본 §3.16의 위치**: 4차 적대적 성찰 Agent B (단순성 원리주의자) B-3 (BM8(5) × J(4) × S-1·2·3(각 3) × A-1·2(각 α/β/γ) = 540+ 조합 폭증) + B-2·B-7 (수렴 메커니즘 0) 닫음 후보 박제. *후보 누적이 수렴 부담을 미래로 전가*하는 본질 해소. anchor ① 품질 우선 정합 강제.

### §3.16.1 Z-1 — Order 순차 결정 강제 박제 (K-3 닫음)

> **본질**: §5.5 Order-1~5 의존 순서를 *강제 박제*하면 조합이 자연 좁힘. 540 → ~10-30 가능.

| 옵션 | 순차 강제 메커니즘 | LOCAL |
|---|---|---|
| **Z-1-α** Order-1~5 *순차 라운드* 강제 — 각 Order는 *전 단계 결정* 후에만 진입 | 자연 좁힘 + 사용자 부담 분산 | [LOCAL-OK] |
| **Z-1-β** Order-1~3 *병렬* (BM8·★ 슬롯·3-way) + Order-4·5 *직렬* | 자원 분산 + Phase 0 진입 가속 | [LOCAL-OK] |
| **Z-1-γ** §1.3.2 능동 추정 박제 모드 *일괄 적용* (5건 모두) + 사용자 부정 트리거 | anchor ④ 정합 *최강* / 추정 정확도 의존 | [LOCAL-OK] |
| **Z-1-rec** | **Z-1-α 권장** (순차 강제) | 자연 좁힘 + Phase 0 단순성 G-1 정합 | [LOCAL-OK] |

### §3.16.2 Z-2 — 수렴 권장 박제 의무 (K-9 닫음)

> **K-9 사실**: M-Patch-1~6 + S-1·2·3 + J-1~4 + A-1·2 + L-1~4 + Q-1~7 + Z-1~3 등 모든 후보 매트릭스에 *수렴 권장*(α/β/γ 중 1 추천) 박제 의무.

| 영역 | 현 박제 상태 (4차 반영 후) | 4차 신규 권장 박제 위치 |
|---|---|---|
| BM8-α/β/γ/δ/ε | 권장 박제 0 | **§3.16.4 Z-3** 신규 박제 |
| AD-1·2·3 | 권장 박제 0 | §3.16.4 Z-3 부분 흡수 |
| O1·O2·O3·O4 (3-way) | 권장 박제 0 | §3.16.4 Z-3 부분 흡수 |
| BM8-γ-1·2·3 | **§3.13.5.4 BM8-γ-2 권장** ✅ | (4차 반영 完) |
| A-1-α/β/γ | **§3.13.5.1 A-1-rec-α 권장** ✅ | (4차 반영 完) |
| A-2-γ-1/2/3 | **§3.13.5.2 A-2-rec-α 권장** ✅ | (4차 반영 完) |
| A-2-δ-α/β/γ | **§3.13.5.3 A-2-δ-α 권장** ✅ | (4차 반영 完) |
| L-1-α/β/γ/δ/ε | 권장 박제 0 | **§3.16.4 Z-3** 신규 박제 |
| L-2-α/β/γ | 권장 박제 0 | §3.16.4 Z-3 부분 흡수 |
| J-1·2·3·4 | 권장 박제 0 (3차 통합 옵션 trade-off만) | **§3.16.4 Z-3** 신규 박제 |
| J-2-d-α/β/γ | 권장 박제 0 | §3.16.4 Z-3 부분 흡수 |
| S-1-α/β/γ | 권장 박제 0 | **§3.16.4 Z-3** 신규 박제 |
| S-2-α/β/γ | 권장 박제 0 | §3.16.4 Z-3 부분 흡수 |
| S-3-α/β/γ | 권장 박제 0 | §3.16.4 Z-3 부분 흡수 |
| M-Patch-1~5-α/β/γ | 권장 박제 0 | §3.16.4 Z-3 부분 흡수 |
| M-Patch-6-default-α | **§3.14.6.1 M-Patch-6-default-α 권장** ✅ | (4차 반영 完) |
| Q-1·2·3·4·5 | **§3.15.1~5 Q-rec 박제** ✅ | (4차 반영 完) |

### §3.16.3 Z-3 — Phase 0 단일 대표 조합 1건 박제 (K-3·9 통합)

> **본질**: Phase 0 = G-1 단순성 가설 정합 *단일 대표 조합* 1건 박제. 후속 라운드 (§8 수렴 라운드)에서 사용자 단언 또는 능동 추정 박제로 변경 가능.

#### §3.16.3.1 Phase 0 단일 대표 조합 후보 박제

| 영역 | 권장 후보 (anchor ① 품질 + G-1 단순성) | 출처 |
|---|---|---|
| **BM8 진입 메커니즘** | **BM8-α** (영수증 + 자연어 alias) | §3.1.2 trade-off + anchor ④ 정합 |
| **AD 자동 진단** | **AD-1** (decorrelated jitter 재시도) | PRD §3.16.3 / N4-23·24·25 직접 정합 |
| **3-way agreement (Phase 0)** | **O4** Claude-only 폴백 모드 | anchor ⑤ Phase 0 = Claude-only 정합 (Phase 1+ O1·O2·O3 중 채택) |
| **L-1 deep-link 기술** | **L-1-δ** (anchor URL `file://...pdf#page=N`) + L-1-ε (동결본 PNG) fallback | reader 비의존 + 도달 보존 V-7 정합 |
| **L-2 단절 감지** | **L-2-α** (정기 hash check + 자동 fallback) | NFR-10.3 비방해 정합 |
| **J 합의 판정자** | **J-1** (결정적 산식) + J-3 (validate_verification.py hook) 통합 | trilemma 면-① 회피 + 자기 평가 회로 차단 |
| **S-1 단언 부재 시** | **S-1-β** (임시 임계 보수치 + abstain 기본) | ★ 신성성 보존 + V-9 부분 보존 |
| **S-2 다국어 vs verbatim** | **S-2-α** (영어 원문 verbatim + 한국어 번역 banner 별도) | V-5 신성성 + V-3 가독성 동시 PASS |
| **S-3 다중 위치 ALCOA+** | **S-3-α** (단일 위치 한정) | Original 단일 record 보존 + §4 다중 위치 옵션 비채택 |
| **M-Patch-1 V-3 측정** | **M-Patch-1-α** (AC-10.4 사용자 부족·재해석 빈도) | NFR-7 부담 0 + AC-10.4 직접 정합 |
| **M-Patch-2 코퍼스 변경** | **M-Patch-2-γ** (영수증 빨간 칸 변경 슬롯) | T1-B 영수증 패턴 정합 + NFR-7 1회 |
| **M-Patch-3 가-2 abstain 보강** | **M-Patch-3-γ** (안전 fallback 모드) + **M-Patch-3-β** (시드 코퍼스 디지털 PDF 한정) 통합 | abstain 폭발 회피 + V-9 받기 보존 |
| **M-Patch-4 §3.5.5 vs §3.0.2 모순** | **M-Patch-4-γ** (가설 분리) | 단정 회피 + forbidden 정합 |
| **M-Patch-5 V-10 인스펙터** | **M-Patch-5-α** (읽기 전용 view 격리 + access log) | V-10 1인 한정 보존 + 외부 검증 가능성 정합 |
| **Q-1 SOT 잠금** | **Q-1-β** (통합 dispatcher) | §3.15.1 권장 정합 |
| **Q-2 sub-agent 재귀** | **Q-2-β** (leaf only) | §3.15.2 권장 정합 |
| **J-2-d 재귀 깊이** | (Q-2-β 채택 시 J-2 sub-agent 자체 비채택 가능) | J-1 + J-3 통합으로 대체 |

#### §3.16.3.2 Phase 0 단일 대표 조합 통합 사실 박제

> 본 통합 조합 = anchor ① 품질 + G-1 단순성 + ★ 신성성 보존 + anchor ② 로컬 실행의 *최대 정합 후보*. 사용자 부정 시 변경 — forbidden 정합 (단정 0건 / 후보 박제만).

- **G-4 sub-agent 수 점검**: T2-A + T1-D(formless 위임) + 기존 3 (@translator·@reviewer·@fact-checker) = **4** ≤ 5 ✅ (Q-2-β 채택으로 J-2 비채택).
- **G-5 hook 수 점검**: PostToolUse 통합 dispatcher 1 + Stop hook 1 + SessionStart 1 = **3** ≤ 3 ✅.
- **G-6 slash 수 점검**: `/install` + `/maintenance` + `/build-prd` = **3** ≤ 3 ✅.
- **G-7 MCP 점검**: 0 ✅.
- **NFR-7 산술 재계산** (4차 §3.13.5.1 A-1-rec-α 채택 시): 빌드 진입 1 + ★ 4 키워드 단언 1 (세션 단위 압축) + U-1~5 능동 추정 부정 시만 1-3 = **3-5회** ≤ 10 ✅.

### §3.16.4 Z-3 신규 권장 박제 — 사후 추가 의무 (K-9 정합)

> **본 §3.16.4의 본질**: §3.16.2 표 "권장 박제 0" 영역(BM8·AD·O·L-1·L-2·J·S·M-Patch-1~5)에 대한 *사후 권장 박제 의무*. §3.16.3.1 Phase 0 단일 대표 조합에 흡수됨 — 별도 선언으로 *anchor ① 품질 정합* 명시.

| ID | 영역 | 권장 후보 | 4차 반영 후 위치 |
|---|---|---|---|
| Z-3-1 | BM8 | BM8-α | §3.16.3.1 |
| Z-3-2 | AD | AD-1 | §3.16.3.1 |
| Z-3-3 | O | O4 (Phase 0 폴백) | §3.16.3.1 |
| Z-3-4 | L-1 | L-1-δ + L-1-ε fallback | §3.16.3.1 |
| Z-3-5 | L-2 | L-2-α | §3.16.3.1 |
| Z-3-6 | J | J-1 + J-3 통합 | §3.16.3.1 |
| Z-3-7 | S-1 | S-1-β | §3.16.3.1 |
| Z-3-8 | S-2 | S-2-α | §3.16.3.1 |
| Z-3-9 | S-3 | S-3-α | §3.16.3.1 |
| Z-3-10 | M-Patch-1~5 | α 또는 γ (영역별 박제) | §3.16.3.1 |

### §3.16.5 ★ 제1 목적 연결 + LOCAL 태그
- 조합 폭증 540 → 1 (Phase 0 단일 대표 조합) — workflow.md 진입 차단 *주요 압박 해소*.
- 모든 권장 후보가 ★ 4 키워드 신성성 보존 + V-9 받기 본질 작동 정합.
- **로컬 실행**: 모든 권장 후보 [LOCAL-OK].
- **출처**: 4차 적대적 성찰 Agent B 방어 불가 5건 / K-3·K-9.

---

## §3.17 5차 감사 직접 박제 영역 (B.2.1~5 잠재 누락 5건 신규)

> **본 §3.17의 위치**: 5차 감사 보고서 B.2 "직접 박제 부재(잠재 누락)" 5건 닫음 후보 박제. *4차까지 frontmatter·자기 점검·MN4-1~6 박제로 부분 식별*만 — 본문 *후보·trade-off·권장* 직접 박제 부재. 본 §3.17은 5건에 대해 *옵션 매트릭스 + 권장 후보(사유 박제)* 박제. anchor 7 정합 — *닫는 방법*은 후속 라운드 위임 (R-Convergence·R-Adversarial-5).
>
> **forbidden 정합**: 본 §3.17은 *후보 + 권장 사유* 박제만. *최종 채택*은 후속 라운드. 단정 0건.

### §3.17.1 V10-Audit — anchor 6 V-10 1인 한정 능동 자기 점검 (B.2.1)

> **B.2.1 사실**: §7.5·§7.6.1·§7.7.4 "anchor 6 정합 ✓"만, *능동 자기 점검 메커니즘 박제 부재*. §3.14.5 M-Patch-5 (V-10 인스펙터 모드)는 *후보*만, *측정·발동 로직* 박제 부재. T2-F·T4-D Phase 2+ 격하 후 외부 인스펙터 접근 시 V-10 위반 측정 메커니즘 0.

| 옵션 | 능동 점검 메커니즘 | 트레이드오프 | LOCAL |
|---|---|---|---|
| **V10-Audit-α** macOS access log + audit 별도 영역 박제 (T4-C 정합) — *시스템 접근자 ID·시각·세션*을 ALCOA+ Attributable로 append-only 기록. 1인 외 접근 발견 시 자동 알림 + sign-off 요구 | (+) anchor 6 직접 측정 + ALCOA+ 정합 / (−) macOS 환경 의존(NFR-9 가-1) + audit 영역 누적 가속 | [LOCAL-OK macOS] |
| **V10-Audit-β** 인스펙터 시연 모드 *별도 빌드* (M-Patch-5-β 정합) — Phase 2+ 시 본 시스템과 분리 운영, 본 시스템 자체는 1인 한정 보존 | (+) 분리로 V-10 침범 0건 / (−) 자원 2배 + 시연 SOT cross-ref 부담 | [LOCAL-OK] |
| **V10-Audit-γ** 1인 외 접근 *물리 차단* (chflags + 사용자 권한) — 사용자 외에는 read-only mount만 허용 | (+) 측정 무관 차단 / (−) anchor ④ 코드 무능 정합 약화 (사용자 권한 설정 부담) | [LOCAL-OK] |
| **V10-Audit-rec** | **V10-Audit-α 권장** (audit log + 자동 알림) | anchor ① 품질 + ALCOA+ Attributable 정합 + M-Patch-5-α 권장 정합 | [LOCAL-OK] |

#### §3.17.1.1 ★ 제1 목적 연결 + LOCAL 태그
- V-10 "개인 참모 시스템" 1인 한정 *능동 측정* — anchor 6 정합 강화.
- ALCOA+ Attributable 직접 충족 (FR-8 정합).
- **로컬 실행**: V10-Audit-α·β·γ 모두 [LOCAL-OK macOS].
- **출처**: 5차 감사 B.2.1.

### §3.17.2 P1-Patch — CLAUDE.md P1 (정확도 데이터 정제) 직접 hook (B.2.2)

> **B.2.2 사실**: P1 = "AI 전달 전 Python 등으로 노이즈 제거". §5.2-(4) "T2-D payload 정제(P1)" 1줄만, *★ 5요소 직접 코어 8 / 매개 11 / 약 6 모든 후보에 적용 점검 박제 부재*. anchor ② 보호 *부분*만.

| 옵션 | P1 직접 hook 메커니즘 | 트레이드오프 | LOCAL |
|---|---|---|---|
| **P1-Patch-α** PreToolUse hook으로 *모든 외부 호출 직전* payload 정제 강제 — 코퍼스 본문 verbatim 송출 0건 / 메타데이터·프롬프트만 송출 | (+) anchor ② 강제 / (−) hook 부담 G-5 ≤3 임계 압박 (Q-1-β 통합 dispatcher 흡수 가능) | [LOCAL-OK] |
| **P1-Patch-β** *Orchestrator 단일 정제 함수* — 모든 sub-agent·skill 호출이 정제 함수 통과 강제 (절대 기준 2 정합) | (+) 단일 진입점 / (−) Orchestrator 부담↑ | [LOCAL-OK] |
| **P1-Patch-γ** ★ 5요소 직접 코어 8 후보별 *전용 정제 schema* — V-3 (T2-A) / V-5 (T4-A) / V-7 (L-1~4) 등 영역별 noise 정의 | (+) 영역별 정확도 / (−) 분량 폭증 / G-3 압박 | [LOCAL-OK] |
| **P1-Patch-rec** | **P1-Patch-α + Q-1-β 통합 dispatcher 흡수 권장** | G-5 ≤3 정합 + anchor ② 강제 + 기존 `context_guard.py` 패턴 정합 | [LOCAL-OK] |

#### §3.17.2.1 ★ 5요소 직접 코어 8 적용 점검 박제

| 직접 코어 (§3.0.1) | P1 정제 적용 영역 |
|---|---|
| **T1-B** 영수증 | 영수증 표시 *원본 PDF 메타데이터*만 — 본문 verbatim 송출 0 |
| **T2-A** Q-Comprehension | 질문 *해석 박스* 산출 시 사용자 PDF 본문 인용 회피 — meta enum만 |
| **T3-A** SLTP | storage 정책 자체 외부 송출 0 |
| **T3-B** Disk Watermark | watermark 트리거 시 *상태 enum*만 외부 송출(없음) |
| **T3-C** LBSA | 즉답성 측정 *수치*만 |
| **T4-A** verbatim Citation | verbatim 매칭 *결정적 산식 결과*만 — 인용 본문 외부 송출 0 |
| **T4-B** 다층 게이트 | 게이트 PASS·FAIL *enum*만 |
| **T4-C** 단언 audit | audit log *해시 chain*만 외부 송출(없음) |

#### §3.17.2.2 ★ 제1 목적 연결 + LOCAL 태그
- anchor ② "외부 송출 ZERO" 정합 강제 — V-5 신성성 + V-7 도달 보존 정합.
- T2-D 3-way agreement 호출 직전·직후 P1 정제 hook 발동 (N-Patch-Priority-5 NFR-6 정합).
- **로컬 실행**: P1-Patch-α·β·γ 모두 [LOCAL-OK].
- **출처**: 5차 감사 B.2.2.

### §3.17.3 P4-Patch — CLAUDE.md P4 (질문 설계 ≤4·각 3선택지) 직접 매핑 (B.2.3)

> **B.2.3 사실**: P4 = "최대 4개 질문, 각 3개 선택지. 모호함 없으면 질문 없이 진행". §0.5 (b) ≤5회 + BM8 5옵션 — *4·3 임계 직접 매핑 박제 부재*. NFR-7 ≤10회와 *별도 임계*인 P4 정합 미점검.

| 옵션 | P4 임계 매핑 메커니즘 | 트레이드오프 | LOCAL |
|---|---|---|---|
| **P4-Patch-α** T1-B 영수증 + BM8-γ-2 *질문 형식* 강제 — *질문 ≤4개 / 각 ≤3 선택지* 자기 점검 hook 박제 | (+) P4 직접 정합 + ★ 4 키워드 4 (V-5·6·7·8) 정합 / (−) BM8-γ-2 자연어 5회와 산술 조정 의무 | [LOCAL-OK] |
| **P4-Patch-β** AskUserQuestion *형식 자체*에 ≤4·≤3 임계 박제 — Claude Code 도구 호출 시 자동 강제 | (+) 도구 자체 강제 / (−) Claude Code AskUserQuestion 사용 시점 한정 | [LOCAL-OK] |
| **P4-Patch-γ** "모호함 없으면 질문 없이 진행" 정합 — *질문 횟수 0건 가능* 박제로 NFR-7 추가 절감 | (+) NFR-7 부담 0 + anchor ④ 정합 / (−) 모호함 판정 자체가 시스템 자기 평가 회로 (J-1 결정적 산식 의존 가능) | [LOCAL-OK] |
| **P4-Patch-rec** | **P4-Patch-α + γ 통합 권장** (영수증 형식 강제 + 모호함 없으면 질문 0건) | NFR-7 + P4 동시 정합 + anchor ④ 강화 | [LOCAL-OK] |

#### §3.17.3.1 P4 ↔ NFR-7 통합 산술 갱신 (§3.13.5.1 정합)

> **A-1-rec-α 채택 시 (세션 단위 1회)** + **P4-Patch-rec (≤4·≤3)** 통합 산술 후보:
> - 빌드 진입 BM8-α/γ-2 = 1-2회 / 영수증 단언 ≤4회 (P4 강제) / 운영 중 모호함 0건 시 0회 = **1-6회 ≤ 10·4** ✅

#### §3.17.3.2 ★ 제1 목적 연결 + LOCAL 태그
- P4 "최대 4개 질문" 임계 정합 — anchor ④ 코드 무능 + NFR-7 ≤10회 동시 강화.
- ★ 4 키워드(V-5·6·7·8) = 4 직접 정합 — 단언 영역 자연 매핑.
- **로컬 실행**: P4-Patch-α·β·γ 모두 [LOCAL-OK].
- **출처**: 5차 감사 B.2.3.

### §3.17.4 S4-rec — §4 ★ 단언 슬롯 위치 권장 후보 (B.2.4)

> **B.2.4 사실**: §4 4 위치 후보 (영수증 / 게이트 / 첫 질문 직전 / 다중 위치) — *권장 후보 박제 0*. §3.16.3.1 단일 대표 조합 표에 §4 행 부재. S-3-α "단일 위치 한정"의 *간접* 매핑만, *어느 단일 위치인지* 권장 박제 0. U-1 (Order-2) 직접 차단.

| 옵션 | 권장 위치 | ALCOA+ 정합 (S-3-α 단일 위치 한정) | NFR-7 영향 | LOCAL |
|---|---|---|---|---|
| **S4-rec-α** 영수증 내 빨간 칸 (BM8-α 통합) | (b) 단계 단언 1회 흡수 — *단일 위치 = 영수증* | Original 단일 record 보존 ✓ | NFR-7 영수증 1회에 흡수 — 추가 0 | [LOCAL-OK] |
| **S4-rec-β** 별도 게이트 1단계 (T1-C 옵션 직후) | 단언 신성성 시각 분리 — *단일 위치 = 별도 게이트* | Original ✓ + 시각 분리 강 | NFR-7 +1 (별도 1회) | [LOCAL-OK] |
| **S4-rec-γ** 첫 질문 직전 (단계 (e) 직전) | 첫 답변과 시간적 근접 — *단일 위치 = 첫 질문* | Original ✓ + 시간 근접 | (e) ≤1회 임계 위반 가능 | [LOCAL-OK] |
| **S4-rec-final** | **S4-rec-α 권장** (영수증 빨간 칸) | (a) BM8-α 단일 대표 조합 정합 / (b) NFR-7 추가 부담 0 / (c) Original 단일 record 보존 / (d) T1-B 영수증 패턴 직접 정합 | NFR-7 +0 | [LOCAL-OK] |

#### §3.17.4.1 §3.16.3.1 단일 대표 조합 표 갱신 의무 박제

> **본 §3.17.4의 §3.16.3.1 cross-ref 박제**: 4차 §3.16.3.1 단일 대표 조합 표에 *§4 단언 슬롯 위치* 행이 부재 — 본 5차 박제로 *S4-rec-α (영수증 빨간 칸)*가 4차 BM8-α + S-3-α 권장 정합으로 *자연 통합*. 4차 박제 변경 0건 (anchor 7 정합) — 본 §3.17.4가 4차 표의 *cross-ref 보강*만.

#### §3.17.4.2 ★ 제1 목적 연결 + LOCAL 태그
- U-1 (★ 4 키워드 단언 슬롯 물리 위치) 권장 박제 — Order-2 의존 부분 해소 (실 채택은 R-Order 라운드).
- B-Map-10 닫힘 경로 *권장 후보* 박제.
- **로컬 실행**: S4-rec-α·β·γ 모두 [LOCAL-OK].
- **출처**: 5차 감사 B.2.4.

### §3.17.5 N3-Math — NFR-3 즉답성 통합 산술 후보 (B.2.5)

> **B.2.5 사실**: §7.7.6 MN4-2·3 "NFR-3 즉답성 산술 미수행 / Q-1·2·3·4·5 통합 부담 산술 미수행" 박제만, *4차 본문 산술 박제 0*. §3.16.3.1 Phase 0 단일 대표 조합 채택 시 NFR-3 60-120s 임계 PASS·FAIL 판정 박제 부재.

#### §3.17.5.1 NFR-3 분해 산술 후보

| 단계 | 추정 wall-clock 후보 | NFR-3 임계 영향 (Phase 0 5분 / Phase 1 2분) | 출처 |
|---|---|---|---|
| **(1) 질문이해** (T2-A Q-Comprehension) | 5-15초 | 5% / 12% | T2-A |
| **(2) 코퍼스 검색** (FR-4·5 + FR-11) | 10-30초 | 10% / 25% | §3.2.2 단계 2 |
| **(3) 인용·페이지캡처·deep-link** (FR-1·2·3 + L-1-δ + L-1-ε) | 15-30초 | 10% / 25% | T4-A + L-1-δ |
| **(4) 분류·권고** (Phase 0 = O4 Claude-only) | 20-40초 | 13% / 33% | §3.16.3.1 O4 |
| **(5) 다층 검증** (J-1 산식 + J-3 hook) | 10-20초 | 7% / 17% | §3.16.3.1 J |
| **(6) 수신자 양식·sign-off·audit** (Phase 0 = T2-B/T4-C 단순화) | 5-15초 | 5% / 12% | §3.2.2 단계 6·7·8 |
| **합산** (Phase 0 단일 대표 조합) | **65-150초** | **~22% / ~125% (Phase 1 임계 위반 가능)** | — |

> **N3-Math 핵심 사실 박제**: Phase 0 = 5분 임계 PASS 가능 (~22%) ✅ / Phase 1 = 2분 임계 *위반 가능* (~125%) — **§5.2-(2) 위협 박제 정합** + final §2.3.5 60-120s wall-clock 정합.

#### §3.17.5.2 위반 시 trade-off 후보

| 옵션 | 위반 회피 메커니즘 | 트레이드오프 | LOCAL |
|---|---|---|---|
| **N3-Math-α** T4-B *통합-C (조건부 단축)* + T2-D *O2 (병렬)* + T3-F *RCS 우선순위* 3중 결합 | (+) wall-clock 단축 / (−) 자원 부담 + 병렬 충돌 검사 의무 | [LOCAL-OK] |
| **N3-Math-β** Phase 1 임계 *측정 후 사용자 단언 변경* (NFR-3 본문 정합) | (+) 사용자 결정 보존 / (−) anchor ④ 약화 + ★ V-9 받기 차단 가능 | [LOCAL-OK] |
| **N3-Math-γ** Phase 1 진입 시 *단계 (5) 다층 검증 결정적 산식만* (J-1 단독) — sub-agent·hook 추가 보류 | (+) 즉답성 PASS / (−) NFR-2 80% 임계 *임시 약화* (T4-E 폴백 모드 정합) | [LOCAL-OK] |
| **N3-Math-rec** | **N3-Math-α 권장** (병렬 + RCS + 조건부 단축) | anchor ① 품질 + NFR-2 보존 + V-9 즉답성 동시 정합 | [LOCAL-OK] |

#### §3.17.5.3 Q-1·2·3·4·5 통합 부담 산술 (MN4-3 정합)

> **Phase 0 단일 대표 조합 (Q-1-β + Q-2-β + Q-3-α + Q-4-β + Q-5-β) 통합 부담 후보**:

| Q-ID | 추가 부담 추정 | NFR-3 영향 |
|---|---|---|
| **Q-1-β** 통합 dispatcher 직렬화 | 5-10ms × hook 호출 N회 = ~50-200ms | <1% (무시 가능) |
| **Q-2-β** sub-agent leaf only | 추가 부담 0 (구조 단순화) | 0% |
| **Q-3-α** 1-model 폴백 마킹 | 마킹 자체 ~10ms | <1% |
| **Q-4-β** checksum verify | PDF 1건당 100-500ms | 1-3% (단계 (3) 흡수) |
| **Q-5-β** background 다운로드 | NFR-10.3 background 강제 — 즉답성 영향 0 | 0% |
| **합산** | **~150-700ms** | **<5%** ✅ |

> **결론 박제**: Q-1~5 통합 부담은 NFR-3 임계 무시 가능 — *주요 부담은 단계 (1)~(6) wall-clock 자체*.

#### §3.17.5.4 ★ 제1 목적 연결 + LOCAL 태그
- NFR-3 즉답성 *측정 가능 산술* 박제 — V-9 "받기" 본질 작동 시점 정합.
- final §2.3.5 60-120s wall-clock 정합 강화.
- **로컬 실행**: N3-Math-α·β·γ 모두 [LOCAL-OK].
- **출처**: 5차 감사 B.2.5 + §7.7.6 MN4-2·3.

### §3.17.6 ★ 제1 목적 연결 + LOCAL 태그 (§3.17 통합)
- 5차 감사 잠재 누락 5건 *직접 박제* — anchor 6 능동 점검 + P1 직접 hook + P4 임계 매핑 + §4 권장 + NFR-3 산술.
- 모든 후보 ★ 4 키워드 신성성 보존 + V-9 받기 본질 정합.
- **로컬 실행**: V10-Audit·P1-Patch·P4-Patch·S4-rec·N3-Math 모든 후보 [LOCAL-OK].
- **출처**: 5차 감사 B.2.1·2·3·4·5.

---

# §4 ★ 4 키워드 사용자 단언 슬롯 위치 후보 (회피 불가 결정 영역)

> **본 §4는 회피 불가 결정 영역**: 어느 BM8 옵션을 채택해도 V-5·V-6·V-7·V-8 임계가 *어디에 어떻게* 사용자 단언으로 박제되는지 결정해야 한다. 위치 미결정 시 §1.3.3 audit 영역(B-Map-10) 닫힘 차단.

| 위치 | 장점 | 단점 |
|---|---|---|
| 영수증 내 빨간 칸 (BM8-α/β 통합) | (b) 단계 단언 1회 흡수 | 사용자가 임계 의미 모를 경우 추정값 박제 유혹 |
| 별도 게이트 1단계 (T1-C 옵션 직후) | 단언 신성성 시각 분리 | NFR-7 ≤10회 합산 +1 |
| 첫 질문 직전 (단계 (e) 직전) | 첫 답변과 시간적 근접 | (e) ≤1회 임계 위반 위험 |
| 다중 위치 (영수증 + 게이트 + 첫 질문) | 신성성 3중 검증 | 사용자 단언 부담↑·중복 위험 |

---

# §5 상충·미해결 지점 (3층위 검증 결과)

## §5.1 1층위 — PRD 요구사항 ↔ 아이디어 매핑 (연결 없는 아이디어 0건)

- 모든 25+ 후보가 V-N·FR-N·NFR-N·SC-N 또는 Appendix D B/C-Map ID에 직접 매핑됨. ★ 제1 목적 연결 부재로 제외된 아이디어 **0건**.
- 단, T2-D 3-way agreement는 *anchor ⑤ 구독 CLI* 정합 검증을 사용자 단언으로 위임 (Q-ω-A·J 의존).

## §5.2 2층위 — workflow.md 구체화 시 먼저 무너지는 지점 5건

1. **★ 4 키워드 단언 슬롯의 *물리적 위치***: T1-B 영수증 빨간 칸 / T1-C 게이트 직후 / 첫 질문 직전 — 위치 미결정 시 §1.3.3 audit 영역 정합 불가, B-Map-10 닫힘 차단.
2. **NFR-3 즉답성 vs T2/T4 다층 호출 누적 비용**: Phase 1 첫 응답 2분 임계는 직렬 호출 시 산술 위반. T4-B 통합옵션 C(조건부 단축) + T2-D O2(병렬) + T3-F RCS scheduler 3중 결합이 유일 출구지만 임계값 자체는 사용자 단언 의존.
3. **R-10 storage 누적 vs 7년 보존**: T3-A SLTP T0(audit·동결본) 절대불변과 디스크 한계의 정면 충돌. T3-D ESF 외장 매체가 출구지만 *NAS 끊김 = deep-link 사망*에 대한 동결본 fallback 정합이 사용자가 단언해야 도달 가능.
4. **T2-D 3-way 합의 vs anchor ②**: payload 정제(P1)가 사용자 코퍼스 본문 송출 0건을 강제해야 함 — workflow.md에 정제 규칙 박제 의무.
5. **B-Map-1·2·3 BLOCKER 동시 닫음 부담**: T2-A·B·C가 모두 Phase 0 진입 부담 — G-1 단순성과 정면 충돌. *Phase 0은 FR-10만 / FR-13·14는 Phase 1+* 분기 후보가 우선.

## §5.3 3층위 — 제1 핵심 목적 실제 구현 방향성 (증거 기반 정합/위협/미정 분류)

- **방향 정합 ✓ 영역**: T1-B(영수증), T2-A(질문이해), T3-A·B(storage), T4-A·B·C(검증·단언 audit), T1-C(7가정 게이트). 모두 "정확한 인용 + 페이지캡처 + 하이퍼링크 + 충분히 이해 + 받는다" 5요소 직접 구현 경로 박제.
- **방향 위협 가능 영역**: T2-F Inspector-Demo Team(Phase 0 비집중 위험), T2-C Longitudinal Hook(V-9 단발 즉답성과 긴장), T4-F 외부 검증 위탁(anchor ② 충돌 가능). G-1 단순성 가드레일로 후순위 격하 정당화.
- **방향 미정 영역**: T2-D 3-way 합의의 Phase 0 진입 여부(Phase 0 = Claude-only, anchor ⑤ 적용 부재 — Phase 1+ 후보로 정합).

## §5.4 미결정 5건 (U-1~U-5) — 다음 라운드 사용자 결정 또는 능동 추정 박제 대상

| ID | 미결정 사실 | 영향 |
|---|---|---|
| **U-1** | ★ 4 키워드 단언 슬롯의 물리적 위치 (영수증 / 게이트 / 첫 질문 직전 / 다중 위치) | B-Map-10 닫힘 경로 결정 |
| **U-2** | Phase 0 빌드 진입 메커니즘 BM8-α/β/γ/δ/ε 중 채택안 | §0.5 (b)~(c) 자동성 PASS 여부 |
| **U-3** | sub-agent 수 (T5 G-4 ≤5 임계 vs T2 6 후보 + 기존 3 = 9 후보) — 통합 vs 분리 | NFR-3 즉답성 + 디버깅 단순성 |
| **U-4** | 3-way model agreement Phase 0 진입 여부 (Q-ω-A·J 의존) | NFR-2 환각 봉쇄 + R-9 (g) 폴백 정합 |
| **U-5** | 부록 분량 임계값 N (1.5 vs 1.0 vs 1.2배) + 외부화 트리거 | M-Map-3 닫힘 |

## §5.5 U-1~U-5 의존 순서 후보 (2차 성찰 권고-6 신규)

> **본 §5.5의 위치**: 2차 성찰 §B.4 "U-1~U-5 의존 순서 누락" 박제. 본 §5.5는 *닫음 순서 후보*이며 *최종 채택은 후속 라운드 사용자 단언 또는 능동 추정 박제*.

### §5.5.1 의존 그래프 후보

```
Order-1: U-2 (BM8 진입 메커니즘 채택)
            ↓ (BM8-α 영수증 채택 시 단언 슬롯 위치 자연 도출 가능)
Order-2: U-1 (★ 4 키워드 단언 슬롯 위치)
            ↓ (단언 영역 결정 후 NFR-2 임계 검증 가능)
Order-3: U-4 (3-way model agreement Phase 0 진입 여부)
            ↓ (Phase 0 sub-agent 부담 결정 후 G-4 임계 정합)
Order-4: U-3 (sub-agent 수 — 통합 vs 분리)
            ↓ (Phase 0 빌드 산출물 분량 결정 후 부록 임계 박제 가능)
Order-5: U-5 (부록 분량 임계값 N)
```

### §5.5.2 의존 순서 박제 표

| Order ID | 닫을 미결정 | 전제 의존 | 닫음 시 자연 도출 | 위반 시 위험 |
|---|---|---|---|---|
| **Order-1** | U-2 BM8 채택 | 없음 (시작점) | U-1 단언 슬롯 위치 후보 자연 좁힘 (예: BM8-α/β 채택 시 영수증 빨간 칸 우선) | 진입 메커니즘 부재 → workflow.md 진입 차단 |
| **Order-2** | U-1 ★ 단언 슬롯 위치 | Order-1 | T4-C audit 영역 schema (i)·(ii)·(iii) 옵션 좁힘 + B-Map-10 닫힘 경로 결정 | §1.3.3 audit 영역 정의 불가 |
| **Order-3** | U-4 3-way Phase 0 진입 | Order-1·2 (Phase 0 sub-agent 자원 한정) | T2-D 4 옵션 중 채택 좁힘 + NFR-2 2차 차단 80% 작동 가능 여부 결정 | NFR-2 작동 미정 |
| **Order-4** | U-3 sub-agent 수 | Order-3 (3-way 진입 시 sub-agent 부담 추가) | G-4 ≤ 5 임계 정합 PASS·FAIL 판정 + G-9.1 통합 vs 분리 결정 | NFR-3 즉답성 산술 위반 |
| **Order-5** | U-5 부록 분량 임계 | Order-4 (workflow.md 분량 추정 가능) | M-Map-3 임계 자체 박제 | M-Map-3 미해소 (round-05+ 트리거 의존) |

### §5.5.3 의존 순서 *역방향* 가능성

- **역방향 1**: Order-2(U-1) 사용자 직접 단언 우선 시 Order-1(U-2) 채택 후보가 좁아짐 — *역의존* 가능. 회의 결과는 이 역방향을 *명시 박제하지 않음*.
- **역방향 2**: Order-4(U-3) sub-agent 통합/분리 결정 시 Order-3(U-4) 3-way 진입 가능 자원 임계 결정 — 역의존 가능.

### §5.5.4 권장 진입 후보

- **권장-α (위 Order-1~5 순차)**: 의존 그래프대로 진행. 자연 도출이 많아 사용자 단언 부담 최소.
- **권장-β (Order-2 + Order-1 병렬)**: 사용자가 BM8 채택과 단언 슬롯 위치를 *함께* 단언. NFR-7 ≤10회 임계 정합 가능.
- **권장-γ (시스템 능동 추정 박제 일괄)**: §1.3.2 능동 추정 박제 모드로 5건 모두 *시스템이 추정* + 사용자 부정 시 변경. anchor ④ 코드 무능 정합 강제.

### §5.5.5 ★ 제1 목적 연결

- 의존 순서 박제는 *workflow.md 진입 차단 해소*의 직접 경로.
- ★ 5요소 직접 코어 8 항목(§3.0.1) 중 T1-B·T2-A·T4-A·T4-B·T4-C는 Order-2(U-1) 결정 후에 *완전 박제 가능* — 의존 순서가 직접 코어 작동의 전제.
- **로컬 실행 적합성**: [LOCAL-OK] (의존 순서 자체).
- **출처**: 2차 성찰 권고-6.

---

# §6 저장 품질 검증 (1·2·3층위 결과 박제)

## §6.1 1층위 — 저장되지 않은 아이디어 (회의 산출 ↔ 본 파일 매핑)

- **저장 누락 0건** ✅. T1 5 + BM8 5 + AD 3 + 진행보고 4 + 코퍼스 3 + T2 6 + 9단계 분배 11행 + 5행동 매핑 + 3-way 4 + T3 6 + storage 5자산 + 즉답성 (a)(b)(c) + 폴백 4 + T4 6 + 단언 거버넌스 (i)(ii)(iii)(iv) 12옵션 + 외부 검증 trade-off 9 + 다층 매핑 5단계 + 통합 3옵션 + T5 G-1~G-7 7가드 + G-9.1~9.4 4축소 + ★ 임계 점검 + 부록 임계 + ★-외 유혹 점검 — 모두 §3.1~§3.5에 박제.
- 출처(회의 teammate ID) 100% 부착 ✅.

## §6.2 2층위 — 이후 성찰이 들어왔을 때 구조 흔들리는 지점

| 흔들림 후보 | 사실 | 본 파일 박제 후 위험 | 처리 |
|---|---|---|---|
| **W-1** 5 teammate 분담이 *일부 영역 누락* | 예: 페르소나(P1) 한정 영역·FR-A2 외부 클라이언트 SOP 자문 영역(영-1)·번역 프로토콜(@translator) 본격 흡수 부재 | 이후 성찰에서 *6번째 축* 추가 시 §3에 §3.6 신규 행 추가 의무 | 다음 라운드 — 누락 축 식별 후 §3.6 신규 |
| **W-2** ID 시스템 (T1-A~E·BM8-α~ε·AD-1~3·O1~O4·G-1~G-7·U-1~U-5)의 *충돌 가능성* | 이후 라운드에서 새 후보(T6~)·새 옵션 추가 시 ID 중복 위험 | notation 강제 박제로 해소 ✅. 단, 새 ID 추가 시 frontmatter notation 갱신 의무 | 다음 라운드 진입 시 frontmatter 자동 갱신 |
| **W-3** ★ 4 키워드 단언 슬롯 위치(§4)가 *4 후보로만 박제* | 추가 위치 후보가 발견되면 §4 표에 행 추가 필요 | §4를 *후보 보존* 영역으로 명시 박제 | 미결정 U-1로 이어짐 — 다음 라운드 |
| **W-4** 미결정 U-1~U-5 *5건 한정* | 이후 라운드에서 새 미결정 발견 시 §5.4 표 행 추가 | §5.4를 *진행 박제*로 명시 (N4-식 통합) | 다음 라운드 — U-6+ 신규 |
| **W-5** anchor 8 발동 임계 (★ 확정 훼손 신규 발견 시) | 본 파일이 PRD 4차 anchor 8 정합으로 박제됐으나 5차+ 성찰에서 신규 ★ 확정 훼손 발견 시 본 파일 *본문 침범* 정당화 절차 부재 | frontmatter `absolute-anchors-applied`에 anchor 8 명시로 부분 해소. 5차 성찰 시 갱신 의무 | 다음 라운드 |

## §6.3 3층위 — 저장이 놓친 메타데이터 (역방향)

| 누락 후보 | 본질 영향 | 처리 |
|---|---|---|
| **M-1** 회의 *시간 분포* (각 teammate별 회의 소요 시간) | 약함 — 토큰·시간 무시(절대 기준 ①)이므로 분량 무관 | 미저장 정당 |
| **M-2** 각 teammate의 *내부 자기 점검 결과* (예: T2의 6개 후보 중 자체 우선순위) | 중간 — 단정 회피 정신 정합으로 *자체 우선순위* 박제는 의도적 회피. 대신 *후보 보존*만 박제 | 미저장 정당 (anchor 7 정합) |
| **M-3** 각 teammate의 *참조 파일 정확한 인용* (PRD 줄 번호·노하우 ID 직접 인용) | 중간 — 본 파일 §3 각 아이디어 트레이드오프에 부분 인용됨. 완전 인용은 부록 분량 폭증 위험 | 다음 라운드 — 필요 시 §B 신규 *cross-ref 색인* 부록 |
| **M-4** *회의 자체의 적대적 성찰* (회의 결과를 누군가가 공격한다면) | 중간 — 본 파일이 *1차 회의 결과 박제*이며 *적대적 성찰은 후속 라운드 책임* | 다음 라운드 — 5차+ 성찰 |
| **M-5** *prd.md 본문 의미와 본 파일의 cross-ref 자기 점검* (본 파일 박제가 PRD 본문 의미를 *반전적으로 해석*하지 않았는지) | 중간 — V-N verbatim 정합 박제(§1)로 부분 해소. 완전 검증은 다음 라운드 | 다음 라운드 — 자기 점검 보고 |
| **M-6** workflow-idea.md *분량 임계 자기 점검* | 약함 — G-3 가드레일 적용 시 본 파일 자신이 미래 workflow.md의 ~80%로 본문화될 수 있음. 본 파일은 *자체로 작업 산출물*이므로 임계 미적용 정합 | 미저장 정당 |

---

# §7 self-disclose

## §7.1 본 박제본의 한계

- **본 파일은 *1차 회의 결과 박제* — 확정 설계 0건**. 어느 후보·옵션·매트릭스 행도 *최종 채택*이 아니다.
- **★ 4 키워드 임계 시스템 추정 0건** ✓ — V-5/6/7/8 적용 제외 영역(§1.3.1) 절대 정합. 모든 후보가 *사용자 직접 단언 슬롯*을 별도 박제.
- **anchor ② 외부 송출 ZERO 정합** ✓ — T1-E 자동 다운로드, T4-F 외부 위탁, T2-D 3-way 합의 3 영역에 정합 검증 필요 명시. T3-D ESF는 클라우드 BLOCKED.
- **anchor ④ 코드 무능 정합** ✓ — 모든 아이디어가 사용자 자연어 ≤10회·코드 0줄 임계 자기 점검 대상.
- **anchor 7 (역추적 vs 본문 침범 분리)**: 본 파일은 *닫힘 경로 후보*만 박제, *닫는 방법*은 박제하지 않음 ✓.
- **anchor 8 (적대적 방어 우선)**: PRD ★ 확정 훼손 3건 영역(NFR-9 가-7·§1.3.3·SC-6.3 trilemma)에 대한 후보가 §3.3 T3-A·B·D·§3.4 T4-C·F에 모두 박제 ✓.

## §7.2 다음 라운드 진입 안내

본 파일 사용자 검토 후 가능한 진로:

- **(α) U-1~U-5 5 미결정에 대해 시스템 능동 추정 박제 적용** — 사용자 부정 시 변경.
- **(β) U-1~U-5 사용자 직접 단언 후 본 파일에 갱신 박제** — 단언 audit log 별도 영역(T4-C 정합).
- **(γ) 5차+ 적대적 성찰 라운드 (회의 결과에 대한 Agent A·B·C 공격)** — anchor 8 발동 시 본 파일 *본문 박제* 정당화 절차 박제.
- **(δ) 6번째 회의 축 추가 (예: 페르소나 P1·번역 @translator·FR-A2 영-1 등)** — §3.6 신규.
- **(ε) workflow.md 본문 작성 진입** — U-1~U-5 결정 후 별도 단계.

## §7.3 본 파일과 prd.md의 정합 자기 점검

- ★ verbatim 박제 ✓ (한 글자 변경 없음).
- V-1~V-10 분해 정합 ✓ (PRD §0.1·C.6.1 직접 차용).
- absolute-anchors-applied 8 anchor 모두 정합 ✓.
- prd.md 본문 변경 0건 ✓ (본 파일 작성으로 prd.md는 건드리지 않음).
- workflow.md 본문 작성 0건 ✓.

## §7.4 2차 성찰 반영 자기 점검 (권고 6건 처리 결과)

| 권고 ID | 권고 사실 | 본 반영본 위치 | 상태 |
|---|---|---|---|
| **권고 1** | U-1·U-2·U-4 능동 추정 박제 라운드 우선 (필수·차단 해소) | §5.5 Order-1~3 의존 순서 박제 + §5.5.4 권장-γ 일괄 능동 추정 후보 | ⏸️ 후속 라운드 작업 — 본 턴은 *후보 박제*만 |
| **권고 2** | T6 도메인 분배 축 추가 (사용자 목적 1 4영역) | **§3.6 T6 신규** | ✅ 후보 박제 |
| **권고 3** | 누락 9 항목 보강 (차단 영향 4건 우선) | **§3.7 N-Patch-1~9 + N-Patch-Priority-1~4 신규** | ✅ |
| **권고 4** | ★ 매핑 강도 분류 (직접 8 / 매개 11 / 약 6) | **§3.0 신규** | ✅ |
| **권고 5** | 위협 영역 가드레일 H-1·H-2·H-3 (T2-F·T1-D·T2-C) | **§3.8 신규** | ✅ |
| **권고 6** | U-1~U-5 의존 순서 | **§5.5 Order-1~5 신규** | ✅ |

**반영률**: 권고 6건 중 5건 본문 박제 (§3.0·§3.6·§3.7·§3.8·§5.5) + 권고 1은 후속 라운드 *후보* 박제 — 실질 6/6 = 100% ✅.

> **3차 치명 성찰 R-8 자기 평가 정직화**: 위 "100% 반영"은 *후보 박제 단계* 한정 — 권고 1 (U-1~5 능동 추정 박제) + N-Patch-Priority-1·4 (4영역 분배·시나리오 18건 직접 인용) + N-Patch-Priority-2 (가-2 abstain T4-A 확장) 3건은 *실질 차단 해소 0* (다음 라운드 위임 박제만). **차단 해소는 2-단계 진행** (본 박제본 = 후보 박제 / 다음 라운드 = 닫음). 3차 §3.9 D-1~5 + §3.11 J-4 + §3.14 M-Patch-3 후보 박제로 차단 *인식·매트릭스 사전 박제*까지 부분 보강 — 실질 닫음은 후속 라운드.

## §7.5 본 반영본의 일관성 자기 점검

- **본 반영은 anchor ① 품질 절대우선 적용으로 본문 변경 정당화** — *★ 직접 코어 검증·차단 해소·누락 보강·가드레일·의존 순서* 5 영역 모두 제1 목적 정합 직접 강화.
- **본 반영본은 *확정 설계 0건* 정합 유지** — §3.0 분류·§3.6 T6 후보·§3.7 누락 보강 후보·§3.8 가드레일·§5.5 의존 순서 모두 *후보·가설·옵션 매트릭스* 형식 보존.
- **로컬 실행 태그 유지** ✓ — 모든 신규 박제에 [LOCAL-*] 태그 부착 100%.
- **상충·미결정 블럭 유지** ✓ — §5.1·5.2·5.3·5.4 변경 0건. §5.5 신규 추가만.
- **forbidden 정합** ✓ — 확정 단정 / workflow.md 본문 작성 / ★ 4 키워드 임계 시스템 추정 / LOCAL-* 태그 누락 모두 0건.

## §7.6 3차 치명적 결함 성찰 반영 자기 점검 (치명 4 / 위험 11 처리 결과)

| 성찰 ID | 사실 | 본 반영본 위치 | 상태 |
|---|---|---|---|
| **C-1** 도메인 본질 박제 0건 | §3.9 D-1~5 후보 박제 (T6 본격 회의 별도 라운드 진입 전제) | **§3.9 신규** | ⏸️ 후보 박제 / 닫음은 T6 회의 라운드 |
| **C-2** V-7 deep-link 메커니즘 박제 0건 | §3.10 L-1~4 후보 박제 (기술 채택은 workflow.md) | **§3.10 신규** | ✅ 후보 박제 |
| **C-3** NFR-2 합의 판정자 trilemma 위반 | §3.11 J-1~4 격리 메커니즘 후보 박제 | **§3.11 신규** | ✅ 후보 박제 |
| **C-4** 4영역 박제 사실상 0 | §3.9 D-1·5 4영역 매트릭스·답변 차이 본질 후보 박제 | **§3.9 통합** | ⏸️ C-1과 동일 — T6 라운드 의존 |
| **R-1** 단언 부재 시 동작 박제 0 | §3.12 S-1-α/β/γ 후보 박제 | **§3.12 신규** | ✅ |
| **R-2** T2-A V-3 측정 메커니즘 부재 | §3.14 M-Patch-1-α/β/γ 후보 박제 | **§3.14 신규** | ✅ |
| **R-3** 다국어 vs verbatim 100% 충돌 | §3.12 S-2-α/β/γ 후보 박제 | **§3.12** | ✅ |
| **R-4** 자연어 ≤10회 산술 검증 부재 | §3.13 A-1 산술 분해 + α/β/γ 후보 박제 | **§3.13 신규** | ✅ |
| **R-5** T2-D CLI 가용성 사전 검증 부재 | §3.13 A-2 T1-C 9가정 확장 후보 박제 | **§3.13** | ✅ |
| **R-6** T1-E v2 변경 메커니즘 부재 | §3.14 M-Patch-2-α/β/γ 후보 박제 | **§3.14** | ✅ |
| **R-7** 다중 위치 ALCOA+ Original 충돌 | §3.12 S-3-α/β/γ 후보 박제 | **§3.12** | ✅ |
| **R-8** N-Patch-Priority-2 실질 보강 0 | §3.14 M-Patch-3-α/β/γ + §7.4 자기 평가 정직화 | **§3.14 + §7.4 갱신** | ✅ |
| **R-9** §3.5.5 vs §3.0.2·§3.0.3 모순 | §3.14 M-Patch-4-α/β/γ 후보 박제 | **§3.14** | ✅ |
| **R-10** V-10 1인 한정 vs 외부 인스펙터 | §3.14 M-Patch-5-α/β/γ 후보 박제 | **§3.14** | ✅ |
| **R-11** Order-1 결정 주체 부재 | §3.14 M-Patch-6-α/β/γ 후보 박제 | **§3.14** | ✅ |

**반영률**: 치명 4 + 위험 11 = 15건 중 본문 후보 박제 15/15 = 100% ✅. 단, **C-1·C-4는 후속 T6 회의 라운드 *닫음 단계* 의존** — 본 박제본은 *후보 박제 단계*만 (R-8 정직화 정합).

### §7.6.1 3차 반영 후 일관성 자기 점검

- **본 반영은 anchor ① 품질 절대우선 적용으로 본문 변경 정당화** — 치명 4 + 위험 11 모두 ★ 제1 목적 또는 사용자 목적 1·2 직접 위협 영역.
- **본 반영본은 *확정 설계 0건* 정합 유지** — §3.9~§3.14 모든 박제가 *후보·trade-off·옵션 매트릭스* 형식 보존 (forbidden "X로 한다·채택" 0건).
- **로컬 실행 태그 100%** ✓ — 모든 신규 박제 (D-1~5 / L-1~4 / J-1~4 / S-1·2·3 / A-1~3 / M-Patch-1~6) [LOCAL-*] 태그 부착.
- **anchor 7 정합 (역추적 vs 본문 침범 분리)** ✓ — 모든 §3.9~§3.14가 *닫힘 경로 후보*만 박제, *닫는 방법*은 후속 라운드 위임 (특히 §3.9 T6·§3.10 workflow.md 기술 결정).
- **★ verbatim·V-N 분해·anchor 1·2·3·3b·4·5·6·7·8 정합** ✓ (§7.3 정합 박제 변경 0건).

### §7.6.2 3차 반영 후 다른 블럭 흔들림 점검 (2층위)

| 흔들림 | 사실 | 처리 |
|---|---|---|
| **§3.0 매핑 강도 갱신 의무** | 신규 D·L·J·S·A·M-Patch ID가 §3.0 25 후보 분류 외부 — 분류 갱신 미수행 | §3.0.4 *분류 변경 의무* 명시 박제 ✓ — 후속 라운드에서 갱신 |
| **G-3 부록 ≤ 본문 1.5배 임계** | 본 반영으로 본 파일 ~1100줄 추정 → prd.md(1457줄) 75% — 임계 내 ✓ | 본 파일은 *작업 산출물*로 G-3 미적용 정합(§6.3 M-6) |
| **G-4 sub-agent 수 ≤5 임계** | J-2 (@reviewer-agreement) 추가 시 기존 3 + T2-A·T2-F·T1-D + J-2 = 7 가능 | §3.11.2 통합 옵션 trade-off로 단일 J-1·통합 후보 박제 ✓ |
| **G-5 hook 수 ≤3 임계** | J-3 (validate_verification.py 패턴) 추가 시 4 가능 | 후속 라운드 sub-agent vs hook 결정 위임 |
| **§4 ★ 단언 슬롯 4 위치와 S-3 충돌** | S-3-α "단일 위치 한정" 채택 시 §4 "다중 위치" 옵션 비채택 | U-1 결정 라운드에서 통합 갱신 의무 |
| **NFR-7 산술 11-15+회 위반 가능** | A-1 산술이 *현 박제본 대비* 11-15회 → 임계 위반 가능 | A-1-α·β·γ trade-off로 처리 위임 ✓ |
| **§5.4·§5.5 미결정 U-1~5 갱신 의무** | 3차 신규 박제가 U-1·U-4 결정 후보 좁힘 (S-3·J-1·A-2) | U-1~5 결정 라운드에서 §5.4·§5.5 갱신 |

### §7.6.3 3차 반영이 놓친 것 (3층위 — 역방향)

| 누락 후보 | 본질 영향 | 처리 |
|---|---|---|
| **MN-1** §3.9 D-1~5 *세부 시나리오 본문 박제* (시나리오 18건 verbatim 인용) | 중간 — 본 §3.9는 *매트릭스 후보* 박제만, verbatim 인용은 T6 라운드 의존 | T6 회의 라운드 위임 |
| **MN-2** L-1~4 *기술 trade-off 산술 점검* (예: Skim deep-link 호환성 PDF 비율) | 중간 — 본 §3.10은 *옵션 매트릭스*만, 정량 측정 없음 | workflow.md 진입 시 PoC 측정 |
| **MN-3** J-1·J-2·J-3·J-4 *통합 산술* (지연 + sub-agent 부담 + hook 부담 + NFR-3 즉답성) | 중간 — NFR-3 즉답성 영향 산술 미수행 | Order-3 (U-4) 결정 라운드 통합 |
| **MN-4** S-1·S-2·S-3 *조합 후보* (예: S-1-α + S-2-α + S-3-α 통합) | 중간 — 개별 옵션만, 조합 매트릭스 미박제 | **§3.16.3.1 Phase 0 단일 대표 조합으로 부분 해소 (4차)** |
| **MN-5** §3.13 A-1 산술의 *세션·운영 phase별 분해* (Phase 0 vs Phase 1+ vs longitudinal) | 약함 — phase 단위 분해 부재 | 다음 라운드 — phase별 NFR-7 임계 박제 |
| **MN-6** 신규 ID 시스템 (D·L·J·S·A·M-Patch) *cross-ref 색인* 부록 | 약함 — frontmatter notation 박제로 부분 해소 | **§B 부록 신규 박제로 해소 (4차 K-12)** |

---

## §7.7 4차 적대적 성찰 반영 자기 점검 (방어 불가 15 / 누락 6 처리 결과 — 4차 신규)

> **본 §7.7의 위치**: 4차 적대적 성찰(3 에이전트 A·B·C 공격 + 누락 감사) 결과 K-1~15·O-1~6 권장 조치 박제 결과 자기 점검. M-4 (회의 자체의 적대적 성찰) 본 라운드 진행 사실 박제 (4차 누락 O-6 정합).

### §7.7.1 방어 불가 15건 처리 결과

| ID | 공격 사실 | 본 4차 반영본 위치 | 상태 |
|---|---|---|---|
| **K-1 (A-1)** SOT 동시 쓰기 직렬화 부재 | Q-1-α/β/γ 후보 + Q-1-β 권장 | **§3.15.1 신규** | ✅ 권장 박제 |
| **K-2 (A-2)** J-2 sub-agent 재귀 종료 부재 | Q-2-α/β/γ + Q-2-β 권장 + J-2-d-α/β/γ 박제 | **§3.15.2 + §3.11.1 갱신** | ✅ |
| **K-3 (B-3)** 540+ 조합 폭증 | Z-1-α 권장 + Phase 0 단일 대표 조합 박제 | **§3.16.1·3 신규** | ✅ |
| **K-4 (C-1·C-4)** 시간 좌표 부재 | frontmatter `pending-rounds:` + `next-round-due:` 슬롯 | **frontmatter 신규** | ✅ |
| **K-5 (C-7)** 결정 주체 재귀 미결정 | M-Patch-6-default-α 기본값 권장 (재귀 종료) | **§3.14.6.1 신규** | ✅ |
| **K-6 (A-3·4·6)** 운영 실패 복구 분기 부재 | Q-3·4·5 후보 + Q-rec 권장 | **§3.15.3·4·5 신규** | ✅ |
| **K-7 (A-5·7)** BM8-γ 종료 + 9가정 시간 budget | BM8-γ-2 권장 + A-2-δ-α 권장 | **§3.13.5.3·4 + §3.15.6·7 신규** | ✅ |
| **K-8 (B-1)** §3.0 25 분류 vs G-1 6 FR 정합 | Phase 0 진입 6 후보 분리 박제 | **§3.0.5 신규** | ✅ |
| **K-9 (B-2·7)** M-Patch·S·J 수렴 권장 박제 의무 | Z-3-1~10 권장 박제 + §3.16.3.1 Phase 0 단일 대표 조합 통합 | **§3.16.4·3 신규** | ✅ |
| **K-10 (B-5)** G-9.1~4 vs 원본 비교 매트릭스 | GC-1~4 비교 + 권장 박제 | **§3.5.6 신규** | ✅ |
| **K-11 (C-2)** Skim 환경 변동 가설 | EV-1~5 환경 변동 + 항구 작동 후보 | **§3.10.3 신규** | ✅ |
| **K-12 (C-3)** notation 30+ ID 글로사리 부재 | §B 부록 글로사리 박제 | **§B 신규** | ✅ |
| **K-13 (C-5)** T2-F·T4-D 처리 강도 모호 | (I)·(II)·(III) 강도 라벨 박제 | **§3.0.3 갱신** | ✅ |
| **K-14 (C-6)** PRD 줄 번호 cross-ref 부재 | §B-2 cross-ref 색인 박제 | **§B 신규** | ✅ |
| **K-15 (B-4·6)** 수렴 라운드 청사진 부재 | §8 수렴 라운드 청사진 박제 | **§8 신규** | ✅ |

### §7.7.2 누락 6건 처리 결과

| ID | 누락 사실 | 본 4차 반영본 위치 | 상태 |
|---|---|---|---|
| **O-1** N-Patch-5 NFR-6 데이터 거주성 자체 점검 | N-Patch-Priority-5 격상 + 후보 박제 | **§3.7.2 갱신** | ✅ |
| **O-2** N-Patch-6 PRD R-1~R-8 본문 박제 부재 | N-Patch-Priority-6 신규 (5차 적대적 성찰 통합 후보) | **§3.7.2 갱신** | ⏸️ 후보 박제 / 5차 라운드 의존 |
| **O-3** anchor 4 11-15회 — A-1 추천 박제 | A-1-rec-α 권장 박제 | **§3.13.5.1 신규** | ✅ |
| **O-4** anchor 5 항구 작동 — A-2-γ 추천 박제 | A-2-rec-α 권장 박제 | **§3.13.5.2 신규** | ✅ |
| **O-5** 시간 좌표 슬롯 (`next-round-due:`) | frontmatter 신규 슬롯 | **frontmatter 신규** | ✅ |
| **O-6** M-4 회의 적대적 성찰 박제 | 본 4차 보고서 자체 + §7.7 자기 점검 | **§7.7 신규** | ✅ |

### §7.7.3 4차 반영률 자기 점검 (정직화 정합)

> **3차 R-8 정직화 박제 정합**: "100% 반영"은 *후보 박제 단계* 한정 — 실질 닫음은 후속 라운드.

- **방어 불가 15건**: 후보 박제 15/15 = **100%** ✅. 단, 본 박제는 *권장 후보 + Phase 0 단일 대표 조합* — 채택 단정 0건. 실질 닫음은 §8 수렴 라운드 진입 후.
- **누락 6건**: 후보 박제 5/6 = **83%** ✅ (O-2 N-Patch-Priority-6은 5차 적대적 성찰 통합 위임).
- **권장 후보 박제 영역** (4차 신규): A-1·A-2·A-2-δ·BM8-γ·M-Patch-6-default·Q-1·2·3·4·5·Z-1·Z-3·GC-1·2·3·4·§3.16.3.1 Phase 0 단일 대표 조합 17 영역 — 각 *anchor ① 품질 우선 정합* 사유 박제.

### §7.7.4 4차 반영 후 일관성 자기 점검

- **본 반영은 anchor ① 품질 절대우선 적용으로 본문 변경 정당화** — 방어 불가 15 + 누락 6 모두 ★ 제1 목적 또는 사용자 목적 1·2 직접 위협 또는 anchor 정합 위반 가능 영역.
- **본 반영본은 *확정 설계 0건* 정합 유지** — 모든 신규 박제가 *후보·trade-off·옵션 매트릭스 + 권장 후보(사유 박제)* 형식 보존 (forbidden "X로 한다·채택" 0건).
- **로컬 실행 태그 100%** ✓ — 모든 신규 박제 (Q-1~7 / Z-1~3 / EV-1~5 / GC-1~4 / 권장 후보 17 영역) [LOCAL-*] 태그 부착.
- **anchor 7 정합 (역추적 vs 본문 침범 분리)** ✓ — 모든 §3.15·3.16·8·B·7.7이 *닫힘 경로 후보 + 권장 사유*만 박제, *닫는 방법*은 후속 라운드 위임 (특히 §8 수렴 라운드).
- **★ verbatim·V-N 분해·anchor 1·2·3·3b·4·5·6·7·8 정합** ✓ (§7.3 정합 박제 변경 0건).
- **3차 R-8 정직화 정신 계승** ✓ — 본 §7.7.3에서 *반영률 후보 박제 한정* 명시 + O-2는 5차 위임 박제.

### §7.7.5 4차 반영 후 다른 블럭 흔들림 점검 (2층위)

| 흔들림 | 사실 | 처리 |
|---|---|---|
| **§3.0 25 분류 vs §3.0.5 6 후보** | 분류와 진입 후보가 *별도 박제* — 6개월 후 유지보수자 cross-ref 부담 | §3.0.5에 *25 분류 직접 cross-ref* 박제 ✓ + §B notation 글로사리 정합 |
| **G-4 sub-agent 수 ≤5** | Q-2-β (leaf only) + Phase 0 단일 대표 조합 채택 시 J-2 비채택 → **4 ≤ 5** ✅ | §3.16.3.2 자기 점검 박제 ✓ |
| **G-5 hook 수 ≤3** | Q-1-β 통합 dispatcher + Stop + SessionStart = **3 ≤ 3** ✅ | §3.16.3.2 ✓ |
| **NFR-7 산술 11-15회 → 3-5회** | A-1-rec-α + Z-1-α + M-Patch-6-default-α 통합 채택 시 NFR-7 ≤ 10 ✅ | §3.16.3.2 ✓ |
| **§3.16.3.1 단일 대표 조합 vs §3.7 N-Patch-Priority** | Priority-1·4 = T6 라운드 의존 / Priority-2·3 = M-Patch-3·J-4 흡수 / Priority-5·6 = 4차 신규 | §7.7.1·2 cross-ref ✓ |
| **§3.10.3 EV-3 머신 변경 vs T3-D ESF** | NAS·외장 HDD 마이그레이션 박제 정합 ✓ | §3.10.3.1 EV-3에 T3-D 직접 cross-ref ✓ |
| **§3.15 vs 절대 기준 2 SOT 단일 쓰기** | Q-1-β 통합 dispatcher = SOT *Orchestrator만* 정합 강화 ✓ | 정합 강화 |
| **§3.16 vs 1·2·3차 후보 매트릭스** | Phase 0 단일 대표 조합 = 1·2·3차 후보 *통합 채택 후보* | §3.16.3.1 표 직접 cross-ref ✓ |

### §7.7.6 4차 반영이 놓친 것 (3층위 — 역방향)

| 누락 후보 | 본질 영향 | 처리 |
|---|---|---|
| **MN4-1** PRD 1457줄 cross-ref 색인 *완전 박제* (V-N·FR-N·NFR-N·SC-N 줄 번호 모두) | 약함 — §B-2 *주요 cross-ref* 박제, 1457줄 모두는 G-3 임계 압박 | §B-2 *주요 cross-ref + 차수별 추가* 형식 박제 |
| **MN4-2** §3.16.3.1 단일 대표 조합 *NFR-3 즉답성 산술* (60-120s wall-clock 분해) | 중간 — workflow.md 진입 시 PoC 측정 의존 | workflow.md 진입 시 PoC 측정 + N4-25 timeout budget 정합 |
| **MN4-3** Q-1·2·3·4·5 *통합 부담 산술* (Orchestrator queue + leaf sub-agent + checksum + jitter retry 누적) | 중간 — NFR-3 영향 산술 미수행 | §8 수렴 라운드 통합 산술 박제 의무 |
| **MN4-4** §3.10.3 EV-1~5 환경 변동 *발생 빈도 추정* | 약함 — 발생 빈도는 사용자 환경 의존 | 5차 적대적 성찰 또는 longitudinal 운영 데이터 기반 박제 |
| **MN4-5** notation 글로사리(§B-1) *알파벳 순*인지 *생성 시점 순*인지 결정 박제 | 약함 — 6개월 후 유지보수자 가독성 | §B-1 *생성 시점 순 + ID prefix 알파벳 보조 색인* 형식 권장 |
| **MN4-6** 4차 권장 후보 17 영역의 *5차 적대적 성찰* 진입 의무 | 중간 — 4차 권장이 또다시 적대적 성찰 대상 | 5차 적대적 성찰 라운드 (R-Adversarial-5) 진입 의무 박제 |

---

## §7.8 5차 감사 반영 자기 점검 (부분 4 + 잠재 누락 5 + 3층위 사각 4 처리 결과 — 5차 신규)

> **본 §7.8의 위치**: 5차 감사 보고서 (지금까지 내려진 모든 요구·권장 조치 전수 점검) 결과 박제. 부분 반영 4건(B.1.1~4) + 잠재 누락 5건(B.2.1~5) + 3층위 사각 4건 처리 결과 자기 점검. 본 §7.8은 *반영 사실 박제 + 정직화 정신 계승*.
>
> **3차 R-8 + 4차 §7.7.3 정직화 정신 계승**: "100% 반영"은 *후보 박제 단계* 한정 — 실질 닫음은 후속 라운드.

### §7.8.1 부분 반영 정직화 4건 처리 결과 (B.1.1~4)

> **B.1 영역의 본질**: 이미 §7.4·§7.6·§7.7.3에서 정직화 박제됨 — *후보 박제 / 후속 라운드 위임* 명시. 본 §7.8.1은 *5차 감사에서 재확인된 사실*을 박제 (반영 형식 한정 — 본문 갱신 0).

| ID | 사실 (5차 감사 B.1) | 4차까지 박제 위치 | 5차 추가 박제 | 상태 |
|---|---|---|---|---|
| **B.1.1** 권고 1 (U-1·2·4 능동 추정) — 후속 라운드 위임 | §5.5 + §7.4 정직화 박제 | 본 §7.8.1 + §8.1.2 G8-2-(b) 정합 박제 | ⏸️ R-Order 라운드 위임 (§8.2.1 순서 2) |
| **B.1.2** C-1·C-4 도메인·4영역 — T6 라운드 의존 | §3.9 + §7.6 정직화 박제 | 본 §7.8.1 + §8.1.2 G8-2-(a) 정합 박제 | ⏸️ R-T6 라운드 위임 (§8.2.1 순서 1) |
| **B.1.3** N-Patch-Priority-2·3 — 차단 보강 후보만 | §3.14.3 M-Patch-3 + §3.11.1 J-4 + §7.4 정직화 | 본 §7.8.1 + §8.1.3 G8-3-(b) 정합 박제 | ⏸️ R-Convergence 라운드 위임 (§8.2.1 순서 3) |
| **B.1.4** N-Patch-Priority-6 (PRD R-1~8) — 5차 위임 | §3.7.2 격상 + §7.7.2 O-2 박제 | 본 §7.8.1 + §8.1.3 G8-3-(a) 정합 박제 | ⏸️ R-Adversarial-5 라운드 위임 (§8.2.1 순서 4) |

> **5차 추가 박제 본질**: B.1 4건은 *4차까지 정직화 박제 사실 자체*가 본 5차 감사에서 *명시 식별*됨 — anchor ⑦ "역추적 vs 본문 침범 분리" 정합 (본문 침범 0건 / 박제 사실 자체는 명시).

### §7.8.2 잠재 누락 5건 처리 결과 (B.2.1~5)

> **B.2 영역의 본질**: 4차까지 *직접 박제 부재* (§7.7.6 MN4-1~6에 부분 식별만) — 본 5차에서 *§3.17 신규 §으로 본문 후보 박제*. 모든 후보에 *권장 + 사유 박제*.

| ID | 사실 (5차 감사 B.2) | 본 5차 반영본 위치 | 권장 후보 | 상태 |
|---|---|---|---|---|
| **B.2.1** anchor 6 V-10 능동 자기 점검 부재 | **§3.17.1 V10-Audit-α/β/γ + V10-Audit-rec 권장** | V10-Audit-α (audit log + 자동 알림) | ✅ 후보 박제 |
| **B.2.2** P1 (정확도 데이터 정제) 직접 박제 부재 | **§3.17.2 P1-Patch-α/β/γ + P1-Patch-rec 권장** | P1-Patch-α + Q-1-β 통합 dispatcher 흡수 | ✅ |
| **B.2.3** P4 (질문 ≤4·각 ≤3) 임계 직접 매핑 부재 | **§3.17.3 P4-Patch-α/β/γ + P4-Patch-rec 권장** | P4-Patch-α + γ 통합 (영수증 형식 + 모호함 0건) | ✅ |
| **B.2.4** §4 ★ 단언 슬롯 위치 권장 0 | **§3.17.4 S4-rec-α/β/γ + S4-rec-final 권장** | S4-rec-α (영수증 빨간 칸 — BM8-α + S-3-α 정합) | ✅ |
| **B.2.5** NFR-3 즉답성 통합 산술 부재 | **§3.17.5 N3-Math 분해 산술 + α/β/γ + N3-Math-rec 권장** | N3-Math-α (병렬 + RCS + 조건부 단축) | ✅ |

### §7.8.3 3층위 사각 4건 처리 결과

> **5차 감사 C.3 (역방향 점검)에서 식별된 *본 감사 자체의 사각 4건* 박제**.

| 사각 ID | 사실 | 본 5차 반영 |
|---|---|---|
| **사각-1** cross-ref 정합 자동 검증 부재 (PRD 1457줄 모두) | §B.2 *주요 cross-ref 한정* — 1457줄 자동 drift 검증 부재 | §B.2.4 갱신 의무 박제 + 본 §7.8.3 *사각 명시* (5차 R-Adversarial-5 또는 PoC 측정 의존) |
| **사각-2** 층위 간 우선순위 명시 정의 부재 | "후보 박제 / 권장 박제 / 기본값 박제" 다층 형식 통합 정의 부재 | 본 §7.8.3 *층위 우선순위 박제* — **§3.16.3.1 단일 대표 조합 = 최상위** / **§3.17 5차 직접 박제 = 동위 (B.2 잠재 누락 닫음)** / 후보 매트릭스 = 차위. forbidden 정합 (단정 아님 — 우선순위 박제만) |
| **사각-3** 외부 보고서 1:1 verbatim 비교 미수행 | context-snapshots/sessions/ 20+ 세션 archive와 본 박제본 1:1 verbatim 비교 0 | 본 §7.8.3 사각 명시 + R-Adversarial-5 진입 시 의무 박제 (외부 archive 정합 자기 점검) |
| **사각-4** 시점 추정 부재 (`next-round-due:` 비어 있음) | frontmatter 슬롯 비어 있는 게 *의도된 박제* (default = 시스템 능동 추정 우선) | 본 §7.8.3 사각 명시 + frontmatter default 동작 정합 박제 (anchor ④ 정합) |

### §7.8.4 5차 반영률 자기 점검 (정직화 정합)

> **3차 R-8 + 4차 §7.7.3 정직화 박제 정합**: "100% 반영"은 *후보 박제 단계* 한정.

- **부분 반영 4건 (B.1.1~4)**: 정직화 박제 4/4 = **100%** ✅. 단, 본 5차 추가 박제는 *재확인 + cross-ref 보강*만 — 실질 닫음은 후속 라운드 R-Order·R-T6·R-Convergence·R-Adversarial-5 의존.
- **잠재 누락 5건 (B.2.1~5)**: 본문 후보 박제 5/5 = **100%** ✅. 단, *권장 + 사유 박제* — 채택 단정 0건. 실질 닫음은 §8 수렴 라운드.
- **3층위 사각 4건**: 사각 명시 4/4 = **100%** ✅. 단, *닫음 의무*는 R-Adversarial-5 또는 PoC 측정 의존.
- **권장 후보 박제 5차 신규 영역**: V10-Audit·P1-Patch·P4-Patch·S4-rec·N3-Math 5 영역 + 층위 우선순위 1 영역 = **6 영역** — 각 *anchor ① 품질 우선 정합* 사유 박제.

### §7.8.5 5차 반영 후 일관성 자기 점검

- **본 반영은 anchor ① 품질 절대우선 적용으로 본문 변경 정당화** — B.1·B.2·사각 모두 ★ 제1 목적 또는 사용자 목적 1·2 직접 위협 또는 anchor 정합 위반 가능 영역.
- **본 반영본은 *확정 설계 0건* 정합 유지** — 모든 신규 박제 (§3.17 V10-Audit·P1-Patch·P4-Patch·S4-rec·N3-Math + 본 §7.8) *후보·trade-off·옵션 매트릭스 + 권장 후보(사유 박제)* 형식 보존 (forbidden "X로 한다·채택" 0건).
- **로컬 실행 태그 100%** ✓ — 모든 5차 신규 박제에 [LOCAL-*] 태그 부착.
- **anchor 7 정합 (역추적 vs 본문 침범 분리)** ✓ — 모든 §3.17·§7.8이 *닫힘 경로 후보 + 권장 사유*만 박제, *닫는 방법*은 후속 라운드 위임.
- **★ verbatim·V-N 분해·anchor 1·2·3·3b·4·5·6·7·8 정합** ✓ (§7.3 정합 박제 변경 0건 + §1 V-1~V-10 verbatim 0 변경).
- **3차 R-8 + 4차 §7.7.3 정직화 정신 계승** ✓ — 본 §7.8.4에서 *반영률 후보 박제 한정* 명시 + B.1 4건은 후속 라운드 위임 박제.

### §7.8.6 5차 반영 후 다른 블럭 흔들림 점검 (2층위)

| 흔들림 | 사실 | 처리 |
|---|---|---|
| **§3.16.3.1 단일 대표 조합 vs §3.17 5차 신규** | §3.16.3.1 표에 §4 단언 슬롯 위치 행 부재 → §3.17.4.1에서 *S4-rec-α + BM8-α + S-3-α 자연 통합* 박제 | §3.17.4.1 cross-ref 박제 ✓ — 4차 박제 변경 0건 (anchor 7 정합) |
| **G-4 sub-agent 수 ≤5** | V10-Audit + P1-Patch + P4-Patch는 *기존 hook·skill 흡수* (§3.17.2 P1-Patch-rec Q-1-β 통합 dispatcher 흡수) → **4 ≤ 5** ✅ 유지 | §7.8.6 ✓ |
| **G-5 hook 수 ≤3** | P1-Patch가 Q-1-β 통합 dispatcher 흡수 → **3 ≤ 3** ✅ 유지 | §7.8.6 ✓ |
| **NFR-7 산술 (P4 통합)** | A-1-rec-α + Z-1-α + M-Patch-6-default-α + **P4-Patch-rec (≤4)** 통합 채택 시 NFR-7 ≤ 10 + P4 ≤ 4 ✅ | §3.17.3.1 산술 박제 ✓ |
| **V10-Audit-α audit log vs T4-C 별도 영역 audit log** | 두 영역 분리 의무 — V10-Audit-α = *접근 audit* / T4-C = *★ 단언 audit* | §3.17.1 박제로 분리 명시 ✓ |
| **P1-Patch vs anchor ② 검증** | P1-Patch-α PreToolUse hook으로 외부 송출 0건 강제 → anchor ② 정합 강화 | §7.5 anchor ② "✓" 강화 |
| **N3-Math Phase 1 임계 위반 가능 vs §5.2-(2) 위협** | §5.2-(2) "NFR-3 즉답성 vs 다층 호출 누적 비용" 위협이 본 §3.17.5.1 산술로 *정량 박제* — 위협 사실 강화 | §5.2 위협 박제 강화 (변경 0건 / cross-ref) |

### §7.8.7 5차 반영이 놓친 것 (3층위 — 역방향)

| 누락 후보 | 본질 영향 | 처리 |
|---|---|---|
| **MN5-1** V10-Audit-α audit log *7년 보존 의무* (FR-8 정합) | 약함 — T0 절대불변 정합으로 자연 흡수 가능 | T3-A SLTP T0 정합 박제 의무 (R-Adversarial-5 위임) |
| **MN5-2** P1-Patch-α 정제 *대상 데이터 정의* (코퍼스 본문 vs 메타데이터 vs 프롬프트 경계) | 중간 — 경계 정의 부재 시 P1 *부분 작동* 가능 | workflow.md 진입 시 정제 schema 박제 의무 |
| **MN5-3** P4-Patch *모호함 판정 메커니즘* (시스템 자기 평가 회로 회피) | 중간 — γ "모호함 없으면 질문 0건" 채택 시 J-1 결정적 산식 의존 가능 | §3.11 J-1 cross-ref 박제 의무 (R-Adversarial-5 위임) |
| **MN5-4** S4-rec-α 영수증 빨간 칸 *NFR-7 영수증 1회 흡수 검증* | 약함 — §3.17.4 표에 "NFR-7 +0" 박제, *실 측정은 PoC* | workflow.md 진입 시 PoC 측정 |
| **MN5-5** N3-Math Phase 1 임계 *측정 자동화 메커니즘* (T3-C LBSA 정합) | 중간 — 측정 자동화 없으면 N3-Math-α 발동 시점 미정 | T3-C LBSA 직접 cross-ref + R-Convergence 라운드 의무 |
| **MN5-6** 3층위 사각-2 *층위 우선순위 박제*가 또다시 *우선순위의 우선순위 재귀* 가능성 | 약함 — 박제 자체로 재귀 종료 (4차 K-5 정신 계승) | §7.8.3 사각-2 박제로 재귀 종료 ✓ |
| **MN5-7** 본 5차 박제 자체의 *6차 적대적 성찰* 진입 의무 | 중간 — 5차 권장이 또다시 적대적 성찰 대상 | R-Adversarial-5 (4차 잔존) + R-Adversarial-6 (5차 권장 점검) 진입 의무 박제 |

---

# §8 수렴 라운드 청사진 (4차 위험 K-15 신규)

> **본 §8의 위치**: 4차 적대적 성찰 B-4·B-6 (§3.9~§3.16 모두 *후보 박제*, 수렴·채택·배제 라운드 0건) + K-15 (workflow.md 진입 게이트 박제 부재) 닫음 후보 박제. *수렴 라운드 = 후보를 단일 채택으로 좁히는 라운드*. 본 §8은 *청사진 + 진입 게이트 + Phase 매핑* 박제 — *수렴 자체는 후속 라운드 진행*.
>
> **anchor 7 정합 + forbidden 정합**: 본 §8은 *후속 라운드 청사진*만 박제. *최종 채택은 후속 라운드 진행 시*. 단정 0건.

## §8.1 수렴 라운드 진입 게이트 후보

> **본질**: workflow.md 본문 작성 *진입 차단 게이트* — 본 §8.1의 게이트 조건 PASS 시 workflow.md 진입 가능.

### §8.1.1 G8-1 — 1차 수렴 라운드 진입 게이트

| 조건 | PASS 기준 | 박제 위치 |
|---|---|---|
| **G8-1-(a)** ★ verbatim 박제 변경 0건 | §1 V-1~V-10 verbatim 한 글자 변경 0 | §7.3 정합 박제 |
| **G8-1-(b)** anchor 1~8 정합 | frontmatter `absolute-anchors-applied:` 8 anchor 박제 + §7.5 정합 | frontmatter + §7.5·§7.6.1·§7.7.4 |
| **G8-1-(c)** LOCAL-* 태그 100% | 모든 도구·라이브러리·메커니즘 후보에 LOCAL-* 태그 | 모든 §3 박제 |
| **G8-1-(d)** 1~4차 성찰 누적 반영률 자기 점검 | §7.4 (2차) + §7.6 (3차) + §7.7 (4차) 각 100% / 정직화 박제 | §7.4·7.6·7.7 |
| **G8-1-(e)** 4차 K-1~5 치명 본문 박제 | §3.15·§3.16 + frontmatter `pending-rounds:` + §3.14.6.1 + §3.0.5 | §7.7.1 |

### §8.1.2 G8-2 — 2차 수렴 라운드 진입 게이트 (T6 + Order)

| 조건 | PASS 기준 | 후속 라운드 ID |
|---|---|---|
| **G8-2-(a)** T6 도메인 분배 축 본격 회의 진행 | C-1·C-4 닫음 + N-Patch-Priority-1·4 실질 차단 해소 + §3.9 D-1~5 단일 채택 | R-T6 |
| **G8-2-(b)** U-1~U-5 결정 (사용자 단언 또는 능동 추정 박제) | §5.5 Order-1~5 닫음 + S-3·J-1·A-2 단일 채택 | R-Order |
| **G8-2-(c)** Phase 0 단일 대표 조합 사용자 확인 | §3.16.3.1 17 영역 사용자 부정 0건 또는 부정 후 변경 박제 | R-Convergence |

### §8.1.3 G8-3 — 3차 수렴 라운드 진입 게이트 (5차 적대적 성찰)

| 조건 | PASS 기준 | 후속 라운드 ID |
|---|---|---|
| **G8-3-(a)** 5차 적대적 성찰 진행 | 4차 잔존 누락 (O-2 N-Patch-Priority-6 + MN4-1~6) 점검 + 5차 신규 결함 박제 | R-Adversarial-5 |
| **G8-3-(b)** N-Patch-Priority-2·3 차단 보강 | M-Patch-3 + J-4 본격 박제 + 가-2 abstain 폭발 시나리오 닫음 | R-Convergence (통합) |
| **G8-3-(c)** workflow.md 본문 진입 가능성 사용자 단언 | "이대로 구현하라" 또는 `/build-prd` 1회 (BM8-α/β 정합) | R-Workflow-Entry |

## §8.2 Phase 0·1·2+ 매핑 + 수렴 라운드 시간 좌표 슬롯

> **K-4·O-5 시간 좌표 슬롯 정합**: 본 §8.2는 *Phase별 후속 라운드 매핑*만 박제. 시간 좌표(언제 진입)는 frontmatter `next-round-due:` 슬롯 + 사용자 단언 영역.

### §8.2.1 Phase 0 진입 후속 라운드 시퀀스 후보

| 순서 | 라운드 ID | 닫을 영역 | 진입 조건 | LOCAL |
|---:|---|---|---|---|
| 1 | R-T6 | C-1·C-4 도메인·4영역 | G8-1 PASS | [LOCAL-OK] |
| 2 | R-Order | U-1~U-5 결정 + S-3·J-1·A-2 채택 | R-T6 PASS | [LOCAL-OK] |
| 3 | R-Convergence | Phase 0 단일 대표 조합 사용자 확인 + N-Patch-Priority-2·3 차단 보강 | R-Order PASS | [LOCAL-OK] |
| 4 | R-Adversarial-5 | 5차 적대적 성찰 + 4차 잔존 누락 점검 | R-Convergence PASS | [LOCAL-OK] |
| 5 | R-Workflow-Entry | workflow.md 본문 작성 진입 | R-Adversarial-5 PASS + 사용자 "이대로 구현하라" 단언 | [LOCAL-OK] |

### §8.2.2 Phase 1+ 진입 후속 라운드 후보

- **Phase 1 진입** = Phase 0 안정 (NFR-3 임계 측정 PASS + ★ 4 키워드 100% 임계 측정 PASS) + R&D·Pilot·GMP·RA CMC 4영역 진입 후 + 구독 CLI(codex·gemini) 도착 후.
- **Phase 1 진입 시 후속 라운드**: 3-way agreement Phase 1 채택 / N-Patch-Priority-5·6 닫음 / FR-12·13·14 진입.
- **Phase 2+ 진입 시 후속 라운드**: T2-F·T4-D Inspector 시연 / SC-7 외부 검증 / FR-A2 외부 클라이언트 SOP 자문.

## §8.3 수렴 라운드 자기 점검 의무

> **각 수렴 라운드 진입 시 의무 점검 박제**.

| 점검 항목 | 박제 위치 |
|---|---|
| anchor 1·2·3·3b·4·5·6·7·8 정합 | frontmatter + §7.5·7.6.1·7.7.4·7.8.5 |
| ★ verbatim 박제 변경 0건 | §7.3 |
| LOCAL-* 태그 100% | 모든 §3 |
| forbidden 정합 (단정 0건 / workflow.md 본문 작성 0건 / ★ 4 키워드 임계 추정 0건) | §7.5·7.6.1·7.7.4·7.8.5 |
| 누적 반영률 자기 점검 (정직화) | §7.4·7.6·7.7.3·7.8.4 |
| G-1·2·3·4·5·6·7 단순성 가드레일 산술 | §3.5 + §3.16.3.2 + §7.8.6 |
| NFR-7 ≤10회 산술 정합 | §3.13 + §3.16.3.2 + §3.17.3.1 (P4 통합) |
| **anchor 6 V-10 능동 점검 (5차 신규)** | §3.17.1 V10-Audit-α + §7.8.2 |
| **P1 정확도 정제 직접 hook (5차 신규)** | §3.17.2 P1-Patch-α + Q-1-β 통합 |
| **P4 ≤4·≤3 임계 매핑 (5차 신규)** | §3.17.3 P4-Patch-rec + §3.17.3.1 산술 |
| **§4 ★ 단언 슬롯 위치 권장 (5차 신규)** | §3.17.4 S4-rec-α (영수증 빨간 칸) |
| **NFR-3 통합 산술 PASS·FAIL (5차 신규)** | §3.17.5 N3-Math + Phase 0 PASS·Phase 1 위반 가능 |
| **3층위 사각 4건 박제 (5차 신규)** | §7.8.3 사각-1·2·3·4 |

## §8.4 ★ 제1 목적 연결 + LOCAL 태그
- workflow.md 본문 작성 진입 *명시 게이트* 박제 — V-9 "받기" 본질 작동 시점 박제.
- 후속 라운드 *시간 좌표 슬롯* 박제 — frontmatter `pending-rounds:` + `next-round-due:` 정합.
- 4차 권장 후보 17 영역의 *수렴 의무* 박제 — anchor ① 품질 정합.
- **로컬 실행**: 모든 게이트 [LOCAL-OK].
- **출처**: 4차 적대적 성찰 B-4·B-6 / K-15.

---

# §B 부록 — notation 글로사리 + PRD cross-ref 색인 (4차 K-12·14 신규)

> **본 §B의 위치**: 4차 적대적 성찰 C-3 (notation 30+ ID 접두어 글로사리 부재) + C-6 (PRD 줄 번호 cross-ref 0 — PRD 재구조화 시 ★ verbatim drift 가능) 닫음 후보 박제. anchor 7 정합 — *색인 부록 1단계 한정* (G-3 정합).
>
> **G-3 부록 ≤ 본문 1.5배 임계 정합**: 본 §B는 *색인 + glossary*만 박제, *세부 분석은 본문 §3에 박제됨* — 부록 분량 임계 정합.

## §B.1 notation 글로사리 (4차 K-12 신규)

> **본 §B.1의 본질**: ID prefix별 *생성 시점 순* + 정의 + 출처 박제. *알파벳 순 보조 색인*은 §B.1.1 부록.

### §B.1.1 ID prefix 생성 시점 순 (1·2·3·4차 누적)

| 차수 | ID prefix | 정의 | 출처 § |
|---|---|---|---|
| 1차 | **T1·T2·T3·T4·T5** | 회의 5 teammate (Bridging / 5 행동 / 자원 / 검증 / 단순성) | §0.1 |
| 1차 | **T1-A~E / T2-A~F / T3-A~F / T4-A~F** | 각 teammate 산출 25 아이디어 ID | §3.1·3.2·3.3·3.4 |
| 1차 | **BM8-α~ε** | T1 — B-Map-8 진입 메커니즘 5 후보 | §3.1.2 |
| 1차 | **AD-1·2·3** | T1 — 단계 (d) 자동 진단 옵션 | §3.1.3 |
| 1차 | **O1·O2·O3·O4** | T2-D — 3-way model agreement 4 옵션 | §3.2.4 |
| 1차 | **G-1~G-7 / G-9.1~9.4** | T5 — 단순성 가드레일 + 축소 대안 | §3.5.1·3.5.2 |
| 1차 | **U-1~U-5** | 회의 미결정 5건 — 다음 라운드 사용자 결정 또는 능동 추정 박제 대상 | §5.4 |
| 2차 | **T6** | 2차 성찰 권고-2 — 도메인 분배 축 후보 | §3.6 |
| 2차 | **★-Core / ★-Mediate / ★-Weak** | 2차 성찰 권고-4 — 25+ 아이디어 ★ 매핑 강도 분류 | §3.0 |
| 2차 | **N-Patch-1~9 / N-Patch-Priority-1~4** | 2차 성찰 권고-3 — 누락 9 항목 박제 + 차단 영향 4건 우선 | §3.7 |
| 2차 | **H-1·2·3** | 2차 성찰 권고-5 — 위협 영역 가드레일 | §3.8 |
| 2차 | **Order-1~5** | 2차 성찰 권고-6 — U-1~U-5 의존 순서 후보 | §5.5 |
| 3차 | **C-1~4 / R-1~11** | 3차 치명 4 + 위험 11 ID | §7.6 |
| 3차 | **D-1~5** | C-1·C-4 닫음 후보 — 도메인·4영역 시나리오 분배 | §3.9 |
| 3차 | **L-1~4** | C-2 닫음 후보 — V-7 deep-link 메커니즘 | §3.10 |
| 3차 | **J-1~4** | C-3 닫음 후보 — NFR-2 합의 판정자 격리 | §3.11 |
| 3차 | **S-1·2·3 (각 α/β/γ)** | R-1·R-3·R-7 ★ 신성성 작동 결정 | §3.12 |
| 3차 | **A-1·2·3** | R-4·R-5 NFR-7 산술 + CLI 가용성 | §3.13 |
| 3차 | **M-Patch-1~6** | R-2·R-6·R-8·R-9·R-10·R-11 메커니즘 보강 | §3.14 |
| 4차 | **K-1~K-15** | 4차 적대적 성찰 권장 조치 — 치명 5 + 위험 10 | §3.15·3.16·8·B + 모든 4차 신규 § |
| 4차 | **O-1~O-6** | 4차 누락 감사 권장 조치 | §7.7.2 |
| 4차 | **Q-1~Q-7** | K-1·2·6 닫음 후보 — 운영 실패 복구 + SOT 잠금 + sub-agent 재귀 | §3.15 |
| 4차 | **Z-1·2·3** | K-3·9 닫음 후보 — 조합 폭증 해소 + 수렴 권장 + Phase 0 단일 대표 조합 | §3.16 |
| 4차 | **EV-1~5** | K-11 닫음 후보 — 환경 변동 시나리오 | §3.10.3 |
| 4차 | **GC-1~4** | K-10 닫음 후보 — G-9 vs 원본 비교 매트릭스 | §3.5.6 |
| 4차 | **G8-1~3** | K-15 — 수렴 라운드 진입 게이트 | §8.1 |
| 4차 | **R-T6 / R-Order / R-Convergence / R-Adversarial-5 / R-Workflow-Entry** | K-4·O-5 — 후속 라운드 ID (frontmatter `pending-rounds:`) | frontmatter + §8.2 |
| 5차 | **V10-Audit / P1-Patch / P4-Patch / S4-rec / N3-Math** | 5차 감사 잠재 누락 5건(B.2.1~5) 닫음 후보 — anchor 6 V-10 능동 점검 / P1 정확도 정제 hook / P4 질문 ≤4·≤3 임계 / §4 단언 슬롯 위치 권장 / NFR-3 통합 산술 | §3.17 |
| 5차 | **B.1.1~4 / B.2.1~5 / 사각-1~4** | 5차 감사 보고서 ID — 부분 반영 4 + 잠재 누락 5 + 3층위 사각(cross-ref·우선순위·외부 1:1·시점) | §7.8 |
| 5차 | **MN5-1~7** | 5차 반영이 놓친 것 (역방향 3층위) | §7.8.7 |
| 1·2·3·4·5차 통합 | **[LOCAL-OK / LOCAL-PARTIAL / LOCAL-BLOCKED / LOCAL-FALLBACK / LOCAL-CLI-CANDIDATE / LOCAL-MCP-CANDIDATE / LOCAL-AMBIG / LOCAL-ANCHOR-EXEMPT]** | 로컬 실행 적합성 태그 — anchor ② 정합 검증 결과 | 모든 §3 |

### §B.1.2 ID prefix 알파벳 순 보조 색인

A (3차) → AD (1차) → B.1·B.2 (5차) → BM8 (1차) → C (3차) → D (3차) → EV (4차) → G (1차) → G8 (4차) → GC (4차) → H (2차) → J (3차) → K (4차) → L (3차) → LOCAL-* (통합) → M-Patch (3차) → MN5 (5차) → N-Patch (2차) → N3-Math (5차) → O (4차) → O1·O2·O3·O4 (1차) → Order (2차) → P1-Patch / P4-Patch (5차) → Q (4차) → R (3차) → R-T6/Order/Convergence/Adversarial-5/Workflow-Entry (4차) → S (3차) → S4-rec (5차) → 사각-1~4 (5차) → T1·T2·T3·T4·T5·T6 (1·2차) → U (1차) → V10-Audit (5차) → ★-Core/Mediate/Weak (2차) → Z (4차)

## §B.2 PRD cross-ref 색인 (4차 K-14 신규)

> **본 §B.2의 본질**: PRD §·V-N·FR-N·NFR-N·SC-N·R-N·B-Map·C-Map·M-Map의 *주요 cross-ref* 박제. PRD 재구조화 시 본 색인이 *★ verbatim drift 회피 검증* 직접 입력. *주요 cross-ref 한정* (G-3 정합 — 1457줄 모두 박제는 부록 임계 압박).

### §B.2.1 V-N (★ verbatim 5요소) cross-ref

| V-N | PRD § | 본 박제본 직접 매핑 |
|---|---|---|
| V-1 "QA 업무 중" | PRD §0.1 | T3-A SLTP / R-10 / FR-14 longitudinal / EV-1~5 (4차) |
| V-2 "상사·유관부서" | PRD §0.1 | T2-B Recipient slash / FR-13 |
| V-3 "충분히 이해" | PRD §0.1 | T2-A Q-Comprehension / FR-10 / D-5 / M-Patch-1 |
| V-4 "답할 수 있도록" | PRD §0.1 | T1-B 영수증 / FR-7 sign-off |
| V-5 "정확한 인용" (★ 신성성) | PRD §0.1 + §1.3.1 | T4-A verbatim-100% / NFR-1 / ALCOA+ Accurate / J-1·J-3 / S-2 / **P1-Patch (5차 정제 hook)** |
| V-6 "원문 페이지 캡쳐" (★ 신성성) | PRD §0.1 + §1.3.1 | T4-B / FR-2 200dpi / L-1-ε / T3-A 자산 |
| V-7 "하이퍼링크 포함" (★ 신성성) | PRD §0.1 + §1.3.1 | L-1~4 / FR-3 AC-3.4.1 / EV-1~5 |
| V-8 "규제 해석/트렌드/방향성" (★ 신성성) | PRD §0.1 + §1.3.1 | T2-D 3-way / FR-6·FR-5 / D-3 / S-1 |
| V-9 "받는" | PRD §0.1 | T3-C LBSA / NFR-3 즉답성 / B-Map-7 / T1-E 첫 답변 |
| V-10 "개인 참모 시스템" | PRD §0.1 | NFR-9 가-6 / CON-8 가-6 / M-Patch-5 / **V10-Audit (5차 능동 점검)** |

### §B.2.2 FR cross-ref (주요 ID 한정)

| FR | PRD § | 본 박제본 직접 매핑 |
|---|---|---|
| FR-1·2·3 | PRD §4.1·4.2·4.3 | T4-A·B·C / L-1~4 / Phase 0 진입 6 후보 (§3.0.5) |
| FR-7 | PRD §4.7 | T4-B 5단계-(5) / J-4 / N-Patch-Priority-3 |
| FR-8 | PRD §4.8 | T4-C audit log / N4-22 SQLite WAL |
| FR-10 | PRD §4.10 | T2-A Q-Comprehension / V-3 직접 |
| FR-11 | PRD §4.11 | T1-E 첫 답변 + 9단계 시퀀스 매트릭스 |
| FR-12 | PRD §4.12 | T2-F·T4-D / H-1 / M-Patch-5 / Phase 2+ 격하 |
| FR-13·14 | PRD §4.13·4.14 | T2-B·T2-C / H-2·H-3 / Phase 1+ |
| FR-15 | PRD §4.15 | T1-B 영수증 / T2-E hook / §1.3.2 능동 추정 박제 / **S4-rec-α 단언 슬롯 = 영수증 빨간 칸 (5차)** |

### §B.2.3 NFR·SC·R·B-Map·C-Map·M-Map cross-ref

| ID | PRD § | 본 박제본 직접 매핑 |
|---|---|---|
| NFR-1·2 | PRD §5 | T4-A·B / 3-way agreement / J-1~4 / Q-3 |
| NFR-3 | PRD §5 | T3-C LBSA / B-Map-7 / final §2.3.5 / A-2-δ / **N3-Math 분해 산술 (5차)** |
| NFR-4 | PRD §5 | N-Patch-4 / S-2 다국어 |
| NFR-6 | PRD §5 + CON-4 | N-Patch-Priority-5 (4차 격상) |
| NFR-7 | PRD §5 | A-1 산술 / A-1-rec-α / Z-1 / **P4-Patch (≤4·≤3 매핑, 5차)** |
| NFR-9 가-1~7 | PRD §5 | T1-C 7가정 / A-2 9가정 / NFR-9 가-2 (스캔 PDF) |
| NFR-10 | PRD §5 | T3-F RCS / H-2·H-3 / Q-5 |
| SC-5·6.3·7 | PRD §7 | M-Patch-5 / T4-F / N-Patch-8 |
| R-1~R-10 (PRD 위험) | PRD §10 | N-Patch-Priority-6 (4차 신규) / R-9 (f)·(g) → T3-E·T4-E / R-10 → T3-A·B·D |
| B-Map-1~11 | PRD Appendix D | T2-A·B·C·F·T3-B·T4-C·D·F |
| C-Map | PRD Appendix D | T1-B 재귀 깊이 / §1.3.2 |
| M-Map-3 | PRD Appendix D | G-3 부록 임계 / §3.5.4 |

### §B.2.4 cross-ref 갱신 의무

> **PRD 재구조화 시 본 §B.2가 *★ verbatim drift 회피 검증* 직접 입력**. 갱신 절차:
> 1. PRD 재구조화 발견 → §B.2 cross-ref 영향 범위 식별.
> 2. V-1~V-10 verbatim 한 글자 변경 0건 검증 (§7.3 직접).
> 3. FR·NFR·SC·R·B-Map ID 변경 시 본 박제본 cross-ref 갱신 의무.
> 4. 갱신 결과 §7.7 정합 박제 (5차+ 적대적 성찰 통합).

## §B.3 ★ 제1 목적 연결 + LOCAL 태그
- notation 글로사리 + PRD cross-ref 색인은 *6개월 후 유지보수자* 가독성 직접 강화 (4차 C-3·C-6 정합).
- ★ verbatim drift 회피 메커니즘 직접 박제 — V-1~V-10 신성성 longitudinal 보존.
- **로컬 실행**: 본 §B 자체 [LOCAL-OK] (색인·문서).
- **출처**: 4차 적대적 성찰 C-3·C-6 / K-12·14.

---

[작성자]: Claude Opus 4.7 (1M context) — 5 teammate 병렬 회의(T1·T2·T3·T4·T5) + 통합 박제 + 2차 성찰 권고 6건 반영 + 3차 치명적 결함 성찰 [치명 4 / 위험 11] 반영 + 4차 적대적 성찰 [방어 불가 15 / 누락 6 / 권장 K-1~15·O-1~6] 반영 + 5차 감사 반영 [부분 4 + 잠재 누락 5 + 3층위 사각 4 / 권장 V10-Audit·P1-Patch·P4-Patch·S4-rec·N3-Math] 통합
[작성 시점]: 2026-04-30 (Asia/Seoul) — 1차 회의 결과 박제 + 2차 성찰 반영본 + 3차 치명적 결함 성찰 반영본 + 4차 적대적 성찰 반영본 + 5차 감사 반영본
[입력 백데이터]: prompt/prd.md (1457줄, 4차 적대적 성찰 반영본) + 5 teammate 회의 산출 (~25개 아이디어 + 매트릭스·옵션·미결정·가드레일) + 2차 성찰 보고서 (사용자 목적·제1 목적 정합성 — 권고 1~6) + 3차 치명적 결함 성찰 보고서 (전수조사 264 항목 — 치명 4 / 위험 11 / 경미 ~35 / 무해 ~214) + 4차 적대적 성찰 보고서 (3 에이전트 A·B·C 공격 + 누락 감사 — 방어 불가 15 + 부분 방어 6 + 누락 6) + 5차 감사 보고서 (요구사항 누적 반영 전수 점검 75 항목 — 완전 67 / 부분 7 / 잠재 누락 1 / 왜곡 0 + 3층위 사각 4건)
[다음 단계]: 본 5차 반영본 사용자 검토 → §8 수렴 라운드 청사진 G8-1·2·3 게이트 정합 진입 → (1) R-T6 본격 회의 (C-1·C-4 닫음 + N-Patch-Priority-1·4 실질 차단 해소) → (2) R-Order (U-1~5 결정 + S-3·J-1·A-2 + S4-rec-α 채택) → (3) R-Convergence (Phase 0 단일 대표 조합 사용자 확인 + N-Patch-Priority-2·3·5·6 차단 보강 + N3-Math Phase 1 측정 자동화) → (4) R-Adversarial-5 (5차 적대적 성찰 + 4차·5차 잔존 누락 점검 + MN5-1~7 + 3층위 사각-1·3 닫음) → (5) R-Workflow-Entry (workflow.md 본문 작성 진입 — 사용자 "이대로 구현하라" 단언 후)
