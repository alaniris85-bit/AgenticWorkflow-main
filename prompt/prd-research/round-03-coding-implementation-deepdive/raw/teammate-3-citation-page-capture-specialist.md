---
type: raw
round: round-03
teammate-id: 3
teammate-role: citation-page-capture-specialist
agent-id: ad415d882e0975520
created: 2026-04-27
axis-name: coding-implementation
assumption-axis: "Domain-critical NEW branch — Page-image capture + highlight + Mac hyperlink + verbatim verification"
original-prompt-ref: ../00-context/teammate-config.md#teammate-3--citation--page-capture-specialist-도메인-임계--framework-외
sources-count: 18  # WebFetch citations
local-execution-conflict: true
local-execution-note: "Adobe Acrobat CLI flaky on macOS post-2024 명시. Preview.app은 #page= 무시. Skim + Chrome 권장 — 모두 LOCAL-OK 또는 LOCAL-PARTIAL. Visual verifier 서브에이전트 LOCAL-PARTIAL (Anthropic API 경유)."
local-execution-tag-counts:
  ok: 8
  partial: 3
  blocked: 0
preservation-rule: 변경 금지. teammate 원문 그대로.
usage:
  total-tokens: 41822
  tool-uses: 13
  duration-ms: 130494
---

# Citation Accuracy & Page-Capture Specialist — Report

## 1. Recommended capture+link+verify stack

**Capture (page-image evidence):** **PyMuPDF** `page.get_pixmap(dpi=200)` saved as **PNG**. **[LOCAL-OK]**
- Speed: ~3-12× faster than pdf2image (7-page PDF: 800 ms vs 10 s in published comparisons); pdf2image+Poppler are visually faithful but slower and 10–20 % larger files.
- Table fidelity: at 200 dpi, vector tables stay crisp; for **scanned regulations**, render at 300 dpi or pre-process with OpenCV (deskew, contrast).
- Hangul: PyMuPDF's MuPDF backend uses HarfBuzz — Korean glyphs render correctly **only if the PDF embeds the font**. If glyphs come back as `.notdef`/tofu, fall back to rasterising via macOS Quartz (`sips -s format png file.pdf --out`) — Quartz uses CoreText and almost always handles installed system Korean fonts. **[LOCAL-OK]**
- Rotated pages: render with `page.rotation` honored (default).
- Format choice: **PNG** for evidence (lossless, best for OCR cross-check, supervisor zoom). WebP saves ~25 % space but Preview.app cannot annotate WebP — disqualifies it for QA workflow. JPEG forbidden (compression artefacts on text).

**Highlight the cited span:** PyMuPDF `page.search_for(quote, quads=True)` → `page.add_highlight_annot(quads)`. Saves a **second PNG with yellow overlay** for the supervisor. If `search_for` returns empty (text-as-image PDFs, or normalization mismatch), fall back to stored `bbox` from the retrieval index and `page.draw_rect(bbox, color=(1,1,0), fill_opacity=0.3)`. This is the load-bearing differentiator — auditors instantly see what was cited.

**Link (one-click to source page on Mac):** primary `skim://` URL (`skim:///abs/path/file.pdf#page=N`); fallback Chrome with `file:///abs/path#page=N`. **[LOCAL-PARTIAL]**

| Viewer | `#page=N` works? | Notes |
|---|---|---|
| **Skim** (recommended) | Yes | Documented `skim://` URL handler with `#page=N`. Free, scriptable. |
| **Chrome** | Yes | PDFium honors `#page=`. Reliable on macOS for `file://`. |
| **Firefox** | Yes | PDF.js honors `#page=`. |
| **Safari** | Partial | Supports only the `page` open parameter; `file://` cross-origin from `http(s)://` is blocked. |
| **Preview.app** | **No** | Documented community reports: Preview ignores fragment, opens at page 1. **AppleScript workaround**: `osascript -e 'tell app "Preview" to open POSIX file "/x.pdf"' -e 'tell app "Preview" to set current page of front document to N'`. |
| **Adobe Acrobat** | Yes (CLI) | `/A "page=N"` documented but flaky on macOS post-2024. |

If supervisor uses Preview by default: ship Skim + a thin AppleScript helper (`open_at_page.scpt`).

**Verify:** independent **verifier sub-agent** that re-reads the saved PNG via Claude Code Read tool. **[LOCAL-PARTIAL — see open Q3]**

---

## 2. Citation record schema

```json
{
  "citation_id": "cit_2026-04-27_a3f1",
  "doc_id": "FSC-Reg-2024-17",
  "doc_path": "/evidence/pdfs/FSC-Reg-2024-17.pdf",
  "doc_sha256": "9c4e...e8a1",
  "regulation_version": "2024.03 amended",
  "retrieved_at": "2026-04-27T10:14:08+09:00",
  "page": 47,
  "bbox": [72.0, 410.5, 540.0, 466.2],
  "quoted_text_nfc": "전자금융거래법 제21조의2에 따라 …",
  "quoted_text_sha256": "f17c...0b2d",
  "page_image_path": "/evidence/img/FSC-Reg-2024-17_p047.png",
  "page_image_highlighted_path": "/evidence/img/FSC-Reg-2024-17_p047_hl.png",
  "open_url_skim": "skim:///evidence/pdfs/FSC-Reg-2024-17.pdf#page=47",
  "open_url_browser": "file:///evidence/pdfs/FSC-Reg-2024-17.pdf#page=47",
  "verifier_status": "PASS",
  "verifier_log": "/evidence/verify/cit_2026-04-27_a3f1.json"
}
```

Field rationale: `doc_sha256` freezes evidence even if regulator updates the URL; `regulation_version` separates "law text changed" from "PDF re-issued"; `bbox` enables re-highlighting if the PNG is regenerated; `quoted_text_nfc` standardises (see §5); image hash detects later tampering.

---

## 3. Verifier loop (pseudocode)

```
def verify_citation(c):
    # 1. freshness
    assert sha256(open(c.doc_path,'rb').read()) == c.doc_sha256

    # 2. textual verbatim via PyMuPDF
    page = fitz.open(c.doc_path)[c.page-1]
    page_text = nfc(page.get_text("text"))
    if nfc(c.quoted_text_nfc) not in page_text:
        return FAIL("text-not-on-page")

    # 3. visual second-pass — independent sub-agent
    #    sub-agent prompt: "Read the image at c.page_image_highlighted_path.
    #    Return YES iff the yellow-highlighted span literally contains: <quote>.
    #    No paraphrase. No partial match."
    img_verdict = subagent_read_image(c.page_image_highlighted_path, c.quoted_text_nfc)
    if img_verdict != "YES": return FAIL("visual-mismatch")

    return PASS
```

The visual second pass catches the failure mode where the answer agent retrieved page text but the highlight rectangle landed on the wrong span (off-by-one search hit).

---

## 4. Known failure modes

1. **Fabricated citations** — published rates: 18 % (GPT-4 medical), up to 88 % (Llama 2 legal); humanities DOIs hit 89 % hallucination. Mitigation: forbid the answer model from emitting any quote not present in the retrieved chunk; verifier must independently re-find the string on the rendered page.
2. **Verbatim-mismatch from quote normalization** — NFC vs NFKC, "smart quotes" (`"`/`'`) vs ASCII, ligatures (fi → ﬁ), Hangul jamo decomposition vs precomposed syllables, NBSP vs space. Always store and compare the NFC form.
3. **Scanned/text-as-image PDFs** — `search_for` returns empty; bbox unknown. Need OCR (Tesseract/Apple Vision) at ingest, with OCR confidence stored in citation record.
4. **Preview.app ignores `#page=`** — supervisor lands on page 1, sees wrong content, loses trust. Default to Skim or Chrome.
5. **Cross-machine link rot** — `file:///Users/alani/...` fails on supervisor's machine. Always pair link with the embedded PNG.
6. **Highlight on wrong occurrence** — `search_for` returns multiple hits; first match isn't always the cited one. Disambiguate with stored `bbox`.
7. **Redactions visible** — rendering exposes black-bar redactions; fine, but if regulation later un-redacts, `doc_sha256` mismatch will trip verifier — this is desired behavior.

---

## 5. Open questions for user (≤4)

1. **Default PDF viewer on supervisor's Mac?** If Preview, we need the Skim install or AppleScript helper baked into setup. If Chrome, single-line solution.
2. **Are any cited regulations behind a paywall** (Westlaw-Korea, KISO members-only, paid standards bodies)? If yes, the locally-cached PDF is the only evidence ever — `doc_sha256` becomes legally sensitive.
3. **Supervisor remote access?** If the supervisor opens answers from a different machine, `file://` links break — need a local mini-HTTP server or embedded base64 PNG-only mode.
4. **Korean OCR fallback** preference — Apple Vision (built-in, no network, **[LOCAL-OK]**) vs Tesseract+kor traineddata? Apple Vision is faster and ships free.

---

## 6. Parking lot

- HTML-only regulations (e.g., 국가법령정보센터 `law.go.kr` HTML view) have no PDF → need headless-Chromium screenshot + WARC archive; out of scope here, flag for separate investigation.
- Evidence retention/legal-hold policy (how many months of PNGs to keep, when to purge SHA-mismatched docs).
- Watermarking the saved PNG with `citation_id` + timestamp for tamper-evidence.
- Considered but rejected: pdf-redact-kit (overkill — we want highlight, not redact), Quartz `CGPDFDocument` direct (more code than PyMuPDF for no quality gain on text PDFs).
- Reverse-check residual gap: paywalled regs and HTML-only regs are not solved by this stack; cross-machine `file://` is partly solved by the embedded PNG but not by the link.

---

**Sources**
- [PyMuPDF Pixmap docs](https://pymupdf.readthedocs.io/en/latest/pixmap.html)
- [PyMuPDF Annotations recipes](https://pymupdf.readthedocs.io/en/latest/recipes-annotations.html)
- [Artifex — Highlighting Text With PyMuPDF](https://artifex.com/blog/highlighting-text-with-pymupdf)
- [PyMuPDF vs pdf2image — Battle of the PDF Titans](https://openwebtech.com/battle-of-the-pdf-titans-apache-tika-pymupdf-pdfplumber-pdf2image-and-textract/)
- [Skim wiki — Interaction with Skim (`skim://#page=N`)](https://sourceforge.net/p/skim-app/wiki/Interaction_with_Skim/)
- [PDFObject — Browser PDF support](https://pdfobject.com/guide/browser-support.html)
- [Apple Community — Preview link/fragment handling](https://discussions.apple.com/thread/251041261)
- [MacScripter — Open PDF page via AppleScript](https://www.macscripter.net/t/trying-to-open-specific-page-in-pdf-using-open-parameters/52505)
- [Adobe — Open PDF at page from CLI (`/A "page=N"`)](https://acrobatusers.com/forum/general-acrobat-topics/open-specific-page-command-line-will-not-work-if-already-open/)
- [Stanford / JLA — Large Legal Fictions: 58–88 % hallucination](https://academic.oup.com/jla/article/16/1/64/7699227)
- [PMC — Citation fabrication in mental-health LLM reviews (~20 %)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12658395/)
- [Nature — Hallucinated citations in scientific literature](https://www.nature.com/articles/d41586-026-00969-z)
- [arXiv 2604.03173 — Detecting reference hallucinations](https://arxiv.org/html/2604.03173)
- [Unicode UAX #15 — Normalization Forms](https://unicode.org/reports/tr15/)
- [OCRmyPDF #1282 — NFC/NFKC text-extraction matching](https://github.com/ocrmypdf/OCRmyPDF/issues/1282)
- [Claude Code Issue #35866 — Read tool image vision](https://github.com/anthropics/claude-code/issues/35866)
- [Claude Code Issue #30925 — Subagent vision feature](https://github.com/anthropics/claude-code/issues/30925)
- [Anthropic — Vision docs](https://docs.claude.com/en/docs/build-with-claude/vision)
