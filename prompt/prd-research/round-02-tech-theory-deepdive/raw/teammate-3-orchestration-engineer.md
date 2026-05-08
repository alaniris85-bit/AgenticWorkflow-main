---
type: raw
round: round-02
teammate-id: 3
teammate-role: orchestration-engineer
agent-id: ab0bb5baebc79402c
created: 2026-04-27
axis-name: tech-theory
assumption-axis: "Branch 3.1 Lightweight Orchestration vs Branch 3.2 Advanced Orchestration"
original-prompt-ref: ../00-context/teammate-config.md#teammate-3--orchestration-engineer
sources-count: 14
local-execution-conflict: true
local-execution-note: "1M 컨텍스트 활용 패턴은 Anthropic 서버 추론 의존. CRAG의 web search fallback은 ❌LOCAL-BLOCKED 변환 필요. fact-checker subagent의 web 접근 시 ⚠️부분로컬."
local-execution-tag-counts:
  ok: 9
  partial: 4
  blocked: 0
preservation-rule: 변경 금지. teammate 원문 그대로.
usage:
  total-tokens: 76461
  tool-uses: 15
  duration-ms: 337822
---

# Branch 3.1 / 3.2 동시 보고서 — Orchestration Engineer Teammate

> 시스템 맥락: 한국 QA 직무 1인 사용자, Claude Code Max, 로컬 실행 불변, 페이지 캡쳐+하이퍼링크 인용 강제. 모든 패턴은 이 제약 하에서 평가됨.

---

## Branch 3.1 — Lightweight Orchestration

> 관점 진술: "단순한 순차 파이프라인이 가장 안정적이다. 단일 세션 내 sequential subagent 호출 + 파일 기반 상태 + 수동 재시도."

### 패턴 3.1-A — Single-Session Sequential Pipeline (단일 세션 순차 파이프라인)

- **작동 원리**: 메인 Claude Code 세션 = Orchestrator. 질문 수신 → 검색(ripgrep/Read 도구) → 후보 정렬(메인 세션 추론) → 1~2개 specialized subagent를 `Task` 도구로 **순차 호출**(원문 추출, 페이지 캡쳐). 각 subagent는 자신의 출력 파일만 디스크에 쓰고 짧은 요약만 부모로 반환. 메인 세션이 인용 검증 후 답변 합성. 1M 컨텍스트에 모든 흐름이 한 세션 내 보존됨.
- **전제 조건**:
  1. 1M 토큰 컨텍스트 가용(Claude Code Max — Opus 4.7는 Pro/Max/Team/Enterprise에서 1M 지원)[1].
  2. 규제 코퍼스 로컬 보유 + 페이지 단위 인덱스(예: `corpus/{regulator}/{doc_id}/p{page}.md`).
  3. Subagent 호출 시 부모 컨텍스트가 자동 전달되지 않음 — 파일 경로/오류 메시지/결정 사항을 prompt 문자열에 명시 주입 필요(Claude Code 공식 사양)[2].
- **트레이드오프**:
  - **장점**: 디버깅 용이(turn-by-turn transcript 1개), 재현성 높음, 토큰 비용 예측 가능, 비결정성 표면적 최소.
  - **단점**: subagent 호출당 부모 1턴 소비, 직렬 처리로 시간 단축 효과 제한적, 다중 후보 문서 동시 검토 시 메인 컨텍스트 팽창.
- **한계**:
  - 1M 컨텍스트도 33K 버퍼 + 83.5% 압축 임계가 있어 실효 가용량은 ~830K[1]. PDF 5~10건이 본문 그대로 들어오면 임계 도달.
  - Subagent는 다른 subagent를 spawn 불가[3] — 검색→캡쳐→검증을 단일 subagent에 합치면 책임 비대. 분리하면 직렬 호출이 길어짐.
  - 200K 토큰 임계를 넘는 순간 **모든** 토큰이 premium 단가로 청구[1] — 1인 사용자에겐 비용보다 컨텍스트 효율 신호로 해석해야 함.
- **반증 사례**:
  - **사례 1 (구조적)**: 단일 세션 직렬 파이프라인은 `n` 단계마다 model state·temperature·context length가 누적되어 비결정성 누적. 동일 프롬프트에서 다른 도구 호출 시퀀스 생성[4]. QA 답변에서 "동일 질문, 다른 인용"이 발생하면 신뢰성 붕괴.
  - **사례 2 (운영)**: 다중 규제(MFDS+FDA+ICH 동시) 비교 질문에서 본문 동시 로드 시 컨텍스트 압축 트리거 → 일부 인용이 압축으로 사라지고 답변에 누락 발생.
  - **사례 3 (도구 한계)**: Claude Code Task tool 동시 실행 한도 10[3] — 경량 모드는 이를 활용하지 않으므로 다중 후보 문서 검토 시 시간이 후보 수에 선형 증가.
- **🏷️ 로컬 실행**: PASS. 모든 처리 로컬. 외부 API 의존 없음. 단, 코퍼스 자체를 로컬에 미리 보유해야 함.

### 패턴 3.1-B — File-Based State (JSON/YAML SOT)

- **작동 원리**: 워크플로우 상태(`current_step`, 검색 결과 경로, 캡쳐 이미지 경로, 인용 검증 결과)를 단일 `state.yaml`에 누적. Orchestrator만 쓰고, subagent는 읽기 전용. AgenticWorkflow 절대 기준 2와 정확히 일치(`AGENTS.md §2`, `state.yaml`의 SOT 패턴은 자식 시스템에 그대로 유전됨)[5].
- **전제 조건**:
  1. 단일 쓰기 지점 강제(메인 세션만). subagent의 SOT 직접 수정 금지(Hook으로 강제 가능 — `block_destructive_commands.py` 패턴 확장).
  2. 상태 파일 형식: YAML이 hierarchical+주석+가독성 우위, JSONL은 append-only 로그용[6].
  3. Stateless agent 가정 — 상태가 외부 파일에 살고, 개별 실행은 stochastic이지만 전체 워크플로우는 idempotent[4].
- **트레이드오프**:
  - **장점**: AgenticWorkflow의 4계층 게이트(L0/L1/L1.5/L2)와 그대로 정합[7]. 세션 재개·실패 복구·외부 검증 스크립트가 모두 SOT만 읽으면 동작.
  - **단점**: Subagent가 SOT를 못 쓰므로 모든 상태 갱신이 부모 세션 1턴 소비. SOT 스키마 변경 시 모든 검증 스크립트 동시 갱신 필요(샷건 서저리 위험).
- **한계**:
  - SOT 단일 쓰기가 **정보 병목** 유발 가능성 — AgenticWorkflow 자체가 이 시나리오를 명시("에이전트 간 산출물 직접 참조 허용"으로 해소, `AGENTS.md §2 충돌 해소`).
  - 파일 락 없는 환경에서 동시성 가정이 깨지면 corrupt 가능 — 하지만 단일 세션 직렬 모드에선 이슈 없음.
- **반증 사례**:
  - **사례 1**: 검색 결과 1000건을 SOT에 그대로 직렬화 시 YAML 파싱 비용 증가 + 다음 단계 로드 시 컨텍스트 팽창. 산출물은 별도 파일, SOT엔 경로만 기록(P1 데이터 정제 원칙)[5].
  - **사례 2**: SOT 스키마 미검증 시 LLM이 임의 키 추가하여 다운스트림 검증 실패. AgenticWorkflow는 `validate_sot_schema()` S1-S8 8항목으로 봉쇄[7]. 자식 시스템도 이 패턴을 유전해야 함.
  - **사례 3**: 동일 파일을 여러 에이전트가 수정하는 설계는 명시적 anti-pattern으로 규정됨(`AGENTS.md §2 Bad/Good 예시`)[5].
- **🏷️ 로컬 실행**: PASS. 파일시스템만 사용.

### 패턴 3.1-C — Manual Retry + Hook-Assisted Logging (수동 재시도 + Hook 로깅)

- **작동 원리**: 실패 감지를 Hook(PostToolUse, Stop)이 수행하되, **재시도는 사람이 결정**. 에러 패턴을 `update_work_log.py`가 누적하고, `predictive_debug_guard.py`가 위험 파일 경고. 인용 검증 실패 시 Hook이 exit 0(경고)로 통지하고, Orchestrator가 다시 호출.
- **전제 조건**:
  1. Hook 인프라 가용(AgenticWorkflow는 PreToolUse/PostToolUse/Stop/SessionStart/SessionEnd/PreCompact 6개 이벤트 활용 중).
  2. 결정론적 검증은 Python 스크립트로(P1 할루시네이션 봉쇄 원칙)[7].
  3. 사용자가 retry 신호를 인지할 수 있는 알림(터미널 메시지 또는 push notification).
- **트레이드오프**:
  - **장점**: 비결정성 표면화 — 실패가 사람 눈에 들어오면 근본 원인 추적 가능. 자동 재시도의 "조용히 망가짐" 회피.
  - **단점**: 1인 운영자에게 인지 부담. 야간/연속 작업 시 병목.
- **한계**:
  - QA 직무 특성상 동일 질문이 여러 차례 들어올 수 있음. 수동 재시도는 일관된 답변 생성 압박과 충돌(같은 질문, 다른 답이면 신뢰 붕괴).
  - Hook은 PreToolUse에서 exit 2로 차단 가능하지만, **차단 후 자동 회복** 로직은 별도 구현 필요.
- **반증 사례**:
  - **사례 1**: GitHub Engineering 보고 — 멀티에이전트 워크플로우는 재시도 정책 부재 시 "marginally incorrect output → cascading degradation"으로 답변 품질 점진 저하[4]. QA 답변에서 인용 1건 빠짐 → 다음 답변에서 같은 인용 재생성 안 됨.
  - **사례 2**: AgenticWorkflow의 Retry Budget P1 검증(RB1-RB3)은 **결정론적 카운터**로 자동 재시도 한계를 강제[7] — 순수 수동은 이 안전장치를 포기하는 것.
  - **사례 3**: tool execution race condition은 timing-dependent하여 재현 어려움[4]. 단일 세션 직렬 실행은 이를 회피하지만, 캡쳐+검증을 두 subagent로 나누면 부분적으로 노출.
- **🏷️ 로컬 실행**: PASS.

### 패턴 3.1-D — 1M Context Token Budget (1M 컨텍스트 토큰 예산)

- **작동 원리**: 1M 컨텍스트를 명시적 예산으로 운용. 검색 결과는 메타데이터+스니펫만(전문 X), 본문 추출은 subagent로 격리(부모는 요약만 받음), 페이지 캡쳐는 이미지 경로+OCR 텍스트만 부모에 노출.
- **전제 조건**:
  1. Subagent의 verbose output isolation 활용 — "running tests, fetching documentation, or processing log files... verbose output stays in the subagent's context while only the relevant summary returns"[2].
  2. P1 데이터 정제 원칙 강제 — 큰 데이터를 그대로 AI에 넘기지 않음[5].
  3. 토큰 추정 가능: 1 PDF 페이지 ≈ 600~1500 토큰(레이아웃 의존). 규제 가이드 50p ≈ 50K 토큰. 동시 5건 → 250K 토큰 → 200K 임계 초과.
- **트레이드오프**:
  - **장점**: 1M 컨텍스트는 "전체 규제 문서 라이브러리를 한 번에 추론" 가능[1]. 다중 규제 비교 질문에 직접 강함.
  - **단점**: 200K 초과 시 모든 토큰이 premium 단가[1] — 1인 운영자에겐 비용 대비 절대 기준 1(품질) 적용해도, 답변 1건 비용이 수십 달러 단위로 튈 수 있음. 사용자가 비용 무시한다 했어도 일일 호출량 폭주 위험.
  - 컨텍스트 길어질수록 MRCR 점수 저하(Opus 4.6 1M에서 78.3%)[1] — 100% 정확 추적 불가.
- **한계**:
  - 컨텍스트 버퍼 33K + 83.5% 압축 트리거[1] — 실효 ~830K. 안전 마진 고려 시 700K 이하 운용 권장.
  - 1M 컨텍스트의 "needle-in-haystack"은 90% 정확 — 인용 정확도 100% 강제 요구와 충돌. **별도 결정론적 검증 게이트가 반드시 필요**.
- **반증 사례**:
  - **사례 1**: 시계열 변화 추적(예: "MFDS 의약품 등록 가이드 2020~2025 개정 이력")에서 5개년치 문서 동시 로드 → 압축 트리거 → 중간 개정본이 압축으로 손실되어 답변에서 누락.
  - **사례 2**: 광범위 트렌드 종합(예: "최근 2년간 ICH 가이드라인이 산업 전반에 미친 영향")에서 대량 문서 + 외부 참조 시 1M로도 부족 → 단계 분할 필요 → 단순 순차 파이프라인이 성립 안 함.
  - **사례 3**: pharmaceutical RAG 연구 — LLM이 retrieved context에 "over-reliance"하여 검증 단계 생략 시 품질 붕괴[8]. 1M에 다 넣었다고 검증 면제 안 됨.
- **🏷️ 로컬 실행**: 부분 PASS — 1M 컨텍스트 자체는 Claude Code Max로 가능, 단 Anthropic 서버 추론. ⚠️ 엄밀한 의미의 로컬 추론 아님(Claude Code 자체가 클라우드 모델 호출). 사용자가 명시한 "로컬 실행 불변"이 모델 추론까지 포함한다면 이 워크플로우 전체가 재정의 필요.

### 패턴 3.1-E — Lightweight 한계 — 어디서 무너지는가

- **작동 원리**: 경량 구성은 "단일 흐름, 단일 답변"에 최적. 분기·반복·조건부 라우팅 없음.
- **전제 조건**: 질문이 명확한 경계를 가짐(특정 규제, 특정 조항).
- **트레이드오프**: 단순성 vs 표현력.
- **한계 — 무너지는 질문 유형**:
  1. **다중 규제 비교**: "MFDS와 FDA의 안정성 시험 요구사항 차이"는 두 코퍼스를 동등 깊이로 탐색해야 함. 직렬 파이프라인은 한쪽을 먼저 처리하는 동안 다른 쪽 컨텍스트가 약화.
  2. **시계열 변화 추적**: "ICH Q9 2005 vs 2023 개정 비교"는 버전 다이어그램 + 변경 이력 추적 필요. 단일 검색 단계로 해결 안 됨.
  3. **광범위 트렌드 종합**: "최근 3년간 의약품 데이터 무결성 규제 흐름"은 다수 출처 cross-correlation 필요. 1M으로도 1회 패스 불충분.
  4. **불확실 질문**: 질문 자체가 모호한 경우 검색 결과의 relevance grading 단계가 필요(CRAG 패턴) — 경량 구성은 이를 결여.
- **반증 사례**:
  - **사례 1**: CRAG 논문 — RAG가 "sub-optimal documents"를 반환하면 retrieval evaluator가 confidence degree로 분기해야 함[9]. 단순 직렬은 이 분기 부재.
  - **사례 2**: 95% 요청은 검색 13% 시점에 이미 끝낼 수 있음[10] — 즉 검색 비용을 줄일 여지가 큰데, 직렬 파이프라인은 dynamic speculative 활용 안 함.
  - **사례 3**: Self-RAG의 self-reflection token도 직렬 구조에서는 자기 검증 루프가 1회로 제한 → 인용 정확도 자기 점수 부재.
- **🏷️ 로컬 실행**: PASS.

---

## Branch 3.2 — Advanced Orchestration

> 관점 진술: "복잡한 멀티에이전트 워크플로우 자동 관리. ReAct 루프, 자동 재시도+폴백, 분기·병합, 검증 게이트, 카나리아 실행."

### 패턴 3.2-A — Multi-Subagent Parallel Execution (멀티 서브에이전트 병렬 실행)

- **작동 원리**: Claude Code Task tool이 최대 10개 동시 실행 지원[3]. QA 워크플로우에서 후보 문서 N개를 N개 subagent에 병렬 분배 → 각자 원문 추출+인용 후보 생성 → 부모가 통합. 각 subagent는 fresh context, isolation된 turn-by-turn, 부모로는 final message만 반환[2].
- **전제 조건**:
  1. 작업 분할 가능성(문서별 독립 처리 가능해야 함).
  2. Subagent prompt에 모든 필요 정보 명시 주입(부모 컨텍스트 자동 전달 X)[2].
  3. 부모 측 통합 로직 존재(여러 subagent 결과 머지 + 충돌 해결).
  4. 동시 실행은 10개 한도, 초과 시 큐잉[3].
- **트레이드오프**:
  - **장점**: 시간 단축 극적(직렬 N분 → 병렬 N/k분), 부모 컨텍스트 절약(verbose output isolation)[2].
  - **단점**: 디버깅 난이도 폭증(N개 transcript), 비결정성 N배[4], race condition 가능성(같은 파일 동시 쓰기).
- **한계**:
  - Subagent는 다른 subagent spawn 불가[3] — 2단 트리 구조 강제.
  - 부모↔자식 채널이 prompt 1회 + final message 1회 — 중간 협상 불가. 진행 중 결정 변경하려면 재호출.
  - Tool execution race condition은 timing-dependent[4] — 같은 파일을 동시에 쓰는 두 subagent가 있으면 마지막 쓰기만 보존.
- **반증 사례**:
  - **사례 1**: race condition으로 인한 timing 의존 실패는 controlled environment에서 재현 곤란[4] — 운영 중 답변 품질 산발 저하.
  - **사례 2**: cascading quality degradation — 한 subagent의 marginally incorrect output을 다른 subagent가 소비하면 오류 누적[4]. 인용 1건 누락 → 다음 단계가 그 누락 위에 답변 합성.
  - **사례 3**: AgenticWorkflow의 절대 기준 2 — "복수 에이전트가 동일 파일을 동시 수정하는 구조를 설계하지 않는다"[5]. 병렬 실행은 출력 파일 분리 + 부모만 SOT 갱신으로 우회해야 함.
- **🏷️ 로컬 실행**: PASS(파일시스템+로컬 파이프라인). 단, 모델 추론은 클라우드.

### 패턴 3.2-B — ReAct Loop (Reasoning + Acting)

- **작동 원리**: Thought → Action → Observation 사이클을 LLM이 자체 생성[11]. QA에 적용: "어떤 규제를 먼저 볼지" Thought → 검색 도구 Action → 결과 Observation → "충분한가?" Thought → 추가 검색 또는 합성. Claude Code의 메인 세션은 본질적으로 ReAct 루프(`Thinking → Tool Use → Result`).
- **전제 조건**:
  1. LLM이 도구 호출과 추론을 interleave 가능(Claude Opus 4.7 native).
  2. 명시적 stop condition(불필요한 루프 회피).
  3. Reasoning trace 가시화(디버깅+감사 추적).
- **트레이드오프**:
  - **장점**: 동적 라우팅 — 검색 결과가 빈약하면 다른 검색어로 재시도, 충분하면 즉시 합성[11]. 해석 가능성 우수(chain of thought 추적).
  - **단점**: 무한 루프 위험, 토큰 소비 예측 어려움, 비결정성 누적.
- **한계**:
  - QA 답변에서 ReAct가 "확신 부족 → 추가 검색 → 또 부족" 루프에 빠지면 사용자에게 답이 안 나감. AgenticWorkflow의 RB1-RB3 retry budget(ULW 활성 시 3, 비활성 시 2)[7]을 ReAct 깊이 한도로 차용해야 함.
  - ReAct는 외부 지식과 inner reasoning을 interleave하나, 인용 정확도를 자체 보장하지 않음 — 별도 검증 게이트 필요.
- **반증 사례**:
  - **사례 1**: ReAct 논문 — reasoning trace가 induce/track/update action plans에 도움되나, 잘못된 trace는 잘못된 action으로 직접 이어짐[11]. QA에서 "이 규제가 적용된다"고 잘못 추론 → 잘못된 코퍼스 검색 → 답변 전체 빗나감.
  - **사례 2**: Plan-and-Execute vs ReAct 비교 — 복잡 다단계 작업에서 ReAct는 trajectory drift 발생, plan-first가 더 안정[12]. QA 답변에 다단계 추론 시 ReAct만으로 부족.
  - **사례 3**: LangChain/LangGraph 운영 사례에서 ReAct loop은 production에서 retry budget 부재 시 무한 루프로 비용 폭발 — 수많은 보고.
- **🏷️ 로컬 실행**: PASS(루프 자체는 로컬 결정).

### 패턴 3.2-C — Self-RAG / CRAG (검색 결과 자기 검증)

- **작동 원리**:
  - **Self-RAG**: 모델이 retrieve 토큰 + critique 토큰 생성. 각 검색 결과의 relevance·support·utility를 자기 채점.
  - **CRAG**: lightweight T5-large(0.77B) retrieval evaluator가 confidence degree를 산출 → CORRECT/AMBIGUOUS/INCORRECT 분기 → 각각 "검색 결과 정제", "정제+웹검색 보강", "전부 폐기 후 웹검색"으로 라우팅[9]. PopQA에서 RAG 대비 +19.0%, Bio FactScore +14.9%, PubHealth +36.6%[9].
- **전제 조건**:
  1. Self-RAG: 별도 instruction-tuned LLaMA-2(7B) 비평 모델 필요(원 논문). Claude Code 환경에선 Sonnet/Opus subagent로 대체 가능.
  2. CRAG: 별도 evaluator 모델(0.77B) — 로컬 추론 가능 크기.
  3. **로컬 실행 충돌**: CRAG 원 설계는 web search fallback을 핵심으로 함[9]. 로컬 코퍼스만 사용한다면 INCORRECT 분기에서 "웹검색" 대신 "사용자에게 코퍼스 부재 알림"으로 변형 필요.
- **트레이드오프**:
  - **장점**: 인용 정확도 직접 끌어올림(CRAG는 Bio domain에서 +14.9% FactScore)[9]. QA 직무의 "원문 인용 강제"와 정합.
  - **단점**: 추가 모델 + 추가 단계 → 토큰/시간 비용. 결정론적 검증 게이트(P1 패턴)와 중복 가능성.
- **한계**:
  - CRAG의 핵심 가치는 web search fallback인데, 로컬 실행 불변 제약 하에선 절반 가치만 활용. 대신 "다른 검색 전략(키워드 변형, semantic search 변경)"으로 fallback 변환 필요.
  - Self-RAG의 자기 critique 토큰은 LLM의 자기 평가에 의존 → over-confidence 위험. AgenticWorkflow의 pACS Pre-mortem Protocol(약점 인식이 점수의 전제)[7]과 결합해야 신뢰성 확보.
- **반증 사례**:
  - **사례 1**: medRAG 분야 연구 — LLM이 retrieved context에 over-reliance하여 검증 단계 없으면 hallucination 발생[8]. Self-RAG도 자체 critique이 잘못되면 같은 함정.
  - **사례 2**: CRAG의 evaluator는 fine-tuned T5 — out-of-distribution 질문(국내 MFDS 한국어 가이드)에서 성능 보장 불가. 도메인 fine-tuning 필요.
  - **사례 3**: 95% 요청이 검색 13% 시점에 끝[10] — 즉 self-grading은 평균적으론 빨리 수렴하지만, 5% long-tail이 비용 폭증의 원천. QA에선 long-tail 질문(법적 분쟁성)이 가장 중요할 수 있음.
- **🏷️ 로컬 실행**: ⚠️ CRAG 원본은 web search 의존. 로컬 변형 시 fallback 정의 필요. Self-RAG는 critic만 로컬화하면 PASS.

### 패턴 3.2-D — Citation Verification Gate (인용 검증 게이트, AgenticWorkflow L0/L1/L2 매핑)

- **작동 원리**: AgenticWorkflow의 4계층 게이트를 QA 인용 검증에 맵핑.
  - **L0 (결정론적)**: 인용 파일 경로 존재 + 페이지 캡쳐 이미지 존재 + 하이퍼링크 well-formed(Python regex)[7].
  - **L1 (의미론적)**: 답변의 각 주장이 인용된 페이지 본문에 존재하는지 LLM 자기 검증 — `verification-logs/answer-N-verify.md`[7].
  - **L1.5 (pACS)**: F(Factual accuracy) / C(Citation completeness) / L(Link integrity) 3차원 채점, min() = 게이트 통과 점수. RED(<50) 시 재작업[7].
  - **L2 (Adversarial Review)**: `@fact-checker` subagent가 외부 사실 검증, `@reviewer`가 적대적 리뷰[7].
- **전제 조건**:
  1. AgenticWorkflow Hook 인프라 가용(이미 확보).
  2. P1 검증 스크립트가 `validate_review.py`(R1-R5), `validate_pacs.py`(PA1-PA7), `validate_traceability.py`(CT1-CT5) 등 14항목 결정론적 검증 존재[7].
  3. 자식 시스템에 DNA로 유전됨 — 자식이 부모 게놈을 "참고"가 아니라 "내장"[5].
- **트레이드오프**:
  - **장점**: 결정론(L0) + 의미론(L1) + 신뢰도(L1.5) + 적대적(L2) 다층 방어. 어느 한 층이 실패해도 다음 층이 잡음. P1 할루시네이션 봉쇄와 정합.
  - **단점**: 단계 수 증가 → 토큰 비용, 응답 지연. 절대 기준 1(품질) 우선 원칙 하에선 수용.
- **한계**:
  - L1(자기 검증)은 LLM의 자기 평가에 의존 — Pre-mortem Protocol 없이 점수 부여하면 90+ 만점 함정[7]에 빠짐.
  - L2(adversarial review)는 fact-checker가 외부 접근 필요할 수 있음 — 로컬 실행 제약과 충돌 가능. ⚠️
- **반증 사례**:
  - **사례 1**: AgenticWorkflow의 Translation P1 검증(T1-T9)은 영어 원본 존재, 헤딩 수 ±20%, 코드 블록 일치 등 7+α 항목으로 검증[7] — QA 인용도 비슷한 구조적 검증 가능(인용 수, 페이지 캡쳐 수, 하이퍼링크 정합성). 검증 항목 부재 시 LLM이 임의로 인용 수 줄임.
  - **사례 2**: PACS 산술 검증(PA5: min() 산술 정확성)[7] — 자기 채점 LLM이 가산 평균을 보고하면 자동 거부. QA에 차용 시 "최약 차원 보고" 강제.
  - **사례 3**: Reviewer pACS Generator 참조 후 채점 금지(독립 채점)[7] — 인용 검증에서도 답변 작성자와 검증자가 같은 LLM 인스턴스이면 confirmation bias. Subagent 분리 필수.
- **🏷️ 로컬 실행**: 부분 PASS. L0/L1/L1.5는 로컬 결정. L2의 fact-checker가 web 접근 시 ⚠️ 로컬 변형 필요(코퍼스 외 검증 불가 → Unverifiable로 표시 + 사용자 확인 요청).

### 패턴 3.2-E — Auto-Retry + Fallback Chain (자동 재시도 + 폴백 체인)

- **작동 원리**: Hook 기반 결정론적 실패 감지 → 자동 재시도 → 재시도 예산 소진 시 fallback. AgenticWorkflow의 RB1-RB3(ULW 활성 3회, 비활성 2회)[7] + Abductive Diagnosis(AD1-AD10) 패턴 차용.
  - **재시도 예산**: `validate_retry_budget.py --check-and-increment`[7].
  - **진단**: `diagnose_context.py`(증거 수집) → LLM 가설 비교 → `validate_diagnosis.py`(AD1-AD10 사후 검증)[7].
  - **폴백 체인**: 검색 실패 → 키워드 변형 → semantic search 변경 → 사용자에게 명시적 "코퍼스 부재" 보고.
- **전제 조건**:
  1. Hook이 PreCompact/SessionEnd에서 컨텍스트 스냅샷 저장(이미 구현됨)[7].
  2. SessionStart에서 `restore_context.py`가 RLM 포인터 복원[7].
  3. Fast-Path FP1-FP3 결정론적 단축[7].
- **트레이드오프**:
  - **장점**: 컨텍스트 소진 자동 복구, 세션 만료 시 재개 가능. 1인 운영자 부담 감소.
  - **단점**: 자동 재시도가 동일 가설로 반복되면 무한 루프 — AgenticWorkflow는 "이전 진단과 동일 가설 3회 연속 선택 금지 — FP3 에스컬레이션"[7]으로 봉쇄.
- **한계**:
  - 자동 재시도는 비결정성을 가린다 — 같은 입력에서 다른 답이 나와도 "한 번 재시도하면 통과" 패턴은 근본 결함을 은폐. AgenticWorkflow는 진단 로그 강제로 이를 방어[7].
  - Fallback chain의 마지막 단계가 "사용자 에스컬레이션"이어야 함(로컬 실행 + 코퍼스 한계 명시).
- **반증 사례**:
  - **사례 1**: production agent의 5대 실패 모드 중 하나가 "silent retry that hides root cause"[4]. 재시도 카운터+진단 로그 없으면 운영 중 품질 저하 누적.
  - **사례 2**: AgenticWorkflow의 RB1-RB3는 ULW 활성 시 3회, 비활성 2회로 의도적으로 적게 책정 — 즉 자동 복구는 좁은 범위로 제한, 그 외엔 사람 개입[7]. QA에 그대로 적용 권장.
  - **사례 3**: 진단에 가설 1개만 기록 금지(AD8: 최소 2개 비교)[7] — 단일 가설 자동 재시도는 근거 없는 반복.
- **🏷️ 로컬 실행**: PASS.

### 패턴 3.2-F — Canary Execution + Self-Scoring (카나리아 실행 + 자기 점수)

- **작동 원리**:
  - **Canary 검색**: 본격 검색 전 작은 probe(키워드 검색 5건, 메타데이터 only) → 후보 문서 confidence 추정 → 충분하면 본격 검색, 부족하면 검색 전략 조정.
  - **Streaming behavior 활용**: 95% 요청이 검색 13% 시점에 충분[10] — early termination 가능.
  - **자기 점수**: 답변 합성 후 LLM이 "이 답변의 인용 정확도 0-100" 자기 채점 → AgenticWorkflow pACS 패턴(F/C/L 3차원, min())[7].
- **전제 조건**:
  1. 검색 인덱스가 빠른 probe 지원(top-K 5 메타데이터 검색).
  2. 자기 점수의 calibration 보정 — Pre-mortem Protocol[7] 강제.
  3. 점수 임계값 정의(예: <70 시 본격 검색, <50 시 사용자 confirm).
- **트레이드오프**:
  - **장점**: 비용 절감(early termination), 품질 향상(부족 시 추가 검색), 사용자 가시성(점수 노출).
  - **단점**: 자기 점수 over-confidence — pACS 점수 전부 90+ 부여 금지[7] 같은 강제 규칙 필요.
- **한계**:
  - Canary가 "충분"으로 판정한 경우의 5% long-tail이 가장 중요한 질문일 수 있음(법적 분쟁성, 다중 규제 비교).
  - 자기 점수는 결정론적 검증을 대체할 수 없음 — L0/L1과 병행해야 함.
- **반증 사례**:
  - **사례 1**: 95% 검색 13% 시점 종료 가능[10] — 5% long-tail이 QA 직무에선 critical일 가능성. canary가 5%를 잘못 분류하면 답변 품질 직격.
  - **사례 2**: AgenticWorkflow의 pACS 산술 검증(PA5: min() 정확성, PA7: RED <50 차단)[7] — min() 강제는 가산 평균의 over-smoothing 회피, RED 차단은 자기 만점 함정 차단.
  - **사례 3**: pACS YELLOW(50-69)에서도 약점 차원 기록 후 진행[7] — 즉 자기 점수가 PASS여도 약점은 명시. canary "충분" 판정에도 부족 차원 기록 필요.
- **🏷️ 로컬 실행**: PASS.

### 패턴 3.2-G — 디버깅·비결정성·재현성 (Advanced의 어두운 면)

- **작동 원리(문제 진술)**: 멀티에이전트는 n agents → n sources of non-determinism + n opportunities for misinterpretation[4]. 동일 프롬프트가 다른 도구 호출 시퀀스 생성. 동일 시나리오 재실행이 다른 group trajectory를 만들어 버그 은폐[4].
- **전제 조건**:
  1. Zero-temperature + fixed random seed로 baseline 확보[4].
  2. 모든 상태가 에이전트 외부(파일)에 살고, 전이가 versioned, replayable, recoverable[4].
  3. Pattern-level debugging — "어떤 archetype이 실패했는가, 어떤 composition rule이 위반됐는가"를 먼저 묻는다[4].
- **트레이드오프**:
  - **장점**: SOT 외부화 + Hook 로깅 + 검증 게이트가 결합되면 workflow-level idempotency 달성 가능.
  - **단점**: 개별 실행은 stochastic → 디버깅이 단일 transcript로는 불가능, 누적 로그 분석 필요.
- **한계**:
  - 1인 운영자가 분산 트레이싱 인프라(LangSmith 같은) 없이 디버깅하면 production failure 추적 어려움.
  - 비결정성은 절대 제거 불가 — 다만 표면화 가능. 결정론적 검증 게이트 + 재시도 카운터 + 진단 로그 3종 결합이 최선.
- **반증 사례**:
  - **사례 1**: GitHub Engineering — multi-agent workflow 실패의 50%+가 "agent-to-agent communication"에서 발생, "isolated component testing insufficient"[4].
  - **사례 2**: Production failure 5종 — silent retry, race condition, cascading degradation, communication breakdown, observability gap[4]. QA 시스템에 그대로 노출 가능.
  - **사례 3**: Reflexion[13]은 verbal reinforcement learning(외부 RL 없이 LLM이 자기 회고를 누적)로 비결정성을 보완하나, 이 또한 reflective text 자체가 LLM 생성이라 신뢰성 한계.
- **🏷️ 로컬 실행**: PASS(로깅+분석은 로컬).

---

## Branch 3.1 vs 3.2 충돌 지점 (3개 이상)

### 충돌 1 — 비결정성 처리 철학
- **3.1 입장**: 비결정성을 표면에 드러내고, 사람이 1차 검증자가 된다. 자동 재시도는 silent failure를 만든다.
- **3.2 입장**: 비결정성은 멀티에이전트의 본질. workflow-level idempotency(외부 SOT + 결정론적 게이트 + 재시도 카운터)로 흡수한다.
- **결정 가능 기준**: QA 답변의 SLA 요건. "1시간 이내 답변" 압박이 있으면 3.2, "정확성 최우선, 시간 무관"이면 3.1.

### 충돌 2 — Subagent 활용 깊이
- **3.1 입장**: subagent 1~2개. 호출 1건 = 부모 1턴 소비. 디버깅 단순성 우선.
- **3.2 입장**: 최대 10개 동시[3]. 후보 문서별 분배. verbose output isolation으로 부모 컨텍스트 보호.
- **결정 가능 기준**: 동시 검토 후보 수. 후보 ≤ 3이면 3.1로 충분, 후보 ≥ 5면 3.2가 시간·품질 모두 우위. 단 race condition 회피(파일 분리) 필수.

### 충돌 3 — 검증 게이트 깊이
- **3.1 입장**: L0(결정론적 파일 존재) + 사람 눈검증으로 충분. AgenticWorkflow 4계층 전부 적용은 1인 사용자에게 과중.
- **3.2 입장**: L0/L1/L1.5/L2 4계층 전부 적용. P1 결정론적 검증 14항목 모두 차용[7]. QA의 인용 정확도 강제 요건과 정합.
- **결정 가능 기준**: 답변의 외부 노출 여부. 상사·유관부서에 직접 전달되면 4계층 강제(절대 기준 1: 품질). 본인 메모용이면 L0+L1만.

### 충돌 4 — Fallback 정책 (로컬 제약과의 결합)
- **3.1 입장**: 검색 실패 시 사용자에게 즉시 보고("코퍼스에 없음"). 자동 변형 검색 안 함.
- **3.2 입장**: CRAG의 web search fallback[9] — 로컬 제약 하에선 키워드 변형 + semantic search 변경으로 변환. 4단 폴백 체인 자동 실행.
- **결정 가능 기준**: 코퍼스 완전성에 대한 신뢰. 코퍼스가 자주 갱신되면 3.1(한 번 검색해서 없으면 진짜 없음). 코퍼스가 정적이고 검색어 표현 다양성이 큰 분야면 3.2.

### 충돌 5 — ReAct 루프 깊이
- **3.1 입장**: 직렬 1패스. ReAct 루프는 토큰 폭발 위험.
- **3.2 입장**: 명시적 retry budget(RB1-RB3, ULW 3회/일반 2회)[7] 하에 ReAct 허용. AgenticWorkflow 패턴 차용으로 무한 루프 봉쇄.
- **결정 가능 기준**: 질문의 모호도. 질문 명확하면 3.1, "어떤 규제가 적용되는지부터 결정해야 하는" 경우 3.2.

---

## 두 관점의 합의

**합의 1 — SOT 단일 파일은 양쪽 모두 절대**: AgenticWorkflow 절대 기준 2[5]는 두 관점 모두 그대로 채택. 3.1은 단순 보존, 3.2는 멀티에이전트 race 방지. **합의 결론**: `state.yaml`을 워크플로우 시작 시 생성, 메인 세션만 쓰기.

**합의 2 — 결정론적 검증 게이트(L0)는 모든 답변에 강제**: 인용 파일 존재, 페이지 캡쳐 이미지 존재, 하이퍼링크 well-formed는 LLM 판단 영역이 아니라 Python 결정론. P1 할루시네이션 봉쇄[7]의 핵심. 양쪽 모두 비용 무시하고 채택.

**합의 3 — 부모 세션이 인용 합성·검증 최종 판단자**: subagent 활용 깊이는 다르나, 인용 검증의 최종 게이트는 메인 세션이 수행한다는 점은 동일. 절대 기준 2(단일 쓰기 지점) 정합.

**합의 4 — Adversarial Review(@fact-checker) 활용**: 답변이 외부 노출되는 경우 양쪽 모두 fact-checker subagent 호출 권장. 단 web 접근 필요 시 ⚠️ 로컬 제약 검토.

**합의 5 — ULW Mode 활성화 권장**: QA 직무는 "재시도 1회 부족" 영역. ULW(I-1 Sisyphus Persistence, I-2 Mandatory Decomposition, I-3 Bounded Retry Escalation)는 양쪽 모두에 적용 가능하며, retry budget을 3회로 확장하면 답변 품질 안정화.

**합의 6 — 절대 기준 1(품질) 적용**: 토큰 비용·시간이 더 들어도 인용 정확도 최우선. 1M 컨텍스트 200K premium 임계도 품질 위해 감수[1].

---

## 🅿️ 파킹 로트

다음 항목은 본 보고서에서 결론을 내지 않고 다음 라운드 또는 사용자 결정으로 미뤄둠.

1. **로컬 실행 불변의 정확한 정의**: Claude Code 자체가 클라우드 모델 호출이므로 "로컬 실행"이 (a) 데이터·코퍼스가 로컬에 머묾, (b) 모델 추론도 로컬, 두 의미 중 어느 것인지 사용자 명시 필요. (b)이면 본 워크플로우 전체 재설계(Ollama+Llama+local embed+local rerank).

2. **CRAG evaluator 도입 여부**: T5-large 0.77B 로컬 추론은 가능하나, 한국어 MFDS 가이드 fine-tuning 없이는 OOD. 별도 레인 — 도메인 특화 evaluator 학습 필요성.

3. **fact-checker의 web 접근 정책**: 코퍼스 외 검증이 필요한 인용(예: 산업 트렌드)에서 web 접근 허용 여부. 허용 시 ⚠️ 로컬 불변 위반. 비허용 시 "Unverifiable" 표시 후 사용자 confirm.

4. **답변 캐싱 전략**: 동일·유사 질문 재발 시 의미적 캐시(semantic cache)는 73% 비용 절감 가능[10]. 단 규제 코퍼스 갱신 시 stale risk. 캐시 invalidation 정책 별도 설계.

5. **시계열·트렌드 질문의 분기 워크플로우**: 단일 질문→단일 답변 모델로 부족한 질문 유형. 질문 분류기를 워크플로우 첫 단계에 두어 simple/comparative/temporal/trend 4종으로 라우팅하는 메타 워크플로우 설계 필요.

6. **MRCR 78.3% / 90% 정확 한도와 답변 정확도 100% 요구의 모순**: 1M 컨텍스트의 needle accuracy가 100%가 아니므로[1], "원문 인용 강제 + 100% 정확" 요구는 LLM 단독으로 만족 불가. 결정론적 검증 게이트가 절대 보완재. 본 보고서는 이를 구조적으로만 짚었고, 실제 게이트 구현 스펙은 별도 라운드.

7. **Skill 도구의 활용 가능성**: AgenticWorkflow는 `workflow-generator`, `doctoral-writing` skill 보유. QA 직무용 `qa-staff-officer` skill을 자식 시스템으로 생성하는 경로(부모 DNA 유전)[5][14]는 본 보고서 범위 밖.

---

## 참조

[1] [Claude 1M Token Context Window — MindStudio](https://www.mindstudio.ai/blog/claude-1m-token-context-window-ai-agents) / [Claude Code 1M Context Window: Cost, Limits — ClaudeCodeCamp](https://www.claudecodecamp.com/p/claude-code-1m-context-window) / [Context windows — Claude API Docs](https://platform.claude.com/docs/en/build-with-claude/context-windows)
[2] [Create custom subagents — Claude Code Docs](https://code.claude.com/docs/en/sub-agents) / [Subagents in the SDK — Claude API Docs](https://platform.claude.com/docs/en/agent-sdk/subagents)
[3] [Sub-Agent Task Tool issue #4182 — anthropics/claude-code](https://github.com/anthropics/claude-code/issues/4182) / [Claude Code's Tasks update — VentureBeat](https://venturebeat.com/orchestration/claude-codes-tasks-update-lets-agents-work-longer-and-coordinate-across) / [What Is Anthropic Claude Code Agent Teams — MindStudio](https://www.mindstudio.ai/blog/what-is-claude-code-agent-teams)
[4] [The Agent Reproducibility Paradox — DEV Community](https://dev.to/arkforge-ceo/the-agent-reproducibility-paradox-debugging-non-determinism-in-production-ome) / [7 Multi-Agent Debugging Challenges — Galileo](https://galileo.ai/blog/debug-multi-agent-ai-systems) / [Multi-agent workflows often fail — GitHub Blog](https://github.blog/ai-and-ml/generative-ai/multi-agent-workflows-often-fail-heres-how-to-engineer-ones-that-dont/) / [5 AI Agent Failures in Production — DEV](https://dev.to/nebulagg/5-ai-agent-failures-in-production-and-how-to-fix-them-2nm0)
[5] AgenticWorkflow 프로젝트 내부 — `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/AGENTS.md` §2(절대 기준), §1(DNA 유전 12→9 매핑) / `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/CLAUDE.md` 절대 기준 1·2·3
[6] [The File System Is the New Database — Yuanchang Blog](https://yuanchang.org/en/posts/file-system-personal-os-ai-agents/) / [filesystem-based-agent-state — awesome-agentic-patterns](https://github.com/nibzard/awesome-agentic-patterns/blob/main/patterns/filesystem-based-agent-state.md) / [YAML Files for AI Agents — Empathy First Media](https://empathyfirstmedia.com/yaml-files-ai-agents/)
[7] AgenticWorkflow 프로젝트 내부 — `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/docs/protocols/quality-gates.md` (4계층 게이트 L0/L1/L1.5/L2 + P1 검증 14항목 전체) / `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/docs/protocols/autopilot-execution.md` (Execution Checklist + NEVER DO 19개)
[8] [Performance of RAG on Pharmaceutical Documents — IntuitionLabs](https://intuitionlabs.ai/articles/rag-performance-pharmaceutical-documents) / [MedRAGChecker Claim-Level Verification — arXiv](https://arxiv.org/html/2601.06519v1) / [FACTUM Citation Hallucination — arXiv](https://arxiv.org/pdf/2601.05866)
[9] [Corrective Retrieval Augmented Generation — arXiv 2401.15884](https://arxiv.org/abs/2401.15884) / [CRAG OpenReview ICLR 2025](https://openreview.net/forum?id=JnWJbrnaUE) / [CRAG Implementation with LangGraph — DataCamp](https://www.datacamp.com/tutorial/corrective-rag-crag)
[10] [RAG in Production Deployment Strategies — Coralogix](https://coralogix.com/ai-blog/rag-in-production-deployment-strategies-and-practical-considerations/) / [Master RAG Optimization — Galileo](https://galileo.ai/blog/rag-performance-optimization) / [FinOps in the Age of AI — Finout](https://www.finout.io/blog/finops-in-the-age-of-ai-a-cpos-guide-to-llm-workflows-rag-ai-agents-and-agentic-systems)
[11] [ReAct: Synergizing Reasoning and Acting — arXiv 2210.03629](https://arxiv.org/abs/2210.03629) / [ReAct Pattern — react-lm.github.io](https://react-lm.github.io/) / [ReAct — Google Research Blog](https://research.google/blog/react-synergizing-reasoning-and-acting-in-language-models/)
[12] [ReAct vs Plan-and-Execute — DEV Community](https://dev.to/jamesli/react-vs-plan-and-execute-a-practical-comparison-of-llm-agent-patterns-4gh9)
[13] [Reflexion: Language Agents with Verbal RL — arXiv 2303.11366](https://arxiv.org/abs/2303.11366) / [Reflexion — NeurIPS 2023 Poster](https://neurips.cc/virtual/2023/poster/70114)
[14] AgenticWorkflow 프로젝트 내부 — `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/CLAUDE.md` 존재 이유 — DNA 유전 / `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/skills/workflow-generator/`
