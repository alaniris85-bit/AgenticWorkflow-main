---
type: distilled
round: round-04
created: 2026-04-28
source-raw: raw/teammate-6-data-flow-architect.md
distillation-method: "원문의 결론·표·Top-N만 추출, 새로운 종합 없음"
distilled-by: claude-opus-4-7
local-execution-conflict: false
cli-subscription-compliance: ok
---

# T6 Summary — Data Flow Architect

## 5가지 핵심 결론

1. **원자적 쓰기 idiom 코드베이스에 이미 존재** (`_context_lib.py:2257-2285`) — `atomic_write()` + `append_with_lock()` verbatim 재사용. 신규 발명 금지.
2. **5 state surfaces SOT** (절대 기준 2 준수 + 쓰기 cadence별 분할). 단일 작성자 = Claude Code orchestrator.
3. **Evidence chain = SQLite WAL + JSONL 미러**. SQLite는 joinable audit replay, JSONL은 crash-survivable append-only ground truth. Parquet/DuckDB는 parking-lot.
4. **Real-time은 사용자 가시 latency에만** (Q&A inquiry, citation verifier, inbox arrival). 그 외 (corpus rebuild, RSS poll, delivery retry)는 launchd batch.
5. **로컬 viability**: ingest/retrieval/archive/evidence chain/audit replay 모두 LOCAL-OK. embeddings/notifications/regulatory feeds는 LOCAL-PARTIAL. 본 설계에 LOCAL-BLOCKED 없음.

## Real-time vs Batch 결정 매트릭스

| 작업 | Mode | LOCAL |
|---|---|---|
| User Q&A | real-time | LOCAL-OK (모델 호출 partial) |
| 인박스 PDF 도착 (drag) | real-time (file-watch) | LOCAL-OK |
| Bulk 과거 PDF 인입 (1000s) | batch (launchctl) | LOCAL-PARTIAL |
| 규제 delta poll (FDA/EMA/MFDS RSS) | batch (cron 06:00/18:00 KST) | LOCAL-PARTIAL |
| EMA/FDA RSS push (SSE 지원 시) | real-time (long-lived) | LOCAL-PARTIAL |
| Embedding refresh (corpus rebuild) | batch (Sun 02:00) | LOCAL-OK or PARTIAL |
| Citation verifier | real-time (per citation) | LOCAL-OK |
| Audit archive write | real-time atomic | LOCAL-OK |
| Telegram/Gmail 알림 | real-time (best-effort) | LOCAL-PARTIAL |
| Audit replay | batch (manual) | LOCAL-OK |
| Telegram inbound (MCP) | real-time (stdio) | LOCAL-PARTIAL |

## 3개 흐름도 (mermaid 다이어그램, raw §2)

**Flow 1 — Inbound 인입**: PDF 도착 → fswatch → flock+sha256 → atomic mv staging → pdftotext+pdftoppm 300dpi → corpus/<sha>/ + SQLite documents → embed.py 청킹+임베딩 → SQLite-vss → mv archive/ → `.processed` 마커 → `mdimport` Spotlight 인덱스

**Flow 2 — Inquiry Q&A**: user Q → hash → SQLite-vss top-K + BM25 → 후보 청크 → Claude compose+cite → **verifier (NFC normalize) [fail-closed gate]** → pdftoppm+Pillow highlight → skim:// build → answer.md → atomic_write archive/YYYY/MM/QID.md → INSERT evidence_chain → notify (Telegram+Gmail)

**Flow 3 — Outbound delivery**: archive → evidence_chain SELECT → jinja2 per-channel render → outbox/{telegram,gmail}/QID.{json,eml}.partial → atomic rename → delivery.py launchd 60s → 성공 → delivered/ + delivery.jsonl append; 실패 5x → dead-letter/ + alert

## APFS 원자적 쓰기 패턴

| 패턴 | 용도 | 코드 위치 |
|---|---|---|
| tempfile + fsync + rename + dir fsync | 단일 파일 atomic | `atomic_write.sh` (raw §3.1) |
| `cp -c` clonefile(2) | O(1) evidence freeze 스냅샷 | raw §3.2 |
| Python `fcntl.flock` | cross-process advisory lock | `_context_lib.py:2275-2285` |
| `shlock(1)` (Darwin) | 셸 atomic lockfile | raw §3.4 |
| `fswatch + mv -n` | 인박스 atomic 이동 | raw §3.5 |
| launchd LaunchAgent | 주기적 폴 (cron 비추) | raw §3.6 |

## SOT 5 surfaces — `~/qa/state.yaml` (단일 작성자 = orchestrator)

```yaml
schema_version: "2026-04-27"
question:
  active_qid, inbox, in_flight: {qid, text, received_at, source, status, model, retry_count}, completed_today
corpus:
  index_db, embedding_model, embedding_dim, doc_count, last_full_rebuild, last_incremental_add, pending_ingest, failed_ingest
evidence:
  chain_db, chain_count, last_appended_at, unverified_qids, reverification_queue
archive:
  root, layout, total_archived, outbox: {*_pending, *_delivered, *_dead_letter}, last_delivery_at
trend:
  feeds: {fda_drugs, ema_human, mfds_notice}: {url, etag, last_modified, last_polled_at, last_seen_guid, consecutive_failures}
  delta_queue
```

**5 surface 정당화**: 다른 쓰기 cadence → collapse 시 매 이벤트마다 거대 파일 exclusive lock → 분리는 surface별 독립 lock 가능.

## Evidence Chain SQLite DDL (WAL + JSONL 미러)

5 테이블:
- `documents` — doc_sha256 (PK content-addressed), agency, doc_title, doc_version_tag, ingest_tool_ver
- `questions` — qid (PK), question_nfc, source_channel
- `answers` — qid (FK), primary_model + primary_model_ver, prompt_sha256, response_sha256, verifier_status (passed/failed/partial)
- `citations` — (qid, ordinal) UNIQUE, doc_sha256 (FK), page_number, bbox_*, quoted_text_nfc, quoted_text_sha256, page_image_path, page_highlighted_path, skim_deep_link, verifier_status (exact_match/nfc_match/failed)
- `model_invocations` — (qid, seq) UNIQUE, model_id, role, prompt_sha256, response_sha256, tool_calls_json

**왜 SQLite (Parquet/DuckDB 아님)**: write rate 낮음 (≤ 수천 답변/년), WAL은 concurrent reader + 1 writer trivial, macOS 내장, `cp -c` O(1) 스냅샷.

**JSONL 미러**: `evidence.jsonl` append-only with flock — sqlite 손상 시 ground truth 보존.

## Failure & Resume — 11개 실패 지점별 전략 (raw §6)

핵심: 모든 실패는 `.partial` 마커 또는 idempotency 키로 멱등 재시도. NFC verifier 실패 = fail-closed (3회 재시도 후 답변 거부). Disk full 시 `_context_lib.py` `atomic_write`이 `os.unlink(tmp)` cleanup.

**Idempotency 키**: 인입=`doc_sha256`, Q&A=`qid="Q-"+iso_date+"-"+sha256(question_nfc+received_at)[:8]`, Citations=`(qid, ordinal)`, Delivery=outbox filename `QID.json`.

## Parking Lot (raw §7 12개)

CRDT, Event sourcing, DuckDB/Parquet, watchman, raw kqueue, Spotlight FTS, WS bidirectional MCP for Telegram, bounded queue backpressure, APFS `tmutil localsnapshot`, cross-machine sync (iCloud Drive vs syncthing), LittleSnitch network-egress 통합.

**source-raw 역참조**: `raw/teammate-6-data-flow-architect.md`
