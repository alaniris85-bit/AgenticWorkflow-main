---
type: distilled
round: round-02
teammate-id: 1
teammate-role: platform-capability-researcher
source-raw: ../raw/teammate-1-platform-capability-researcher.md
distillation-method: "원문의 결론·핵심 표·Top-N·파킹로트만 추출. 새로운 종합·해석 없음."
distilled-by: claude-opus-4-7
created: 2026-04-27
axis-name: tech-theory
local-execution-conflict: true
local-execution-note: "WebFetch/WebSearch ❌LOCAL-BLOCKED. Vision·Subagents ⚠️부분로컬. raw에서 상속."
local-execution-tag-counts:
  ok: 6
  partial: 4
  blocked: 2
---

# Teammate 1 — Platform Capability Researcher (Distilled)

> ⚠️ **요약 한정**: 원문은 [raw/teammate-1-platform-capability-researcher.md](../raw/teammate-1-platform-capability-researcher.md). 종합 단계에서 충돌·뉘앙스 검증 시 raw 참조 의무.

## 핵심 결론 (원문 §결론 요약)

**Claude Code 플랫폼은 QA 참모 시스템의 60-70%를 내장 기능만으로 구현 가능하다.** 나머지 30-40%(스크린샷 캡처, 한국어 OCR, HWP 파싱, 결정론적 인용 검증, RSS 변경 추적)는 **MCP(Playwright) + 로컬 Python 스크립트(PyMuPDF/pdfplumber/pyhwp/feedparser) + Hook 검증 게이트**의 3중 보강이 필수.

## 인용·스크린샷·하이퍼링크 충족도 (원문 §A-11)

| 요구 | 내장 기능 충족도 | 우회 도구 | 🏷️ |
|------|---------------|----------|-----|
| 인용 메타데이터 | ✅ 자동 (`url`, `cited_text`, `start_char_index`, `end_char_index`) | WebFetch citations | ❌LOCAL (Anthropic 서버) |
| 하이퍼링크 | ✅ 70% (실제 검색 URL, 동적 URL 생성 금지) | + Stop hook curl 검증 | ❌LOCAL (서버) + ✅로컬 검증 |
| 스크린샷 | ❌ 0% (vision은 입력만) | Playwright MCP / PyMuPDF / `screencapture` | ⚠️/✅ (도구별 상이) |

**최종 판정**: 내장 70%, **MCP/Bash hook 보조 필수**.

## 11개 플랫폼 기능 6필드 요약 (원문 §A)

| 기능 | 핵심 가치 | 핵심 한계 | 🏷️ |
|------|----------|----------|-----|
| Hooks 27 이벤트 | 결정론적 자동화·차단·검증 | Bash 2분/Hook 600초/PostToolUse blocking 불가 | ✅로컬OK |
| Subagents 10 동시 | 부모 컨텍스트 보호·병렬 | 자식 검증 위임 어려움, 11번째 큐잉 | ⚠️부분로컬 |
| Skills (progressive disclosure) | 토큰 절약, on-demand 로드 | 트리거 신뢰성 낮음, 5개 description budget 한도 | ✅로컬OK |
| MCP (Playwright/Fetch) | 페이지 PNG/PDF 캡처 | Playwright는 Anthropic 송신 (Simon Willison TIL) | ⚠️부분로컬 |
| Slash Commands | 반복 워크플로우 캡슐화 | 결정론 보장 없음 (LLM 해석) | ✅로컬OK |
| CLAUDE.md 6계층 | 절대 기준 강제 | 200줄 초과 시 adherence ↓ (context rot) | ✅로컬OK |
| Agent SDK / Headless | 정기 작업 자동화 | Max 5h 한도와 충돌 | ⚠️부분로컬 |
| Vision (Opus 4.7) | 한글 PDF 표·다단 처리 강력 | 1500-3000 토큰/이미지, 600 한도 | ⚠️부분로컬 |
| WebFetch/WebSearch | 자동 인용 메타 | **WebSearch 미국 IP만**, PDF 환각 (Issue #23694), 100KB 절단 | ❌클라우드필수 |
| Sandboxing (seatbelt) | 위험 명령 차단 1차 방어선 | Hook은 샌드박스 외부 (공식 명시) | ✅로컬OK |
| 1M 컨텍스트 | 대용량 PDF 1회 처리 | 실효 ~830K, Max 220K/5h, context rot | ❌클라우드필수 |

## Branch 1.1 vs 1.2 충돌 (원문 §C)

| # | 충돌 | 해소 |
|---|------|------|
| 1 | WebFetch PDF 처리 | 로컬 PyMuPDF/pdfplumber로 페이지별 PNG → vision 입력. WebFetch는 metadata 보조 |
| 2 | CLAUDE.md vs Skill | CLAUDE.md = TOC + 절대 기준 3개. 도메인 지식은 Skill로 |
| 3 | Subagent 격리 | 자식이 SOT에 인용 객체(url, page, sha) 명시 + 부모가 hook으로 sha 재검증 |
| 4 | Auto-memory 신뢰 | 사용자 프로젝트 Context Preservation 10-hook 패턴 유지. 내장 auto-memory는 보조 |
| 5 | Headless cron | cron은 Bash+Python 우선, LLM 호출은 변경 발견 시에만 trigger |
| 6 | Agent Teams | Subagent + 단일 SOT 패턴 우선. Agent Teams는 보류 |

## 두 관점 합의 (원문 §D — 10건)

1. 인용 강제는 Hook + MCP 결합 필수 (내장만으로 70%)
2. PDF 페이지 PNG 캡처 + 좌표 보존 = 로컬 Python (PyMuPDF/pdfplumber)
3. CLAUDE.md 짧게, Skill로 도메인 분리
4. Subagent 병렬 10개로 충분
5. 하이퍼링크 환각 방지 3중 검증 (citations + Stop hook + sha256)
6. Bash 2분 + Hook 600초 안에서 작업 분할
7. seatbelt 샌드박스 자동 활성 (위험 차단 1차 방어선)
8. Max 1M context + Opus 4.7 vision 한국어 PDF에 강함
9. HWP는 Claude 도구 미지원 — pyhwp 우회 필수
10. WebSearch 미국 IP만 — 한국 우회 또는 MCP 대체 필수

## 파킹 로트 (원문 §E, 카테고리별)

- **외부 연동**: MFDS RSS, GovPing, EMA/FDA/ICH 검색 쿼리, 인용 표준, e-CTD/STED
- **도메인 지식**: K-GMP 2022, ICH Q8/9/10/11, 의료기기/제약/식품/화학 도메인 명확화
- **사용자 행동**: 답변 길이·말투·번역, 응답 시간 vs 정확도, 상사 vs 개인용
- **보안·컴플라이언스**: Claude API 송출 컴플라이언스, GMP 외부 클라우드 가능성
- **운영**: macOS LaunchAgent vs cron, SQLite vs DuckDB, 백업·복구 전략
