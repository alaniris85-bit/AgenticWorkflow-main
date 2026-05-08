---
type: distilled
round: round-04
created: 2026-04-28
source-raw: raw/teammate-1-mcp-server-specialist.md
distillation-method: "원문의 결론·표·Top-N만 추출, 새로운 종합 없음"
distilled-by: claude-opus-4-7
local-execution-conflict: true
local-execution-note: "raw에서 상속 — Brave Search MCP / OpenAI·Gemini 래핑 MCP는 BLOCKED"
cli-subscription-compliance: ok
---

# T1 Summary — MCP Server Specialist

## 핵심 5가지 발견

1. **공식 reference 7개로 축소** (2025-05-29 archive). 활성: filesystem / fetch / git / memory / sequential-thinking / time / Everything. 나머지(postgres·sqlite·github·slack·brave-search·puppeteer·gdrive·redis·gitlab·sentry)는 보안 보증 없음 → 직접 사용 금지.
2. **OpenAI/Gemini 구독 CLI 래핑 MCP는 사실상 부재** → 도메인 anchor와 충돌하는 community MCP 모두 BLOCKED. LLM-side 비평·검토는 Claude Code 내부 sub-agent로 라우팅.
3. **페이지 정확 인용 off-the-shelf MCP 없음** — `xraywu/mcp-pdf-extraction-server`, `pdf-reader-mcp` 모두 `(page, bbox)` provenance 미보존 → **커스텀 MCP 필수**.
4. **Skim.app `skim://` URL scheme이 핵심 pivot point** — `skim:///abs#page=N&search=q` 단일 macOS-local primitive으로 인용 deep-link 해결.
5. **stdio MCP 알려진 운영 위험** (#15945, #35287, #40207, #44006) — 커스텀 서버는 5s 이내 initialize 응답 + 도구별 30s timeout + HTTP 전송 폴백.

## 도메인 적합 MCP — 채택 vs 비채택

**채택 (project scope)**:
- `regulatory-pdf-citation` (custom Python FastMCP, **신규 개발 필수**)
- `skim-deeplink` (custom, ~40 lines)
- `playwright` (Microsoft 공식)
- `openfda-mcp-server` (community, single-maintainer 감사 후)
- `ecfr-mcp` (community)
- `fetch` (Anthropic 공식, prompt-injection 경고)

**비채택**:
- filesystem / git / time (Claude Code 내장과 중복)
- memory (단일 작성자 SOT 규율과 충돌)
- sequential-thinking (ULW로 대체)
- brave-search (free tier 폐기, $5/mo metered)
- 모든 archived servers (보안 보증 없음)
- 모든 OpenAI/Gemini API-key 래핑 community MCP (anchor 위반)

## 커스텀 MCP `regulatory-pdf-citation` 인터페이스

```python
list_regulatory_corpus() -> [{doc_id, source, title, version, path, sha256, page_count}]
get_pdf_pages(doc_id, page_start, page_end) -> {pages: [{page, text, blocks: [{bbox, text, font}]}]}
search_regulatory_text(query, sources?, doc_ids?, top_k=10) -> [{doc_id, page, snippet, score, bbox, skim_url, citation_string}]
cite(doc_id, page, quote?) -> CitationCard  # 환각 가드: edit-distance < 0.85 시 거부
```

리소스: `regdoc://{doc_id}/page/{page}` — Claude Code @-mention 가능

## LOCAL-* 카운트
- ok: 11 (filesystem/git/memory/seq/time/playwright/zotero/PDF servers/regulatory-pdf-citation custom/skim-deeplink custom/Claude Code as MCP)
- partial: 5 (fetch/openfda/federal-register/ecfr/citecheck)
- blocked: 4 (brave-search 후 metered, OpenAI/Gemini API-key 래핑 community MCP, Apple Family Sharing 좌석)

## 사용자 anchor 충돌 박제
- ✅ 사용자 OpenAI/Gemini 구독 CLI 경로와 충돌하는 모든 community MCP는 BLOCKED 명시 (community "ask-gpt"/"gemini-search" MCP 류)
- ✅ Brave Search 같은 paid API key는 *anchor와 무관* — 단지 비용/free-tier 이슈로 BLOCKED 분류

## 권장 `.mcp.json` (project scope) — raw §6 참조

## Parking Lot 핵심 (raw §7 11개 중)
- Claude Code as MCP server (`claude mcp serve`)
- `headersHelper` 동적 인증 (내부 LIMS·eCTD validator 래핑)
- MCP Channels (`--channels` push 알림)
- Managed MCP (IT-admin lockdown)
- MCP Registry (registry.modelcontextprotocol.io v0)
- @playwright/cli 비-MCP 대안 (4× 토큰 절감 주장)
- 도구 description 2KB 한도 — 커스텀 인용 서버는 *terse* 설명

**source-raw 역참조**: `raw/teammate-1-mcp-server-specialist.md`
