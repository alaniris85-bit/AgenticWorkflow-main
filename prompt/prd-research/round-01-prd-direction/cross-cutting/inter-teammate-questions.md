---
type: cross-cutting
analysis-kind: questions
round: round-01
sources:
  - ../raw/teammate-1-workflow-architect.md
  - ../raw/teammate-2-scenario-explorer.md
  - ../raw/teammate-3-operator-analyst.md
  - ../raw/teammate-4-sustainability-strategist.md
created: 2026-04-26
purpose: 4 teammate가 다른 3관점에 던진 질문 12개. PHASE 2(토론) 입력 또는 후속 라운드 트리거.
total-questions: 12  # 4 teammate × 3 questions each
local-execution-conflict: false
---

# Round 01 — Inter-Teammate Questions

각 teammate가 자기 관점에서 답할 수 없는 질문을 다른 3관점에 던진 것.
PHASE 2(토론) 진입 시 가장 먼저 다뤄야 할 충돌·미해결 지점.

---

## T1 (Workflow Architect)이 던진 3개

### Q1.1 → Scenario Explorer (T2)
> "전 라이프사이클(R&D→Pilot→GMP QA→RA CMC) 모든 시나리오에서 인간 sign-off gate를 끝에 강제하면 자동화 가치가 얼마나 희석되는가? Branch B 채택 시 시나리오 깊이 상한을 어떻게 설정하면 정확도-커버리지 trade-off가 최적화되는가?"

**대응 가능 여부**: T2 raw에서 부분 답변. T2 §5.2 충돌 요구사항에서 "Hybrid 자동화(LLM 초안 + QU 서명)" 권고. **단 정량적 희석률 미답변** — 후속 라운드에서 시나리오별 자동화 가능 비율 정량화 필요.

### Q1.2 → Operator Analyst (T3)
> "Branch A의 'Claude API 호출 시 데이터 송신' 사실을 QA 담당자에게 어느 수준까지 투명하게 노출해야 신뢰가 형성되는가? Branch B의 다중 컴포넌트 운영을 단일 CLI/UI로 추상화할 때, 그 추상화 레이어가 도리어 GAMP 5 카테고리 5(맞춤 소프트웨어)로 분류되어 검증 부담을 키우는 모순은 어떻게 해결하는가?"

**대응 가능 여부**: T3 raw §3.5 GAMP 5 분류에서 "Cat 4-5 경계, advisory tool 자기 한정으로 CSV 면제 권장" 답변. **단 추상화 레이어 자체의 GAMP 분류는 미답변** — Critical (T-12와 연동).

### Q1.3 → Sustainability Strategist (T4)
> "Branch A의 Claude 모델 deprecation은 평균 12-18개월. 매번 CSV 재검증을 하면 본 시스템의 ROI가 음수가 되는 임계 deprecation 빈도는 어디인가? Branch B의 모델 영구 동결이 5년 후에도 ICH/FDA/EMA 가이드라인 업데이트를 따라갈 수 있는가? 모델은 동결, 인용 DB는 갱신하는 비대칭 유지보수가 ALCOA+ Accurate를 위반하지 않는가?"

**대응 가능 여부**: T4 raw §1.2에서 "연 2-3회 마이그레이션, 60일 통지, GxP 재밸리데이션 부담"으로 부분 답변. **ROI 음수 임계점·5년 가이드라인 추종성·비대칭 유지보수의 ALCOA+ 영향은 미답변** — Critical.

---

## T2 (Scenario Explorer)가 던진 3개

### Q2.1 → Teammate 1 (T1, 사용자 발견 관점)
> "백신/바이오 QA 컨설팅 사용자가 실제로 가장 시간을 많이 쓰는 작업은 어디인가? 본 보고서의 빈도/가치 매트릭스는 산업 일반 데이터 기반인데, 한국 백신 기업(SK바이오사이언스, GC녹십자, 셀트리온 등) QA 인력의 실측 시간 분배가 다를 수 있다. 특히 '한국 식약처 KGMP 실사 대응'이 글로벌 산업 평균보다 훨씬 큰 비중을 차지하는지 확인 필요."

**대응 가능 여부**: T1·T3 모두 raw에서 미답변. **Critical (U-02)** — 후속 라운드 또는 직접 사용자 인터뷰 필요.

### Q2.2 → Teammate 3 (T3, 코딩 구현 관점)
> "Branch B의 RAG 코퍼스 + Quality Gate L0-L2 + 인간 검토 워크플로우를 단일 로컬 머신에서 구현할 때, 가장 큰 기술적 병목은 무엇인가? 70B 모델 추론 latency? 코퍼스 인덱스 갱신 비용? 인간 서명 워크플로우의 ALCOA+ 준수 구현? '로컬 단독 실행'이 실제 운영에서 어떤 트레이드오프를 강제하는지 구현자 관점의 평가 요청."

**대응 가능 여부**: T3 raw에서 부분 답변. T3 §2 Stage 1-5 마찰에서 "Branch B 첫 실행 30-60초, 영문 정확도 30-40% 손실"으로 일부 답변. **단 단일 머신 implementation의 정량적 병목 분석 부재** — Coding Implementation DeepDive 트리거 후보.

### Q2.3 → Teammate 4 (T4, 외부 통합/기술 개발 관점)
> "본 시스템이 MES/LIMS/QMS와 직접 통합 없이 '단독 실행'을 유지할 때, deviation/OOS 같은 시나리오에서 데이터 입력은 어떻게 합리화되는가? 사용자가 매번 batch record를 복붙해야 한다면 가치가 급감한다. 읽기 전용 watch 폴더, MES export 자동 인지, 규격화된 입력 양식(예: ALCOA+ 준수 JSON) 같은 '비통합형 통합' 패턴 중 어느 것이 산업 현실에 맞는가?"

**대응 가능 여부**: T4 raw에서 미답변. **High (E-03)** — External Integration DeepDive 트리거 후보. self-validation 무너짐 #5와 직결.

---

## T3 (Operator Analyst)이 던진 3개

### Q3.1 → Domain Expert
> "GMP audit 상황에서 inspector(KFDA·FDA·EMA)가 'AI가 작성한 SOP draft'라는 사실을 발견했을 때, 현재 한국·미국·유럽 inspector의 실제 반응 사례가 있는가? 'advisory tool' 포지셔닝이 inspector 시각에서 충분한 면책으로 받아들여지는가, 아니면 AI 사용 자체로 추가 질의·심층 audit이 trigger되는가?"

**대응 가능 여부**: 4 teammate 모두 미답변. **Critical (U-06)** — 신규 "Regulatory & Liability DeepDive" 라운드 트리거 필수. 외부 변호사·KFDA 비공식 자문 영역.

### Q3.2 → Architect (T1)
> "Branch A·B를 동일 sub-agent 정의·동일 hooks로 backend만 교체 가능하게 추상화할 때, Claude Code의 tool use·sub-agent 호출 메커니즘이 로컬 LLM(Llama·Qwen via Ollama/vLLM)에서 동등하게 작동하는가? 특히 본 CLAUDE.md의 quality-gates·context preservation hooks가 비-Anthropic 모델에서 재현 가능한가? 만약 재현 불가라면 양 Branch는 사실상 별개 시스템으로 분리 설계해야 하는가?"

**대응 가능 여부**: T1 raw에서 부분 답변. T1 §2.1에서 "오케스트레이터 자체 교체 필요, 본 프로젝트 자산 100% 폐기"로 일부 답변. **단 추상화 가능 여부의 기술적 한계는 미답변** — **Critical (T-12)**. Coding Implementation DeepDive 트리거 1순위.

### Q3.3 → Product Strategist
> "P1(1인 컨설턴트) 200-400명 한국 시장에서 월 $200-500 가격대로 도달 가능한 ARR 추정과, 동일 자원으로 P2(중소 바이오텍) 인하우스 라이선스($10K-50K/년) 20-50개사 도달 ARR 추정 중 어느 쪽이 더 큰가? 그리고 P1 출시 후 P2로 확장하는 기술 부채(멀티유저·SSO·온프레미스 패키징) 규모를 어떻게 평가하는가?"

**대응 가능 여부**: 4 teammate 모두 미답변 (사업 모델 관점 부재). **High (U-08)** — 신규 "User Discovery DeepDive" 또는 사용자 직접 결정. Q-α와 직결.

---

## T4 (Sustainability Strategist)가 던진 3개

### Q4.1 → Teammate 1 (도메인 전문성)
> "Annex 22가 'generative LLM의 GMP-critical 용도 금지'를 명시했다. 사용자(백신 QA 컨설턴트)가 이 시스템 출력을 클라이언트의 GMP 문서에 그대로 사용하는 시나리오에서, 'decision-support / draft only' 포지셔닝이 법적으로 충분한가? 즉, 컨설턴트가 검토·서명하면 LLM 출력의 거버넌스 책임이 컨설턴트로 이전되는지, 아니면 시스템 자체가 여전히 Annex 22 적용 대상인지 — 도메인 관점의 답변이 필요하다. 이 답이 Branch A vs B 선택보다 시스템의 사용 범위 자체를 결정한다."

**대응 가능 여부**: T1·T3 모두 미답변(법적 판단 영역). **Critical (U-07, S-03 연관)** — Regulatory & Liability DeepDive 트리거 1순위. self-validation 무너짐 #3과 직결.

### Q4.2 → Teammate 2 (UX/사용자 인지부하)
> "본 리포트의 권고는 '하이브리드 + Annex 22 대응 SOP'이다. 그러나 사용자는 구현 방법을 모르는 1인 컨설턴트다. 모델 마이그레이션 60일 알림이 도착했을 때, 사용자가 자동 처리되는 부분과 직접 의사결정해야 하는 부분의 인지부하 한계는 어디인가? 구체적으로 — calibration re-baseline을 사용자가 직접 실행해야 하는가, 아니면 Orchestrator가 백그라운드 처리해도 무방한가? 사용자 mental model에서 'AI가 알아서 한다'의 한계선을 알려달라."

**대응 가능 여부**: T2·T3 모두 raw에서 미답변. **Mid (U-05)** — User Discovery DeepDive 또는 PRD §6에서 가정 처리 가능.

### Q4.3 → Teammate 3 (기술 아키텍처/구현 가능성)
> "Branch A 채택 시 '클라이언트별 prompt cache namespace 격리'가 ALCOA+ Attributable 원칙을 위해 필수다. Claude API는 native 격리를 제공하지 않는데, sentinel token + 캐시 키 분리 + SOT 디렉터리 격리 조합으로 충분한가? 또한 모델 마이그레이션 시 calibration baseline·pACS rating의 자동 회귀 테스트 인프라를 본 리포지토리의 hook 시스템 위에 구현 가능한가? 만약 불가능하다면, 그 한계가 본 리포트 6개월 시나리오 89% 확률을 하향 조정해야 할 만큼 큰가?"

**대응 가능 여부**: T3·T1 미답변. **High (T-09, T-10, T-12 연관)** — Coding Implementation DeepDive 트리거.

---

## 12개 질문의 우선순위 매트릭스

| 우선도 | 질문 | 대응 라운드 |
|---|---|---|
| **Critical** | Q3.1 (audit inspector 반응), Q4.1 (Annex 22 책임 이전), Q3.2 (추상화 기술 가능성), Q1.2 (GAMP 5 추상화 모순) | round-02에서 우선 |
| **High** | Q2.1 (한국 백신 QA 시간 분배), Q2.3 (비통합형 통합), Q1.3 (ROI 임계점), Q3.3 (ARR 비교), Q4.3 (캐시 격리·회귀 테스트) | round-02~03 |
| **Mid** | Q2.2 (Branch B 단일 머신 병목), Q4.2 (모델 마이그 인지부하), Q1.1 (자동화 희석률) | round-03+ 또는 PRD §섹션 가정 |

## 후속 라운드 트리거 권고

**round-02 후보 1: Regulatory & Liability DeepDive**
- 처리 질문: Q3.1, Q4.1, Q1.3 (책임·ROI·deprecation)
- 신규 framework 필요 (`prompt/`에 미존재)
- 외부 자문 필요할 수 있음

**round-02 후보 2: Coding Implementation DeepDive**
- 처리 질문: Q3.2, Q1.2, Q4.3 (추상화·GAMP 5·캐시 격리)
- 기존 framework: `prompt/Coding_Implementation_DeepDive_PRD_Teammate_Executable.md`

**round-03 후보: User Discovery DeepDive**
- 처리 질문: Q2.1, Q3.3 (한국 시장 실측, ARR 비교)
- 사용자 직접 인터뷰가 더 효율적일 수 있음

**round-04 후보: External Integration DeepDive**
- 처리 질문: Q2.3 (비통합형 통합)
- 기존 framework: `prompt/External_Integration_DeepDive_PRD_Teammate_Executable.md`
