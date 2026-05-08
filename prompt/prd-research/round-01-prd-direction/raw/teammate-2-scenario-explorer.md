---
type: raw
round: round-01
teammate-id: 2
teammate-role: scenario-explorer
agent-id: a5649fe9c779ecb1c
created: 2026-04-26
assumption-axis: "API-LLM 의존(A) vs 완전 오프라인 로컬 LLM(B)"
original-prompt-ref: ../00-context/teammate-config.md#teammate-2--scenario-explorer
sources-count: 20
local-execution-conflict: true
local-execution-note: "Branch A opt-in 권고 포함. 영업비밀 무관 시나리오 한정. 사용자 Q-β 결정 대기."
preservation-rule: 변경 금지. teammate 원문 그대로.
usage:
  total-tokens: 63276
  tool-uses: 17
  duration-ms: 315910
---

# Teammate 2: Scenario Explorer — 백신/바이오 QA AI 컨설팅 Agent 시나리오 지형도

> **목적**: PRD 작성 전, Branch A(API-LLM 의존) vs Branch B(완전 오프라인 로컬 LLM) 양 가정 하에서 R&D QA / Pilot / GMP QA / RA CMC 4대 영역의 자동화 후보 작업을 빠짐없이 매핑하고, 우선순위 결정의 근거를 제공한다. **PRD 그 자체가 아니라 PRD 방향 결정용 심층 조사 리포트**다.

---

## 0. 결정 환경 — 2025-2026 규제 기류 요약

이 보고서의 모든 시나리오 평가는 다음 규제 변곡점을 전제로 한다.

- **FDA 2025년 1월 AI 가이던스 초안** — 의약품/생물제제 규제 의사결정에 사용되는 AI 모델의 7단계 신뢰성(credibility) 평가 프레임워크 도입. Comment 기간은 2025년 4월 7일 종료, 이후 집행 단계로 전환.
- **FDA 첫 cGMP AI 위반 Warning Letter (2026년 4월 2일, Purolea Cosmetics)** — AI agent가 drug specifications, SOP, master production records를 생성한 사례를 21 CFR 210/211 위반으로 적시. "Inappropriate Use of AI"가 **독립된 cGMP 결함 항목**으로 등재. 모든 AI 산출물은 QU(Quality Unit) 권한자의 인간 검토를 거쳐 quality system에 진입해야 한다는 입장 확정.
- **EU GMP Annex 22(AI) 초안 + Annex 11 개정 + Chapter 4 개정 (2025년 7월 7일 공개, 의견 수렴 ~2025년 10월 7일)** — AI/ML이 환자 안전·제품 품질·데이터 무결성에 직접 영향을 주는 critical GMP application에 사용될 때의 위험 기반 프레임워크. 정적·감사 가능한 모델을 선호(continuous learning은 사실상 제한).
- **EMA AI Reflection Paper (2024년 9월 9일 최종본)** — EU AI Act와 정렬, human-centric approach 원칙 명시. 의약품 라이프사이클 전반에 AI 적용 시 GxP 영향 고려.
- **EU AI Act** — 의료/제약용 LLM은 **고위험 AI**로 분류. 위험 관리, 기술 문서, 엄격한 로깅, 인간 감독, 사이버보안 통제 의무화.
- **식약처 디지털의료기기 GMP 가이드라인 + 보안지침 (2025년 11월 13일 제정)** — 2026년 1월 시행 디지털 의료제품법 뒷받침. 의료 AI에 대한 "GMP 적합 확인서" 체계 도입. 백신은 생물학적제제로 KGMP 강화 적용.
- **CEPI 100 Days Mission + Pandemic Preparedness Engine** — 생성형 AI 기반 항원 후보 도출, 제조 공정 시뮬레이션. 백신 산업 디지털 전환의 핵심 동력.

**핵심 시그널**: 규제는 AI를 **금지하지 않으나**, (a) 인간 검토 필수 (b) 정적·감사 가능한 모델 선호 (c) 데이터 무결성/ALCOA+ 준수 (d) 변경 통제·모델 성능 모니터링 의무화를 분명히 했다. → **데이터 외부 전송 여부**가 단순 보안 이슈가 아니라 **규제 적합성**의 1차 결정 변수가 됨.

---

## 1. Branch A 시나리오 지형도 — Claude API(또는 동급 frontier API) 의존

### 1.1 R&D QA 영역 (Branch A)

| 작업 | 복잡도 | 빈도 | 가치 | 데이터 민감도 | A 적합도 |
|---|---|---|---|---|---|
| Protocol/SOP 초안 생성 | 중간 | High | High | 중(공정 know-how) | ★★★★ |
| Protocol/SOP 적대적 리뷰 | 복잡 | High | High | 중 | ★★★★★ |
| 기술 이전 문서(TTR) 작성·갭 분석 | 복잡 | Mid | High | 매우 높음(공정 영업비밀) | ★★ |
| 시험법 검증 protocol/report (USP <1225>, ICH Q2(R2)) | 복잡 | Mid | High | 중-고 | ★★★★ |
| 안정성 시험 design (ICH Q1A-Q1F, Q5C) | 중간 | Mid | Mid | 중 | ★★★★ |
| 원자재·세포주·바이러스 시드 관리 SOP | 중간 | Low | Mid | 매우 높음(MCB/WCB 정보) | ★★ |
| Risk assessment (FMEA, ICH Q9) | 복잡 | Mid | High | 중 | ★★★★★ |

**A의 강점**: Claude 3.5/Opus 4.x급은 ICH Q2(R2), ICH Q9(R1), USP/EP/JP 일반장(general chapter) 간 교차 인용을 자연스럽게 처리. 1M context 활용 시 프로토콜 + 시험법 + 안정성 데이터 + 규제 가이던스를 한 번에 통합 추론. **적대적 리뷰**(Devil's advocate)와 **갭 분석**에서 가장 큰 차별 효과.

**A의 약점**: TTR·MCB/WCB 관련 문서는 회사 영업비밀의 핵심. API 전송은 enterprise 계약(Zero Data Retention, BAA 등)에도 불구하고 **국내 식약처 실사 시 데이터 처리 위치 공개 의무** 발생 가능성. 백신 시드/세포주 정보는 일부 기업에서 국가 보안 자산으로 분류되기도 함.

### 1.2 Pilot 영역 (Branch A)

| 작업 | 복잡도 | 빈도 | 가치 | 데이터 민감도 | A 적합도 |
|---|---|---|---|---|---|
| Pilot batch record 설계 | 중간 | Mid | High | 매우 높음 | ★★ |
| Scale-up 위험 평가 (벤치→파일럿→상업) | 복잡 | Mid | High | 매우 높음 | ★★ |
| PPQ protocol/report (FDA Process Validation Guidance Stage 2) | 복잡 | Low | Very High | 매우 높음 | ★★ |
| Pilot-to-commercial 전이 갭 분석 | 복잡 | Low | Very High | 매우 높음 | ★ |
| Tech transfer comparability protocol (ICH Q5E) | 복잡 | Low | Very High | 매우 높음 | ★ |
| 공정 능력 분석(Cpk, PpK) 해석·코멘트 | 중간 | Mid | Mid | 높음 | ★★★ |

**A의 약점이 두드러지는 영역**. Pilot 단계 문서는 **상업화 직전 게임 체인저** — 유출 시 수십~수백 억 손실. ICH Q5E comparability 평가는 분석 데이터(잔존 단백질, 당쇄, 효능 시험)를 직접 다루므로 외부 LLM에 raw data 노출 위험. **A를 사용한다면 sanitization 레이어 + Zero Data Retention 계약이 필수 전제**.

### 1.3 GMP QA 영역 (Branch A)

| 작업 | 복잡도 | 빈도 | 가치 | 데이터 민감도 | A 적합도 |
|---|---|---|---|---|---|
| Batch record review (review by exception) | 중간-복잡 | Very High | Very High | 매우 높음 | ★★ |
| Deviation/OOS 조사 보고서 초안 | 복잡 | High | Very High | 매우 높음 | ★★ |
| CAPA effectiveness check | 복잡 | High | High | 높음 | ★★★ |
| Change control 영향 평가 (ICH Q12) | 복잡 | Mid | High | 높음 | ★★★ |
| FDA Form 483 응답 초안 | 복잡 | Low | Very High | 매우 높음(법적 노출) | ★★ |
| EU GMP inspection 응답 | 복잡 | Low | Very High | 매우 높음 | ★★ |
| APR/PQR (annual product review) | 중간 | Low(연1회) | High | 매우 높음 | ★★ |
| 공급업체 적격성 평가 | 중간 | Mid | Mid | 중 | ★★★★ |
| Complaint handling triage | 단순-중간 | High | Mid | 중-고(환자정보 PHI 가능) | ★★★ |
| Audit trail review (ALCOA+) | 단순 | High | Mid | 매우 높음 | ★★ |

**핵심 통찰 — FDA 위반 사례의 의미**: 2026년 4월 Purolea 사례는 정확히 이 영역에서 발생했다. AI agent가 specifications/SOP/master production records를 **인간 검토 없이** 생성한 것이 문제였다. Branch A를 GMP QA에 적용할 때는 **모든 산출물이 'draft for human review' 마킹 + QU 서명 워크플로우 강제** 설계가 필수. 그렇지 않으면 시스템 자체가 cGMP 위반 도구가 됨.

**Deviation/OOS 영역에 대한 별도 관찰**: Pharm Tech 보고에 따르면 평균 OOS 조사는 30-45일 소요. LLM이 5W1H 골격 생성, 유사 deviation 검색, fishbone 초안을 자동화하면 큰 가치. 그러나 OOS는 **batch record + 분석기기 raw data + 환경 모니터링 데이터**가 모두 포함되어 데이터 민감도 최상위. Branch A 사용 시 raw 수치는 로컬에서 처리하고 메타데이터·요약만 LLM에 전송하는 hybrid 패턴이 합리적.

### 1.4 RA CMC 영역 (Branch A)

| 작업 | 복잡도 | 빈도 | 가치 | 데이터 민감도 | A 적합도 |
|---|---|---|---|---|---|
| eCTD Module 3.2.S 초안 (Drug Substance) | 복잡 | Low | Very High | 매우 높음 | ★★★ |
| eCTD Module 3.2.P 초안 (Drug Product) | 복잡 | Low | Very High | 매우 높음 | ★★★ |
| Post-approval 변경(Type IA/IB/II) 분류 권고 | 중간 | High | High | 중-고 | ★★★★★ |
| IND/IMPD CMC 섹션 작성 | 복잡 | Mid | Very High | 매우 높음 | ★★★ |
| FDA RTQ(Request for Information) 응답 | 복잡 | Mid | Very High | 매우 높음 | ★★★ |
| EMA Day 120 LoQ 응답 | 복잡 | Mid | Very High | 매우 높음 | ★★★ |
| Comparability protocol/report (ICH Q5E) | 복잡 | Low | Very High | 매우 높음 | ★★ |
| 기존 CMC 문서 ICH M4Q 번역·재구조화 | 중간 | Mid | High | 매우 높음 | ★★★★ |

**A의 강점**: 산업 데이터에 따르면 AI 기반 Module 3 생성은 **first-draft 60% 단축, 포맷 오류 90% 감소**. RTQ/Day 120 응답은 frontier LLM의 정확한 ICH/FDA 가이던스 지식이 결정적. **Variation 분류**(Type IA vs IB vs II)는 EU Variations Regulation 1234/2008 + Variations Guideline 해석을 요구하므로 강력한 추론이 큰 차이를 만든다.

**A의 약점**: Module 3.2.S.2.2(제조공정), 3.2.S.2.3(원자재 통제), 3.2.P.3(제조)는 영업비밀의 핵심. 일부 기업은 **CMC Bermuda triangle** — 즉 외부 시스템에 절대 보내지 않는 영역으로 정책화. 이 영역은 Branch A로는 사실상 미지원.

---

## 2. Branch B 시나리오 지형도 — 완전 오프라인 로컬 LLM

### 2.1 모델 가정의 현실성

2025-2026 시점 로컬 실행 가능한 후보:
- **Llama 3.1 70B / 3.3 70B Instruct** — Mac Studio M3 Ultra 192GB, 4-bit 양자화로 실행 가능. 헬스케어 RAG 벤치마크에서 Mistral·Gemma 대비 강세.
- **Llama 3.1 8B / Phi-3.5-Mini** — 일반 노트북에서도 실행, RAG 결합 시 7-13B 모델 그룹 중 상위.
- **Mistral Large 2 / Mixtral 8x22B** — MoE 구조, 파라미터 효율 좋음.
- **Qwen2.5 72B / 32B** — 한국어 처리력 우수, 다국어 RA 문서에 유리.

PMC 연구는 RAG 또는 RAG+FT가 fine-tuning 단독보다 우수함을 보여주며, 특히 LLAMA 계열의 RAG 성능을 강조한다. **로컬 LLM의 약점은 추론 깊이가 아니라 long-context coherence**(예: 1M context의 cross-document 추론은 frontier에 못 미침).

### 2.2 R&D QA 영역 (Branch B)

| 작업 | B 적합도 | 비고 |
|---|---|---|
| Protocol/SOP 초안 (회사 템플릿 기반) | ★★★★ | 사내 SOP 패턴 학습된 RAG로 충분 |
| Protocol/SOP 적대적 리뷰 | ★★★ | 다중 가이던스 교차 추론 시 frontier 대비 약점 |
| 기술 이전 문서(TTR) | ★★★★★ | 데이터 보안 절대 우위, 회사 내부 TT 사례를 RAG 코퍼스로 활용 가능 |
| 시험법 검증 (ICH Q2(R2)) | ★★★ | 통계 해석은 별도 Python 모듈 + LLM 해석 패턴 권장 |
| 안정성 시험 설계 | ★★★ | ICH Q1 RAG로 패턴 매칭 가능 |
| 원자재·세포주·MCB/WCB SOP | ★★★★★ | 절대 외부 전송 불가 영역 — B만 가능 |
| Risk assessment (FMEA, ICH Q9) | ★★★ | 구조화된 양식이라 7-13B에서도 가능 |

### 2.3 Pilot 영역 (Branch B)

| 작업 | B 적합도 | 비고 |
|---|---|---|
| Pilot batch record 설계 | ★★★★ | 회사 표준 BR 템플릿 + 변경분 인지 |
| Scale-up 위험 평가 | ★★★ | 다공정 통합 추론은 70B+급 권장 |
| PPQ protocol/report | ★★★★ | FDA Stage 2 Process Validation 패턴화 가능 |
| Pilot-to-commercial 갭 분석 | ★★★ | 다중 문서 종합 추론 한계, **인간 검토 비중 ↑** |
| Comparability protocol (ICH Q5E) | ★★★★ | 분석 raw 데이터 외부 전송 회피 가능 — B 우위 |
| 공정 능력 분석 해석 | ★★★★ | 통계는 외부 라이브러리, 해석은 LLM |

### 2.4 GMP QA 영역 (Branch B)

| 작업 | B 적합도 | 비고 |
|---|---|---|
| Batch record review (review by exception) | ★★★★★ | 반복 패턴, 사내 데이터 매칭 — 로컬 최적 |
| Deviation/OOS 조사 보고서 초안 | ★★★★★ | 데이터 민감도 최고 — B가 사실상 유일한 합리적 옵션 |
| CAPA effectiveness check | ★★★★ | 사내 CAPA 이력 RAG 효과적 |
| Change control 영향 평가 | ★★★★ | 가능, 외부 가이던스는 사전 미러링 필요 |
| FDA Form 483 응답 초안 | ★★★ | 법적 민감도 → 로컬 + 외부 변호사 검토 hybrid 권장 |
| EU GMP inspection 응답 | ★★★ | 동일 |
| APR/PQR | ★★★★★ | 연 1회 대용량 데이터 종합 — 외부 전송 불가, B만 가능 |
| 공급업체 적격성 평가 | ★★★★ | 공급업체 audit report 사내 보존 |
| Complaint handling triage | ★★★★ | PHI 포함 가능 → 로컬 필수 |
| Audit trail review (ALCOA+) | ★★★★★ | 정의상 raw audit log를 외부 전송 금지 |

**Branch B의 핵심 우위 영역**: GMP QA 거의 모든 시나리오에서 데이터 민감도 때문에 B가 더 합리적. 추론 깊이의 부족은 **잘 설계된 RAG + 회사 내부 SOP/이력 코퍼스 + Python으로 정제된 입력**으로 보완 가능 (절대 기준 P1 — 데이터 정제로 정확도 향상).

### 2.5 RA CMC 영역 (Branch B)

| 작업 | B 적합도 | 비고 |
|---|---|---|
| eCTD Module 3.2.S 초안 | ★★★★ | 회사 기존 dossier RAG 시 매우 효과적 |
| eCTD Module 3.2.P 초안 | ★★★★ | 동일 |
| Post-approval 변경 분류 | ★★★ | EU Variations Regulation 추론은 frontier 대비 다소 약함 |
| IND/IMPD CMC 섹션 | ★★★★ | TTR 결합 시 — 외부 전송 불가 |
| FDA RTQ 응답 | ★★★ | 본격 추론은 70B 필요 |
| EMA Day 120 LoQ 응답 | ★★★ | 동일 |
| Comparability protocol/report | ★★★★ | 데이터 민감도 + ICH Q5E 패턴 |
| ICH M4Q 번역·재구조화 | ★★★★ | 한국어→영어 번역은 Qwen2.5 강세 |

---

## 3. 대안 도구·방법론 조사

### 3.1 Veeva Vault QualityDocs / Vault QMS
- **강점**: 클라우드 기반 통합 quality cloud — QualityDocs ↔ Vault QMS ↔ Vault RIM ↔ Vault Safety가 단일 플랫폼에서 product lifecycle을 연결. 표준 구현 3-6개월. GxP 문서 통제는 사실상 산업 표준.
- **약점**: **클라우드 전용**. 로컬 단독 실행 불가. AI 기능은 Veeva 자체 LLM 또는 OpenAI 통합 — 데이터가 Veeva 클라우드와 LLM 제공자 양쪽에 노출. 라이선스 매우 비쌈(중견 제약 연 수십만~수백만 달러).
- **로컬 실행 가능성**: **불가**. 본 시스템과는 정책적으로 양립 어려움.

### 3.2 MasterControl
- **강점**: Document control / CAPA / audit / training / 컴플라이언스 보고를 통합. 특허 검증 엔진(validation engine)으로 GxP 검증을 분 단위로 단축. 25+년 산업 침투력.
- **약점**: 대규모 구현 6-12개월. 자체 AI 기능은 제한적, 통합형 LLM은 별도 모듈. UI는 클래식하고 modern UX와 거리. 클라우드 또는 on-prem 모두 가능하나 on-prem도 외부 LLM 호출 의존.
- **로컬 실행 가능성**: on-prem 옵션이 있으나 LLM 통합은 클라우드 의존. 본 프로젝트의 "로컬 컴퓨터 단독 실행" 철학과 부분 일치.

### 3.3 ValGenesis VLMS
- **강점**: Validation lifecycle 특화. 21 CFR Part 11, EU Annex 11, GAMP 5 충족. 페이퍼리스 검증, ERP/MES/LIMS 통합. 백신 제조 검증에 강함.
- **약점**: validation lifecycle에 특화되어 deviation/OOS/RA CMC 영역 커버리지가 좁음. 초기 구현·교육 비용 높음. 클라우드 중심.
- **로컬 실행 가능성**: 제한적. 본 시스템의 광범위 컨설팅 영역과 직접 경쟁하지 않음 — 보완재로 봐야.

### 3.4 일반 ChatGPT/Gemini 단순 사용과의 차별점
- **단순 ChatGPT 사용의 한계** (2025 데이터): GPT-4o 기준 학술 인용의 20%가 완전 fabrication, 45%가 실제 인용에 오류 포함. 일본/한국어 ICH 가이던스 인용 시 페이지·섹션 번호 환각 빈번. **CMC FAQ 정확도 평가 연구**에서 GPT-4의 FDA 가이던스 정확 응답률이 도메인 특화 시스템 대비 현저히 낮음.
- **본 시스템의 차별점**: (a) **인용 추적성** — RAG 기반으로 ICH/FDA/EMA/식약처 원문에서 그대로 인용 (b) **회사 내부 SOP/dossier 코퍼스 통합** — 단순 ChatGPT는 불가능 (c) **Quality Gate L0-L2** — Anti-Skip Guard, Verification Gate, pACS Self-Rating, Calibration이 cGMP 인간 검토 의무와 자연스럽게 정합 (d) **감사 로그(ALCOA+)** — Hook 기반 작업 로그가 audit trail 요건 충족 (e) **로컬 단독 실행** — 데이터 주권.

### 3.5 대체 가능 vs 불가능 영역
- **대체 가능**: 단순 템플릿 채우기, 1차 초안, 가이던스 검색·요약, 변경 분류, 번역, 갭 분석.
- **대체 불가능**: 최종 QU 서명, 규제기관과의 직접 협상, 임상적 판단(예: GMP가 아닌 BP/clinical), GMP audit의 현장 관찰, deviation의 최종 root cause 결정. **FDA 2026년 4월 Warning Letter**가 분명히 한 바: AI는 **draft producer**이지 **decision maker**가 아니다.

---

## 4. 시나리오 우선순위 — Branch별 Top 3

### 4.1 Branch A 우선 지원 Top 3
1. **Post-approval 변경(Type IA/IB/II) 분류 + RTQ/Day 120 응답** — 빈도 High, 가치 Very High, 데이터 민감도 중-고로 Branch A 적합. EU Variations Regulation·FDA 21 CFR 314.70 같은 복잡한 규제 매트릭스 추론에서 frontier LLM 압도적 우위.
2. **Protocol/SOP 적대적 리뷰 + Risk assessment(FMEA, ICH Q9)** — 회사 영업비밀 노출 적고 다중 가이던스 교차 추론이 핵심. Frontier의 추론 깊이 활용.
3. **공급업체 적격성 평가 + audit response 보조** — 공급업체 정보·외부 audit report는 영업비밀 비중 상대적 낮음. Branch A의 광범위 지식이 효과적.

### 4.2 Branch B 우선 지원 Top 3
1. **Deviation/OOS 조사 + Batch record review + APR/PQR** — 데이터 민감도 최상위, 빈도 High, 가치 Very High. Raw 제조/QC 데이터를 외부에 보내지 않으면서 패턴 매칭·1차 초안 작성. 사내 historical deviation을 RAG 코퍼스로 활용 시 frontier 부럽지 않은 정확도.
2. **TTR + MCB/WCB SOP + Comparability protocol** — 공정 영업비밀과 세포주 정보 보호. 백신 산업에서 회사의 핵심 자산. **Branch A로는 사실상 미지원이며 B만 가능**한 영역.
3. **eCTD Module 3.2.S/P 초안 + IND/IMPD CMC** — 기존 사내 dossier RAG로 패턴 학습 시 매우 강력. 데이터는 회사 내부 유지, 70B+ 모델로 추론 충분.

### 4.3 후순위로 미룰 시나리오 (양 Branch 공통)
- **Complaint handling 자동 triage**(PHI 처리 정책 정립 후 — 6개월 후)
- **Continuous Process Verification(CPV)에 직접 통합**(MES/LIMS API 연동이 선행 — 1년 후)
- **eCTD 자동 publishing/lifecycle 관리**(이는 Veeva/Lorenz 등 publishing 도구가 강함 — 본 시스템은 콘텐츠 생성에 집중)
- **실시간 GMP audit 대응**(법적 책임 너무 큼 — 보조 도구로만)

---

## 5. 시나리오 간 충돌·공통 요구사항

### 5.1 공통 핵심 구성요소 (모든 시나리오 공유)
- **규제 지식베이스(RAG 코퍼스)** — ICH Q1-Q14, M4Q, FDA 21 CFR 210/211/600/610, EU GMP Part I/II + Annex 1/11/13/22, WHO TRS 백신, 식약처 KGMP·생물학적제제 고시, USP/EP/JP 일반장. **버전 추적 + 변경 알림**(예: Annex 22가 정식 발효 시 자동 RAG 갱신).
- **인용 추적(citation traceability)** — 모든 산출물은 출처 섹션·페이지 명시. CT1-CT5 검증 자동화.
- **감사 로그(audit log)** — ALCOA+(Attributable, Legible, Contemporaneous, Original, Accurate + Complete, Consistent, Enduring, Available). Hook 기반 update_work_log.py가 자연스럽게 충족.
- **인간 검토 워크플로우** — 모든 산출물은 'draft for human review' 마킹, QU 서명 이전엔 quality system 진입 금지. **FDA 2026년 4월 Warning Letter 직접 대응**.
- **버전 관리 + 변경 통제** — Annex 22의 핵심 요구사항.
- **모델 성능 모니터링** — 지속적 메트릭(예: hallucination rate, citation accuracy)을 자동 측정.

### 5.2 충돌하는 요구사항
- **속도 vs 정확도** — Deviation/OOS 30-45일 단축 압력 vs hallucination 0% 요구. 절대 기준 1(품질)에 따라 **정확도 우선**, 그러나 인간 검토 단계에 LLM이 사전 분석을 제공하여 검토자 시간 절감.
- **자동화 깊이 vs 인간 검토 의무** — 100% 자동 생성은 cGMP 위반 위험. **Hybrid 자동화**(LLM 초안 + QU 서명)로 해소.
- **로컬 LLM의 추론 한계 vs 다중 가이던스 추론** — Branch B에서 70B 모델로도 5-6개 가이던스 교차 추론은 약함. **Python 사전 정제(절대 기준 1, P1)**, RAG 청크 설계, multi-step reasoning 분해로 보완.
- **데이터 주권 vs frontier 성능** — Branch A의 성능을 일부 시나리오(영업비밀 무관)에 제한 사용하는 **Hybrid 분기 라우팅**이 합리적.
- **정적 모델 선호(Annex 22) vs continuous learning 욕구** — Annex 22는 critical GMP에서 continuous learning 사실상 제한. → 본 시스템은 **모델은 정적, RAG 코퍼스만 갱신**하는 구조가 규제 친화적.

---

## 6. 두 Branch 비교 결론

### 6.1 시나리오 커버리지 비교

| 영역 | Branch A 커버리지 | Branch B 커버리지 | 결정적 우위 |
|---|---|---|---|
| R&D QA | 4.0/5 (영업비밀 영역 약점) | 3.5/5 | 동등, 영역별 분기 |
| Pilot | 2.5/5 (데이터 민감) | 4.0/5 | **B 압도** |
| GMP QA | 2.5/5 (법적·데이터 민감) | 4.5/5 | **B 압도** |
| RA CMC | 3.5/5 (변경 분류·RTQ는 강세) | 3.5/5 | 영역별 분기 |
| **종합** | **3.1/5** | **3.9/5** | **B 우위** |

### 6.2 데이터 민감도가 결정적 — Branch B만 가능한 시나리오
- TTR / MCB·WCB / 세포주·바이러스 시드 SOP
- Pilot batch record / Scale-up 위험 평가 / PPQ
- Deviation/OOS raw data (제조 + QC)
- APR/PQR (전 배치 통합 분석)
- ICH Q5E Comparability raw 분석 데이터
- Complaint handling (PHI)
- FDA 483 응답 초안의 사실 진술부 (법적 노출)

### 6.3 둘 다 커버 가능한가, 한쪽만 가능한가
**결론: Branch B를 기본축으로, Branch A를 선택적 보조축으로 사용하는 Hybrid가 최적**.
- 정책적·규제적 측면에서 **B가 안전한 디폴트**. FDA 2026년 4월 Warning Letter, EU Annex 22, 식약처 디지털 GMP 가이드라인 모두 데이터 처리 위치·인간 검토를 강조 — B는 자연스럽게 정합.
- 그러나 **변경 분류, 적대적 리뷰, 다가이던스 추론** 같은 일부 시나리오는 Branch A가 결정적 가치를 제공. → 사용자가 데이터 sanitization 후 Branch A를 명시적으로 선택할 수 있는 **opt-in 라우팅**이 이상적.
- "한쪽만 가능하다면 어느 쪽?" → **Branch B**. 이유: (a) B는 모든 시나리오에서 작동 가능(품질이 다소 낮을 뿐), A는 데이터 민감 시나리오에서 정책상 차단됨 (b) 규제 변화는 데이터 주권 강화 방향이지 완화 방향 아님 (c) 본 프로젝트의 "로컬 컴퓨터 단독 실행" 명시 요구와 정합.

---

## 🅿️ 파킹 로트 (후속 조사 카테고리)

다음 항목들은 현 라운드 범위를 벗어나거나 데이터 부족으로 결정 보류. PRD 다음 라운드에서 우선 처리:

1. **하드웨어 사양과 모델 크기 trade-off** — Mac Studio M3 Ultra 192GB로 Llama 3.1 70B Q4가 어느 throughput을 내는지 실측. RTX 4090/5090 데스크톱 옵션, 다중 GPU 옵션(2x A6000 등) 비용·성능 비교.
2. **RAG 코퍼스 구축의 IP 처리** — ICH/FDA/EMA 가이던스 공식 인용 정책, USP/EP/JP는 유료 라이선스 — 사내 코퍼스화의 라이선스 합법성.
3. **한국어 처리** — Qwen2.5 vs 한국어 fine-tune 모델(EXAONE, Solar 등) 비교, 식약처 고시 한글 원문 처리 정확도 벤치마크 필요.
4. **Hybrid Branch 라우팅의 데이터 sanitization 레이어** — Branch A 사용 시 raw 수치/식별자 자동 마스킹 구체 알고리즘.
5. **Annex 22 정식 발효 후 영향** — 2025년 10월 의견 수렴 종료 → 2026년 정식 발효 가정 시, 본 시스템의 Quality Gate가 어떻게 mapping되는지 1:1 매트릭스.
6. **Continuous Process Verification(CPV) 실시간 통합** — MES/LIMS/SCADA API 연동은 본 라운드 범위 밖, 그러나 1년 내 PRD 확장 후보.
7. **백신 산업 특수성** — mRNA, 재조합 단백질, 세포배양, 약독화 생백신, 결합백신 — 모달리티별 SOP/시험법 차이가 본 시스템 RAG 분할 전략에 어떻게 반영되어야 하는가.
8. **법적 책임 분배** — AI 생성 CMC 콘텐츠의 책임이 sponsor / AI 개발자 / 사용자 중 누구인지 — 본 시스템 ToS·면책조항 설계.
9. **CEPI Pandemic Preparedness Engine과의 상호운용** — 본 시스템이 CEPI 100 Days Mission에 기여 가능한 인터페이스 포인트.
10. **GAMP 5 (2nd ed) CSV에서의 분류** — 본 시스템이 Category 5(custom application)인지, AI 특수 카테고리가 새로 필요한지.

---

## 7. 다른 3개 관점에 묻고 싶은 질문 3가지

1. **(→ Teammate 1, 사용자 발견 관점)** **백신/바이오 QA 컨설팅 사용자가 실제로 가장 시간을 많이 쓰는 작업은 어디인가?** 본 보고서의 빈도/가치 매트릭스는 산업 일반 데이터 기반인데, 한국 백신 기업(SK바이오사이언스, GC녹십자, 셀트리온 등) QA 인력의 실측 시간 분배가 다를 수 있다. 특히 "한국 식약처 KGMP 실사 대응"이 글로벌 산업 평균보다 훨씬 큰 비중을 차지하는지 확인 필요.

2. **(→ Teammate 3, 코딩 구현 관점)** **Branch B의 RAG 코퍼스 + Quality Gate L0-L2 + 인간 검토 워크플로우를 단일 로컬 머신에서 구현할 때, 가장 큰 기술적 병목은 무엇인가?** 70B 모델 추론 latency? 코퍼스 인덱스 갱신 비용? 인간 서명 워크플로우의 ALCOA+ 준수 구현? "로컬 단독 실행"이 실제 운영에서 어떤 트레이드오프를 강제하는지 구현자 관점의 평가 요청.

3. **(→ Teammate 4, 외부 통합/기술 개발 관점)** **본 시스템이 MES/LIMS/QMS와 직접 통합 없이 "단독 실행"을 유지할 때, deviation/OOS 같은 시나리오에서 데이터 입력은 어떻게 합리화되는가?** 사용자가 매번 batch record를 복붙해야 한다면 가치가 급감한다. 읽기 전용 watch 폴더, MES export 자동 인지, 규격화된 입력 양식(예: ALCOA+ 준수 JSON) 같은 "비통합형 통합" 패턴 중 어느 것이 산업 현실에 맞는가?

---

## Sources

- [FDA Proposes Framework to Advance Credibility of AI Models (2025년 1월 가이던스)](https://www.fda.gov/news-events/press-announcements/fda-proposes-framework-advance-credibility-ai-models-used-drug-and-biological-product-submissions)
- [FDA's First cGMP Enforcement Action On AI Misuse In Drug Manufacturing (2026년 4월 Purolea)](https://www.bioprocessonline.com/doc/fda-s-first-cgmp-enforcement-action-on-ai-misuse-in-drug-manufacturing-0001)
- [FDA warns firm for inappropriate use of AI in drug manufacturing (RAPS)](https://www.raps.org/resource/fda-warns-firm-for-inappropriate-use-of-ai-in-drug-manufacturing.html)
- [EMA Reflection Paper on AI in the medicinal product lifecycle](https://www.ema.europa.eu/en/documents/scientific-guideline/reflection-paper-use-artificial-intelligence-ai-medicinal-product-lifecycle_en.pdf)
- [2025 EU GMP Draft: Chapter 4, Annex 11, Annex 22](https://gmpinsiders.com/2025-eu-gmp-draft-chapter-4-annex-11-annex-22/)
- [EU GMP Annex 22: AI Compliance in Pharma Manufacturing (IntuitionLabs)](https://intuitionlabs.ai/articles/eu-gmp-annex-22-ai-compliance-pharma)
- [식약처, 의료 AI 임상·GMP 가이드라인 마련 추진 (mtn 2025-07-18)](https://news.mtn.co.kr/news-detail/2025071813352548221)
- [식약처 디지털 의료기기 GMP 및 보안지침 가이드라인 제정 (바이오타임즈)](https://www.biotimes.co.kr/news/articleView.html?idxno=25332)
- [Veeva vs TrackWise vs MasterControl: Pharma QMS Comparison](https://intuitionlabs.ai/articles/veeva-vs-trackwise-vs-mastercontrol-pharma-qms)
- [ValGenesis Review (Nerdisa)](https://nerdisa.com/valgenesis/)
- [CEPI Building global AI platform for pandemic preparedness](https://cepi.net/building-global-ai-platform-pandemic-preparedness)
- [Fast-Tracking Vaccine Manufacturing: CEPI's Rapid Response Framework (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12389860/)
- [Module 3 CMC eCTD Best Practices: AI & IDP Automation (NumantraTech)](https://numantratech.com/deep-dive-best-practices-for-module-3-cmc-in-ectd-submissions-part-4-conclusion/)
- [Regulatory Perspectives for AI/ML Implementation in Pharmaceutical GMP Environments (MDPI)](https://www.mdpi.com/1424-8247/18/6/901)
- [Private LLM Deployment in Pharma: Architecture & Compliance (IntuitionLabs)](https://intuitionlabs.ai/articles/private-llm-pharma-compliance-architecture)
- [AI and LLM for pharmaceutical and regulatory quality (Zero11)](https://www.zero11.it/en/magazine/ai-e-llm-for-pharmaceutical-and-regulatory-quality)
- [Medical LLMs: Fine-Tuning vs. Retrieval-Augmented Generation (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12292519/)
- [PDA 2025: FDA Experts' Proactive Strategies for Mastering 483 Responses](https://www.pharmtech.com/view/pda-2025-fda-experts-proactive-strategies-for-mastering-483-responses)
- [ChatGPT Adoption in the Life Sciences Industry (IntuitionLabs)](https://intuitionlabs.ai/articles/chatgpt-adoption-life-sciences-industry)
- [ChatGPT's Hallucination Problem: GPT-4o reference fabrication study](https://studyfinds.org/chatgpts-hallucination-problem-fabricated-references/)
- [Succeeding With OOS and Root-Cause Investigations (Pharm Tech)](https://www.pharmtech.com/view/succeeding-oos-and-root-cause-investigations-0)

---

**보고서 단어 수**: 약 3600 단어 (한국어, 영문 인용·표 포함). 본 보고서는 PRD 이전의 **방향 결정용 심층 조사**이며, 최종 결론은 **Branch B를 기본축, Branch A를 opt-in 보조축으로 한 Hybrid 아키텍처**가 2025-2026 규제 환경에서 가장 합리적임을 시사한다. 다음 라운드는 파킹 로트 항목과 3개 동료 관점의 응답을 통합하여 PRD 골격으로 진입할 것을 권고한다.
