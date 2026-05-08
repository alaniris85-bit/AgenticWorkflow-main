---
type: cross-cutting
analysis-kind: framework-deviation
round: round-04
created: 2026-04-28
sources:
  - prompt/External_Integration_DeepDive_PRD_Teammate_Executable.md
  - raw/teammate-1-mcp-server-specialist.md
  - raw/teammate-2-local-tool-integration-expert.md
  - raw/teammate-3-openai-subscription-cli-specialist.md
  - raw/teammate-4-gemini-subscription-cli-specialist.md
  - raw/teammate-5-public-data-source-connector.md
  - raw/teammate-6-data-flow-architect.md
  - raw/teammate-7-reliability-fallback-engineer.md
  - raw/teammate-8-adversarial-coverage-auditor.md
purpose: framework 원본 5×2 vs 본 라운드 8 변형 + 재실행 incident 박제
---

# round-04 — Framework Deviation 박제

> **사전 보고 사항**: 본 4차 조사는 framework(`External_Integration_DeepDive_PRD_Teammate_Executable.md`)의 5 teammate × Branch X.1+X.2 (10 sub-Branch) 구성을 그대로 따르지 않고, 도메인 임계 분기(OpenAI 구독 / Gemini 구독 / 공공 데이터 소스) + 역방향 점검 분기(Adversarial Auditor)를 추가해 **8 teammate 변형**으로 실행되었다.
> 이는 round-03의 동일 패턴(framework deviation)이며, 저장 규칙(naming-convention §2 teammate-id 1자리 숫자 1~8 수용) 자체와는 충돌하지 않는다.

---

## 1. Framework 원본 vs 본 라운드 구성

### Framework 원본 — 5 teammate × Branch X.1+X.2 (10 sub-Branch)

```
Phase 1 (10 Branch 병렬):
  Branch 1.1 — MCP Server Specialist (Rich Ecosystem)
  Branch 1.2 — MCP Server Specialist (Minimal + Custom)
  Branch 2.1 — Local Tool Integration Expert (Heavy)
  Branch 2.2 — Local Tool Integration Expert (Light)
  Branch 3.1 — API & Service Connector (Cloud/External)
  Branch 3.2 — API & Service Connector (Fully Local/Offline)
  Branch 4.1 — Data Flow Architect (Real-Time Streaming)
  Branch 4.2 — Data Flow Architect (Batch File Exchange)
  Branch 5.1 — Reliability & Fallback (Fail-Fast)
  Branch 5.2 — Reliability & Fallback (Graceful Degradation)

Phase 2 — 4 토론 Branch:
  Branch 2.A 기능 극대화 / 2.B 안정성 / 2.C 단순성 / 2.D 자립성

Phase 3 — 3 시나리오 Branch:
  Branch 3.A Full Integration / 3.B Selective / 3.C Self-Contained

Phase 4 — 통합 (종합 보고서 + 연동 구성 레퍼런스)
```

### 본 라운드 — 8 teammate 변형 (PHASE 1만, PHASE 2/3/4 미실행)

```
Phase 1 (8 teammate 병렬):
  T1 mcp-server-specialist               ← Branch 1.1 + 1.2 결합
  T2 local-tool-integration-expert       ← Branch 2.1 + 2.2 결합
  T3 openai-subscription-cli-specialist  ← Branch 3 분기 NEW (도메인 고정 제약)
  T4 gemini-subscription-cli-specialist  ← Branch 3 분기 NEW (도메인 고정 제약)
  T5 public-data-source-connector        ← Branch 3 외 추가 NEW (도메인 임계: 인용 deep-link)
  T6 data-flow-architect                 ← Branch 4.1 + 4.2 결합
  T7 reliability-fallback-engineer       ← Branch 5.1 + 5.2 결합
  T8 adversarial-coverage-auditor        ← framework PHASE 4 별도 teammate화 (round-03 동일 패턴)
```

---

## 2. 변형 사유 — Branch별 매핑

### 2-1. 결합 (4 teammate) — Branch X.1 + X.2를 단일 teammate에 통합

**T1 (mcp-server-specialist) ← Branch 1.1 + 1.2 결합**
- 사유: Rich vs Minimal+Custom은 *상충 분기*가 아니라 *기준 라인 + 보완 라인*. 단일 teammate가 둘 다 다루는 게 *의사결정 근거 일관성*에 우수.
- 결과: T1이 *공식 7개 + community 6개 + 커스텀 2개 (regulatory-pdf-citation, skim-deeplink) + archived/BLOCKED 9개* 매트릭스 산출.

**T2 (local-tool-integration-expert) ← Branch 2.1 + 2.2 결합**
- 사유: Heavy vs Light는 *분기*가 아니라 *cold-start latency vs 정확도 trade-off*. 결정 매트릭스가 단일 teammate에서 더 잘 비교됨.
- 결과: T2이 30+ 도구 매트릭스 + Heavy/Light 결정 표 + 3 파이프라인 코드 + macOS 함정 8개.

**T6 (data-flow-architect) ← Branch 4.1 + 4.2 결합**
- 사유: Real-time vs Batch는 *연산별 분류*에 가깝고, 단일 teammate가 11 연산별 매트릭스를 산출하면 명확.
- 결과: T6이 11 연산 분류 + 3 mermaid 흐름도 + APFS atomic write 6 idiom + 5 surfaces YAML + SQLite WAL evidence chain DDL.

**T7 (reliability-fallback-engineer) ← Branch 5.1 + 5.2 결합**
- 사유: Fail-fast vs Graceful은 *전략*이 아니라 *심각도별 적용 규칙*. 단일 teammate가 통합별 매트릭스 + 패턴 라이브러리 + 폴백 체인을 일관되게 산출.
- 결과: T7이 통합별 매트릭스 + 7 패턴 (preflight/jitter/circuit/timeout/idempotency/bulkhead/safe wrapper) + Top-10 폴백 체인 + 6 DR 플레이북.

### 2-2. NEW 분기 (3 teammate) — Branch 3 분리 + 도메인 임계 추가

**T3 (openai-subscription-cli-specialist) ← Branch 3 분기 NEW (도메인 고정 제약)**
- 사유: framework Branch 3.1/3.2 (Cloud vs Fully Local)는 *일반* axis. 사용자 4차 turn에서 추가된 **고정 제약 (OpenAI 구독 CLI만, API 키 절대 금지)**은 일반 분기로 흡수 불가 — 별도 teammate 필수.
- 결과: T3이 Codex CLI 1 PRIMARY + 6 BLOCKED + Keychain 토큰 저장 + headless 호출 표준 + 7 failure modes + PRD 11 reflection points.

**T4 (gemini-subscription-cli-specialist) ← Branch 3 분기 NEW (도메인 고정 제약)**
- 사유: 동일.
- 결과: T4가 gemini-cli 1 PRIMARY + 6 BLOCKED + Login with Google OAuth + 쿼터 매트릭스 (Free 1k/day, Pro 1.5k/day, Ultra 2k/day) + 8 failure modes + PRD 5 reflection points.

**T5 (public-data-source-connector) ← Branch 3 외 추가 NEW (도메인 임계: 인용)**
- 사유: framework Branch 3은 일반 외부 API/SaaS — 본 시스템 #1 목적(*페이지 정확 인용*)이 별도 깊이 필요. eCFR 등 5 deep-link 승자 + USP/Ph.Eur 페이월 매핑은 단독 teammate로 분리해야 *매트릭스 완성도* 확보.
- 결과: T5이 29개 소스 매트릭스 + Top 5 deep-link 승자 + Top 5 통증점 + 권장 캐시 아키텍처 + 라이선스 매트릭스.

### 2-3. PHASE 4 → PHASE 1 별도 teammate화 (1 teammate)

**T8 (adversarial-coverage-auditor) ← framework PHASE 4 PHASE 1로 이동**
- 사유: round-03 동일 패턴. anchor ① (품질) 강화 위해 framework PHASE 4 (통합 보고서 작성)를 *별도 teammate*로 PHASE 1에 위치. *역방향 점검*을 다른 teammate와 병렬 수행 → 1·2층위 자기 점검 후 3층위 점검을 별도 teammate가 수행하는 패턴.
- 결과: T8이 20 누락 축 + 15 사용자-임팩트 ranked blind spots + 11 사용자 결정 질문 + 6 예상 충돌 + 12 PRD compliance gap.

---

## 3. 변형의 영향 — 정합성 측면

### 영향 없음 (저장 규칙 정합)
- naming-convention §2 cross-cutting `kind` 필드는 open list ("등") → `framework-deviation` 분석 종류 추가 가능
- raw/distilled 1:1 매핑 규칙 그대로 (8 raw → 8 distilled)
- frontmatter 의무 필드 그대로 충족
- LOCAL-execution-conflict 박제 그대로

### 영향 있음 (framework 매핑)
- framework 원본 5 teammate × Branch X.1+X.2 일관성 부분 채택. round-N에서 framework 원본 재실행 가능
- PHASE 2 (4 토론)·PHASE 3 (3 시나리오)·PHASE 4 (통합) 미실행 → round-05 후보

### round-03과 비교
- round-03도 framework 원본(`Coding_Implementation_DeepDive_PRD_Teammate_Executable.md`)의 5×2 = 10 sub-Branch를 8 teammate 변형
- 패턴 동일: 일부 결합 (4) + 도메인 임계 NEW (3) + 역방향 PHASE 4 분리 (1)
- → **본 4차도 동일 패턴 유지** = 라운드 간 framework deviation 일관성 확보

---

## 4. 재실행 incident 박제 (사용자 계정 레이트리밋)

### 4-1. 1차 launch — 8 teammate 동시 (2026-04-27 22:38 KST)

`Agent` tool 단일 메시지 multi-tool-use 8개 병렬 launch:

| teammate | 1차 agent-id | 1차 결과 |
|---|---|---|
| T1 mcp-server-specialist | ac947f0ba5820d157 | **레이트리밋** ("You've hit your limit · resets 2:40am Asia/Seoul"). 632373ms 동안 14 tool 사용 후 cutoff. 부분 출력 |
| T2 local-tool-integration-expert | a89a76be287a2e82f | **정상 출력** (249652ms, 9 tool, 29652 tokens) |
| T3 openai-subscription-cli-specialist | ac5359d8b872cff6b | **정상 출력** (198978ms, 23 tool, 44636 tokens) |
| T4 gemini-subscription-cli-specialist | ac099aab7c4300dc5 | **정상 출력** (224003ms, 22 tool, 42579 tokens) |
| T5 public-data-source-connector | a8651b7e9794d5d7a | **레이트리밋**. 150589ms · 29 tool 후 cutoff |
| T6 data-flow-architect | a40b171507e2b3960 | **정상 출력** (219025ms, 10 tool, 30531 tokens) |
| T7 reliability-fallback-engineer | a8c4f3219d5858ed7 | **정상 출력** (188755ms, 0 tool, 17532 tokens — pure synthesis) |
| T8 adversarial-coverage-auditor (fact-checker subagent) | a256c873cdbdd4e89 | **즉시 레이트리밋**. 45599ms · 10 tool 후 cutoff. 부분 출력 |

**5/8 정상 + 3/8 레이트리밋** — 사용자 Anthropic Claude 계정 rate limit (Asia/Seoul reset 02:40).

### 4-2. 재실행 (2026-04-28 KST, rate limit reset 후)

| teammate | 2차 agent-id | subagent type 변경 | 2차 결과 |
|---|---|---|---|
| T1 mcp-server-specialist | a0614aa34f7213192 | general-purpose 유지 | 정상 (299454ms, 24 tool, 73892 tokens) |
| T5 public-data-source-connector | a285e2a92395ab2ea | general-purpose 유지 | 정상 (330313ms, 46 tool, 58426 tokens) |
| T8 adversarial-coverage-auditor | a6dbfb6c8387f662c | **fact-checker → general-purpose 변경** | 정상 (121656ms, 0 tool, 17190 tokens — pure synthesis) |

### 4-3. 박제 사항

**Raw 파일 저장 정책**: 본 cross-cutting 보고를 거쳐, **2차 (재실행) 결과를 raw에 저장**. 1차 부분 출력은 폐기. raw frontmatter `agent-id`는 2차 ID, `retry-incident: true` + `retry-note` 필드 박제.

**round-05+ 운영 영향**:
- 8 teammate 동시 launch는 사용자 계정 *Anthropic Claude rate limit*에 부딪힘 (사용자 OpenAI/Gemini 구독은 별도)
- 향후 동일 규모 라운드 시 *분할 launch* (예: 4+4 나눠 시간차 5-10분 간격) 검토 필요
- T8 fact-checker subagent는 즉시 limit hit (10 tool 후) → general-purpose보다 *throughput 적음* 가능성. round-05+ 적대적 점검 시 subagent 재선택

**self-validation §1층위 영향**: T1·T5·T8 raw 모두 정상 출력 확보 → 1층위 사실 확인 PASS. 단, *왜 8 동시 launch인가*는 framework 차원 운영 검토 항목 (round-05+).

---

## 5. round-05+ framework 운영 권고

### 5-1. 분할 launch 패턴 (권고)

```
Wave 1 (모델 다이버시티 우선): T3 (Codex) + T4 (Gemini) + T6 (data flow) + T7 (reliability)
  → Wave 1 완료 (~5분 대기)
Wave 2 (도메인 깊이): T1 (MCP) + T2 (Local CLI) + T5 (data sources) + T8 (adversarial)
```

이유:
- Wave 1은 *외부 통합 인프라*에 집중 (LLM CLI + 흐름 + 신뢰성)
- Wave 2는 *도메인 깊이* (MCP 생태계 + macOS + 공공 소스 + 사각지대)
- Wave 1 결과를 Wave 2 prompt에 컨텍스트로 inject 가능 (cross-pollination)

### 5-2. teammate별 token 예산 권고

본 4차 정상 출력 token 평균 ≈ 35K tokens · 평균 약 18 tool calls. 8 teammate 동시 = 280K tokens · 144 tool calls — 이는 사용자 계정 5h window의 상당 부분.

**round-05 권고**: 8 teammate 변형 유지 시 **2 wave 분할** 또는 teammate 수 감축 (4-6).

### 5-3. fact-checker subagent 재평가

T8 1차 launch 시 fact-checker가 즉시 limit hit. 가능한 원인:
- fact-checker subagent의 system prompt가 더 무거움
- 도구 (Glob/Grep/Read/WebSearch/WebFetch만)이 적대적 점검에 부적합
- general-purpose는 *모든 도구* 사용 가능 → throughput 우수

**round-05 권고**: 적대적 점검은 general-purpose subagent 사용. fact-checker는 *최종 fact 검증 단계*에 별도 호출.

---

## 6. 결론

- 본 4차의 8 teammate 변형은 round-03과 동일한 framework deviation 패턴
- 저장 규칙(naming-convention)과는 충돌 없음
- framework 원본 PHASE 2/3/4는 round-05+ 후보
- 재실행 incident는 운영 차원 학습 항목 (round-05+에서 분할 launch 검토)
- raw에는 재실행 정상 출력 저장 (1차 부분 출력 폐기)

→ 본 deviation은 사용자 anchor를 더 잘 충족시키는 변형이며 (도메인 고정 제약을 위한 별도 teammate), 라운드 간 framework deviation의 일관성을 유지한다.
