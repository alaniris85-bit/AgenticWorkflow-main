---
type: distilled
round: round-02
teammate-id: 2
teammate-role: configuration-architect
source-raw: ../raw/teammate-2-configuration-architect.md
distillation-method: "원문의 결론·핵심 표·Top-N·파킹로트만 추출. 새로운 종합·해석 없음."
distilled-by: claude-opus-4-7
created: 2026-04-27
axis-name: tech-theory
local-execution-conflict: true
local-execution-note: "Playwright MCP는 Anthropic 송신 ⚠️. WebSearch/WebFetch ❌LOCAL-BLOCKED. raw에서 상속."
local-execution-tag-counts:
  ok: 8
  partial: 5
  blocked: 1
---

# Teammate 2 — Configuration Architect (Distilled)

> ⚠️ **요약 한정**: 원문은 [raw/teammate-2-configuration-architect.md](../raw/teammate-2-configuration-architect.md). 종합 단계에서 충돌·뉘앙스 검증 시 raw 참조 의무.

## 핵심 결론

**1-2개 도메인이면 미니멀(단일 200줄) 정합. 3개 이상이면 정밀(path-scoped) 필연 — 사용자 도메인 수가 결정 변수**. QA 참모는 의료기기/제약/식품/화학 다중 가능성 → **정밀 우세**. 단 PostToolUse blocking 본질 한계는 동일 → **fact-checker subagent + 결정론적 검증 게이트 결합 필수**.

## 7개 중요 사실 (원문 §0)

1. CLAUDE.md = user message로 system prompt 뒤 주입 (시스템 강제는 `--append-system-prompt`만)
2. CLAUDE.md walk-up + concat (override 아님, merge)
3. Skill description은 launch에서 항상 로드 (1,536자 cap, 8K총 budget)
4. Subagent description은 main 컨텍스트에 (delegate 결정용)
5. Hooks는 결정론적 (LLM 해석 없음). Exit 2 = blocking. PostToolUse는 blocking 불가
6. Claude Code 자체는 ✅로컬OK, Anthropic API 호출은 네트워크 필수
7. Playwright MCP는 모든 페이지 콘텐츠를 Anthropic API로 송신

## 토큰 정량 모델 (원문 §2.1.D + §2.2.F)

| 차원 | Minimal idle | Minimal active | Precision idle | Precision active |
|------|------|------|------|------|
| CLAUDE.md | 3,000 | 3,000 | 4,500 (User+Project) | 4,500 |
| Subagent desc | 0 | 0 | 600 | 600 |
| Skill desc | 50 | 50 | 1,250 | 1,250 |
| Skill body invoke | 0 | 6,000 | 0 | 6,000 |
| Nested CLAUDE.md (lazy) | 0 | 0 | 0 | 4,500 |
| Hook output | 0 | 1,000 | 500 | 3,000 |
| Path-scoped rules | 0 | 0 | 0 | 1,500 |
| **합계** | **~3,050** | **~13,000** | **~6,850** | **~21,350** |
| 200K 컨텍스트 비율 | 1.5% | 6.5% | 3.4% | 10.7% |

## Branch 2.1 vs 2.2 충돌 3건 (원문)

| # | 측면 | 2.1 (Minimal) | 2.2 (Precision) |
|---|------|---------------|-----------------|
| 1 | 인용 강제 보장 | ~85-90% (regex 2층) | ~98% (5층 + fact-checker) |
| 2 | CLAUDE.md 단일 vs 계층 | 단일 200줄 | 6계층 path-scoped |
| 3 | Subagent 분리 실효성 | description budget 잠식만 | retrieval 격리로 main 보호 |

## QA 참모 6-Subagent 토폴로지 (원문 §2.2.B)

| Subagent | tools | model | isolation | memory | 역할 |
|---------|-------|-------|-----------|--------|------|
| regulatory-retriever | Read,Glob,Grep,WebSearch,WebFetch,Bash(curl) | sonnet | worktree | project | MFDS/FDA/EMA/ICH/ISO 1차 자료 수집 |
| screenshot-capturer | Read,Bash(screencapture,magick) | haiku | (none) | (none) | PDF 페이지 캡쳐 + 좌표 메타 |
| citation-verifier | Read,Grep,WebFetch | opus | worktree | project | 인용·하이퍼링크·페이지 검증 |
| fact-checker | Read,Glob,Grep,WebSearch,WebFetch | opus | worktree | project | claim-by-claim 독립 검증 |
| translator | Read,Write,Glob,Grep | opus | (none) | project | 영→한 번역 + 용어집 |
| synthesizer | Read,Write,Edit | opus | (none) | (none) | 통합 답변 생성 |

## QA 참모 5-Skill 권장 (원문 §2.2.C)

1. `regulatory-search` (project, ✅로컬+API)
2. `citation-verifier` (project, ✅로컬+API)
3. `screenshot-capture` (project, `disable-model-invocation: true` manual-only, ✅로컬)
4. `hyperlink-validator` (project, ✅로컬+API)
5. `domain-knowledge` (personal, `user-invocable: false` 백그라운드, ✅로컬)

## 27 Hook 이벤트 중 14개 활용 (원문 §2.2.D)

핵심 hook: SessionStart(컨텍스트 회복) · UserPromptSubmit(질문 분류) · PreToolUse(Bash/WebFetch 화이트리스트) · PostToolUse(시크릿 필터·인용 검증) · SubagentStop(pACS 강제) · Stop(인용 audit) · PreCompact/PostCompact(컨텍스트 보존·재주입) · SessionEnd(스냅샷)

## 두 관점의 합의 7건 (원문)

1. Hook은 양 진영 공통 토대
2. CLAUDE.md ≠ system prompt
3. 로컬 실행은 컴포넌트별 ⚠️ 표시 (`screencapture`만 완전 로컬)
4. AgenticWorkflow 패턴 직접 재사용
5. 200줄 권장 (단일 vs 다중 분리만 다름)
6. `disable-model-invocation: true`로 부작용 skill manual-only
7. `isolation: worktree`는 fact-checker 표준

## 변경 비용 매트릭스 (원문 §2.2.E)

| 변경 | Minimal | Precision | 차이 |
|------|---------|-----------|------|
| 신규 도메인 추가 | 1줄 | 7-step | 7배 |
| 신규 인용 형식 | regex 1줄 | 4 파일 수정 | 4배 |
| Hook 1개 추가 | (≤4 한도 위반) | settings + 스크립트 + 테스트 | n/a |
| 신규 사용자 (1→2인) | 공유 | 분리·개인화·메모리 | 3배 |

## 파킹 로트 12건

P-1 100% 로컬 LLM 호환성 / P-2 MCP 로컬 daemon / P-3 `--append-system-prompt` launcher / P-4 Auto memory v2.1.59 / P-5 Agent Teams / P-6 InstructionsLoaded hook / P-7 GitHub #34600 우회책 / P-8 TaskCreate 활용 / P-9 macOS Sequoia 26.x 권한 / P-10 SLASH_COMMAND_TOOL_CHAR_BUDGET / P-11 HTML 주석 토큰 절약 / P-12 paths vs `/qa-citation` 인지 부하
