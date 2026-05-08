---
type: distilled
round: round-04
created: 2026-04-28
source-raw: raw/teammate-3-openai-subscription-cli-specialist.md
distillation-method: "원문의 결론·표·Top-N만 추출, 새로운 종합 없음"
distilled-by: claude-opus-4-7
local-execution-conflict: false
cli-subscription-compliance: ok-primary
---

# T3 Summary — OpenAI Subscription CLI Specialist

## TL;DR — 1개 PRIMARY · 0개 SECONDARY · 6개 BLOCKED

| 경로 | LOCAL | 사용자 anchor 준수 | 권고 |
|---|---|---|---|
| **OpenAI Codex CLI** (`@openai/codex@0.125.0`, Apache-2.0) — Sign in with ChatGPT OAuth | LOCAL-OK | ✅ ok-primary | **PRIMARY** |
| Codex CLI as MCP server (`codex mcp-server`) | LOCAL-OK | ✅ | SECONDARY (stateful multi-turn) |
| `openai` SDK + API key | LOCAL-BLOCKED | ❌ anchor 위반 | BLOCKED |
| LangChain/LiteLLM/Instructor + API key | LOCAL-BLOCKED | ❌ | BLOCKED |
| Azure OpenAI | LOCAL-BLOCKED | ❌ 별도 billing | BLOCKED |
| `revChatGPT`/`acheong08`/cookie scraper | LOCAL-BLOCKED | ❌ ToS 위반 (계정 ban 위험) | BLOCKED |
| `CODEX_API_KEY` env path | LOCAL-BLOCKED | ❌ silent API billing 폴백 | BLOCKED env scrub |
| 다중 좌석 공유 / family sharing | LOCAL-BLOCKED | ❌ ToS 위반 | BLOCKED |

## Codex CLI 핵심 메커니즘 [verified-2026-04]

**Install**: `npm install -g @openai/codex@0.125.0` 또는 `brew install --cask codex` 또는 GitHub releases binary
**Auth (1회)**: `codex login` (브라우저 OAuth) 또는 `codex login --device-auth` (헤드리스 device-code). `codex login status` exit 0 검증.
**지원 plan**: Plus / Pro / Business / Edu / Enterprise (verbatim README)
**MFA**: 이메일/패스워드 ChatGPT는 강제. social-login은 inheritence.

**토큰 저장** (`~/.codex/config.toml`):
- `cli_auth_credentials_store = "file"` → `~/.codex/auth.json` (mode 0600 plaintext)
- `cli_auth_credentials_store = "keyring"` → **macOS Keychain (권장, "Codex Auth" service)**
- `auto` → Keychain 우선 + file 폴백

**토큰 갱신**: 자동 (~10–30일 dormant 후 재로그인 필요, 명시 TTL 미공개). 비-TTY 환경에서 OAuth 갱신 불가 → 헤드리스 자동 재인증 *불가능*.

**쿼터** (volatile, 2026-04 token-based pricing migration 진행):
- Plus: 5h당 15–80 메시지
- Pro 5x ($20): 80–400
- Pro 20x ($100, 2x 프로모 ~2026-05-31): 300–1600
- Business: 15–80
- Enterprise/Edu: credit-based

**도메인 권고**: vaccine/bio QA 멀티 에이전트 워크플로우 → **Pro 20x 최소** 필요.

## 헤드리스 호출 표준 패턴

```bash
codex exec \
  --model gpt-5.3-codex \
  --sandbox read-only \
  --skip-git-repo-check \
  --ephemeral \
  --json \
  --output-last-message /tmp/codex-final.txt \
  -c model_reasoning_effort=high \
  "..." \
  2>/dev/null
```

플래그 의미:
- `--json`: NDJSON events (`thread.started`/`turn.completed`/`turn.failed`/...) on stdout
- `--output-last-message PATH`: 최종 메시지를 파일로 (jq 회피)
- `--ephemeral`: 세션 상태 디스크 미저장 (privacy + artifact 누출 방지)
- `--sandbox read-only`: defense-in-depth
- `--skip-git-repo-check`: git repo 외부 실행 시 필수
- `--output-schema`: JSON-schema 강제 (citation 추출에 이상적)
- `2>/dev/null`: progress events 컨텍스트 오염 차단

**TUI 호출 금지**: bare `codex` 명령은 real terminal 요구 — Claude Code Bash 환경 비호환.

## Failure Modes & Fallbacks

| 실패 | 감지 | 폴백 |
|---|---|---|
| OAuth 토큰 만료 (>~30일 dormant) | exit≠0 + stderr "auth"/"login" | 사용자에게 [REAUTH NEEDED] surface, 워크플로우 정지 → 수동 `codex login` 후 재개 |
| 5h rate limit | `turn.failed` rate-limit | exponential backoff (15min→60min→4h) **OR** Claude-only 폴백 |
| 주간 쿼터 소진 | 5h 이후도 지속 rate-limit | hard fall back to Claude-only |
| 네트워크 다운 | JSONL 연결 에러 | 30s 후 1회 재시도 → Claude-only |
| 모델 deprecated | "model not found" | `developers.openai.com/codex/models` live list 조회, `config.toml` profile pin |
| schema 비준수 응답 | `turn.failed` schema-violation | `model_reasoning_effort=high` 1회 재시도 → free-form 후 Claude reparse |
| `codex exec` hang | JSONL 이벤트 >120s 부재 | Bash timeout 180000ms → SIGTERM → 폴백 |

## PRD 박제 항목 (raw §6 11개)

§AUTH:
- PRD-AUTH-1: 설치 시 `codex login` 실행 (브라우저 + Plus/Pro/Business/Edu/Enterprise 좌석)
- PRD-AUTH-2: `cli_auth_credentials_store = "keyring"` 강제
- PRD-AUTH-3: `setup_init.py`가 `codex login status` exit 0 검증
- PRD-AUTH-4: `OPENAI_API_KEY`/`CODEX_API_KEY` 런타임 env에서 unset/block (Hook 강제)

§RUN:
- PRD-RUN-1: `import openai` / `httpx → api.openai.com` / LangChain-OpenAI **전체 코드베이스 금지**
- PRD-RUN-2: 표준 호출 플래그 (위 §Headless)
- PRD-RUN-3: `gpt-5.3-codex` + `model_reasoning_effort=high` (regulatory-citation tasks)
- PRD-RUN-4: Bash timeout 180s

§SEC:
- PRD-SEC-1: `~/.codex/auth.json` + Keychain "Codex Auth" → `output_secret_filter.py` redaction (token shape: `eyJ…`-style JWT)
- PRD-SEC-2: `~/.codex/auth.json` → `security_sensitive_file_guard.py` 경고
- PRD-SEC-3: `block_destructive_commands.py`에 `cat ~/.codex/auth.json`, `codex logout` (사용자 명시 없는), `export OPENAI_API_KEY=`/`export CODEX_API_KEY=` 차단
- PRD-SEC-4: 단일 좌석 — 동시 호출 rate-limit 초과 금지, `auth.json` 공유 금지

§OBS:
- PRD-OBS-1: `query_workflow.py`가 Codex 호출 추적 (count/model/reasoning_effort/retry/rate-limit/Claude 폴백)
- PRD-OBS-2: L2 Calibration gate가 Codex 2차 의견 동의율을 pACS 신뢰도에 반영

**source-raw 역참조**: `raw/teammate-3-openai-subscription-cli-specialist.md`
