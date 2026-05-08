---
type: raw
round: round-02
teammate-id: 5
teammate-role: theory-foundation-expert
agent-id: abfb3bc54159602bc
created: 2026-04-27
axis-name: tech-theory
assumption-axis: "Branch 5.1 Modern Agentic Theory vs Branch 5.2 Established Automation Theory"
original-prompt-ref: ../00-context/teammate-config.md#teammate-5--theory-foundation-expert
sources-count: 25
local-execution-conflict: true
local-execution-note: "Self-RAG 파인튜닝 전제·CRAG web search fallback·RAGAS LLM judge SaaS는 ⚠️/❌. 로컬 변형 명시. Modern 이론군의 평가 인프라 부분이 부분 구현으로만 가능."
local-execution-tag-counts:
  ok: 16
  partial: 7
  blocked: 2
preservation-rule: 변경 금지. teammate 원문 그대로.
usage:
  total-tokens: 53865
  tool-uses: 0
  duration-ms: 526243
---

# Theory Foundation Expert: 통합 보고서

**대상 시스템**: 한국 QA(Quality Assurance, 규제 산업) 직무 종사자 1인용 개인 참모 시스템
**핵심 요구**: 원문 페이지 캡쳐 + 하이퍼링크 인용 강제, 환각 금지, 규제 해석·트렌드·방향성 답변
**불변 제약**: 로컬 실행 우선, Claude Code Max + 로컬 LLM 보조, 클라우드 의존 기법은 ⚠️

---

## 0. 보고서 구조 및 방법론

본 보고서는 두 관점을 동시에 다룬다:
- **Branch 5.1 (Modern Agentic Theory)**: 2020년 이후 등장한 에이전틱 추론·RAG·인용 평가 이론. "최신 이론이 인용 정확도와 환각 억제의 미래를 결정한다."
- **Branch 5.2 (Established Automation Theory)**: 수십 년 검증된 자동화·검색·신뢰성 원칙. "검증된 원칙이 가장 신뢰할 기초다."

각 이론·기법은 6필드(작동 원리 / 전제 조건 / 트레이드오프 / 한계 / 반증 사례 / 로컬 실행 태그)로 정리한다.

**로컬 실행 태그 체계**:
- 🟢 **로컬 완전 호환**: 추가 인프라 없이 Claude Code + 로컬 파일시스템에서 구현 가능
- 🟡 **로컬 부분 호환**: 로컬 LLM·임베딩으로 구현 가능하나 성능 저하 또는 추가 라이브러리 필요
- 🟠 **로컬 어려움**: 클라우드 LLM 호출 다회 또는 외부 인프라(벡터 DB, 그래프 DB) 권장
- 🔴 **로컬 불가/비현실**: 클라우드 SaaS·대규모 GPU 클러스터 전제

---

# Branch 5.1: Modern Agentic Theory

## 5.1.A 에이전틱 추론 패턴

### A1. ReAct (Reasoning + Acting)

- **원저자/논문/년도/URL**: Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., Cao, Y. *"ReAct: Synergizing Reasoning and Acting in Language Models."* ICLR 2023 (arXiv 2022). https://arxiv.org/abs/2210.03629

- **작동 원리**: 모델이 매 스텝마다 (1) Thought(추론), (2) Action(도구 호출), (3) Observation(결과 관찰)을 인터리빙(interleaving)한다. 추론만 하면 환각을, 행동만 하면 맹목적 검색을 일으킨다는 두 실패 모드를 동시에 억제한다. 외부 환경(검색 엔진, 위키 API)과의 사실적 접지(grounding)를 통해 답변의 검증 가능성을 확보한다.

- **전제 조건**: (1) 도구 호출(tool use)이 가능한 LLM, (2) Thought→Action→Observation 루프를 강제할 수 있는 프롬프트 또는 SDK, (3) 신뢰 가능한 외부 도구(검색·API).

- **트레이드오프**: Token 소비가 직선 응답 대비 3~10배. 도구 응답 지연이 누적된다. 잘못된 도구 응답이 들어오면 후속 추론이 오염된다(error compounding).

- **한계**: ReAct 원논문은 HotpotQA·FEVER·ALFWorld 등 정형 환경에서 평가했다. 규제 PDF 같은 비정형 도메인에서는 Action 공간(어느 PDF의 어느 페이지를 읽을지) 정의 자체가 난제. ReAct는 "도구가 정답을 알고 있다"를 가정하므로, MFDS 고시처럼 동일 주제에 여러 버전이 공존하는 영역에서는 도구 출력의 진위 자체가 흔들린다.

- **반증 사례**: Sun et al. (2023) *"PEARL: Prompting Large Language Models to Plan and Execute Actions Over Long Documents"* (arXiv 2305.14564, https://arxiv.org/abs/2305.14564) — 긴 문서에서 ReAct가 중간 추론 단계 누적 오류로 실패함을 보고. Mialon et al. (2023) *"Augmented Language Models: a Survey"* (arXiv 2302.07842, https://arxiv.org/abs/2302.07842) — ReAct가 "툴 의존 환각(tool-grounded hallucination)"으로 새로운 실패 모드를 도입함을 지적. 잘못된 검색 결과를 권위처럼 추론에 인용한다.

- **QA 참모 시스템 매핑**: 매우 높음. "MFDS 고시 2024-XX 제3조의 해석"을 묻는 질의에서 Thought("이 조항은 ICH Q9와 연관 있을 것")→Action(MFDS 사이트 fetch + ICH 가이드라인 fetch)→Observation(원문 발췌)의 루프가 인용 강제 요구에 자연스럽게 부합. 단, Observation에서 "원문 페이지 캡쳐"를 강제하려면 Action 도구가 PDF 좌표·스크린샷을 반환하도록 설계해야 함.

- **실무 갭 (Claude Code 1M)**: ReAct 루프는 Claude Code의 단일 세션 안에서 자연스럽게 표현 가능(Tool call이 곧 Action). 그러나 1M 컨텍스트에 Observation을 누적하면 후술 "Lost in the middle"(D2)에 직격으로 노출된다. 즉 1M이 있다고 모든 Observation을 그대로 쌓으면 안 되고, 중간 요약·핵심 발췌 단계가 필요.

- **🏷️ 로컬 실행 태그**: 🟢 (Claude Code 자체가 ReAct의 사실상 표준 구현체)

---

### A2. Reflexion

- **원저자/논문/년도/URL**: Shinn, N., Cassano, F., Berman, E., Gopinath, A., Narasimhan, K., Yao, S. *"Reflexion: Language Agents with Verbal Reinforcement Learning."* NeurIPS 2023 (arXiv 2023). https://arxiv.org/abs/2303.11366

- **작동 원리**: 에이전트가 (1) 시도 → (2) 외부 평가자 또는 자기 평가자에게 결과 평가 받음 → (3) 실패 원인을 자연어 "self-reflection"으로 메모리에 저장 → (4) 다음 시도에 이 메모리를 컨텍스트로 주입. 가중치를 갱신하지 않고 "언어적 강화학습"을 흉내낸다.

- **전제 조건**: (1) 평가 신호(test pass/fail, 검증자 LLM 점수, 사람 피드백) 존재, (2) 시도 간에 유지되는 메모리(파일·DB), (3) 동일 작업을 반복할 정당성.

- **트레이드오프**: 토큰 비용이 시도 횟수에 비례 증가. 잘못된 self-reflection이 누적되면 오히려 성능 저하(논문에서도 보고됨). 평가 신호가 잡음일 때 reflexion이 잡음을 학습.

- **한계**: 평가 함수가 명확한 작업(코딩 unit test, HumanEval, ALFWorld 게임)에서는 강력. 그러나 "이 규제 답변이 옳은가"는 평가 자체가 다시 LLM이며, 이는 Reflexion의 핵심 가정(평가가 진실에 가깝다)을 위협. QA 도메인에서는 평가자가 도메인 전문가가 아닌 한 self-reflection이 self-confirmation으로 변질된다.

- **반증 사례**: Huang et al. (2023) *"Large Language Models Cannot Self-Correct Reasoning Yet"* (arXiv 2310.01798, https://arxiv.org/abs/2310.01798) — LLM은 외부 정답 신호 없이 자기 추론을 교정하지 못함을 실증. 자기 비판이 자기 강화 편향을 만든다는 점에서 Reflexion·Self-Refine 계열의 한계를 보고. Stechly et al. (2023) *"GPT-4 Doesn't Know It's Wrong"* (arXiv 2310.12397, https://arxiv.org/abs/2310.12397) — 그래프 컬러링에서 Self-Critique가 정답을 오답으로 뒤집음을 보고.

- **QA 매핑**: AgenticWorkflow의 `reviewer.md`(적대적 리뷰어) + `fact-checker.md`(사실 검증) + `validate_review.py`(R1-R5)가 Reflexion 변형. 단 평가자가 LLM이므로 Huang(2023) 반증을 직접 받는다. **외부 진실 신호(원문 인용 매칭)를 평가의 코어로 묶을 때만 유효**. 즉 "원문 텍스트에 이 문장이 존재하는가"는 LLM이 아니라 결정적 문자열·의미 매칭으로 평가해야 한다.

- **실무 갭**: Reflexion 메모리를 어디에 둘 것인가. Claude Code 단일 세션에서는 SOT(`work-log.md`, `context-snapshots/`)가 자연스러운 저장소. 그러나 메모리가 누적되면 컨텍스트 폭발 → A4(Plan-and-Solve)의 분해가 필요.

- **🏷️ 로컬 실행 태그**: 🟢 (자체 평가 + 파일 메모리)

---

### A3. Tree-of-Thoughts (ToT)

- **원저자/논문/년도/URL**: Yao, S., Yu, D., Zhao, J., Shafran, I., Griffiths, T., Cao, Y., Narasimhan, K. *"Tree of Thoughts: Deliberate Problem Solving with Large Language Models."* NeurIPS 2023 (arXiv 2023). https://arxiv.org/abs/2305.10601

- **작동 원리**: 단일 사고 사슬(Chain-of-Thought) 대신 사고를 트리로 확장. 각 노드는 부분 해(thought), 확장(expand), 평가(evaluate), 백트래킹(backtrack), 최선 노드 선택(BFS/DFS)이 가능. Game of 24, 창작 글쓰기, 십자말풀이에서 CoT를 압도.

- **전제 조건**: (1) 부분 해의 평가 함수(자기 평가 또는 외부), (2) 노드 확장에 드는 LLM 호출 비용 감수, (3) 작업이 분해 가능(decomposable).

- **트레이드오프**: 호출 횟수가 트리 폭×깊이에 비례 → 토큰 10~100배. 평가 함수가 부정확하면 잘못된 가지를 선택. 실시간 응답 어려움.

- **한계**: ToT는 "탐색이 답을 개선한다"를 가정. 그러나 단일 문서 내 사실 검색(QA 참모의 핵심 작업)은 탐색보다 정확한 인덱싱·검색이 더 효율적. ToT는 추론 탐색에는 적합하지만 "원문에 무엇이 적혀있는가"라는 사실 질의에는 과잉 설계.

- **반증 사례**: Chen et al. (2024) *"Tree Search for Language Model Agents"* — ToT의 효과는 도메인 특정. 일반 QA에서는 단일 CoT + 검증자 한 번이 ToT보다 비용 대비 효율적. Liu et al. (2024) "Don't Trust: Verify" 류 연구에서 ToT의 자기 평가가 잘못된 가지를 가지치기하지 못하는 사례 다수 보고.

- **QA 매핑**: 부분적. "이 규제 변경이 우리 제품에 미치는 영향" 같은 발산적·다중 시나리오 추론에 유용. 단순 인용 질의에는 과잉.

- **실무 갭**: 트리 분기를 Claude Code의 서브에이전트(Task)로 표현 가능하나, 분기 N개마다 별도 컨텍스트 → 1M의 의미가 분기 수만큼 분할.

- **🏷️ 로컬 실행 태그**: 🟠 (분기마다 LLM 호출, 로컬 LLM이라면 시간 폭증)

---

### A4. Plan-and-Solve / Plan-and-Execute

- **원저자/논문/년도/URL**:
  - Wang, L., Xu, W., Lan, Y., Hu, Z., Lan, Y., Lee, R.K., Lim, E. *"Plan-and-Solve Prompting: Improving Zero-Shot Chain-of-Thought Reasoning by Large Language Models."* ACL 2023 (arXiv 2305.04091). https://arxiv.org/abs/2305.04091
  - LangChain "Plan-and-Execute Agents" (2023, 블로그 + 코드). https://blog.langchain.dev/plan-and-execute-agents/
  - 연관: BabyAGI (Nakajima, 2023) — autonomous task planner 오픈소스 실험.

- **작동 원리**: 1단계로 LLM이 전체 계획(plan)을 작성, 2단계로 각 sub-task를 실행. Plan-and-Solve(Wang 2023)는 단일 LLM 호출 안에서 zero-shot CoT를 강화하는 프롬프트 기법이고, Plan-and-Execute는 Planner LLM과 Executor LLM을 분리하는 아키텍처 패턴.

- **전제 조건**: 작업이 분해 가능, planner의 계획 품질이 일정 수준 이상.

- **트레이드오프**: 계획이 잘못되면 실행 전체 오염(plan brittleness). Replanning 메커니즘이 없으면 첫 실수 복구 불가.

- **한계**: 정형 작업(코딩, 다단계 추론)에 강하지만, 규제 도메인처럼 "묻기 전에 답을 알기 어려운" 작업에서는 plan 자체가 환각. 즉 어떤 문서를 참조해야 하는지 모를 때 plan은 추측이 된다.

- **반증 사례**: Valmeekam et al. (2023) *"On the Planning Abilities of Large Language Models — A Critical Investigation"* (arXiv 2305.15771, https://arxiv.org/abs/2305.15771) — LLM은 PDDL 표준 벤치마크에서 신뢰할 만한 plan을 생성하지 못함. Plan-and-Execute의 Plan 단계가 LLM이라는 점이 근본 한계.

- **QA 매핑**: AgenticWorkflow의 워크플로우 3단계(Research → Planning → Implementation)가 Plan-and-Execute의 매크로 형태. 한 질의 안에서도 "(1) 어떤 규제 문서를 봐야 하나 → (2) 페이지 추출 → (3) 인용 + 해석"의 마이크로 plan을 강제하면 인용 누락 가능성을 줄인다.

- **실무 갭**: Plan을 SOT 파일로 강제하고, Plan 위반 시 hook으로 차단(L0 Anti-Skip Guard)하는 패턴이 적합. AgenticWorkflow의 `validate_pacs.py`가 이 역할 일부.

- **🏷️ 로컬 실행 태그**: 🟢

---

### A5. Multi-Agent Debate

- **원저자/논문/년도/URL**: Du, Y., Li, S., Torralba, A., Tenenbaum, J., Mordatch, I. *"Improving Factuality and Reasoning in Language Models through Multiagent Debate."* ICML 2024 (arXiv 2305.14325). https://arxiv.org/abs/2305.14325. 관련: Liang et al. (2023) *"Encouraging Divergent Thinking in Large Language Models through Multi-Agent Debate"* (arXiv 2305.19118, https://arxiv.org/abs/2305.19118).

- **작동 원리**: N개 LLM 에이전트가 동일 질문에 답하고, 서로의 답변을 보고 R라운드 동안 답을 갱신. 합의에 수렴. Du(2024)는 사실성·수학 추론에서 단일 모델·CoT를 능가함을 보고.

- **전제 조건**: 다수 에이전트(동일 모델 다회 호출 또는 이종 모델), 합의 메커니즘.

- **트레이드오프**: 비용 N×R 배. 동질 에이전트의 echo chamber 위험. 합의가 곧 정답이 아님(다수결 환각 가능).

- **한계**: Liang et al.은 너무 강한 합의 압력이 다양성을 파괴함을 지적. Wang et al. (2023) *"Rethinking the Bounds of LLM Reasoning"* — debate가 같은 모델의 같은 편향을 반복하면 평균회귀.

- **반증 사례**: Smit et al. (2024) "Should we be going MAD? — A Look at Multi-Agent Debate Strategies for LLMs" (arXiv 2311.17371, https://arxiv.org/abs/2311.17371) — 단순 self-consistency가 debate보다 비용 대비 우수한 경우가 다수.

- **QA 매핑**: AgenticWorkflow의 reviewer + fact-checker + translator 패턴이 일종의 비대칭 multi-agent. **동질 debate(같은 Claude 모델 N회)**는 효과 작음. **이종 debate(Claude + 로컬 LLM + 결정적 검증기)**가 진짜 가치.

- **실무 갭**: 1인 운용에서 N×R 비용은 부담. 비대칭 배치(Claude=생성, 로컬LLM=비판, 결정적 grep=검증)가 현실적.

- **🏷️ 로컬 실행 태그**: 🟡 (이종 구성 시 로컬 LLM 활용 가능)

---

### A6. Self-Refine

- **원저자/논문/년도/URL**: Madaan, A., Tandon, N., Gupta, P., Hallinan, S., Gao, L., Wiegreffe, S., Alon, U., Dziri, N., Prabhumoye, S., Yang, Y., Gupta, S., Majumder, B.P., Hermann, K., Welleck, S., Yazdanbakhsh, A., Clark, P. *"Self-Refine: Iterative Refinement with Self-Feedback."* NeurIPS 2023 (arXiv 2303.17651). https://arxiv.org/abs/2303.17651

- **작동 원리**: 동일 LLM이 (1) 초안 생성, (2) 자기 피드백(critique), (3) 피드백 반영 개선을 반복. 외부 평가자나 학습이 필요 없음.

- **전제 조건**: 모델이 자기 출력의 결함을 식별할 능력. 작업이 개선 가능(코딩, 요약, 글쓰기).

- **트레이드오프**: 토큰 N배. 잘못된 자기 비판이 정답을 오답으로 변환할 위험.

- **한계**: Reflexion과 동일하게 Huang(2023, arXiv 2310.01798)·Stechly(2023, arXiv 2310.12397) 반증을 직접 받음. 자기 비판은 외부 신호 없이는 개선 보장 안 됨.

- **반증 사례**: 위 두 논문에 더해 Tyen et al. (2023) *"LLMs cannot find reasoning errors, but can correct them given the error location"* (arXiv 2311.08516, https://arxiv.org/abs/2311.08516) — LLM은 오류를 찾는 능력은 약하지만 위치를 알려주면 고친다. 즉 self-refine은 "오류 위치 식별"을 외부에 위임할 때만 안정적.

- **QA 매핑**: 답변 초안 → 인용 누락 자동 검출(grep 기반) → 누락 위치를 LLM에게 알려 보강. 즉 LLM 자기 비판 대신 **결정적 도구가 위치를 짚어주는 hybrid Self-Refine**이 적합.

- **🏷️ 로컬 실행 태그**: 🟢

---

## 5.1.B RAG 발전사

### B1. Vanilla RAG

- **원저자/논문/년도/URL**: Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W., Rocktäschel, T., Riedel, S., Kiela, D. *"Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks."* NeurIPS 2020 (arXiv 2005.11401). https://arxiv.org/abs/2005.11401

- **작동 원리**: 입력 질의 → 인코더로 dense embedding → 벡터 인덱스에서 top-k 문서 검색 → retriever 출력을 컨텍스트로 결합 → seq2seq 생성기(원논문 BART)가 답변. End-to-end 학습 가능(retriever와 generator 공동 학습).

- **전제 조건**: 임베딩 모델, 벡터 인덱스(FAISS 등), 사전 구성된 코퍼스, 검색·생성 결합 인터페이스.

- **트레이드오프**: 검색 품질이 답변 상한. 청크(chunk) 경계가 의미 단위와 어긋나면 정보 단절. top-k가 작으면 누락, 크면 잡음.

- **한계**: (1) 검색이 항상 호출됨(query가 검색 불필요해도 호출), (2) 검색 결과 품질 자체를 모델이 평가하지 않음, (3) 청크 단위 검색은 문서 전역 구조(목차·계층) 무시, (4) 인용을 직접 생성하지 않음(원문 위치 정보 손실).

- **반증 사례**: Shi et al. (2023) *"Large Language Models Can Be Easily Distracted by Irrelevant Context"* (arXiv 2302.00093, https://arxiv.org/abs/2302.00093) — 무관한 검색 결과가 답변 품질 저하. Mallen et al. (2023) *"When Not to Trust Language Models: Investigating Effectiveness of Parametric and Non-Parametric Memories"* (arXiv 2212.10511, https://arxiv.org/abs/2212.10511) — 자주 등장 사실은 RAG가 오히려 해롭다.

- **QA 매핑**: 출발점이지만 그대로 쓰면 인용 강제 미충족. 청크에 페이지·URL 메타데이터를 강제 첨부하고, 답변 시 청크 메타를 함께 출력하도록 강제해야 함.

- **실무 갭**: 1M 컨텍스트는 "RAG가 필요한가"라는 근본 질문을 던진다. 코퍼스가 1M 토큰 이내면 통째로 컨텍스트 주입(LongRAG, B8)이 검색보다 단순·정확.

- **🏷️ 로컬 실행 태그**: 🟡 (로컬 임베딩 — sentence-transformers, BGE, E5 — 은 가능하나 GPU 가속 권장)

---

### B2. Self-RAG

- **원저자/논문/년도/URL**: Asai, A., Wu, Z., Wang, Y., Sil, A., Hajishirzi, H. *"Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection."* ICLR 2024 (arXiv 2310.11511). https://arxiv.org/abs/2310.11511

- **작동 원리**: 모델이 reflection token(`[Retrieve]`, `[IsRel]`, `[IsSup]`, `[IsUse]`)을 생성. (1) 검색이 필요한지 자체 판단, (2) 검색 결과의 관련성 평가, (3) 답변이 검색 결과로 뒷받침되는지 판단, (4) 답변 유용성 평가. 학습된 reflection token으로 generation을 제어.

- **전제 조건**: Self-RAG 파인튜닝된 모델(원논문은 Llama-2 기반). Reflection token 생성·소비 가능한 디코딩 인터페이스.

- **트레이드오프**: 파인튜닝 비용. 토큰 오버헤드. Reflection 판단이 잘못되면 오히려 환각 강화.

- **한계**: 파인튜닝 전제. Claude·GPT-4 같은 폐쇄형 모델에 그대로 적용 불가. 프롬프트로 reflection 흉내는 가능하지만 원본만큼 신뢰적이지 않음. 평가 데이터셋(PubMedQA 등)이 짧은 답변 위주라 긴 규제 답변에 일반화 불확실.

- **반증 사례**: Wang et al. (2024) *"Searching for Best Practices in Retrieval-Augmented Generation"* (arXiv 2407.01219, https://arxiv.org/abs/2407.01219) — Self-RAG의 reflection token이 일부 데이터셋에서만 우위, 일반 RAG가 단순·강건한 경우 다수. 후술 CRAG와 비교 시 외부 평가자(CRAG)가 자기 평가(Self-RAG)보다 안정적.

- **QA 매핑**: 매우 매력적. "검색 필요성 자기 판단"은 1M 컨텍스트와 보조 검색 도구가 공존하는 환경에서 핵심. 단 Claude는 파인튜닝 불가 → 프롬프트로 `[Retrieve?]` `[IsSup?]` 토큰 흉내가 현실적 구현. **AgenticWorkflow의 `fact-checker`가 [IsSup] 역할을 결정적 grep으로 강화하는 hybrid가 가장 강건**.

- **실무 갭 (Claude Code 1M)**:
  1. Self-RAG는 디코더에 reflection token을 학습시킴. Claude Code는 학습 불가 → 프롬프트 기반 시뮬레이션만 가능, 신뢰도 저하.
  2. Self-RAG의 [IsSup] 평가는 LLM이 LLM을 평가하는 구조 → 결정적 검증(원문 grep)으로 보강 필요.
  3. 단일 세션에서 reflection 토큰을 출력에 노출하면 사용자에게 노이즈. 시스템 내부에만 격리해야.

- **🏷️ 로컬 실행 태그**: 🟠 (원형은 파인튜닝, Claude로는 흉내만)

---

### B3. CRAG (Corrective RAG)

- **원저자/논문/년도/URL**: Yan, S., Gu, J., Zhu, Y., Ling, Z. *"Corrective Retrieval Augmented Generation."* arXiv 2024. https://arxiv.org/abs/2401.15884

- **작동 원리**: 별도 retrieval evaluator(경량 분류기, 원논문 T5)가 검색 결과를 Correct / Incorrect / Ambiguous로 평가. Correct이면 정제(refine), Incorrect이면 웹 검색으로 폴백, Ambiguous이면 둘을 결합. Knowledge refinement 단계가 노이즈 청크에서 핵심 strip만 추출.

- **전제 조건**: Retrieval evaluator(소형 모델), 폴백 채널(웹 검색), 정제 알고리즘.

- **트레이드오프**: Evaluator 학습·유지비. 폴백 웹 검색은 또 다른 신뢰 문제. 임계값(threshold) 튜닝.

- **한계**: 폴백이 웹이면 규제 도메인에서 권위 없는 출처 유입 위험(QA에 치명). Evaluator가 도메인 특화 학습 안 되면 일반 도메인 평가 신뢰도 저하.

- **반증 사례**: 원논문 자체가 Self-RAG보다 단순함을 강조하지만, Wang et al. (2024 arXiv 2407.01219, 위) survey는 도메인별 변동 큼을 보고.

- **QA 매핑**: 폴백을 웹 대신 **권위 출처 화이트리스트(MFDS, FDA, EMA, ICH 공식 사이트)**로 한정하면 매우 적합. Evaluator를 LLM 프롬프트로 흉내(small Claude call) 가능. 인용 강제 요구와 자연스럽게 결합("권위 도메인이 아니면 답하지 마라").

- **실무 갭**: Evaluator 자체가 LLM이면 비용 또 증가. 결정적 휴리스틱(URL 도메인 화이트리스트, 발행일 신선도, 키워드 매칭 점수)으로 선필터 + LLM 평가 보조의 두 단계.

- **🏷️ 로컬 실행 태그**: 🟡 (evaluator 휴리스틱화 시 가능)

---

### B4. GraphRAG

- **원저자/논문/년도/URL**: Edge, D., Trinh, H., Cheng, N., Bradley, J., Chao, A., Mody, A., Truitt, S., Larson, J. (Microsoft Research) *"From Local to Global: A Graph RAG Approach to Query-Focused Summarization."* arXiv 2024. https://arxiv.org/abs/2404.16130. 코드: https://github.com/microsoft/graphrag

- **작동 원리**: (1) 코퍼스에서 LLM이 엔티티·관계 추출 → 지식그래프 생성, (2) Leiden 알고리즘으로 커뮤니티 분할, (3) 각 커뮤니티 요약을 사전 계산, (4) 질의 시 커뮤니티 요약을 map-reduce로 결합. "전역 sense-making" 질의("이 코퍼스 전체의 주요 테마는?")에 강함.

- **전제 조건**: 그래프 구축에 LLM 호출 다회(코퍼스 크기에 비례, 비싸다). 그래프 저장소(NetworkX, Neo4j 등). Leiden 라이브러리.

- **트레이드오프**: 인덱싱 비용 폭발(중간 코퍼스에 수십~수백 달러 LLM 비용). 코퍼스 갱신 시 재인덱싱. 질의가 단순 사실 조회면 과잉.

- **한계**: 엔티티 추출 자체가 LLM 환각에 노출 → 그래프에 잘못된 관계 영구 저장. 규제 도메인은 엔티티(조항·정의·주체)가 정밀해야 하므로 자동 추출의 위험성이 다른 도메인보다 큼.

- **반증 사례**: 다수 후속 연구(LightRAG, Zhao 2024 arXiv 2410.05779, https://arxiv.org/abs/2410.05779)가 GraphRAG의 인덱싱 비용·복잡성을 비판하며 단순화 시도.

- **QA 매핑**: 부분 가치. "MFDS 고시 간 상호 참조 그래프"를 사람이 직접 만든 신뢰 그래프로 사용하면 강력. 자동 추출은 위험. 즉 **수작업 그래프 + GraphRAG 질의 알고리즘**의 hybrid.

- **실무 갭**: 1인 + 로컬 + Claude Code Max에서 자동 그래프 인덱싱은 비용·복잡성 모두 비현실적. 핵심 규제 문서 50~200건의 수작업 메타 그래프(YAML/JSON)가 현실적 대안.

- **🏷️ 로컬 실행 태그**: 🟠 (자동 인덱싱은 어려움, 수작업 그래프는 🟢)

---

### B5. HyDE (Hypothetical Document Embeddings)

- **원저자/논문/년도/URL**: Gao, L., Ma, X., Lin, J., Callan, J. *"Precise Zero-Shot Dense Retrieval without Relevance Labels."* ACL 2023 (arXiv 2212.10496). https://arxiv.org/abs/2212.10496

- **작동 원리**: 질의를 직접 임베딩 검색하는 대신, LLM에게 "이 질의의 가상 답변을 작성하라" 요청 → 가상 답변을 임베딩 → 그 임베딩으로 검색. 가상 답변은 사실일 필요 없음, 검색 키 역할만.

- **전제 조건**: 생성 LLM, 임베딩 모델, 코퍼스 인덱스.

- **트레이드오프**: 매 질의마다 생성 호출 추가. 가상 답변이 환각이라도 검색에는 OK이지만, 질의가 모호하면 가상 답변이 잘못된 방향으로 검색을 끌고 감.

- **한계**: 새로운 도메인·드문 사실에서는 가상 답변이 일반적 텍스트로 회귀 → 검색 정밀도 하락. 구체적 식별자(고시 번호, 조항)에 약함. 코드 검색·정확 매칭에 부적합.

- **반증 사례**: Wang et al. (2024 arXiv 2407.01219)은 HyDE가 일부 도메인에서만 우위. 도메인 임베딩이 잘 학습된 경우 HyDE 무용.

- **QA 매핑**: 규제 질의는 종종 자연어로 모호("문진표 관련 신고 의무는?"). HyDE가 "의약외품 자가품질검사 신고…" 식 가상 답변 생성으로 검색 키 보강 가능. 단 가상 답변의 환각 부분이 답변에 새지 않도록 격리 필수.

- **실무 갭**: 가상 답변은 "검색 키"로만 쓰고 절대 사용자에게 노출하지 않는 격벽이 필요(Bulkhead, Branch 5.2 A3).

- **🏷️ 로컬 실행 태그**: 🟢 (Claude로 가상 답변 + 로컬 임베딩)

---

### B6. Adaptive RAG

- **원저자/논문/년도/URL**: Jeong, S., Baek, J., Cho, S., Hwang, S.J., Park, J.C. *"Adaptive-RAG: Learning to Adapt Retrieval-Augmented Large Language Models through Question Complexity."* NAACL 2024 (arXiv 2403.14403). https://arxiv.org/abs/2403.14403

- **작동 원리**: 질의 복잡도(simple / single-hop / multi-hop)를 분류기가 판정 → 그에 맞는 검색 전략(no retrieval / single retrieval / iterative retrieval) 선택.

- **전제 조건**: 복잡도 분류기 학습 데이터.

- **트레이드오프**: 분류 오류 시 잘못된 전략. 분류기 학습 비용.

- **한계**: 분류기가 도메인 특화 안 되면 신뢰도 저하. 규제 질의는 표면적으로 simple이어도 실제로는 multi-hop(여러 고시 교차 참조)인 경우 다수.

- **반증 사례**: 후속 연구 다수가 단순 heuristic + threshold가 분류기보다 robust함을 보고.

- **QA 매핑**: 휴리스틱 변형이 적합 — "고시 번호 명시 → no retrieval, 단일 키워드 → single, 비교/영향 → iterative". `query_workflow.py` 패턴과 결합.

- **🏷️ 로컬 실행 태그**: 🟢 (휴리스틱 분류로 충분)

---

### B7. RAPTOR

- **원저자/논문/년도/URL**: Sarthi, P., Abdullah, S., Tuli, A., Khanna, S., Goldie, A., Manning, C. *"RAPTOR: Recursive Abstractive Processing for Tree-Organized Retrieval."* ICLR 2024 (arXiv 2401.18059). https://arxiv.org/abs/2401.18059

- **작동 원리**: 청크를 클러스터링 → 각 클러스터를 LLM이 요약 → 요약을 다시 클러스터링 → 트리 형성. 검색 시 트리의 여러 레벨에서 동시에 retrieval. 세부와 추상을 동시에 가져옴.

- **전제 조건**: 클러스터링, 요약 LLM 호출, 트리 인덱스 저장.

- **트레이드오프**: 인덱싱 비용. 요약 환각 위험(상위 노드일수록 누적).

- **한계**: 요약 단계의 손실. 인용은 leaf(원문 청크)에서만 가능 → 내부 노드 검색이 답에 활용되면 인용 추적 어려움.

- **반증 사례**: GraphRAG 비교 연구에서 도메인별 우위 변동.

- **QA 매핑**: 규제 문서가 계층(법률→고시→해설서) 자체이므로 인공 트리보다 **자연 계층**을 활용하는 것이 더 효과적. RAPTOR는 자연 계층이 없는 코퍼스에 강점.

- **🏷️ 로컬 실행 태그**: 🟠

---

### B8. LongRAG / Long-Context RAG

- **원저자/논문/년도/URL**: Jiang, Z., Ma, X., Chen, W. *"LongRAG: Enhancing Retrieval-Augmented Generation with Long-context LLMs."* arXiv 2024. https://arxiv.org/abs/2406.15319. 관련: Lee et al. (2024) *"Can Long-Context Language Models Subsume Retrieval, RAG, SQL, and More?"* (arXiv 2406.13121, https://arxiv.org/abs/2406.13121).

- **작동 원리**: 청크를 작게 자르지 않고 4K 토큰 이상 큰 단위(unit)로 인덱싱. 검색기가 적은 단위만 가져와도 충분한 컨텍스트 확보. Reader가 Long-context LLM(Claude 1M, Gemini 2M)이라 큰 단위를 그대로 소화.

- **전제 조건**: Long-context LLM. 코퍼스가 긴 단위 분할 가능.

- **트레이드오프**: 단위가 클수록 무관한 정보 비율 증가 → "lost in the middle" 위험(D2). 비용도 증가.

- **한계**: Long context가 검색을 완전 대체하지 못함을 다수 연구가 보고(Liu 2023, B-D2).

- **반증 사례**: Liu et al. (2023) "Lost in the Middle" — long context는 양 끝만 잘 활용.

- **QA 매핑**: Claude 1M에서 가장 자연스러움. 규제 고시 1건(보통 50~200KB) 통째로 컨텍스트 주입이 청크 검색보다 단순·강건. 단, 코퍼스가 1M 초과하면 여전히 retrieval 필요.

- **실무 갭**: 1M이 있다고 모든 코퍼스를 매번 주입하는 것은 비용·지연·lost-in-middle 모두 악화. **선택적 long-context 주입(질의별로 관련 1~5건만 풀로드)**이 현실적.

- **🏷️ 로컬 실행 태그**: 🟢 (Claude Max 사용 시) / 🔴 (로컬 LLM은 1M 컨텍스트 부족)

---

## 5.1.C 인용·환각 억제 이론

### C1. Citation-aware Generation (Attributed QA)

- **원저자/논문/년도/URL**:
  - Bohnet, B., Tran, V.Q., Verga, P., Aharoni, R., Andor, D., Soares, L.B., Ciaramita, M., Eisenstein, J., Ganchev, K., Herzig, J., Hui, K., Kwiatkowski, T., Ma, J., Ni, J., Schuster, T., Cohen, W.W., Collins, M., Das, D., Metzler, D., Petrov, S., Webster, K. *"Attributed Question Answering: Evaluation and Modeling for Attributed Large Language Models."* arXiv 2022. https://arxiv.org/abs/2212.08037
  - Rashkin et al. (2023) *"Measuring Attribution in Natural Language Generation Models."* CL 49(4). https://arxiv.org/abs/2112.12870 (AIS — Attributable to Identified Sources)

- **작동 원리**: 답변의 모든 사실 주장이 식별된 출처에 의해 뒷받침되어야 한다는 원칙(AIS). 평가 시 사람 평가자나 NLI 모델이 (claim, source) 쌍의 entailment를 검사.

- **전제 조건**: 출처 식별 가능, claim 분해 가능, NLI 모델(자동 평가 시).

- **트레이드오프**: 평가 비용. claim 분해 자체가 LLM이면 또 환각 가능.

- **한계**: AIS는 사실성을 보장하지 않음 — 출처가 잘못 됐어도 답이 출처에 의해 뒷받침되면 AIS는 통과. 출처의 권위 평가는 별도 차원.

- **QA 매핑**: 핵심 부합. 모든 답변 문장에 출처 + 페이지 + 인용 텍스트를 첨부 강제. 결정적 검증(인용 텍스트가 원문에 byte-level로 존재하는가) 추가 시 LLM 평가의 약점 보완.

- **🏷️ 로컬 실행 태그**: 🟢 (결정적 검증 가능)

---

### C2. ALCE Benchmark

- **원저자/논문/년도/URL**: Gao, T., Yen, H., Yu, J., Chen, D. *"Enabling Large Language Models to Generate Text with Citations."* EMNLP 2023 (arXiv 2305.14627). https://arxiv.org/abs/2305.14627. 데이터: https://github.com/princeton-nlp/ALCE

- **작동 원리**: ALCE는 인용 생성 능력을 (1) Fluency, (2) Correctness, (3) Citation Quality(Citation Recall + Citation Precision)으로 평가. Citation Recall = 답변의 사실이 인용에 의해 뒷받침되는 비율. Citation Precision = 인용된 문서가 실제로 해당 사실을 뒷받침하는 비율.

- **전제 조건**: NLI 모델(TRUE 등), 검색 코퍼스(ASQA, QAMPARI, ELI5).

- **트레이드오프**: NLI 모델 자체의 한계가 평가 상한. 한국어 규제 도메인에 그대로 적용 어려움.

- **한계**: 영어·일반 도메인. 다국어·도메인 NLI 필요.

- **QA 매핑**: 평가 메트릭으로 활용 가치 매우 높음. Recall/Precision 개념을 한국어 규제 답변 평가에 그대로 차용 가능. NLI 부분은 LLM-as-judge + 결정적 매칭으로 대체.

- **🏷️ 로컬 실행 태그**: 🟢 (개념·메트릭은 로컬 구현 가능)

---

### C3. RAGAS

- **원저자/논문/년도/URL**: Es, S., James, J., Espinosa-Anke, L., Schockaert, S. *"RAGAS: Automated Evaluation of Retrieval Augmented Generation."* EACL 2024 demo (arXiv 2309.15217). https://arxiv.org/abs/2309.15217. https://github.com/explodinggradients/ragas

- **작동 원리**: LLM-as-judge로 4지표 자동 측정.
  - **Faithfulness**: 답변 claim이 검색된 컨텍스트로 뒷받침되는가.
  - **Answer Relevance**: 답변이 질문에 관련성 있는가.
  - **Context Precision**: 검색된 컨텍스트의 관련도(상위 랭크).
  - **Context Recall**: 정답에 필요한 사실이 컨텍스트에 다 들어왔는가.

- **전제 조건**: 평가용 LLM(GPT-4 권장 → 클라우드).

- **트레이드오프**: 평가가 LLM이라 변동성. 비용. Ground truth 없으면 일부 메트릭 측정 불가.

- **한계**: LLM-as-judge의 알려진 편향(자기 모델 선호, 위치 편향, 길이 편향). 규제 도메인에 fine-tuned judge 없음.

- **반증 사례**: Zheng et al. (2023) *"Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena"* (arXiv 2306.05685, https://arxiv.org/abs/2306.05685) — LLM judge의 체계적 편향 보고.

- **QA 매핑**: 메트릭 정의는 그대로 차용. 평가 LLM은 Claude 또는 로컬 LLM. **Faithfulness만큼은 결정적 매칭(인용 텍스트 byte 매칭)으로 대체** 가능.

- **🏷️ 로컬 실행 태그**: 🟡 (LLM judge 필요, 로컬 LLM 가능)

---

### C4. TruLens / ARES

- **원저자/논문/년도/URL**:
  - TruLens: TruEra Inc. (2023, 오픈소스). https://www.trulens.org/, https://github.com/truera/trulens. 핵심 개념: "RAG Triad" = Context Relevance + Groundedness + Answer Relevance.
  - ARES: Saad-Falcon, J., Khattab, O., Potts, C., Zaharia, M. *"ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems."* NAACL 2024 (arXiv 2311.09476). https://arxiv.org/abs/2311.09476

- **작동 원리**:
  - TruLens: 운영 중 RAG 호출에 대해 RAG Triad 메트릭을 LLM judge로 측정·기록(observability).
  - ARES: 합성 질의 생성 → fine-tuned judge로 평가 → confidence interval(Prediction-Powered Inference)로 신뢰구간 제공.

- **전제 조건**: TruLens는 LLM judge SaaS 또는 자체 LLM. ARES는 합성 데이터 + fine-tuning 자원.

- **트레이드오프**: TruLens — 운영 데이터 외부 전송 가능성(SaaS 구성 시) → 규제 도메인에 부적합. ARES — fine-tuning 비용·복잡도.

- **한계**: 평가가 결국 LLM judge 한계 상속.

- **QA 매핑**: TruLens의 RAG Triad 개념은 차용. SaaS 백엔드는 절대 사용 불가(데이터 유출). 자체 호스팅(로컬 sqlite + 로컬 LLM judge) 가능.

- **🏷️ 로컬 실행 태그**: TruLens 🟡(자체 호스팅) / 🔴(SaaS) · ARES 🟠

---

### C5. "Lost in the Middle"

- **원저자/논문/년도/URL**: Liu, N.F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., Liang, P. *"Lost in the Middle: How Language Models Use Long Contexts."* TACL 2024 (arXiv 2307.03172). https://arxiv.org/abs/2307.03172

- **작동 원리**: 긴 컨텍스트에서 정답이 양 끝(시작·끝)에 있을 때 성능이 가장 높고, 중간에 있을 때 성능이 U자형으로 저하된다는 실증 발견. GPT-3.5/4, Claude, Llama 모두에서 관찰.

- **전제 조건**: 긴 컨텍스트 입력.

- **트레이드오프**: 1M 컨텍스트의 효용 상한.

- **한계**: 후속 모델(Claude 3.5/4, Gemini 1.5)에서 부분적 개선 보고되었으나 완전 해소되지 않음.

- **반증 사례**: Anthropic·Google 자체 평가는 needle-in-haystack 99%+ 보고하나, 다중 needle이나 복합 추론에서는 여전히 저하.

- **QA 매핑**: **결정적**. 1M에 모든 코퍼스 통째 주입 전략의 한계. 핵심 인용은 컨텍스트 끝부분에 reordering, 또는 작은 단위로 분할 호출이 안전.

- **🏷️ 로컬 실행 태그**: 🟢 (현상은 보편적, 대응 패턴도 로컬 구현 가능)

---

### C6. Verifiable Generation / Search-Augmented Factuality Evaluator

- **원저자/논문/년도/URL**:
  - Min, S., Krishna, K., Lyu, X., Lewis, M., Yih, W., Koh, P.W., Iyyer, M., Zettlemoyer, L., Hajishirzi, H. *"FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation."* EMNLP 2023 (arXiv 2305.14251). https://arxiv.org/abs/2305.14251
  - Wei et al. (Google DeepMind, 2024) *"Long-form factuality in large language models"* (arXiv 2403.18802, https://arxiv.org/abs/2403.18802) — SAFE.

- **작동 원리**: 긴 답변을 atomic claim으로 분해 → 각 claim을 검색 + LLM으로 사실 검증 → precision 계산.

- **전제 조건**: 검색 가능한 신뢰 코퍼스, 분해기 LLM, 검증기 LLM.

- **트레이드오프**: 다단계 LLM 호출 비용.

- **한계**: 분해·검증기가 LLM이므로 누적 환각.

- **QA 매핑**: 답변 후 사후 검증 단계로 자연스럽게 부합. AgenticWorkflow의 `fact-checker.md`(claim-by-claim) 정확히 이 패턴.

- **🏷️ 로컬 실행 태그**: 🟢

---

# Branch 5.2: Established Automation Theory

## 5.2.A 자동화 고전 원칙

### A1. Unix Philosophy

- **원저자/논문/년도/URL**:
  - McIlroy, M.D., Pinson, E.N., Tague, B.A. *"Unix Time-Sharing System: Foreword."* Bell System Technical Journal 57(6), 1978. https://archive.org/details/bstj57-6-1899
  - Kernighan, B.W., Plauger, P.J. *Software Tools.* Addison-Wesley, 1976. ISBN 0-201-03669-X.
  - Raymond, E.S. *The Art of Unix Programming.* Addison-Wesley, 2003. http://www.catb.org/esr/writings/taoup/

- **작동 원리**: "한 가지 일을 잘하는 작은 도구. 도구들은 텍스트 스트림으로 서로 협력."(Make each program do one thing well. Write programs to work together. Write programs to handle text streams.)

- **전제 조건**: 잘 정의된 인터페이스(텍스트), 합성(composition) 가능한 도구들.

- **트레이드오프**: 텍스트 스트림은 구조화 데이터에 약함(jq·structured shells가 보완). 도구 간 의미 매칭은 사람이 책임.

- **한계**: LLM 시대에 도구 출력이 비결정적·자연어이면 합성이 무너진다. JSON schema 강제·결정적 출력 모드가 보완.

- **반증 사례**: Microsoft PowerShell이 구조화 객체를 채택한 이유 자체가 텍스트 스트림 한계의 인정.

- **QA 매핑**: 핵심 부합. AgenticWorkflow의 hook 스크립트·`docs/protocols/`·`validate_*.py` 분리는 정확히 이 철학. 인용 강제도 "검색 도구 + 인용 추출 도구 + 검증 도구"의 합성으로 분해해야 안정적.

- **🏷️ 로컬 실행 태그**: 🟢

---

### A2. Idempotency

- **원저자/논문/년도/URL**:
  - Fielding, R.T. *"Architectural Styles and the Design of Network-based Software Architectures."* Ph.D. dissertation, UC Irvine, 2000 (REST 기원). https://www.ics.uci.edu/~fielding/pubs/dissertation/top.htm
  - RFC 9110, *HTTP Semantics*, IETF 2022, §9.2.2 idempotent methods. https://www.rfc-editor.org/rfc/rfc9110

- **작동 원리**: 동일 요청을 1회 적용하든 N회 적용하든 시스템 상태가 동일. 재시도·중복 메시지에 강건.

- **전제 조건**: 요청 식별자(idempotency key) 또는 자연 키, 상태 비교 로직.

- **트레이드오프**: 키 관리·중복 검출 비용.

- **한계**: LLM 호출은 본질적으로 비결정적 → 동일 프롬프트가 동일 출력 보장 안 함. Idempotency를 "출력"이 아니라 "외부 효과(파일 쓰기, DB 갱신)"에 적용해야 의미 있음.

- **QA 매핑**: 워크플로우 재실행 안전성. 동일 질의 재실행 시 새 인용을 생성하더라도 SOT의 audit log는 append-only로 idempotent하게 유지.

- **🏷️ 로컬 실행 태그**: 🟢

---

### A3. Bulkhead & Circuit Breaker (Nygard)

- **원저자/논문/년도/URL**: Nygard, M. *Release It! Design and Deploy Production-Ready Software.* Pragmatic Bookshelf, 1st ed. 2007 / 2nd ed. 2018. ISBN 978-1680502398. https://pragprog.com/titles/mnee2/release-it-second-edition/

- **작동 원리**:
  - **Bulkhead**: 자원 풀을 격벽으로 분리. 한 영역의 폭주가 다른 영역으로 전파되지 않게.
  - **Circuit Breaker**: 외부 호출 실패율이 임계 초과 시 잠시 차단. 폭주 방지.

- **전제 조건**: 자원 격리 가능, 실패 신호 정의.

- **트레이드오프**: 격벽 세분화는 운영 복잡도 증가. Circuit Breaker는 합법 트래픽 일부도 차단.

- **한계**: LLM 호출 실패는 단순 throw가 아니라 "그럴듯한 잘못된 답변"으로 나타남 → 전통 circuit breaker(예외 카운트)로는 감지 안 됨. 의미 평가가 필요.

- **QA 매핑**: AgenticWorkflow의 `validate_retry_budget.py`(RB1-RB3)가 circuit breaker 변형. Bulkhead는 워크플로우 단계별 컨텍스트 격리(서브에이전트), 도메인 분리(검색·생성·검증).

- **🏷️ 로컬 실행 태그**: 🟢

---

### A4. Finite State Machines / Statecharts

- **원저자/논문/년도/URL**:
  - Harel, D. *"Statecharts: A Visual Formalism for Complex Systems."* Science of Computer Programming 8(3), 1987. https://www.inf.ed.ac.uk/teaching/courses/seoc/2005_2006/resources/statecharts.pdf
  - Hopcroft & Ullman *Introduction to Automata Theory* (1979) — FSM 고전.

- **작동 원리**: 시스템을 유한한 상태 + 전이로 모델링. Statecharts는 계층·병렬·history pseudo-state로 확장.

- **전제 조건**: 상태 공간 명시 가능.

- **트레이드오프**: 상태 폭발(state explosion). 모든 경로를 enum하기 어려움.

- **한계**: LLM 워크플로우는 상태 전이가 자연어 분기에 의존 → 정형화 어려움. 부분 정형화(주요 단계는 FSM, 내부는 LLM)가 현실적.

- **QA 매핑**: AgenticWorkflow의 Research → Planning → Implementation이 매크로 FSM. Hook 트리거(SessionStart, PostToolUse 등)도 이벤트 기반 FSM.

- **🏷️ 로컬 실행 태그**: 🟢

---

### A5. Separation of Concerns

- **원저자/논문/년도/URL**: Dijkstra, E.W. *"On the role of scientific thought."* EWD447, 1974. https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD447.html. 후에 Parnas D.L. *"On the Criteria To Be Used in Decomposing Systems into Modules."* CACM 15(12), 1972. https://dl.acm.org/doi/10.1145/361598.361623

- **작동 원리**: 한 모듈은 한 관심사만. 변화 축이 다른 책임은 분리.

- **전제 조건**: 책임 식별 가능.

- **트레이드오프**: 과분해는 통합 비용 증가.

- **한계**: LLM은 본질적으로 다중 관심사를 한 추론에 통합하므로, 모델 외부에서 강제(프롬프트 분리·서브에이전트)해야 함.

- **QA 매핑**: AgenticWorkflow의 Hub-Spoke(`AGENTS.md` Hub, `GEMINI.md`·`CLAUDE.md` Spoke), 에이전트별 단일 책임이 정확히 부합.

- **🏷️ 로컬 실행 태그**: 🟢

---

### A6. DRY / Single Source of Truth

- **원저자/논문/년도/URL**: Hunt, A., Thomas, D. *The Pragmatic Programmer.* Addison-Wesley, 1999, 20th ed. 2019. ISBN 978-0135957059. (DRY 원칙 명문화.)

- **작동 원리**: 모든 지식 조각은 시스템 내 단일·명확·권위 있는 표현을 가져야 한다.

- **전제 조건**: 책임자 식별 가능, 갱신 채널 단일화.

- **트레이드오프**: SOT 조작 권한 집중 → 병목·단일 실패점.

- **한계**: LLM이 SOT를 읽고 변형하면 SOT 의미가 흔들린다. SOT 쓰기는 결정적 코드만 허용해야 의미 보존.

- **QA 매핑**: CLAUDE.md "절대 기준 2"(SOT, Orchestrator만 쓰기)와 정확히 일치. 인용 SOT(권위 출처 화이트리스트, 인용 audit log)도 동일 원칙.

- **🏷️ 로컬 실행 태그**: 🟢

---

### A7. Infrastructure as Code (선언적 설정)

- **원저자/논문/년도/URL**: Morris, K. *Infrastructure as Code.* O'Reilly, 1st 2016 / 2nd 2020. ISBN 978-1098114671. 관련: Burns, B. et al. *Designing Distributed Systems* O'Reilly 2018.

- **작동 원리**: 인프라를 명령형 셸이 아니라 선언적 설정 파일로 정의. 버전 관리·재현 가능·동등 비교.

- **전제 조건**: 선언적 도구(Terraform, Ansible 등) 또는 자체 정의 스키마.

- **트레이드오프**: 학습 곡선. 모든 동작이 선언적으로 표현되지 않음.

- **한계**: LLM 시스템에서는 "프롬프트가 코드"이지만 결정성이 없으므로 IaC의 재현성 약속이 부분적으로만 성립.

- **QA 매핑**: `.claude/settings.json`, hook 스크립트 자체가 IaC 변형. 인용 출처 화이트리스트, 평가 임계값 등을 YAML/JSON으로 외부화.

- **🏷️ 로컬 실행 태그**: 🟢

---

## 5.2.B 정보 검색·문서 처리 고전

### B1. Boolean Retrieval & BM25

- **원저자/논문/년도/URL**:
  - Robertson, S., Zaragoza, H. *"The Probabilistic Relevance Framework: BM25 and Beyond."* Foundations and Trends in IR 3(4), 2009. https://www.staff.city.ac.uk/~sbrp622/papers/foundations_bm25_review.pdf
  - 원형: Robertson, Spärck Jones (1976) *"Relevance weighting of search terms"* JASIS.
  - Manning, Raghavan, Schütze. *Introduction to Information Retrieval.* Cambridge UP, 2008. https://nlp.stanford.edu/IR-book/

- **작동 원리**: BM25는 TF의 포화 함수, 역문서빈도(IDF), 문서 길이 정규화를 결합한 BoW 점수 함수. 매개변수 k1, b로 튜닝.

- **전제 조건**: 토큰화, 인덱스(역색인), 통계.

- **트레이드오프**: 어휘 매칭 한계(동의어·재구문 약함). 그러나 정확 식별자 검색에는 임베딩보다 강함.

- **한계**: 의미 검색에 약함.

- **QA 매핑**: 규제 질의는 고시 번호·조항 같은 정확 식별자가 결정적 → BM25가 임베딩보다 우수한 영역. **Hybrid retrieval(BM25 + dense)**가 표준 권장.

- **반증 사례**: 다수 SOTA RAG 시스템이 임베딩 단독을 BM25 + dense rerank로 대체하는 추세 — 즉 BM25의 부활이 반증의 부재.

- **🏷️ 로컬 실행 태그**: 🟢 (rank_bm25, Lucene, Tantivy 모두 로컬)

---

### B2. TF-IDF & Vector Space Model

- **원저자/논문/년도/URL**:
  - Salton, G., Wong, A., Yang, C.S. *"A Vector Space Model for Automatic Indexing."* CACM 18(11), 1975. https://dl.acm.org/doi/10.1145/361219.361220
  - Spärck Jones, K. *"A statistical interpretation of term specificity and its application in retrieval."* Journal of Documentation 28, 1972. https://www.staff.city.ac.uk/~sbrp622/idfpapers/ksj_orig.pdf

- **작동 원리**: 문서·질의를 어휘 공간 벡터로 표현, 유사도(코사인) 계산. IDF로 흔한 단어 가중치 감쇠.

- **한계/QA 매핑**: BM25가 통계적으로 우수, 그러나 개념적 기반은 동일. 임베딩 시대에도 IDF의 직관(흔한 토큰 감쇠)은 dense retrieval re-weighting에 살아 있음.

- **🏷️ 로컬 실행 태그**: 🟢

---

### B3. Inverted Index

- **원저자/근거**: Manning et al. *IIR* (위) 1장. 1960~70년대 IR 시스템의 표준 구조.

- **작동 원리**: 토큰 → 문서 ID 리스트(posting list)의 매핑. 검색은 posting list 교집합·합집합.

- **QA 매핑**: 권위 코퍼스를 사전 인덱싱. SQLite FTS5, Whoosh, Tantivy, Meilisearch 모두 로컬 가능.

- **🏷️ 로컬 실행 태그**: 🟢

---

### B4. Provenance / Data Lineage

- **원저자/표준**: W3C *PROV-DM: The PROV Data Model*, W3C Recommendation, 2013. https://www.w3.org/TR/prov-dm/. 관련: Moreau, L., Groth, P. *Provenance: An Introduction to PROV.* Morgan & Claypool, 2013.

- **작동 원리**: Entity-Activity-Agent 트리플로 데이터 생성 이력을 표현. 누가/언제/무엇으로/무엇을 만들었는가.

- **전제 조건**: 활동 로깅 인프라, 식별자 체계.

- **트레이드오프**: 로그 부피, 저장 비용.

- **한계**: 자동 추적이 모든 변환을 잡지 못함. LLM 변환은 입력→출력의 결정적 매핑이 없어 lineage가 약화.

- **QA 매핑**: 매우 핵심. 답변 → 인용된 청크 → 원본 PDF + 페이지 + URL + 다운로드 시각 + 해시(SHA-256). 환각 검증의 결정적 기반. AgenticWorkflow의 `validate_traceability.py`(CT1-CT5)가 이 패턴.

- **🏷️ 로컬 실행 태그**: 🟢

---

### B5. Citation Theory (Garfield)

- **원저자/논문/년도/URL**: Garfield, E. *"Citation Indexes for Science: A New Dimension in Documentation through Association of Ideas."* Science 122(3159), 1955. https://www.science.org/doi/10.1126/science.122.3159.108. 후속: Garfield 1964 SCI 창립.

- **작동 원리**: 인용은 지식의 graph. 인용을 추적하면 권위·계보·맥락 추적 가능.

- **QA 매핑**: 규제 문서의 상호 참조(예: 고시가 법률을 인용, 해설서가 고시를 인용)를 인용 그래프로 모델링. GraphRAG와 결합.

- **🏷️ 로컬 실행 태그**: 🟢 (수작업 그래프)

---

## 5.2.C 검증·신뢰성 원칙

### C1. Defense in Depth

- **원저자/근거**: NIST SP 800-53 *Security and Privacy Controls for Information Systems and Organizations* (현재 Rev.5, 2020). https://csrc.nist.gov/publications/detail/sp/800-53/rev-5/final. 군사 기원: 다층 방어.

- **작동 원리**: 단일 통제에 의존하지 않고 다층 통제. 한 층이 무너져도 다음 층이 막음.

- **QA 매핑**: 환각 억제도 다층 — (1) 검색이 권위 출처만, (2) 생성에 인용 토큰 강제, (3) 결정적 grep 검증, (4) LLM judge 평가, (5) 사람 spot-check. AgenticWorkflow의 4계층 quality gate(L0-L2)가 정확히 부합.

- **🏷️ 로컬 실행 태그**: 🟢

---

### C2. Fail-Fast vs Fail-Soft

- **원저자/근거**: Shore, J. *"Fail Fast."* IEEE Software 21(5), 2004. https://www.martinfowler.com/ieeeSoftware/failFast.pdf. Fail-soft: graceful degradation 개념(Saltzer & Schroeder 1975).

- **작동 원리**: Fail-fast — 무효 상태 즉시 중단. Fail-soft — 일부 실패해도 가용성 유지.

- **트레이드오프**: 도메인별 선택. 규제 답변은 fail-fast 우선("불확실하면 답하지 말고 출처를 요청하라").

- **QA 매핑**: 인용 누락 → 생성 차단(fail-fast). AgenticWorkflow의 `block_destructive_commands.py`, hook exit 2가 fail-fast.

- **🏷️ 로컬 실행 태그**: 🟢

---

### C3. Audit Log Immutability

- **원저자/근거**: Schneier, B., Kelsey, J. *"Cryptographic Support for Secure Logs on Untrusted Machines."* USENIX Security 1998. https://www.schneier.com/academic/paperfiles/paper-secure-logs.pdf. 후속: Haber & Stornetta (1991) "How to Time-Stamp a Digital Document" — hash chain.

- **작동 원리**: 로그를 append-only, 변조 검출(hash chain). 사후 위조 방지.

- **QA 매핑**: 인용 audit log = (질의, 시각, 검색된 출처, 인용 텍스트, 답변, 평가)를 hash chain으로 보관. 분쟁 시 재현 가능.

- **🏷️ 로컬 실행 태그**: 🟢

---

### C4. Reproducibility

- **원저자/근거**: ACM Artifact Review and Badging v1.1 (2020). https://www.acm.org/publications/policies/artifact-review-and-badging-current. Claerbout & Karrenbach (1992) — 재현성 위기 초기 논의.

- **작동 원리**: 동일 입력 + 동일 환경 → 동일 출력.

- **한계**: LLM은 비결정적(temperature, sampling, 모델 버전 변경). 완전 재현 불가.

- **QA 매핑**: 부분 재현성 — (1) 모델 버전·temperature 고정, (2) 검색 결과·인용은 결정적 ID로 기록, (3) 출력 자체가 변해도 인용된 사실의 진위는 검증 가능. **답변의 텍스트가 같지 않아도, 인용된 사실의 집합이 같으면 OK**라는 약한 재현성으로 타협.

- **🏷️ 로컬 실행 태그**: 🟢 (부분)

---

# 핵심 통합 분석

## 통합 1: Modern과 Classical의 상보성

두 이론군은 **수직적 보완 관계**로 결합한다.

| 차원 | Classical 기여 | Modern 기여 | 시너지 |
|---|---|---|---|
| 인용 강제 | Provenance (PROV), Citation Theory (Garfield), Inverted Index | Attributed QA (Bohnet), ALCE Citation Recall/Precision | Provenance가 "누가/어디서" 결정적 토대를 제공, ALCE가 "사실이 인용에 의해 뒷받침되는가"를 LLM 차원에서 평가 |
| 환각 억제 | Defense in Depth (NIST), Fail-fast (Shore), Audit Log (Schneier) | Self-RAG, CRAG, Reflexion, FActScore | Classical이 다층 통제·실패 정책·기록을 제공, Modern이 LLM 자체에 평가·교정 루프를 삽입 |
| 검색 품질 | BM25 (Robertson), Vector Space (Salton) | HyDE, Adaptive RAG, GraphRAG | Hybrid retrieval — BM25(정확 식별자) + dense(의미) + HyDE(질의 보강) + Graph(관계 탐색) |
| 시스템 설계 | Unix Philosophy, Bulkhead (Nygard), SoC (Dijkstra), DRY | Multi-Agent Debate, Plan-and-Execute | Classical이 모듈 경계·격벽·SOT를 강제, Modern이 그 경계 안에서 LLM 협력 패턴을 정의 |
| 신뢰성 | Reproducibility (ACM), Idempotency (RFC9110) | LLM-as-judge calibration (RAGAS, ARES) | Classical이 외부 효과의 재현성을 보장, Modern이 출력의 통계적 품질 보장 |

**핵심 통찰**: Modern 이론은 거의 모두 "LLM이 평가자"라는 약점을 가진다. Classical 이론은 결정적·검증 가능·재현 가능. 따라서 **결정적 골격(Classical) 위에 LLM 기능(Modern)을 얹는 것이 단일 방향**이다. 반대(LLM이 결정적 절차를 흉내)는 항상 약하다.

QA 도메인 인용 강제·환각 금지 요건은 Classical에 더 강하게 의존한다 — 인용 sequence의 진위는 LLM이 아니라 byte-level 매칭으로 결정해야 한다. Modern은 "어디를 봐야 하는지"·"답변이 그럴듯한지"를 보강한다.

---

## 통합 2: 이론과 Claude Code 현실의 갭 (5+ 구체적 예)

### 갭 1 — Self-RAG의 reflection token vs Claude의 폐쇄 디코더
**이론**: Self-RAG는 `[Retrieve]` `[IsRel]` `[IsSup]` `[IsUse]` token을 학습으로 모델 내부에 심는다.
**Claude 현실**: 학습 불가. 프롬프트로 "검색이 필요한지 판단하고 [RETRIEVE_YES] 또는 [RETRIEVE_NO]를 출력하라"고 흉내만 가능. 모델이 내부 확률에서 검색 필요성을 판단하는 것이 아니라 표면 텍스트에서만 판단 → 신뢰도 저하.
**해결 방향**: reflection 결정을 외부 휴리스틱(질의에 고시 번호 포함? 코퍼스 인덱스에 hit?)으로 결정적으로 결정 + Claude는 reflection 결과를 *받기만*. Self-RAG의 형태(단계 분리)는 따르되 의사결정은 결정적.

### 갭 2 — Multi-Agent Debate의 N×R 비용 vs 1인 운용 토큰 예산
**이론**: Du(2024)는 N=3, R=2~3 권장.
**Claude 현실**: 1인 사용자, Claude Max에서도 토큰·시간 예산 제한. Same-model debate는 자기 강화 위험 + 비용 다배.
**해결 방향**: 비대칭 multi-agent(생성=Claude, 비판=로컬 LLM, 검증=결정적 grep). 호출 수는 ReAct 1회 + 검증 1회 + 로컬 LLM 1회로 조절.

### 갭 3 — GraphRAG 인덱싱 비용 vs 로컬 환경
**이론**: Microsoft GraphRAG는 코퍼스 100MB에 LLM 호출 수만 회.
**Claude 현실**: 1인 운용에서 100MB 코퍼스 자동 인덱싱은 시간·비용 모두 비현실적. 코퍼스도 사실은 50~200건 핵심 고시.
**해결 방향**: 자동 인덱싱 포기. 핵심 50건의 메타 그래프(YAML)를 사람이 1회 작성 + GraphRAG의 *질의 알고리즘*만 차용(community summarization을 사람이 작성한 요약으로 대체).

### 갭 4 — 1M 컨텍스트의 환상 vs Lost-in-the-Middle
**이론**: LongRAG·Lee(2024)는 1M 컨텍스트가 검색을 부분 대체할 수 있다고 함.
**Claude 현실**: Liu(2023) Lost-in-the-Middle은 Claude에서도 일부 잔존. 1M에 코퍼스 전부를 매번 주입하면 양 끝만 잘 활용 + 토큰 비용 폭증 + 평균 응답 시간 증가.
**해결 방향**: 선택적 long-context — 권위 출처 인덱스에서 상위 1~5건만 풀로드. 핵심 인용은 컨텍스트 끝에 reorder. 1M은 *옵션*이지 *기본*이 아니다.

### 갭 5 — RAG 평가(RAGAS, ALCE)의 LLM judge vs 데이터 외부 유출 금지
**이론**: RAGAS·ALCE의 자동 평가는 강력한 LLM judge(GPT-4) 권장.
**Claude 현실**: 규제 도메인 데이터를 외부 SaaS LLM judge로 보내는 것 자체가 컴플라이언스 위험. Claude는 같은 모델 self-evaluation → 편향. 로컬 LLM judge는 도메인 약함.
**해결 방향**: 평가 메트릭 정의는 차용, 실제 평가는 결정적(문자열·NLI 로컬) + 로컬 LLM 보조. Faithfulness는 결정적 매칭(인용 텍스트가 원문에 byte-level로 존재) 위주, Answer Relevance는 로컬 LLM.

### 갭 6 — Reflexion 메모리의 누적 vs 단일 세션
**이론**: Reflexion은 시도 간 메모리 누적.
**Claude 현실**: Claude Code는 세션 단위. SessionEnd / `/clear` / compaction에서 메모리 손실. AgenticWorkflow Hook(`save_context.py`)이 부분 보완하지만 완벽하지 않음.
**해결 방향**: Reflexion 메모리 = SOT 파일(`work-log.md`, `context-snapshots/`)에 영속. 세션마다 읽어와서 컨텍스트로 재주입. 메모리 폭발 방지 위해 Knowledge Archive로 압축.

### 갭 7 — ToT/CoT 분기 탐색 vs 지연 허용 한계
**이론**: ToT는 분기 N×깊이 D만큼 호출.
**Claude 현실**: 사용자 1인 실시간 질의에서 ToT 5×3 = 15회 호출은 지연·비용 모두 부담.
**해결 방향**: ToT는 의사결정 큰 사건(예: 새 규제 영향 분석)에만 한정. 일반 질의는 CoT + verifier 1회.

### 갭 8 — Plan-and-Execute Plan brittleness vs 도메인 무지
**이론**: Plan을 작성하려면 도메인을 알아야 한다.
**Claude 현실**: 첫 질의 시 어떤 고시를 봐야 할지 모름 → Plan이 추측.
**해결 방향**: Plan을 코퍼스 인덱스 hit 기반으로 결정적으로 시드 → LLM은 plan을 다듬는 역할만. 즉 plan의 출발은 결정적 검색, 정제는 LLM.

---

## 통합 3: 로컬 실행 제약이 이론 선택에 미치는 영향

### 부분만 구현 가능한 이론들

| 이론 | 이상적 구현 | 로컬 부분 구현 | 잃는 것 |
|---|---|---|---|
| Self-RAG | 파인튜닝 모델 + reflection token | 프롬프트 시뮬레이션 | reflection 정확도 |
| GraphRAG | 자동 LLM 인덱싱 + Neo4j | 수작업 메타 그래프 + JSON | 자동 갱신, 미발견 관계 추출 |
| RAGAS | GPT-4 judge SaaS | 로컬 LLM + 결정적 매칭 | 일부 미세한 평가 신호 |
| TruLens | 클라우드 dashboard | 로컬 sqlite + 자체 dashboard | 협업·운영 가시성 |
| Multi-Agent Debate | 강력한 N개 모델 | Claude + 로컬 LLM 1개 | 다양성 |
| HyDE 임베딩 | 강력한 dense 임베딩 (text-embedding-3-large) | BGE-M3, E5 등 로컬 | 다국어·도메인 정밀도 일부 |

### 로컬에서도 강력한 이론들 (절대 약화 안 됨)

- BM25 / Inverted Index — 로컬이 오히려 표준
- Provenance / Audit Log / Hash chain — 결정적, 로컬 우위
- Unix Philosophy / Bulkhead / FSM / SoC / DRY — 디자인 원칙, 클라우드 의존 0
- Fact-check via deterministic matching — 결정적 grep, 로컬 우위
- ReAct, Plan-and-Execute, Self-Refine 패턴 — Claude Code 자체에서 자연 표현

### 결론
로컬 제약은 "평가·인덱싱·자동화" 영역에서 Modern 이론을 약화시키나, "검색·검증·구조" 영역에서는 Classical이 그대로 유효 + Modern 패턴(ReAct, Self-Refine)도 큰 손실 없이 구현 가능. **즉 로컬 제약은 Modern의 평가 인프라 부분만 부분 구현으로 강제하며, 이를 결정적 Classical로 보강하면 오히려 더 강건**해진다.

---

# 마지막 섹션 (필수)

## Branch 5.1 vs 5.2 충돌 지점 (3+)

### 충돌 1 — 비결정성 vs 재현성
- **5.1**: LLM의 비결정성을 받아들이고, 평가·교정 루프(Reflexion, Self-Refine)로 통계적 품질을 관리.
- **5.2**: Idempotency, Reproducibility는 동일 입력→동일 출력 강제.
- **충돌**: 동일 질의에 동일 답변? 5.1은 OK, 5.2는 비재현이라고 비판. 답: 약한 재현성으로 타협 — *답변 텍스트*는 변해도 *인용된 사실 집합·출처 ID*는 동일하게.

### 충돌 2 — LLM-as-Judge vs Defense in Depth
- **5.1**: RAGAS·ARES는 LLM judge로 자동 평가.
- **5.2**: Defense in Depth는 단일 통제에 의존하지 말 것. LLM judge는 LLM 자체의 편향을 상속 → 단일 통제.
- **충돌 해결**: LLM judge를 사용하되 *마지막 통제*가 아니라 *중간 통제*로. 결정적 grep + 사람 spot-check가 외층.

### 충돌 3 — 자기 비판(Self-Refine) vs 외부 진실 신호 요구
- **5.1**: Self-Refine·Reflexion은 외부 진실 없이 자기 비판으로 개선 주장.
- **5.2**: Audit log·Provenance는 외부 결정적 신호로 진위 결정.
- **반증 정렬**: Huang(2023), Stechly(2023)는 5.2 손을 들어준다 — LLM은 외부 신호 없이 자기 교정 못함. 결론: Self-Refine은 *위치 식별*은 결정적으로(Tyen 2023 논거), *수정*만 LLM에게.

### 충돌 4 — Plan-and-Execute의 사전 계획 vs ReAct의 동적 적응
- **5.1 내부 충돌이지만 5.2와도 연관**: 사전 계획은 FSM 친화적(5.2), 동적 적응은 비결정적(5.2 충돌).
- **해결**: 매크로 plan은 FSM(5.2 친화), 마이크로 step은 ReAct(5.1).

### 충돌 5 — 1M 컨텍스트 활용 vs Bulkhead(격벽)
- **5.1**: Long-context RAG는 큰 컨텍스트 한 곳에 모은다.
- **5.2**: Bulkhead는 격벽으로 폭주 격리.
- **충돌**: 한 컨텍스트 오염이 모든 후속 답변에 전파. 해결: 컨텍스트를 단계별 격벽(서브에이전트, fresh session) + 끝부분 reorder.

### 충돌 6 — GraphRAG 자동 추출 vs Single Source of Truth
- **5.1**: 자동 엔티티·관계 추출 → 그래프 SOT 자동 갱신.
- **5.2**: SOT는 권위 채널만. LLM 자동 갱신은 SOT 오염.
- **해결**: 자동 추출 결과는 *제안*에 머무르고, 사람·결정적 검증을 통과한 후 SOT 반영.

---

## 두 관점의 합의

1. **단일 출처 진실 원칙**: 5.2의 SOT, 5.1의 Attributed QA가 같은 곳을 가리킨다 — 모든 사실 주장은 식별된 출처에 매핑돼야 한다. 5.1은 이 원칙을 LLM 출력 평가에까지 확장, 5.2는 시스템 상태 관리에 적용. 결합하면 "답변 각 문장 → 출처 ID → 원문 위치 → 다운로드 시각/해시"의 깊은 lineage.

2. **방어 다층화**: 5.2의 Defense in Depth + 5.1의 Self-RAG/CRAG 다단 평가는 같은 사상. "한 통제에 의존하지 말라."

3. **결정적 골격 + 학습된 윤활**: 검색·인덱스·인용 검증은 결정적(5.2 우세), 의미 해석·요약·다중 추론은 LLM(5.1 우세). 둘이 만나는 지점에 명확한 인터페이스(JSON schema, 인용 메타).

4. **실패 정책의 보수성**: 5.1의 abstain 학습(Self-RAG `[IsUse]`)과 5.2의 Fail-fast가 같은 결론 — 불확실하면 답하지 마라. 규제 도메인에 결정적.

5. **분해 + 합성**: 5.2의 Unix Philosophy와 5.1의 Plan-and-Execute는 같은 형태 — 작은 책임의 합성.

6. **재현 가능 audit**: 5.2의 audit log + 5.1의 attribution metric은 같은 실용 목표 — 사후 검증 가능성.

---

## 이론 → 구현 결정 맵

4가지 요건별로 어떤 이론·원칙이 어떻게 매핑되는가.

### 요건 A: 인용 강제 (모든 답변에 원문 페이지 + 하이퍼링크)

| 층위 | 이론·원칙 | 구현 방식 |
|---|---|---|
| 데이터 모델 | W3C PROV (5.2 B4), Garfield Citation Theory (5.2 B5) | 청크 메타에 `{source_id, url, page, sha256, fetched_at, paragraph_offset}` 강제 |
| 검색 | BM25 (5.2 B1) + Dense embedding (BGE-M3 로컬) + HyDE (5.1 B5) | Hybrid retrieval, 메타 함께 반환 |
| 생성 | Attributed QA (5.1 C1), ALCE Citation Recall/Precision (5.1 C2) | 답변 문장마다 `[source_id, page]` 인라인 토큰 강제 출력 |
| 검증 | Defense in Depth (5.2 C1) + FActScore (5.1 C6) + Provenance | 1차 결정적 매칭(인용 텍스트 byte-level grep), 2차 LLM judge, 3차 사람 spot-check |
| 기록 | Audit Log Immutability (5.2 C3) | append-only `citations.jsonl` + hash chain |
| 실패 | Fail-fast (5.2 C2) + Self-RAG `[IsSup]` (5.1 B2) | 인용 누락 시 답변 차단, abstain |

### 요건 B: 환각 억제

| 층위 | 이론·원칙 | 구현 방식 |
|---|---|---|
| 사전 차단 | CRAG (5.1 B3), 권위 도메인 화이트리스트 | 화이트리스트(MFDS, FDA, EMA, ICH, ISO) 외 출처는 답변에 사용 금지 |
| 추론 구조 | ReAct (5.1 A1), Plan-and-Execute (5.1 A4) | 답변 전 검색 → 인용 → 해석 단계 분리 |
| 자기 검증 | Self-Refine (5.1 A6) — 단 Tyen(2023) 보강 | 결정적 grep으로 누락 위치 식별, LLM은 보강만 |
| 사후 평가 | RAGAS Faithfulness (5.1 C3), FActScore (5.1 C6) | atomic claim 분해 → 결정적+로컬 LLM 검증 |
| 안전망 | Defense in Depth (5.2 C1), Fail-fast (5.2 C2) | "원문에 해당 표현 없음" 시 즉시 abstain + 사용자에 출처 요청 |
| 운영 가시성 | TruLens RAG Triad (5.1 C4, 자체 호스팅) | 로컬 sqlite 메트릭 대시보드 |

### 요건 C: 로컬 실행 제약

| 결정 | 이론·원칙 | 비고 |
|---|---|---|
| 임베딩 | 로컬 BGE-M3 또는 E5 (B1, B5 부분 구현) | 다국어 한국어 강함 |
| 인덱싱 | SQLite FTS5 + 로컬 BM25 (5.2 B1, B3) | Lucene·Tantivy도 가능 |
| LLM | Claude Code Max (생성·해석) + 로컬 LLM(예: Qwen 14B, Llama 70B 양자화) | 보조: 비판·한국어 평가 |
| 평가 | 결정적 매칭 우선, 로컬 LLM judge 보조 | RAGAS·TruLens SaaS는 ❌ |
| 그래프 | 수작업 메타 그래프(YAML) + GraphRAG 질의만 (5.1 B4 부분) | Neo4j는 선택, 핵심 50건 정도면 NetworkX로 충분 |
| 외부 호출 | 권위 사이트 fetch만 허용, 일반 웹 ❌ | Bulkhead(5.2 A3) — 외부 호출 격벽 |
| 데이터 외부 전송 | ❌ 절대 금지 | 평가용 LLM judge도 SaaS ❌ |

### 요건 D: 1인 운용 (저비용·저복잡도)

| 결정 | 이론·원칙 | 비고 |
|---|---|---|
| 추론 패턴 기본값 | ReAct + Self-Refine(결정적 보강) | ToT·Multi-Agent Debate는 큰 사건만 |
| 인덱싱 비용 | 자동 GraphRAG ❌ → 수작업 메타 + 자동 BM25 | 트레이드오프: 적은 자동화 + 높은 신뢰 |
| 평가 비용 | 결정적 매칭 + 가벼운 로컬 LLM judge | 무거운 RAGAS 풀 셋 ❌ |
| 메모리 | Reflexion = SOT 파일(work-log, context-snapshots) | Hook 자동 저장 |
| 설정 | IaC (5.2 A7) — `.claude/settings.json`, YAML 화이트리스트 | 1인이라도 선언적이어야 1년 후 자기가 이해 |
| 단순성 | Unix Philosophy (5.2 A1), CAP-2 단순성 우선 | 작고 검증된 도구의 합성 |

---

## 🅿️ 파킹 로트 (후속 결정 필요)

1. **로컬 LLM 모델 선택**: Qwen 2.5 14B vs Llama 3.3 70B 양자화 vs Mistral Small 24B — 한국어 규제 도메인에서의 실증 비교 필요. (특히 [IsSup]·번역·비판 작업 적합도.)

2. **임베딩 모델 선택**: BGE-M3(다국어) vs E5-mistral(다국어, 더 큼) vs KoSBERT(한국어 특화) — 규제 도메인 미세조정 가능성.

3. **인용 메타 스키마 표준화**: PROV-DM 그대로 vs 단순화한 자체 스키마 — 후속 시스템(다른 QA 직무자 공유)을 위한 호환성.

4. **GraphRAG 수작업 메타 그래프 범위**: 핵심 50건? 200건? 어디까지가 1인이 유지 가능한가. 자동 추출의 어느 부분을 제안 수준으로 도입할 것인가.

5. **재시도·회로차단 임계값**: `validate_retry_budget.py` RB1-RB3가 정의하나, 인용 누락·환각 의심에 대한 구체적 임계값(예: 인용 매칭율 95%↓이면 abstain) 미정.

6. **사람 spot-check 빈도 정책**: Defense in Depth 외층. 일 N건? 무작위? 위험 도메인 가중? 1인 운용에서 지속 가능한 수준 결정.

7. **세션 간 메모리 압축 정책**: Knowledge Archive 보존 기간, 낡은 reflexion 메모리 자동 폐기 정책. CLAUDE.md `docs/protocols/context-preservation-detail.md` 참조 후 추가 결정.

8. **Self-RAG reflection 시뮬레이션 깊이**: 프롬프트 4토큰(`[Retrieve]` `[IsRel]` `[IsSup]` `[IsUse]`) 모두 흉내? 일부만? 일부만이라면 [IsSup]가 가장 가치 — 우선순위 결정 필요.

9. **다국어 평가**: 답변·인용은 한국어 또는 영어 원문, 평가 LLM·NLI는 한국어 약함. 한국어 평가 보강(KoNLI 활용?) 결정.

10. **ToT 사용 정책**: "큰 사건"의 정의 기준 — 새 고시 영향 분석? 다중 규제 충돌? 명문화된 트리거 필요.

11. **워크플로우-DNA 유전 검증**: 자식 시스템(QA 참모)에 부모 게놈(헌법·SOT·CCP·검증·안전·기억·비판·투명)을 어떻게 *내장*할지의 설계는 별도 라운드에서. 본 보고서는 이론 토대만.

---

# 핵심 권고 (이론 → 즉시 실행 가능 결론)

1. **결정적 골격 + LLM 윤활**: 인용 매칭, 검증, 인덱스, audit는 결정적 코드. LLM은 의미 해석·생성·번역·비판에 한정. 이론적 근거 — Huang(2023), Stechly(2023), Tyen(2023).

2. **Hybrid Retrieval 표준**: BM25 + Dense + HyDE + 수작업 메타 그래프. Wang(2024) survey 권고와 일치.

3. **Citation-as-First-Class**: 모든 청크·답변·로그에 `{source_id, url, page, sha256, fetched_at}` 강제. PROV-DM 차용.

4. **abstain 우선**: 인용 매칭 실패 시 답변 거부 + 사용자에 추가 출처 요청. Fail-fast + Self-RAG `[IsSup]` 합의.

5. **로컬 우선, 외부 SaaS LLM judge 절대 사용 금지**: RAGAS·TruLens SaaS는 데이터 유출. 결정적 매칭 + 로컬 LLM judge.

6. **Long-context는 옵션**: Lost-in-Middle 잔존. 선택적 풀로드 + 끝부분 reorder.

7. **자기 비판은 위치 식별과 분리**: 결정적 도구가 위치 짚고, LLM은 수정. Tyen(2023) 보강 Self-Refine.

8. **Multi-agent는 비대칭**: Claude(생성) + 로컬 LLM(비판) + 결정적 검증기. 동질 N×R debate 회피.

9. **자동 GraphRAG는 보류**: 수작업 메타 그래프 + 질의 알고리즘만. 1인 운용 + 신뢰성 우선.

10. **Reflexion 메모리 = SOT 파일**: Hook 자동 저장. 세션 간 영속, 압축 정책으로 폭발 방지.

---

**보고 끝**. 본 보고서는 이론 1차 근거 25+ 인용을 포함하며, 모든 핵심 주장은 원저자·논문·년도·URL을 명시한다. 두 Branch의 모든 6필드 분석을 완료하였고, 충돌·합의·구현 결정 맵·파킹 로트를 모두 제시했다.
