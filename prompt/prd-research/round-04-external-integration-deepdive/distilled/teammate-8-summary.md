---
type: distilled
round: round-04
created: 2026-04-28
source-raw: raw/teammate-8-adversarial-coverage-auditor.md
distillation-method: "원문의 결론·표·Top-N만 추출, 새로운 종합 없음"
distilled-by: claude-opus-4-7
local-execution-conflict: true
cli-subscription-compliance: ok-edge-case-survey
---

# T8 Summary — Adversarial Coverage Auditor

## 사명
T1-T7이 외부 연동 축에서 *놓친 것*을 찾는다 (negative space).

## 20개 누락 축 (raw §1)

**HIGH (6)**:
1. **OCR for scanned MFDS PDFs** — Apple Vision via Shortcuts / Tesseract `kor+eng`. 2015 이전 식약처 고시는 이미지-only.
2. **Korean MFDS 번역 파이프라인** — DeepL Pro web (Playwright MCP) / `deepl-cli` / Gemini CLI. 조항 번호 보존 필수.
3. **macOS Keychain 토큰 저장** — `security add-generic-password -s "claude-codex-token"`. `~/.codex/auth.json`/`~/.gemini/oauth_creds.json` plaintext 회피.
4. **Citation graph (ICH↔CFR↔EudraLex)** — SQLite recursive CTE / DuckDB. ICH Q9(R1) → 21 CFR 211.22 → EudraLex Vol 4 Annex 11 §4 chain은 컨설팅 deliverable.
5. **다중-버전 규정 diff** — git-lfs 스냅샷 + `git diff --word-diff` on CFR. eCFR `versioner/v1/versions/title-21.json` 역사 XML.
6. **21 CFR Part 11 §11.10(e) Audit Trail tamper-evidence** — hash chain (각 라인 = SHA256(prev_hash + payload)) 또는 sigstore/cosign.

**MED (8)**: Calendar (EventKit/AppleScript) 규제 마감 추적, Zotero (`~/Zotero/zotero.sqlite` + Better BibTeX + `zotero://`), 약전 사용자 공급 PDF 라이브러리, pandoc DOCX with reference-doc, mermaid-cli 정적 SVG 사전 렌더, macOS TCC permissions, 특허 DB (Espacenet OPS 무료 / Google Patents Playwright / KIPRIS), 학회 proceedings (PDA TR / ISPE / BIO).

**LOW-MED (4)**: SEC EDGAR biopharma signals (`efts.sec.gov`, free, no auth), 임상시험 registries (CT.gov + EU CTR euclinicaltrials.eu + jRCT), iCloud Drive sync conflicts (`.icloud` placeholder), DST/timezone audit (UTC + IANA TZ).

**LOW (2)**: Voice dictation (whisper.cpp ggml-large-v3-turbo / macOS Speech via Shortcuts), 1Password (`op` CLI biometric) / Bitwarden (`bw` open-source).

## 15개 사용자-임팩트 ranked Blind Spots (raw §2)

**HIGH (7)**: 페이지 정확 인용 PyMuPDF 통합 글루 / eCFR XML over HTML / ICH guidelines PDF-only + version drift / MFDS Korean session cookies+KISA TLS / ChatGPT Plus seat 동시 1 세션 한도 / Codex CLI ToS gray zone (Bash 호출 by other LLM) / Gemini free tier 60 req/min cap.

**MED-HIGH (3)**: PII in adverse-event narratives (GDPR Art. 9, HIPAA Safe Harbor 18 식별자) — no teammate scrubs / git-lfs for regulation PDFs (5-50 MB, GitHub LFS 1 GB free quota → 자체 호스팅 Gitea+lfs-server) / MFDS data portal Korean encoding.

**MED (4)**: Notion MCP 3 req/sec rate-limit / Telegram 4096 char cap (document upload 50MB 또는 Telegraph) / Gmail OAuth scope creep (readonly vs modify) / Pandoc DOCX template fidelity (DOCPROPERTY 필드 strip).

**LOW-MED (1)**: Mermaid 정적 SVG 사전 렌더 (regulators 정적 다이어그램 기대).

## 11개 사용자 결정 질문 (raw §3 → `00-context/open-questions-for-user.md` Q-ω-A~K)

A. License 확약 (Bash 호출 ToS) → P0
B. Multi-account (corp ChatGPT + corporate IT 정책) → P1
C. PII 처리 default-on scrubber → P0
D. Audit retention 기간 (FDA Part 11) → P0
E. 내부 SOP 위치 (Notion/Confluence/SharePoint/PDF) → P1
F. 약전 라이선스 좌석 (USP/Ph.Eur/JP) → P1
G. 한국어 우선순위 (DeepL 즉시 / 공식 영문 대기) → P1
H. 인용 provenance (local PDF+page+bbox vs URL) → P0
I. 출력 매트릭스 (md/DOCX/PDF-A-3) → P2
J. 구독 lapse 정책 → P0
K. Apple Family Sharing — 개인/business 좌석 확인 → P1

## 6개 예상 teammate 충돌 → PRD 해소 (raw §4)

| 충돌 | 해소 |
|---|---|
| MCP wrapper vs Bash for Codex/Gemini | **Bash 기본** (사용자 anchor 멘탈 모델 보존). MCP는 stateful 서비스만 |
| 규제 delta real-time vs batch | **하이브리드**: 매일 03:00 KST batch + 사용자 명시 refresh real-time |
| 인용 fail-fast vs graceful | **인용 콘텐츠는 fail-fast, 백그라운드 새로고침은 graceful** |
| MCP everything vs minimal | **MCP는 (a)stateful auth (b)bidirectional (c)official server 시만** |
| Sync vs async LLM | **Sync 기본**, 번역 batch >10건만 async |
| OCR always vs on-demand | **on-demand**: pdfplumber 신뢰도 < 임계 또는 garbage > 30% 시 발동 |

## 12개 PRD Compliance Gap (raw §5)

1. **21 CFR Part 11 §11.10(e) Audit Trail** — hash chain `audit-log.jsonl` (각 라인 prev_hash). Tamper-evident.
2. **Part 11 §11.300 ID/Password Controls** — Keychain 관리/회전/철회 절차.
3. **GDPR Art. 25 Privacy by Design** — PII scrubber default-on.
4. **GDPR Art. 30 Records of Processing** — `data-processing-register.md` (서비스/카테고리/lawful basis/retention).
5. **ALCOA+** — Attributable/Legible/Contemporaneous/Original/Accurate + Complete/Consistent/Enduring/Available. 매 액션 actor+UTC ts+input/output hash.
6. **Logging retention** — 7년 권장 (FDA biologics typical).
7. **Backup & DR** — iCloud Drive는 sanctioned regulated backup 아님 (Apple HIPAA BAA 미체결 for individual iCloud). 권장: encrypted local + corporate-sanctioned cloud.
8. **Data residency** — 한국 client data → OpenAI/Google US infra 시 PIPA Art. 28-8 (cross-border consent) 적용 가능. 법무 flag.
9. **Subprocessor disclosure** — OpenAI/Google/Anthropic은 subprocessor. 클라이언트 계약 disclosure 요구 가능.
10. **Reproducibility** — `codex --version`/`gemini --version` per-session audit log pin (model/CLI 업데이트 = 출력 변경).
11. **Right to Erasure** — delete-by-subject 아키텍처.
12. **Source watermarking** — 약전 PDF 좌석별 워터마크 — 추출 텍스트 재배포 라이선스 위반 가능.

## Parking Lot — Speculative (raw §6 14개)

Apple Intelligence on-device LLM (PII scrubber zero-cost), macOS Vision `VNRecognizeTextRequest` Korean OCR, iCloud Keychain iOS 공유 (FaceID 두-사람 룰), Shortcuts as MCP-adjacent (~600 system actions), launchd vs cron, `pmset` Power Nap, DocC-style citation indexing, Sigstore/cosign deliverable signing, Patent → trend signal arbitrage (EPO OPS + USPTO PatentsView), WHO PQ database, PIC/S GMP alignment with EU GMP (APAC regulators 인용), ASTM E2500 + ICH Q12 lifecycle, EMA PRIME / FDA Breakthrough trackers, **Notion as SOT for client SOP — version history 비공개 → Part 11 audit 불가 → working drafts only, controlled documents 아님**.

## 사용자 anchor 경계 사례 식별 (T8 = ok-edge-case-survey)
- ✅ subscription lapse mid-session (Q-ω-J 도입)
- ✅ Multi-account (Q-ω-B), 단 corp IT 정책 영향
- ✅ Family sharing — 비-sanctioned 좌석 (Q-ω-K)
- ✅ Geographic rate-limit (Korea vs US)
- ✅ ToS edge: programmatic CLI by another LLM (Q-ω-A: License 확약)

## 결론 (raw 끝)
**Orchestrator를 위한 bottom line**: Framework의 가장 큰 미해결 위험은 (1) 페이지 정확 인용 인프라 (PyMuPDF + git-lfs + hash chain), (2) Korean-source 파이프라인 (OCR + 번역 + provenance), (3) auth/credential hygiene (Keychain + TouchID + scope minimization), (4) Part 11 audit-trail integrity. T1-T7은 표면 커버; 위 4개가 load-bearing 갭.

**source-raw 역참조**: `raw/teammate-8-adversarial-coverage-auditor.md`
