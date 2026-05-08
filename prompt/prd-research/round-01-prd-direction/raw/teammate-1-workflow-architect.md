---
type: raw
round: round-01
teammate-id: 1
teammate-role: workflow-architect
agent-id: acd10a4b705e15a9b
created: 2026-04-26
assumption-axis: "API-LLM 의존(A) vs 완전 오프라인 로컬 LLM(B)"
original-prompt-ref: ../00-context/teammate-config.md#teammate-1--workflow-architect
sources-count: 22
local-execution-conflict: true
local-execution-note: "Branch A 권고 일부 포함 (Claude API 사용). 절대 기준 ②와 충돌 가능 — 사용자 Q-β 결정 대기."
preservation-rule: 변경 금지. teammate 원문 그대로.
usage:
  total-tokens: 57895
  tool-uses: 16
  duration-ms: 253432
---

# Workflow Architect 심층조사 리포트
## 백신/바이오 QA AI 컨설팅 Agent — 로컬 실행 워크플로우 구조 설계

**작성 관점**: Teammate 1 (Workflow Architect)
**산출물 성격**: PRD 방향 결정용 사전 리서치, 구현 명세 아님
**전제**: 사용자는 아직 구현 방식 미정 → "선택지 + 근거 + 트레이드오프" 제시

---

## 0. 본 리포트의 사고 프레임 (Executive Frame)

본 시스템의 워크플로우 구조 결정은 본질적으로 **"LLM 추론을 어디서 하는가"**라는 단 하나의 축으로 귀결되며, 이 축이 나머지 모든 설계(에이전트 격리·SOT 동기화·감사 추적·도메인 정확도)를 종속변수로 만든다. 이는 단순한 인프라 선택이 아니라 **GMP 컴퓨터화 시스템 검증(CSV) 범주 자체를 결정**하는 결정이다. EU GMP Annex 22 초안(2025-07 공개, 2026 확정 예정)이 "생성형 AI 및 LLM은 GMP 핵심 기능에서 배제"를 명시했기 때문에, 본 시스템이 닿는 영역은 처음부터 **자문(advisory)·드래프팅(drafting)·검토 보조(review-aid)** 영역으로 한정되어야 하며, 결재·승인·release 결정은 인간 QA가 유지해야 한다. 이 제약이 두 Branch 모두에 동일하게 적용된다.

따라서 본 리서치의 진짜 질문은 "어느 Branch가 더 빠르냐"가 아니라 **"어느 Branch가 GMP 감사 가능성과 도메인 정확도를 동시에 충족할 수 있는가"**이다.

---

## 1. Branch A 분석 — Claude API + 로컬 오케스트레이션

### 1.1 파이프라인 기본 단위

Claude Code를 오케스트레이터로 사용할 경우 본 프로젝트의 기존 자산(`.claude/agents/`, `.claude/hooks/scripts/`, `workflow-generator` 스킬)을 그대로 재사용 가능하다. 파이프라인 단위는 다음 4계층으로 정의된다:

- **L1 — Task Block**: workflow.md 단일 step (예: "Step 3: SOP §6.2 deviation 항목 추출"). SOT의 `outputs.step-N`로 산출물 1:1 매핑.
- **L2 — Sub-agent Invocation**: `@reviewer`, `@fact-checker`, `@translator` 등 격리된 컨텍스트 윈도우에서 실행. Claude Code 공식 문서상 sub-agent는 자체 200K 컨텍스트(Opus의 경우 1M까지)를 가지며, 부모 컨텍스트를 오염시키지 않는다.
- **L3 — Agent Team (실험적)**: `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` 플래그가 필요한 v2.1.32+ 기능. Team Lead 1 + Teammate N 구조로 병렬 작업 분배. 본 PRD 작성 자체가 이미 이 패턴을 사용 중.
- **L4 — Workflow Run**: workflow.md 전체 실행 1회. SOT(state.yaml) 1개에 모든 단계 진행 상태가 누적.

### 1.2 분기·반복·실패 복구

Hooks 시스템은 25개 lifecycle 지점에서 결정론적 가드를 실행할 수 있다. 본 프로젝트에는 이미 `validate_pacs.py`, `validate_review.py`, `validate_traceability.py` 등 14개 검증 스크립트가 구성되어 있고, 4계층 품질 보장(L0 Anti-Skip → L1 Verification → L1.5 pACS Self-Rating → L2 Calibration)이 SOT 스키마 8항목 검증과 결합되어 있다. GMP 관점에서 이 구조는 **결정론적 검증 레이어가 비결정론적 LLM 출력을 감싸는 sandwich 패턴**을 자연스럽게 형성하므로 Annex 22의 "정적 결정론 모델 우선 + LLM은 비핵심 영역 한정" 원칙과 정합된다.

분기는 (i) Hook의 `exit 2` 차단, (ii) sub-agent의 verdict 기반 conditional invocation, (iii) `current_step` 재실행으로 표현된다. Claude Code 자체에는 일반 GUI 워크플로우 엔진의 조건 분기 노드가 없으므로 분기는 항상 SOT 상태 + Hook 검증의 조합으로 흉내내야 한다 — 이것이 본 시스템의 가장 중요한 아키텍처 제약이다.

### 1.3 CLAUDE.md 구성 전략

**계층적 분할이 정답**. 단일 CLAUDE.md는 200K 컨텍스트의 헤드룸을 잠식한다. 본 프로젝트의 기존 패턴(CLAUDE.md = TOC, AGENTS.md = 방법론 SOT, docs/protocols/*.md = 상세 명세, on-demand 참조)을 그대로 도메인에 확장한다:

```
CLAUDE.md                     # 경량 진입점
AGENTS.md                     # 모든 에이전트 공통
domain/
  ├── gmp-baseline.md         # KGMP/EU GMP/cGMP 공통 규칙
  ├── annex-22-constraints.md # AI 사용 GMP 제약 (LLM 배제 영역)
  ├── alcoa-plus.md           # 데이터 무결성 9속성
  ├── csv-gamp5.md            # CSV 카테고리 분류 + 검증 V-model
  └── 21cfr-part11.md         # 전자기록·전자서명 11.10/11.30/11.50/11.70
lifecycle/
  ├── rd-qa.md                # protocol review, tech transfer
  ├── pilot-qa.md             # pilot batch QA
  ├── gmp-qa.md               # SOP, batch record review, deviation, CAPA, change control
  └── ra-cmc.md               # Module 3 S/P, IND/NDA/BLA
```

각 작업이 시작될 때 워크플로우가 필요한 도메인 파일만 sub-agent 컨텍스트에 주입하면 토큰 예산이 보존된다.

### 1.4 .claude/ 디렉터리 설계

기존 자산을 GMP 컨텍스트로 확장한다. 신규 sub-agent 후보:

| 에이전트 | 역할 | 기존 reuse |
|---|---|---|
| `@gmp-reviewer` | SOP/batch record/deviation 검토, ALCOA+ 위반 탐지 | `reviewer.md` 패턴 |
| `@cmc-drafter` | Module 3 S/P 섹션 초안 작성 | 신규 |
| `@regulatory-citer` | ICH Q7-Q10/FDA/EMA/KGMP 인용 추적, claim-by-claim | `fact-checker.md` 확장 |
| `@deviation-classifier` | Critical/Major/Minor 분류 + CAPA 트리거 | 신규 |
| `@audit-trail-writer` | 모든 LLM 출력에 ALCOA+ 메타데이터 부착 | 신규, Hook 연동 |
| `@translator` | 영-한 번역, KGMP 용어 사전 | 기존 그대로 |

신규 Hooks:

- `PostToolUse(Edit|Write)`: `attach_audit_metadata.py` — 산출물에 timestamp/user/version/source-citation 자동 부착(ALCOA+ Attributable, Legible, Contemporaneous, Original, Accurate)
- `PreToolUse(Edit on regulated_artifacts/*)`: `enforce_change_control.py` — 변경 사유 + 영향 평가 미기재 시 차단
- `Stop`: `generate_validation_log.py` — IQ/OQ/PQ 패턴의 실행 증거 누적

### 1.5 멀티 Teammate 실행 — 격리·충돌 방지·통합

Agent Teams의 알려진 한계는 명시적이다: (1) `/resume`·`/rewind`가 in-process teammate를 복원 못함, (2) task 상태가 lag되어 dependent task가 멈출 수 있음, (3) lead 1개당 team 1개, (4) nested team 불가, (5) 병렬 토큰 소비가 rate limit의 주된 제약. 본 프로젝트의 SOT 단일 파일 + Orchestrator 단독 쓰기 원칙(절대 기준 2)은 위 제약 (2)를 완화하는 자연스러운 회피책이다. 병렬 sub-agent는 **읽기만** 하고 결과를 Team Lead에게 반환, Team Lead만이 SOT를 갱신한다. 파일 충돌이 우려되는 코드 변경 작업은 git worktree 격리(Claude Code의 `isolation: "worktree"` 옵션)로 해결.

### 1.6 GMP 도메인 특성 반영

- **감사 추적**: 모든 Hook 실행 로그를 append-only로 누적 → ALCOA+ Contemporaneous + Original 충족
- **변경 통제**: workflow.md 자체가 SOP 등가물이 되며, DECISION-LOG.md(이미 존재)가 변경 영향 평가 문서로 기능
- **전자서명**: Claude API는 자체 서명 기능 없음 → 본 시스템은 "draft + human e-sign 연계"로 우회. 실제 서명은 외부 eQMS(예: Veeva Vault, MasterControl)와 sneakernet/CSV-export 연동으로 분리. **이 한계를 PRD에 명시 필수**.
- **Annex 22 적합성**: LLM이 release 결정에 직접 닿지 않도록 워크플로우 상 마지막 step은 항상 "human reviewer sign-off" gate.

### 1.7 강점·한계

**강점**: (i) Claude의 long-context + 도구 호출 정확도가 sub-agent 패턴에 압도적, (ii) 본 프로젝트의 기존 14개 검증 스크립트·4계층 품질 게이트를 그대로 활용, (iii) BFCL 기준 상위 모델 확보(Llama 3.1 405B의 0.885를 능가).
**한계**: (i) **"로컬 전용" 정의 위배 가능성** — Claude API 호출은 외부 송신이며, GMP에서 환자 데이터/제조 데이터가 포함된 경우 데이터 거주성·BAA 이슈 발생, (ii) Claude 모델 deprecation 시 검증 재수행 필요(GAMP 5 change control), (iii) Anthropic 약관/요금/가용성에 종속.

### 1.8 복잡도 (정량 추정)

| 구성요소 | 복잡도 | 추정 LOC/문서량 |
|---|---|---|
| 도메인 CLAUDE.md 계층 | 중 | 4-6k 단어 × 8개 파일 |
| sub-agent 신설(6개) | 중 | 각 200-400 LOC + 프롬프트 1-2k 단어 |
| GMP 전용 Hooks(3개) | 낮음 | 각 150-300 LOC, 기존 패턴 재사용 |
| Audit trail 스키마 | 중 | JSON Schema + validator 400 LOC |
| eQMS 연동 어댑터 | 높음 | 상용 시스템별 별도(범위 외 가능) |

### 1.9 Top 5 필수 요소 (Branch A)

1. **append-only audit log + Hook 자동 부착** — Annex 11/Part 11 충족의 1차 증거
2. **계층적 도메인 CLAUDE.md** — 컨텍스트 토큰 보존 + 도메인 정확도
3. **`@regulatory-citer` claim-by-claim 검증** — 할루시네이션 봉쇄, KI 스키마 검증과 연동
4. **인간 sign-off gate를 워크플로우 종단에 강제** — Annex 22 LLM 배제 조항 우회 메커니즘
5. **DECISION-LOG.md 기반 변경 통제** — workflow.md 자체의 GAMP 5 카테고리 4(설정 가능 패키지) 등급 운영

---

## 2. Branch B 분석 — 완전 오프라인 로컬 LLM

### 2.1 핵심 인식: Claude Code 자체 사용 불가

Claude Code는 Claude API에 의존하므로 Branch B에서는 **오케스트레이터 자체를 교체**해야 한다. 후보:

| 오케스트레이터 | 로컬 실행성 | 도구 호출 성숙도 | GMP 적합성 |
|---|---|---|---|
| LangGraph + Ollama | 높음 — 공식 가이드 다수 | 중 (모델 의존) | 중 — 그래프가 SOP 흐름과 매핑 가능 |
| AutoGen (MS) | 높음 | 중 | 낮음 — 다중 에이전트 대화가 감사 추적과 충돌 |
| CrewAI | 중 | 낮음-중 | 낮음 — 에이전트 자율성이 변경 통제와 상충 |
| 자체 Python 오케스트레이터 | 매우 높음 | 통제 가능 | 높음 — 결정론적 흐름 보장 가능 |

LangGraph의 cyclic graph + supervisor 패턴이 본 프로젝트의 4계층 품질 게이트와 가장 가까우나, **본 프로젝트의 기존 Hook·sub-agent·SOT 자산이 즉시 폐기**된다는 점이 큰 매몰비용이다.

### 2.2 로컬 LLM의 현실적 한계 (2025-2026 시점)

- **컨텍스트 윈도우**: Llama 3.3 70B = 128K, Qwen 2.5 72B = 128K, DeepSeek-R1 = 128K. Claude 200K/1M에 비해 절반 이하. 본 프로젝트의 컨텍스트 보존 시스템(스냅샷·RLM·증분 저장)이 더욱 절실해짐.
- **추론 속도**: 70B 모델은 RTX 4090 24GB 단일 GPU에서 Q4 양자화 시 5-15 tok/s. 사용자 로컬 환경에서 멀티 에이전트 병렬은 GPU 병목으로 사실상 직렬화됨.
- **도구 호출 정확도**: BFCL V4 기준 Llama 3.1 405B = 0.885 (최상위), 70B급 오픈소스는 0.75-0.82 범위. Claude/GPT 대비 10-15%p 낮음. 본 프로젝트의 14개 검증 스크립트가 결정론적으로 보완하므로 실용 가능.
- **VRAM**: 70B Q4 = 약 48GB. 단일 RTX 4090(24GB)으로는 분할 로딩 + CPU offload 필수, 속도 저하 심각. 사용자가 RTX 6000 Ada 48GB 또는 듀얼 GPU 보유 시에만 실용적.

### 2.3 한국어/GMP 도메인 정확도

Korean Pharmacist Licensing 벤치마크(2025-04, medRxiv)에서 Llama 3 70B = 79.3(영역 번역본), Qwen 2 72B = 76.6(원본 한국어). 두 모델 모두 합격선 통과. Qwen 2.5/3 시리즈는 한국어·중국어·일본어 기술/법률 문서에서 95% 용어 정확도 보고. 약사 시험은 통과 가능하나 **KGMP/Annex 1 레벨의 세부 조항 인용은 검증되지 않음**. 본 시스템은 `@regulatory-citer` 에이전트 + 결정론적 인용 DB(Python으로 구축한 ICH/FDA/EMA/KGMP 조항 색인)로 LLM 출력을 후처리해야 한다.

### 2.4 멀티 에이전트 패턴 가능성

70B급 모델은 단일 long-context 추론에는 강하지만, **다단계 sub-agent 호출에서 계획 실패율이 누적**된다(BFCL multi-turn 카테고리). 본 시스템의 4계층 품질 게이트가 단일 에이전트의 출력을 결정론적으로 검증·반복시키는 구조이므로 "멀티 에이전트"보다 **"단일 에이전트 + 강한 검증 루프"**가 Branch B의 현실해다. 이는 Branch A의 화려한 sub-agent 분업과 대조된다.

### 2.5 GMP 적합성 — 의외의 강점

- **데이터 거주성**: 환자 데이터·제조 데이터가 외부로 송신되지 않음 → 21 CFR 11.10(c) 시스템 보안 + EU GDPR 정합성에서 Branch A보다 우월.
- **결정론 강화**: 모델 weight + seed 고정 시 동일 입력 → 동일 출력 보장 가능. Annex 22의 "정적 결정론 모델" 요구를 더 가깝게 충족.
- **모델 deprecation 부재**: 한 번 다운로드한 weight는 영구 보존 가능. CSV 재검증 주기 ↓.

### 2.6 강점·한계

**강점**: (i) 데이터 거주성 완전 충족, (ii) Annex 22 결정론 요구 더 근접, (iii) 운영 비용 0(전기료 제외), (iv) 모델 영구 동결 가능.
**한계**: (i) Claude Code·기존 자산 전량 재구축, (ii) 도구 호출 정확도 10-15%p 손실, (iii) 멀티 에이전트 패턴 약화, (iv) 사용자 하드웨어 투자 필수(48GB+ VRAM 또는 Mac Studio 128GB+ unified memory), (v) 한국 GMP 세부 인용 정확도 미검증.

### 2.7 복잡도

| 구성요소 | 복잡도 | 추정 LOC |
|---|---|---|
| LangGraph 오케스트레이터 | 높음 | 2-4k LOC + 그래프 정의 |
| 결정론적 인용 DB(Python) | 높음 | 1-2k LOC + ICH/KGMP 파싱 |
| Ollama/llama.cpp 서빙 인프라 | 중 | 설치·튜닝, GPU profile 별도 |
| Hook 등가물(LangGraph node) | 중 | 기존 14개 스크립트를 노드로 포팅 |
| 컨텍스트 압축/스냅샷 | 매우 높음 | 128K 한계 대응 |

### 2.8 Top 5 필수 요소 (Branch B)

1. **결정론적 인용 DB** — LLM 정확도 손실을 Python 색인으로 보전, 모든 인용을 후처리 검증
2. **단일 에이전트 + 강한 검증 루프** — 멀티 에이전트의 누적 오류 회피, pACS 게이트 의무화
3. **컨텍스트 압축·계층 메모리** — 128K 한계를 SOT + 스냅샷 RLM으로 보완
4. **모델 weight 동결 + SHA256 매니페스트** — Annex 22 결정론 + GAMP 5 변경 통제
5. **GPU 자원 관리자** — 단일 사용자 단일 모델 직렬 실행이 현실해, 병렬 환상 차단

---

## 3. A vs B 비교표

| 평가축 | Branch A (Claude API + 로컬 오케) | Branch B (완전 오프라인) | 판정 근거 |
|---|---|---|---|
| **로컬 불변식 충족** | 부분 (LLM은 외부) | 완전 | 사용자 정의 따라 A 자격 미달 가능 |
| **GMP 데이터 거주성** | 약함 (BAA·DPA 필요) | 강함 | 21 CFR 11.10(c)/GDPR 비교 우위 B |
| **Annex 22 결정론** | 약함 — LLM 비결정 | 중간 — seed 고정 가능 | 둘 다 LLM 핵심 결재 배제 필요 |
| **도구 호출 정확도** | 0.88+ | 0.75-0.82 | BFCL V4 |
| **컨텍스트 윈도우** | 200K-1M | 128K | 도메인 문서량 대응 A 우세 |
| **병렬 에이전트** | 강함 (Agent Teams 실험적) | 약함 (GPU 병목) | A 압도 |
| **기존 자산 재사용** | 100% | 0% | 매몰비용 A 절대 우세 |
| **운영 비용** | API 종속 | 전기료만 | B 우세 |
| **사용자 하드웨어 요구** | 일반 PC | 48GB+ VRAM/128GB unified | A 우세 |
| **CSV 재검증 주기** | 모델 deprecation마다 | 영구 동결 가능 | B 우세 |
| **한국어 GMP 정확도** | 검증된 우위 | Qwen 2.5/3 약 76점, 미검증 | A 우세 |
| **구현 복잡도(총)** | 중 | 매우 높음 | A 우세 |
| **워크플로우 안정성** | 높음 — 격리·검증 성숙 | 중 — 검증 가능하나 자체 구축 | A 우세 |

**정성 결론**: 워크플로우 안정성·도메인 정확도·기존 자산 재사용 측면에서 Branch A가 압도. **그러나 사용자가 "로컬 전용"의 의미를 "데이터가 절대 외부로 나가지 않음"으로 정의한다면 A는 자격 미달이며 B 외 선택지 없음**. 사용자에게 반드시 확인할 결정 변수: "Claude API 호출 시 익명화된 텍스트만 송신하는 사용 형태가 GMP 정책상 허용되는가?"

**현실적 권고**: **하이브리드 (Branch C)** 검토 — 비민감 메타작업(워크플로우 설계, 일반 SOP 템플릿 검토)은 A, 민감 데이터(batch record, deviation 원본)가 닿는 작업은 B로 분기. SOT는 단일 유지, 게이트만 데이터 분류기로 분기. 이는 PRD 단계에서 사용자에게 제시할 가장 정직한 선택지이다.

---

## 4. 절대 피해야 할 설계 함정 3가지

1. **함정 1: LLM 출력을 직접 SOP/배치 기록에 저장** — Annex 22가 명시적으로 금지. 반드시 "draft" 상태로만 보관, 인간 sign-off 후 별도 승인된 저장소로 이동. 우리 워크플로우는 "draft"와 "released"를 파일시스템 수준에서 분리해야 함.
2. **함정 2: 멀티 에이전트의 "자율 협의"를 GMP 영역에 도입** — AutoGen·CrewAI식 에이전트 간 자유 대화는 결정 경로가 불투명해 ALCOA+ Attributable 위반. 모든 에이전트 호출은 결정론적 graph edge로 강제. (본 프로젝트 SOT 단일 쓰기 원칙과 일치)
3. **함정 3: 모델 버전을 명시 추적 없이 사용** — Claude(A) 또는 Ollama(B) 모두 모델 업데이트가 검증 무효화. `models.lock` 파일 + SHA256/version pin 의무화, DECISION-LOG.md에 모델 변경 ADR 강제.

---

## 5. 다른 3개 관점에 미치는 파급효과

- **시나리오 커버리지**: Branch B는 도구 호출 정확도 손실이 시나리오 분기 깊이에 비례해 누적되므로, B 채택 시 워크플로우는 "넓고 얕게(많은 단계, 각 단계 단순)" 설계해야 함. A는 "좁고 깊게" 가능. → 시나리오 커버리지 팀에 워크플로우 깊이 상한 제약 통보 필요.
- **운영자 경험**: A는 사용자가 Claude Code CLI 1개로 모든 것을 하나, B는 Ollama·LangGraph·자체 CLI 등 컴포넌트 다수를 다뤄야 함. 운영자 진입장벽이 B에서 큰 폭 상승. 설치·업데이트·트러블슈팅 SOP 필수.
- **지속 가능성**: A는 Anthropic 정책 변경 리스크(요금·deprecation·약관)에 종속, B는 사용자 하드웨어 노화·드라이버 호환성에 종속. 둘 다 "지속 가능"하지만 리스크 종류가 다름. PRD에 두 시나리오의 risk register 분리 명시 권고.

---

## 6. 파킹 로트 — 본 관점 범위 밖 발견

- **[기술]** **MCP 서버 도입 가능성**: Claude Code의 MCP 통합이 외부 도구(예: 식약처 의약품 안전나라 API, FDA OpenFDA, EMA EPAR DB)를 표준화 호출 가능. Branch A 한정 강력한 옵션. — 후속: 외부 연동 카테고리
- **[기술]** **Voyage AI / 로컬 임베딩 분리 운용**: 인용 검색·유사도는 로컬 임베딩(Nomic, BGE-M3)으로 분리하고 추론만 Claude로 보내는 패턴. Branch A의 데이터 거주성 약점을 부분 보완. — 후속: 기술 카테고리
- **[외부연동]** **eQMS 연동 표준 부재**: Veeva Vault, MasterControl, TrackWise 등 상용 eQMS와의 양방향 sync는 본 시스템 범위 밖이나 PRD에 "out-of-scope" 명시 필수. — 후속: 외부연동
- **[사용자행동]** **QA 담당자의 LLM 신뢰도 과대평가 리스크**: GMP 종사자가 LLM draft를 검토 없이 그대로 승인할 행동 위험. 워크플로우 UX에 "draft" 워터마크·강제 체크리스트 필요. — 후속: 사용자행동
- **[구조적리스크]** **한국 식약처의 AI 제약 명시화 임박**: MFDS는 의료기기 AI 가이드라인은 발행, 의약품 GMP AI 가이드라인은 미발행. 본 시스템 운영 중 가이드라인 신설 시 워크플로우 전면 재검증 가능성. — 후속: 구조적리스크
- **[구조적리스크]** **Annex 22 최종본(2026 예정) 미확정**: 초안 변경 가능성. PRD의 규제 가정 파트에 "초안 기준 + 변경 시 영향 평가 절차" 명시 필요.
- **[기술]** **본 프로젝트 기존 14개 검증 스크립트의 GMP 친화성**: `validate_pacs.py`(신뢰도), `validate_traceability.py`(추적성), `validate_review.py`(리뷰), `validate_verification.py`(검증 로그) 4개는 거의 그대로 GAMP 5 IQ/OQ/PQ 증거로 재포장 가능. 후속 구현 시 즉시 활용. — 후속: 기술

---

## 7. 다른 3개 관점에 묻고 싶은 질문 3개 (충돌 예상 지점)

1. **시나리오 커버리지 팀에게**: "전 라이프사이클(R&D→Pilot→GMP QA→RA CMC) 모든 시나리오에서 인간 sign-off gate를 끝에 강제하면 자동화 가치가 얼마나 희석되는가? Branch B 채택 시 시나리오 깊이 상한을 어떻게 설정하면 정확도-커버리지 trade-off가 최적화되는가?"

2. **운영자 경험 팀에게**: "Branch A의 'Claude API 호출 시 데이터 송신' 사실을 QA 담당자에게 어느 수준까지 투명하게 노출해야 신뢰가 형성되는가? Branch B의 다중 컴포넌트 운영을 단일 CLI/UI로 추상화할 때, 그 추상화 레이어가 도리어 GAMP 5 카테고리 5(맞춤 소프트웨어)로 분류되어 검증 부담을 키우는 모순은 어떻게 해결하는가?"

3. **지속 가능성 팀에게**: "Branch A의 Claude 모델 deprecation은 평균 12-18개월. 매번 CSV 재검증을 하면 본 시스템의 ROI가 음수가 되는 임계 deprecation 빈도는 어디인가? Branch B의 모델 영구 동결이 5년 후에도 ICH/FDA/EMA 가이드라인 업데이트를 따라갈 수 있는가? 모델은 동결, 인용 DB는 갱신하는 비대칭 유지보수가 ALCOA+ Accurate를 위반하지 않는가?"

---

## Sources

- [Create custom subagents — Claude Code Docs](https://code.claude.com/docs/en/sub-agents)
- [Orchestrate teams of Claude Code sessions — Claude Code Docs](https://code.claude.com/docs/en/agent-teams)
- [Subagents in the SDK — Claude API Docs](https://platform.claude.com/docs/en/agent-sdk/subagents)
- [How and when to use subagents in Claude Code — Anthropic](https://claude.com/blog/subagents-in-claude-code)
- [Claude Code: Hooks, Subagents, and Skills — Complete Guide 2026](https://ofox.ai/blog/claude-code-hooks-subagents-skills-complete-guide-2026/)
- [Claude Code Agent Teams: Setup & Usage Guide 2026](https://claudefa.st/blog/guide/agents/agent-teams)
- [Claude Code context discipline in 2026](https://techtaek.com/claude-code-context-discipline-memory-mcp-subagents-2026/)
- [Berkeley Function Calling Leaderboard (BFCL) V4](https://gorilla.cs.berkeley.edu/leaderboard.html)
- [BFCL ICML 2025 Paper](https://proceedings.mlr.press/v267/patil25a.html)
- [Best Local LLM Models 2026: Benchmarks & Use Cases](https://www.aitooldiscovery.com/how-to/best-local-llm-models)
- [Best Self-Hosted LLM Leaderboard 2026 — Onyx AI](https://onyx.app/self-hosted-llm-leaderboard)
- [Building a Local-First Multi-Agent System with LangGraph and Ollama](https://gyliu513.github.io/jekyll/update/2025/08/10/local-ollama-langgraph.html)
- [Building Local AI Agents: LangGraph, AI Agents, and Ollama — DigitalOcean](https://www.digitalocean.com/community/tutorials/local-ai-agents-with-langgraph-and-ollama)
- [EU GMP Annex 22 (Draft 2025): Artificial Intelligence — ECA Academy](https://www.gmp-compliance.org/guidelines/gmp-guideline/eu-gmp-annex-22-draft-2025-artificial-intelligence)
- [Annex 22 Consultation Guideline PDF — European Commission](https://health.ec.europa.eu/document/download/5f38a92d-bb8e-4264-8898-ea076e926db6_en?filename=mp_vol4_chap4_annex22_consultation_guideline_en.pdf)
- [EU Consults on New GMP Rules for AI in Pharma Manufacturing — BioSlice Blog](https://www.biosliceblog.com/2025/07/eu-consults-on-new-gmp-rules-for-ai-in-pharma-manufacturing/)
- [GAMP 5: Computerized System Validation in Pharma — IntuitionLabs](https://intuitionlabs.ai/articles/gamp-5-computerized-system-validation-pharma)
- [21 CFR Part 11 Compliance for AI Systems — IntuitionLabs](https://intuitionlabs.ai/articles/21-cfr-part-11-compliance-ai-systems)
- [eCFR :: 21 CFR Part 11 — Electronic Records; Electronic Signatures](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-A/part-11)
- [Korean Medical Device GMP 2026 Update — Pure Clinical](https://pureclinical.eu/news/korean-medical-device-gmp-kgmp-mfds/)
- [MFDS Biological Products](https://www.mfds.go.kr/eng/wpge/m_22/de011012l001.do)
- [Proprietary and Open-Source LLMs on the Korean Pharmacist Licensing Examination — medRxiv](https://www.medrxiv.org/content/10.1101/2025.04.15.25325584v2.full)

---

## 보고 요약

본 리포트는 PRD 방향 결정용 사전조사로서 두 Branch를 균형 분석했고, 결론으로 **하이브리드(Branch C)를 PRD 단계에 정직한 선택지로 제시**할 것을 권고한다. 핵심 결정 변수는 사용자가 "로컬 전용"을 어떻게 정의하느냐다. Branch A는 워크플로우 안정성·기존 자산·정확도에서 압도하나 데이터 거주성·Annex 22 LLM 배제 조항에서 약점이 있고, Branch B는 그 반대다. 절대 피해야 할 함정은 LLM 출력의 직접 GMP 저장·자율 에이전트 협의·모델 버전 미추적 3가지로 명확하다. 다른 3개 관점에 던질 충돌 질문은 (1) 인간 sign-off gate가 자동화 가치를 얼마나 희석하는가, (2) Branch A의 데이터 송신 투명성과 Branch B의 추상화 레이어가 만드는 GAMP 5 카테고리 모순, (3) 모델 deprecation/동결의 ROI 임계점이다. 본 프로젝트의 기존 14개 검증 스크립트 중 4개(`validate_pacs`, `validate_traceability`, `validate_review`, `validate_verification`)는 GAMP 5 증거로 즉시 재포장 가능한 자산임을 발견했다.
