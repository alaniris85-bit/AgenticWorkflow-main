---
type: distilled
round: round-01
teammate-id: 2
teammate-role: scenario-explorer
source-raw: ../raw/teammate-2-scenario-explorer.md
distillation-method: "원문의 결론·핵심 표·Top-N·파킹로트만 추출. 새로운 종합·해석 없음."
distilled-by: claude-opus-4-7
created: 2026-04-26
local-execution-conflict: true
local-execution-note: "Branch A opt-in 권고 포함. raw에서 상속."
---

# Teammate 2 — Scenario Explorer (Distilled)

> ⚠️ **요약 한정**: 원문은 [raw/teammate-2-scenario-explorer.md](../raw/teammate-2-scenario-explorer.md). 영역별 30+ 시나리오 매트릭스는 raw 참조 의무.

## 핵심 결론 (원문 §6.3)

**Branch B 기본축, Branch A opt-in 보조축**. "한쪽만 가능하다면 어느 쪽?" → **Branch B**. 이유: (a) B는 모든 시나리오에서 작동 가능, A는 데이터 민감 시나리오에서 정책상 차단 (b) 규제 변화는 데이터 주권 강화 방향 (c) "로컬 단독 실행" 명시 요구와 정합.

## 규제 변곡점 요약 (원문 §0)

- **FDA 2025-01 AI 가이던스 초안** — 7단계 credibility framework
- **FDA 첫 cGMP AI Warning Letter** (2026-04-02 Purolea) — "Inappropriate Use of AI"가 독립 cGMP 결함 항목으로 등재
- **EU GMP Annex 22 + Annex 11 + Chapter 4 개정** (2025-07-07 공개, 의견 수렴 ~2025-10-07)
- **EMA AI Reflection Paper** (2024-09-09)
- **EU AI Act** — 의료/제약 LLM 고위험 분류
- **식약처 디지털의료기기 GMP** (2025-11-13 제정, 2026-01 시행)
- **CEPI 100 Days Mission + Pandemic Preparedness Engine**

**핵심 시그널**: 규제는 AI를 금지하지 않으나 (a) 인간 검토 필수 (b) 정적·감사 가능한 모델 선호 (c) ALCOA+ 준수 (d) 변경 통제·모델 성능 모니터링 의무. → **데이터 외부 전송 여부**가 규제 적합성의 1차 결정 변수.

## 시나리오 커버리지 비교 (원문 §6.1)

| 영역 | Branch A | Branch B | 결정적 우위 |
|---|---|---|---|
| R&D QA | 4.0/5 (영업비밀 영역 약점) | 3.5/5 | 동등, 영역별 분기 |
| Pilot | 2.5/5 | 4.0/5 | **B 압도** |
| GMP QA | 2.5/5 | 4.5/5 | **B 압도** |
| RA CMC | 3.5/5 | 3.5/5 | 영역별 분기 |
| **종합** | **3.1/5** | **3.9/5** | **B 우위** |

## Branch B만 가능한 시나리오 (원문 §6.2)

- TTR / MCB·WCB / 세포주·바이러스 시드 SOP
- Pilot batch record / Scale-up 위험 평가 / PPQ
- Deviation/OOS raw data (제조 + QC)
- APR/PQR (전 배치 통합 분석)
- ICH Q5E Comparability raw 분석 데이터
- Complaint handling (PHI)
- FDA 483 응답 초안의 사실 진술부 (법적 노출)

## 우선 지원 시나리오 Top 3 (원문 §4)

### Branch A 우선 Top 3
1. Post-approval 변경(Type IA/IB/II) 분류 + RTQ/Day 120 응답
2. Protocol/SOP 적대적 리뷰 + Risk assessment(FMEA, ICH Q9)
3. 공급업체 적격성 평가 + audit response 보조

### Branch B 우선 Top 3
1. Deviation/OOS 조사 + Batch record review + APR/PQR
2. TTR + MCB/WCB SOP + Comparability protocol
3. eCTD Module 3.2.S/P 초안 + IND/IMPD CMC

### 후순위 (양 Branch 공통)
- Complaint handling 자동 triage (6개월 후)
- Continuous Process Verification 통합 (1년 후)
- eCTD 자동 publishing (Veeva/Lorenz 영역)
- 실시간 GMP audit 대응 (법적 부담 큼)

## 공통 핵심 구성요소 (원문 §5.1)

- **규제 지식베이스 RAG**: ICH Q1-Q14, M4Q, FDA 21 CFR 210/211/600/610, EU GMP + Annex 1/11/13/22, WHO TRS, KGMP
- **인용 추적**: 모든 산출물 출처 섹션·페이지 명시 (CT1-CT5 자동화)
- **감사 로그 (ALCOA+)**: Hook 기반 update_work_log.py
- **인간 검토 워크플로우**: 'draft for human review' 마킹, QU 서명 강제
- **버전 관리 + 변경 통제**
- **모델 성능 모니터링**: hallucination rate, citation accuracy

## 충돌하는 요구사항 (원문 §5.2)

- 속도 vs 정확도 → 정확도 우선
- 자동화 깊이 vs 인간 검토 → Hybrid (LLM 초안 + QU 서명)
- 로컬 LLM 추론 한계 vs 다중 가이던스 추론 → Python 사전 정제 + RAG 청크 설계
- 데이터 주권 vs frontier 성능 → Hybrid 분기 라우팅
- 정적 모델 선호(Annex 22) vs continuous learning → 모델 정적 + RAG 코퍼스만 갱신

## 대안 도구 평가 (원문 §3)

| 도구 | 강점 | 약점 | 로컬 실행성 |
|---|---|---|---|
| Veeva Vault QualityDocs/QMS | 통합 quality cloud, 산업 표준 | 클라우드 전용, 매우 비쌈 | 불가 |
| MasterControl | 25+년 침투력, 검증 엔진 | 클래식 UI, AI 클라우드 의존 | 부분 |
| ValGenesis VLMS | Validation lifecycle 특화 | 좁은 커버리지, 클라우드 | 제한적 |
| 일반 ChatGPT | 즉시 사용 | 인용 환각 20%+, 코퍼스 통합 불가 | 불가 |

본 시스템 차별점: 인용 추적성, 회사 내부 코퍼스 통합, Quality Gate L0-L2, 감사 로그, 로컬 단독 실행.

## 다른 3관점에 던진 질문 3개 (원문 §7)

1. **(→ Teammate 1, 사용자 발견)** 한국 백신 기업(SK바이오/녹십자/셀트리온) QA 인력 실측 시간 분배가 "한국 식약처 KGMP 실사 대응"에 글로벌 평균보다 큰 비중인가?
2. **(→ Teammate 3, 코딩 구현)** Branch B의 RAG + Quality Gate + 인간 검토 워크플로우 단일 머신 구현 시 가장 큰 기술 병목은? (70B latency? 코퍼스 인덱스 갱신? ALCOA+ 서명 구현?)
3. **(→ Teammate 4, 외부 통합)** MES/LIMS/QMS 직접 통합 없이 "단독 실행" 유지 시 deviation/OOS 데이터 입력의 합리화 방안은? (watch 폴더? 자동 인지? ALCOA+ JSON 양식?)

## 파킹 로트 (원문 §파킹로트, 10개 항목)

1. 하드웨어 사양과 모델 크기 trade-off (Mac Studio M3/M4 Ultra 실측)
2. RAG 코퍼스 구축의 IP 처리 (USP/EP/JP 라이선스)
3. 한국어 처리 (Qwen2.5 vs EXAONE/Solar)
4. Hybrid Branch 라우팅의 데이터 sanitization 레이어
5. Annex 22 정식 발효 후 영향 (Quality Gate 1:1 매트릭스)
6. CPV 실시간 통합 (MES/LIMS/SCADA API)
7. 백신 산업 모달리티 특수성 (mRNA, 재조합, 세포배양, 약독화, 결합)
8. 법적 책임 분배 (sponsor/AI 개발자/사용자)
9. CEPI Pandemic Preparedness Engine 상호운용
10. GAMP 5 (2nd ed) 카테고리 분류 — Cat 5 vs AI 특수 카테고리 신설
