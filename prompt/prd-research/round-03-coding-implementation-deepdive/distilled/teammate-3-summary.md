---
type: distilled
round: round-03
teammate-id: 3
teammate-role: citation-page-capture-specialist
source-raw: ../raw/teammate-3-citation-page-capture-specialist.md
distillation-method: "원문의 결론·핵심 표·Top-N·파킹로트만 추출. 새로운 종합·해석 없음."
distilled-by: claude-opus-4-7
created: 2026-04-27
axis-name: coding-implementation
local-execution-conflict: true
local-execution-note: "PyMuPDF 캡처·하이라이트는 LOCAL-OK. file://#page=N + Skim/Chrome은 LOCAL-PARTIAL. 시각 검증 서브에이전트는 Anthropic API 경유 LOCAL-PARTIAL. raw에서 상속."
local-execution-tag-counts:
  ok: 8
  partial: 3
  blocked: 0
---

# Teammate 3 — Citation & Page-Capture Specialist (Distilled)

> ⚠️ **요약 한정**: 원문은 [raw/teammate-3-citation-page-capture-specialist.md](../raw/teammate-3-citation-page-capture-specialist.md).

## 핵심 결론

**캡처+링크+검증 스택**: PyMuPDF `get_pixmap(dpi=200)` PNG → `search_for(quote, quads=True)` 하이라이트 → `skim:///path#page=N` (Mac primary) + Chrome (대비) → SHA-256 + verbatim NFC 검증 + 시각 재독 sub-agent. Preview.app은 `#page=` 무시 — Skim 또는 AppleScript 폴백 강제.

## 권장 스택 (원문 §1)

| 영역 | 선택 | 🏷️ |
|---|---|---|
| 캡처 | **PyMuPDF `get_pixmap(dpi=200)` PNG**, Korean 글리프 미렌더링 시 macOS Quartz `sips` 폴백 | LOCAL-OK |
| 하이라이트 | `search_for(quads=True)` → `add_highlight_annot`; 실패 시 stored bbox + `draw_rect` | LOCAL-OK |
| 링크 (Mac) | **Skim `skim:///path#page=N`** 1순위 / **Chrome `file://#page=N`** 2순위 | LOCAL-PARTIAL |
| 시각 검증 | 2-pass: PyMuPDF 텍스트 NFC + 이미지 재독 sub-agent | LOCAL-PARTIAL |
| 정규화 | NFC + 스마트 따옴표/리가처/NBSP 통일 | LOCAL-OK |

## 뷰어별 `#page=N` 호환성 (원문 §1)

| Viewer | 작동 | 비고 |
|---|---|---|
| Skim | ✓ | 권장 |
| Chrome | ✓ | PDFium |
| Firefox | ✓ | PDF.js |
| Safari | 부분 | `file://` cross-origin 차단 |
| **Preview.app** | **✗** | AppleScript 폴백 필요 |
| Adobe Acrobat | ✓ (CLI) | macOS post-2024 flaky |

## 인용 레코드 스키마 핵심 필드 (원문 §2)

`citation_id` / `doc_id` / `doc_path` / `doc_sha256` / `regulation_version` / `page` / `bbox` / `quoted_text_nfc` / `quoted_text_sha256` / `page_image_path` / `page_image_highlighted_path` / `open_url_skim` / `open_url_browser` / `verifier_status` / `verifier_log`

## Verifier loop pseudocode (원문 §3)

```
def verify_citation(c):
    assert sha256(c.doc_path) == c.doc_sha256                 # freshness
    assert nfc(c.quote) in nfc(page_text)                     # textual verbatim
    assert subagent_read_image(c.page_image_highlighted_path,
                               c.quoted_text_nfc) == "YES"    # visual second-pass
    return PASS
```

## 알려진 실패 모드 7개 (원문 §4)

1. Fabricated citations (GPT-4 의학 18%, Llama2 법률 88%, 인문 DOI 89%)
2. Verbatim-mismatch from quote normalization (NFC vs NFKC, 스마트 따옴표, 리가처, jamo, NBSP)
3. Scanned/text-as-image PDFs — search_for 빈 결과; OCR 폴백
4. Preview.app `#page=` 무시
5. Cross-machine `file://` rot
6. Highlight on wrong occurrence (multiple hits)
7. Redactions visible (의도된 동작)

## 사용자 결정 변수 (원문 §5 — 4개)

1. supervisor Mac 기본 PDF 뷰어? (Preview면 Skim/AppleScript 헬퍼 필수)
2. 페이월 규정 존재? (locally-cached PDF가 유일 증거)
3. supervisor 원격 접근? (다른 머신에서 file:// 깨짐)
4. Korean OCR 폴백 — Apple Vision (LOCAL-OK, 빠름) vs Tesseract+kor

## 파킹 로트 (원문 §6)

- HTML-only 규정 (law.go.kr) — 헤드리스 Chromium screenshot + WARC, 별도 조사
- 증거 보관/legal-hold 정책
- citation_id + timestamp 워터마크
- 미해결: 페이월 + HTML-only + cross-machine file:// 부분 미해결

## 인용 문헌 (원문)

PyMuPDF docs (Pixmap, Annotations recipes, Artifex blog), Skim wiki, PDFObject, Apple Community thread, MacScripter, Acrobat CLI, Stanford JLA "Large Legal Fictions" (58-88% hallucination), PMC 인용 fabrication ~20%, Nature 환각 인용, arXiv 2604.03173, Unicode UAX#15 NFC/NFKC, OCRmyPDF #1282, Claude Code Issue #35866 / #30925 vision, Anthropic Vision docs.
