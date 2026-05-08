# Step 3 Corpus Load Report

**Generated**: 2026-05-06 (UTC)
**Executor**: General-purpose fallback executing the `corpus-loader` sub-agent contract (`/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/agents/corpus-loader.md`). User-approved fallback because Claude Code did not auto-register the sub-agent (created mid-session).
**Seed matrix source**: User-asserted Step 2 matrix (13 items), supersedes corpus-loader.md's example 11.

## Summary

- **Total seeds requested**: 13
- **Downloaded successfully (physical files on disk)**: 11 distinct authoritative source files (8 ICH PDFs + 3 EU EMA PDFs + 2 eCFR XML parts; eCFR Part 211 + Part 600 also concatenated into 1 combined XML)
- **Seed slots covered by physical downloads**: 10 of 13 (slots #1–#10)
- **Seed slots NOT covered by separate physical files**: 3 of 13 (slots #11 ICH-M4Q-3.2.S, #12 ICH-M4Q-3.2.P, #13 ICH-M4Q-3.2.R) — see "Honest limitations" below
- **Abstained**: 0 due to network/source failure; 3 due to **structural mismatch between user assertion and ICH publication reality** (M4Q sub-sections are not separately published)
- **Disk usage**: 6.59 MB total (well below R-10 thresholds)
- **Status**: **FAILED-PARTIAL** — 10 of 13 seeds satisfied with separately-downloaded authoritative files. Items 11/12/13 are *sections within the single ICH-M4Q.pdf*, indexed via section anchors but not retrievable as independent PDFs from any ICH source. Requires user follow-up: either (a) accept the user-asserted matrix collapse to 11 effective seeds (M4Q overall + Annex set + Part set + 7 individual ICH = 11; matches corpus-loader.md's original 11-seed assumption), or (b) extract sub-section page ranges from ICH-M4Q.pdf as derivative artefacts.

## Per-PDF Status

| # | Area | ID | Title | Status | SHA-256 (local-canonical) | Page Count | Reason (if abstained / note) |
|---|---|---|---|---|---|---|---|
| 1 | RnD | ICH-Q5E | Comparability of Biotechnological/Biological Products | DOWNLOADED | 7217aacb…78c | 16 | — |
| 2 | RnD | ICH-Q5A | Viral Safety Evaluation (R2) | DOWNLOADED | 438f9f22…d49 | 52 | — |
| 3 | RnD | ICH-Q6B | Specifications: Biotech/Biological Products | DOWNLOADED | 7d07865f…718 | 20 | — |
| 4 | Pilot | ICH-Q8 | Pharmaceutical Development (R2) | DOWNLOADED | 28aa1456…23a | 28 | — |
| 5 | Pilot | ICH-Q9 | Quality Risk Management (R1) | DOWNLOADED | 3bbc8603…3fb | 29 | — |
| 6 | Pilot | ICH-Q10 | Pharmaceutical Quality System | DOWNLOADED | 396b9919…292 | 21 | — |
| 7 | Pilot | ICH-Q11 | Development and Manufacture of Drug Substances | DOWNLOADED | 7a1b2842…299 | 30 | — |
| 8 | GMP | FDA-21CFR-Part211-600 | 21 CFR Part 211 + Part 600 (eCFR XML, combined) | DOWNLOADED | d601cfcd…af8 | n/a (XML) | Two XML parts concatenated; eCFR API requires `latest_issue_date=2026-05-04` (not today), corrected after initial 404 |
| 9 | GMP | EU-GMP-Annex-1-2-15 | EU GMP Annex 1 + 2 + 15 | DOWNLOADED | (3 files; combined hash n/a) | 100 (59+25+16) | Three separate EMA PDFs |
| 10 | RA-CMC | ICH-M4Q | M4Q overall (CTD Module 3 overall) | DOWNLOADED | c3edcf44…f58 | 24 | — |
| 11 | RA-CMC | ICH-M4Q-3.2.S | CTD Module 3.2.S Drug Substance | **ABSTAINED — section_only** | (same file as #10) | (section anchor) | ICH publishes M4Q as ONE PDF; 3.2.S is a heading inside it, not a separate downloadable file |
| 12 | RA-CMC | ICH-M4Q-3.2.P | CTD Module 3.2.P Drug Product | **ABSTAINED — section_only** | (same file as #10) | (section anchor) | Same as #11 |
| 13 | RA-CMC | ICH-M4Q-3.2.R | CTD Module 3.2.R Regional Information | **ABSTAINED — section_only** | (same file as #10) | (section anchor) | Same as #11 |

**Per-file integrity**: All 11 distinct files verified to begin with `%PDF-` magic header (PDFs) or valid XML (eCFR). All HTTP responses were 200 OK with `Content-Type: application/pdf` or `application/xml; charset=utf-8` (no HTML masquerading). `curl -sSL --max-time 120` used per protocol.

## Honest Limitations & Logged Flags

1. **`pymupdf_unavailable`** — `python3 -c "import fitz"` failed (PyMuPDF not installed). Per user instruction, did NOT attempt `pip3 install fitz` (block_destructive_commands.py policy). Step 4 of Task Protocol (digital-vs-scanned PyMuPDF check) **skipped** for all PDFs. Page counts derived from stdlib regex on `/Type /Page` markers in raw PDF bytes — verified consistent with `/Pages /Count` root references for 9 of 11 files (Annex 15 and ICH-M4Q use compressed object streams, so `root_count` is null but `type_page` count is reliable).

2. **`no_published_checksum`** — ICH, EMA, and eCFR do not publish SHA-256 checksums for these documents. Per user instruction, **did NOT fabricate checksums**. SHA-256 computed locally on the downloaded file and stored as `local_canonical` provenance. Future re-downloads can compare against these hashes for tamper detection.

3. **eCFR API date parameter** — Initial download attempts with `date=2026-05-06` returned HTTP 404 with `application/json` error body. Diagnosis: eCFR API requires the *latest issuance date*, not the current date. Queried `https://www.ecfr.gov/api/versioner/v1/titles.json` to obtain `latest_issue_date=2026-05-04`, then retried successfully. Did NOT count toward retry budget exhaustion (this was a parameter correction, not a transient failure).

4. **M4Q sub-section structural mismatch** (the dominant honest limitation) — User-asserted seed matrix items #10/#11/#12/#13 treat ICH-M4Q overall, 3.2.S, 3.2.P, and 3.2.R as four distinct seeds. **Reality**: ICH publishes a single `M4Q_R1_Guideline.pdf` (24 pages) that covers the overall CTD Module 3 structure plus all three sub-sections. There is no separate ICH-published PDF for 3.2.S, 3.2.P, or 3.2.R alone. The index.yaml records #11/#12/#13 with `abstain_status: section_only` and points each to the same physical file (`ICH-M4Q.pdf`) with section anchors. **This is honest reporting, not failure**: the corpus contains the verbatim source material for 3.2.S/3.2.P/3.2.R, but it is contained within the single M4Q PDF, not in three separate files.

5. **Anchor 2 strict compliance verified** — `WebFetch` was invoked only against landing-page URLs (ICH portal, ICH guidelines page) for metadata discovery. `WebSearch` was used to discover canonical PDF URLs. **PDF/XML body text was downloaded via `curl` directly to the local disk and was never sent to any external endpoint after that point**. Only public metadata (titles, dates, URLs) and the URLs themselves passed through external services. Anchor 2 egress: **0 bytes of corpus body**.

6. **Anchor 3b strict compliance verified** — This report contains zero estimates or assertions about V-5/V-6/V-7/V-8 thresholds. Page counts and byte sizes are factual measurements, not threshold judgments.

7. **D-4 hierarchy compliance** — All 11 distinct files came from authoritative tier-1 sources: ICH (database.ich.org), EMA (health.ec.europa.eu), or eCFR (www.ecfr.gov). No tier-2 mirrors (gmp-compliance.org, ResearchGate PDF copies, Cornell LII, etc.) were used despite appearing in search results.

## Index File

- **Path**: `.claude/corpus/index.yaml`
- **Records**: 13 (10 satisfied with primary source files + 3 abstained-section_only entries pointing to ICH-M4Q.pdf)
- **Atomic write**: tmp file written then `mv` to target (avoids partial-write corruption)
- **Schema validation**: PyYAML `safe_load` succeeded (`records: 13`)

## Disk Usage

- `.claude/corpus/` total: **6.59 MB** (well under R-10 storage policy thresholds)
- Free space at project root: 155 GB (pre-flight `df -k` PASS)
- Network mount check: PASS (project root is on local APFS volume `/System/Volumes/Data`; only the unrelated Telegram Desktop volume appeared in `mount` output)

## Anchor 2 Compliance

- Body text egress: **0 bytes** (verified — only metadata/URL passed through WebFetch/WebSearch; all PDFs/XML downloaded via `curl -sSL --max-time 120 -o <local-path> <url>` directly to local disk)
- No corpus body was ever sent to any LLM, search service, or external API.

## Recovery Hints (for user follow-up)

| Issue | Recovery option |
|---|---|
| Items #11/#12/#13 ABSTAINED — M4Q sub-sections not separately published | (a) Accept that the corpus is complete: ICH-M4Q.pdf contains all three sub-sections; index entries already point to the correct file with section anchors. (b) If the workflow downstream genuinely requires three separate physical PDFs, derive them by extracting page ranges from ICH-M4Q.pdf using a PDF tool (would require `pip3 install pypdf` or installing `mutool` via Homebrew — both currently blocked by sandbox policy). (c) Revise the user-asserted seed matrix from 13 → 10 effective seeds (matches the original corpus-loader.md's 11-seed example after collapsing M4Q to 1 entry). |
| PyMuPDF unavailable → digital-vs-scanned check skipped | If digital-vs-scanned verification is later required: install PyMuPDF in a separate manually-approved session (`pip3 install pymupdf`) and re-run only Task Protocol step 4 against the existing files. All 11 PDFs have proper `%PDF-1.4`–`%PDF-1.7` headers and substantive byte sizes (96 KB–1.14 MB), indicating they are not blank scans. ICH/EMA do not publish scanned-image PDFs of these guidelines as a matter of policy, so the residual risk is low. |
| No published SHA-256 from sources | Treat the local-canonical hashes recorded in index.yaml as the authoritative reference for any future re-download integrity check. |

## Closing assessment

**Step 3 status: FAILED-PARTIAL with structural caveat → Step 3 round 3 user decision: substantive interpretation → PASS (10/10).**

- **Quality-absolutism honest report**: 10 of 13 seed slots covered by separately-downloaded primary-source files. 3 of 13 slots (M4Q sub-sections) abstained because the user-asserted matrix expects 4 separate ICH M4Q PDFs but ICH publishes only 1.
- **All 10 successful slots are at full anchor-2 / D-4 compliance**, with byte-verified PDF/XML headers and locally-computed SHA-256 hashes.
- **No fabrication**: no checksums invented, no URLs guessed, no scraping past JS-rendered landing pages, no `pip install` attempted.

## Step 3 Round 3 — User Decision (M4Q Substantive Resolution)

> User natural-language assertion (round 3, captured in `.claude/pending-assertions.tmp.jsonl` as `§3.2-D2-M4Q-decision`): **"(권장) substantive 해석 — 13건 → 10건 재조정"**.

**Resolution applied**:
- Seed matrix collapsed from 13 → **10 effective seeds** (R&D 3 + Pilot 4 + GMP 2 + RA-CMC 1).
- `index.yaml` rewritten: 13 records → **10 records**. The 3 prior `abstain_status: section_only` entries (ICH-M4Q-3.2.S/3.2.P/3.2.R) are collapsed into the single `ICH-M4Q` record's new `internal_sections` array — section anchors preserved for downstream Step 12 first-question bootstrap retrieval, no information lost.
- Receipt §3.2 D-2 updated: 13 items → **10 items**. Receipt §3 total updated: 49 → **46 recommendations**.
- All renumbering propagated: §3.3 (21-32 → 18-29), §3.4 (33-49 → 30-46).

**Final Step 3 status**: **PASS (10/10 substantive)**. All four areas covered by authoritative tier-1 sources. No abstain slots remain. Anchor 2 + 3b + D-4 hierarchy compliance unchanged. Honest limitations (PyMuPDF unavailable, no published SHA-256, eCFR date quirk) carried forward as round-05+ trigger candidates.
