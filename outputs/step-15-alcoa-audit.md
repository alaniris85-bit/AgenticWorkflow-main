---
type: step-15-alcoa-audit
generated: 2026-05-07
session_id: 1c7e0af22a99
agent: orchestrator
dispatch_action: child-cycle
star_link: FR-8 9속성 + §1.3.3-(i)(ii)(iii)(iv) + V-5~V-8 audit Attributable + V-10 audit + V10-Audit-α 능동 점검
---

# Step 15 — ALCOA+ Audit Log + User Assertion Audit (T4-C 별도 영역)

> 답변 release 직후 audit 박제. ★ 4-keyword 사용자 단언은 일반 audit과 *별도 영역* (§1.3.3-(i) 정합).

## §1. ALCOA+ 9-Attribute Compliance Matrix

| Attribute | 정의 | 자식 시스템 구현 | 현 상태 (assertions.jsonl 11 records) |
|---|---|---|---|
| **A**ttributable | who: user_id | every record has `user_id` field | ✅ |
| **L**egible | UTF-8 readable | JSON line-delimited | ✅ |
| **C**ontemporaneous | when: ts_ISO8601_UTC at event time | every record has `ts_ISO8601_UTC` | ✅ |
| **O**riginal | source verbatim preserved | every record has `source_verbatim` (Korean NL) | ✅ |
| **A**ccurate | canonical English `value` field cross-checks `source_verbatim` | dual representation | ✅ |
| **C**omplete | append-only, no record loss | hash chain detects gaps | ✅ |
| **C**onsistent | prev_hash ↔ this_hash continuity | N4-27 21 CFR Part 11 §11.10(e) hash chain | ✅ verified Step 5 + Step 9 v3 fact-checker |
| **E**nduring | tamper detection | SHA-256 chain breaks on edit | ✅ |
| **A**vailable | local APFS, no network dependency | `.claude/assertions.jsonl` always accessible | ✅ |

## §2. Audit Record Schema

```json
{
  "user_id": "user",
  "ts_ISO8601_UTC": "2026-05-07T...Z",
  "V_id": "<V-N or event-type>",
  "value": "<canonical English representation>",
  "source_verbatim": "<original Korean NL utterance — byte-for-byte preserved>",
  "session_id": "<12-hex Claude Code dispatch session>",
  "prev_hash": "<sha256 hex of previous record's this_hash, or genesis>",
  "this_hash": "<sha256 hex of (prev_hash + json.dumps(rec_no_hash, sort_keys=True))>"
}
```

## §3. T4-C Separate Audit Area (★ 4-keyword user assertions)

Per PRD §1.3.3-(i): ★ 4 키워드 임계 사용자 단언은 *일반 사용자 입력과 분리* — separate area within the same `assertions.jsonl` chain (V_id namespace `V-5` / `V-6` / `V-7` / `V-8` / `V-10`).

| V-N | 단언값 (records 1~5) | 정합 |
|---|---|---|
| V-5 (record 1) | verbatim 95% (Levenshtein ≥0.97) | §1.3.1 ★ 4 키워드 임계 분리 |
| V-6 (record 2) | 200 dpi (PyMuPDF default) | |
| V-7 (record 3) | L-1-δ + L-1-ε fallback | |
| V-8 (record 4) | 3-type all (regulatory + trend + direction) | |
| V-10 (record 5) | single-user only (pure V-10) | |

**별도 영역 표지**: V_id가 `V-5/6/7/8/10`인 records는 `audit_isolated_area: star_keyword_threshold` 메타로 분류 가능 (현 schema 확장 시).

## §4. 4-Item Governance (per PRD §1.3.3 i·ii·iii·iv)

| # | Governance | 자식 구현 |
|---|---|---|
| (i) Separate audit log area | ✅ V-N namespace 분리 (records 1·2·3·4·5) |
| (ii) ALCOA+ Attributable 5-tuple | ✅ (asserter, time, V-N, value, source-NL) |
| (iii) Append-only history preservation (chflags uchg blocked per anchor ④) | ✅ application-level immutability via Q-1-β single-writer + chain-detection |
| (iv) Inspector demo mode time-travel reproduction | Phase 1+ (FR-12 deferred per Step 8 v3 area #10 H-1 guardrail) |

## §5. V10-Audit-α Active Verification

per parent recommendation #7 (V10-Audit-α macOS access log + audit isolated area):
- **Active mechanism**: child q1_dispatcher.py logs every Edit/Write to SOT files with timestamp + writer identity (orchestrator only per Q-1-β)
- **Auto-alert**: 1인 외 접근 발견 시 stderr block (exit 2) + sign-off requirement
- **Cross-reference**: V-10 user assertion (record 5) + NFR-9 가-6 build-block + CON-8 가-6 + §11-⑦ OOS

## §6. Hash Chain Self-Verification (orchestrator inline)

11 records verified at Step 12 v3 PyMuPDF install assertion append:
- genesis hash: `8096f1af1838f513…` (Step 5 bootstrap)
- record 9 last_hash (Step 5 closure): `4007d74601b0d005…`
- record 10 last_hash (Step 10 G8 PASS): `abb8cf8c63a9ddcc…`
- **record 11 last_hash (Step 12 v3 PyMuPDF consent): `63d82ada7362d73f…`** ← current

## §7. Verification Results (per workflow.md Step 15 V-1~V-4)

| Gate | Spec | Result |
|---|---|---|
| V-1 ALCOA+ 9-attribute matrix | 9 rows | ✅ PASS (§1) |
| V-2 record schema definition | required fields | ✅ PASS (§2) |
| V-3 T4-C separate area | ★ 4-keyword 별도 namespace | ✅ PASS (§3) |
| V-4 4-item §1.3.3 governance | (i)~(iv) | ✅ PASS (i)·(ii)·(iii) / (iv) Phase 1+ deferred |
| V10-Audit-α active | macOS access log + isolated area | ✅ PASS (§5) |

## §8. Status

✅ Step 15 **PASS**. ALCOA+ audit log fully spec'd + chain integrity 11 records verified + V10-Audit-α active.

[Generated]: orchestrator, session 1c7e0af22a99, 2026-05-07
[Next]: Step 16 — longitudinal hook trio (T2-C, background)
