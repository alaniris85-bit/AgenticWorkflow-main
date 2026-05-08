---
type: distilled
round: round-04
created: 2026-04-28
source-raw: raw/teammate-5-public-data-source-connector.md
distillation-method: "원문의 결론·표·Top-N만 추출, 새로운 종합 없음"
distilled-by: claude-opus-4-7
local-execution-conflict: true
local-execution-note: "USP-NF / Ph.Eur EDQM은 LOCAL-BLOCKED (페이월 + redistribution 금지). 사용자 라이선스 좌석 보유 여부에 따라 user-supplied PDF 우회 가능."
cli-subscription-compliance: n/a
---

# T5 Summary — Public Data Source Connector

## 핵심 발견 6가지

1. **인용 인프라 ~70% 코퍼스에 강함**: eCFR, EUR-Lex, ICH, EMA EPAR, EudraLex, FDA Guidance, PubMed, ClinicalTrials.gov 모두 stable deep-link + `#page=N` 작동.
2. **2개 hard blocker**: USP-NF (paywalled), Ph.Eur. (2025-06부터 online-only 구독). user-supplied PDF가 first-class input 필요.
3. **Wayback Machine = 인용 보험 정책**: 모든 cited live URL을 retrieval 시점에 SPN 동기 호출로 영구 동결, SOT manifest에 wayback URL 페어 저장.
4. **로컬 캐시 fully achievable on Mac**: ~30–80 GB (Title-21 + EudraLex + ICH + FDA guidance + EMA EPAR vaccine subset).
5. **한국어 소스 추가 엔지니어링 필요**: encoding (CP949), hwp 파일, session state, CAPTCHA. `data.mfds.go.kr` OpenAPI 우회 (정형 데이터).
6. **`#page=N` 보편 지원**: browsers/Preview/Skim/Acrobat. public URL `…pdf#page=N` + 로컬 `skim://{abs-path}.pdf#page=N` 페어.

## Top 5 인용 Deep-Link 승자

1. **eCFR** — `ecfr.gov/current/title-21/.../section-211.22` (paragraph 단위까지). 골드 스탠다드.
2. **EUR-Lex CELEX** — `legal-content/EN/TXT/?uri=CELEX:32001L0083`. 영구·canonical. `format=PDF` 옵션으로 PDF deep-link.
3. **ICH database** — `database.ich.org/sites/default/files/{guideline}.pdf#page=N`. filename에 revision (R1/R2) 박제.
4. **PubMed/PMC** — `pubmed.ncbi.nlm.nih.gov/{PMID}/`. 영구 식별자.
5. **Wayback Machine** — `web.archive.org/web/{timestamp}/{url}`. 인용 보험.

## Top 5 인용 통증점

1. **USP-NF Online** — paywalled, session-bound URL, 공개 deep-link 없음. Workaround: user-supplied PDF + Skim 로컬 deep-link.
2. **Ph. Eur. (EDQM)** — 2025-06부터 online-only 구독. 라이선스 redistribution 금지.
3. **MFDS Korean portals** — POST/session, encoding mix, hwp, CAPTCHA. 수동 mirror.
4. **PIC/S 회원 전용 annexes** — `docview/{id}` 불투명. title→id 매핑 필요.
5. **News paywalls (Endpoints, STAT+)** — 전문 로그인 필요. metadata + URL + access timestamp만 캐시.

## 29개 소스 매트릭스 — 분류 요약

**A. US 규제 primary (5)**: openFDA(CC0, LOCAL-OK), eCFR(Public domain, LOCAL-OK), Regulations.gov(api.data.gov key, LOCAL-OK), FDA Guidance portal(scrape, LOCAL-PARTIAL), Drugs@FDA(scrape, LOCAL-PARTIAL).

**B. EU 규제 primary (4)**: EMA EPAR(scrape, LOCAL-OK), EUR-Lex(SPARQL, LOCAL-OK), EudraLex Vol 4(LOCAL-OK), EMA Open Data(CC-BY 4.0, LOCAL-OK).

**C. Korea 규제 (3)**: data.mfds.go.kr OpenAPI(KOGL Type 1, LOCAL-OK), nedrug.mfds.go.kr(scrape+CAPTCHA, LOCAL-PARTIAL), MFDS portal notices(LOCAL-PARTIAL).

**D. International standards (3)**: ICH (attribution, LOCAL-OK), PIC/S (copyright, LOCAL-PARTIAL), WHO TRS/PQ (CC-BY-NC-SA 3.0 IGO, LOCAL-OK).

**E. Pharmacopoeias (3)**: USP-NF Online (LOCAL-BLOCKED), Ph.Eur EDQM (LOCAL-BLOCKED), JP English (free PDF, LOCAL-OK).

**F. 산업 트렌드 (9)**: PubMed eutils(LOCAL-OK 무료 키), ClinicalTrials.gov v2(LOCAL-OK 키 불필요), Endpoints (freemium, LOCAL-PARTIAL), FierceBiotech RSS (LOCAL-PARTIAL), STAT (freemium, LOCAL-PARTIAL), PubChem (LOCAL-OK), ChEMBL (CC-BY-SA 3.0, LOCAL-OK), DrugBank (Open Data CC0/Full CC-BY-NC, LOCAL-PARTIAL), Wayback (LOCAL-OK).

**G. Korean industry (2)**: BRIC (copyright, LOCAL-PARTIAL), BioSpectator/HitNews (RSS where present, LOCAL-PARTIAL).

## 권장 로컬 캐시 아키텍처

```
~/.bio_qa_cache/
├── manifest.sqlite            ← url, sha256, fetched_at, license_tag, wayback_url
├── ecfr/title-21/{part}/{section}.xml/.html
├── openfda/{endpoint}/{YYYYMM}.jsonl.gz
├── fda-guidance/{media_id}__{slug}.pdf
├── ema-epar/{EMEA-H-C-num}/epar.pdf
├── eudralex/vol4/{annex_n}__{rev_date}.pdf
├── eurlex/{CELEX}.html + .pdf
├── ich/{Q9-R1__2021-11-18}.pdf  ← filename = canonical citation key
├── pics/{PE-009-17}/{part,intro,annex}.pdf
├── who/trs/{volume}__{year}.pdf
├── pubmed/{PMID}.json + {PMC_id}.xml
├── clintrials/{NCT_id}.json
├── mfds/data-portal/{dataset_id}__{YYYYMMDD}.{json,csv}
├── wayback/{sha1(orig_url)}.txt
└── index/citations.duckdb
```

**갱신 주기**: openFDA weekly · eCFR/EudraLex/EPAR monthly · ICH/PIC/S/WHO quarterly · pharmacopoeias on-demand (user-supplied) · news headlines daily (RSS).

**라이선스 자동 전파**: 모든 답변 footer에 cited 소스의 license_tag 표시 (CC0/CC-BY/CC-BY-NC-SA/proprietary/user-supplied).

## PRD 반영 포인트 (raw §6, 12개 매핑)

§Domain Coverage R&D QA → PubMed + ClinicalTrials.gov + ICH E + FDA Guidance(clinical) + EMA EPAR(clinical) + PubChem/ChEMBL
§Domain Coverage Pilot/Tech Transfer → ICH Q-series (Q8-Q14) + EudraLex Vol 4 Part II + FDA Process Validation
§Domain Coverage GMP QA → 21 CFR 210/211/600/610 + EudraLex Annexes 1/11/15/17 + PIC/S PE 009-17 + WHO TRS GMP + MFDS GMP 고시
§Domain Coverage RA CMC → ICH M4Q, Q1A-Q7 + Drugs@FDA + EMA EPAR Module 3 + 의약품안전나라
§Citation Engine — Hyperlink Spec → Top 5 winners
§Citation Engine — PDF Deep-Link → 모든 PDF 소스 + Skim mirror
§Local-First Execution Manifest → 캐시 아키텍처 (LOCAL-OK/PARTIAL/BLOCKED)
§Korean-language Coverage → MFDS data portal + nedrug + notices + BRIC/BioSpectator + JP English
§Industry Pulse → Endpoints/Fierce/STAT (RSS, metadata-only) + EPAR dataset trends + CT.gov pipeline
§Evidence Freezing → Wayback SPN + manifest sha256 (시스템 #1 목적의 방어)
§Paywall Disclosure UX → USP-NF/Ph.Eur 신호
§License Compliance Layer → footer 자동 전파

**source-raw 역참조**: `raw/teammate-5-public-data-source-connector.md`
