---
type: distilled
round: round-04
created: 2026-04-28
source-raw: raw/teammate-2-local-tool-integration-expert.md
distillation-method: "원문의 결론·표·Top-N만 추출, 새로운 종합 없음"
distilled-by: claude-opus-4-7
local-execution-conflict: false
cli-subscription-compliance: n/a
---

# T2 Summary — Local Tool Integration Expert

## 환경 검증 (macOS 26.2 Apple Silicon)
Darwin 25.2.0, Build 25C56, `/opt/homebrew` 보틀 native arm64. SIP·Gatekeeper 활성. Intel은 `/usr/local`. `BREW_PREFIX="$(brew --prefix)"`로 portable 작성.

## Tool Inventory — Critical 등급 (Top 10)

| Tool | 버전 | Critical 사유 |
|---|---|---|
| **PyMuPDF (fitz)** | 1.26.5 | bbox-accurate 인용 + page→PNG 단일 API |
| **mupdf-tools (mutool)** | 1.27.2 | hook-side bbox 검증 (AGPL subprocess 패턴, 라이브러리 링크 회피) |
| **poppler (pdftotext -bbox-layout)** | 26.04 | audit-grade 교차 검증 |
| **ocrmypdf** | 17.4.2 | 스캔 KFDA/MFDS PDF 텍스트 레이어 추가 |
| **Apple Vision OCR (Shortcuts)** | macOS native | 80ms/page on M-series, Korean 우수 |
| **Skim.app + skimnotes** | 1.7.14 | `skim://` URL — macOS 유일 안정 per-page deep-link |
| **osascript** | preinstalled | Skim/Preview/Safari 제어 유일 경로 |
| **fswatch** | 1.19.1 | `/regulations/` watch (small/medium 코퍼스에 watchman 우위) |
| **launchd LaunchAgents** | preinstalled | 부팅 후 daemon 유지 — cron 비추 |
| **sqlite3 + sqlite-vec** | 3.43+ | 인용 인덱스 + 벡터 — 단일 파일 백업 |

## 3개 검증된 파이프라인 (raw §2 코드 검증)

**P1**: 규제 PDF → bbox + 하이라이트 PNG + Skim deep-link + skimnotes 사이드카 (원본 PDF 불변, chain-of-custody 보호)
**P2**: fswatch + launchd → sha256 dedup → ocrmypdf 게이트 → JSONL trigger queue (Claude Code SessionStart hook 소비)
**P3**: AppleScript + Preview.app fallback (`Cmd+Opt+G` 페이지 점프 + `screencapture -l <winID>` 윈도우 한정)

## Heavy vs Light 결정

| 차원 | Heavy 우승 | Light 우승 |
|---|---|---|
| Cold-start | — | <100ms vs 4-8s |
| bbox 정확도 | sub-pixel | word-level |
| Korean+Eng OCR | docling/marker > tesseract; Apple Vision tie | — |
| 결정성 (GMP audit) | 모델 버전 drift | brew 버전 pin |
| 디스크 | 6GB | 300MB |
| 토큰 비용 | 높음 (full md) | 낮음 (page+bbox+quote) |

**규칙**: Light는 Hooks(PostToolUse/Stop), Heavy는 사용자 시작 Bash 서브프로세스 (대화형 QA 리뷰 시).

## macOS 함정 (Top 8)

1. Homebrew 보틀 비-notarized → launchd 실행 시 `xattr -dr com.apple.quarantine` 필요
2. SIP-protected paths (`/System`, `/usr` 제외 `/usr/local`) write 금지 → `~/Library/Application Support/qa-cite/` 사용
3. TCC permissions: AppleScript GUI 자동화는 Accessibility/Automation 권한 필요. launchd 데몬은 `errAEEventNotPermitted -1743`
4. Apple Silicon Rosetta: `pdftk-java`(Temurin arm64) ✓, legacy `pdftk` C++ ✗, `pdf2htmlEX` 비호환
5. Spotlight 인덱싱: `mdimport <dir>` + `mdfind -onlyin /regs '... cdw'`
6. launchd: `KeepAlive: true` + `ThrottleInterval`, `LimitLoadToSessionType: Aqua` 필수
7. 코드 서명: `codesign --options runtime` + `xcrun notarytool submit` (배포 시)
8. **PyMuPDF AGPL** (1.26): 상업 배포 시 라이선스 영향 → mutool subprocess 패턴 우회

## LOCAL-* 카운트
ok: 28 / partial: 3 (pdf2htmlEX deprecated / unstructured cloud-leak / launchd LaunchEvents 복잡) / blocked: 2 (cloud-only OCR Textract·Document AI / cloud-only LLM PDF tools LlamaParse·Reducto)

## Parking Lot — Adjacent Finds

- Spotlight metadata as corpus index (`.mdimporter` 플러그인)
- Apple Vision via Shortcuts CLI (M-series 80ms/page)
- `vision-cli` Swift wrapper (per-character bbox)
- `sqlite-vec` 단일 파일 임베딩
- Skim `displayline` (line-level deep-link)
- `pdfgrep` Hook-side verbatim quote 검증
- `mdls` Spotlight attribute dump
- launchd `LaunchEvents` (FSEvents 기반 trigger, fswatch 대체)

## 사용자 anchor 충돌 박제
- ✅ 본 teammate 권고 항목 모두 LOCAL-OK 또는 LOCAL-PARTIAL
- ✅ cloud-only OCR / LLM PDF tool은 명시 LOCAL-BLOCKED (anchor 위반은 아니지만 sovereignty 사유)

**source-raw 역참조**: `raw/teammate-2-local-tool-integration-expert.md`
