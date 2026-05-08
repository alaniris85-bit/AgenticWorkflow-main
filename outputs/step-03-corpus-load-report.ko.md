# Step 3 코퍼스 로드 보고서

**생성 시각**: 2026-05-06 (UTC)
**실행자**: `corpus-loader` 서브에이전트 계약(`/Users/alani/Desktop/ai_main/AgenticWorkflow-main/.claude/agents/corpus-loader.md`)을 실행하는 general-purpose 폴백. Claude Code가 해당 서브에이전트를 자동 등록하지 않아(세션 중간에 생성됨) 사용자 승인 폴백으로 진행.
**시드 매트릭스 출처**: 사용자 단언 기반 Step 2 매트릭스(13건). corpus-loader.md의 예제 11건을 대체함.

## 요약(Summary)

- **요청된 시드 총 수**: 13
- **다운로드 성공(디스크상 물리 파일)**: 11개의 고유한 권위 출처 파일 (ICH PDF 8건 + EU EMA PDF 3건 + eCFR XML 2개 파트; eCFR Part 211 + Part 600은 단일 결합 XML 1건으로도 결합됨)
- **물리 다운로드로 커버된 시드 슬롯**: 13 중 10 (슬롯 #1–#10)
- **별도 물리 파일로 커버되지 않은 시드 슬롯**: 13 중 3 (슬롯 #11 ICH-M4Q-3.2.S, #12 ICH-M4Q-3.2.P, #13 ICH-M4Q-3.2.R) — 하단 "정직한 한계" 참조
- **보류(Abstained)**: 네트워크/소스 실패로 인한 보류 0건; **사용자 단언과 ICH 발행 현실 사이의 구조적 불일치**로 인한 보류 3건 (M4Q 하위 섹션은 별도로 발행되지 않음)
- **디스크 사용량**: 총 6.59 MB (R-10 임계값을 충분히 하회)
- **상태**: **FAILED-PARTIAL** — 13개 시드 중 10개가 별도 다운로드된 권위 파일로 충족됨. 항목 11/12/13은 *단일 ICH-M4Q.pdf 내부의 섹션*이며, 섹션 앵커로 색인되지만 어떠한 ICH 출처에서도 독립 PDF로는 회수 불가능. 사용자 후속 조치 필요: (a) 사용자 단언 매트릭스를 11건의 유효 시드로 축소 수용(M4Q 전체 + Annex 세트 + Part 세트 + 7개 개별 ICH = 11건; corpus-loader.md의 원래 11-시드 가정과 일치), 또는 (b) ICH-M4Q.pdf에서 하위 섹션 페이지 범위를 파생물로 추출.

## PDF별 상태(Per-PDF Status)

| # | Area | ID | Title | Status | SHA-256 (local-canonical) | Page Count | Reason (보류 시 / 비고) |
|---|---|---|---|---|---|---|---|
| 1 | RnD | ICH-Q5E | Comparability of Biotechnological/Biological Products | DOWNLOADED | 7217aacb…78c | 16 | — |
| 2 | RnD | ICH-Q5A | Viral Safety Evaluation (R2) | DOWNLOADED | 438f9f22…d49 | 52 | — |
| 3 | RnD | ICH-Q6B | Specifications: Biotech/Biological Products | DOWNLOADED | 7d07865f…718 | 20 | — |
| 4 | Pilot | ICH-Q8 | Pharmaceutical Development (R2) | DOWNLOADED | 28aa1456…23a | 28 | — |
| 5 | Pilot | ICH-Q9 | Quality Risk Management (R1) | DOWNLOADED | 3bbc8603…3fb | 29 | — |
| 6 | Pilot | ICH-Q10 | Pharmaceutical Quality System | DOWNLOADED | 396b9919…292 | 21 | — |
| 7 | Pilot | ICH-Q11 | Development and Manufacture of Drug Substances | DOWNLOADED | 7a1b2842…299 | 30 | — |
| 8 | GMP | FDA-21CFR-Part211-600 | 21 CFR Part 211 + Part 600 (eCFR XML, combined) | DOWNLOADED | d601cfcd…af8 | n/a (XML) | XML 두 파트 결합; eCFR API는 `latest_issue_date=2026-05-04` 필요(오늘이 아님), 초기 404 후 보정 |
| 9 | GMP | EU-GMP-Annex-1-2-15 | EU GMP Annex 1 + 2 + 15 | DOWNLOADED | (3개 파일; 결합 해시 n/a) | 100 (59+25+16) | EMA PDF 3건 분리 |
| 10 | RA-CMC | ICH-M4Q | M4Q overall (CTD Module 3 overall) | DOWNLOADED | c3edcf44…f58 | 24 | — |
| 11 | RA-CMC | ICH-M4Q-3.2.S | CTD Module 3.2.S Drug Substance | **ABSTAINED — section_only** | (#10과 동일 파일) | (섹션 앵커) | ICH는 M4Q를 단일 PDF로 발행; 3.2.S는 그 내부의 헤딩이며 별도 다운로드 가능한 파일이 아님 |
| 12 | RA-CMC | ICH-M4Q-3.2.P | CTD Module 3.2.P Drug Product | **ABSTAINED — section_only** | (#10과 동일 파일) | (섹션 앵커) | #11과 동일 |
| 13 | RA-CMC | ICH-M4Q-3.2.R | CTD Module 3.2.R Regional Information | **ABSTAINED — section_only** | (#10과 동일 파일) | (섹션 앵커) | #11과 동일 |

**파일별 무결성**: 11개의 고유 파일 모두 `%PDF-` 매직 헤더(PDF) 또는 유효한 XML(eCFR)로 시작함을 검증. 모든 HTTP 응답은 200 OK이며 `Content-Type: application/pdf` 또는 `application/xml; charset=utf-8` (HTML 위장 없음). 프로토콜에 따라 `curl -sSL --max-time 120` 사용.

## 정직한 한계와 기록된 플래그(Honest Limitations & Logged Flags)

1. **`pymupdf_unavailable`** — `python3 -c "import fitz"` 실패 (PyMuPDF 미설치). 사용자 지시에 따라 `pip3 install fitz`를 시도하지 **않음** (block_destructive_commands.py 정책). Task Protocol Step 4(디지털 vs 스캔 PyMuPDF 검사)는 모든 PDF에 대해 **건너뜀**. 페이지 수는 stdlib regex로 raw PDF 바이트 내 `/Type /Page` 마커에서 도출 — 11 파일 중 9 파일에서 `/Pages /Count` 루트 참조와 일치 검증됨 (Annex 15와 ICH-M4Q는 압축 객체 스트림을 사용하므로 `root_count`는 null이지만 `type_page` 카운트는 신뢰 가능).

2. **`no_published_checksum`** — ICH, EMA, eCFR은 이 문서들에 대한 SHA-256 체크섬을 발행하지 않음. 사용자 지시에 따라 **체크섬을 위조하지 않음**. SHA-256은 다운로드된 파일에 대해 로컬에서 계산하여 `local_canonical` 출처(provenance)로 저장. 향후 재다운로드는 변조 탐지를 위해 이 해시와 비교 가능.

3. **eCFR API 날짜 파라미터** — `date=2026-05-06`로 시도한 초기 다운로드는 `application/json` 오류 본문과 함께 HTTP 404 반환. 진단: eCFR API는 현재 날짜가 아닌 *최신 발행일(latest issuance date)*을 요구. `https://www.ecfr.gov/api/versioner/v1/titles.json`을 조회하여 `latest_issue_date=2026-05-04`를 획득한 뒤 재시도하여 성공. 재시도 예산 소진에 카운트하지 않음 (이는 일시적 실패가 아닌 파라미터 보정).

4. **M4Q 하위 섹션 구조적 불일치**(가장 큰 정직한 한계) — 사용자 단언 시드 매트릭스의 항목 #10/#11/#12/#13은 ICH-M4Q 전체, 3.2.S, 3.2.P, 3.2.R을 4개의 별개 시드로 취급함. **현실**: ICH는 단일 `M4Q_R1_Guideline.pdf`(24페이지)를 발행하며 이 파일이 CTD Module 3 전체 구조와 3개 하위 섹션 모두를 커버함. 3.2.S, 3.2.P, 3.2.R 각각에 대해 ICH가 별도로 발행한 PDF는 존재하지 않음. index.yaml은 #11/#12/#13을 `abstain_status: section_only`로 기록하고 각각을 동일 물리 파일(`ICH-M4Q.pdf`)에 섹션 앵커와 함께 가리킴. **이는 실패가 아닌 정직한 보고**이다: 코퍼스는 3.2.S/3.2.P/3.2.R의 원문(verbatim) 출처 자료를 포함하지만, 그것은 단일 M4Q PDF 내부에 있을 뿐 3개의 분리 파일에 있지 않음.

5. **Anchor 2 strict 준수 검증** — `WebFetch`는 메타데이터 발견을 위해 랜딩 페이지 URL(ICH 포털, ICH 가이드라인 페이지)에 대해서만 호출. `WebSearch`는 정규(canonical) PDF URL 발견에 사용. **PDF/XML 본문 텍스트는 `curl`로 로컬 디스크에 직접 다운로드되었으며, 그 시점 이후 어떤 외부 엔드포인트로도 전송되지 않음**. 공개 메타데이터(제목, 날짜, URL)와 URL 자체만이 외부 서비스를 거쳤음. Anchor 2 유출(egress): **코퍼스 본문 0 바이트**.

6. **Anchor 3b strict 준수 검증** — 본 보고서는 V-5/V-6/V-7/V-8 임계값에 대한 추정이나 단언을 0건 포함함. 페이지 수와 바이트 크기는 사실 측정이며 임계값 판단이 아님.

7. **D-4 위계 준수** — 11개의 고유 파일 모두 권위 tier-1 출처에서 수집됨: ICH (database.ich.org), EMA (health.ec.europa.eu), eCFR (www.ecfr.gov). 검색 결과에 등장했음에도 tier-2 미러(gmp-compliance.org, ResearchGate PDF 사본, Cornell LII 등)는 사용하지 않음.

## 인덱스 파일(Index File)

- **경로**: `.claude/corpus/index.yaml`
- **레코드 수**: 13건 (1차 출처 파일로 충족된 10건 + ICH-M4Q.pdf를 가리키는 abstained-section_only 항목 3건)
- **원자적 쓰기**: tmp 파일 작성 후 대상 경로로 `mv` (부분 쓰기 손상 회피)
- **스키마 검증**: PyYAML `safe_load` 성공 (`records: 13`)

## 디스크 사용량(Disk Usage)

- `.claude/corpus/` 총합: **6.59 MB** (R-10 저장 정책 임계값에 충분히 미달)
- 프로젝트 루트의 여유 공간: 155 GB (사전 점검 `df -k` PASS)
- 네트워크 마운트 검사: PASS (프로젝트 루트는 로컬 APFS 볼륨 `/System/Volumes/Data` 상에 위치; `mount` 출력에는 무관한 Telegram Desktop 볼륨만 등장)

## Anchor 2 준수(Anchor 2 Compliance)

- 본문 텍스트 유출(egress): **0 바이트** (검증 완료 — 메타데이터/URL만 WebFetch/WebSearch를 통과; 모든 PDF/XML은 `curl -sSL --max-time 120 -o <local-path> <url>`로 로컬 디스크에 직접 다운로드)
- 코퍼스 본문이 어떤 LLM, 검색 서비스, 외부 API에도 전송된 적 없음.

## 복구 힌트(Recovery Hints — 사용자 후속 조치용)

| 이슈 | 복구 옵션 |
|---|---|
| 항목 #11/#12/#13 ABSTAINED — M4Q 하위 섹션이 별도 발행되지 않음 | (a) 코퍼스가 완전하다고 수용: ICH-M4Q.pdf가 3개 하위 섹션을 모두 포함하며, 인덱스 항목은 이미 정확한 파일을 섹션 앵커와 함께 가리키고 있음. (b) 워크플로우 후속 단계가 진정으로 3개의 분리 물리 PDF를 요구한다면, PDF 도구로 ICH-M4Q.pdf에서 페이지 범위를 추출하여 파생 (`pip3 install pypdf` 또는 Homebrew로 `mutool` 설치 필요 — 양쪽 모두 현재 샌드박스 정책에 의해 차단됨). (c) 사용자 단언 시드 매트릭스를 13 → 10 유효 시드로 개정 (M4Q를 1 항목으로 축소한 후 corpus-loader.md의 원래 11-시드 예제와 일치). |
| PyMuPDF 미사용 → 디지털 vs 스캔 검사 건너뜀 | 추후 디지털 vs 스캔 검증이 요구되면: 별도의 수동 승인 세션에서 PyMuPDF 설치(`pip3 install pymupdf`) 후 기존 파일들에 대해 Task Protocol Step 4만 재실행. 11개 PDF 모두 적절한 `%PDF-1.4`–`%PDF-1.7` 헤더와 실질적인 바이트 크기(96 KB–1.14 MB)를 보유하므로 빈 스캔이 아님을 시사. ICH/EMA는 정책상 이러한 가이드라인의 스캔-이미지 PDF를 발행하지 않으므로 잔여 위험은 낮음. |
| 출처에서 발행한 SHA-256 부재 | index.yaml에 기록된 local-canonical 해시를 향후 재다운로드 무결성 검사의 권위 참조로 취급. |

## 종결 평가(Closing assessment)

**Step 3 상태: 구조적 단서가 있는 FAILED-PARTIAL → Step 3 round 3 사용자 결정: 내용적 해석(substantive interpretation) → PASS (10/10).**

- **품질 절대주의 정직 보고**: 13개 시드 슬롯 중 10개가 별도 다운로드된 1차 출처 파일로 커버됨. 13개 슬롯 중 3개(M4Q 하위 섹션)는 사용자 단언 매트릭스가 4개의 분리된 ICH M4Q PDF를 기대하지만 ICH가 1개만 발행하므로 보류됨.
- **성공한 10개 슬롯 모두 anchor-2 / D-4 준수가 완전**, 바이트 검증된 PDF/XML 헤더와 로컬 계산 SHA-256 해시 보유.
- **위조 없음**: 체크섬 발명 없음, URL 추측 없음, JS 렌더링 랜딩 페이지 너머의 스크래핑 없음, `pip install` 시도 없음.

## Step 3 Round 3 — 사용자 결정 (M4Q 내용적 해결, M4Q Substantive Resolution)

> 사용자 자연어 단언 (round 3, `.claude/pending-assertions.tmp.jsonl`에 `§3.2-D2-M4Q-decision`으로 캡처): **"(권장) substantive 해석 — 13건 → 10건 재조정"**.

**적용된 해결**:
- 시드 매트릭스가 13 → **10건의 유효 시드**로 축소됨 (R&D 3 + Pilot 4 + GMP 2 + RA-CMC 1).
- `index.yaml` 재작성: 13 레코드 → **10 레코드**. 기존 `abstain_status: section_only` 항목 3건 (ICH-M4Q-3.2.S/3.2.P/3.2.R)은 단일 `ICH-M4Q` 레코드의 새 `internal_sections` 배열로 축소 통합됨 — Step 12의 첫 질문 부트스트랩 회수를 위해 섹션 앵커는 보존되며, 정보 손실 없음.
- 영수증 §3.2 D-2 갱신: 13 항목 → **10 항목**. 영수증 §3 총합 갱신: 49 → **46 권장사항**.
- 모든 번호 재지정 전파: §3.3 (21-32 → 18-29), §3.4 (33-49 → 30-46).

**최종 Step 3 상태**: **PASS (10/10 substantive)**. 4개 영역 모두 권위 tier-1 출처로 커버됨. 보류 슬롯 잔존 없음. Anchor 2 + 3b + D-4 위계 준수 변동 없음. 정직한 한계(PyMuPDF 미사용, 발행된 SHA-256 부재, eCFR 날짜 특이성)는 round-05+ 트리거 후보로 이월됨.
