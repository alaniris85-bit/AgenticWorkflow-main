---
type: cross-cutting
analysis-kind: validation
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
---

# round-04 — 1·2·3 층위 자기 점검

사용자 4차 원본 지시의 [조사 품질 검증] 항목을 그대로 적용.

---

## 1층위 — 사실 확인

### 외부 연동 축 범위와 일치하는가? **YES**
- T1 MCP 생태계 + 커스텀 MCP 후보 → 외부 연동 (Claude Code MCP server)
- T2 macOS 로컬 CLI (PDF·OCR·browser·watch·data) → 외부 연동 (subprocess via Bash)
- T3·T4 OpenAI/Gemini 구독 CLI → 외부 연동 (도메인 고정 제약 직접 다룸)
- T5 공공 데이터 소스 (FDA/EMA/MFDS/ICH/PubMed/Wayback) → 외부 연동 (HTTPS APIs/scrape)
- T6 데이터 흐름 → 외부 연동의 데이터 측면 (real-time vs batch + SOT + evidence chain)
- T7 신뢰성 폴백 → 외부 연동 실패 모드
- T8 적대적 사각지대 → 외부 연동 갭

8/8 teammate 모두 외부 연동 축 범위 내. 범위 일탈 ZERO.

### 공식 문서 근거 확보? **YES (선택지별 검증)**

| Teammate | 1차 출처 (verbatim cite) | 검증 상태 |
|---|---|---|
| T1 | docs.claude.com/docs/en/mcp, modelcontextprotocol.io, github.com/modelcontextprotocol/{servers, servers-archived, python-sdk}, github issues #15945/#35287/#40207/#44006 | ✅ 25 sources |
| T2 | PyMuPDF docs, mupdf-tools manual, poppler man, Skim app sourceforge wiki, Apple `launchd.plist(5)`, fswatch/watchman docs, Anthropic Claude Code hooks docs | ✅ 12 sources, macOS 26.2 실측 |
| T3 | developers.openai.com/codex/{auth, cli, noninteractive, pricing, mcp}, github.com/openai/codex, OpenAI Help Center articles, OpenAI ToS | ✅ 16 sources, [verified-2026-04] 명시 |
| T4 | github.com/google-gemini/gemini-cli (README + headless.md), geminicli.com/docs/*, Google blog AI Pro/Ultra higher limits, Google for Developers Code Assist FAQs, github.com/google-gemini/gemini-cli/issues/13222 | ✅ 12 sources |
| T5 | open.fda.gov/{apis/auth, license, terms}, ecfr.gov/developers/documentation/api/v1, regulations.gov v4 API, EMA EPAR background, EUR-Lex CELEX guide, EudraLex Vol 4, ICH Guidelines portal, PIC/S Publications, PubMed E-utils NBK25497, ClinicalTrials.gov v2 API, EDQM Ph.Eur online-only announcement | ✅ 38 sources |
| T6 | `_context_lib.py:2257-2285` (코드베이스 in-place verification), `AGENTS.md:75-170`, POSIX `rename(2)`, `man cp`, sqlite WAL docs | ✅ 8 sources, 코드베이스 직접 인용 |
| T7 | AWS Architecture Blog (Marc Brooker exponential backoff jitter), Netflix Hystrix wiki, Nygard *Release It!*, Google SRE book ch.22, Google SRE Workbook, Stripe Engineering idempotency, `launchd.plist(5)`, AWS WAF Reliability Pillar | ✅ 8 sources |
| T8 | gap analysis — 외부 인용 부적용. 본 raw §6 parking lot에 14개 후속 검증 후보 박제 | ✅ 갭 식별 mandate (sources-count: 0) |

### LOCAL-* 태그 + 근거 누락? **NO (재검증 완료)**

raw 8개 frontmatter 카운트 합:
- ok 합: 11+28+2+1+17+14+17+0 = **90**
- partial 합: 5+3+0+1+9+5+6+0 = **29**
- blocked 합: 4+2+6+6+3+0+0+0 = **21**
- T8은 갭 식별 mandate로 `local-execution-tag-counts: { ok: 0, partial: 0, blocked: 0 }` 부적용 명시 (round-03 T8 동일 패턴)

태그 누락 ZERO. 근거 미명시 항목 ZERO.

### OpenAI·Gemini 항목에 CLI-구독 준수 필드 채워졌는가? **YES (8/8)**

frontmatter `cli-subscription-compliance` 필드:
- T1: `ok` (LLM 직접 호출 안함, 단 OpenAI/Gemini API-key 래핑 community MCP 모두 BLOCKED 박제)
- T2: `n/a` (LLM 호출 안함)
- T3: `ok-primary` (Codex CLI 구독 OAuth가 PRIMARY)
- T4: `ok-primary` (gemini-cli "Login with Google"이 PRIMARY)
- T5: `n/a` (공공 데이터 소스, LLM 호출 안함)
- T6: `ok` (모델 호출 라우팅을 SOT 단계에서 분리 + evidence chain에 model_id/version 기록)
- T7: `ok-enforcement` (런타임 enforcement 메커니즘 정의 — safe_codex.sh / safe_gemini.sh / block_destructive_commands.py 확장)
- T8: `ok-edge-case-survey` (anchor 경계 사례 식별 — lapse, multi-account, family-sharing, geo, ToS edge)

8/8 채움. 모든 LLM-touching teammate가 사용자 anchor 준수 명시.

---

## 2층위 — 구조 분석

### PRD 연동 섹션 구성 시 어느 지점이 먼저 무너지는가?

**가장 약한 5개 지점**:

1. **§AUTH 인증 모델 미검토 위험** (T3·T4 핵심)
   - 약점: PRD-AUTH-1~4 (Codex), §AUTH (Gemini)가 *1회 인터랙티브 OAuth 가정* — 헤드리스/CI 환경에선 실패. 또한 30일 dormant 후 재인증 자동화 *불가능*.
   - 무너짐 시점: 사용자가 30일 휴가 후 워크플로우 재개 → exit 1 + "auth failed" → Claude-only 폴백 가능하지만 *Codex/Gemini에 의존하는 기능 단계 모두 silent skip*. PRD가 이 시나리오를 §FALLBACK §SEC와 연결해야 함.

2. **§CITE 페이지 정확성 환각** (T1·T2·T8 교차)
   - 약점: T1 커스텀 `regulatory-pdf-citation` MCP 미개발 시 → 인용 환각 가드 부재. T2의 PyMuPDF AGPL 라이선스 함정 → 상업 배포 차단 가능. T8 §11.10(e) tamper-evidence hash chain 누락 시 → audit 거부 가능.
   - 무너짐 시점: 사용자가 클라이언트에 인용 답변 발송 → 인용한 페이지 번호가 실제 PDF 페이지와 1-off → 컨설팅 신뢰 손상.

3. **§RATE-LIMIT 누락** (T3·T4·T5·T7)
   - 약점: Codex Plus 5h당 15-80 / Gemini AI Pro 1500/day / openFDA 1000/day (no-key) / PubMed 3 req/s (no-key) — 4개 다른 한도가 동시에 걸린다. T7 bulkhead semaphore가 통합별 1-4 동시성을 제한하지만, *cross-integration coordinated rate limit* 없음.
   - 무너짐 시점: 워크플로우 step 5에서 Codex+Gemini+openFDA 모두 호출 → 어느 하나만 한도 초과해도 전체 답변 fail. PRD가 *integration budget plan*을 명시해야 함.

4. **§OpenAI·Gemini 방식 오설정 (silent API-key 폴백)** (T3·T4·T7)
   - 약점: `OPENAI_API_KEY`/`GEMINI_API_KEY`/`GOOGLE_API_KEY` 환경변수가 *사용자 .zshrc/.bashrc에 오래 전부터 설정되어* CLI가 silent API-key 모드로 전환할 위험. T7이 런타임 강제(safe_codex.sh exit 2)를 제안했으나, **사용자가 직접 `codex` 호출하는 경우는 보호 안됨**.
   - 무해짐 시점: 사용자가 터미널에서 `codex` 직접 실행 → API 키 모드 → 청구 → 사용자 anchor 위반 인지 못함. PRD가 *user shell rc inspection* 단계를 §SETUP에 추가해야 함.

5. **§I18N 한국어 파이프라인** (T5·T8)
   - 약점: T5는 MFDS data portal OpenAPI를 1차로 권고하지만, T8은 *비공식 번역 인용 정책*이 미정의됨을 지적. Q-ω-G 답변 없이 PRD 작성 시 *모든* MFDS 답변에 일괄 정책이 적용되지 않음.
   - 무너짐 시점: MFDS 신규 고시(영문 30-90일 지연)에 대한 클라이언트 질의 → 시스템이 비공식 번역 인용했지만 banner 없음 → 컨설팅 deliverable 신뢰성 위험.

### 다른 잠재적 무너짐 지점

- **macOS TCC 권한 누락**: T2가 식별. 첫 실행 시 Accessibility/Automation 다이얼로그 미수락 시 `osascript` `-1719`/`-1743` silent fail. PRD §SETUP가 TCC 권한 사전 요청 단계 명시해야.
- **stdio MCP hang 누적**: T1 #15945 16시간 hang 시나리오. PRD §HOOKS이 setup_init.py 확장으로 stale `mcp-*` 프로세스 정리 의무.
- **Disk full mid-write**: T6 §6 / T7 §3.1 모두 식별. `_context_lib.py` `atomic_write`이 cleanup하지만, *60s 주기 점검* 없으면 long-running corpus rebuild 중 ENOSPC silent fail.

---

## 3층위 — 역방향 점검 (다루지 않은 것)

### 본 4차 조사가 *건드리지 않은* 외부 연동 축

**A. Claude Code 자체의 외부 연동 (메타-축)**:
- Claude Code → Anthropic API 자체의 retry/quota 패턴 — 본 라운드는 OpenAI/Gemini는 다뤘으나, **Claude 자체의 rate limit**은 reliability layer에서 *fallback target*으로만 다룸. Claude 호출 자체가 fail-fast/graceful 분류는 미정.
- Claude Code 세션 컨텍스트 한도 (1M tokens for Opus 4.7[1m]) — corpus가 1M 초과 시 **어느 통합으로 split하나?** 본 4차는 미다룸.

**B. 양방향 통합 (inbound 채널)**:
- Telegram MCP **inbound** (사용자가 Telegram에서 follow-up 질문) — T6 §1 매트릭스에 1줄 언급 있으나 *어떻게 Claude Code 세션에 inject*하는지 미정.
- Email **inbound** (Gmail MCP, 자동 답변) — 본 4차에서 미다룸. 컨설팅 사용 케이스에서 매우 중요할 수 있음 (상사가 이메일로 질문).
- iMessage / SMS — T8이 1줄 언급하고 끝.

**C. 협업 도구 통합**:
- Microsoft 365 (SharePoint, Teams, OneDrive) — T8이 1줄 (BLOCKED 가능성).
- Google Workspace (Docs/Sheets/Drive) — 부분 언급 (Gmail MCP, Calendar). Google Docs 직접 통합 미다룸.
- Confluence — T8 1줄.

**D. 회사 내부 시스템**:
- LIMS (Laboratory Information Management System) — T1 1줄 (`headersHelper`로 MCP 가능). 미다룸.
- eCTD validator — T1 1줄. 미다룸.
- ERP (SAP, Oracle) — 미다룸.
- VPN / SSO (Okta, ADFS, Azure AD) — T8이 SharePoint 맥락에서 1줄. 미다룸.

**E. 자동화 도구**:
- Zapier/Make.com — 미다룸 (LOCAL-BLOCKED 가능성).
- n8n self-hosted — 미다룸 (LOCAL-OK 가능).
- Apple Shortcuts as integration channel — T8 parking lot 1줄, 본 4차 미깊이.

**F. 모니터링·알림**:
- Sentry MCP — T1 archived list 언급. 외부 연동 축 일부지만 미깊이.
- macOS Notification Center via osascript — T7 §4 Op 10 1줄.
- macOS Screen Time / 작업 추적 — 미다룸.

**G. 비용 추적·관측성**:
- Codex 5h window / Gemini daily quota burn-down dashboard — T3·T4 PRD reflection에 1줄. 본 4차에서 *어떻게 dashboard 구현*은 미다룸.
- 통합별 호출 비용 가시화 — 미다룸.

**H. 모델 판올림 자동화**:
- Codex `gpt-5.x` / Gemini 2.5/3.x 자동 추적 — T3 §"model deprecated" 1줄. 자동화 메커니즘 미정.

**I. CI/CD·배포**:
- 본 시스템을 git repo로 관리 시 — Hooks 어떻게 sync? 미다룸.
- Two-machine 사용자 (Mac + 다른 Mac) — T6 parking lot 1줄.

**J. 백업·재해 복구**:
- Time Machine + git lfs 통합 — T8 1줄. 미깊이.
- 클라우드 backup (sanctioned 옵션) — T8 §5 7번 (iCloud BAA 미체결) 1줄.
- Cross-region disaster recovery — 미다룸.

### 종합 단계에 빠뜨린 것 (없는 것 찾기)

**L1 (절대 기준 1 품질) 갭**:
- T1·T5·T8 1차 launch에서 사용자 계정 레이트리밋 발생 → 재실행으로 정상 출력. 그러나 *"왜 8개를 동시에 launch했는가"*가 사용자 anchor와 충돌 가능 — anchor는 *concurrent subscription seat* 제한을 명시하지만, 4차는 *Anthropic Claude 호출 자체의 rate limit*에 부딪힘. 이는 Anthropic 호출 모델링 갭.
- T8이 사각지대 식별을 *완료*했으나, **"본 T8 자체가 빠뜨린 것"**은 식별 안함 (메타-역방향 점검). 5차에서 추가 사각지대 점검 필요.

**L2 (calibration / pACS) 갭**:
- L2 calibration은 T7 §6 audit에 NDJSON 형식으로 정의됐으나, **per-teammate confidence score**는 미정의. T1 (sources-count: 25, low-maturity OpenFDA-MCP에 대해 신뢰도 낮음) vs T6 (sources-count: 8, 코드베이스 직접 검증 high)을 *동등 가중치*로 종합하면 calibration 왜곡.

**감사 추적성 갭**:
- T8 §5 1번 (21 CFR Part 11 hash chain) 권고 → T6 evidence chain DDL에 *추가 안됨*. T6 DDL이 ALCOA+를 만족하는지 명시 검증 안됨.
- T7 audit log retention 365일 vs T8 §5 6번 7년 권고 *충돌* → cross-cutting/inter-teammate-questions.md에 박제 예정.

**아키텍처 갭**:
- T1 권고 `regulatory-pdf-citation` 커스텀 MCP의 *어디에 코드가 위치*하는지 미정 (project root? 별도 repo?). T6 SOT 단일 작성자 규율과 어떻게 결합되는지 미정.
- T1·T6·T7 모두 SQLite 사용을 권고하지만, *3개 다른 SQLite DB* (corpus.sqlite / evidence.sqlite / failures.ndjson)이 *atomic transaction across DBs* 필요한 케이스 미정의.

**비용 모델 갭**:
- T3·T4 모두 구독 quota 기재했으나, *워크플로우 1회당 평균 호출 수* 미정. round-03 T5가 "답변당 40-60K 토큰 / 60-120s"를 식별했으나, round-04에서 외부 연동 추가 시 **integration budget plan** 미작성.

**규제 갭**:
- T8 §5 8번 PIPA Art. 28-8 (한국 cross-border consent) 식별. 그러나 **how to comply at runtime** (consent record schema? 데이터 처리 카테고리 enum?) 미정. PRD §AUDIT에서 다룰지 별도 §LEGAL 섹션 신설할지 결정 필요.

---

## 결론

**1층위 (사실)**: ✅ 통과. 모든 teammate가 범위 내, 공식 문서 근거 보유, LOCAL 태그 100%, CLI-구독 준수 필드 100%.

**2층위 (구조)**: ⚠️ 5개 약한 지점 식별 (Auth dormant 30일 / 인용 환각 / cross-integration rate-limit / 사용자 shell rc 오염 / 한국어 정책 미정). PRD 작성 시 우선 보강 필요.

**3층위 (역방향)**: ⚠️ 10개 카테고리 미커버 (Claude 자체 rate limit / inbound 양방향 / 협업 도구 / 회사 시스템 / 자동화 도구 / 모니터링 / 비용 추적 / 모델 판올림 / CI/CD / DR). round-05 또는 종합 단계에서 추가 라운드 트리거.

**조사 자체 품질**: anchor 1·2·3 모두 준수. 다만 8 teammate 동시 launch가 *Anthropic Claude rate limit*에 부딪힌 점은 framework 차원에서 round-05+ 운영 시 *분할 launch* 검토 필요.
