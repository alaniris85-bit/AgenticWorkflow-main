---
type: distilled
round: round-03
teammate-id: 8
teammate-role: adversarial-coverage-auditor
source-raw: ../raw/teammate-8-adversarial-coverage-auditor.md
distillation-method: "원문의 갭 목록·Top 5·횡단 우려·사용자 질문·파킹로트만 추출. 새로운 종합·해석 없음."
distilled-by: claude-opus-4-7
created: 2026-04-27
axis-name: coding-implementation
local-execution-conflict: true
local-execution-note: "G1 (API egress) + G17 (PIPA/약사법) 직접 anchor ② 충돌 — Q-σ/Q-λ 사용자 답변 필수. raw에서 상속."
local-execution-tag-counts:
  ok: 0  # 갭 식별 — LOCAL 태그 카운트 부적용
  partial: 0
  blocked: 0
---

# Teammate 8 — Adversarial Coverage-Gap Auditor (Distilled)

> ⚠️ **요약 한정**: 원문은 [raw/teammate-8-adversarial-coverage-auditor.md](../raw/teammate-8-adversarial-coverage-auditor.md).

## 핵심 결론

**20개 갭 식별 + Top 5 가장 빠뜨릴 위험**. 모두 "결과물이 그럴듯해 보여서 잘못을 탐지 못 함" 패턴. PRD 미반영 시 시스템 출시 후 발각.

## 갭 20개 (원문 §1)

### HIGH (7)
| ID | 갭 | 🏷️ | PRD 섹션 |
|---|---|---|---|
| G1 | Anthropic API egress of confidential question text | LOCAL-PARTIAL | §Security/Data-Handling |
| G2 | 규제 PDF 라이선싱·재배포 (ISO/IEC/USP/ASTM/PIC/S 유료) | LOCAL-OK | §Corpus Governance |
| G3 | 규제 lifecycle + as-of date 산술 | — | §Knowledge-Base Schema |
| G4 | Authority hierarchy (statute > reg > guidance > FAQ) | — | §Answer Composition Rules |
| G5 | "I don't know" UX + 추상 계약 | — | §Failure Communication |
| G6 | Eval set / golden citation regression | — | §Quality Assurance & Eval |
| G7 | Bootstrap (Apple Silicon vs Intel, MPS, Homebrew, uv lockfile) | LOCAL-OK | §Operations/Bootstrap |

### MED (8)
| ID | 갭 | 🏷️ | PRD 섹션 |
|---|---|---|---|
| G8 | 자원 천장 (16GB Mac choke) | LOCAL-PARTIAL | §Performance Budget |
| G9 | KO↔EN 다국어 roundtrip drift | — | §Multilingual Protocol |
| G10 | Stale-cache detection 신선도 프로브 | — | §Corpus Freshness |
| G11 | Per-query immutable trace + forensics | — | §Observability |
| G12 | 비용·할당량 verifier 루프 | — | §Cost Governance |
| G13 | 두 규정 충돌 명시화 | — | §Answer Composition Rules |
| G14 | Supervisor 피드백 캡처 | — | §Feedback Loop |
| G15 | 인바운드 채널 (Slack/Telegram/email 브리지 부재) | — | §UX Surface/Channels |

### LOW (5)
| ID | 갭 | 🏷️ | PRD 섹션 |
|---|---|---|---|
| G16 | 백업·머신 스왑·멀티-Mac sync | LOCAL-OK | §Operations/Backup |
| G17 | PIPA/GDPR/HIPAA 컴플라이언스 | LOCAL-PARTIAL | §Compliance |
| G18 | pip install + MCP 공급망 (typo-squat) | — | §Supply-Chain Security |
| G19 | 답변 정식 기록물화 (PDF + hash + timestamp) | LOCAL-OK | §Output Artifacts |
| G20 | Timezone 규율 (KST vs corpus UTC) | — | §Knowledge-Base Schema |

## Top 5 가장 빠뜨릴 (원문 §2)

1. **G1 API egress** — RAG 팀이 retrieval 보안만 생각, 프롬프트 송출 미보호. IT 감사 발각.
2. **G3 lifecycle/as-of date** — RAG 기본은 "latest text", QA는 회고적. 조용히 잘못된 정답.
3. **G4 authority hierarchy** — 코사인 유사도는 binding force 모름. 답변이 *그럴듯하게* 보임.
4. **G5 "I don't know" UX** — verifier 루프가 거부 대신 그럴듯한 인용 *제조*.
5. **G6 골든 eval set** — 코퍼스 업데이트 후 드리프트 정량화 불가능.

## 횡단 우려 (원문 §3)

- **Compliance × RAG × State × Observability** = G1+G2+G11+G17 → 단일 spine 필요
- **Temporal correctness × RAG × Citation × Verifier** = G3+G10+G20 → 동일 effective_date 필드 공유
- **Quality gates × Cost × Abstention** = G5+G12 → 같은 retry-budget 노브 양면, 한 메커니즘으로 통합
- **Multilingual × Citation × Authority** = G4+G9 → KO 구속력 EN 번역 시 authority rank 뒤집힘

## 사용자 답변 필수 6개 (원문 §4)

1. 산업 도메인 (pharma GMP / 의료기기 / 화장품 / 식품 / 반도체)
2. **InfoSec API 송출 승인 여부** (미승인 시 redactor 또는 로컬 LLM 필수)
3. 인바운드 채널 (Claude Code 직접 / Telegram-Slack 자동 응답)
4. 회고적 질의 필요 (lifecycle 태깅 hard requirement 결정)
5. 일/월 토큰·USD cap
6. PDF 정식 기록물화 의무

## 파킹 로트 (원문 §5)

- 임베딩 fine-tuning (G9 deep-fix)
- 자동 amendments 감지 (G10 active)
- CRDT-aware 멀티-Mac sync (G16 deep-fix)
- 음성 입력 (defer)
- Anthropic batch API 야간 eval (G6+G12 최적)
- **로컬 LLM 폴백 (Ollama+Qwen/Llama)** — Q-σ 미승인 시 v2 우선 진입

## 검토 repo 경로

`.claude/settings.json`, `.claude/hooks/scripts/output_secret_filter.py` (cloud token만 — PII/PHI/regulation-IP 패턴 없음, post-hoc), `.claude/hooks/scripts/query_workflow.py` (workflow 관측성, per-Q&A trace 아님), `translations/glossary.yaml`, `.claude/skills/` (workflow-generator + doctoral-writing만 — RAG/PDF/telegram 브리지 없음)
