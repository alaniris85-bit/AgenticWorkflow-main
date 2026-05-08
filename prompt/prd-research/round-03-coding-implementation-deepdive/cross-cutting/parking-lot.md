---
type: cross-cutting
analysis-kind: parking-lot
round: round-03
sources:
  - ../raw/teammate-1-workflow-orchestration-architect.md
  - ../raw/teammate-2-local-rag-specialist.md
  - ../raw/teammate-3-citation-page-capture-specialist.md
  - ../raw/teammate-4-skills-hooks-commands-developer.md
  - ../raw/teammate-5-verification-quality-coder.md
  - ../raw/teammate-6-state-recovery-coder.md
  - ../raw/teammate-7-web-research-integrator.md
  - ../raw/teammate-8-adversarial-coverage-auditor.md
created: 2026-04-27
purpose: 8 teammate 파킹 로트를 카테고리별로 통합. 종합 단계에서 미해결·범위 외 항목 식별용
local-execution-conflict: true
local-execution-note: "파킹 로트에 ❌LOCAL-BLOCKED 후보 (FDAzilla 구독, Naver Clova MCP) 포함 — 식별 목적, 권고 아님."
---

# Round 03 — Parking Lot (8 Teammate Aggregation)

> ⚠️ 본 파일은 *현재 라운드 범위 외* 발견을 카테고리별로 박제한다. 일부는 4-5차 라운드 트리거 후보, 일부는 PRD 본문 작성 시 흡수.

## 카테고리 A — 외부 도구·MCP·통합

| 항목 | 출처 | 비고 | 🏷️ |
|---|---|---|---|
| pdf-index MCP 서버 (다중 세션 공유) | T1 | LOCAL-OK 가능 | OK |
| Naver/Daum 검색 MCP (custom 필요) | T7 | 한국 소스 커버리지 | LOCAL-PARTIAL |
| Notion sync (mcp__claude_ai_Notion__notion-create-pages) | T7 | 트렌드 digest 외부 surface | LOCAL-PARTIAL |
| FDAzilla / Redica 구독 비용편익 | T7 | 페이월 — LOCAL-BLOCKED | BLOCKED |
| Bash CLI vs MCP for RAG 통합 | T2 | baseline 측정 후 결정 | OK |
| Playwright MCP 본 하네스 미확인 | T7 | 설치 필요 | OK |

## 카테고리 B — 도메인 지식·규제·페이월

| 항목 | 출처 | 비고 |
|---|---|---|
| 도메인 명확화 (의료기기/제약/식품/화학/백신/바이오) | T2, T8 | Q-α 미해소 |
| HTML-only 규정 (law.go.kr) — 헤드리스 Chromium + WARC | T3 | 별도 조사 필요 |
| 페이월 규정 (Westlaw-Korea, KISO members-only) | T3 | locally-cached PDF가 유일 증거 |
| 한국 OCR 한자 혼용 옛 규정 정확도 | T2 | 수동 review queue |
| Korean QA 커뮤니티 큐레이션 (KoNECT, KDRA, 식약처 Q&A) | T7 | Google index 부족 |
| 규제 amendments auto-detection (RSS/API watchers) | T8 | G10 active version |
| 규제 fine-tuning (KO/EN bilingual corpus) | T8 | G9 deep-fix |
| 도메인 KG / GraphRAG (Docling 섹션 트리 → Neo4j) | T2 | baseline 후 결정 |

## 카테고리 C — 검증·평가·관측성

| 항목 | 출처 | 비고 |
|---|---|---|
| Golden eval set (과거 supervisor 질문 + 정답 인용) | T2, T8 | G6 — 신뢰 선언 전 필수 |
| 다른 모델 패밀리 verifier (Ollama Qwen/Llama) | T5 | 상관 오류 회피 |
| Counterfactual verifier (negation flip 가드) | T5 | — |
| PDF integrity hook (digital vs scanned 라우팅) | T5 | 인입 시점 |
| Audit trail SOT (`answer.audit.json` per answer) | T5 | QA defensibility |
| No-green-badge UI 원칙 user manual | T5 | — |
| 신규 검증기 스크립트 — `validate_citations.py`, `validate_self_consistency.py`, `validate_source_cache.py` | T5 | `validate_traceability.py` 형태 |
| Per-Q&A immutable JSONL trace (content-hashed) | T8 | G11 |
| Anthropic batch API 야간 regression | T8 | G6+G12 최적화 |
| Snapshot 재현성 SQLite 원장 (`{query, retrieved_chunk_ids, doc_versions, model_hashes, timestamp}`) | T2 | — |
| Diff detection (silent revision — 동일 URL, 신규 콘텐츠) | T7 | sha256 mismatch alert |
| Verifier override 워크플로우 (충돌 시 ADR) | T6 | — |
| 트렌드 digest 신뢰도 점수 (recency + source authority) | T4 | v2 ML scoring |

## 카테고리 D — 보안·컴플라이언스·공급망

| 항목 | 출처 | 비고 |
|---|---|---|
| 인용 PDF 라이선싱 per-doc registry | T8 | G2 |
| pip install + MCP 공급망 (uv lockfile + 해시 핀) | T8 | G18 |
| PIPA + 약사법 데이터 처리 posture (DPA) | T8 | G17 |
| 회사 InfoSec 데이터 클래스 sign-off | T8 | G1 |
| Anthropic API egress redactor (사전 검증) | T8 | G1 — output_secret_filter는 출력만 |

## 카테고리 E — 운영·UX·채널

| 항목 | 출처 | 비고 |
|---|---|---|
| Bootstrap 스크립트 (uv lockfile + brew bundle + 모델 사전 다운로드 + checksum) | T8 | G7 |
| 백업/복원 `.sh` 스크립트 (tar + 암호화) | T6, T8 | G16 |
| Telegram/Slack/카톡/email 인바운드 브리지 | T1, T8 | G15 — telegram skill 확장 |
| AskUserQuestion 모호성 disambiguation | T1 | retriever 충돌 시 |
| 음성 입력 (channel × multilingual × privacy) | T8 | defer |
| 답변 PDF + content hash + timestamp 출력 | T8 | G19 |
| Cross-machine `file://` 깨짐 — local mini-HTTP 또는 base64 PNG | T3 | — |
| Skim + AppleScript 헬퍼 setup 번들 | T3 | Preview.app 우회 |
| Apple Vision OCR 폴백 | T3 | LOCAL-OK, 빠름 |
| Predictive citation guard hook | T1 | re-ingested 페이지 가드 |
| DKS (Domain Knowledge Structure) Research phase 와이어링 | T1 | medical/legal SKILL.md |

## 카테고리 F — UX 디자인·미세 조정

| 항목 | 출처 | 비고 |
|---|---|---|
| Cross-question 중복 제거 (UX 결정) | T6 | — |
| 트렌드 digest UI HTML 대시보드 | T6 | — |
| 다중 PDF 인용 disambiguation (`[Source: filename#page42]`) | T4 | v2 |
| Evidence PNG retention 정책 (90일 후 archive) | T6 | — |
| Corpus 시맨틱 버전 ("Q1-2026-update") | T6 | SHA-256 외 추가 |
| citation_id + timestamp 워터마크 (tamper-evidence) | T3 | — |
| 토큰 예산 ~6-8K/질의 (cumulative cost 모니터링) | T2 | — |
| Concurrency rate-limit policy per domain (FDA ≤1 req/sec) | T7 | — |
| 스냅샷 git-LFS vs object store | T7 | — |
| 임베딩 dedup 모델 (KoSimCSE vs multilingual-e5) | T7 | — |

## 카테고리 G — 아키텍처·로드맵·로컬 LLM 폴백

| 항목 | 출처 | 비고 |
|---|---|---|
| Agent Swarm vs Sequential pipeline (v1 sequence, v2 parallel async) | T4 | — |
| **로컬 LLM 폴백 (Ollama + Qwen2.5/Llama3 + 임베딩+리랭커)** | T8 | Q-σ 미승인 시 v2 우선 — round-N 트리거 후보 |
| Multi-Mac CRDT-aware sync | T8 | G16 deep-fix |
| 규제 taxonomy 형식 (YAML pre-built vs API real-time) | T4 | v1 YAML, v2 API |
| Offline 규제 업데이트 cadence (manual quarterly vs cron) | T4 | — |

## 통계

- T1 파킹: 5
- T2 파킹: 5
- T3 파킹: 4 + 1 미해결 표명
- T4 파킹: 5
- T5 파킹: 6 + 3 신규 스크립트 명세
- T6 파킹: 5
- T7 파킹: 7
- T8 파킹: 6
- **합계 raw**: 47개 항목 (중복 제거 전)
- **카테고리 통합 후**: 60개 (일부 항목 다중 출처 → 명시적 통합)

## 라운드-N 트리거 후보 (4-5차)

본 파킹 로트에서 즉시 라운드 트리거 후보:
- **카테고리 G "로컬 LLM 폴백"** — Q-σ 미승인 답변 시 우선 진입
- **카테고리 C "Golden eval set"** — PRD 진입 전 별도 라운드 강력 권고
- **카테고리 D "InfoSec API 송출 승인 + 규제 PDF 라이선싱 registry"** — 컴플라이언스 라운드 후보
- **카테고리 B "도메인 명확화"** — 사용자 입력 라운드
