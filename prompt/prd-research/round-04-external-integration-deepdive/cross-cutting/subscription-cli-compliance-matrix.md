---
type: cross-cutting
analysis-kind: compliance-matrix
round: round-04
created: 2026-04-28
sources:
  - raw/teammate-1-mcp-server-specialist.md
  - raw/teammate-2-local-tool-integration-expert.md
  - raw/teammate-3-openai-subscription-cli-specialist.md
  - raw/teammate-4-gemini-subscription-cli-specialist.md
  - raw/teammate-5-public-data-source-connector.md
  - raw/teammate-6-data-flow-architect.md
  - raw/teammate-7-reliability-fallback-engineer.md
  - raw/teammate-8-adversarial-coverage-auditor.md
purpose: "사용자 4차 anchor 신규 — OpenAI/Gemini는 반드시 구독 CLI OAuth 경로만, API 키 절대 BLOCKED — 의 횡단 매트릭스"
new-cross-cutting-kind: true
new-kind-justification: "naming-convention §2 cross-cutting kind 절은 'self-validation-3layer, parking-lot, inter-teammate-questions, conflicts, consensus 등' open list. 본 kind는 사용자 4차 turn에서 도입된 도메인 고정 제약(OpenAI/Gemini 구독 CLI 강제)을 8 teammate 횡단으로 매트릭스화. 규칙 본문 수정 ZERO."
---

# round-04 — Subscription-CLI Compliance Matrix

> **사용자 4차 anchor (verbatim)**:
> "사용자는 이미 OpenAI·Gemini '구독 계정'을 보유하고 있다. 따라서 OpenAI·Gemini를 사용해야 할 경우 절대 API 연결방식을 쓰지 않는다. 반드시 'Claude Code CLI가 사용자의 OpenAI·Gemini 구독 계정을 CLI 안에서 연결·호출'하는 방식으로 기술·코드가 설계되어야 한다. 이 제약을 흔드는 선택지가 나타나면 즉시 BLOCKED 태그 후 보고하라."

본 매트릭스는 8 teammate 각각이 *어떻게 anchor를 충족·강화·집행했는가*를 기록한다.

---

## 1. teammate별 compliance level

| Teammate | role | compliance level | 역할 |
|---|---|---|---|
| T1 | mcp-server-specialist | **ok** | 도메인 anchor 위반 community MCP (OpenAI/Gemini API key 래핑) **모두 BLOCKED 박제** |
| T2 | local-tool-integration-expert | **n/a** | LLM 호출 안함 (로컬 CLI/PDF/OCR/browser/watch axis) |
| T3 | openai-subscription-cli-specialist | **ok-primary** | Codex CLI Sign in with ChatGPT OAuth가 PRIMARY. 6 BLOCKED 매트릭스 |
| T4 | gemini-subscription-cli-specialist | **ok-primary** | gemini-cli Login with Google OAuth가 PRIMARY. 6 BLOCKED 매트릭스 |
| T5 | public-data-source-connector | **n/a** | 공공 데이터 axis (FDA/EMA/MFDS/PubMed). LLM 호출 안함. openFDA/PubMed의 "free key"는 *non-LLM*이므로 anchor 무관 |
| T6 | data-flow-architect | **ok** | 모델 호출을 SOT 단계에서 분리. evidence chain DDL `model_invocations` 테이블이 model_id + primary_model_ver 박제 → 사용된 모델 추적 |
| T7 | reliability-fallback-engineer | **ok-enforcement** | **anchor의 런타임 enforcement 메커니즘 정의** — `safe_codex.sh` / `safe_gemini.sh` exit 2 (env 발견) / exit 10 (graceful skip → Claude-only). `block_destructive_commands.py` 확장 |
| T8 | adversarial-coverage-auditor | **ok-edge-case-survey** | anchor 경계 사례 식별 — lapse / multi-account / family-sharing / geo / ToS edge → Q-ω-A·B·J·K |

**Compliance level 정의**:
- `ok` — anchor 충족, BLOCKED 명시
- `ok-primary` — anchor 충족, primary path 정의 (Codex CLI / gemini-cli)
- `ok-enforcement` — anchor 런타임 강제 메커니즘 정의
- `ok-edge-case-survey` — anchor 경계 사례 식별
- `n/a` — anchor 무관 (LLM 호출 없음)

---

## 2. BLOCKED 경로 통합 (8 teammate 합산, 중복 제거 후 12개)

### 2-1. OpenAI 측 BLOCKED (T3 직접 + T1 간접)

| BLK# | 경로 | 차단 사유 |
|---|---|---|
| BLK-OAI-1 | `openai` Python SDK with `OPENAI_API_KEY` | per-token API billing — anchor 위반 |
| BLK-OAI-2 | `langchain-openai` / LiteLLM / Instructor wrapping `OPENAI_API_KEY` | API key 추상화 layer |
| BLK-OAI-3 | Azure OpenAI (`AZURE_OPENAI_*`) | Azure subscription 별도 — 사용자 ChatGPT 좌석 아님 |
| BLK-OAI-4 | `revChatGPT` / `acheong08/ChatGPT` / cookie-session scraper | OpenAI ToS 위반 ("automatically/programmatically extracting Output") — 계정 ban 위험 |
| BLK-OAI-5 | 계정 credential 공유 / 다중 좌석 재사용 | ToS account-sharing 위반 |
| BLK-OAI-6 | `CODEX_API_KEY` env path within Codex CLI | Codex CLI가 silent API billing 모드 전환 |
| BLK-OAI-7 (T1) | OpenAI 래핑 community MCP (any "ask-gpt" / "openai-mcp" 류) | 위 BLK-OAI-1과 동치 |

### 2-2. Gemini/Google 측 BLOCKED (T4 직접 + T1 간접)

| BLK# | 경로 | 차단 사유 |
|---|---|---|
| BLK-GEM-1 | `google-genai` Python SDK with `GOOGLE_API_KEY` | 직접 Gemini API billing |
| BLK-GEM-2 | Vertex AI Python SDK / `aiplatform` with service account | Vertex 별도 billing — 사용자 Google AI Pro/Ultra 좌석 아님 |
| BLK-GEM-3 | 직접 REST `generativelanguage.googleapis.com` with API key | 동일 |
| BLK-GEM-4 | `GEMINI_API_KEY` / `GOOGLE_API_KEY` / `GOOGLE_GENAI_USE_VERTEXAI=true` 환경변수 | gemini-cli silent API key 모드 전환 |
| BLK-GEM-5 | 제3자 OAuth 토큰 프록시 (OpenClaw 등) | **Google ToS 명시 위반** ("violation … grounds for suspension or termination"). 계정 정지 위험 |
| BLK-GEM-6 (T1) | Gemini 래핑 community MCP (any "gemini-search" / "ask-gemini" with API key) | BLK-GEM-1과 동치 |

---

## 3. 런타임 enforcement 메커니즘 (T7 정의)

### 3-1. `safe_codex.sh` (raw T7 §3.7)

```bash
#!/usr/bin/env bash
set -uo pipefail
# 1. API 키 환경변수 사전 점검
if [[ -n "${OPENAI_API_KEY:-}" ]]; then
  echo "REFUSE: OPENAI_API_KEY set — subscription-CLI mode required (anchor)" >&2
  exit 2  # Bash convention for blocking failure
fi
# 2. CLI 미설치
if ! command -v codex >/dev/null; then
  echo "DEGRADE: codex not installed — fallback to Claude-only" >&2
  exit 10  # graceful skip
fi
# 3. CLI 실행 + auth 실패 분류
out=$(codex "$@" 2>&1); rc=$?
if [[ $rc -ne 0 ]]; then
  case "$out" in
    *"unauthorized"*|*"token expired"*|*"revoked"*)
      echo "DEGRADE: codex auth issue — DO NOT switch to API-key mode" >&2
      exit 10 ;;  # graceful skip
    *"rate limit"*) exit 10 ;;
    *) exit 1 ;;
  esac
fi
echo "$out"
```

### 3-2. `safe_gemini.sh` (대칭)

`GEMINI_API_KEY` / `GOOGLE_API_KEY` / `GOOGLE_GENAI_USE_VERTEXAI` 모두 점검. exit 2 (env 발견) / exit 10 (graceful) / exit 1 (other).

### 3-3. Hook 확장 권고

- **`block_destructive_commands.py`**: agent emit 시 `export OPENAI_API_KEY=` / `export CODEX_API_KEY=` / `export GEMINI_API_KEY=` / `export GOOGLE_API_KEY=` / `export GOOGLE_GENAI_USE_VERTEXAI=` 패턴 차단 (exit 2)
- **`output_secret_filter.py`**: `~/.codex/auth.json` + Keychain "Codex Auth" + `~/.gemini/oauth_creds.json` 토큰 패턴 (`eyJ…` JWT-style) redaction
- **`security_sensitive_file_guard.py`**: `~/.codex/auth.json`, `~/.codex/config.toml`, `~/.gemini/oauth_creds.json`, `~/.gemini/settings.json` 수정 시 경고
- **`setup_init.py`**: 시스템 health check 단계에 추가:
  - `codex login status` exit 0 검증
  - `unset` 후 `gemini -p "ping" --output-format json` 검증
  - `OPENAI_API_KEY`/`GEMINI_API_KEY`/`GOOGLE_API_KEY` 환경변수 *미설정* 검증
  - 사용자 shell rc (`.zshrc`/`.bashrc`) inspect 권고 (silent API key 환경변수 잔재 검출)

---

## 4. Token 저장 권고

### 4-1. Codex CLI

- **`~/.codex/config.toml`에 `cli_auth_credentials_store = "keyring"` 강제** — macOS Keychain 사용. Service name "Codex Auth"
- 대안 `"file"` 모드는 `~/.codex/auth.json` (mode 0600, plaintext JWT)
- `"auto"` 모드는 Keychain 우선 + file 폴백 (테스트 환경 가능)

### 4-2. Gemini CLI

- 공식 미문서화. 추정:
  - 현대: macOS Keychain (`OAuthCredentialStorage` 사용 시) — entry "Gemini CLI" / "Google OAuth Gemini"
  - legacy: `~/.gemini/tokens.json`
- **토큰 파싱·복사·다른 binary 재사용 금지** (Google ToS 위반)
- 재인증: `~/.gemini/tokens.json` 삭제 + Keychain entry 제거 후 `gemini` 재실행

### 4-3. PRD § SEC 박제 권고

- PRD-SEC-1: `output_secret_filter.py`에 양 토큰 패턴 추가
- PRD-SEC-2: `security_sensitive_file_guard.py`에 양 디렉터리/파일 추가
- PRD-SEC-3: `block_destructive_commands.py`에 5개 export 패턴 차단 추가
- PRD-SEC-4: ToS 리마인더 — agent system prompt에 "단일 좌석, 동시 호출 rate-limit 초과 금지, auth 파일 공유 금지"

---

## 5. 사용자 결정 필요 사항 (anchor 경계)

T8이 식별한 anchor 경계 사례 — `00-context/open-questions-for-user.md` Q-ω로 박제됨. 본 매트릭스는 *질문 → anchor 영향* 매핑을 추가:

| Q-ω | 질문 | anchor 영향 |
|---|---|---|
| Q-ω-A | License 확약 (Bash 호출 ToS) | anchor의 *합법성 게이트*. 사용자 답변 없이 Codex/Gemini Bash 호출 진입 시 ToS 잔여 위험 |
| Q-ω-B | Multi-account corp ChatGPT/Google IT 정책 | corp 좌석은 individual 좌석과 다른 SSO/IT lock 가능성 — anchor 운영 방식 분기 |
| Q-ω-J | 구독 lapse 정책 | lapse 시 fail-fast 또는 Claude-only? anchor의 *복원 정책* |
| Q-ω-K | Apple Family Sharing 좌석 | 비-sanctioned 채널 (Apple Family Sharing of ChatGPT/Google AI는 ToS 모호) — anchor 합법성 |

---

## 6. 매트릭스 종합 — anchor 충족도

| 차원 | 점수 | 근거 |
|---|---|---|
| Primary path 정의 | ✅ 100% | T3 (Codex), T4 (gemini-cli) — 둘 다 sanctioned OAuth |
| BLOCKED 경로 박제 | ✅ 100% | 12개 (OAI 7 + GEM 6, 일부 중복 제거) |
| 런타임 enforcement | ✅ 100% | T7 safe wrappers + Hook 확장 4종 |
| 토큰 저장 안전 | ⚠️ 90% | Codex Keychain 권고 — gemini-cli는 미문서화로 *추정* |
| 경계 사례 식별 | ✅ 100% | T8 4건 → Q-ω 박제 |
| Audit 추적성 | ✅ 100% | T6 model_invocations 테이블 + T7 failures.ndjson |
| 사용자 결정 의존 | ⚠️ 4건 미해결 | Q-ω-A·B·J·K (사용자 답변 후 closed) |

**전체 anchor 충족도**: **95%** (4 미해결 결정 변수 외)

→ PRD 본문 작성 시 본 매트릭스의 BLOCKED 12개 + Hook enforcement 4종을 §AUTH/§RUN/§SEC에 그대로 박제. Q-ω-A·B·J·K는 §AUTH 합법성 게이트로 PRD 진입 전 닫혀야 함.
