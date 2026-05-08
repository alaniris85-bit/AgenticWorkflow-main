---
type: distilled
round: round-04
created: 2026-04-28
source-raw: raw/teammate-4-gemini-subscription-cli-specialist.md
distillation-method: "원문의 결론·표·Top-N만 추출, 새로운 종합 없음"
distilled-by: claude-opus-4-7
local-execution-conflict: false
cli-subscription-compliance: ok-primary
---

# T4 Summary — Gemini Subscription CLI Specialist

## TL;DR — 1개 PRIMARY · 6개 BLOCKED

| 경로 | LOCAL | anchor 준수 | 권고 |
|---|---|---|---|
| **`@google/gemini-cli` — "Sign in with Google" OAuth** | LOCAL-OK | ✅ ok-primary | **PRIMARY** |
| `gemini-cli` API Key 모드 (`GEMINI_API_KEY`) | LOCAL-BLOCKED | ❌ Gemini API billing | BLOCKED |
| `gemini-cli` Vertex AI 모드 (`GOOGLE_GENAI_USE_VERTEXAI=true`) | LOCAL-BLOCKED | ❌ 별도 Vertex billing | BLOCKED |
| `google-genai` Python SDK | LOCAL-BLOCKED | ❌ 직접 API billing | BLOCKED |
| Vertex AI service-account REST | LOCAL-BLOCKED | ❌ | BLOCKED |
| 제3자 OAuth 토큰 프록시 (OpenClaw 등) | LOCAL-BLOCKED | ❌ **Google ToS 명시 위반** ("violation … grounds for suspension or termination") | BLOCKED |
| 캐시된 OAuth 토큰 다른 binary 재사용 | LOCAL-BLOCKED | ❌ 같은 ToS 조항 | BLOCKED |

## Gemini CLI 핵심 메커니즘

**Install**: `npm install -g @google/gemini-cli` (Node 20+ floor). `npx`/`brew`/`MacPorts` 대안.

**Auth (1회)**: env vars 모두 unset 후 `gemini` 실행 → "Login with Google" 메뉴 선택 → 브라우저 OAuth → 캐시.

**토큰 저장** (mixed 증거 — 공식 미문서화):
- 현대: macOS Keychain (`OAuthCredentialStorage` 사용 시)
- 폴백/legacy: `~/.gemini/tokens.json` (initOauthClient가 우선 검사 — 비공식 코드 리딩)
- 설정 (비밀 아님): `~/.gemini/settings.json`, optional `~/.gemini/.env`

**경고**: 토큰 경로는 *구현 상세이며 변경 가능*. 파싱·복사 금지. `gemini` 바이너리에게 관리 위임.

**재인증**: `~/.gemini/tokens.json` 삭제 + Keychain "Gemini CLI"/"Google OAuth Gemini" 항목 제거 후 재실행. 공식 `gemini auth logout` 미존재.

**Workspace 사용자**: `GOOGLE_CLOUD_PROJECT="..."` export 필요. 개인 Google AI Pro/Ultra는 자동 감지 (별도 export 불요).

## 쿼터 매트릭스 (verified)

| Auth | Tier | Daily | Per-min |
|---|---|---|---|
| Google account | Code Assist for Individuals (free) | **1,000** | **60** |
| Google account | **Google AI Pro** 구독 | **1,500** | ≥60 |
| Google account | **Google AI Ultra** 구독 | **2,000** | (미공개) |
| Workspace | Code Assist Standard | 1,500 | — |
| Workspace | Code Assist Enterprise | 2,000 | — |

GitHub issue #13222: Pro daily quota 20-30분 무거운 사용 시 hits ceiling. 쿼터 소진 시 HTTP 429 RESOURCE_EXHAUSTED 반환.

## 헤드리스 호출 표준 (Claude Code Bash)

```bash
unset GEMINI_API_KEY GOOGLE_API_KEY GOOGLE_GENAI_USE_VERTEXAI

cat /path/to/21CFR-part211.pdf | gemini \
  --model gemini-2.5-pro \
  --output-format json \
  --sandbox \
  -p "..."
```

플래그 의미:
- `-p/--prompt`: 단발 쿼리 → 결과 → 종료
- `--output-format json`: 단일 JSON `{response, stats, error?}`
- `--output-format stream-json`: NDJSON events (init/message/tool_use/tool_result/error/result)
- `-m/--model gemini-2.5-pro|flash`: 모델 선택
- `--include-directories src,docs`: 디렉터리 컨텍스트
- `--yolo` / `--approval-mode auto_edit`: 도구 승인 정책
- `--sandbox`: macOS Seatbelt (Linux는 Docker/Podman). `SANDBOX_FLAGS` env.
- stdin pipe 지원

**Exit codes**: 0 success / 1 general/API failure / 42 input error / 53 turn-limit exceeded.

**Critical**: `unset GEMINI_API_KEY GOOGLE_API_KEY` 미수행 시 silent API-key 모드 전환 → billing leak.

## 도메인 가치 (vs Claude)

| 능력 | Gemini 우위 | Claude 우위 |
|---|---|---|
| 1M+ context | Tie (Claude Opus 4.7[1m]도 1M) | — |
| **Google Search grounding** | **명확 우위** (native `google_web_search` tool) | — |
| PDF multimodal | Slight edge (대형 100+ page PDF) | Tie |
| L2 적대적 리뷰 | 모델 다양성 우위 | reviewer.md sub-agent 존재 |
| 한↔영 번역 | 강함 | `@translator` sub-agent 존재 |
| 비용 (구독 모드) | **무료** (daily quota 한도 내) | 이미 유료 |

**3대 차별화** (도메인 채택 사유):
1. Google Search grounding (트렌드 답변)
2. 모델 다양성 L2 review
3. Claude 예산 빠듯 시 무료 quota 헤드룸

## Borderline ToS (PRD에 박제 필요)
"공식 `gemini` 바이너리를 Claude Code가 서브프로세스로 호출하는 것"은 *third-party software accessing OAuth token* 항에 **해당 안함** — Claude Code는 공식 클라이언트를 launch하고, 클라이언트가 자체 auth 수행. 그러나 양측 ToS 어느 쪽도 "다른 LLM에 의한 invocation"을 명시 허용 안함 → **잔여 해석 위험** 박제.

## Failure Modes

| 실패 | 증상 | 대응 |
|---|---|---|
| Daily quota 소진 | HTTP 429, exit 1 | `--model gemini-2.5-flash` 시도 → Claude 폴백 |
| OAuth 토큰 만료/revoke | 헤드리스 모드 exit 1 | 사용자에게 "interactive `gemini` 실행으로 재인증" 메시지 — 자동화 금지 |
| 네트워크 down | exit 1 | Claude 폴백 |
| `GEMINI_API_KEY` 우발 export | silent API-key 전환 | 래퍼 스크립트 `env -i HOME=$HOME PATH=$PATH gemini …` |
| Pro 모델 미부여 | silent Flash 폴백 | `gemini --model gemini-2.5-pro -p "ping" --output-format json` 후 `stats.model` 검증 |
| ToS suspension (제3자 wrapper 설치 이력) | 403 on auth | Google appeal 외 비복구 |
| `--sandbox` Docker 미설치 | Seatbelt 폴백 또는 에러 | `--sandbox`는 Mac Seatbelt 사용, Docker 강제 안함 |

## PRD 박제 항목 (raw §6 5개)

1. **§AUTH & Setup**: 1회 `npm install -g` + `gemini` Login with Google. 모든 호출 `unset GEMINI_API_KEY GOOGLE_API_KEY GOOGLE_GENAI_USE_VERTEXAI`. `/install`이 `gemini -p "ping" --output-format json` 검증.
2. **§Model Router**: 장-context (>500p PDF) primary Gemini Pro, fallback Claude. 트렌드/grounding primary Gemini (Claude 폴백 없음 — grounding 동등 안함). L2 review Gemini+Claude. 그 외 Claude.
3. **§Fallback Chain**: Gemini Pro → Gemini Flash (별도 quota pool) → Claude Opus 4.7[1m] → human escalation. 트리거: 429 / network / ToS.
4. **§Compliance / ToS**: 공식 `@google/gemini-cli` 바이너리만 호출. `~/.gemini/tokens.json` 추출 금지. OAuth 토큰 프록시 금지. 제3자 wrapper 금지.
5. **§Observability**: `stats.model`, `stats.tokens`, `stats.latency`를 SOT (`query_workflow.py`)에 기록 → quota burn-down 가시화.

**source-raw 역참조**: `raw/teammate-4-gemini-subscription-cli-specialist.md`
