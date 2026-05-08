---
type: raw
round: round-02
teammate-id: 2
teammate-role: configuration-architect
agent-id: acbd3163d4be7e756
created: 2026-04-27
axis-name: tech-theory
assumption-axis: "Branch 2.1 Minimal Configuration vs Branch 2.2 Precision Configuration"
original-prompt-ref: ../00-context/teammate-config.md#teammate-2--configuration-architect
sources-count: 25
local-execution-conflict: true
local-execution-note: "Playwright MCP는 Anthropic API에 페이지 콘텐츠 송신(Simon Willison TIL). WebSearch/WebFetch는 ❌LOCAL-BLOCKED. CLAUDE.md adherence 한계로 인용 강제는 best-effort."
local-execution-tag-counts:
  ok: 8
  partial: 5
  blocked: 1
preservation-rule: 변경 금지. teammate 원문 그대로.
usage:
  total-tokens: 108617
  tool-uses: 25
  duration-ms: 445929
---

# Configuration Architect Report — Branch 2.1 (Minimal) + Branch 2.2 (Precision) Dual Perspective

## 0. 사실 기반 (Fact Base) — 두 브랜치 공통 전제

본 보고서의 모든 주장은 다음 1차 사료에 근거한다. 추측/관행 기반 주장은 명시적으로 표시.

**Claude Code 공식 문서 (1차 사료)**
- `code.claude.com/docs/en/memory` — CLAUDE.md 계층, `@import`, 파스 규칙, `claudeMdExcludes`, 200줄 권장, `InstructionsLoaded` hook
- `code.claude.com/docs/en/skills` — SKILL.md frontmatter 14개 필드, progressive disclosure, 1,536자 description cap, 8,000자/1% context window budget, `disable-model-invocation`, `paths` glob, `context: fork`, `allowed-tools`, 25,000 토큰 compaction budget
- `code.claude.com/docs/en/sub-agents` — frontmatter 17개 필드, `tools`/`disallowedTools`, `isolation: worktree`, `skills` preload, `mcpServers`, `hooks`, `memory`, 우선순위 5단계 (managed > CLI > project > user > plugin)
- `code.claude.com/docs/en/hooks` — 27개 hook event, exit code 0/1/2 의미, `additionalContext` JSON, 10,000자 cap, blocking 매트릭스
- AgenticWorkflow 로컬 자료: `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/CLAUDE.md`, `.claude/settings.json`, `.claude/agents/{translator,fact-checker,reviewer}.md`, `.claude/hooks/scripts/`

**중요 사실 (양 브랜치 모두 인정)**
1. **CLAUDE.md = user message로 system prompt 뒤 주입** (memory docs §"My CLAUDE.md isn't being followed"). 시스템 프롬프트 수준 강제는 `--append-system-prompt`만 가능.
2. **CLAUDE.md는 launch 시 디렉터리 트리 walk-up 방식으로 모두 concat** (override 아님, merge). Subdirectory CLAUDE.md는 on-demand. `@path` import는 launch에서 expand.
3. **Skill의 description은 launch에서 항상 컨텍스트에 들어감** (1,536자 cap, 전체 budget 8,000자 또는 1% context). **본문은 invoke 시에만 로드.** `disable-model-invocation: true`는 description조차 제거.
4. **Subagent의 description은 main session의 컨텍스트에 들어감** (Claude가 delegate 결정에 사용). System prompt 본문은 subagent 컨텍스트에서만.
5. **Hooks는 결정론적 — 모델 해석 없음.** Exit 2 = blocking + stderr가 Claude에 feedback. PostToolUse는 blocking 불가. `additionalContext`로 main 컨텍스트에 데이터 주입 가능 (10,000자 cap).
6. **macOS 로컬 환경에서 Claude Code 자체는 ✅로컬OK**. 단, Anthropic API 호출은 네트워크 필수 (이는 시스템 외부 전제로 두고 "로컬 실행 불변"은 사용자 데이터/도구 측면으로 해석).
7. **Playwright MCP 데이터는 모두 Anthropic API로 전송됨** (Simon Willison TIL 보고). 규제 문서 스크래핑 시 ⚠️ 주의.

---

# Branch 2.1 — Minimal Configuration

> **관점**: "설정 표면(surface area)이 줄면 디버깅 가능성이 늘고, 충돌 가능성이 줄고, 인지 부하가 줄어든다. **조기 최적화는 정밀 설정의 함정이다.**"

## 2.1.A 단일 CLAUDE.md 단독 구성 (Skill 0개, Subagent 0개, Hook ≤ 4개)

### 작동 원리
- **유일한 진입점**: `./CLAUDE.md` 한 파일에 (a) QA 도메인 헌법, (b) 인용·스크린샷·하이퍼링크 강제 규칙, (c) 환각 방지 프로토콜, (d) 로컬 실행 불변, (e) 한국어 응답 규칙을 모두 적재.
- **로딩 메커니즘**: Claude Code는 launch 시 working dir부터 walk-up하며 CLAUDE.md를 모두 concat하여 첫 user message로 주입 (`code.claude.com/docs/en/memory#how-claude-md-files-load`).
- **Hook 4개 핵심**:
  1. `SessionStart` — QA 도메인 컨텍스트 + 오늘 날짜 + "모든 답변에 인용 강제" 리마인더를 `additionalContext`로 주입.
  2. `PreToolUse(Bash|WebFetch|WebSearch)` — 외부 SaaS 차단 (cloud DB, Google Docs API 등) + 화이트리스트(MFDS/FDA/EMA/ICH/ISO 도메인만 허용) — exit 2.
  3. `PostToolUse(Write|Edit)` — 산출물에 인용 블록(`> 출처: [PDF p.X](file://...)`)이 없으면 stderr로 경고 (blocking 불가, 그래서 강제는 어려움).
  4. `Stop` — 답변 종료 시 인용 카운트 검증; 0건이면 추가 턴 강제 (exit 2 = block stop).

### 전제 조건
- 사용자가 **단일 CLAUDE.md 200줄 이내** 권장(`memory docs`)을 받아들임. QA 도메인 + 인용 정책 + 로컬 제약 모두를 200줄에 압축.
- Hook 스크립트는 Python 표준 라이브러리만 사용 (외부 의존성 0).
- 인용 검증은 **regex 기반 결정론적 패턴** — `> 출처:`, `[캡쳐 p.\d+]`, `file://` 또는 `https://`.

### 트레이드오프
| 차원 | 미니멀 이득 | 비용 |
|------|-------------|------|
| 시작 토큰 | 200줄 × ~1.3 토큰/줄 ≈ **260 토큰** | 도메인 깊이 부족 |
| 디버깅 | Hook 4개 × 50줄 = 200줄 코드 | Stop hook 무한 루프 위험 |
| 유지보수 | 한 파일에 집중 | 200줄 초과 시 컨텍스트 압박 (memory docs 권고) |
| 인용 강제 | PostToolUse 경고 | **결정론적 차단 불가** (PostToolUse는 blocking 미지원, hooks docs §Blocking Behavior) |

### 한계
1. **인용 강제의 비결정성**: PostToolUse hook은 exit 2를 던져도 도구 호출은 이미 완료되었기에 산출물이 디스크에 남는다. Stop hook으로 보강해도 사용자가 한 번 본 화면은 되돌릴 수 없다. → 미니멀 구성에서 **인용 강제는 90% 통과/10% 누락** 수준의 best-effort.
2. **번역 자동화 불가**: 별도 subagent/skill 없으면 같은 컨텍스트 내에서 영→한 동시 처리 → 컨텍스트 오염 + 환각률 증가.
3. **도메인별 경로 분리 어려움**: 의료기기 vs 제약 vs 식품 규제는 인용 형식·기관·문서 유형이 다른데 단일 CLAUDE.md로는 path-scoped 분기 불가 (단, `.claude/rules/*.md`로 1단계 확장은 여전히 미니멀 영역에 속함).
4. **컨텍스트 회복 불가**: Context Preservation 시스템이 빠지면 `/clear`/compact 시 도메인 상태 소실.

### 반증 사례
- AgenticWorkflow 자체가 미니멀에서 **이탈한 사례**: 초기 단일 CLAUDE.md → 800+줄 → 분리 (`docs/protocols/`, `AGENTS.md`, `soul.md`). 200줄 권장을 무시하면 adherence가 떨어진다는 memory docs 경고가 실증됨 (`/Users/alani/Desktop/ai_main/AgenticWorkflow-main/CLAUDE.md` 자체가 "경량 TOC"로 감량된 결과).
- GitHub Issue #34600 (anthropics/claude-code): **Stop hook exit 2 시 "Stop hook error" 메시지로 표시되어 feedback이 Claude에게 도달하지 않는 버그 보고**. 미니멀 구성에서 Stop hook을 인용 강제의 마지막 보루로 쓰려는 전략이 깨진다.
- `dev.to/yurukusa/5-claude-code-hook-mistakes` — exit code 1을 blocking으로 착각하는 사례. 미니멀 설정에서 코드 검수 부족으로 발생 가능.

### 🏷️ 로컬 실행 태그: ✅로컬OK
모든 컴포넌트가 로컬 디스크 + Python 표준 라이브러리. **단** 인용 검증 시 PDF 원문 다운로드는 `WebFetch`/`curl` 필요 → Anthropic API 경유 (네트워크 필수, 사용자 데이터는 로컬 저장).

**근거 3개**:
1. `code.claude.com/docs/en/memory` — CLAUDE.md walk-up + 200줄 권장.
2. `code.claude.com/docs/en/hooks#blocking-behavior` — PostToolUse 비-blocking 매트릭스.
3. `github.com/anthropics/claude-code/issues/34600` — Stop hook exit 2 표시 버그.

---

## 2.1.B 미니멀 + Skills 1개 (`/qa-citation` 단일 스킬만 추가)

### 작동 원리
- 단일 skill `qa-citation`이 인용 형식 표준(MFDS 고시 / FDA 21 CFR / EMA Guideline / ICH Q-series / ISO 13485 등 5-7개) + 스크린샷 캡쳐 절차 + 하이퍼링크 검증 절차를 담는다.
- `disable-model-invocation: false`(기본값) → 사용자 질의에 "인용 출처 어디?" 같은 키워드 등장 시 **자동 활성화**. 또는 사용자가 `/qa-citation` 직접 호출.
- `paths: ["**/*.md", "**/*.txt"]`로 산출물 작성 시점에만 활성화 (`code.claude.com/docs/en/skills#path-specific-rules` 동일 메커니즘).

### 전제 조건
- SKILL.md ≤ 500줄 (best-practices 권장). 초과 시 `references/citation-formats.md` 등 supporting file로 분할 — 진정한 미니멀 영역의 끝자락.
- description이 1,536자 이내 + 핵심 키워드("regulatory citation", "MFDS", "스크린샷") 전면 배치 (description truncation cap 회피).

### 트레이드오프
- description 약 200자 → 항상 컨텍스트 = ~50 토큰. 본문 800줄 → invoke 시에만 ~6,000 토큰 추가.
- Skill 본문은 **호출 후 세션 끝까지 컨텍스트에 잔존** (`skills docs §Skill content lifecycle`). compaction 시 25,000 토큰 budget 내에서 most-recent부터 5,000 토큰씩 보존.

### 한계
- Skill은 **결정론적 강제 도구가 아님** — Claude가 "이번엔 인용 안 붙여도 됨"이라 판단하면 따르지 않을 수 있다. memory docs와 동일 본질적 한계.
- 활성화 조건이 모호하면 over-trigger 또는 under-trigger.

### 반증 사례
- `code.claude.com/docs/en/skills#troubleshooting` — "Skill triggers too often" / "Skill not triggering" 양방향 실패가 공식 문서에 명시. 미니멀 구성의 단일 스킬은 description 튜닝 실패 시 침묵.

### 🏷️ 로컬 실행 태그: ✅로컬OK

**근거 3개**:
1. `code.claude.com/docs/en/skills#frontmatter-reference` — `paths`, `disable-model-invocation`, 1,536자 cap.
2. `code.claude.com/docs/en/skills#skill-descriptions-are-cut-short` — 8,000자 / 1% context budget.
3. `code.claude.com/docs/en/skills#skill-content-lifecycle` — 25,000 토큰 compaction budget.

---

## 2.1.C 인용·스크린샷·하이퍼링크 강제 정책 — 미니멀 보장 가능성 분석

### 작동 원리 (제안)
3중 결정론적 레이어:
- **Layer 1 (PreToolUse Bash)**: WebFetch/curl 호출 시 도메인 화이트리스트 검증. exit 2 차단.
- **Layer 2 (PostToolUse Edit|Write)**: 산출물 regex 검증. 인용 블록 0건 → stderr 경고 + Claude에게 "인용 누락" 메시지 feedback.
- **Layer 3 (Stop)**: 마지막 응답에 `> 출처:` 패턴 0건 → exit 2로 turn 강제 연장.

### 전제 조건
- 스크린샷은 **Playwright MCP 또는 macOS `screencapture` CLI**.
  - Playwright MCP 사용 시 ⚠️ **모든 페이지 콘텐츠가 Anthropic API로 전송** (Simon Willison TIL 보고, `claude.com/plugins/playwright`).
  - `screencapture -R x,y,w,h /path/to/png` 사용 시 ✅ 완전 로컬 (단, 사용자 수동 좌표 지정 필요 → 자동화 어려움).
- 하이퍼링크 검증은 `urllib.request.urlopen(url, timeout=5)` HEAD 요청 — Python 표준 라이브러리.

### 트레이드오프
| 강도 | 보장 수준 | 비용 |
|------|-----------|------|
| Layer 2만 | ~70% (사용자가 무시 가능) | 0 |
| Layer 1+2 | ~85% (외부 도메인 차단) | 화이트리스트 유지 |
| Layer 1+2+3 | ~95% (turn 연장 강제) | Stop hook 루프 위험 + GitHub #34600 버그 |

### 한계
- **본질적 한계**: PostToolUse는 blocking 미지원 → 산출물이 디스크에 쓰인 후에야 검증. **이미 사용자에게 전달된 환각 인용은 되돌릴 수 없다**.
- Claude가 "인용 형식만 흉내 내고 실제 검증 안 함"하는 환각: regex는 형식만 검사하고 의미를 검사하지 않는다. → 미니멀 구성에서는 fact-checker subagent 부재로 **fabricated citation 탐지 불가**.

### 반증 사례
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/agents/fact-checker.md` 존재 자체가 반증 — AgenticWorkflow는 **인용 강제만으로는 부족하다고 판단**하여 fact-checker subagent를 별도 분리. 미니멀 구성은 이 단계를 생략하여 환각 인용 위험 노출.
- 의료기기 QA 실무에서 MFDS 고시 vs MFDS 가이드라인 vs ICH Q9는 형식만 비슷하고 법적 구속력이 다르다 — regex로는 구분 불가.

### 🏷️ 로컬 실행 태그: ⚠️부분로컬
- `screencapture` ✅로컬OK / Playwright MCP ⚠️클라우드 데이터 송신 / 하이퍼링크 검증 (네트워크) ⚠️부분로컬.

**근거 3개**:
1. `code.claude.com/docs/en/hooks` — Blocking Behavior 매트릭스 (PostToolUse 비-blocking).
2. `til.simonwillison.net/claude-code/playwright-mcp-claude-code` — Playwright MCP 데이터 흐름.
3. AgenticWorkflow `/.claude/agents/fact-checker.md` 존재 — fabricated source 위험 인지 증거.

---

## 2.1.D 단순 설정의 컨텍스트 소비량 예측

### 작동 원리 — 정량 모델
| 항목 | 토큰 (대략) | 출처 |
|------|------------|------|
| CLAUDE.md (200줄) | ~3,000 | memory docs 권장 한계 |
| Hook 출력 (`additionalContext`, SessionStart 1회) | 0–10,000 | hooks docs §additionalContext cap |
| Hook 출력 (PostToolUse 누적, 답변당 5회 가정) | 5 × ~200 = 1,000 | hooks docs |
| Skill description (스킬 1개) | ~50 | skills docs |
| Skill 본문 (invoke 시) | ~6,000 | best practices 500줄 환산 |
| **합계 (idle, no skill)** | **~3,050 토큰** | |
| **합계 (active, skill invoked + 답변 5턴)** | **~13,000 토큰** | |

### 전제 조건
- 200K context window (Sonnet 4.6/Opus 4.7 기본). 미니멀 구성은 1.5-6.5% 소비.
- compaction 발생 시 skill은 25,000 토큰 budget 내 보존 (skills docs §Skill content lifecycle).

### 트레이드오프
- 컨텍스트 13K = 작업 가용 187K. ULW 모드에서 긴 PDF 읽기 시 충분.
- **단**, Hook의 `additionalContext` 누적이 무제한이면 빠르게 잠식 가능 → 미니멀 설정에서도 cap 설정 필수.

### 한계
- 정량 추정은 **best case**. Hook이 디버그 로그를 함께 보내면 실측이 2-3배.

### 반증 사례
- `output_secret_filter.py` (AgenticWorkflow) — secret 탐지 후 stdout으로 마스킹된 출력 반환. 만약 잘못된 hook 설계로 원문 + 마스킹본을 모두 보내면 컨텍스트 두 배 소비. 미니멀 설계도 이 함정에 빠질 수 있음.

### 🏷️ 로컬 실행 태그: ✅로컬OK

**근거 3개**:
1. `code.claude.com/docs/en/hooks` — additionalContext 10,000자 cap.
2. `code.claude.com/docs/en/skills` — 25,000 토큰 budget + 5,000 토큰/skill 보존.
3. `code.claude.com/docs/en/memory` — 200줄 권장 + adherence 감소 경고.

---

## 2.1.E 단순 설정이 무너지는 임계점

### 작동 원리 — 무너짐 매트릭스
| 추가 워크플로우 | 미니멀이 무너지는 이유 |
|----------------|----------------------|
| 영→한 번역 자동화 | 같은 컨텍스트 내 번역 = 환각 누설. Subagent 격리 필수. |
| Adversarial review (인용 검증) | 같은 모델의 self-review = 동일 편향. 별도 subagent + isolated context 필수. |
| 다중 도메인 (의료기기 + 제약 + 식품) | 단일 CLAUDE.md 200줄 초과 → adherence 저하. `.claude/rules/*.md` path-scoped 필요. |
| 장기 세션 (지식 축적) | Auto memory + 도메인별 MEMORY.md 분리 필요. |
| 신규 규제 가이드라인 추가 (월 단위) | 단일 파일 수정 = merge conflict 위험. Skill 분리가 안전. |

### 한계
미니멀 구성은 **단일 사용자 + 단일 도메인 + 인용 형식 1-2종**까지가 안정적. QA 참모 시스템은 다중 도메인 + 다중 인용 형식 + 장기 운용이 핵심 요건이므로 미니멀의 경계를 일찍 만난다.

### 반증 사례
- AgenticWorkflow CLAUDE.md가 **TOC만 남기고 모든 상세 내용을 분리**한 것 자체가 미니멀 → 정밀 이행의 실증 (`docs/protocols/{autopilot-execution,quality-gates,ulw-mode,context-preservation-detail,code-change-protocol}.md` 5개 파일).

### 🏷️ 로컬 실행 태그: ✅로컬OK

---

# Branch 2.2 — Precision Configuration

> **관점**: "정밀한 계층화는 토큰 효율과 정확도를 동시에 극대화한다. **올바르게 설계된 정밀 시스템은 미니멀보다 적은 컨텍스트로 더 많은 일을 한다** (progressive disclosure 덕분)."

## 2.2.A CLAUDE.md 다층 계층 — 상속·오버라이드 패턴 검증

### 작동 원리
공식 문서(`code.claude.com/docs/en/memory#how-claude-md-files-load`) 기준 6계층:

| 계층 | 위치 | 로딩 시점 | QA 참모 적용 |
|------|------|----------|-------------|
| 1. Managed policy | `/Library/Application Support/ClaudeCode/CLAUDE.md` (macOS) | Launch | 1인 사용자라 미적용. 회사 배포 시 활용. |
| 2. User | `~/.claude/CLAUDE.md` | Launch | 사용자 개인 선호 (한국어 응답, 답변 스타일). |
| 3. Project root | `./CLAUDE.md` | Launch (전체) | QA 시스템 헌법 + 절대기준. |
| 4. Project nested | `./medical-device/CLAUDE.md` | On-demand (해당 dir 파일 읽을 때) | 의료기기 도메인 헌법. |
| 5. Subdirectory | `./pharma/CLAUDE.md` | On-demand | 제약 도메인 헌법. |
| 6. Local | `./CLAUDE.local.md` | Launch (gitignore) | 사용자 개인 sandbox URL, 테스트 데이터. |

**Concat 동작**: walk-up한 모든 파일 + nested(on-demand) + local 모두 user message로 concat. **override 아님 — merge**. 같은 디렉터리 내에서 `CLAUDE.local.md`가 `CLAUDE.md` 뒤에 붙어 마지막 발언권을 가진다.

**`@import` 메커니즘**: `@docs/git-instructions.md` → launch에서 expand되어 inline 삽입. **Lazy loading 아님** (memory docs §Import additional files 명시: "imported files still load and enter the context window at launch").

**Path-scoped rules** (`.claude/rules/*.md` + `paths:` frontmatter): 해당 path 파일이 Claude의 Read/Edit 대상이 될 때만 컨텍스트 진입. **CLAUDE.md보다 더 정밀한 분기**.

### 전제 조건
- `claudeMdExcludes` 설정으로 monorepo 내 무관 파일 제외 가능 (memory docs §Exclude specific CLAUDE.md files).
- `InstructionsLoaded` hook으로 어떤 파일이 언제 로드되는지 디버그 가능.

### 트레이드오프
| 차원 | 정밀 이득 | 비용 |
|------|-----------|------|
| 토큰 (idle) | nested CLAUDE.md는 lazy → idle 시 root만 로드 | `@import`는 launch에서 모두 expand → 잘못 쓰면 폭발 |
| 도메인 분기 | path-scoped rules로 의료기기/제약/식품 자동 분기 | rules 디렉터리 관리 부담 |
| Adherence | 200줄/파일 유지 가능 (분할로) | 일관성 유지 어려움, 충돌 시 임의 선택 |

### 한계
1. **`@import`는 lazy가 아니다** — 정밀 설정의 흔한 오해. memory docs는 명시적으로 "imported files still load and enter the context window at launch"라고 경고.
2. **Override 없음** — concat이라 상위 레벨이 하위를 "끄지" 못한다. Managed policy CLAUDE.md조차 `claudeMdExcludes`로 차단 불가 (조직 강제력 보장을 위해).
3. **Subdirectory CLAUDE.md는 compaction 후 재주입 안 됨** (memory docs §Instructions seem lost after `/compact`). 장기 세션의 함정.
4. **Adherence는 보장 아님** — CLAUDE.md는 user message이므로 Claude가 "이번엔 무시" 가능. 결정론적 강제는 hook이나 `--append-system-prompt`만 가능.

### 반증 사례
- AgenticWorkflow `CLAUDE.md`가 700→경량 TOC로 줄인 것 + `docs/protocols/` 5개 파일로 분할한 것이 정밀 계층의 실측 사례. 단, 이들은 `@import`가 아닌 "on-demand 참조"로 적시: 즉 **AgenticWorkflow 자체가 import의 토큰 비용을 회피하기 위해 명시적으로 lazy 패턴을 채택**.
- memory docs §"My CLAUDE.md is too large" — "Splitting into `@path` imports helps organization but does not reduce context, since imported files load at launch." 정밀 설계자가 흔히 빠지는 함정을 공식 문서가 직접 경고.

### 🏷️ 로컬 실행 태그: ✅로컬OK

**근거 3개**:
1. `code.claude.com/docs/en/memory#how-claude-md-files-load` — walk-up + concat + nested lazy.
2. `code.claude.com/docs/en/memory#import-additional-files` — `@import`는 launch에서 expand.
3. `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/CLAUDE.md` — 실증 사례 (TOC + on-demand 참조 패턴).

---

## 2.2.B Subagent 분리 설계 — QA 참모 6-에이전트 토폴로지

### 작동 원리
공식 frontmatter 기준(`code.claude.com/docs/en/sub-agents#supported-frontmatter-fields`) 6개 에이전트 권장 설계:

| Subagent | tools whitelist | model | isolation | memory | skills preload | 역할 |
|----------|----------------|-------|-----------|--------|----------------|------|
| `regulatory-retriever` | Read, Glob, Grep, WebSearch, WebFetch, Bash(curl *) | sonnet | worktree | project | regulatory-domain-knowledge | MFDS/FDA/EMA/ICH/ISO 1차 자료 수집 + 다운로드 |
| `screenshot-capturer` | Read, Bash(screencapture *), Bash(magick *) | haiku | (none) | (none) | screenshot-protocol | PDF 페이지 캡쳐 + 좌표 메타데이터 |
| `citation-verifier` | Read, Grep, WebFetch | opus | worktree | project | citation-formats (5개 도메인) | 인용 형식 + 하이퍼링크 + 페이지 번호 검증 |
| `fact-checker` | Read, Glob, Grep, WebSearch, WebFetch | opus | worktree | project | (none) | claim-by-claim 독립 검증 (AgenticWorkflow 패턴 재사용) |
| `translator` | Read, Write, Glob, Grep | opus | (none) | project | (none) | 영→한 번역 + 용어집 (AgenticWorkflow 패턴 재사용) |
| `synthesizer` | Read, Write, Edit | opus | (none) | (none) | (none) | 5개 출력 → 최종 답변 한 장으로 통합 |

**격리 매커니즘** (sub-agents docs §"Each subagent runs in its own context window"):
- Main session은 description 6개만 컨텍스트에 보유 (~600 토큰 = 6 × 100자).
- Subagent invoke 시 system prompt = subagent 본문 only (CLAUDE.md 없음, sub-agents docs §"Subagents receive only this system prompt").
- 작업 완료 시 **summary만 main에 반환** — verbose retrieval/screenshot 결과는 main 컨텍스트 진입 안 함.

**Tool whitelist 의미**:
- `tools: Read, Glob, Grep` → 정확히 이 셋만 사용 가능 (allowlist).
- `disallowedTools: Write, Edit` → main에서 상속받은 것 중 이 둘만 제거 (denylist).
- 둘 다 지정 시 disallowed 먼저 적용 후 tools.

**`skills` preload**: `regulatory-retriever`에 `regulatory-domain-knowledge` skill 본문이 startup에 강제 주입 (skills docs §Preload skills into subagents). Main session의 skill discovery 메커니즘과 다름 — 본문 전체 inject.

**`isolation: worktree`**: 임시 git worktree 생성 → fact-checker가 main repo를 오염시키지 않음. 변경 없으면 자동 정리. fact-checker.md(`/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/agents/fact-checker.md`)에서 이미 권장.

### 전제 조건
- 모든 subagent는 description ≤ 200자 (Claude의 delegation 결정에 사용, 너무 길면 main 컨텍스트 압박).
- `name`은 lowercase + hyphen만.
- Subagent는 **Subagent를 spawn할 수 없음** (sub-agents docs §"Subagents cannot spawn other subagents") → 6-에이전트는 평면 구조 + main이 orchestrator.

### 트레이드오프
| 차원 | 정밀 이득 | 비용 |
|------|-----------|------|
| 컨텍스트 (idle) | description 6개 × ~100 토큰 = 600 | 6개 description 항상 보유 |
| 컨텍스트 (active) | retrieval 10K 토큰이 main에 안 들어옴 | subagent 호출 자체 오버헤드 |
| 모델 비용 | screenshot은 haiku (10× 저렴) | 6개 별도 context window = 6× 토큰 처리 |
| 안전성 | tool whitelist로 fact-checker가 Write 못 함 | YAML 오타 시 invoke 실패 |
| 재사용 | translator/fact-checker는 AgenticWorkflow 그대로 재활용 | 도메인 specialization은 새로 작성 |

### 한계
1. **Subagent 간 직접 통신 불가** — 모든 흐름은 main 경유. AgentTeams는 별도 메커니즘이고 Claude Code 단일 세션 범위 밖 (sub-agents docs §"agent teams coordinate across separate sessions").
2. **`bypassPermissions` 부모 설정은 자식이 override 불가** (sub-agents docs §"If the parent uses `bypassPermissions`...this takes precedence"). 보안 기대치와 다를 수 있음.
3. **Plugin subagent는 `hooks`, `mcpServers`, `permissionMode` 미지원** (sub-agents docs note). 정밀 설정을 plugin으로 배포 시 제약.
4. **6개 description × 100 토큰 = 600 토큰**은 항상 컨텍스트. 미니멀 1-스킬보다 12× 무거움 (idle).

### 반증 사례
- AgenticWorkflow의 fact-checker.md `tools: Read, Glob, Grep, WebSearch, WebFetch` + `maxTurns: 25` — 정확히 정밀 설계 실증. **Write/Edit/Bash 차단**으로 fact-checker가 산출물을 위조할 수 없게 강제.
- translator.md `memory: project` 사용 → 용어집을 cross-session 누적. memory 필드 미설정 시 매 호출마다 용어 비일관성.
- `code.claude.com/docs/en/sub-agents#define-hooks-for-subagents` — subagent별 hooks 정의 가능. fact-checker에 SubagentStop hook으로 검증 로그 강제 가능 (정밀 ↑).

### 🏷️ 로컬 실행 태그: ⚠️부분로컬
- 모든 subagent 정의는 ✅로컬 파일.
- `WebSearch`, `WebFetch`는 Anthropic API 경유 (네트워크 + 외부 데이터 수신). 규제 문서 다운로드 시 ⚠️ 표기 필수.
- `screencapture` (macOS native) ✅로컬OK / Playwright MCP는 사용 시 ⚠️ 페이지 콘텐츠가 Anthropic으로 송신.

**근거 3개**:
1. `code.claude.com/docs/en/sub-agents#supported-frontmatter-fields` — 17개 필드 + isolation + skills preload + memory.
2. `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/agents/fact-checker.md` — tool whitelist + maxTurns + isolation worktree 실증.
3. `code.claude.com/docs/en/skills#preload-skills-into-subagents` — skills 필드 메커니즘.

---

## 2.2.C Skills 다수 운영 — 충돌·중복·우선순위

### 작동 원리
공식 우선순위 (`code.claude.com/docs/en/skills#where-skills-live`):
- **Enterprise > Personal > Project**. Plugin은 별도 namespace (`plugin-name:skill-name`).
- 같은 이름 충돌 시 상위 레벨 wins. Skill vs command 동명일 때 skill wins.

QA 참모 권장 skill 세트 (5개):
| Skill | 위치 | paths | disable-model-invocation | allowed-tools | 활성 트리거 |
|-------|------|-------|--------------------------|--------------|------------|
| `regulatory-search` | project | (none) | false | WebSearch, WebFetch | "MFDS, FDA, EMA, ICH, ISO" 키워드 |
| `citation-verifier` | project | `**/*.md` | false | Read, Grep, WebFetch | 산출물 작성 시 |
| `screenshot-capture` | project | (none) | true (manual only) | Bash(screencapture *) | `/screenshot-capture` 직접 호출 |
| `hyperlink-validator` | project | `**/*.md` | false | Bash(curl --head *) | 링크 검증 시 |
| `domain-knowledge` | personal | (none) | false (`user-invocable: false`) | Read | Claude만 사용 (백그라운드 지식) |

**Description budget 관리**: 5개 skill description 총합 ≤ 8,000자 (또는 1% of 200K = 2,000 토큰 ≈ 8,000자). 초과 시 truncation으로 핵심 키워드 잘림 → 활성화 실패 (skills docs §"Skill descriptions are cut short"). 환경변수 `SLASH_COMMAND_TOOL_CHAR_BUDGET`로 확장 가능.

**경합/중복 처리**:
- `regulatory-search`와 `citation-verifier`가 동시 활성 가능 → Claude가 어느 쪽 먼저 사용할지 결정. 중복은 토큰만 소비.
- 충돌 시 정확한 우선순위 메커니즘은 **공식 문서에 명시 없음** — Claude가 임의 선택 가능 (memory docs adherence 동일 본질).

### 전제 조건
- `description`에 키워드 frontload (1,536자 cap).
- `paths` 필드로 활성화 범위 좁히기.
- 백그라운드 지식은 `user-invocable: false`로 / 메뉴 노출만 차단 (Skill 도구 호출 자체는 권한 분리 필요).

### 트레이드오프
| 차원 | 정밀 이득 | 비용 |
|------|-----------|------|
| 컨텍스트 idle | description 5개 ≈ 1,250 토큰 (300자 평균) | 항상 잠식 |
| 컨텍스트 active | invoke 후 1개 본문 ~6,000 토큰 | compaction 시 5,000 토큰만 보존 |
| 활성화 정확도 | paths/keyword로 fine-tune | 튜닝 실패 시 over/under-trigger |
| 결정론 | hooks와 결합 시 ↑ | skill 단독은 비결정론 |

### 한계
1. **Skill 우선순위 메커니즘 부재** — 5개 skill이 동시 매치되어도 어느 게 먼저 활성될지 보장 없음.
2. **`disable-model-invocation: true` skill은 description조차 컨텍스트에서 제거** (skills docs §"Frontmatter ... When loaded into context") → Claude가 그 skill의 존재 자체를 모름. 사용자 직접 호출만 가능.
3. **Compaction 시 most-recent skill만 5,000 토큰 보존** — 5개 모두 사용했다면 오래된 것 drop. 장기 세션에서 일관성 깨질 수 있음.
4. **Skill body는 invoke 시 한 번만 컨텍스트 진입, 이후 재읽기 안 함** (skills docs §"Claude Code does not re-read the skill file on later turns"). 동적 변경 안 됨.

### 반증 사례
- skills docs §"Skill triggers too often" — 공식 문제 인정.
- `disable-model-invocation: true`로 deploy skill을 manual-only로 만든 이유: "You don't want Claude deciding to deploy because your code looks ready" — QA에선 "Claude가 인용 검증 skill을 임의로 건너뛸" 위험과 동형.
- description 5개 × 1,536자 = 7,680자 → 8,000자 budget에 거의 닿음. **5개가 사실상 상한**.

### 🏷️ 로컬 실행 태그: ⚠️부분로컬
- regulatory-search, hyperlink-validator는 네트워크 + Anthropic API 경유.
- 나머지 ✅로컬OK.

**근거 3개**:
1. `code.claude.com/docs/en/skills#frontmatter-reference` — 14개 필드.
2. `code.claude.com/docs/en/skills#skill-descriptions-are-cut-short` — 8,000자 budget + truncation.
3. `code.claude.com/docs/en/skills#skill-content-lifecycle` — 25,000 토큰 compaction + 5,000/skill.

---

## 2.2.D Hook 정밀 설계 — 27개 이벤트 매핑

### 작동 원리
공식 27개 hook event(`code.claude.com/docs/en/hooks`) 중 QA 참모 시스템 14개 활용 권장:

| Event | 매처 | 스크립트 (제안) | 목적 | 결정론 강제 가능? |
|-------|------|----------------|------|-----------------|
| `SessionStart` | startup\|resume | `inject_qa_context.py` → `additionalContext`로 오늘 날짜 + 도메인 헌법 + 인용 강제 리마인더 + Predictive Debugging 캐시 | 컨텍스트 회복 | ✅ (10K cap) |
| `UserPromptSubmit` | (all) | `extract_question_intent.py` → 질문 유형 분류 (factual/comparative/regulatory) | 질문 유형 태깅 | ✅ exit 2 가능 |
| `InstructionsLoaded` | (all) | `log_loaded_files.py` | 어떤 CLAUDE.md/rules가 로드됐는지 audit | ✅ |
| `PreToolUse` | Bash | `block_destructive_commands.py` (재사용) + `domain_whitelist.py` (curl/wget 화이트리스트) | 외부 SaaS 차단 + 위험 명령 차단 | ✅ exit 2 |
| `PreToolUse` | WebFetch\|WebSearch | `whitelist_regulatory_domains.py` → MFDS/FDA/EMA/ICH/ISO 도메인만 허용 | 비공식 출처 차단 | ✅ exit 2 |
| `PreToolUse` | Edit\|Write | `predictive_debug_guard.py` (재사용) + `protect_citation_files.py` | 인용 파일 무단 수정 차단 | ✅ exit 2 |
| `PostToolUse` | WebFetch | `cache_regulatory_pdf.py` → 다운로드 후 SHA256 + 메타데이터 기록 | 출처 추적성 | ❌ 차단 불가, ✅ feedback |
| `PostToolUse` | Bash\|Read | `output_secret_filter.py` (재사용) | 시크릿 마스킹 | ❌ 비-blocking |
| `PostToolUse` | Edit\|Write | `validate_citation_format.py` → regex로 인용 블록 검증 | 인용 강제 (best-effort) | ❌ 비-blocking |
| `PostToolUse` | Edit\|Write | `security_sensitive_file_guard.py` (재사용) | 보안 파일 경고 | ❌ 비-blocking |
| `SubagentStart` | (all) | `log_subagent_invocation.py` | 추적성 | ✅ |
| `SubagentStop` | (all) | `validate_subagent_output.py` → fact-checker 출력 형식 검증 | pACS 강제 | ✅ exit 2 |
| `Stop` | (all) | `generate_context_summary.py` (재사용) + `final_citation_audit.py` | 답변 종료 시 인용 카운트 검증 | ✅ exit 2 (단 GitHub #34600 주의) |
| `PreCompact` | manual\|auto | `save_context.py` (재사용) | 컨텍스트 보존 | ✅ |
| `PostCompact` | (all) | `restore_domain_state.py` → compaction 후 도메인 헌법 재주입 | adherence 회복 | ✅ |
| `SessionEnd` | clear | `save_context.py` (재사용) | 종료 시 스냅샷 | ✅ |

**Exit code 매트릭스** (hooks docs):
- Exit 0 = 성공 (stdout JSON parsed; `additionalContext`로 컨텍스트 주입 가능, 10K cap)
- Exit 1 = **non-blocking** error (stderr만 표시, 도구는 진행) ⚠️ 흔한 오해
- Exit 2 = blocking (PreToolUse/UserPromptSubmit/Stop/PermissionRequest/UserPromptExpansion만), **stderr가 Claude에 feedback**

**Blocking 가능 매트릭스** (hooks docs §Blocking Behavior):
- Block 가능: PreToolUse, PermissionRequest, UserPromptSubmit, UserPromptExpansion, Stop
- Block 불가: PostToolUse, PostToolUseFailure, SessionStart (stderr는 사용자에게만 표시)

### 전제 조건
- 모든 hook 스크립트는 Python 3.10+ stdlib only (외부 의존성 0).
- Timeout: command hooks 기본 600초, 5-30초로 명시 권장.
- Hook 출력 누적 시 10K cap 초과는 파일로 저장 + preview만 컨텍스트.

### 트레이드오프
| 차원 | 정밀 이득 | 비용 |
|------|-----------|------|
| 결정론 | hooks는 LLM 해석 없음 = 환각 0 (techsy/dev.to 보고) | 코드 버그 시 silent fail |
| 컨텍스트 | additionalContext cap 덕분에 폭발 방지 | hook stderr 누적 시 노이즈 |
| 보안 | block_destructive_commands가 위험 명령 0% 통과 | exit code 1 vs 2 혼동 시 무방비 |
| 유지보수 | 14개 hook = 14개 검증 표면 | settings.json + 스크립트 동기화 필수 |

### 한계
1. **PostToolUse는 blocking 불가** — 인용 강제의 마지막 보루는 Stop hook뿐이고, 이는 GitHub #34600 버그 영향권.
2. **Exit 1과 2 혼동** — dev.to/yurukusa 보고: 5대 흔한 실수 중 하나. exit 1로 차단했다고 착각 → 무방비.
3. **Hook 스크립트 자체의 무결성** — Hook이 silent fail하면 검증이 사라짐을 누가 검증하는가? AgenticWorkflow는 `setup_init.py` + `setup_maintenance.py`로 메타-검증 도입.
4. **Subagent의 `hooks` 필드는 plugin subagent에서 미지원** (sub-agents docs note) — 정밀 설계를 plugin으로 배포 시 hook 누락.

### 반증 사례
- AgenticWorkflow `block_destructive_commands.py` 43개 테스트 + `output_secret_filter.py` 44개 테스트 + `security_sensitive_file_guard.py` 44개 테스트 = **131개 테스트 케이스**. 정밀 hook 시스템이 미니멀로는 도달 불가능한 검증 깊이.
- `dev.to/yurukusa/5-claude-code-hook-mistakes-that-silently-break-your-safety-net` — 정밀 설계자가 빠지는 5대 함정 보고. 정밀이 자동으로 안전한 것 아님.
- GitHub Issue #34600 — Stop hook exit 2 표시 버그. 정밀 설계도 공식 버그에는 무력.

### 🏷️ 로컬 실행 태그: ✅로컬OK
모든 hook 스크립트는 Python stdlib + 로컬 파일시스템. 단 일부 hook이 WebFetch 결과를 검증할 경우 ⚠️부분로컬 (Anthropic API 경유한 데이터를 검증).

**근거 3개**:
1. `code.claude.com/docs/en/hooks` — 27개 이벤트 + exit codes + blocking matrix.
2. `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/settings.json` — 9개 hook 실증 설정.
3. `dev.to/yurukusa/5-claude-code-hook-mistakes-that-silently-break-your-safety-net` — 정밀 hook의 함정 보고서.

---

## 2.2.E 정밀 설정의 유지보수 부담 — 정량 분석

### 작동 원리 — 변경 비용 매트릭스

| 변경 유형 | 미니멀 작업량 | 정밀 작업량 | 차이 |
|----------|--------------|------------|------|
| 신규 규제 도메인 (예: 화장품 PMDA) 추가 | CLAUDE.md 1줄 + 인용 형식 1개 | (1) `cosmetics/CLAUDE.md` 신규, (2) `regulatory-domain-knowledge` skill 본문 추가, (3) `whitelist_regulatory_domains.py` 도메인 1개 추가, (4) `citation-verifier` skill에 형식 1개 추가, (5) glossary 1개 추가, (6) translator 호출, (7) 테스트 | 7배 |
| 신규 인용 형식 (예: "MFDS 가이드라인 v2 형식") 추가 | CLAUDE.md regex 1줄 | (1) `citation-verifier` skill 본문, (2) `validate_citation_format.py` regex, (3) fact-checker.md verification strategy 항목, (4) reviewer.md severity table | 4배 |
| Hook 1개 추가 | 미니멀에 ≤4개 정책 위반 | settings.json + 스크립트 + 테스트 (기존 패턴 모방) | n/a |
| 신규 사용자 (1인 → 2인) | CLAUDE.md 공유 | `~/.claude/` 분리 + `.claude/settings.local.json`로 개인화 + auto memory 분리 | 3배 |

### 전제 조건
- 정밀 설계는 변경 시 **체크리스트 기반 다중 파일 수정**. Skill 1개 변경이 다른 파일 4-7개에 파급.
- AgenticWorkflow의 DECISION-LOG.md 패턴 같은 ADR 필수 — 안 하면 일관성 잃음.

### 트레이드오프
- 정밀의 변경 비용은 **선형 누적** (각 도메인이 같은 7-step 체크리스트). 미니멀은 **2-3개 도메인까지는** 변경 비용이 더 낮음. 4개부터 미니멀이 무너지기 시작 (2.1.E 분석).
- 정밀 시스템은 **새 도메인 추가가 안전** (path-scoped + skill 격리). 미니멀은 안전성 vs 단순성 트레이드오프.

### 한계
- 정밀 설정의 유지보수 자체를 **워크플로우 generator로 자동화**할 수 있다면 (AgenticWorkflow의 `workflow-generator` skill처럼) 변경 비용 감소. 그러나 generator의 정확도가 또 다른 문제.

### 반증 사례
- AgenticWorkflow CLAUDE.md 자체가 정밀 시스템 유지보수의 무게를 보여주는 사례 — `/install`, `/maintenance` 슬래시 커맨드를 별도로 만들어야 하는 정도의 부담.

### 🏷️ 로컬 실행 태그: ✅로컬OK

**근거 3개**:
1. AgenticWorkflow `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/CLAUDE.md` — 27개 hook 스크립트 + 3개 subagent + 2개 skill 구조.
2. `code.claude.com/docs/en/skills#skill-descriptions-are-cut-short` — description 누적 시 skill 수 상한.
3. `code.claude.com/docs/en/sub-agents#choose-the-subagent-scope` — 6단계 우선순위 (managed/CLI/project/user/plugin) 관리 부담.

---

## 2.2.F 정밀 설정의 토큰 비용 — 정량 모델

### 작동 원리
| 항목 | 토큰 (idle) | 토큰 (active) | 비고 |
|------|------------|---------------|------|
| User CLAUDE.md (`~/.claude/CLAUDE.md`, 100줄) | 1,500 | 1,500 | 항상 |
| Project CLAUDE.md (200줄) | 3,000 | 3,000 | 항상 |
| Project nested CLAUDE.md × 3 도메인 | 0 | 4,500 (해당 도메인 활성 시 1개) | on-demand |
| `.claude/rules/*.md` × 5 (path-scoped) | 0 | ~1,500 (매치 시 1-2개) | on-demand |
| Subagent description × 6 | 600 | 600 | 항상, ~100 토큰/개 |
| Subagent body | 0 | 0 (main 컨텍스트에 안 들어옴) | 격리 |
| Skill description × 5 | 1,250 | 1,250 | 항상 |
| Skill body × 1 (invoke 시) | 0 | 6,000 | 가장 최근 |
| Hook output (additionalContext, 누적) | ~500 | ~3,000 | 10K cap |
| **합계 (idle)** | **~6,850** | | |
| **합계 (active, 도메인 1개 + skill 1개 invoke + 답변 5턴)** | | **~21,350** | |

200K 컨텍스트의 **3.4% (idle) → 10.7% (active)**. 미니멀 (1.5%/6.5%) 대비 **2배** 소비.

### 전제 조건
- `disable-model-invocation: true` skill은 description 미포함 → 절약 가능.
- `claudeMdExcludes`로 무관 nested CLAUDE.md 제외 시 활성 시 4,500 → 0 가능.
- Plugin subagent로 옮기면 main의 description budget에서 빠지지만 plugin namespace로 분리됨.

### 트레이드오프
| 차원 | 정밀 비용 | 정밀 이익 |
|------|-----------|----------|
| 토큰 (idle) | 미니멀 대비 +3,800 | 즉각 도메인 분기 가능 |
| 토큰 (active) | 미니멀 대비 +8,300 | retrieval 10K이 main에 안 들어옴 (subagent 격리) |
| 컨텍스트 압축 | active 21K = compaction 빈도 ↑ | skill compaction budget 25K 활용 |

### 한계
1. **active 21K는 사용자 작업 가용 컨텍스트 179K** — 큰 PDF 1개(~30K) 읽기는 가능하지만 다중 PDF 비교 시 압박.
2. **Subagent description 6개 × 100 토큰 = 600**은 description 길이 함수. 200자 description이면 1,200 토큰으로 두 배.
3. **Skill compaction 시 most-recent부터 보존** → 오래 안 쓴 skill drop. 장기 세션에서 일관성 ↓.

### 반증 사례
- skills docs §"Skill descriptions are cut short" — 8,000자 default budget. **5개 skill이 description 1,536자 cap에 가까우면 budget 거의 닿음** → 추가 skill 시 truncation으로 키워드 잘림.
- AgenticWorkflow `_context_lib.py`가 244KB(!) — context 라이브러리 자체가 컨텍스트 비용을 인지하고 별도 파일로 분리한 증거.

### 🏷️ 로컬 실행 태그: ✅로컬OK

**근거 3개**:
1. `code.claude.com/docs/en/skills#skill-descriptions-are-cut-short` — 8,000자/1% budget.
2. `code.claude.com/docs/en/skills#skill-content-lifecycle` — 25,000 토큰 compaction.
3. `code.claude.com/docs/en/hooks` — additionalContext 10K cap.

---

# 충돌 지점 — Branch 2.1 vs 2.2

## 충돌 1: 인용 강제의 보장 수준

| 측면 | Branch 2.1 (Minimal) | Branch 2.2 (Precision) |
|------|---------------------|----------------------|
| 메커니즘 | PostToolUse + Stop hook regex (2 layer) | PreToolUse 화이트리스트 + PostToolUse regex + SubagentStop 검증 + fact-checker subagent + Stop hook (5 layer) |
| 보장 수준 | ~85-90% (PostToolUse 비-blocking + GitHub #34600 영향) | ~98% (다층 + 독립 검증) |
| 주장 | "단순 regex로 충분하다 — Claude가 형식만 따라가면 된다" | "환각 인용은 형식뿐 아니라 의미도 거짓이다 — 독립 검증 필수" |
| 약점 | 환각 인용(fabricated source) 탐지 불가 | 5-layer가 false positive 시 사용자 피로 |

**해소 불가능한 본질**: PostToolUse의 비-blocking 한계는 미니멀이든 정밀이든 동일. 정밀이 fact-checker subagent로 우회한다는 점이 핵심 차별. 미니멀이 이 단계 없이 인용 강제를 주장하면 **환각에 취약**하다.

## 충돌 2: CLAUDE.md 단일성 vs 계층화

| 측면 | Branch 2.1 | Branch 2.2 |
|------|-----------|-----------|
| 주장 | "단일 200줄 CLAUDE.md가 가장 안정적. 분할은 일관성을 깬다" | "도메인별 path-scoped rules가 토큰 효율을 극대화" |
| 근거 | memory docs §"Consistency: if two rules contradict each other, Claude may pick one arbitrarily" | memory docs §"path-scoped rules trigger when Claude reads files matching the pattern" |
| 약점 | 다중 도메인 (의료기기 + 제약 + 식품)에서 200줄 필연 초과 | 6단계 계층 충돌 시 임의 선택 |

**해소**: 1-2개 도메인이면 미니멀 정합. 3개 이상이면 정밀 필연 — 사용자의 도메인 수가 결정 변수.

## 충돌 3: Subagent 분리의 실효성

| 측면 | Branch 2.1 | Branch 2.2 |
|------|-----------|-----------|
| 주장 | "Subagent 6개는 description budget만 잠식하고 실제 격리 효과는 의심스럽다" | "Subagent 격리는 retrieval 10K 토큰을 main에서 제거하는 유일한 메커니즘" |
| 근거 | description 6 × 100 = 600 토큰은 매 세션 항상 비용 | sub-agents docs §"Each subagent runs in its own context window" |
| 약점 | translator/fact-checker 없이 환각 검증 불가 | YAML 한 줄 오타로 invoke 실패 시 silent degradation |

**해소 불가능한 본질**: subagent의 격리는 **fork와 다르게 input isolation이 강함**. Main 컨텍스트의 오염을 막는 유일한 메커니즘이라 정밀 측 주장이 우위. 단 이는 **2개 이상 subagent**에서 의미 — 1개 subagent면 미니멀+1개로도 충분.

---

# 두 관점의 합의 (Consensus)

1. **Hook은 양 진영의 공통 토대**. 미니멀이든 정밀이든 결정론적 강제는 hook뿐이며, exit code 의미(0/1/2)와 blocking 매트릭스는 동일하게 중요. **PostToolUse 비-blocking 한계는 양쪽 모두의 본질적 제약**.

2. **CLAUDE.md는 system prompt가 아니다** — `--append-system-prompt`만이 시스템 수준 강제 가능. memory docs가 명시. 양쪽 모두 CLAUDE.md adherence를 보장으로 주장해선 안 됨.

3. **로컬 실행 불변은 컴포넌트별로 ⚠️ 표시 필수**. WebFetch/WebSearch/Playwright MCP는 모두 Anthropic API 경유. **`screencapture`가 macOS native 유일한 ✅ 완전로컬 스크린샷 경로**.

4. **AgenticWorkflow의 기존 패턴 (translator, fact-checker, context preservation hooks, output_secret_filter)은 QA 참모 시스템에 직접 재사용 가능**. 양 진영 모두 인정. 미니멀은 fact-checker만 빌리고, 정밀은 6개 모두 빌린다.

5. **200줄 권장은 양보 불가**. memory docs가 "Files over 200 lines consume more context and may reduce adherence"라고 명시. 미니멀은 단일 200줄 / 정밀은 다중 ≤200줄 — 형식만 다름.

6. **`disable-model-invocation: true`의 가치**: deploy/citation-verify 같은 부작용 skill은 manual-only가 안전. 양 진영 모두 동의 가능.

7. **`isolation: worktree`는 fact-checker / regulatory-retriever 같은 독립 검증 에이전트의 표준**. 양 진영 모두 채택 권장 (단 미니멀은 1개, 정밀은 2-3개).

---

# 🅿️ 파킹 로트 (Parking Lot)

본 보고서가 다루지 못했거나 추가 조사 필요 항목.

| # | 항목 | 사유 |
|---|------|------|
| P-1 | **Anthropic API 우회 가능한 100% 로컬 LLM 옵션** (Ollama/LM Studio 등)과 Claude Code의 호환성 | "로컬 실행 불변" 절대 요건이 강하면 Claude Code 자체를 재고할 필요. 본 보고서는 Claude Code 사용 전제. |
| P-2 | **MCP server를 macOS 로컬 daemon으로 운영** (예: 로컬 PDF 캐시 서버, 로컬 hyperlink validator) | sub-agents의 `mcpServers` 인라인 정의로 가능. 정밀 설계 확장 옵션. |
| P-3 | **`--append-system-prompt`로 인용 강제를 시스템 프롬프트 수준으로 격상**하는 launcher script | CLAUDE.md adherence 본질적 한계 우회. 매 invocation에 반복되어야 함. |
| P-4 | **Auto memory (v2.1.59+)와 도메인별 MEMORY.md 분리 전략** | QA 참모 시스템의 장기 학습 (자주 묻는 질문 패턴, 실수 회복 등). 본 보고서는 manual CLAUDE.md 위주. |
| P-5 | **Agent Teams (별도 세션 간 통신)을 활용한 비동기 fact-checking** | 단일 세션 subagent와 다른 메커니즘. 정밀 설계의 추가 진화 경로. |
| P-6 | **`InstructionsLoaded` hook으로 path-scoped rules 디버깅 자동화** | 정밀 설계의 6단계 CLAUDE.md 충돌 진단 도구. |
| P-7 | **GitHub Issue #34600 (Stop hook exit 2 표시 버그)의 우회책** | 인용 강제의 마지막 보루가 깨질 위험. workaround 검증 필요. |
| P-8 | **TaskCreate/TaskUpdate (defferred tools) 활용한 워크플로우 추적** | 본 보고서는 task tracking 미사용. QA 참모 시스템에서 multi-step 답변 작성 시 활용 가능. |
| P-9 | **사용자가 macOS Sequoia 26.x 사용 중인지 확인 필요** — `screencapture` CLI는 OS 버전에 따라 옵션 차이. 권한 (화면 녹화 권한 부여) 필요. | 로컬 스크린샷 경로의 실효성 사전 검증 항목. |
| P-10 | **`SLASH_COMMAND_TOOL_CHAR_BUDGET` 환경변수로 description budget 확장** 후 skill 6+ 운영 가능성 | 정밀 설계의 skill 상한(5개) 돌파 옵션. 미문서화 부작용 가능성. |
| P-11 | **CLAUDE.md `<!-- comments -->`로 maintainer note를 토큰 비용 없이 추가** | memory docs §"Block-level HTML comments are stripped". 양 진영 모두 활용 가능한 토큰 절약 기법. |
| P-12 | **`paths` frontmatter로 도메인별 skill 자동 활성화** vs **명시적 `/qa-citation` 호출** 어느 것이 사용자 인지 부하가 낮은가 | 사용자 1인의 1주일 trial 필요. |

---

## 핵심 사료 (Sources)

- [Memory — CLAUDE.md hierarchy and behavior](https://code.claude.com/docs/en/memory)
- [Skills — SKILL.md, frontmatter, progressive disclosure](https://code.claude.com/docs/en/skills)
- [Sub-agents — frontmatter, isolation, skills preload](https://code.claude.com/docs/en/sub-agents)
- [Hooks reference — 27 events, exit codes, blocking matrix](https://code.claude.com/docs/en/hooks)
- [Skill authoring best practices](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/best-practices)
- [Claude Code settings hierarchy](https://docs.anthropic.com/en/docs/claude-code/settings)
- [GitHub Issue #34600 — Stop hook exit 2 displays as 'Stop hook error'](https://github.com/anthropics/claude-code/issues/34600)
- [5 Claude Code Hook Mistakes That Silently Break Your Safety Net (dev.to/yurukusa)](https://dev.to/yurukusa/5-claude-code-hook-mistakes-that-silently-break-your-safety-net-58l3)
- [Using Playwright MCP with Claude Code (Simon Willison TIL)](https://til.simonwillison.net/claude-code/playwright-mcp-claude-code)
- [Claude Code Hook Control Flow (Steve Kinney)](https://stevekinney.com/courses/ai-development/claude-code-hook-control-flow)
- AgenticWorkflow 로컬: `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/CLAUDE.md`
- AgenticWorkflow 로컬: `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/settings.json`
- AgenticWorkflow 로컬: `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/agents/fact-checker.md`
- AgenticWorkflow 로컬: `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/agents/translator.md`
- AgenticWorkflow 로컬: `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/agents/reviewer.md`
