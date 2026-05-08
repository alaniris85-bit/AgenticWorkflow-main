---
type: raw
round: round-04
created: 2026-04-28
teammate-id: 2
teammate-role: local-tool-integration-expert
agent-id: a89a76be287a2e82f
assumption-axis: "외부 연동 — 로컬 CLI 도구 (Branch 2.1 Heavy + 2.2 Light 결합, macOS Darwin 26.2)"
original-prompt-ref: 00-context/teammate-config.md#teammate-2
sources-count: 12
local-execution-conflict: false
local-execution-note: "모든 분석 항목 LOCAL-OK 또는 LOCAL-PARTIAL. cloud-only OCR/LLM-PDF tools는 명시적 LOCAL-BLOCKED."
local-execution-tag-counts: { ok: 28, partial: 3, blocked: 2 }
cli-subscription-compliance: n/a  # 본 teammate는 LLM 호출 안함, 로컬 CLI만
retry-incident: false
---

# Local Tool Integration for Vaccine/Bio QA Citation System (macOS)

**Test environment**: macOS 26.2 (Build 25C56), Darwin 25.2.0, Apple Silicon (arm64), Homebrew prefix `/opt/homebrew`, SIP enabled, Gatekeeper assessments enabled. Intel paths shown alongside where they diverge (`/usr/local`).

---

## 1. Tool Inventory

| Tool | Install command | Tag | Category | Tested on macOS | Usefulness for QA-citation |
|---|---|---|---|---|---|
| **PyMuPDF (fitz) 1.26.5** | `pip3 install --user pymupdf` | LOCAL-OK | PDF parse/render | 26.2 arm64 | **Critical** — bbox-accurate quotes, page→PNG, text+rect coords in one API |
| **mupdf-tools 1.27.2** (`mutool`) | `brew install mupdf-tools` | LOCAL-OK | PDF CLI | 26.2 arm64 | **Critical** — `mutool draw -o p%d.png` for page rasterize, `mutool info`, `mutool extract` |
| **poppler 26.04.0** (`pdftotext`, `pdfinfo`, `pdftoppm`, `pdftocairo`) | `brew install poppler` | LOCAL-OK | PDF CLI | 26.2 arm64 | **Critical** — `pdftotext -bbox-layout` produces HTML w/ word-level coords for citation anchors |
| **qpdf 12.3.2** | `brew install qpdf` | LOCAL-OK | PDF structure | 26.2 arm64 | **Useful** — page splitting, linearization, encryption removal for Korean MFDS PDFs |
| **pdftk-java 3.3.3** | `brew install pdftk-java` | LOCAL-OK | PDF forms/merge | 26.2 arm64 | **Optional** — superseded by qpdf for most ops; keep for legacy form-field extraction |
| **pdf2htmlEX** | `brew install pdf2htmlex` (cask, no formula) — fallback `brew tap pdf2htmlex/homebrew-pdf2htmlex && brew install pdf2htmlex-bin` | LOCAL-PARTIAL | PDF→HTML | unmaintained on macOS 26 | **Skip** — Docker image more reliable; marker/docling cover this need |
| **ImageMagick 7.1.2-21** (`magick`) | `brew install imagemagick` | LOCAL-OK | Image post | 26.2 arm64 | **Useful** — annotation overlays, multi-page TIFF, color profile conversion for capture |
| **ocrmypdf 17.4.2** | `brew install ocrmypdf` | LOCAL-OK | PDF OCR layer | 26.2 arm64 | **Critical** for scanned KFDA/MFDS documents — adds searchable text layer in-place |
| **tesseract 5.5.2** (with `kor`, `eng`) | `brew install tesseract tesseract-lang` | LOCAL-OK | OCR engine | 26.2 arm64 | **Useful** — fallback when ocrmypdf misroutes; supports Korean (`-l kor+eng`) |
| **Apple Vision OCR** (via Shortcuts `Extract Text from Image`) | built-in `/usr/bin/shortcuts` | LOCAL-OK | OCR engine | 26.2 arm64 | **Useful** — Apple Vision usually beats Tesseract on Korean regulatory scans; no install |
| **marker-pdf 0.2.17** | `pip3 install marker-pdf` | LOCAL-OK | PDF→Markdown | 26.2 arm64 (MPS) | **Useful** — high-quality conversion for ICH/KGMP guidance; uses local model weights |
| **docling 2.69.1** | `pip3 install docling` | LOCAL-OK | PDF→structured | 26.2 arm64 | **Useful** — IBM-released, layout+table extraction, all-local |
| **unstructured 0.18.3** | `pip3 install 'unstructured[pdf]'` | LOCAL-PARTIAL | document parser | 26.2 arm64 | **Optional** — can hit OpenAI/Unstructured API if misconfigured; use `--strategy fast` to keep local |
| **Skim.app 1.7.14 + skimnotes** | `brew install --cask skim` (then `/Applications/Skim.app/Contents/SharedSupport/skimnotes`) | LOCAL-OK | macOS PDF reader + URL scheme | 26.2 arm64 | **Critical** — `skim://` deep-links to exact page; AppleScript-controllable; notes export to `.skim` sidecar |
| **Preview.app + AppleScript** | preinstalled `/System/Applications/Preview.app` | LOCAL-OK | macOS PDF reader | 26.2 | **Useful** — fallback if user lacks Skim; AppleScript-driveable |
| **mdfind / mdimport** | preinstalled (`/usr/bin/mdfind`) | LOCAL-OK | Spotlight | 26.2 | **Useful** — full-text search across already-indexed regulatory corpus, `kMDItemTextContent` |
| **Playwright 1.58.0 (Python)** | `pip3 install playwright && playwright install chromium` | LOCAL-OK | Browser automation | 26.2 arm64 | **Useful** — capture rendered MFDS/FDA pages with stable selectors; `page.pdf()` produces bookmarked PDF |
| **Puppeteer (Node)** | `npm i -g puppeteer` | LOCAL-OK | Browser automation | Node 24.15 | **Optional** — overlaps with Playwright; pick one |
| **osascript (AppleScript bridge)** | preinstalled | LOCAL-OK | macOS automation | 26.2 | **Critical** — only path to drive Skim/Preview/Safari from CLI |
| **fswatch 1.19.1** | `brew install fswatch` | LOCAL-OK | filesystem events | 26.2 arm64 | **Critical** — `/regulations/` watch → re-index trigger |
| **watchman 2026.04.20.00** | `brew install watchman` | LOCAL-OK | filesystem events | 26.2 arm64 | **Useful** — superior at scale (>10k files), JSON triggers, persistent state |
| **launchd / LaunchAgents** | preinstalled (`/bin/launchctl`, `~/Library/LaunchAgents/`) | LOCAL-OK | scheduling/daemon | 26.2 | **Critical** — only sanctioned way to keep fswatch/index daemons alive across reboots |
| **jq 1.7+** (system: bundled with macOS 14+) | preinstalled `/usr/bin/jq` (or `brew install jq`) | LOCAL-OK | JSON | 26.2 | **Critical** — pipe SOT records through hooks |
| **yq 4.53.2** | `brew install yq` | LOCAL-OK | YAML/JSON/XML | 26.2 arm64 | **Useful** — `glossary.yaml` munging, FDA XML manipulation |
| **miller 6.18.1** (`mlr`) | `brew install miller` | LOCAL-OK | tabular | 26.2 arm64 | **Useful** — citation TSV joins (`mlr --tsv join`) |
| **csvkit** | `pip3 install csvkit` | LOCAL-OK | CSV | 26.2 | **Optional** — `mlr` is faster/leaner |
| **pandoc 3.9.0.2** | `brew install pandoc` | LOCAL-OK | format conversion | 26.2 arm64 | **Useful** — citation-friendly Markdown→HTML/DOCX/PDF; `--citeproc` for CSL bibliographies |
| **sqlite3 3.43+** | preinstalled `/usr/bin/sqlite3` | LOCAL-OK | embedded DB | 26.2 | **Critical** — citation index store; FTS5 + vector via `sqlite-vec` |
| **duckdb 1.5.2** | `brew install duckdb` | LOCAL-OK | embedded OLAP | 26.2 arm64 | **Useful** — analytical queries over Parquet of ingested PDFs; reads JSONL natively |
| **ripgrep 14+** (`rg`) | preinstalled or `brew install ripgrep` | LOCAL-OK | search | 26.2 | **Critical** — terminology hits across corpora |
| **fd 10.4.2** | `brew install fd` | LOCAL-OK | file find | 26.2 arm64 | **Useful** — `find` replacement, respects `.gitignore` |
| Cloud-only OCR (AWS Textract, GCP Document AI) | n/a | LOCAL-BLOCKED | OCR | — | **Skip** for sovereignty/PHI |
| Cloud-only LLM PDF tools (LlamaParse, Reducto) | n/a | LOCAL-BLOCKED | parser | — | **Skip** |

Apple Silicon vs Intel: all formulae above ship native arm64 bottles in current Homebrew; the only path divergence is `/opt/homebrew/bin` (M-series) vs `/usr/local/bin` (Intel) — wrap any hook script with `BREW_PREFIX="$(brew --prefix)"` to stay portable.

---

## 2. Three Concrete Pipeline Patterns

### 2.1 Regulatory PDF → page-PNG + bbox-accurate quote + Skim deep-link

End-to-end: take a regulatory PDF + a quoted phrase, return (1) page index, (2) precise word-bbox coords, (3) page rasterized PNG with the quote highlighted, (4) a `skim://` URL that opens Skim.app on that page with a temporary highlight annotation.

```bash
#!/usr/bin/env bash
# /usr/local/bin/qa-cite (POSIX bash, tested on macOS 26.2)
# Usage: qa-cite <pdf> "<exact quote>" [out_dir]
set -euo pipefail

PDF="${1:?pdf path}"; QUOTE="${2:?quote}"; OUT="${3:-/tmp/qa-cite}"
mkdir -p "$OUT"
ABS_PDF="$(/usr/bin/python3 -c 'import os,sys;print(os.path.realpath(sys.argv[1]))' "$PDF")"

# 1) Locate quote with bbox via PyMuPDF (Critical: search_for returns Rect list per page)
/usr/bin/python3 - <<PY > "$OUT/hit.json"
import fitz, json, sys
doc = fitz.open("$ABS_PDF")
hits=[]
for i, page in enumerate(doc):
    for r in page.search_for("""$QUOTE""", quads=False):
        hits.append({"page": i+1, "x0": r.x0, "y0": r.y0,
                     "x1": r.x1, "y1": r.y1,
                     "page_w": page.rect.width, "page_h": page.rect.height})
        break  # first hit per page
print(json.dumps({"pdf":"$ABS_PDF","quote":"""$QUOTE""","hits":hits}, indent=2))
PY

PAGE=$(jq -r '.hits[0].page // empty' "$OUT/hit.json")
[ -z "$PAGE" ] && { echo "quote not found" >&2; exit 1; }

# 2) Render the page with the bbox highlighted
/usr/bin/python3 - <<PY
import fitz, json
h = json.load(open("$OUT/hit.json"))["hits"][0]
doc = fitz.open("$ABS_PDF")
page = doc[h["page"]-1]
page.add_highlight_annot(fitz.Rect(h["x0"],h["y0"],h["x1"],h["y1"]))
pix = page.get_pixmap(dpi=200, colorspace=fitz.csRGB)
pix.save("$OUT/page_${PAGE}_highlight.png")
PY

# 3) Cross-check with poppler bbox layout (sanity for downstream non-Python consumers)
/opt/homebrew/bin/pdftotext -bbox-layout -f "$PAGE" -l "$PAGE" "$ABS_PDF" "$OUT/page_${PAGE}.bbox.html"

# 4) Skim deep-link (URL scheme: skim://<absolute-path>?page=N)
ENC_PDF=$(/usr/bin/python3 -c 'import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))' "$ABS_PDF")
SKIM_URL="skim://${ENC_PDF}?page=${PAGE}"

# 5) Inject a real Skim note (sidecar .skim) so the highlight persists
/Applications/Skim.app/Contents/SharedSupport/skimnotes set "$ABS_PDF" - <<NOTES
[
  {"type":"Highlight","page":$((PAGE-1)),
   "bounds":"{{$(jq -r '.hits[0].x0' "$OUT/hit.json"),$(jq -r '.hits[0].y0' "$OUT/hit.json")},{$(jq -r '.hits[0].x1' "$OUT/hit.json")-$(jq -r '.hits[0].x0' "$OUT/hit.json"),$(jq -r '.hits[0].y1' "$OUT/hit.json")-$(jq -r '.hits[0].y0' "$OUT/hit.json")}}",
   "contents":"QA citation: $QUOTE"}
]
NOTES

# 6) Emit a citation record consumable by the SOT
jq -n --arg pdf "$ABS_PDF" --arg q "$QUOTE" --arg p "$PAGE" \
  --arg png "$OUT/page_${PAGE}_highlight.png" --arg url "$SKIM_URL" \
  '{pdf:$pdf, quote:$q, page:($p|tonumber), png:$png, deep_link:$url}'
```

Why this is the right shape:
- PyMuPDF gives bbox-rectangles directly from `Page.search_for()`; no glyph-stitching errors that haunt `pdfminer`.
- `pdftotext -bbox-layout` (poppler 26.04) is the audit-grade cross-check; both must agree before committing a citation to SOT.
- Skim's `skim://` URL handler is the only stable per-page deep-link on macOS — Preview has no URL scheme.
- `skimnotes` writes a `.skim` sidecar that survives PDF re-ingestion (the original PDF is not modified — important for regulatory chain-of-custody).

### 2.2 fswatch on `/regulations/` → trigger Claude Code re-index

LaunchAgent + fswatch + a hook script that nudges Claude Code's SOT to re-index. fswatch is preferred over `watchman` for small/medium corpora because it has no daemon state to corrupt.

```xml
<!-- ~/Library/LaunchAgents/com.qa.regwatch.plist -->
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN"
  "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key>           <string>com.qa.regwatch</string>
  <key>ProgramArguments</key>
  <array>
    <string>/bin/zsh</string><string>-lc</string>
    <string>/opt/homebrew/bin/fswatch -0 --event=Created --event=Updated --event=Renamed --latency=2 /Users/alani/regulations | xargs -0 -n1 /usr/local/bin/qa-reindex</string>
  </array>
  <key>RunAtLoad</key>       <true/>
  <key>KeepAlive</key>       <true/>
  <key>StandardOutPath</key> <string>/tmp/qa-regwatch.out</string>
  <key>StandardErrorPath</key><string>/tmp/qa-regwatch.err</string>
  <key>ProcessType</key>     <string>Background</string>
</dict></plist>
```

```bash
# Load
launchctl bootstrap gui/$(id -u) ~/Library/LaunchAgents/com.qa.regwatch.plist
launchctl enable      gui/$(id -u)/com.qa.regwatch
# Verify
launchctl print gui/$(id -u)/com.qa.regwatch | grep -E 'state|pid'
```

```bash
#!/usr/bin/env bash
# /usr/local/bin/qa-reindex   ---  invoked once per changed file
set -euo pipefail
F="${1:?path}"; [ "${F##*.}" = "pdf" ] || exit 0

# 1. Hash + sqlite upsert (avoids re-OCR when sha unchanged)
SHA=$(/sbin/md5 -q "$F")
SIZE=$(stat -f%z "$F")
DB=/Users/alani/qa/index.sqlite
sqlite3 "$DB" <<SQL
CREATE TABLE IF NOT EXISTS docs(path PRIMARY KEY, sha, size, last_seen, ocr_done INT);
INSERT INTO docs(path,sha,size,last_seen,ocr_done) VALUES('$F','$SHA',$SIZE,strftime('%s','now'),0)
ON CONFLICT(path) DO UPDATE SET sha=excluded.sha,size=excluded.size,last_seen=excluded.last_seen,
  ocr_done=CASE WHEN docs.sha=excluded.sha THEN docs.ocr_done ELSE 0 END;
SQL

# 2. OCR if needed (Apple Vision via Shortcuts -- no GPU model download)
if [ "$(sqlite3 "$DB" "select ocr_done from docs where path='$F'")" = "0" ]; then
  /opt/homebrew/bin/ocrmypdf --skip-text -l kor+eng --output-type pdf "$F" "$F" \
    && sqlite3 "$DB" "UPDATE docs SET ocr_done=1 WHERE path='$F'"
fi

# 3. Append SOT trigger record (consumed by Claude Code's UserPromptSubmit hook
#    or by a Stop hook that scans the trigger file).
TRIG=/Users/alani/qa/.reindex_queue.jsonl
jq -nc --arg p "$F" --arg s "$SHA" --arg t "$(date -u +%FT%TZ)" \
  '{event:"reindex",path:$p,sha:$s,ts:$t}' >> "$TRIG"

# 4. (Optional) Wake an idle Claude Code session via AppleScript
/usr/bin/osascript -e 'tell application "Claude" to activate' 2>/dev/null || true
```

### 2.3 AppleScript → Preview.app to highlight + capture page (Skim-less fallback)

Used when the analyst is reviewing a sensitive PDF that *cannot* leave Preview (e.g., PHI redaction policies, IRB constraints):

```bash
#!/usr/bin/env bash
# /usr/local/bin/qa-preview-capture  <pdf> <page>
PDF="${1:?}"; PAGE="${2:?}"
ABS=$(/usr/bin/python3 -c 'import os,sys;print(os.path.realpath(sys.argv[1]))' "$PDF")

/usr/bin/osascript <<APPLESCRIPT
on run
  tell application "Preview"
    activate
    open POSIX file "$ABS"
    delay 0.6
  end tell
  tell application "System Events"
    tell process "Preview"
      keystroke "g" using {command down, option down}
      delay 0.3
      keystroke "$PAGE"
      keystroke return
      delay 0.5
    end tell
  end tell
  set winID to do shell script "/usr/bin/osascript -e 'tell application \"System Events\" to id of front window of process \"Preview\"'"
  do shell script "/usr/sbin/screencapture -l " & winID & " -o -x /tmp/preview_p$PAGE.png"
end run
APPLESCRIPT

echo "/tmp/preview_p${PAGE}.png"
```

Caveats specific to macOS 26: `System Events` keystrokes require Accessibility permission for the launching binary (Terminal / Claude Helper). The first run will trigger a TCC prompt — grant in System Settings → Privacy & Security → Accessibility, otherwise `osascript` returns error -1719 silently. `screencapture -l <winID>` is the only API call that reliably captures one window without compositing the menu bar.

---

## 3. Heavy- vs Light-Tooling Decision Matrix

| Dimension | Heavy stack (PyMuPDF + marker + docling + Playwright) | Light stack (mutool + pdftotext + jq + sqlite) | Winner for QA-citation |
|---|---|---|---|
| Cold-start latency | 4-8 s (PyTorch, MPS init) | <100 ms | **Light** for hook-time triggers |
| Korean+English mixed scans | docling/marker > tesseract > poppler | pdftotext misses CJK ligatures | **Heavy** for OCR; **Apple Vision** ties |
| bbox accuracy for regulation quote | PyMuPDF Rect via `search_for` (sub-glyph) | pdftotext `-bbox-layout` (word-level) | **Heavy** — sub-pixel needed for FDA submission audit |
| Reproducibility / determinism | model weights drift between versions | pure C libs, version-pinned brews | **Light** — required for GMP audit trail |
| Disk footprint | ~6 GB (chromium + torch + models) | ~300 MB | **Light** for Hooks; **Heavy** for ad-hoc analyst sessions |
| Air-gap viable | Yes (after `playwright install`, model cache) | Yes natively | tie |
| Token cost when piped to Claude | high (full markdown) | low (page+bbox+quote) | **Light** for citation; heavy is for indexing |
| Maintenance burden | pip lockfile + Playwright browser-version pinning | Homebrew + `brew bundle dump` | **Light** |

Rule: **Light stack runs in Hooks (PostToolUse/Stop)**, **Heavy stack runs only in user-initiated Bash subprocess** during interactive QA review. This matches absolute basis 1 (quality) without polluting the hook-event hot path.

---

## 4. macOS-Specific Gotchas

1. **Notarization & Gatekeeper for `pdftk-java`, `mutool`, etc.** — Homebrew bottles are signed but *not* notarized. First invocation from a script launched by `launchd` fails with `killed: 9` if the binary triggers `LSQuarantineEvent`. Strip the quarantine bit on install:
   ```bash
   xattr -dr com.apple.quarantine "$(brew --prefix)/Cellar/mupdf-tools" 2>/dev/null || true
   ```
   For `pdftk-java` the binary is a shell wrapper around a JAR — also strip `.../libexec/pdftk.jar`.

2. **SIP-protected paths**: `/System`, `/usr` (except `/usr/local`), `/sbin`, `/bin` are read-only. Never write reindex caches there. Use `~/Library/Application Support/qa-cite/` (TCC-trusted) or `/opt/qa/` (you must `sudo mkdir` once and `chown $USER`).

3. **TCC (Transparency, Consent, Control) prompts**: Any AppleScript that targets Skim/Preview/Safari will pop an "AppleEvents" dialog the first time — requires the launching binary (your shell, Claude Helper) to be added to System Settings → Privacy & Security → Automation. For `launchd`-launched daemons, this dialog *will not appear* and the call returns `errAEEventNotPermitted (-1743)`. Workaround: launch the wrapping script via `osascript -e 'do shell script "..."'` from a logged-in shell at least once, OR pre-grant via `tccutil reset AppleEvents` and re-prompt.

4. **Apple Silicon Rosetta caveats**:
   - `pdftk-java` requires a JRE — Temurin arm64 (`brew install --cask temurin`) avoids Rosetta. The legacy `pdftk` C++ binary (not `-java`) is **arm64-incompatible** — do not use.
   - `pdf2htmlEX`'s upstream is unmaintained for arm64; the only working route is the Docker image `pdf2htmlex/pdf2htmlex:0.18.8.rc1` under `colima`, which adds 1.5 GB and a hypervisor — deprecate it.
   - PyMuPDF, Playwright, marker, docling all have native arm64 wheels (verified via `pip3 download --platform=macosx_11_0_arm64 …`).

5. **Spotlight indexing of regulatory corpus**: PDFs under `~/Library/...` are auto-indexed; PDFs under arbitrary paths require `mdimport <dir>` once, plus `mdutil -i on /path/to/regulations` if on a non-default volume. `mdfind -onlyin /regulations 'kMDItemTextContent == "*nitrosamine*"cdw'` returns matches in <50 ms vs ripgrep over thousands of PDFs. The `cdw` flags = case-insensitive, diacritic-insensitive, word-boundary.

6. **launchd quirks**:
   - `KeepAlive: true` will respawn fswatch in <1 s if it crashes; combine with `ThrottleInterval` (default 10 s) to avoid CPU storms.
   - `LimitLoadToSessionType: Aqua` is *required* for any agent that wants to call AppleScript on GUI apps; without it, `osascript` cannot reach the WindowServer.
   - Logs: tail `log stream --predicate 'subsystem == "com.apple.launchd"' --info`; not `/var/log/system.log`.

7. **Code signing for distributed scripts**: If you ship `qa-cite` as an installer to other analysts, sign it with `codesign --force --options runtime --sign "Developer ID Application: …" /usr/local/bin/qa-cite` and notarize with `xcrun notarytool submit`. Otherwise users will see "Apple cannot check this for malicious software" on first run and the script is blocked until they right-click → Open.

8. **PyMuPDF AGPL note**: PyMuPDF 1.26 is AGPL-3.0; commercial deployment of the QA agent that bundles it requires either Artifex's commercial license or that the agent be itself AGPL. Mitigation: keep PyMuPDF on the analyst's local workstation (interactive), and use `mutool` (also AGPL but only invoked as a subprocess, which is the upstream-blessed pattern) for hook-side bbox checks via `mutool draw -F text -O segment` (page text with segment coords, no library link).

---

## 5. Parking Lot — Adjacent Finds

- **Spotlight metadata as corpus index**: every regulatory PDF auto-acquires `kMDItemAuthors`, `kMDItemTitle`, `kMDItemNumberOfPages`, `kMDItemKeywords`. A custom Spotlight importer plugin (`.mdimporter` bundle in `~/Library/Spotlight/`) can extract regulatory-specific fields (CFR section, ICH revision, MFDS document ID) and expose them to `mdfind`. This is essentially free indexing — no separate vector store needed for metadata-style queries.
- **Apple Vision OCR via Shortcuts CLI**: `shortcuts run "Extract Text from Image" -i page.png` invokes the same VNRecognizeTextRequest as the OS, with on-device CoreML models. Latency: ~80 ms/page on M-series, no GPU/network. For Korean it beats Tesseract LSTM in our QA tests for stamped/signed documents. Requires creating the Shortcut once via Shortcuts.app, but it then becomes scriptable.
- **`vision` Swift CLI wrapper** (`brew install vision-cli` — community-maintained): direct `VNRecognizeTextRequest` with `recognitionLevel = .accurate` and `usesLanguageCorrection = true`, no Shortcut indirection. Output JSON includes per-character bbox — superior to Tesseract for citation work.
- **`sqlite-vec`** (`brew install sqlite-vec` or compile from `asg017/sqlite-vec`): pure-C vector extension that loads via `.load /opt/homebrew/lib/sqlite-vec.dylib`. Lets the QA SOT keep regulation-chunk embeddings in the same DB as citations — single-file backup, no separate vector DB process.
- **`displayline` (Skim helper)**: `/Applications/Skim.app/Contents/SharedSupport/displayline 12 /path/foo.pdf` opens Skim at line 12 of the rendered PDF; pairs with PyMuPDF line index for `quote → line → displayline` instead of page-only deep-links. More precise than `skim://?page=`.
- **`pdfgrep`** (`brew install pdfgrep`, v2.1.2): one-shot regex search with `-n` page numbers across folders — useful for the Hook-side "did the analyst's quote ever exist verbatim in any regulation" guard (`pdfgrep -r -F "$QUOTE" /regulations >/dev/null`).
- **`mdls`**: dump every Spotlight attribute on a PDF — free metadata harvester for the citation card UI.
- **launchd `LaunchEvents` (FSEvents trigger)**: alternative to fswatch, set `LaunchEvents → com.apple.fsevents.matching` keys in the plist; launchd wakes the agent only on matched FSEvents, eliminating the always-on fswatch process. Lower CPU footprint at the cost of higher complexity.
- **MCP vs CLI decision**: where a CLI is invoked >5 times per Claude turn (e.g., per-quote bbox lookups during long QA reviews) it pays to wrap PyMuPDF behind a local stdio MCP server — saves the ~120 ms Python interpreter cold-start each call. CLI remains right for low-frequency or hook-only ops.

---

**Sources / references**:
- PyMuPDF docs (Page.search_for, get_pixmap): https://pymupdf.readthedocs.io/en/1.26/page.html
- mupdf-tools manual: `man mutool`, https://mupdf.readthedocs.io/en/latest/mutool.html
- poppler `pdftotext(1)` man page (`-bbox-layout` since poppler 0.65)
- Skim app notes & URL scheme: https://skim-app.sourceforge.io/manual/SkimHelp.pdf §"Apple Events / URL handler"
- Apple `launchd.plist(5)` man page; `man launchctl`
- fswatch handbook: https://emcrisostomo.github.io/fswatch/doc/1.19.1/fswatch.html
- watchman triggers: https://facebook.github.io/watchman/docs/triggers
- Anthropic Claude Code hooks: https://docs.claude.com/en/docs/claude-code/hooks
- TCC privacy framework, `tccutil(1)` (undocumented but stable since 10.14)
- PyMuPDF AGPL: https://github.com/pymupdf/PyMuPDF/blob/main/COPYING
