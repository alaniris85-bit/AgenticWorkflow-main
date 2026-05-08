---
type: distilled
round: round-03
teammate-id: 4
teammate-role: skills-hooks-commands-developer
source-raw: ../raw/teammate-4-skills-hooks-commands-developer.md
distillation-method: "원문의 결론·핵심 표·Top-N·파킹로트만 추출. 새로운 종합·해석 없음."
distilled-by: claude-opus-4-7
created: 2026-04-27
axis-name: coding-implementation
local-execution-conflict: true
local-execution-note: "WebFetch + WebSearch (built-in) ❌LOCAL-BLOCKED. 신규 컴포넌트 대부분 LOCAL-OK. raw에서 상속."
local-execution-tag-counts:
  ok: 12
  partial: 3
  blocked: 2
---

# Teammate 4 — Skills/Hooks/Commands Developer (Distilled)

> ⚠️ **요약 한정**: 원문은 [raw/teammate-4-skills-hooks-commands-developer.md](../raw/teammate-4-skills-hooks-commands-developer.md).

## 핵심 결론

**전략: 범용(3.1) 최대화, 특화(3.2) 최소화.** 약 10개 재사용 컴포넌트 + 약 5개 QA 특화 오케스트레이션. 기존 인프라(@translator/@reviewer/@fact-checker, output_secret_filter, restore_context, save_context, block_destructive_commands, setup_init/maintenance)는 거의 그대로 재사용.

## 재사용 매트릭스 (원문 §1)

| 컴포넌트 | 재사용 수준 |
|---|---|
| @translator / @reviewer / @fact-checker | 완전 재사용 (glossary 확장만) |
| output_secret_filter / restore_context / save_context / block_destructive_commands | 완전 재사용 |
| setup_init / setup_maintenance | 완전 재사용 |
| workflow-generator skill | 부분 재사용 (확장) |

## 신규 컴포넌트 (원문 §2)

### Sub-agents (5)
| Agent | 🏷️ |
|---|---|
| @retriever | LOCAL-OK |
| @citer | LOCAL-OK |
| @qa-answerer | LOCAL-OK |
| @trend-scout | LOCAL-PARTIAL |
| @verifier | LOCAL-OK |

### Skills (4)
- `regulation-ingest` — PDF/URL 파싱 + metadata.yaml [LOCAL-OK]
- `citation-verify` — PreToolUse 결정적 인용 검증 [LOCAL-OK]
- `evidence-bundle` — 인용 footnote 집계 [LOCAL-OK]
- `qa-domain-tuning` — glossary + taxonomy 주입 [LOCAL-PARTIAL]

### Hooks (5)
- `citation_format_guard` PreToolUse Write [LOCAL-OK]
- `source_freeze_on_fetch` PostToolUse WebFetch [LOCAL-OK]
- `citation_audit_log` PostToolUse Bash [LOCAL-OK]
- `qa_pacs_mandatory` Stop [LOCAL-OK]
- `question_scope_guard` PreToolUse WebFetch [LOCAL-OK]

### Slash Commands (5)
- `/qa-ask` [LOCAL-OK]
- `/reg-ingest` [LOCAL-OK]
- `/trend-digest` [LOCAL-PARTIAL]
- `/verify-citation` [LOCAL-OK]
- `/show-sources` [LOCAL-OK]

### MCP Servers
- WebFetch (built-in): ❌LOCAL-BLOCKED — cache-first + audit trail
- WebSearch (built-in): ⚠️LOCAL-PARTIAL — 결과는 input, source of truth 아님
- (Custom) PDF parser MCP: LOCAL-OK 옵션
- (Custom) Regulatory taxonomy API: LOCAL-BLOCKED → 로컬 YAML 워크어라운드

## 범용 vs 특화 (원문 §3)

| 컴포넌트 | 결정 |
|---|---|
| @retriever / @citer / @verifier | 범용 (3.1) |
| regulation-ingest / citation-verify / evidence-bundle / domain-tuning | 범용 (3.1) |
| 모든 hooks | 범용 (3.1) |
| @trend-scout + /trend-digest | 범용 (3.1) |
| `/qa-ask` / `/reg-ingest` / `/trend-digest` 커맨드 | QA 특화 (3.2) |
| workflow-qa-citation.md | QA 특화 (3.2) |
| state.yaml (QA SOT) | QA 특화 (3.2) |

## QA 특화 위험 R1-R5 (원문 §4)

1. R1 Citation Drift — source_freeze_on_fetch hook + @verifier
2. R2 Hallucinated Citations — citation_format_guard + @fact-checker
3. R3 Regulatory Update Misses — @trend-scout + manual quarterly
4. R4 Web Fetch Offline 깨짐 — cache-first
5. R5 Citation Traceability Loss — sources.yaml + citations.yaml + Orchestrator single writer

## Reverse Check (원문 §5)

1. Skill 발견 vs 명시 호출 — Orchestrator single writer로 충돌 방지
2. Skill 콘텐츠 크기 한계 — Python pre-extract
3. Hook 실행 순서 — Write tool에만 트리거
4. Sub-agent 컨텍스트 isolation — sources.yaml 공유 ledger
5. **QA 특화 quality gate 부재** — qa_pacs_mandatory 신규
6. MCP 경계 모호성 — fact-checker가 web을 source of truth로 취급 금지

## 파킹 로트 (원문 §6)

- 규제 taxonomy 형식 (YAML vs API)
- Trend-digest 신뢰도 점수
- 다중 PDF 인용 모호성 해소
- 오프라인 규제 업데이트 cadence
- Agent Swarm vs Sequential

## 즉시 빌드 로드맵 (원문 §7 — Phase 3.1)

10개: `.claude/agents/{retriever,citer,verifier}.md` + `.claude/skills/{regulation-ingest,citation-verify,evidence-bundle,domain-tuning}/` + `.claude/hooks/scripts/{citation_format_guard,source_freeze_on_fetch,citation_audit_log}.py`

## Phase 3.2 빌드

6개: `.claude/commands/{qa-ask,reg-ingest,trend-digest}.md` + `workflow-qa-citation.md` + `.claude/state/qa-state.yaml` + glossary 확장
