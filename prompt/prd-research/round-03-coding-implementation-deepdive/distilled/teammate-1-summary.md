---
type: distilled
round: round-03
teammate-id: 1
teammate-role: workflow-orchestration-architect
source-raw: ../raw/teammate-1-workflow-orchestration-architect.md
distillation-method: "원문의 결론·핵심 표·Top-N·파킹로트만 추출. 새로운 종합·해석 없음."
distilled-by: claude-opus-4-7
created: 2026-04-27
axis-name: coding-implementation
local-execution-conflict: true
local-execution-note: "@web-researcher LOCAL-PARTIAL, Anthropic API 호출 자체 LOCAL-PARTIAL. raw에서 상속."
local-execution-tag-counts:
  ok: 10
  partial: 3
  blocked: 0
---

# Teammate 1 — Workflow + Orchestration Architect (Distilled)

> ⚠️ **요약 한정**: 원문은 [raw/teammate-1-workflow-orchestration-architect.md](../raw/teammate-1-workflow-orchestration-architect.md). 종합 단계에서 충돌·뉘앙스 검증 시 raw 참조 의무.

## 핵심 결론

**workflow.md 혼합 권고**: 절차적 외부 셸(QA 답변 경로) + 선언적 `triggers.yaml` 내부(인입·cron). **오케스트레이션 혼합 권고**: 중앙형 Orchestrator 기본 + 배치 인입 시 Swarm. 단일 supervisor 질문 답변에는 분산 swarm 사용 금지(인용 출처 무결성 비복구 손실).

## workflow.md 스타일 비교 (원문 §1)

| 스타일 | 강점 | 한계 | 반증 사례 | 🏷️ |
|---|---|---|---|---|
| 선언적 | tasks 레코드, 인터프리터 walk, `validate_workflow.py` 스키마 게이트 즉시 적용 | 표현 천장 낮음, 복잡 분기 시 nested `when:` 폭발 | "MFDS 2024-12 vs 2021-08 비교 + 재훈련 대상 추출" 류 다중 문서 추론·동적 재계획 | LOCAL-OK |
| 절차적 (현 default) | 가독, `(human)` 체크포인트·Verification 자연스럽게 인라인 | 30+ task 시 컨텍스트 폭발, pACS 자기평가 낙관화 | Dense Checkpoint Pattern 천장 신호 | LOCAL-OK |
| **혼합** | 답변=절차적 / 인입·cron=선언적 | 두 파일 정합성 부담 | — | LOCAL-OK |

## 오케스트레이션 (원문 §2)

| 패턴 | 강점 | 한계 | 🏷️ |
|---|---|---|---|
| **중앙형 Orchestrator (기본)** | 단일 SOT 작성자(절대 기준 2 정합), 인용 출처 단일 진실 | Orchestrator 컨텍스트 병목 (긴 답변 스레드) | LOCAL-OK |
| 분산 Agent Swarm | 병렬 인입 가능 | isolated context — mid-task P2P 불가, 결국 "병렬 + 중앙 조인"으로 축퇴 | LOCAL-OK |
| **혼합 (권고)** | 답변=중앙, 배치 인입=Swarm | — | LOCAL-OK |

## 권장 sub-agent 분배 (원문 §2A)

| Agent | Owns | Write |
|---|---|---|
| @orchestrator | SOT state.yaml, routing | SOT 단일 작성자 |
| @pdf-ingestor | indices/{doc_id}/pages.parquet | own dir |
| @retriever | top-k {doc_id, page, bbox, score} | retrievals/{q_id}.json |
| @citer | resolved citations + PNG 경로 | citations/{q_id}.json |
| @drafter | answer.md | answers/{q_id}.md |
| @web-researcher (LOCAL-PARTIAL) | 트렌드 | trends/YYYY-MM/*.md |
| @reviewer + @fact-checker + @translator | 검증·번역 (기존 재사용) | review/fact/ko 보고서 |

## 로컬 실행 위험 (원문 §3)

- @web-researcher 강제 LOCAL-PARTIAL — local-only 모드 toggle 필요
- 임베딩 모델 OpenAI/Voyage 사용 시 모든 질의가 LOCAL-PARTIAL화 → Setup Hook 검증 필수
- **Anthropic API 자체 LOCAL-PARTIAL** + 질문 텍스트 송출 미보호 (output_secret_filter는 출력만)
- 페이지 PNG `file://` 링크 외부 공유 시 깨짐 → "package answer" zip 번들 필요

## Reverse Check (원문 §4)

- Sub-agent 통신 천장 주장은 현재 구현 한정 (Anthropic 향후 변경 가능)
- workflow.md 스케일링 25-30 task 한계는 일화적
- 한국어 PDF (회전 stamp, 2단, 표) 처리 검증 미수행 → @pdf-ingestor probe 필요
- 미고려: 개정 추적, 질의 캐시, 컴플라이언스 immutable archive

## 파킹 로트 (원문 §5)

- pdf-index MCP 서버 (다른 세션 공유)
- /qa-answer slash command + AskUserQuestion 모호성 처리
- Telegram 채널 skill 활용 (LOCAL-PARTIAL)
- predictive_citation_guard.py 확장
- DKS (Domain Knowledge Structure) Research phase 와이어링

## 검토 repo 경로

CLAUDE.md, soul.md, .claude/skills/workflow-generator/SKILL.md + workflow-template.md + claude-code-patterns.md (lines 117-300), .claude/agents/{translator,reviewer,fact-checker}.md, docs/protocols/{autopilot-execution,quality-gates,ulw-mode}.md
