---
type: distilled
round: round-03
teammate-id: 7
teammate-role: web-research-integrator
source-raw: ../raw/teammate-7-web-research-integrator.md
distillation-method: "원문의 결론·핵심 표·Top-N·파킹로트만 추출. 새로운 종합·해석 없음."
distilled-by: claude-opus-4-7
created: 2026-04-27
axis-name: coding-implementation
local-execution-conflict: true
local-execution-note: "WebSearch 미국 IP + LinkedIn 등 ❌LOCAL-BLOCKED. WebFetch + Playwright + Wayback ⚠️LOCAL-PARTIAL. RSS + launchd headless ✅LOCAL-OK. raw에서 상속."
local-execution-tag-counts:
  ok: 3
  partial: 6
  blocked: 3
---

# Teammate 7 — Web Research Integrator (Distilled)

> ⚠️ **요약 한정**: 원문은 [raw/teammate-7-web-research-integrator.md](../raw/teammate-7-web-research-integrator.md).

## 핵심 결론

**4-Tier 적층 (Fast/Playwright/RSS/Wayback) + 스냅샷 트리플 (raw HTML + DOM + screenshot + sha256)**. 트렌드는 ≥3 corroborating + 명시적 synthesis 노트 강제. 단일 일화로 트렌드 단정 금지 (`claim_type: fact|trend` 필드 + ≥3 citation_id).

## 소스 분류 (원문 §1)

| 클래스 | 예시 | 접근 | 🏷️ |
|---|---|---|---|
| 규제 press/news | FDA news, MFDS 보도자료, EMA, PMDA | RSS + HTML 폴백 | LOCAL-PARTIAL |
| 규제 doc repos | FDA WL, Form 483, MFDS 행정처분 | HTML index + per-doc | LOCAL-PARTIAL / LOCAL-BLOCKED 페이월 |
| 가이던스 바디 | ICH, PIC/S, ISPE, WHO TRS | static PDF | LOCAL-OK |
| Peer-company | LinkedIn, press releases | LinkedIn ❌LOCAL-BLOCKED | mixed |
| 한국 QA 커뮤니티 | Naver, brunch, KoNECT, KDRA | RSS + 도메인 검색 | LOCAL-PARTIAL |
| Professional forums | Reddit, ISPE, LinkedIn groups | Reddit JSON OK, LinkedIn ❌ | mixed |

## 4-Tier 도구 추천 (원문 §2)

| Tier | 도구 | 🏷️ | 커버 |
|---|---|---|---|
| A | WebSearch (US-only) + WebFetch (auth 우회 불가, JS 미렌더링) | LOCAL-PARTIAL | ~70% |
| B | `@web-harvester` Playwright sub-agent (JS 렌더링, screenshot) | LOCAL-OK 하네스 / LOCAL-PARTIAL 콘텐츠 | JS sites |
| C | feedparser RSS pipeline (~20 큐레이션 feeds → JSONL inbox) | LOCAL-OK | 정기 source |
| D | Wayback `archive.org/save` 폴백 | LOCAL-PARTIAL | 링크 rot |

❌ 거부: Perplexity API, Tavily, Exa (cloud SaaS 벤더 lock-in).

## 웹 인용 레코드 스키마 핵심 필드 (원문 §3)

`citation_id` / `claim` / `url` / `canonical_url` / `retrieved_at` / `fetcher` / `http_status` / `content_type` / **`snapshot: {raw_html_path, rendered_dom_path, screenshot_path, pdf_path, sha256}`** / `title` / `publisher` / `published_at` / `language` / `archive_url` / `robots_check` / `extraction_method` / `verifier_status`

스냅샷 트리플 → JS 콘텐츠 + 변조 + 시각 분쟁 동시 방어.

## 트렌드 Digest 파이프라인 (원문 §4)

```python
sources → rss_pull / playwright_harvest → snapshot(html+dom+png+sha256)
       → minhash_dedupe → bertopic_cluster → claude_summarize(force_citation)
       → fact_check_subagent → write_digest("digests/YYYY-Wxx.md")
```

스케줄링:
- `loop` skill — LOCAL-OK (dev iteration)
- `schedule` / CronCreate — LOCAL-PARTIAL
- **`launchd` → `claude --headless`** — LOCAL-OK (production)

검증: validate_traceability.py (CT1-CT5) 확장 — 모든 claim에 citation_id, snapshot.sha256 강제.

## 실패 모드 6종 (원문 §5)

1. Hallucinated URLs — fetched 200 status 강제
2. Stale pretraining override — `Use ONLY content from <fetched>...</fetched>`
3. JS-rendered 빈 결과 — heuristic 폴백 → Playwright
4. Robots/ToS 위반 — `robots_check` 필드, disallowed → manual paste
5. Snapshot rot — Wayback POST `save/<url>` 동시 호출
6. Korean source 번역 drift — @translator + glossary.yaml

## Reverse Check (원문 §6)

- **Korean regulatory news 품질** — MFDS 보도자료 terse, KoNECT/식약처 Q&A는 Google index 부족. 큐레이션 allowlist 필수.
- **트렌드 vs 사실 구분** — 단일 FDA WL = fact (1 fetch, 1 citation). 트렌드 = ≥3 corroborating + synthesis. `claim_type` 필드 + ≥3 citation_id 강제. 없으면 단일 일화로 트렌드 단정.

## 파킹 로트 (원문 §7)

- Naver/Daum 검색 MCP 서버 (custom)
- 임베딩 dedup 모델 (KoSimCSE vs multilingual-e5)
- 스냅샷 git-LFS vs object store
- FDAzilla / Redica 구독 비용편익
- Notion sync (mcp__claude_ai_Notion__notion-create-pages)
- Rate limit policy (FDA ≤1 req/sec)
- Diff detection (silent revision)

## 식별 불확실성

- WebSearch US-only 스키마 확인됨
- Playwright MCP 본 하네스 미확인 (설치 필요)
- FDA RSS WL 커버리지 부분적 — RSS + Playwright 조합 필수
