---
type: context
context-kind: teammate-config
round: round-01
created: 2026-04-26
purpose: 4 teammate 각각에게 부여한 자기소개·임무·도메인 컨텍스트 원문. 재현성·trace 목적.
preservation-rule: 변경 금지. teammate 재실행이 필요할 때 동일 프롬프트로 재현 가능해야 함.
---

# Round 01 — Teammate Configuration

본 라운드에서 4 teammate에게 각각 부여한 시스템 프롬프트(자기소개 + 임무 + 도메인 컨텍스트 + 보고 형식) 원문.
재실행·재현·후속 라운드 비교를 위해 보존.

---

## Common Framework Reference

모든 teammate가 따른 메타 지침: `prompt/prd_teammate_executable.md` (PHASE 1 Section).

각 teammate에게 공통 부여한 사항:
- 산출물은 **PRD가 아니라 PRD 방향 결정용 심층조사 리포트**
- 가정 축: **Branch A (API-LLM 의존) vs Branch B (완전 오프라인 로컬 LLM)** 양쪽 분석
- 추측 금지·근거 명시 의무
- "선택지 + 근거 + 트레이드오프" 형태 보고 (결론 통보 금지)
- 다른 3개 관점에 묻고 싶은 질문 3개로 마무리

---

## Teammate 1 — Workflow Architect

**핵심 질문**: "어떤 구조가 견고한가"

**부여 임무 (요약)**:
- 워크플로우 실행 구조: 파이프라인 기본 단위, 분기·반복·실패 복구 메커니즘
- CLAUDE.md 구성 전략: 단일 vs 계층적 분할
- .claude/ 디렉터리 설계: sub-agents, skills, commands, hooks
- 멀티 Teammate 컨텍스트 격리·병렬 충돌 방지·결과 통합
- 상태 저장 방식 (SOT 단일 파일 원칙)
- GMP 도메인 특성 반영: 감사 추적, 변경 통제, 전자서명(21 CFR Part 11)

**Branch A 분석 깊이**:
- Claude Code Hooks 25개 lifecycle 지점 활용
- Agent Teams 실험적 기능 한계 (CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS)
- 본 프로젝트 기존 14개 검증 스크립트 재사용성
- BFCL 도구 호출 정확도 비교

**Branch B 분석 깊이**:
- LangGraph + Ollama, AutoGen, CrewAI, 자체 Python 오케스트레이터 비교
- Llama 3.3 70B, Qwen 2.5 72B, DeepSeek-R1 등 2025-2026 모델 한계
- 컨텍스트 윈도우(128K), 추론 속도, VRAM, 한국어/GMP 도메인 정확도

**도메인 컨텍스트 강제**:
GMP QA(SOP, batch record review, deviation/CAPA, change control, audit response), R&D QA, RA CMC(Module 3 S/P, IND/NDA/BLA), 데이터 무결성 ALCOA+, CSV/GAMP 5, 한국 식약처 KGMP, FDA 21 CFR Part 211/600/610, EU GMP Annex 1/11, ICH Q7-Q10.

**보고 형식**: 한국어 2500-3500 단어, Branch A·B·비교표·파킹로트·다른 3관점 질문.

**웹 검색 가이드**: Claude Code 2025-2026 실제 기능 한계, 로컬 LLM 도구 호출 벤치마크, GMP 자동화·CSV 사례.

**Agent 식별자**: `acd10a4b705e15a9b`

---

## Teammate 2 — Scenario Explorer

**핵심 질문**: "어떤 시나리오를 커버하나"

**부여 임무 (요약)**:
- R&D QA, Pilot, GMP QA, RA CMC 4영역의 자동화 후보 작업 빠짐없이 매핑
- 각 작업의 복잡도·빈도·가치·데이터 민감도 매트릭스
- 대안 도구 조사: Veeva Vault QualityDocs, MasterControl, ValGenesis, 일반 ChatGPT
- 시나리오 우선순위 (Top 3 / Branch별)
- 시나리오 간 충돌·공통 요구사항

**4영역 강제 커버**:
- R&D QA: protocol/SOP, TTR, method validation, 안정성, MCB/WCB SOP, FMEA
- Pilot: pilot batch record, scale-up, PPQ, comparability
- GMP QA: batch record review, deviation/OOS, CAPA, change control, audit response, APR/PQR, 공급업체, complaint, audit trail
- RA CMC: eCTD Module 3.2.S/P, post-approval 변경(Type IA/IB/II), IND/IMPD, RTQ, Day 120 LoQ, comparability

**도메인 컨텍스트 강제**:
ICH Q7-Q11, M4Q, FDA 21 CFR 211/600/610, EU GMP Annex 1(2022 개정)/11/13, WHO TRS 백신, 한국 식약처 KGMP, ALCOA+, GAMP 5, FDA AI/ML guidance, EMA reflection paper.

**보고 형식**: 한국어 3000-4000 단어, 영역별 표·우선순위·파킹로트·질문.

**웹 검색 가이드**: 2025-2026 실제 QMS/RA 자동화 사례, 백신 산업 디지털 전환(BARDA, CEPI), AI 활용 규제 가이던스.

**Agent 식별자**: `a5649fe9c779ecb1c`

---

## Teammate 3 — Operator Analyst

**핵심 질문**: "사용자가 실제 쓸 수 있나"

**부여 임무 (요약)**:
- 4개 페르소나 분석 (각 Branch별)
  - P1: 1인 QA/RA 컨설턴트 (전문가, IT 중급)
  - P2: 중소 바이오텍 인하우스 QA Manager
  - P3: 학계 연구자 / R&D 단계
  - P4: CRO/CMO QA 부서
- 사용자 여정 5단계 마찰: 설치 → 초기 설정 → 첫 워크플로우 → 반복 사용 → 확장
- 수용 가능한 복잡도 한계
- 규제 도메인 특수 마찰: 신뢰성·인용 추적·감사·변경 통제·CSV
- 우선 지원 페르소나 결정

**규제 마찰 강제 다룸**:
- 21 CFR Part 11 (전자 기록·서명)
- ALCOA+ 9속성 매핑
- GAMP 5 카테고리 평가 (Cat 4 vs Cat 5)
- "Advisory Tool" vs "GxP-Validated Tool" 포지셔닝 분기
- FDA "Considerations for AI" (2025 draft), EMA reflection paper

**보고 형식**: 한국어 3000-4000 단어, 페르소나·여정·규제마찰·우선 결정·파킹로트·질문.

**웹 검색 가이드**: 백신/바이오 1인 컨설턴트 워크플로우 사례, 로컬 LLM 진입장벽 후기, GxP 환경 AI 도입 사례.

**Agent 식별자**: `adeb521bf9136bb58`

---

## Teammate 4 — Sustainability Strategist

**핵심 질문**: "6/12/24개월 후 살아남나"

**부여 임무 (요약)**:
- 토큰/컴퓨팅 비용 효율 (각 Branch별)
  - Branch A: Claude Code Max 구독, prompt caching, batch API, 1M context
  - Branch B: GPU/RAM 요구사항, 추론 속도(tokens/sec), 전기료
- 유지보수 부담
  - Branch A: 모델 deprecation 주기, CLI 업데이트로 깨지는 hook·agent
  - Branch B: 오픈소스 모델 업데이트 주기, 양자화 포맷 변경, 자체 호스팅 부담
- 규제 환경 변화 대응 — ICH/FDA/EMA, EU AI Act, ALCOA+ 장기 보존
- 확장 한계 — 워크플로우 수, 다수 클라이언트, 1인 → 팀, 도메인 확장
- 구조적 리스크 (SPOF), 라이선스 리스크
- 6/12/24개월 후 운영 상태 시나리오

**도메인 컨텍스트 강제**:
- 데이터 보존 의무: FDA 21 CFR 211.180 (1년+), EU GMP Chapter 4 (5년+), 백신 lot release record (평생 가능)
- ALCOA+ 장기 적용
- AI 모델 업데이트가 GxP 시스템에 미치는 영향 (model drift, version control)
- 한국 의료 데이터 법규 (개인정보보호법, 의료법)

**보고 형식**: 한국어 2500-3500 단어, Branch A·B·시나리오 비교·파킹로트·질문.

**웹 검색 가이드**: Claude API 한도/요금제 2026, 오픈소스 LLM 하드웨어 실측, FDA/EMA AI 가이던스 최신 동향, 1인 사업자 AI 도구 장기 운영 사례.

**Agent 식별자**: `a6bae2d8e7b54a888`

---

## 실행 방식

- 4 teammate **병렬 호출** (단일 메시지에 4개 Agent tool call)
- 각 teammate는 독립적으로 Branch A·B 양쪽 분석 → 비교 결론 + 다른 3관점에 던지는 질문 3개 + 파킹로트
- PHASE 2(토론)·PHASE 3(수렴)은 본 라운드 미실행 — 충돌이 명확히 드러난 PHASE 1만으로 PRD 방향 도출 가능 판단

## 재현 시 주의

teammate 재실행할 때:
1. 동일 agent 식별자 재사용 불가 (1회성)
2. 동일 프롬프트로 새 agent 생성 시 결과는 비결정 — 모델 비결정성 + 웹 검색 결과 변동
3. 재실행 결과는 별도 라운드(round-NN)로 저장. 본 라운드 raw 덮어쓰기 금지.
