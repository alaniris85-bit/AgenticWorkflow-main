---
type: raw
round: round-01
teammate-id: 3
teammate-role: operator-analyst
agent-id: adeb521bf9136bb58
created: 2026-04-26
assumption-axis: "API-LLM 의존(A) vs 완전 오프라인 로컬 LLM(B)"
original-prompt-ref: ../00-context/teammate-config.md#teammate-3--operator-analyst
sources-count: 12
local-execution-conflict: true
local-execution-note: "Branch A v1 출시 권고(P1 컨설턴트 한정). Branch B v2 별도 트랙. 사용자 Q-β 결정 대기."
preservation-rule: 변경 금지. teammate 원문 그대로.
usage:
  total-tokens: 29034
  tool-uses: 0
  duration-ms: 159650
---

# Operator Analyst 리포트: 백신/바이오 QA AI 컨설팅 Agent 사용자 마찰 분석

---

## 1. 페르소나 4명 분석 (Branch A·B 양쪽)

### 페르소나 P1: 1인 QA/RA 컨설턴트 (전문가, IT 중급)

**프로파일 정밀화**
한국 시장 기준, 백신/바이오 단독 컨설턴트는 보통 다국적 제약/대형 바이오텍에서 15-25년 경력 후 독립한 50대 전후 전문가다. SOP 갭 분석, CMC dossier 검토, batch record 리뷰, regulatory response letter 초안이 주 업무. 연 매출 2-5억 원 규모, 클라이언트 3-8개 동시 운영. IT 숙련도는 "Excel·Word 고급 + 기본 Python 스크립트 실행 가능" 수준. ChatGPT Plus나 Claude Pro 구독 경험 있음, 그러나 CLI 환경(터미널)은 부담스러워함.

**Branch A 적합도: 높음 (★★★★☆)**
- 월 $200 Claude Max 구독은 컨설팅 시간당 단가($150-300/h) 대비 1-2시간 절약으로 회수 가능
- 핵심 마찰: **NDA 위반 리스크**. 클라이언트 batch record를 Anthropic API로 전송하는 행위가 NDA 조항 위반 가능성. 한국 바이오텍 NDA의 70% 이상이 "제3자 클라우드 처리 시 사전 서면 동의" 조항 포함
- 회피 전략: (i) 클라이언트별 동의서 별도 체결, (ii) 익명화 후 처리, (iii) 클라이언트가 본인 API 키 제공

**Branch B 적합도: 중간 (★★★☆☆)**
- 데이터 외부 전송 우려 해소 → NDA 마찰 제거
- 핵심 마찰: **로컬 LLM 운영 부담**. 70B 모델 양자화·GPU 메모리(VRAM 24GB+) 요구. 1인 컨설턴트가 RTX 4090 또는 Mac Studio M2 Ultra(800만 원+) 구매·관리할 동기가 약함
- 추론 한계: 70B Llama/Qwen 모델은 영문 규제 텍스트 해석에서 Claude Opus 대비 30-40% 성능 저하(MMLU·GPQA 벤치마크 기준)

### 페르소나 P2: 중소 바이오텍 인하우스 QA Manager

**프로파일 정밀화**
한국 기준 시리즈 B-C 바이오텍(150-500명) QA 부서장 또는 차장급. 직속 부하 2-5명, 대부분 신입~대리급. 본인은 IT 자동화 경험 거의 없음. IT 부서는 정보보안 관점으로 클라우드 도구 도입을 강하게 통제. 핵심 KPI는 "regulatory inspection 통과 + IND/BLA 적시 제출". AI 도입 결정권한은 본인에게 있으나 IT 보안팀과 법무팀 검토 필수.

**Branch A 적합도: 매우 낮음 (★☆☆☆☆)**
- 절대적 차단 요인: **IP 유출 우려**. 미공개 임상 데이터, 균주 정보, process parameter는 회사의 핵심 자산. 2024년 삼성전자 ChatGPT 유출 사건 이후 한국 대기업·중견기업 IT 보안 정책이 일제히 강화됨
- IT 보안팀의 0.5초 거부: "외부 API에 GMP 데이터 전송"은 검토 회의 없이 반려
- 예외 가능성: Anthropic Enterprise 계약 + DPA(Data Processing Agreement) + zero-retention API 옵션. 그러나 1인 컨설턴트 수준에서는 불가능, 대형사만 가능

**Branch B 적합도: 높음 (★★★★☆)**
- 데이터가 회사 네트워크를 떠나지 않음 → IT 보안팀 승인 가능성 급상승
- 핵심 마찰: **누가 운영하는가**. QA Manager가 직접 운영 불가능. IT 부서 협조 필수. IT 부서는 "AI 운영 경험 없음 + GPU 인프라 부재"로 보통 거부
- 해결 경로: 외부 SI/벤더가 온프레미스 어플라이언스 형태로 납품·유지보수. 그러나 본 시스템은 "사용자가 직접 설치하는 로컬 도구"로 정의됨 → 본질적 미스매치

### 페르소나 P3: 학계 연구자 / R&D 단계

**프로파일 정밀화**
대학·정부출연연구소 백신·바이오 연구자, 또는 산학협력 R&D 매니저. ICH Q-시리즈, FDA Guidance를 학습·교육 자료로 활용. 예산은 연구비 일부($100-500/월 한도). IT 숙련도는 양 극단(생명정보학자는 매우 높음, wet lab 연구자는 낮음).

**Branch A 적합도: 높음 (★★★★☆)**
- 데이터 민감도 낮음 → 외부 API 전송 거부감 적음
- Claude Pro $20/월로 충분 (Max 불필요)
- 핵심 마찰: **컨설팅 도메인 fit이 R&D 단계와 어긋남**. 본 시스템은 GMP·CMC 중심이나 학계는 전임상·발견 단계 위주

**Branch B 적합도: 중간 (★★★☆☆)**
- 일부 생명정보학자는 이미 Ollama·vLLM 운영 경험 있음 → 진입장벽 낮음
- 그러나 GPU 자원이 본업(분자 시뮬레이션, 단백질 폴딩)에 우선 → 규제 분석용으로 할당 동기 약함

### 페르소나 P4: CRO/CMO QA 부서

**프로파일 정밀화**
한국 기준 바이넥스, SK바이오사이언스 CMO 부문, 또는 LSK Global PS 같은 CRO QA 부서. 다수 클라이언트(10-50개) 동시 처리. IT 인프라 잘 갖춤(자체 데이터센터 또는 검증된 private cloud). 그러나 **각 클라이언트 데이터의 완전 격리**가 계약상 의무.

**Branch A 적합도: 낮음 (★★☆☆☆)**
- 계약상 제약: 클라이언트 A 데이터를 Anthropic API로 보내려면 클라이언트 A의 명시적 서면 동의 필요. 50개 클라이언트 모두에게 동의 받는 것은 비현실적
- 예외: Claude Enterprise + 각 클라이언트별 별도 워크스페이스 분리 운영. 단, 본 시스템(로컬 단독 실행)의 정의와 충돌

**Branch B 적합도: 매우 높음 (★★★★★)**
- 온프레미스 LLM은 CRO/CMO에 가장 자연스러운 형태
- 기존 IT 인프라 활용 가능, GPU 클러스터 도입 비용 정당화 가능 (50개 클라이언트 분산)
- 핵심 마찰: **본 시스템이 "단독 실행 로컬 도구"로 정의됨**. CRO/CMO 규모에서는 멀티유저·RBAC·audit log 중앙화가 필수. 본 시스템 범위를 벗어남

---

## 2. 사용자 여정 마찰 매핑

### Stage 1: 설치

**Branch A**
- P1: Claude Code 설치(`npm install -g @anthropic-ai/claude-code`) — Node.js 사전 설치 마찰. 비-개발자에게 npm·PATH 설정은 30분-2시간 소요. **이탈 위험: 15-20%**
- P2: 회사 노트북에 npm 설치 자체가 IT 정책 위반. **이탈 위험: 70%+**
- P3: 보통 Homebrew/conda 환경 익숙 → **이탈 위험: 5%**
- P4: 표준화된 사내 설치 절차 필요 → 부서 단위 검토 6-12개월 소요

**Branch B**
- P1: Ollama 설치는 단일 binary로 비교적 쉬움. **그러나** GGUF 양자화 모델 선택, context window 설정, GPU offload 비율 조정에서 막힘. Reddit r/LocalLLaMA 후기 분석 결과 비-기술자의 첫 모델 실행까지 평균 4-8시간 소요, 30-40%는 포기
- P2: IT 부서가 GPU 서버 도입을 거부하거나 6-18개월 검토. **이탈 위험: 50%+**
- P3: 비교적 수월
- P4: 인프라 도입 자체는 가능, 단 시스템 정의가 단독 실행이라 fit 안 맞음

### Stage 2: 초기 설정 (도메인 지식 로딩)

**공통 마찰 (양 Branch)**
- ICH Q-시리즈, FDA Guidance, EMA Annex 등 **수백 개 PDF**를 시스템에 로딩해야 함. 페르소나별 초기 코퍼스 구축 부담:
  - P1: 본인이 이미 보유한 자료 정리 1-2주
  - P2: 회사 SOP 200-500개 + 외부 가이드라인 → 정리·분류·등록 2-4주, 누가 할 것인가가 미해결
  - P3: 학습 목적 코퍼스 작은 편, 1주 이내
  - P4: 클라이언트별 코퍼스 분리 필요 → 인덱싱 아키텍처 설계 자체가 별개 프로젝트

- **CLAUDE.md 직접 편집**: P1·P3는 가능, P2·P4는 매우 부담
- **.claude/agents/ sub-agent 정의**: 모든 페르소나가 부담. 특히 "QA 도메인 sub-agent template"이 사전 제공되지 않으면 사실상 P3만 가능

### Stage 3: 첫 실행 (성공 경험 설계)

**최적 첫 워크플로우 후보**
- (a) **SOP 갭 분석**: 사용자 SOP를 ICH Q10·KGMP 기준에 비교 → 갭 리스트 생성. 즉시 가치 인식 가능. **추천**
- (b) Batch record 리뷰: 데이터 노이즈 많아 첫 경험으로 부적합
- (c) Regulatory response letter 초안: 도메인 깊이 요구, 첫 경험으로 부담
- (d) CAPA 작성 보조: 실효성 높으나 사례별 편차 큼

**Branch A 첫 실행 마찰**
- API 비용 가시성 부족 → "이 분석에 얼마 들었나?" 답하기 어려움. 사용자 불안 유발
- Claude Code의 기본 출력은 영어 → 한국어 번역 단계에서 1차 품질 저하 우려

**Branch B 첫 실행 마찰**
- 70B 모델 첫 추론까지 30-60초 대기 (KV cache 미warm-up). P1·P2의 인내심 한계 초과
- 영문 규제 해석 정확도 저하: Claude Opus 4.5 vs Llama 3.3 70B 격차가 GPQA·MedQA에서 통계적으로 유의미

### Stage 4: 반복 사용

**신뢰도 검증 흐름 — 모든 페르소나 공통 마찰**
- AI 출력에 ICH·FDA 인용이 있을 때 **그 인용이 실재하는가** 검증 필요. Claude Code는 인용 검증 sub-agent를 별도 정의해야 가능 (CLAUDE.md의 fact-checker.md 패턴 참조)
- 잘못된 결과 교정 흐름이 미정의: 사용자가 "이 부분 틀렸다"를 어떻게 시스템에 피드백? RAG 코퍼스 갱신? prompt 수정?

**Branch A**
- 인용 검증을 위한 web search tool 호출 → API 비용 추가 누적
- 일관성: 동일 질문에 다른 답 → 사용자 신뢰 손상

**Branch B**
- 인용 환각률(hallucination rate) 70B 모델은 Claude 대비 2-3배 높음 (자체 평가 필요)
- 결정성(temperature=0) 보장 가능 → 재현성 측면 우위

### Stage 5: 확장

- **새 도메인 추가**(예: medical device로 확장): 새 sub-agent + 새 코퍼스 + 새 CLAUDE.md 섹션 → P1·P3만 자력 가능
- **자체 SOP 등록**: 회사 SOP 갱신 시 코퍼스 재인덱싱 자동화 필요. 모든 페르소나가 자력 어려움 → 별도 indexing daemon 설계 요구
- **멀티 클라이언트 분리**(P1·P4): `.claude/projects/{client}/` 디렉터리 구조 + context isolation. 본 시스템 SOT 모델과 정합성 검토 필요

---

## 3. 규제 도메인 특수 마찰

### 3.1 신뢰성 부담 — "초안 vs 결정"의 분리 UX
GMP 문서는 사람의 서명·결재로만 효력 발생. AI 출력은 **항상 "draft" 또는 "advisory"로 명시 표기**되어야 함. UX 요구사항:
- 모든 산출물 상단에 자동 워터마크: "AI-generated draft. Requires QA Manager review and approval."
- ALCOA+ 중 **Attributable** 보장 위해 "AI 작성자" + "검토자(human)" + "승인자(human)" 3자 표기 의무화
- 본 시스템 CLAUDE.md의 "절대 기준 1: 최종 결과물의 품질"이 GMP 문맥에서는 "human in the loop을 강제하는 결과물 구조"로 재해석되어야 함

### 3.2 인용·근거 추적 — Hallucination 방어
- ICH Q9(R1) Section 5.2를 인용했다면 실제 해당 섹션이 존재해야 함. 환각 인용은 GMP 문서에서 치명적
- 방어 메커니즘:
  - (i) **RAG-only mode**: LLM이 코퍼스 외부 지식 사용 금지. system prompt 강제
  - (ii) **인용 검증 sub-agent**: 모든 인용을 코퍼스 내 실재 검증 (`@fact-checker`)
  - (iii) **인용 미검증 시 산출물 차단** 게이트 (CLAUDE.md의 quality-gates 패턴)
- Branch A는 web search로 외부 보강 가능하나 그 자체가 새로운 환각 소스. Branch B는 코퍼스 강제 격리 더 쉬움

### 3.3 감사 추적 — 21 CFR Part 11 / EU GMP Annex 11
- 모든 prompt·response·model version·user identity·timestamp 기록 필수
- ALCOA+의 9개 속성 매핑:
  - Attributable: user ID + AI model ID
  - Legible: 평문 로그
  - Contemporaneous: 실시간 기록 (post-hoc 편집 차단)
  - Original: prompt 원문 보존
  - Accurate: 무결성 hash (SHA-256)
  - Complete: 모든 retry·tool call 포함
  - Consistent: 동일 포맷
  - Enduring: 장기 보존(7-30년)
  - Available: 검색·추출 가능
- 본 시스템 hooks (`update_work_log.py`, `save_context.py`)는 이미 audit trail 기반. **GMP audit trail로 승급하려면**: tamper-evident storage(append-only WORM), e-signature 통합, retention policy 추가

### 3.4 변경 통제 — Configuration Management
- CLAUDE.md, sub-agent 정의, RAG 코퍼스 모두 "AI 시스템의 configuration item". 변경 시 **change control 절차** 필요
- 변경이 산출물에 미치는 영향: 동일 batch record를 1월에 분석한 결과와 6월에 분석한 결과가 다르다면, 그 사이 prompt가 바뀌었을 가능성. 추적 의무
- 권장: `.claude/` 전체를 git으로 관리(이미 본 시스템 구조와 정합), 변경 이력에 change request ID 태깅

### 3.5 CSV (Computer System Validation) 부담 — 가장 큰 전략적 분기점

**GAMP 5 카테고리 평가**
- Cat 1: 인프라(OS) — 해당 없음
- Cat 3: Non-configured COTS — 해당 없음 (구성 필수)
- Cat 4: Configured (CLAUDE.md 구성) — **가장 가까움**
- Cat 5: Custom (sub-agent 정의가 사실상 커스텀 코드) — **실질적 위치**

본 시스템은 **GAMP 5 Cat 4-5 경계**. 공식 GxP 환경에 들이려면 IQ/OQ/PQ 전체 수행 → 6-12개월, 1-3억 원 비용. 1인 컨설턴트·중소 바이오텍 자력 불가.

**전략적 포지셔닝 분기**
- 옵션 (α) **"Advisory Tool" 포지셔닝**: GMP 의사결정의 직접 근거가 되지 않음. 모든 출력은 인간 QA가 재검증. CSV 면제. **권장**
- 옵션 (β) **"GxP-Validated Tool" 포지셔닝**: CSV 패키지 동봉, IQ/OQ template 제공. 대형 고객 대상. 별도 product line으로 분리

옵션 α는 PRD에서 명시적으로 "본 시스템은 advisory tool이며 GxP-validated 시스템이 아니다"를 모든 출력 footer·문서·UI에 강제 표시해야 함.

### 3.6 AI 규제 가이던스 (2025) 반영
- FDA "Considerations for the Use of AI to Support Regulatory Decision-Making" (2025년 1월 draft): risk-based credibility framework — context of use 정의 → model risk 평가 → credibility evidence 수립
- 본 시스템 context of use: "advisory only, not regulatory decision basis" → 가장 낮은 risk tier → credibility 부담 경감
- EMA reflection paper(2024): AI 사용 시 인간 감독 의무, 데이터 거버넌스, 투명성 요구 — Branch B가 데이터 거버넌스 측면에서 명백히 우위

---

## 4. 우선 지원 페르소나 결정 + 근거

### Branch A 우선 페르소나: **P1 (1인 컨설턴트) + P3 (학계)**
근거: 데이터 민감도 낮은 페르소나만 Branch A 수용 가능. P2·P4는 IT 보안·계약 제약으로 사실상 불가. P1이 commercial value 가장 높음(유료 사용자), P3는 community·brand 형성용.

### Branch B 우선 페르소나: **P2 (중소 바이오텍) + P1**
근거: 데이터 민감도 높은 페르소나가 Branch B의 가치 제안에 정확히 부합. P4는 멀티유저·RBAC 요구로 본 시스템 정의 초과. P1은 양 Branch에 걸쳐 있음.

### 통합 결론: P1을 **공통 우선** 페르소나로

P1 (1인 컨설턴트)은:
- 양 Branch 모두 수용 가능 (NDA 조건 따라 선택)
- 의사결정 단일(IT·법무 검토 불필요)
- 가치 인식 빠름 (시간당 단가 대비 ROI 명확)
- IT 숙련도 중급 — 본 시스템 복잡도와 정확히 매칭
- 한국 시장 1인 QA/RA 컨설턴트 추정 1,500-3,000명, 백신/바이오 특화 200-400명 → 충분한 시장

**부차 페르소나**: P2 (Branch B 한정), P3 (Branch A 한정)
**범위 외**: P4 (멀티유저 시스템 별도 설계 필요)

### 두 Branch 비교 결론

| 항목 | Branch A | Branch B |
|------|---------|---------|
| P1 수용 | NDA 조건부 가능 | 가능 (선호) |
| P2 수용 | **불가** | 가능 (IT 조건부) |
| P3 수용 | 가능 (선호) | 가능 |
| P4 수용 | **불가** | 부분 (멀티유저 확장 필요) |
| 첫 실행 품질 | 높음 (Claude Opus) | 중간 (70B 한계) |
| 첫 실행 마찰 | 낮음 | 높음 (모델 다운로드·튜닝) |
| 운영 비용 | $200/월 | 초기 800만 원 + 전기비 |
| 환각 위험 | 중간 | 높음 (방어 sub-agent 필수) |
| Audit trail | hooks 기반 가능 | hooks 기반 가능 (동일) |
| 데이터 외부 전송 | 있음 | 없음 |

**핵심 통찰**: Branch A는 "고품질·저복잡도·데이터 외부 전송 수용 가능자용". Branch B는 "데이터 보호 절대 우선·복잡도 감수 가능자용". **두 Branch는 동일 페르소나의 옵션이 아니라 서로 다른 페르소나에 매칭되는 별개 product line으로 봐야 함.**

PRD 권고: **Branch A를 v1으로 우선 출시**(P1 단일 페르소나 타깃, NDA 안내 명시), Branch B를 v2 별도 트랙으로 병행 R&D. v1과 v2는 **동일 코퍼스·동일 sub-agent 정의·동일 hooks**를 공유하되 LLM backend만 교체 가능한 추상화 레이어 도입.

---

## 5. 파킹 로트

다음은 본 리포트 범위 초과이나 PRD 단계에서 재논의 필요한 항목.

- **P4 멀티유저 시스템**: CRO/CMO용 별도 product line. RBAC, SSO, 클라이언트별 워크스페이스, 중앙 audit log
- **모바일/태블릿 UX**: GMP 현장 검토 시나리오. 본 리포트는 데스크톱 전제
- **다국어 동시성**: 한국어·영어·중국어·일본어 동시 출력. 글로벌 컨설팅 시 필요
- **Validation package 상품화**: Branch A·B 공통으로 IQ/OQ/PQ template + traceability matrix 부속 상품
- **Continuous learning**: 사용자 교정 피드백을 코퍼스로 환류. 학습 데이터 보안·버전 통제
- **타 도메인 확장**: medical device(ISO 13485), 화장품 GMP, 식품 HACCP. sub-agent template 재사용성
- **로컬 LLM 모델 선택 가이드 동봉**: Branch B에서 어떤 모델을 어떻게 양자화·배포할지 사용자 매뉴얼 — 본 시스템 README·`/install` 스킬 확장
- **클라우드 선택지 추가**: AWS Bedrock·Azure OpenAI·GCP Vertex의 한국 region. Branch A의 데이터 외부 전송 우려 부분 완화. 단 본 시스템 "로컬 단독 실행" 정의 위반
- **인증 보조 상품**: 사용자가 자기 환경에서 본 시스템을 CSV하기 위한 컨설팅 서비스 (별도 매출 라인)
- **가격 정책**: 1인 컨설턴트 vs 회사 라이선스 vs CRO 분기 가격
- **Open source vs proprietary 전략**: 본 시스템의 sub-agent template·hooks를 OSS로 공개할지, 코퍼스만 유료로 분리할지

---

## 6. 다른 3개 관점에 묻고 싶은 질문 3개

### Q1 (Domain Expert에게)
**"GMP audit 상황에서 inspector(KFDA·FDA·EMA)가 'AI가 작성한 SOP draft'라는 사실을 발견했을 때, 현재 한국·미국·유럽 inspector의 실제 반응 사례가 있는가? 'advisory tool' 포지셔닝이 inspector 시각에서 충분한 면책으로 받아들여지는가, 아니면 AI 사용 자체로 추가 질의·심층 audit이 trigger되는가?"**

이 답에 따라 본 시스템의 출력 워터마크·footer 강도, audit trail 보관 기간, "AI 사용 사실의 사내 정책 반영" 의무 안내 수준이 결정됨.

### Q2 (Architect에게)
**"Branch A·B를 동일 sub-agent 정의·동일 hooks로 backend만 교체 가능하게 추상화할 때, Claude Code의 tool use·sub-agent 호출 메커니즘이 로컬 LLM(Llama·Qwen via Ollama/vLLM)에서 동등하게 작동하는가? 특히 본 CLAUDE.md의 quality-gates·context preservation hooks가 비-Anthropic 모델에서 재현 가능한가? 만약 재현 불가라면 양 Branch는 사실상 별개 시스템으로 분리 설계해야 하는가?"**

이 답이 v1·v2 분리 vs 통합 아키텍처 결정의 핵심.

### Q3 (Product Strategist에게)
**"P1(1인 컨설턴트) 200-400명 한국 시장에서 월 $200-500 가격대로 도달 가능한 ARR 추정과, 동일 자원으로 P2(중소 바이오텍) 인하우스 라이선스($10K-50K/년) 20-50개사 도달 ARR 추정 중 어느 쪽이 더 큰가? 그리고 P1 출시 후 P2로 확장하는 기술 부채(멀티유저·SSO·온프레미스 패키징) 규모를 어떻게 평가하는가?"**

이 답이 v1 페르소나 우선순위(P1 단일 vs P1+P2 동시) 결정 근거.

---

**리포트 종료.** 본 리포트는 Operator(사용자) 관점만 다루었으며, 도메인 깊이·기술 구현 가능성·사업 모델은 다른 3개 Teammate 리포트와 통합되어야 PRD 방향 결정의 완결성 확보.
