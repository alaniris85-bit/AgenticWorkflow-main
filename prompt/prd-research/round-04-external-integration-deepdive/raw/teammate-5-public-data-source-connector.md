---
type: raw
round: round-04
created: 2026-04-28
teammate-id: 5
teammate-role: public-data-source-connector
agent-id: a285e2a92395ab2ea  # 재실행 후 정상 출력 (1차 launch는 a8651b7e9794d5d7a, 레이트리밋)
assumption-axis: "외부 연동 — 공공 데이터 소스 (29 소스 매트릭스, 인용 deep-link 우선)"
original-prompt-ref: 00-context/teammate-config.md#teammate-5
sources-count: 38
local-execution-conflict: true
local-execution-note: "USP-NF Online / Ph.Eur EDQM (paywalled, online-only)는 LOCAL-BLOCKED 명시. 사용자 약전 라이선스 좌석 보유 여부에 따라 부분 우회 가능."
local-execution-tag-counts: { ok: 17, partial: 9, blocked: 3 }
cli-subscription-compliance: n/a  # 공공 데이터 소스 axis — LLM 호출 안함
retry-incident: true
retry-note: "1차 launch (agent a8651b7e9794d5d7a) 150589ms·29 tool 사용 후 레이트리밋(asia/seoul 02:40 reset)으로 'You've hit your limit' 출력. 2026-04-28 재실행 (agent a285e2a92395ab2ea·46 tool)으로 정상 출력 확보."
---

# Teammate 5: Public Data Source Connector — Investigation Report

## 1. Master Source Table (~25 sources)

Legend: **Auth** = none/key/OAuth/paid/scrape · **Citation** = stable per-page deep-link feasibility · **LOCAL** = LOCAL-OK / LOCAL-PARTIAL / LOCAL-BLOCKED

### A. Regulatory Primary — US

| # | Source | Endpoint | Auth | Rate limit | Citation deep-link pattern | LOCAL | Cache strategy | Failure mode |
|---|--------|----------|------|------------|---------------------------|-------|----------------|--------------|
| 1 | **openFDA API** | `https://api.fda.gov/{drug,device,food}/{event,label,recall,enforcement}.json` | Free key (recommended) | No-key: 240/min/IP, 1,000/day. Keyed: 240/min, 120,000/day | Records reference NDA/BLA → derive Drugs@FDA URL; openFDA itself returns JSON, not page-anchored. Pair with eCFR/Drugs@FDA for citation. | **LOCAL-OK** | CC0 1.0 — full mirror legal. Cache JSON locally with SHA-256, refresh weekly via incremental `_meta.last_updated`. | API timeout, schema drift between releases |
| 2 | **eCFR API + deep-links** | `https://www.ecfr.gov/api/...` (versioner v1, search v1, admin v1, structure v1) | None | Not advertised; bulk XML via GPO | **EXCELLENT**: `https://www.ecfr.gov/current/title-21/chapter-I/subchapter-C/part-211/subpart-B/section-211.22` — fully addressable down to paragraph level. XML bulk allows page-anchor synthesis. | **LOCAL-OK** | Public domain (US gov). Mirror Title 21 XML monthly; build local section index keyed by canonical `21 CFR 211.22(a)`. | Rare 302 to `unblock.federalregister.gov` from non-residential IPs |
| 3 | **Regulations.gov v4 API** | `https://api.regulations.gov/v4/{documents,comments,dockets}` | `X-Api-Key` from api.data.gov | Default 1,000/hr; Comments endpoint: 50/min, 500/hr | Stable: `https://www.regulations.gov/document/{documentId}` | **LOCAL-OK** | Public data; cache document metadata + attachments with hash; attachments may be PDFs (apply `#page=N`). | Throttling on bulk pulls, quarterly key audit |
| 4 | **FDA Guidance Documents portal** | `https://www.fda.gov/regulatory-information/search-fda-guidance-documents` | Scrape (no API) | Implicit — be polite | Each guidance has fda.gov/media/{id}/download stable PDF URL. Page anchor via `#page=N` on PDF. | **LOCAL-PARTIAL** | Public domain; mirror PDFs with original media-id filenames + SHA-256. Refresh via Atom of "What's New". | HTML scraping breakage; some PDFs are flat scans (no text layer → OCR needed) |
| 5 | **Drugs@FDA** | `https://www.accessdata.fda.gov/scripts/cder/daf/` (HTML) + `https://www.accessdata.fda.gov/drugsatfda_docs/...pdf` | Scrape | Implicit | **GOOD**: approval letters at predictable path `/drugsatfda_docs/appletter/{YYYY}/{NDA}Orig1s{suppl}ltr.pdf`; reviews under `/nda/{YYYY}/...`. PDF `#page=N`. | **LOCAL-PARTIAL** | Public domain; mirror by NDA/BLA number; OCR scanned reviews. | Inconsistent legacy paths pre-2010 |

### B. Regulatory Primary — EU

| # | Source | Endpoint | Auth | Rate limit | Citation deep-link pattern | LOCAL | Cache strategy | Failure mode |
|---|--------|----------|------|------------|---------------------------|-------|----------------|--------------|
| 6 | **EMA EPARs** | `https://www.ema.europa.eu/en/medicines/...` + `https://www.ema.europa.eu/en/documents/assessment-report/{medicine}-epar-public-assessment-report_en.pdf` | Scrape (no public API) | Implicit | **GOOD**: per-product PDF URLs are stable; PDF `#page=N` works. EMA Open Data via `data.europa.eu/data/datasets/epar-human-medicines`. | **LOCAL-OK** | EU non-commercial reuse; mirror EPAR PDFs by EMEA/H/C/{number}. | URL pattern drift on rebrand events; some EPARs split across multiple PDFs |
| 7 | **EUR-Lex (CELEX)** | `https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:{number}` ; SPARQL endpoint at `https://publications.europa.eu/webapi/rdf/sparql` | None for HTML; SPARQL: none | Polite scraping | **EXCELLENT**: CELEX (e.g., `32001L0083` for Directive 2001/83/EC) → stable URL. Also `format=PDF` for canonical PDF. Article anchors via `#document` text fragments. | **LOCAL-OK** | EU reuse permitted with attribution; mirror CELEX corpus filtered to GxP/medicinal scope. | SPARQL throttling on heavy queries |
| 8 | **EudraLex Volume 4 (GMP)** | `https://health.ec.europa.eu/medicinal-products/eudralex/eudralex-volume-4_en` ; PDFs at `https://health.ec.europa.eu/system/files/{YYYY-MM}/vol4_{annex}_en.pdf` | None | Implicit | **GOOD**: stable per-Annex PDF URLs (e.g., `vol4_annex1_en.pdf`); `#page=N` works. | **LOCAL-OK** | EU non-commercial reuse; mirror all Annexes + main chapters; track revision dates. | Annex revisions overwrite filename → keep dated copies |
| 9 | **EMA Open Data** | `https://data.europa.eu/data/datasets/epar-human-medicines` | None | Per data.europa.eu | CSV/Excel datasets — citation by row + dataset DOI. | **LOCAL-OK** | Open licence (CC-BY 4.0 typical). Sync nightly. | Schema changes between dataset versions |

### C. Regulatory Primary — Korea

| # | Source | Endpoint | Auth | Rate limit | Citation deep-link pattern | LOCAL | Cache strategy | Failure mode |
|---|--------|----------|------|------------|---------------------------|-------|----------------|--------------|
| 10 | **MFDS data portal (식의약 데이터 포털)** | `https://data.mfds.go.kr/` (OpenAPI catalog) | Free key via 공공데이터포털 (`data.go.kr`) | Per-dataset (typically 10,000/day) | Dataset-specific; XML/JSON; cite by dataset ID + record ID | **LOCAL-OK** | KOGL Type 1 (free use w/ attribution); mirror DUR, drug overview, clinical trial datasets. | Korean-only field names; encoding (CP949 legacy) |
| 11 | **의약품안전나라 (nedrug.mfds.go.kr)** | `https://nedrug.mfds.go.kr/` | Scrape | Implicit | Item-level URLs (e.g., `/pbp/CCBBB01/getItemDetail?itemSeq={id}`) — stable but Korean UI. | **LOCAL-PARTIAL** | KOGL; mirror item detail pages + insert sheets (PDFs, `#page=N`). | Frequent UI changes; CAPTCHA on bulk |
| 12 | **MFDS main portal (notices, guidelines)** | `https://www.mfds.go.kr/` | Scrape | Implicit | Notice deep-links: `/brd/m_207/view.do?seq={id}` — stable but session-dependent on some pages. | **LOCAL-PARTIAL** | KOGL; mirror notices + 가이드라인 PDFs. | Some PDFs behind 한컴 hwp viewer |

### D. International Standards

| # | Source | Endpoint | Auth | Rate limit | Citation deep-link pattern | LOCAL | Cache strategy | Failure mode |
|---|--------|----------|------|------------|---------------------------|-------|----------------|--------------|
| 13 | **ICH guidelines** | `https://database.ich.org/sites/default/files/{Q,E,S,M}_*_Guideline*.pdf` | None (PDFs); database UI for searching | Implicit | **EXCELLENT**: stable per-version PDF URLs (e.g., `Q9_Guideline.pdf`, `ICH_Q9-R1_Document_Step2_Guideline_2021_1118.pdf`); `#page=N` works. | **LOCAL-OK** | ICH copyright but reproduction permitted with attribution. Mirror full Q/E/S/M corpus. | Filename patterns vary across revision steps |
| 14 | **PIC/S** | `https://picscheme.org/docview/{id}` | None for public; member login for restricted docs | Implicit | **MEDIUM**: docview IDs are stable but opaque; PIC/S maintains a public list mapping ID→title. PDF `#page=N` works. | **LOCAL-PARTIAL** | Copyright disclaimer on site — restrict redistribution; cache PDFs locally for own use only. | Some annexes member-only |
| 15 | **WHO TRS / Prequalification** | `https://www.who.int/publications/...` ; `https://extranet.who.int/prequal/` | None | Implicit | Stable per-publication URLs; PDF `#page=N`. PQ vaccine list via dedicated page. | **LOCAL-OK** | WHO CC BY-NC-SA 3.0 IGO typical; mirror with attribution; non-commercial only. | TRS volumes large (50–200 MB each) |

### E. Pharmacopoeias (paywalled)

| # | Source | Endpoint | Auth | Rate limit | Citation deep-link pattern | LOCAL | Cache strategy | Failure mode |
|---|--------|----------|------|------------|---------------------------|-------|----------------|--------------|
| 16 | **USP–NF Online** | `https://online.uspnf.com/uspnf` | Paid subscription | N/A | Per-monograph URL but session-bound; no public deep-link without auth. | **LOCAL-BLOCKED** for direct cache. **PARTIAL**: cache user's logged-in PDF exports for personal use. | Subscription license — no redistribution. | Hard paywall; user must self-supply |
| 17 | **Ph. Eur. (EDQM)** | `https://pheur.edqm.eu/home` | Paid (€650/yr individual) — online-only since Jun 2025; from Jan 2026 print discontinued | N/A | Monograph URL with session token. | **LOCAL-BLOCKED** | License prohibits redistribution. | Hard paywall |
| 18 | **JP (日本薬局方)** | `https://www.pmda.go.jp/english/rs-sb-std/standards-development/jp/0029.html` | Free PDF for English JP | Implicit | Per-chapter PDF URL stable; `#page=N` works. | **LOCAL-OK** for English JP | Free public PDF; mirror with version. | JP Korean translation not free |

### F. Industry Trend / Scientific

| # | Source | Endpoint | Auth | Rate limit | Citation deep-link pattern | LOCAL | Cache strategy | Failure mode |
|---|--------|----------|------|------------|---------------------------|-------|----------------|--------------|
| 19 | **PubMed E-utilities** | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/{esearch,efetch,esummary}.fcgi` | Free key (NCBI account) | No-key: 3/sec; keyed: 10/sec, higher on request | Stable: `https://pubmed.ncbi.nlm.nih.gov/{PMID}/`. PMC full-text: `https://www.ncbi.nlm.nih.gov/pmc/articles/PMC{id}/`. | **LOCAL-OK** | NLM allows local DB copy for heavy use; respect NCBI Disclaimer/Copyright. | 429s on bursty load without key |
| 20 | **ClinicalTrials.gov v2 API** | `https://clinicaltrials.gov/api/v2/studies` | None | ~50/min/IP (per NLM tech bulletin) | Stable: `https://clinicaltrials.gov/study/NCT{id}`. JSON/CSV responses. | **LOCAL-OK** | US gov public domain; mirror filtered cohort (vaccines/biologics). | Schema migrated Mar 2024 (v1 retired) |
| 21 | **Endpoints News** | `https://endpoints.news/` | Freemium (limited free articles, paid for full) | N/A | Article URLs stable; some content paywalled. RSS: `endpoints.news/feed/`. | **LOCAL-PARTIAL** | Copyright; cache only metadata + excerpts within fair use. | Paywall hits silently |
| 22 | **FierceBiotech / FiercePharma** | `https://www.fiercebiotech.com/`, `.fiercepharma.com` | Free (with RSS) | N/A | Article URLs stable; multiple RSS feeds available. | **LOCAL-PARTIAL** | Copyright; cache metadata + headlines. | Ad/tracking interference |
| 23 | **STAT News** | `https://www.statnews.com/` | Freemium / STAT+ paywall | N/A | Stable URLs; RSS at `/rss-feeds/`. | **LOCAL-PARTIAL** | Copyright; metadata-only. | STAT+ premium content blocked |
| 24 | **PubChem PUG-REST** | `https://pubchem.ncbi.nlm.nih.gov/rest/pug/...` | None | 5/sec, 400/min, 300 sec/min runtime | Stable: `https://pubchem.ncbi.nlm.nih.gov/compound/{CID}` | **LOCAL-OK** | Public domain (NCBI). | Burst throttling; no bulk endpoint |
| 25 | **ChEMBL REST** | `https://www.ebi.ac.uk/chembl/api/data/...` | None | EBI fair-use (no published hard cap; throttling on abuse) | Stable: `https://www.ebi.ac.uk/chembl/explore/compound/{CHEMBL_ID}` | **LOCAL-OK** | CC BY-SA 3.0; full DB dump available. | OWL/SDF dump multi-GB |
| 26 | **DrugBank** | `https://go.drugbank.com/` ; `https://docs.drugbank.com/` | Free academic license; commercial paid | Per license tier | Stable: `https://go.drugbank.com/drugs/{DBID}` | **LOCAL-PARTIAL** | Open Data subset CC0; full DB CC BY-NC 4.0 (academic). | Commercial use needs license |
| 27 | **Wayback Machine** | Availability JSON: `https://archive.org/wayback/available?url=...` ; SPN: `https://web.archive.org/save/{url}` (S3-keyed); CDX: `https://web.archive.org/cdx/search/cdx` | SPN requires keys (free); availability/CDX none | SPN ~10/min/account; CDX polite | **EXCELLENT** for evidence freezing: `https://web.archive.org/web/{YYYYMMDDhhmmss}/{url}` is permanent. | **LOCAL-OK** | Internet Archive ToS — preserve own snapshots; don't rehost mass. | SPN occasionally blocked by target's robots.txt |

### G. Korean industry

| # | Source | Endpoint | Auth | Citation | LOCAL |
|---|--------|----------|------|----------|-------|
| 28 | **BRIC** (bric.postech.ac.kr) | Scrape | None | Article-stable | LOCAL-PARTIAL (copyright) |
| 29 | **BioSpectator / HitNews / 청년의사** | RSS where present; else scrape | Freemium | Article-stable | LOCAL-PARTIAL |

---

## 2. Top 5 Citation Deep-Link Winners (stable per-page URLs)

1. **eCFR** — addressable down to `section-{n}` and `paragraph-{n}` in URL; bulk XML enables synthesizing exact paragraph anchors. Gold standard for US regulatory citation.
2. **EUR-Lex CELEX** — `legal-content/EN/TXT/?uri=CELEX:{id}` is canonical, permanent, and resolvable in one hop. Pair with `format=PDF` for `#page=N` deep-link.
3. **ICH database PDFs** — `https://database.ich.org/sites/default/files/{guideline}.pdf#page=N` works in every viewer; filename embeds revision (R1, R2) for version pinning.
4. **PubMed/PMC** — `pubmed.ncbi.nlm.nih.gov/{PMID}/` and `pmc/articles/PMC{id}/#page-{n}` (HTML section anchors). Permanent identifiers.
5. **Wayback Machine** — `web.archive.org/web/{timestamp}/{url}` is the *citation insurance policy*. Use SPN to freeze every cited URL at retrieval time, store the wayback URL alongside the live URL in the SOT.

## 3. Top 5 Citation Pain Points

1. **USP–NF Online** — paywalled, session-bound URLs; no stable public deep-link. Workaround: user-supplied PDF + Skim local deep-link.
2. **Ph. Eur. (EDQM)** — paywalled, online-only since Jun 2025; license forbids caching for redistribution.
3. **MFDS Korean portals** — pages exist but use POST/session state, encoding mixes, hwp files, occasional CAPTCHA. Manual mirror needed.
4. **PIC/S restricted annexes** — `docview/{id}` numbering opaque; some docs member-only. Need title→id lookup table.
5. **News paywalls (Endpoints, STAT+)** — full-text behind login. Cache only headline + excerpt + URL; cite by URL + access timestamp.

## 4. Recommended Local-Cache Architecture

**Layout** (under `~/.bio_qa_cache/`, gitignored, OS-local only):

```
~/.bio_qa_cache/
├── manifest.sqlite              ← SOT for cache: url, sha256, fetched_at, license_tag, wayback_url, page_count
├── ecfr/title-21/{part}/{section}.xml      (refresh: monthly; bulk XML from GPO)
├── ecfr/title-21/{part}/{section}.html     (rendered for offline view)
├── openfda/{endpoint}/{YYYYMM}.jsonl.gz    (refresh: weekly, _meta.last_updated incremental)
├── fda-guidance/{media_id}__{slug}.pdf     (refresh: monthly via "What's New" Atom)
├── drugsatfda/{NDA}/{suppl}/letter.pdf
├── ema-epar/{EMEA-H-C-num}/epar.pdf
├── eudralex/vol4/{annex_n}__{rev_date}.pdf
├── eurlex/{CELEX}.html + .pdf
├── ich/{Q9-R1__2021-11-18}.pdf             (filename = canonical citation key)
├── pics/{PE-009-17}/{part,intro,annex}.pdf
├── who/trs/{volume}__{year}.pdf
├── pubmed/{PMID}.json + {PMC_id}.xml
├── clintrials/{NCT_id}.json
├── mfds/data-portal/{dataset_id}__{YYYYMMDD}.{json,csv}
├── wayback/{sha1(orig_url)}.txt             (single-line: wayback URL)
└── index/citations.duckdb                   (full-text + page-anchor index)
```

**Mechanics**:
- **Integrity hash**: SHA-256 stored in `manifest.sqlite` for every artifact; verified on access.
- **Refresh schedule**: openFDA weekly · eCFR/EudraLex/EPAR monthly · ICH/PIC/S/WHO quarterly · pharmacopoeias on-demand (user-supplied) · news headlines daily (RSS).
- **Citation key generation**: every artifact gets a canonical citation key (e.g., `ICH-Q9-R1-2021-11-18`, `21CFR211.22(a)`, `EMA-H-C-001234-EPAR-2024-03-15`) used as PRD's primary citation token.
- **Wayback companion**: at fetch time, fire `https://web.archive.org/save/{url}` and record the resulting `web.archive.org/web/{ts}/{url}` next to the live URL. This survives source link rot.
- **Page anchor strategy**: for PDFs, pre-extract page count + per-page text into `citations.duckdb`; expose two URL forms — public `https://example.com/x.pdf#page=N` and local `skim://{absolute-path}.pdf#page=N` (Mac native deep-link via Skim).
- **Legality**:
  - Public domain (US gov, openFDA CC0, eCFR, Drugs@FDA, FDA guidance, ClinicalTrials.gov, PubChem, PubMed metadata): full mirror permitted.
  - EU reuse with attribution (EUR-Lex, EudraLex, EMA): mirror permitted, attribution stored in manifest.
  - WHO CC BY-NC-SA 3.0 IGO: mirror for non-commercial use; preserve license tag.
  - ICH: copyright but distribution permitted with attribution; cache OK for reference.
  - PIC/S: copyright disclaimer; cache for own use only, no rehosting.
  - DrugBank academic / ChEMBL CC-BY-SA: mirror with attribution.
  - **USP-NF, Ph.Eur.**: cache **forbidden**. User must supply own subscription PDFs; store under `~/.bio_qa_cache/user-supplied/` with explicit per-file ToS tag.
  - **News (Endpoints, STAT, Fierce)**: metadata + URL + retrieval timestamp only; quote no more than fair-use excerpts.
  - **MFDS / Korean portals**: KOGL Type 1 — mirror with attribution; respect personal-data redaction in DUR.

## 5. Compliance / ToS Notes (per source)

- **openFDA**: CC0 1.0 — "FDA waives all rights." Robots: API endpoint, no robots issue. Rate-circumvention triggers IP ban.
- **eCFR**: US gov public domain; bulk XML explicitly published by GPO for redistribution.
- **Regulations.gov**: API governed by api.data.gov ToS; key revocation if abused.
- **FDA fda.gov / accessdata.fda.gov**: public domain; respect robots.txt — block on `/scripts/` heavy crawl paths.
- **EMA**: EU Commission decision 2011/833/EU on reuse — non-commercial reuse permitted with attribution; note EMA-specific privacy redactions in clinical reports.
- **EUR-Lex**: free to reuse with source acknowledgement; CELEX-keyed citations preferred over URL-only.
- **EudraLex**: same EU reuse policy.
- **ICH**: copyright ICH; "permitted to reproduce, translate, and use…subject to attribution"; commercial republication needs permission.
- **PIC/S**: copyright disclaimer page lists allowed uses; cache for own consultation only.
- **WHO**: CC BY-NC-SA 3.0 IGO for most publications; commercial use requires permission.
- **MFDS / data.go.kr**: KOGL (Korea Open Government License) Type 1 — free use with attribution; do NOT redistribute personal data.
- **PubMed / NCBI**: NLM Disclaimer must be visible to users; free; bulk download via FTP recommended over API for >hundreds of records.
- **ClinicalTrials.gov**: US gov public domain.
- **PubChem**: NCBI public domain.
- **ChEMBL**: CC BY-SA 3.0; share-alike on derivatives.
- **DrugBank**: Open Data subset CC0; full data CC BY-NC 4.0 (academic) — commercial requires paid license.
- **Wayback**: Internet Archive ToS — saving and citing snapshots permitted; mass scraping of archive.org itself rate-limited.
- **News sites**: each has its own ToS. Endpoints/STAT/Fierce — RSS use OK, full-text scraping behind paywall is not. Store URL + headline + retrieval-time excerpt only.
- **Pharmacopoeias (USP, Ph.Eur., JP)**: USP/Ph.Eur. licenses prohibit redistribution and shared caching. JP English PDF is free.

## 6. PRD Reflection Points (which PRD section needs which source-list)

| PRD section | Required source-list | Rationale |
|-------------|---------------------|-----------|
| **§ Domain Coverage — R&D QA** | PubMed, ClinicalTrials.gov v2, ICH E-series (E6 GCP, E8, E9), FDA Guidance (clinical), EMA EPAR clinical sections, PubChem/ChEMBL for analytical | Early-phase QA needs literature + trial registry + clinical guidelines |
| **§ Domain Coverage — Pilot / Tech Transfer** | ICH Q-series (Q8, Q9, Q10, Q11, Q12, Q14), EudraLex Vol 4 Part II, FDA Process Validation guidance | Process design + validation + lifecycle |
| **§ Domain Coverage — GMP QA** | 21 CFR 210/211/600/610 (eCFR), EudraLex Vol 4 Annexes 1, 11, 15, 17, PIC/S PE 009-17, WHO TRS GMP annexes, MFDS GMP 고시 | Manufacturing compliance core |
| **§ Domain Coverage — RA CMC** | ICH M4Q, Q1A–Q7, Drugs@FDA approval packages, EMA EPARs (Module 3), MFDS 의약품안전나라 | Submission dossier specifics |
| **§ Citation Engine — Hyperlink Spec** | eCFR + EUR-Lex CELEX + ICH database + PubMed + ClinicalTrials.gov + Wayback | Five winners drive the canonical citation grammar |
| **§ Citation Engine — PDF Deep-Link** | FDA Guidance, Drugs@FDA, EMA EPAR PDFs, EudraLex PDFs, ICH PDFs, PIC/S PDFs, WHO TRS, JP English | All `#page=N` plus local Skim mirror |
| **§ Local-First Execution Manifest** | Cache architecture (§4 above) | LOCAL-OK / PARTIAL / BLOCKED tagging drives runtime fallback logic |
| **§ Korean-language Coverage** | MFDS data portal, 의약품안전나라, MFDS notices, BRIC/BioSpectator (RSS-only), JP English PDFs | Korea-domestic regulatory scope |
| **§ Industry Pulse / Trend Watch** | Endpoints, FierceBiotech, STAT, BioPharma Dive (RSS), data.europa.eu EPAR dataset trends, ClinicalTrials.gov pipeline | Non-regulatory situational awareness; metadata-only caching |
| **§ Evidence Freezing / Audit Trail** | Wayback Machine SPN + manifest.sqlite SHA-256 | Required to defend every citation against link rot — the system's #1 purpose |
| **§ Paywall Disclosure UX** | USP-NF, Ph.Eur. (LOCAL-BLOCKED) | UI must signal when an answer requires a source the user must supply |
| **§ License Compliance Layer** | All sources tagged in manifest; CC0/CC-BY/CC-BY-NC-SA/proprietary | Generated answers must propagate license to citation footer |

---

## Key Findings

- **Citation infrastructure is feasible and strong** for ~70% of the regulatory corpus: eCFR, EUR-Lex, ICH, EMA, EudraLex, FDA Guidance, PubMed, ClinicalTrials.gov all support stable deep-links, with `#page=N` working on every PDF source.
- **The two hard blockers** are USP-NF and Ph. Eur. — both moved to subscription-only online-only models (Ph.Eur. as of Jan 2026). Architecture must accept user-supplied PDFs as a first-class input.
- **Wayback Machine is the critical insurance layer** — every cited live URL should be paired with a Save Page Now snapshot at retrieval time, stored in the SOT manifest.
- **Local cache is fully achievable on Mac** (LOCAL-OK for all primary regulatory sources) — combined size estimate ~30–80 GB for full Title-21 + EudraLex + ICH + FDA guidance + EMA EPAR vaccine subset.
- **Korean sources need extra engineering** — encoding, hwp files, session state, CAPTCHA — but `data.mfds.go.kr` OpenAPI route avoids most of this for structured data.
- **The `#page=N` PDF anchor is universally supported** by browsers/Preview/Skim/Acrobat; pair public URL `…pdf#page=N` with local Skim deep-link `skim://{abs-path}.pdf#page=N` for offline citation viewing.

Sources:
- [openFDA Authentication](https://open.fda.gov/apis/authentication/)
- [openFDA License (CC0)](https://open.fda.gov/license/)
- [openFDA Terms](https://open.fda.gov/terms/)
- [eCFR Developer Resources](https://www.ecfr.gov/reader-aids/ecfr-developer-resources)
- [eCFR API Documentation](https://www.ecfr.gov/developers/documentation/api/v1)
- [eCFR 21 CFR Part 211 (deep-link example)](https://www.ecfr.gov/current/title-21/chapter-I/subchapter-C/part-211)
- [Regulations.gov v4 API](https://open.gsa.gov/api/regulationsgov/)
- [FDA Guidance Documents Search](https://www.fda.gov/regulatory-information/search-fda-guidance-documents)
- [Drugs@FDA](https://www.accessdata.fda.gov/scripts/cder/daf/)
- [EMA EPAR background](https://www.ema.europa.eu/en/medicines/what-we-publish-medicines-when/european-public-assessment-reports-background-context)
- [EMA EPAR dataset on data.europa.eu](https://data.europa.eu/data/datasets/epar-human-medicines)
- [EUR-Lex CELEX number guide](https://eur-lex.europa.eu/content/help/eurlex-content/celex-number.html)
- [EudraLex Volume 4](https://health.ec.europa.eu/medicinal-products/eudralex/eudralex-volume-4_en)
- [ICH Guidelines portal](https://www.ich.org/page/ich-guidelines)
- [ICH Q9 PDF (deep-link example)](https://database.ich.org/sites/default/files/Q9_Guideline.pdf)
- [PIC/S Publications](https://picscheme.org/en/publications)
- [PIC/S PE 009 docview example](https://picscheme.org/docview/6605)
- [PubMed E-utilities Quick Start (NBK25497)](https://www.ncbi.nlm.nih.gov/books/NBK25497/)
- [ClinicalTrials.gov v2 API](https://clinicaltrials.gov/data-api/api)
- [ClinicalTrials.gov v2 API Tech Bulletin](https://www.nlm.nih.gov/pubs/techbull/ma24/ma24_clinicaltrials_api.html)
- [WHO Prequalification](https://extranet.who.int/prequal/)
- [WHO TRS](https://www.who.int/publications/journals/who-technical-report-series)
- [PubChem PUG-REST](https://pubchem.ncbi.nlm.nih.gov/docs/pug-rest)
- [ChEMBL API docs](https://www.ebi.ac.uk/chembl/api/data/docs)
- [DrugBank Academic License](https://go.drugbank.com/academic_research)
- [DrugBank Terms of Service](https://trust.drugbank.com/drugbank-trust-center/drugbank-terms-of-service)
- [Wayback Machine API help](https://archive.org/help/wayback_api.php)
- [PDF Fragment Identifiers (PDF Association)](https://pdfa.org/pdf-fragment-identifiers/)
- [Adobe — link to PDF page](https://helpx.adobe.com/acrobat/kb/link-html-pdf-page-acrobat.html)
- [Skim Interaction wiki](https://sourceforge.net/p/skim-app/wiki/Interaction_with_Skim/)
- [MFDS data portal (식의약 데이터 포털)](https://data.mfds.go.kr/)
- [의약품안전나라 nedrug.mfds.go.kr](https://nedrug.mfds.go.kr/)
- [공공데이터포털 MFDS datasets](https://www.data.go.kr/dataset/15020626/openapi.do)
- [EDQM Ph.Eur. online-only announcement](https://www.edqm.eu/en/-/a-new-era-for-the-european-pharmacopoeia-online-only-format-from-june-2025)
- [USP-NF Online](https://www.uspnf.com/)
- [Endpoints News](https://endpoints.news/)
- [FierceBiotech RSS](https://www.fiercebiotech.com/fiercebiotechcom/rss-feeds)
- [STAT News RSS](https://www.statnews.com/rss-feeds/)
