---
type: cross-cutting
analysis-kind: parking-lot
round: round-01
sources:
  - ../raw/teammate-1-workflow-architect.md
  - ../raw/teammate-2-scenario-explorer.md
  - ../raw/teammate-3-operator-analyst.md
  - ../raw/teammate-4-sustainability-strategist.md
created: 2026-04-26
purpose: 4 teammate 파킹 로트를 후속 카테고리별로 통합. 후속 라운드 트리거 우선순위 결정용.
total-items: 36  # 원본 합계 (T1=7, T2=10, T3=11, T4=8)
deduplicated-items: 28  # 중복 제거 후
local-execution-conflict: false
---

# Round 01 — Parking Lot (Merged)

4 teammate가 자기 관점 범위 밖에서 발견한 항목을 **후속 카테고리별**로 통합.
PHASE 2(토론)·PHASE 3(수렴)에서 후속 라운드 트리거 우선순위를 결정할 때 입력 자료.

**카테고리** (`prd_teammate_executable.md` 기준):
- **기술** (Coding Implementation DeepDive 후보)
- **외부연동** (External Integration DeepDive 후보)
- **사용자행동** (Operator Analyst 추가 라운드 후보)
- **구조적리스크** (Technology Development DeepDive 또는 Sustainability 추가 라운드 후보)

---

## 카테고리 1 — 기술 (Technical)

| ID | 항목 | 출처 | 후속 라운드 트리거 우선순위 |
|---|---|---|---|
| T-01 | **MCP 서버 도입 가능성** — 식약처 안전나라 API, OpenFDA, EMA EPAR DB 표준화 호출 (Branch A 한정) | T1 | High |
| T-02 | **로컬 임베딩 분리 운용** (Voyage AI / Nomic / BGE-M3) — 인용 검색은 로컬, 추론만 Claude. Branch A 데이터 거주성 약점 보완 | T1 | Mid |
| T-03 | **본 프로젝트 14개 검증 스크립트의 GMP 친화성** — 4개(`validate_pacs/traceability/review/verification`)는 GAMP 5 IQ/OQ/PQ 즉시 재포장 가능 | T1 | **즉시 활용** (라운드 불요) |
| T-04 | **하드웨어 사양 × 모델 크기 trade-off 실측** — Mac Studio M3/M4 Ultra, RTX 4090/5090, 다중 GPU 비용·성능 | T2 | High (Q-γ와 직결) |
| T-05 | **한국어 처리** — Qwen2.5 vs EXAONE/Solar 한국어 fine-tune 비교, 식약처 고시 한글 정확도 벤치마크 | T2 | Mid |
| T-06 | **Hybrid 라우팅 데이터 sanitization 레이어** — Branch A 사용 시 raw 수치/식별자 자동 마스킹 알고리즘 | T2 | High |
| T-07 | **Annex 22 Quality Gate 1:1 매핑** — 본 시스템 L0-L2 4계층이 Annex 22 요구에 어떻게 정합되는지 매트릭스 | T2 | High |
| T-08 | **MLX 기반 70B tool-use 정확도 자체 벤치마크** — Branch B 도구 호출 실측 | T4 (P-5) | Mid |
| T-09 | **클라이언트별 prompt cache namespace 격리 구현** — sentinel token + 캐시 키 분리 + SOT 디렉터리 격리. Claude API native 격리 부재 우회 | T4 (P-7) | High (Branch A 채택 시 ALCOA+ Attributable 의무) |
| T-10 | **Claude Code CLI 버전 핀 메커니즘** — `.claude-code-version` lock file 부재 | T4 (P-8) | High (CSV 변경 통제) |
| T-11 | **Opus 4.7 1M 컨텍스트 prompt cache 최대 효율 실측** — 캐시 size limit·TTL | T4 (P-4) | Mid |
| T-12 | **Branch A·B를 동일 sub-agent/hooks로 추상화 가능성** — backend 교체 가능 추상화 레이어 기술 검증 | T3 (Q2) | **Critical** (v1·v2 분리 vs 통합 결정의 핵심) |
| T-13 | **로컬 LLM 모델 선택 가이드 (사용자 매뉴얼)** — 어떤 모델을 어떻게 양자화·배포 | T3 | Low (PRD §11 참조 자료) |

## 카테고리 2 — 외부연동 (External Integration)

| ID | 항목 | 출처 | 후속 라운드 트리거 우선순위 |
|---|---|---|---|
| E-01 | **eQMS 양방향 sync 표준 부재** (Veeva Vault, MasterControl, TrackWise) — 본 시스템 범위 외이나 PRD §7에 명시 필수 | T1, T3 | Mid (범위 외 명시는 즉시) |
| E-02 | **CEPI Pandemic Preparedness Engine 상호운용** — 본 시스템이 CEPI 100 Days Mission 인터페이스 포인트 | T2 | Low (장기) |
| E-03 | **MES/LIMS/SCADA 연동 — CPV 실시간 통합** — deviation/OOS 데이터 입력 합리화 | T2 | High (Scenario Q3) |
| E-04 | **MFDS 의약품안전나라 API 활용** — RAG 코퍼스 자동 갱신 | T1 (T-01과 일부 중복) | High |
| E-05 | **클라우드 LLM 한국 region 옵션** — AWS Bedrock·Azure OpenAI·GCP Vertex 한국 region (절대 기준 ② 위반 가능 — 위험 표시 필수) | T3 | Low (② 위반 박제) |
| E-06 | **다국어 산출물 생성 흐름** — 영-한 외 일·중·독 규제 응답 (RA CMC 글로벌 등재) | self-validation G11 | Mid |

## 카테고리 3 — 사용자행동 (User Behavior)

| ID | 항목 | 출처 | 후속 라운드 트리거 우선순위 |
|---|---|---|---|
| U-01 | **QA 담당자의 LLM 신뢰도 과대평가 리스크** — UX에 'draft' 워터마크·강제 체크리스트 필요 | T1 | Mid (PRD §5.6에서 처리 가능) |
| U-02 | **한국 백신 기업 QA 인력 실측 시간 분배** — KGMP 실사 대응이 글로벌 평균보다 큰 비중인가 | T2 (Q1) | High |
| U-03 | **사용자 시간당 단가·ROI 정량화** — 1인 컨설턴트 화폐 가치 환산 | self-validation G1 | High (Q-α와 직결) |
| U-04 | **사용자 학습 곡선 시계열** — 1주/1개월/3개월 신뢰 작업 깊이 변화 | self-validation G12 | Low (PRD §6에서 가정 처리 가능) |
| U-05 | **모델 마이그레이션 알림 인지부하** — 사용자 자동/수동 처리 한계 | T4 (Q2) | Mid |
| U-06 | **GMP audit inspector 실제 반응 사례** — KFDA·FDA·EMA의 'AI 작성 SOP' 발견 시 추가 심층 audit trigger 여부 | T3 (Q1) | **Critical** (advisory tool 포지셔닝 충분성 결정) |
| U-07 | **법적 책임·보험 구조** — AI 출력 손해 시 sponsor/AI 개발자/사용자 책임 분배 | T2, self-validation G3 | **Critical** (Q-ζ와 직결) |
| U-08 | **P1·P2 시장 ARR 비교** — P1 200-400명 × $200-500/월 vs P2 20-50개사 × $10K-50K/년 | T3 (Q3) | High (사업 모델 결정) |

## 카테고리 4 — 구조적리스크 (Structural Risk)

| ID | 항목 | 출처 | 후속 라운드 트리거 우선순위 |
|---|---|---|---|
| S-01 | **한국 식약처 의약품 GMP AI 가이드라인 신설 가능성** — 운영 중 신설 시 워크플로우 재검증 | T1 | High (모니터링 + risk register) |
| S-02 | **Annex 22 최종본(2026 예정) 미확정** — 초안 변경 가능성, 영향 평가 절차 명시 | T1 | High (PRD §1.4 모델 거버넌스) |
| S-03 | **Annex 22 "정적 결정론적 모델" 정확한 정의** — temperature=0 LLM이 충족하는지 EMA 공식 해석 부재 | T4 (P-3) | Critical |
| S-04 | **한국 AI기본법 (2026 시행) 세부 시행령** — 백신/바이오 컨설팅 도구 분류 미확정 | T4 (P-2) | High |
| S-05 | **Anthropic Enterprise BAA 옵션의 1인 사업자 가용성** — 직접 영업 문의 필요 | T4 (P-1) | Mid |
| S-06 | **백신 lot release record "lifetime 보존" 실제 사례** — KFDA·MFDS 가이던스 추적 | T4 (P-6) | Low |
| S-07 | **GAMP 5 카테고리 결정** — Cat 4 vs Cat 5 (사용자 환경 도입 시 변경) | self-validation G4, T2 (10) | **Critical** (PRD §0 정체성) |
| S-08 | **백신 산업 모달리티 특수성** — mRNA, 재조합 단백질, 세포배양, 약독화 생백신, 결합백신 모달리티별 RAG 분할 전략 | T2 | Mid |
| S-09 | **법적 책임 분배** — sponsor / AI 개발자 / 사용자 책임 (S-04와 연관) | T2, U-07 중복 | High |
| S-10 | **DNA 유전 정합성** — `soul.md §0` 부모-자식 관계, AgenticWorkflow와의 정체성 | self-validation G8 | High (Q-ε) |
| S-11 | **시스템 자체의 self-meta change control** — Hooks·sub-agent 정의 변경의 산출물 영향 추적 | self-validation G14 | High |
| S-12 | **GxP-Validated Tool 별도 product line 가능성** — IQ/OQ template 동봉 상품 | T3 | Low (장기, 별도 트랙) |
| S-13 | **Continuous learning 정책** — 사용자 교정 피드백 환류 (Annex 22 정적 모델과 충돌 가능) | T3 | Mid |

---

## 후속 라운드 트리거 우선순위 합산

### Critical (4개) — round-02에서 우선 처리
- T-12: Branch A·B 추상화 기술 가능성 (v1·v2 분리 결정)
- U-06: GMP audit inspector 실제 반응
- U-07 / S-09: 법적 책임 분배
- S-03: Annex 22 정적 모델 정의 + S-07: GAMP 5 카테고리

### High (12개) — round-02~03에서 처리
T-01, T-04, T-06, T-07, T-09, T-10, E-03, E-04, U-02, U-03, U-08, S-01, S-02, S-04, S-10, S-11

### Mid·Low (12개) — PRD §섹션 가정 처리 또는 round-04+
나머지

### 즉시 활용 (라운드 불요)
- T-03: 본 프로젝트 4개 검증 스크립트 GMP 재포장 — PRD §5에서 직접 활용

---

## 카테고리별 후속 DeepDive 권고

| DeepDive 후보 | 트리거 항목 | 참조 framework |
|---|---|---|
| **Coding Implementation DeepDive** | T-09, T-10, T-12, S-11 | `prompt/Coding_Implementation_DeepDive_PRD_Teammate_Executable.md` |
| **External Integration DeepDive** | T-01, E-01, E-03, E-04 | `prompt/External_Integration_DeepDive_PRD_Teammate_Executable.md` |
| **Technology Development DeepDive** | T-02, T-04, T-08, T-11 | `prompt/Technology_Development_DeepDive_PRD_Teammate_Executable.md` |
| **(신규) Regulatory & Liability DeepDive** | U-06, U-07, S-03, S-04, S-07, S-09 | (신규 framework 필요) |
| **(신규) User Discovery DeepDive** | U-02, U-03, U-08 | (신규 framework 또는 직접 인터뷰) |
