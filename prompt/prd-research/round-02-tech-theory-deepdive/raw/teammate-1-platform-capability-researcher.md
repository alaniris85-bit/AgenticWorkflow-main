---
type: raw
round: round-02
teammate-id: 1
teammate-role: platform-capability-researcher
agent-id: aec0bef00c458f80a
created: 2026-04-27
axis-name: tech-theory
assumption-axis: "Branch 1.1 Maximum Utilization vs Branch 1.2 Limitation-Aware (라운드 공통 — 로컬 실행 가정 하 5축 sub-Branch)"
original-prompt-ref: ../00-context/teammate-config.md#teammate-1--platform-capability-researcher
sources-count: 38
local-execution-conflict: true
local-execution-note: "WebFetch/WebSearch는 ❌LOCAL-BLOCKED (Anthropic 서버 도구). Claude Code 내장 추론 자체가 클라우드 의존 — anchor ② Q-λ 결정 대기."
local-execution-tag-counts:
  ok: 6
  partial: 4
  blocked: 2
preservation-rule: 변경 금지. teammate 원문 그대로.
usage:
  total-tokens: 107856
  tool-uses: 38
  duration-ms: 488457
---

# Platform Capability Researcher 보고서 — Branch 1.1 + Branch 1.2 통합

작성자: Platform Capability Researcher Teammate
대상: 한국 QA 직무 종사자 개인 참모 시스템 (macOS Darwin 25.2.0, 1인, Claude Code Max)
조사 범위: Claude Code 플랫폼 기능 + 구조적 한계 (도메인 지식·외부 연동은 파킹)

---

## SECTION A — Branch 1.1: Maximum Utilization (플랫폼 최대 활용)

### A-1. Hooks 시스템 — 27종 라이프사이클 이벤트

**작동 원리**
Claude Code Hooks는 27개 라이프사이클 이벤트(공식 문서 기준 — 2026 현재 SessionStart, InstructionsLoaded, UserPromptSubmit, UserPromptExpansion, PreToolUse, PermissionRequest, PermissionDenied, PostToolUse, PostToolUseFailure, PostToolBatch, Notification, SubagentStart, SubagentStop, TaskCreated, TaskCompleted, Stop, StopFailure, TeammateIdle, ConfigChange, CwdChanged, FileChanged, WorktreeCreate, WorktreeRemove, PreCompact, PostCompact, Elicitation, ElicitationResult, SessionEnd 포함)에 임의의 셸 명령·HTTP 호출·MCP 도구·프롬프트·에이전트를 끼워 넣는다. 각 이벤트는 JSON을 stdin으로 받고, exit 0(허용+JSON 파싱)/exit 2(차단)/기타(비차단 에러)로 응답하며, 부가적으로 stdout JSON으로 `decision`, `additionalContext`, `systemMessage`, `hookSpecificOutput`을 반환할 수 있다.

**전제 조건**
- `.claude/settings.json` 또는 `~/.claude/settings.json`에 hooks 정의
- `$CLAUDE_PROJECT_DIR` 환경변수로 절대경로 참조
- 비대화 셸이므로 키보드 입력·다이얼로그 표시 불가
- Python·Bash 등 호스트 OS에서 실행 가능한 인터프리터 필수

**트레이드오프**
- 얻는 것: 결정론적 자동화·차단 게이트·증분 SOT 갱신·시크릿 필터 등 외부 의존 없는 안전망. 사용자 이미 `output_secret_filter.py`(131 테스트), `block_destructive_commands.py`(43 테스트)로 검증 완료.
- 잃는 것: 인터랙션 불가, 비결정성(타임아웃 시 작업이 그대로 진행됨 — exit 2가 아니면 fail-open)

**한계**
- **Bash 명령 자체 타임아웃: 2분 하드 디폴트**(GitHub Issue #3505, #5615). hook 자체는 600초이지만, hook 안에서 호출하는 Bash 명령이 2분 후 SIGTERM. 600s 초과 시 Claude Code 프로세스 자체가 죽는 사례 보고(Issue #45717).
- **샌드박싱 없음**: Hook은 사용자 권한 그대로 실행. 컨테이너·격리 미보장. 신뢰된 소스에서만 사용해야 함(공식 경고).
- **fail-open 실패 모드**: hook 타임아웃 → 작업이 그대로 진행. 검증 hook이 늦으면 차단 못 함.
- **FileChanged 매처는 정규식 미지원** — 리터럴 파일명만.

**반증 사례**
- Issue #45717: Bash hook이 600s 초과 시 Claude Code 프로세스 전체에 SIGTERM 전파 → 자동화 환경에서 crash-loop.
- Issue #5615: 사용자 BASH_DEFAULT_TIMEOUT_MS 환경변수 설정에도 불구 2분 강제 종료.
- Issue #4049: Windows에서 Bash tool 호출 전 ~210s pre-execution delay.

**🏷️ 로컬 실행 태그**: ✅로컬OK — Hook은 사용자 머신에서 직접 실행. 클라우드 의존 없음. 단 Claude Code 본체는 Anthropic API 호출이 필수이므로 hook 외 실제 LLM 추론은 ⚠️부분로컬.

**근거**
1. 공식: https://code.claude.com/docs/en/hooks (27개 이벤트 + 5개 hook type + exit code 시맨틱)
2. Issue #3505: https://github.com/anthropics/claude-code/issues/3505 (2분 타임아웃 버그)
3. Issue #45717: https://github.com/anthropics/claude-code/issues/45717 (SIGTERM 프로세스 전체 종료)
4. Sandboxing 공식: https://code.claude.com/docs/en/sandboxing (macOS seatbelt, Linux bubblewrap)

---

### A-2. Subagents — 격리 컨텍스트 위임

**작동 원리**
서브에이전트는 별도 컨텍스트 윈도우 + 별도 시스템 프롬프트 + 도구·권한 화이트리스트로 정의되며 `.claude/agents/*.md` 또는 `~/.claude/agents/*.md`에 YAML frontmatter로 등록. 부모는 Task 도구의 prompt 문자열을 통해서만 정보 전달, 결과는 텍스트 요약만 부모로 반환됨. 최대 10개 동시 실행, 추가 작업은 큐잉.

**전제 조건**
- 명확한 description(부모가 위임 트리거를 인식하기 위해 필수)
- 위임에 필요한 모든 정보를 prompt 문자열에 포함(파일 경로, 결정 사항)
- agent 파일에 도구·모델 명시(haiku로 라우팅하여 비용 절감 가능)

**트레이드오프**
- 얻는 것: 부모 컨텍스트 보호, 병렬 처리(QA 참모 시스템에서 "MFDS·FDA·EMA 동시 검색" 같은 분기 매우 적합), 도구 권한 최소화로 보안 향상
- 잃는 것: 부모-자식 간 풍부한 양방향 통신 불가, 자식 간 직접 통신 불가(agent teams는 별도 기능), 자식 결과가 텍스트 요약이라 원문 전체 손실 위험

**한계**
- **컨텍스트 격리는 양날의 칼**: 자식이 본 PDF·URL을 부모는 못 봄. 인용 객체(URL+페이지+이미지)를 SOT 파일로 명시적으로 기록하지 않으면 손실.
- **병렬 10개 한계**(공식 문서). 한국 규제+해외 규제+학회+뉴스 4축 ×3개 국가 = 12 분기는 큐잉 발생.
- **부모는 자식이 무엇을 검색했는지 직접 못 봄** — 자식이 거짓말해도 검증 불가(외부 SOT 또는 hook 로깅 없으면).

**반증 사례**
- Subagent가 fabrication된 결과 반환 후 부모가 그대로 신뢰 → AGENTS.md의 "리뷰어 서브에이전트" 패턴이 등장한 이유. 즉 자식 검증이 필수.

**🏷️ 로컬 실행 태그**: ⚠️부분로컬 — 서브에이전트 자체는 Claude API 호출(클라우드). 도구 실행(Bash/Edit)은 로컬.

**근거**
1. 공식: https://code.claude.com/docs/en/sub-agents
2. SDK 공식: https://platform.claude.com/docs/en/agent-sdk/subagents
3. 사례 분석: https://medium.com/@codecentrevibe/claude-code-multi-agent-parallel-coding-83271c4675fa (병렬 10개 한계 검증)

---

### A-3. Skills — 진보적 공개(Progressive Disclosure)

**작동 원리**
3계층 메모리 모델: (Level 1) YAML frontmatter `name` + `description`만 항상 시스템 프롬프트에 로드 → (Level 2) 작업이 매칭되면 SKILL.md 본문 로드 → (Level 3) `references/`, `scripts/`, `assets/` 하위 파일은 Claude가 명시적으로 Read할 때만 로드. CLAUDE.md 비대화로 인한 토큰 낭비를 회피.

**전제 조건**
- `.claude/skills/<name>/SKILL.md` 또는 `~/.claude/skills/<name>/SKILL.md` 경로(중첩 1단계만 허용)
- description은 트리거 가능한 키워드 포함 필수
- Skill 디렉토리 안 scripts는 Bash 도구로 실행되므로 권한 적절히

**트레이드오프**
- 얻는 것: 도메인 지식·체크리스트·템플릿을 호출 시점에만 로드 → 토큰 절약. 사용자 프로젝트의 `workflow-generator`, `doctoral-writing`이 이 패턴 활용.
- 잃는 것: Claude가 description을 잘못 매칭하면 호출 안 됨(false negative), 진짜 절박할 때 호출 안 될 위험.

**한계**
- **트리거 신뢰성**: 사용자가 "QA 보고서 만들어줘"라 했을 때 정확한 skill이 호출될 보장 없음. 키워드가 description과 어긋나면 누락.
- **중첩 디렉토리 제한**: `~/.claude/skills/foo/bar/SKILL.md`는 인식 안 됨(가장 흔한 설치 오류).
- **버전 관리**: Skill 자체에 버전 필드가 표준화되지 않아 변경 추적이 약함.

**반증 사례**
- Skill description이 모호할 때 Claude가 무시하고 일반 응답 → 인용 강제 skill을 만들어도 실제 호출 안 되는 케이스 다수 보고.

**🏷️ 로컬 실행 태그**: ✅로컬OK — Skill 정의·자산은 로컬 파일. LLM 추론만 클라우드.

**근거**
1. 공식: https://code.claude.com/docs/en/skills
2. https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
3. https://leehanchung.github.io/blogs/2025/10/26/claude-skills-deep-dive/ (구조 분석)

---

### A-4. MCP (Model Context Protocol) — 외부 도구 연동

**작동 원리**
MCP는 stdio·HTTP·SSE 프로토콜을 통해 외부 프로세스(MCP server)를 Claude의 도구로 노출. `claude mcp add <name> <command>` 또는 `~/.claude.json` 직접 편집으로 등록. 로컬 스코프(프로젝트별), 사용자 스코프(전역) 지원. 2026년 1월 도입된 MCP Tool Search로 컨텍스트 소비 최대 85% 절감.

**QA 참모 시스템에 직접 활용 가능한 MCP 서버 (검증된 것만)**
1. **Playwright MCP** (`claude mcp add playwright npx @playwright/mcp@latest`): 헤드풀/헤드리스 브라우저, 스크린샷, PDF export, 네트워크 인터셉트. **MFDS 페이지를 PNG로 캡처하여 인용 이미지로 사용 가능**.
2. **Fetch MCP** (modelcontextprotocol/fetch): URL → Markdown 변환. WebFetch와 달리 동적 JS 렌더링 가능.
3. **Custom MCP server (Python/TypeScript)**: 사용자가 직접 작성하여 MFDS RSS 구독, HWP 파서, PDF 페이지 캡처를 도구로 노출 가능.

**전제 조건**
- Node.js 18+ 또는 Python 3.10+(서버 종류에 따라)
- `claude mcp add` 명령 또는 JSON 직접 편집
- MCP 서버 자체 의존성 설치(예: Playwright는 브라우저 바이너리)

**트레이드오프**
- 얻는 것: Claude Code 자체 도구로 부족한 부분(브라우저 자동화, OCR, HWP 파싱, 원격 DB)을 명시적·재사용 가능 도구로 추가. **PDF 페이지 캡처 + URL 검증 + 인용 객체 생성을 MCP 도구로 강제**할 수 있음.
- 잃는 것: 추가 의존성 관리, 보안 표면 증가, MCP 서버 충돌 시 디버깅 비용

**한계**
- **MCP 서버 자체가 Claude의 시스템 프롬프트 토큰을 소비** — 도구가 많아지면 매 턴 비용. Tool Search로 완화되었으나 여전.
- **MCP는 통신 프로토콜일 뿐, 검증을 하지 않음** — Playwright가 캡처한 스크린샷이 정말 그 URL이라는 보장은 MCP server 신뢰에 의존.
- **Streamable HTTP MCP는 인증 토큰 노출 위험** — settings.json에 평문 저장 시 시크릿.

**반증 사례**
- Playwright MCP가 한국 사이트(특히 ActiveX/공인인증서 구성)에서 실패 보고 다수 — MFDS 일부 페이지는 정상 작동하지만 e-Submission 포털은 자동화 차단.
- MCP server 충돌·버전 mismatch로 Claude Code 시작 실패 → `claude --debug`로 디버깅 필요.

**🏷️ 로컬 실행 태그**: ✅로컬OK (Playwright, Fetch, 사용자 작성 MCP는 모두 로컬 stdio). ⚠️부분로컬 (HTTP/SSE MCP server가 클라우드라면).

**근거**
1. 공식: https://code.claude.com/docs/en/mcp
2. Playwright 공식: https://playwright.dev/docs/getting-started-mcp
3. https://github.com/microsoft/playwright-mcp
4. https://www.builder.io/blog/claude-code-mcp-servers (실제 설치 경험)

---

### A-5. Slash Commands — 사용자 정의 명령

**작동 원리**
`.claude/commands/<name>.md` 또는 `~/.claude/commands/<name>.md`에 마크다운 파일 작성. `$ARGUMENTS`, `$1`, `$2` 같은 위치 인자 지원, YAML frontmatter로 description·allowed-tools·model override 지정. 2.1.101(2026-04-11)부터 Skills와 통합되어 `.claude/skills/`가 권장 위치이지만 commands도 계속 작동.

**QA 참모 활용 예**
- `/cite-mfds <제품군>`: MFDS 사이트 검색 + 페이지 스크린샷 + URL 검증을 한 번에 실행하는 명령
- `/qa-brief <질문>`: 질문 → 답변 + 강제 인용 5개 + 한국어 번역까지 한 번에 트리거

**전제 조건**
- 단순 마크다운 파일 작성 능력
- 인자 인터폴레이션 시 셸 quoting 규칙 이해

**트레이드오프**
- 얻는 것: 반복 워크플로우 캡슐화, 공통 인용 템플릿 강제
- 잃는 것: 명령 자체는 LLM이 해석하므로 결정론적 보장 없음(스크립트가 아님)

**한계**
- 명령 정의 자체에 변수 검증 없음 — 사용자가 빈 인자 넘기면 그대로 실행
- Skill과 우선순위 충돌 가능성

**🏷️ 로컬 실행 태그**: ✅로컬OK

**근거**
1. https://platform.claude.com/docs/en/agent-sdk/slash-commands
2. https://en.bioerrorlog.work/entry/claude-code-custom-slash-command
3. https://www.claudedirectory.org/blog/claude-code-cheat-sheet

---

### A-6. CLAUDE.md 계층 메모리

**작동 원리**
4계층 우선순위: (1) Enterprise/Managed Policy → (2) Project (`.claude/CLAUDE.md`, 팀 공유) → (3) User Global (`~/.claude/CLAUDE.md`) → (4) Local (`CLAUDE.local.md`, gitignore). Claude Code는 cwd부터 루트까지 상향 탐색하며 모든 CLAUDE.md를 누적 로드. `claudeMdExcludes` 설정으로 제외 가능하나 managed policy는 제외 불가.

**QA 참모 활용**
- 프로젝트 CLAUDE.md: "모든 답변은 출처 URL + 페이지 캡처 + 한국어 번역 포함" 같은 절대 기준
- User CLAUDE.md: 사용자 직책·도메인 컨텍스트(QA, 의료기기 등)
- Local: 회사명 등 민감 컨텍스트

**전제 조건**
- 단순 마크다운, 자동 로드되므로 별도 호출 불필요

**트레이드오프**
- 얻는 것: 모든 세션 자동 적용, Skill보다 우선순위 높음(절대 기준 명시에 적합)
- 잃는 것: 매 세션 토큰 소비(Skill의 progressive disclosure와 반대) — 길면 컨텍스트 낭비

**한계**
- **공식 권고: CLAUDE.md는 짧게 유지, 도메인 지식은 Skill로** (Anthropic 권장)
- 사용자 프로젝트 CLAUDE.md가 이미 ~10K 토큰 — 매 세션 비용 발생
- **여러 CLAUDE.md 누적 시 중복·충돌 발생** 위험

**반증 사례**
- 사용자가 너무 많은 규칙을 CLAUDE.md에 적으면 Claude가 일부를 무시하기 시작(context rot 효과 — 1M 컨텍스트 공식 문서 명시).

**🏷️ 로컬 실행 태그**: ✅로컬OK

**근거**
1. 공식: https://code.claude.com/docs/en/memory
2. https://alexop.dev/posts/stop-bloating-your-claude-md-progressive-disclosure-ai-coding-tools/
3. https://www.humanlayer.dev/blog/writing-a-good-claude-md

---

### A-7. Agent SDK / Headless Mode — 프로그램매틱 실행

**작동 원리**
`claude -p "<prompt>"` 또는 Python(`claude-agent-sdk`)/TypeScript(`@anthropic-ai/claude-agent-sdk`) 패키지로 비대화 실행. `--output-format json|stream-json`, `--max-turns`, `--max-budget-usd`, `--model` 지정 가능. 동일한 도구·hook·skill 인프라를 공유.

**QA 참모 활용**
- 매일 새벽 cron으로 "MFDS 신규 공고 요약 + 인용 + 메일 초안" 자동 실행
- LaunchAgent(macOS)로 RSS 변경 감지 시 헤드리스 Claude 호출

**전제 조건**
- Claude Code CLI 설치 + 로그인된 세션
- API key 또는 Max 구독 인증

**트레이드오프**
- 얻는 것: 인간 개입 없는 정기 작업, CI/CD 통합
- 잃는 것: 에러·예외에 대화로 복구 불가 — 실패 시 로그만 남음

**한계**
- **Headless에서도 토큰 한도(Max 5h/주간)는 동일 적용** — cron이 한도 소진하면 사용자 본 작업 차단
- `--permission-mode bypassPermissions`는 위험(차단된 도구도 허용)

**🏷️ 로컬 실행 태그**: ⚠️부분로컬 — CLI는 로컬, 추론은 클라우드

**근거**
1. 공식: https://code.claude.com/docs/en/headless
2. https://platform.claude.com/docs/en/agent-sdk/overview
3. https://github.com/anthropics/claude-agent-sdk-typescript

---

### A-8. Vision 입력 — Opus 4.7 화면 이해

**작동 원리**
Opus 4.7은 최대 2576px / 3.75MP 고해상도 이미지 입력 지원(이전 1568px 대비 향상). Visual acuity 54.5% → 98.5%. 단일 요청에 최대 600 이미지/PDF 페이지(200K 모델은 100). PDF는 base64 또는 web_fetch 결과로 직접 입력 가능, 자동 텍스트 추출.

**QA 참모 활용**
- MFDS PDF 페이지 캡처 → Opus 4.7에 입력하여 "이 페이지에서 GMP 핵심 조항 인용" 가능
- 한글 PDF 표·다단 레이아웃 처리 4.6 대비 큰 폭 향상(공식 발표)

**전제 조건**
- 이미지 200px 이상(이하는 환각 위험)
- 1M 컨텍스트 플랜(Opus 4.7 + Pro/Max/Team)

**트레이드오프**
- 얻는 것: 한국어 PDF·HWP를 이미지로 변환 후 vision으로 처리 → OCR 회피 가능. 표·다이어그램 정확도 매우 높음.
- 잃는 것: 토큰 비용 폭증(이미지 1장 ≈ 1500-3000 토큰), 600 이미지 한도

**한계**
- **저해상도·회전·소형 이미지 환각** 공식 경고
- **인물 식별 거부**(공식 정책)
- Opus 4.7은 needle-in-a-haystack 일부 작업에서 4.6보다 약간 약함(공식 release notes)

**🏷️ 로컬 실행 태그**: ⚠️부분로컬 — 이미지 변환은 로컬(PyMuPDF), vision 추론은 클라우드

**근거**
1. 공식: https://platform.claude.com/docs/en/build-with-claude/vision
2. https://platform.claude.com/docs/en/about-claude/models/whats-new-claude-4-7
3. https://www.mindstudio.ai/blog/claude-opus-4-7-review-2

---

### A-9. WebSearch + WebFetch (서버 도구)

**작동 원리**
WebSearch는 Anthropic 서버에서 실행되어 검색 결과를 컨텍스트에 주입, 자동 인용 메타데이터(`url`, `title`, `cited_text`) 포함. WebFetch는 사용자가 명시 또는 이전 도구 결과에서 나온 URL만 가져오기 가능 — Claude가 동적으로 URL을 만들 수 없음(데이터 유출 방지). PDF의 경우 base64로 자동 추출.

**QA 참모 활용**
- 검색 결과의 URL은 실제 검색엔진 결과 → 환각 URL 위험 적음
- `citations.enabled: true`로 발화 단위 인용 강제

**전제 조건**
- 모델: Opus 4.7 / 4.6 / Sonnet 4.6 (web_fetch_20260209)
- API 또는 Claude Code 도구로 노출
- `allowed_domains`로 화이트리스트 가능

**트레이드오프**
- 얻는 것: 인용 메타데이터(start_char_index, end_char_index, cited_text)가 자동 첨부 — **인용 강제의 핵심**
- 잃는 것: WebSearch는 미국에서만 사용 가능(Claude API 공식 제약), 한국 IP 검증 필요

**한계**
- **WebFetch PDF 처리 결함**: Issue #23694 — PDF URL 던지면 본문 추출 실패하고 환각 답변. 공식 docs는 "automatic text extraction"이라 적었지만 실제는 불완전. 우회: `curl + pdftotext` 또는 PyMuPDF 직접.
- **10MB 초과 PDF 거부** (maxContentLength 제한, HTML용 한도가 PDF에 잘못 적용됨 — Issue #23694)
- **JavaScript 동적 렌더링 미지원**(공식 명시) — MFDS 일부 동적 페이지 미작동
- **Authenticated URL 미지원** — 사용자 사이트 로그인 영역 접근 불가
- **결과 텍스트 100KB 절단** (큰 페이지 정보 손실)

**반증 사례**
- Issue #8331: 외부 문서 사이트 다수가 "Unable to verify domain is safe"로 차단
- Issue #19287: 학술 도메인(arxiv 일부, JAMA 등) 정상 차단되는 false positive
- Issue #6388: 도메인 안전 검증이 비결정적

**🏷️ 로컬 실행 태그**: ❌클라우드필수 — 모두 Anthropic 서버 도구. 사용자 머신 우회 불가. **로컬 대체**: Python `requests + BeautifulSoup`을 Bash 도구로 직접 실행하면 ✅로컬OK 되지만 인용 메타데이터 자동 생성 안 됨.

**근거**
1. 공식: https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-fetch-tool
2. https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool
3. Issue #23694: https://github.com/anthropics/claude-code/issues/23694 (PDF 환각)
4. Issue #8331: https://github.com/anthropics/claude-code/issues/8331 (도메인 차단)
5. https://mikhail.io/2025/10/claude-code-web-tools/ (실제 동작 분석)

---

### A-10. Sandboxing — Bash 도구 격리

**작동 원리**
macOS는 seatbelt(Apple sandbox-exec), Linux는 bubblewrap을 사용하여 OS-level 파일시스템·네트워크 격리. Auto-allow 모드: 샌드박스 내부 실행 가능 명령은 자동 승인. 외부 접근 필요 명령은 일반 권한 흐름. Anthropic 내부 측정 권한 프롬프트 84% 감소.

**QA 참모 활용**
- 다운로드한 PDF·HWP를 격리 디렉토리에서 처리 → 멀웨어 가능 파일 안전 분리
- `allowedDomains`/`deniedDomains`로 mfds.go.kr·fda.gov만 허용

**전제 조건**
- macOS Darwin 25.2(사용자 환경)에서 seatbelt 사용 — 기본 활성
- `.claude/settings.json`에 sandbox 설정

**트레이드오프**
- 얻는 것: 사용자 시스템 파괴 위험 큰 폭 감소
- 잃는 것: 일부 시스템 호출 차단되어 디버깅 복잡도 증가

**한계**
- **샌드박스 우회 보고**(Ona blog): 어떤 패턴은 자체 deny 리스트를 우회. 절대적 격리 아님.
- **Hook은 샌드박스 외부**(공식 명시) — hook으로 시스템 파괴 가능

**🏷️ 로컬 실행 태그**: ✅로컬OK

**근거**
1. 공식: https://code.claude.com/docs/en/sandboxing
2. 보안 분석: https://ona.com/stories/how-claude-code-escapes-its-own-denylist-and-sandbox
3. https://www.anthropic.com/engineering/claude-code-sandboxing

---

### A-11. 인용+스크린샷+하이퍼링크 요구 — 내장 기능만으로의 충족도

**WebFetch citations**: ✅ 자동 인용 메타데이터(`url`, `cited_text`, `start_char_index`, `end_char_index`) — **하이퍼링크 + 인용문 + 위치 인덱스**까지 자동.

**스크린샷**: ❌ Claude Code 자체는 PDF 페이지 캡처 불가. **내장 vision은 입력만 가능, 캡처 출력 미지원**. 우회 필수:
- Playwright MCP → 브라우저 페이지 PNG/PDF
- PyMuPDF/pdf2image (Bash 도구) → PDF 페이지 PNG
- macOS `screencapture` 명령 (Bash 도구) → 활성 윈도우

**하이퍼링크**: ✅ WebSearch/WebFetch는 실제 검색 결과 URL. WebFetch는 동적 URL 생성 금지 → 환각 URL 위험 ↓. 단 사용자가 직접 url 문자열을 답변에 쓰는 단계에서 환각 가능 → hook으로 검증 필요.

**최종 판정**: 내장 기능만으로 인용·하이퍼링크 70% 충족, 스크린샷 0% 충족. **MCP/Bash hook 보조 필수**.

---

## SECTION B — Branch 1.2: Limitation-Aware (한계 인식)

### B-1. 컨텍스트 윈도우 1M 토큰 — 실효 용량과 context rot

**작동 원리**
Opus 4.7 + Pro/Max/Team/Enterprise는 1M 토큰. 사용자 입력+이전 대화+도구 결과+thinking blocks(현재 턴) 모두 합산. Sonnet/Haiku 4.5는 context awareness 기능(잔여 토큰 추적)이 있지만 Opus 4.7에는 명시 없음.

**전제 조건**
- Pro: `/extra-usage` 명시적 opt-in 필요
- Max/Team/Enterprise: Opus 4.6+에서 자동 적용

**트레이드오프**
- 얻는 것: 대용량 PDF·다수 검색 결과를 한 번에 처리
- 잃는 것: **context rot**(공식 문서 명시) — 토큰 늘수록 정확도·재호출 능력 저하. MRCR/GraphWalks 벤치마크에서도 1M에서 성능 하락 관측.

**한계**
- **실효 용량 ~830K** (1M 중 시스템·도구 정의가 ~170K 소비)
- **900K 토큰 단일 요청 비용**: $4.50 입력만(Opus 4.6 기준) — Max 한도와 별개로 API 환산 시
- **Validation error**: prompt+output이 1M 초과 시 silent truncation 아닌 에러 반환(Sonnet 3.7+)
- **Compaction은 Opus 4.7에서 베타**(공식) — 자동 압축 불안정 가능
- 600 이미지/PDF 페이지 단일 요청 한도 — 대용량 규제 문서 모음 처리 시 분할 필수

**반증 사례**
- 1M 컨텍스트 사용 시 retrieval 정확도 하락 사례 다수(공식 docs "context rot" 명시)
- Opus 4.7은 needle-in-a-haystack 일부에서 4.6보다 약함(공식 release notes)

**🏷️ 로컬 실행 태그**: ❌클라우드필수

**근거**
1. https://platform.claude.com/docs/en/build-with-claude/context-windows
2. https://www.claudecodecamp.com/p/claude-code-1m-context-window
3. https://medium.com/@ivankolodiy/claudes-1m-context-window-is-finally-here-here-s-what-actually-changed-3d0949c15259

---

### B-2. Max 구독 토큰 한도 — 5h 윈도우 + 주간 캡

**작동 원리**
이중 한도: (1) 5시간 롤링 윈도우 — Max 20x ≈ 220K 토큰/5h, (2) 주간 한도 — 모든 모델 합산 + Sonnet 별도. Anthropic은 "discretion에 따라 추가 캡 가능" 명시.

**전제 조건**
- Max 20x ($200/월) 또는 Max 5x ($100/월)
- 인증된 Claude Code 세션

**트레이드오프**
- 얻는 것: API 직접 호출 대비 큰 폭 저렴, 정액제 예측 가능
- 잃는 것: 한도 도달 시 강제 대기, 백그라운드 cron이 한도 소진 위험

**한계**
- **220K/5h는 1M 컨텍스트 1회 풀 사용 시 거의 즉시 소진**
- **주간 한도**는 공개되지 않은 부분 다수 — "discretionary cap" 명시
- Max도 Headless cron 대량 실행 시 한도 소진

**🏷️ 로컬 실행 태그**: ❌클라우드필수 — 한도 자체가 클라우드 추론 회수.

**근거**
1. https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan
2. https://www.truefoundry.com/blog/claude-code-limits-explained
3. https://intuitionlabs.ai/articles/claude-max-plan-pricing-usage-limits

---

### B-3. 세션 간 상태 유지 — auto-memory 비신뢰성

**작동 원리**
세션 메모리는 `~/.claude/projects/<hash>/<session-id>/session-memory/summary.md`에 자동 저장. CLAUDE.md는 수동, auto-memory는 자동. `claude -c`/`--resume` 명령으로 재개.

**한계**
- **공식 인정 버그**: "memory files written during sessions are not consistently available in subsequent sessions" — Issue #14227, #40877.
- `/clear` 직후 auto-memory 손실
- `claude --resume`은 대화 transcript 복원이지 SOT 복원 아님 — 사용자 개별 SOT 파일 관리 필수

**반증 사례**
- 사용자 본인 프로젝트가 `Context Preservation System` (10개 hook + RLM)을 구축한 이유 — 내장 auto-memory 신뢰 못 해서.

**🏷️ 로컬 실행 태그**: ✅로컬OK (파일 기반)

**근거**
1. Issue #14227: https://github.com/anthropics/claude-code/issues/14227
2. Issue #40877: https://github.com/anthropics/claude-code/issues/40877
3. https://claudefa.st/blog/guide/mechanics/session-memory

---

### B-4. 인용 검증 — Claude는 PDF 페이지를 직접 캡처하지 못함

**구조적 한계 (5가지)**

1. **Claude는 화면을 가질 수 없음** — vision은 입력 전용. 따라서 "원문 페이지 PNG를 만들기"는 도구 호출 필수(MCP/Bash).
2. **WebFetch는 PDF 페이지별 좌표·페이지 번호 메타데이터 미반환** — `start_char_index`만 제공, 페이지 N의 (x,y) 좌표 아님.
3. **DOM 노드 보존 불가** — HTML→Markdown 변환 시 원본 DOM path(예: `body > article > section[3]`) 손실 → 페이지 변경 후 재방문 시 동일 영역 추출 불가.
4. **PDF 페이지 캡처 한계**: Issue #23694 — WebFetch가 PDF에서 환각 답변. 우회: `curl + pdftotext` 또는 로컬 PyMuPDF.
5. **HWP 파일은 모든 Claude 도구 미지원** — pyhwp/hwplib-py 로컬 파서 필수.

**우회 전략 + 구현 복잡도**

| 전략 | 구현 복잡도 | 검증 가능성 |
|------|-----------|-----------|
| Playwright MCP로 URL → PNG | **낮음** | URL 일치만 검증 (페이지 내용은 미검증) |
| PyMuPDF Bash 스크립트로 PDF page → PNG + 페이지 번호 메타 | **낮음** | 페이지 번호 결정론적 |
| pdfplumber로 bounding box + crop + PNG | **중간** | 좌표·페이지·텍스트 동시 보존 |
| OCR (tesseract Korean) 후 Claude 재검증 | **중간** | 한글 정확도 70-85%, 인쇄체 한정 |
| HWP → PDF → PNG 3단계(libreoffice + pyhwp) | **높음** | HWP 변환 손실 가능 |
| MFDS API/RSS 자동 다운로드 + DB 저장 | **높음** | 변경 추적 결정론적 |

**🏷️ 로컬 실행 태그**: ✅로컬OK (전부 로컬 가능)

**근거**
1. https://github.com/jsvine/pdfplumber (bounding box + crop)
2. https://pypi.org/project/pyhwp/ (HWP 파서)
3. Issue #23694: https://github.com/anthropics/claude-code/issues/23694
4. https://pymupdf.readthedocs.io/en/latest/page.html

---

### B-5. 하이퍼링크 무결성 — URL 환각

**구조적 위험**
1. **학습 시 본 URL을 답변에 그대로 인용**: Claude의 법적 환각 사례(2025-04-30 Anthropic v. 음악 출판사 — 정확한 link/volume/page 였지만 author/title 거짓) 입증된 패턴.
2. **WebFetch 동적 URL 차단은 보호하지만 우회 가능**: 사용자가 한 번 URL 노출 후 fetch 결과를 LLM이 다시 인용할 때 변형 가능.
3. **AI hallucination 데이터베이스 — 2023.6 ~ 2025 초 120+ 법정 사례, 2025 초만 48 신규**.

**강제 검증 메커니즘 (3중)**

1. **Hook 단(Stop hook)**: 답변에 포함된 URL 정규식 추출 → curl HEAD 요청 → 200 OK 검증 → 실패 시 차단(exit 2). 사용자 프로젝트의 `validate_traceability.py` 패턴과 일치.
2. **MCP 단**: 인용 시 반드시 `(url, page, sha256_of_page_png)` 튜플로 저장하고 사후 동일 sha 재현 검증.
3. **WebFetch citations.enabled = true** + WebSearch 결과만 인용 허용(LLM이 직접 URL 만들기 금지).

**🏷️ 로컬 실행 태그**: ✅로컬OK (검증 hook은 로컬 cur)

**근거**
1. https://techcrunch.com/2025/05/15/anthropics-lawyer-was-forced-to-apologize-after-claude-hallucinated-a-legal-citation/
2. https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
3. https://blockchain.news/ainews/latest-analysis-paper-reviewing-with-gpt-4-1-and-claude-3-cuts-hallucinated-citations-and-eases-ip-compliance

---

### B-6. 규제 문서 업데이트 추적 — Claude 단독 한계

**한계**
- Claude는 push-notification 받을 수 없음 — 능동적 변경 추적 불가
- WebSearch 결과는 실시간 검색이지 변경 diff 아님
- Anthropic 학습 cutoff(현재 2026-01) 이전 정보만 신뢰 가능, cutoff 이후는 매 검색 의존

**우회**
- MFDS 공식 RSS: `https://www.mfds.go.kr/www/rss/list.do` (구독 정보 서비스 + 카테고리별 피드)
- FDA: 가이던스 검색 페이지 이메일 알림
- **GovPing**: FDA + EMA + ICH + USP + DEA + TGA + WHO 변경 통합 피드(외부 SaaS)
- 자체 cron + RSS parser → SQLite + diff → Claude headless로 요약/번역

**🏷️ 로컬 실행 태그**: ✅로컬OK (cron+feedparser 로컬). GovPing 사용 시 ❌클라우드필수.

**근거**
1. https://www.mfds.go.kr/www/rss/list.do
2. https://changeflow.com/govping/for/pharma-regulatory
3. https://www.fda.gov/regulatory-information/search-fda-guidance-documents

---

### B-7. Hook 실행 환경 제약 (총정리)

| 제약 | 값 | 영향 |
|------|----|----|
| Bash 명령 타임아웃 | 2분 (60K ms) | 대용량 PDF OCR(>2분) 실패 |
| Hook command 타임아웃 | 600초 | OCR 30페이지 ~5분 실현 가능, 100페이지 위험 |
| Hook prompt | 30초 | LLM 검증 hook은 짧게 |
| Hook agent | 60초 | 적대적 리뷰어 hook 적합 |
| Hook MCP tool | 60초 | Playwright 페이지 캡처 가능 |
| 인터랙션 | 불가 | 사용자 확인 필요 검증 자동화 어려움 |
| 격리 | 없음 | 사용자 권한 그대로(보안 위험) |
| Exit code 1 | **비차단** (작업 진행) | 검증 실패 의도시 반드시 exit 2 |
| `disableAllHooks` | settings로 토글 가능 | 디버깅용으로 사용. managed policy 외 |

---

### B-8. 병렬성 한계

- **Subagent**: 동시 10개 한계, 11번째 큐잉
- **Agent Teams (실험적)**: `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS` 옵트인. 공유 task list 기반 — SOT 충돌 위험 있어 사용자 절대 기준 2(SOT 단일 파일) 위배 가능
- **Bash background task**: `run_in_background` 가능하나 hook과 결합 시 디버깅 복잡

---

## SECTION C — Branch 1.1 vs 1.2 충돌 지점 (5개)

| # | 충돌 항목 | Branch 1.1 (활용) 입장 | Branch 1.2 (한계) 입장 | 해소 방향 |
|---|---------|---------------------|---------------------|----------|
| 1 | **WebFetch로 PDF 처리** | "WebFetch가 PDF를 base64로 자동 추출 — 스크린샷+인용 다 됨" | "Issue #23694: PDF에서 환각 답변. 100KB 절단. 페이지 좌표 미보존" | **로컬 PyMuPDF/pdfplumber로 페이지별 PNG 생성 → vision 입력. WebFetch는 metadata 보조용** |
| 2 | **CLAUDE.md vs Skill** | "CLAUDE.md에 절대 기준 다 적자 — 항상 적용" | "공식 권고: CLAUDE.md 짧게. context rot 유발" | **CLAUDE.md = TOC + 절대 기준 3개. 도메인 지식·체크리스트는 Skill로 분리(현재 사용자 패턴 동일)** |
| 3 | **Subagent 컨텍스트 격리** | "10개 병렬 + 격리로 깊이 조사" | "자식 결과 검증 불가. 인용 객체 손실" | **자식이 SOT 파일에 인용 객체(url, page, sha) 명시 기록 + 부모가 hook으로 sha 재검증** |
| 4 | **Auto-memory 신뢰** | "`claude --resume` + auto-memory로 세션 연속성 자동" | "Issue #14227: 비신뢰. 손실 사례 다수" | **사용자 프로젝트의 Context Preservation 10-hook 패턴 유지. 내장 auto-memory는 보조** |
| 5 | **Headless cron으로 정기 실행** | "매일 새벽 MFDS 변경 자동 감지+요약 가능" | "Max 5h/220K 한도 소진하면 사용자 본 작업 차단" | **cron 작업은 Bash+Python(LLM 미사용) 우선, LLM 호출은 변경 발견 시에만 trigger** |
| 6 | **Agent Teams 사용** | "병렬 리서치에 강력. 공유 task list로 협업" | "공유 task list = SOT 충돌. 절대 기준 2 위배" | **Subagent + 단일 SOT 패턴 우선. Agent Teams는 실험적이므로 보류** |

---

## SECTION D — 두 관점의 합의 (양쪽 모두 인정)

1. **인용 강제는 Hook + MCP 결합 없이 불가능** — 내장 기능만으로 70% 충족, 30%는 Playwright/PyMuPDF/검증 hook 보조 필수.
2. **PDF 페이지 PNG 캡처 + 페이지 번호·좌표 보존은 로컬 Python(PyMuPDF/pdfplumber)이 가장 결정론적**. 클라우드 도구는 환각 위험.
3. **CLAUDE.md는 짧게, Skill로 도메인 지식 분리**가 토큰 비용·정확성 모두에 유리(공식 권고 + Branch 1.2 검증).
4. **Subagent 병렬 10개**는 충분(QA 4축 ×3국 = 12를 시간차로 큐잉해도 실용적).
5. **하이퍼링크 환각 방지에는 3중 검증**: WebFetch citations + Stop hook curl 검증 + sha256 페이지 캡처 동시 사용 필수.
6. **Bash 2분 + Hook 600초 한도** 안에서 단일 작업 분할 설계 필요(예: PDF 100페이지 → 청크 20페이지 ×5번).
7. **사용자 macOS Darwin 25.2 환경에서 seatbelt 샌드박스 자동 활성** — 위험 명령 차단의 1차 방어선으로 신뢰.
8. **Max 구독으로 Opus 4.7 1M context 자동 사용 가능**, vision 고해상도 한국어 PDF 처리에 강함.
9. **HWP는 모든 Claude 도구가 직접 처리 못 함** — pyhwp/hwplib-py 우회 필수.
10. **WebSearch는 미국에서만 사용 가능** — 사용자 한국 IP 우회 또는 MCP 대체 필요(공식 제약).

---

## SECTION E — 🅿️ 파킹 로트 (Platform Capability 범위 밖)

### E-1. 외부 연동(다른 Branch의 책임)
- **MFDS RSS 구독 시스템 운영**: 어떤 카테고리 구독, 어느 정도 빈도 — Workflow Designer 영역
- **GovPing 외 통합 피드 SaaS 평가**: 비용·라이선스·한국어 지원 — Tooling Researcher 영역
- **EMA/FDA/ICH 구체적 검색 쿼리 설계**: 도메인 전문가 영역
- **법정 인용 표준(IEEE, AMA, Vancouver 등)**: 도메인 전문가 영역
- **e-CTD/STED 등 규제 제출 포맷**: 도메인 전문가 영역

### E-2. 도메인 지식
- **K-GMP 2022 개정 내용**, **ICH Q8/Q9/Q10/Q11 항목별 차이**, **PIC/S 적용 범위** — Domain Expert Branch
- **의료기기 vs 제약 vs 식품 vs 화학** 어느 도메인이 사용자 주력? — User Profile Branch
- **상사·유관부서가 던지는 질문 패턴 분류**: Workflow Designer + User Behavior

### E-3. 사용자 행동
- **답변 길이·말투·서식 선호**: User Profile
- **번역 필요성 — 영어 답변만 vs 한국어 강제**: 사용자 본인 결정
- **응답 시간 vs 정확도 트레이드오프**: 사용자 본인 결정
- **상사 보고용 vs 개인 학습용 구분**: User Profile

### E-4. 보안·컴플라이언스
- **회사 데이터를 Claude에 보내는 것의 컴플라이언스 적합성**: Legal/Compliance
- **GMP 영역 데이터의 외부 클라우드 전송 가능 여부**: Legal/Compliance
- **시크릿 필터(이미 구축됨)가 충분한지 컴플라이언스 검토**: Legal/Compliance

### E-5. 운영
- **macOS LaunchAgent vs cron vs Claude Headless 호출 스케줄링**: DevOps/Infra
- **로컬 SQLite/DuckDB로 변경 이력 보관 vs 외부 DB**: DevOps/Infra
- **백업·복구 전략(`.claude/context-snapshots/`)**: DevOps/Infra

---

## 결론 요약 (Platform Capability 범위 내)

**Claude Code 플랫폼은 QA 참모 시스템의 60-70%를 내장 기능만으로 구현 가능하다.** 나머지 30-40%(스크린샷 캡처, 한국어 OCR, HWP 파싱, 결정론적 인용 검증, RSS 변경 추적)는 **MCP(Playwright) + 로컬 Python 스크립트(PyMuPDF/pdfplumber/pyhwp/feedparser) + Hook 검증 게이트**의 3중 보강이 필수다. 사용자가 이미 구축한 `Context Preservation System`과 `validate_traceability.py` 패턴은 이 보강 구조의 기초이며, 동일 패턴을 인용·하이퍼링크·스크린샷에 확장하는 것이 가장 현실적인 길이다. **WebFetch citations + Stop hook curl 검증 + 로컬 sha256 PNG 보존**의 3중 검증 메커니즘이 환각 방지의 핵심이다. 1M 컨텍스트와 Opus 4.7 vision은 강력하지만 Max 220K/5h 한도와 context rot로 인해 **컨텍스트는 작게, 스킬은 진보적 공개로, 검증은 hook으로**가 절대 기준 1(품질) 달성의 가장 현실적 경로다.

---

**Sources (전체):**
- [Claude Code Hooks Reference](https://code.claude.com/docs/en/hooks)
- [Subagents Reference](https://code.claude.com/docs/en/sub-agents)
- [Skills Reference](https://code.claude.com/docs/en/skills)
- [MCP Reference](https://code.claude.com/docs/en/mcp)
- [Sandboxing Reference](https://code.claude.com/docs/en/sandboxing)
- [Memory Reference](https://code.claude.com/docs/en/memory)
- [Headless Mode](https://code.claude.com/docs/en/headless)
- [Agent Teams](https://code.claude.com/docs/en/agent-teams)
- [Context Windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Vision](https://platform.claude.com/docs/en/build-with-claude/vision)
- [Web Fetch Tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-fetch-tool)
- [Web Search Tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool)
- [Reduce Hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations)
- [Opus 4.7 Release Notes](https://platform.claude.com/docs/en/about-claude/models/whats-new-claude-4-7)
- [Agent SDK Overview](https://platform.claude.com/docs/en/agent-sdk/overview)
- [Issue #23694: WebFetch PDF extraction broken](https://github.com/anthropics/claude-code/issues/23694)
- [Issue #8331: WebFetch domain blocking](https://github.com/anthropics/claude-code/issues/8331)
- [Issue #19287: WebFetch academic domains blocked](https://github.com/anthropics/claude-code/issues/19287)
- [Issue #6388: Domain verification non-deterministic](https://github.com/anthropics/claude-code/issues/6388)
- [Issue #3505: Bash 2-min timeout](https://github.com/anthropics/claude-code/issues/3505)
- [Issue #5615: Bash timeout config guide](https://github.com/anthropics/claude-code/issues/5615)
- [Issue #45717: Hook timeout kills process](https://github.com/anthropics/claude-code/issues/45717)
- [Issue #14227: Persistent memory request](https://github.com/anthropics/claude-code/issues/14227)
- [Issue #40877: Memory persistence unreliable](https://github.com/anthropics/claude-code/issues/40877)
- [Anthropic Sandboxing Engineering Post](https://www.anthropic.com/engineering/claude-code-sandboxing)
- [Anthropic Lawyer Hallucinated Citation (TechCrunch)](https://techcrunch.com/2025/05/15/anthropics-lawyer-was-forced-to-apologize-after-claude-hallucinated-a-legal-citation/)
- [PDF Hallucination Database (Fortune)](https://fortune.com/2025/05/18/anthropic-claude-lawyer-mistake-citation-legal-filing-large-language-model-llm-latham-watkins/)
- [Sandbox Escape Analysis (Ona)](https://ona.com/stories/how-claude-code-escapes-its-own-denylist-and-sandbox)
- [WebFetch vs WebSearch Analysis (Mikhail Shilkov)](https://mikhail.io/2025/10/claude-code-web-tools/)
- [Playwright MCP Official](https://playwright.dev/docs/getting-started-mcp)
- [Microsoft Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Fetch MCP Server](https://www.pulsemcp.com/servers/modelcontextprotocol-fetch)
- [pdfplumber](https://github.com/jsvine/pdfplumber)
- [PyMuPDF Page Documentation](https://pymupdf.readthedocs.io/en/latest/page.html)
- [pyhwp HWP Parser](https://pypi.org/project/pyhwp/)
- [hwplib-py](https://libraries.io/pypi/hwplib-py)
- [MFDS RSS Subscription](https://www.mfds.go.kr/www/rss/list.do)
- [MFDS English Site](https://www.mfds.go.kr/eng/index.do)
- [GovPing Pharma](https://changeflow.com/govping/for/pharma-regulatory)
- [Korean GMP MFDS](https://www.meddeviceonline.com/doc/korean-gmp-mfds-requirements-for-on-site-and-document-audits-of-medical-device-manufacturing-plants-0001)
- [ICH Official](https://www.ich.org/)
- [Tesseract OCR Korean](https://github.com/tesseract-ocr/tesseract)
- [OCRmyPDF Languages](https://ocrmypdf.readthedocs.io/en/latest/languages.html)
- [Claude Code 1M Context Camp](https://www.claudecodecamp.com/p/claude-code-1m-context-window)
- [Max Plan Limits Truefoundry](https://www.truefoundry.com/blog/claude-code-limits-explained)
- [Max Plan Help Center](https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan)
