---
type: raw
round: round-03
teammate-id: 7
teammate-role: web-research-integrator
agent-id: a33f153a3d478a71f
created: 2026-04-27
axis-name: coding-implementation
assumption-axis: "Domain-critical NEW branch — Web research / industry trend integration. WebFetch+WebSearch + Playwright sub-agent + RSS + Wayback layered."
original-prompt-ref: ../00-context/teammate-config.md#teammate-7--web-research-integrator-도메인-임계--framework-외
sources-count: 0
local-execution-conflict: true
local-execution-note: "WebSearch (built-in) 미국 IP 한정 + LinkedIn ToS 위반 = ❌LOCAL-BLOCKED. WebFetch + Playwright + Wayback = ⚠️LOCAL-PARTIAL (콘텐츠 외부). RSS + launchd headless = ✅LOCAL-OK. Perplexity/Tavily/Exa = ❌LOCAL-BLOCKED 강제 배제."
local-execution-tag-counts:
  ok: 3
  partial: 6
  blocked: 3
preservation-rule: 변경 금지. teammate 원문 그대로.
usage:
  total-tokens: 27214
  tool-uses: 3
  duration-ms: 78953
---

# Web Research & Industry Trend Integration — Investigation Report

## 1. Source Taxonomy with Access Patterns

| Source class | Examples | Best access | Freshness | LOCAL tag | Risk |
|---|---|---|---|---|---|
| Regulatory press / news rooms | FDA news, MFDS 보도자료, EMA news, PMDA topics | RSS where available (FDA has RSS; MFDS publishes RSS at mfds.go.kr); HTML scrape fallback | Hours–days | LOCAL-PARTIAL | Low — public, ToS generally permits caching |
| Regulatory document repos | FDA Warning Letters, Form 483 (FDAzilla, FOIA datasets), MFDS 행정처분 | HTML index + per-doc fetch; FDAzilla has a paid API (LOCAL-PARTIAL) | Days–weeks | LOCAL-PARTIAL / LOCAL-BLOCKED for paywalled | Some sites JS-render lists → Playwright needed |
| Guidance bodies | ICH (ich.org), PIC/S, ISPE, WHO TRS | Static PDF, often versioned URLs; no API | Months | LOCAL-OK (stable) | None significant |
| Peer-company signals | LinkedIn posts, press releases, recall notices | LinkedIn = login-gated → LOCAL-BLOCKED via WebFetch; press releases via Google News / RSS | Days | mixed | LinkedIn ToS bans scraping; require manual user paste |
| Korean QA community | Naver blogs, brunch, KoNECT, KDRA | RSS for Naver/brunch (per-blog feed); Google search domain-scoped | Days | LOCAL-PARTIAL | Low; Korean content underrepresented in pretraining |
| Professional forums | LinkedIn groups, Reddit r/QualityAssurance, ISPE forums | Reddit JSON API (LOCAL-OK), LinkedIn LOCAL-BLOCKED | Hours | mixed | |

## 2. Web Tool Recommendation (layered)

**Tier A — Fast path (covers ~70%)**
- `WebSearch` for discovery (US-only — confirmed limitation; for Korean sources, route through a Playwright-driven Google/Naver search sub-agent). [LOCAL-PARTIAL]
- `WebFetch` for static HTML and PDFs. **Confirmed limits per schema**: cannot bypass auth, redirects require re-call, large content gets summarized (lossy → must also persist raw HTML for citation).

**Tier B — Playwright sub-agent** (`@web-harvester` agent + `playwright` MCP or local `playwright` Python script invoked via Bash). Handles: JS-rendered listings (FDA Warning Letter search uses CSR), screenshot for citation, HTML+rendered-DOM dual capture. [LOCAL-OK harness, LOCAL-PARTIAL content]

**Tier C — RSS pipeline.** Local `feedparser` (Python) cron/loop reads ~20 curated feeds → JSONL inbox. [LOCAL-OK]

**Tier D — Wayback fallback.** When primary URL 404/changes, query `https://archive.org/wayback/available?url=...&timestamp=YYYYMMDD`. [LOCAL-PARTIAL]

Reject: Perplexity API, Tavily, Exa — cloud SaaS with vendor lock-in for citation provenance; mark LOCAL-BLOCKED unless user explicitly accepts.

## 3. Web Citation Record Schema

```json
{
  "citation_id": "web-2026-04-27-fda-wl-0014",
  "claim": "FDA issued WL to Sun Pharma Halol citing data integrity (2026-04-22)",
  "url": "https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/sun-pharma-halol-2026",
  "canonical_url": "...",
  "retrieved_at": "2026-04-27T14:03:11+09:00",
  "fetcher": "playwright-1.44 / WebFetch",
  "http_status": 200,
  "content_type": "text/html",
  "snapshot": {
    "raw_html_path": ".cache/web/<sha256>.html",
    "rendered_dom_path": ".cache/web/<sha256>.dom.html",
    "screenshot_path": ".cache/web/<sha256>.png",
    "pdf_path": null,
    "sha256": "<hex of raw_html>"
  },
  "title": "Warning Letter — Sun Pharma Halol",
  "publisher": "U.S. Food and Drug Administration",
  "author": null,
  "published_at": "2026-04-22",
  "language": "en",
  "archive_url": "https://web.archive.org/web/2026*/...",
  "robots_check": "allowed",
  "extraction_method": "readability-v0.5 + manual selector",
  "verifier_status": "unverified | verified-by-fact-checker | failed"
}
```

Snapshot triple (raw HTML + rendered DOM + screenshot) defends against three failure modes simultaneously: JS-only content (rendered DOM has it), tampering claims (sha256 of raw), and visual layout disputes (screenshot).

## 4. Trend Digest Pipeline

Recurring weekly. **Scheduling options**:
- `loop` skill — runs Claude Code on interval, harness-local. [LOCAL-OK] — recommended for dev iteration.
- `schedule` skill / `CronCreate` — remote agent on cron. [LOCAL-PARTIAL] — runs in cloud; acceptable if outputs land back via git/Notion.
- External `launchd` (macOS) → `claude --headless` → repo. [LOCAL-OK] — recommended for production privacy.

```python
# weekly_trend_digest.py — invoked by launchd or /loop 7d
sources = load_yaml("sources.yaml")          # RSS + HTML targets
inbox = []
for s in sources:
    items = rss_pull(s) if s.kind=="rss" else playwright_harvest(s)
    for it in items:
        if it.published_at < last_run: continue
        snap = snapshot(it.url)              # html + dom + png + sha256
        inbox.append({**it, "snapshot": snap})
dedup = minhash_dedupe(inbox, threshold=0.85)
clusters = bertopic_or_embed_cluster(dedup)  # local sentence-transformers
for c in clusters:
    summary = claude_summarize(c.docs, force_citation=True)  # each claim → citation_id
    fact_check_subagent(summary)             # @fact-checker validates URL + claim
write_digest("digests/2026-W17.md", clusters)
```

Verification gate: `validate_traceability.py` (existing CT1–CT5) extended so every claim in digest has a `citation_id` resolving to a snapshot file on disk.

## 5. Failure Modes (≥4)

1. **Hallucinated URLs.** LLM invents `fda.gov/...` paths that 404. Mitigation: every URL must have been fetched (status 200 in citation record) before being cited; `validate_traceability.py` rejects citations where `snapshot.sha256` is missing.
2. **Stale pretraining override.** Model "remembers" 2024 guidance and ignores fresh fetched 2026 update. Mitigation: in summarization prompt, force `Use ONLY content from <fetched>...</fetched>; if absent, say "no current source."`
3. **JS-rendered pages return empty.** WebFetch on FDA WL search returns shell HTML. Mitigation: detect via heuristic (raw HTML < 5KB or no target selector matches) → automatic fallback to Playwright sub-agent.
4. **Robots/ToS violation.** LinkedIn, some Korean sites disallow. Mitigation: `robots_check` field mandatory; if `disallowed`, mark citation `requires_user_fetch` and surface a one-line "please paste this URL's content" prompt to supervisor.
5. **Snapshot rot / link rot.** Source disappears post-fetch. Mitigation: at snapshot time, also POST to `https://web.archive.org/save/<url>` and store returned archive_url.
6. **Translation drift on Korean sources.** MFDS 보도자료 summary in English mistranslates legal terms. Mitigation: route Korean sources through `@translator` with `translations/glossary.yaml`; keep Korean original in snapshot.

## 6. Reverse Check (~100 words)

Missing pieces: (a) **Korean regulatory news quality** — MFDS 보도자료 is authoritative but terse; the actual interpretive weight lives in 식약처 Q&A documents and KoNECT webinars, neither well-indexed by Google. A Korean-source allowlist with manual curation is mandatory; pure web search underperforms. (b) **"Trend" vs "news" distinction** — a single FDA Warning Letter is a *fact* (one fetch, one citation suffices). A *trend* ("FDA is escalating data-integrity scrutiny in injectables") is an interpretive synthesis that requires ≥3 corroborating facts plus an explicit "synthesis" note. The schema needs a `claim_type: fact|trend` field, and trend-claims must carry ≥3 `citation_id`s. Without this, the system will confidently assert trends from single anecdotes.

## 7. Parking Lot

- MCP server for Naver/Daum search (no native tool; would need custom MCP)
- Embedding-based dedup model choice (KoSimCSE for Korean vs multilingual-e5)
- Whether to mirror snapshots to git-LFS vs object store
- FDAzilla / Redica subscription cost-benefit (currently LOCAL-BLOCKED)
- Notion sync of weekly digest (MCP available — `mcp__claude_ai_Notion__notion-create-pages`)
- Concurrency / rate-limit policy per domain (FDA recommends ≤1 req/sec)
- Diff detection: when a guidance PDF is silently revised (same URL, new content) — sha256 mismatch → alert

## Relevant repo paths
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/hooks/scripts/validate_traceability.py` — extend CT1–CT5 for web `citation_id`
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/hooks/scripts/output_secret_filter.py` — already filters fetched output; web pipeline inherits this
- `/Users/alani/Desktop/ai_main/AgenticWorkflow-main/translations/glossary.yaml` — Korean regulatory term anchor
- `loop` and `schedule` skills (registered in harness, no on-disk SKILL.md in this repo) — confirmed available

Key uncertainties flagged: WebSearch US-only restriction is schema-confirmed; Playwright MCP availability not verified in this harness (would need install); FDA RSS feed coverage of Warning Letters specifically is partial — trend pipeline must combine RSS + Playwright harvest of the WL search page.
