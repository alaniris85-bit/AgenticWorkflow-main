---
type: distilled
round: round-03
teammate-id: 6
teammate-role: state-recovery-coder
source-raw: ../raw/teammate-6-state-recovery-coder.md
distillation-method: "원문의 결론·핵심 표·Top-N·파킹로트만 추출. 새로운 종합·해석 없음."
distilled-by: claude-opus-4-7
created: 2026-04-27
axis-name: coding-implementation
local-execution-conflict: false
local-execution-note: "전체 상태 관리 스택 LOCAL-OK. 머신 스왑 tar 번들 LOCAL-OK. raw에서 상속."
local-execution-tag-counts:
  ok: 6
  partial: 0
  blocked: 0
---

# Teammate 6 — State & Recovery Coder (Distilled)

> ⚠️ **요약 한정**: 원문은 [raw/teammate-6-state-recovery-coder.md](../raw/teammate-6-state-recovery-coder.md).

## 핵심 결론

**5 상태 면 분해 + 단일 작성자 규율 + 시점 재현 아카이브**. 기존 SOT 패턴 그대로 + SQLite 아카이브 + (옵션) LanceDB 벡터. 머신 스왑은 tar 번들 LOCAL-OK.

## 5 상태 면 분해 (원문 §1)

| 면 | 저장 | 작성자 |
|---|---|---|
| Per-Q&A | JSON + 스냅샷 | Orchestrator only |
| Corpus Index | YAML + LanceDB | @corpus-updater 보고 → Orchestrator merge |
| Evidence Cache | SQLite (메타) + filesystem (PNG) | append-only logs per @verifier |
| Archive | SQLite + JSONL | append-only |
| Trend Digest | YAML rolling + SQLite analytics | 시간창 append |

## 단일 작성자 규율 (원문 §2)

```
@corpus-updater → reports → Orchestrator
@retriever → reports → Orchestrator
@verifier → append-only verification_log.jsonl → Orchestrator (sole merger)
@trend-scout → reports → Orchestrator
Orchestrator → SOT writes (10 tool calls마다 atomic merge)
```

기존 `save_context.py` (lines 35-80) fcntl.flock 패턴 그대로 채택.

## 복구 시나리오 4종 (원문 §3)

| Scenario | 메커니즘 |
|---|---|
| A. Context overflow + /clear | save_context (SessionEnd) → restore_context (SessionStart) → Read pointer. QA-specific 힌트 추가 |
| B. Corpus 업데이트 | point-in-time archive (`corpus_version_at_qa_time` + `archived_regulations_snapshot`) |
| C. Old citation 재검증 | qa_archive 쿼리 → cached PNG + @fact-checker |
| D. Mac 스왑 | `tar -czf qa_backup.tar.gz` → 동일 경로 복원, LOCAL-OK |

## 권장 저장소 구조 (원문 §4)

```
├── state.yaml                    ← Orchestrator SOT (기존 패턴)
├── qa_archive.db                 ← SQLite: 역사적 Q&A + 증거 메타
├── .lancedb/                     ← (옵션) 벡터 인덱스
├── .claude/context-snapshots/    ← 세션 스냅샷 + Knowledge Archive (기존)
└── .claude/evidence/             ← Cached PNG (filesystem)
```

토큰 예산: 1000 Q&A ≈ 800KB 비압축, 스냅샷 압축 한도 내.

## Reverse Check (원문 §5)

1. 백업/복원 `.sh` 스크립트 — 머신 스왑용
2. 우발적 SOT 손상 복구 — setup_maintenance.py 검증 hook 추가
3. 멀티-머신 sync — 단일 Mac 원칙, 수동 rsync
4. Evidence PNG retention 정책 — 90일 후 archive
5. Corpus 시맨틱 버전 (Q1-2026-update) — SHA-256 외 추가

## 파킹 로트 (원문 §6)

- 규제 변경 감지 (섹션별 SHA-256)
- 증거 이미지 형식 (JPEG vs PNG — MVP는 PNG)
- Verifier override 워크플로우 (충돌 시 ADR 필요)
- 트렌드 digest UI (HTML 대시보드)
- Cross-question 중복 제거 (UX 결정)

## 검토 repo 경로

CLAUDE.md, docs/protocols/context-preservation-detail.md, .claude/hooks/scripts/{_context_lib,save_context,restore_context}.py, .claude/settings.json, .claude/context-snapshots/{latest.md,knowledge-index.jsonl}
