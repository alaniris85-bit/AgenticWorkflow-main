---
type: distilled
round: round-04
created: 2026-04-28
source-raw: raw/teammate-7-reliability-fallback-engineer.md
distillation-method: "원문의 결론·표·Top-N만 추출, 새로운 종합 없음"
distilled-by: claude-opus-4-7
local-execution-conflict: false
cli-subscription-compliance: ok-enforcement
---

# T7 Summary — Reliability & Fallback Engineer

## 핵심 원칙 (단일 문장)
**Vaccine/bio QA에서 잘못된 답변은 답변 없음보다 나쁘다.** 인용·CFR section 번호·guidance ID·numeric spec에 닿는 모든 출력은 fail-fast 기본. Latency·UX·always-on은 *correctness*에 종속.

## 심각도 분류

- **HIGH**: 인용/규제 텍스트/수치 spec/배치 ref 손상 가능 → **fail-fast 강제**
- **MED**: UX 저하 / 트렌드 데이터 stale-but-directionally-correct → **graceful with banner**
- **LOW**: 포맷·링크·알림 시점 → **항상 graceful**

## Subscription-CLI 룰을 *런타임 강제* (Hard Constraint 3 메커니즘)

`safe_codex.sh` / `safe_gemini.sh` 래퍼:
- `OPENAI_API_KEY`/`GEMINI_API_KEY`/`GOOGLE_API_KEY` 환경변수 감지 → exit 2 거부
- CLI 미설치 → exit 10 (graceful skip → Claude-only)
- CLI auth 실패 (unauthorized/expired/revoked) → **exit 10 (DO NOT switch to API-key mode)**
- CLI rate-limit → exit 10
- Orchestrator는 exit 10 = "단계 skip + degradation banner + Claude-only 계속"으로 해석
- `block_destructive_commands.py` 확장: agent emit 시 `export OPENAI_API_KEY=`/`export CODEX_API_KEY=`/`export GEMINI_API_KEY=`/`export GOOGLE_API_KEY=` 패턴 차단

## 통합별 전략 매트릭스 (raw §2)

| 통합 | 전략 | 심각도 | 예상 MTBF |
|---|---|---|---|
| pdftotext / pymupdf | **fail-fast** | HIGH | weeks |
| bbox / image crop | **fail-fast** | HIGH | days |
| sha256 source 검증 | **fail-fast** | HIGH | rare |
| OCR (신뢰도 < 80) | **fail-fast** | HIGH | per-doc |
| eCFR live | **graceful with freshness fail-fast** | HIGH | months |
| FDA/EMA/ICH live | **graceful + `[stale: <date>]` banner** | MED→HIGH | weeks |
| Wayback | **graceful (last-resort)** | MED | weeks |
| Codex CLI | **graceful → Claude-only** | MED | days–weeks |
| Gemini CLI | **graceful → Claude-only** | MED | days–weeks |
| PubMed/CT.gov | **graceful** | MED | months |
| Telegram/Gmail | **graceful (queue+retry)** | LOW | weeks |
| Local embedding | **fail-fast** | HIGH | months |
| FAISS index | **fail-fast + auto-rebuild offer** | HIGH | months |
| Disk space | **fail-fast pre-flight** | HIGH | per-disk |
| SOT file lock | **fail-fast with operator prompt** | MED | per-crash |

**원칙**: 인용 경로 = fail-fast / 보강 경로 = graceful + banner. 제3 카테고리 없음.

## 패턴 라이브러리 (raw §3)

1. **Pre-flight health probe** — HIGH 실패 1+ 시 exit 2 (워크플로우 차단). MED 실패는 banner.
2. **Decorrelated jitter retry** (Marc Brooker AWS 2015): `sleep_n = min(cap, U(base, prev*3))`. attempts=5, base=1s, cap=60s.
3. **Hystrix-style circuit breaker**: CLOSED→OPEN(after 5 fails in 60s)→HALF_OPEN(after 120s cooldown)→CLOSED. 파일 기반 state with flock.
4. **Per-step + per-integration timeout budget** (Google SRE ch.22 deadline). ecfr_live=8s, codex=120s, gemini=180s.
5. **Idempotency keys** (Stripe 2017): `sha256({integration, params})[:32]` → 캐시 폴더 `~/.cache/agentic/idem/`.
6. **Bulkhead semaphore** (Nygard *Release It!*): codex_cli=1, gemini_cli=1, ecfr_live=2, pubmed=3, pdf_extract=4.
7. **safe_codex.sh / safe_gemini.sh** — anchor 강제 래퍼.

## Top-10 작업별 폴백 체인 (raw §4)

| Op | 등급 | 마지막 단계 |
|---|---|---|
| 21 CFR 211.84 텍스트 | HIGH | **ABORT** (로컬→live→Wayback→manual PDF→거부) |
| ICH Q7 §5.40 wording | HIGH | **ABORT** |
| FDA WL "data integrity" | MED | "trend data unavailable" banner |
| 인용 paragraph bbox+image | HIGH | **ABORT** (pymupdf→pdfplumber→pdftotext→Tesseract OCR≥80→거부) |
| CFR section 존재 검증 | HIGH | "section not verified within 30-day window" |
| Gemini 장-context 2차 의견 | MED | **ABORT to Claude-only** (API 키 폴백 절대 금지) |
| Codex 적대적 비평 | MED | reviewer subagent → 단계 skip with banner |
| 트렌드 검색 mRNA platforms | MED | "training data only — flag for human review" |
| 내부 SOP 임베딩 retrieval | HIGH | **ABORT** (FAISS 손상 시 rebuild 제안 후 거부) |
| Telegram/Gmail 알림 | LOW | osascript notification → notifications.ndjson append |

## 재해 복구 플레이북 (raw §5)

- **DR-1 macOS 재부팅**: `_checkpoint.py` (atomic write JSON), SessionStart에 `[CHECKPOINT FOUND]` surface, HIGH 단계 sha256 verified는 재실행 금지
- **DR-2 APFS corruption / disk full**: pre-flight ≥5GB, mid-flight 60s 점검, ENOSPC fail-fast
- **DR-3 macOS sleep**: `caffeinate -i -s -t 7200`, scheduled은 launchd (cron 금지)
- **DR-4 네트워크 변경 (Wi-Fi/VPN)**: `route -n get default` 비교 → 모든 live-fetch breaker 30s preempt open + DNS re-resolve
- **DR-5 Claude Code crash**: 기존 `save_context.py`/`restore_context.py` 활용 + `checkpoint.json` 재개
- **DR-6 stale SOT lock**: PID alive 검증 + 사용자 prompt (silent steal 금지)

## Audit 요구사항 (raw §6)

**Format**: NDJSON `~/.local/state/agentic/failures.ndjson`. Daily rotation, 365-day retention.

**필드 (15개)**: ts(UTC ISO-8601), workflow_id, step, integration, severity, failure_mode, detection_signal, attempt, breaker_state_before/_after, fallback_taken, staleness_days, user_visible, outcome (answered_with_banner | refused | recovered), request_idem_key, source_sha256, operator_action.

**Tripwire (구조상 불가)**: `severity=HIGH AND outcome=answered_with_banner` — 발견 시 reliability bug.

**Hook 통합**:
- PostToolUse: `failure_audit.py` (Bash/WebFetch/Edit/Write 종료+stderr → NDJSON)
- Stop: `generate_context_summary.py` 확장 (Failure Summary 섹션 + tripwire flag)

## Parking Lot (raw §7 10개)

SLO 정의 (30일 MTBF 후), chaos 엔지니어링 harness, differential citation 검증 (pymupdf vs pdfplumber pixel-hash), 3-way model agreement (Claude+Codex+Gemini), Wayback freshness window per-source, multi-session lockfile daemon, FileVault-only `failures.ndjson` + per-line redaction, 알림 dedup, embedding model upgrade detection, subscription-CLI auth-renewal automation (UserPromptSubmit hook surface — API 키 폴백 제안 금지).

## 사용자 anchor 충돌 박제
- ✅ 본 teammate가 anchor의 **런타임 enforcement 메커니즘** 정의 (safe_codex.sh / safe_gemini.sh / block_destructive_commands.py 확장)
- ✅ Codex/Gemini auth 실패 시 *어떤 경로로도* API 키 모드 폴백 차단

**source-raw 역참조**: `raw/teammate-7-reliability-fallback-engineer.md`
