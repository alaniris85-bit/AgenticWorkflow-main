---
type: distilled
round: round-03
teammate-id: 5
teammate-role: verification-quality-coder
source-raw: ../raw/teammate-5-verification-quality-coder.md
distillation-method: "원문의 결론·핵심 표·Top-N·파킹로트만 추출. 새로운 종합·해석 없음."
distilled-by: claude-opus-4-7
created: 2026-04-27
axis-name: coding-implementation
local-execution-conflict: true
local-execution-note: "Quote-in-Context Verifier (다른 모델 패밀리) ⚠️LOCAL-PARTIAL 또는 ✅LOCAL-OK (Ollama 옵션). 결정적 검증기 LOCAL-OK. raw에서 상속."
local-execution-tag-counts:
  ok: 5
  partial: 1
  blocked: 0
---

# Teammate 5 — Verification & Quality Coder (Distilled)

> ⚠️ **요약 한정**: 원문은 [raw/teammate-5-verification-quality-coder.md](../raw/teammate-5-verification-quality-coder.md).

## 핵심 결론

**기존 4계층 게이트(L0/L1/L1.5/L2) + 5개 신규 검증기 결합**. 풀스택 답변당 40-60K 토큰 / 60-120초 — 비동기 참모 업무 허용. **녹색 뱃지 금지** — 증거 자체 노출이 사용자 보호 원칙.

## 기존 검증기 재사용 매핑 (원문 §1)

| 자산 | 재사용 |
|---|---|
| L0 Anti-Skip / L1 Verification Gate / L1.5 pACS / L2 @reviewer | 직접 재사용 |
| @fact-checker | 확장 (web → 로컬 PDF 캐시 repoint) |
| validate_traceability.py CT1-CT5 | 직접 재사용 (`[trace:source-pdf:page-N:bbox-id]`) |
| validate_translation.py T1-T9 | 직접 재사용 |
| validate_retry_budget.py RB1-RB3 | 직접 재사용 |
| validate_domain_knowledge.py DK1-DK7 | 재사용 (CFR/ICH taxonomy 모델링) |
| output_secret_filter.py | 재사용 (PHI/PII 누출) |

## Strict vs Selective per task (원문 §2)

| Task | 모드 |
|---|---|
| 규제 인입 (parse+chunk+embed) | **Strict** (한 번 검증, 캐시) |
| Retrieval top-k | Selective (sample 1-in-N) |
| Answer drafting | Selective (pACS만) |
| Citation insertion | **Strict** |
| Citation verification (bbox→quote) | **Strict, 결정적** |
| Trend digest | Selective, downgraded |
| Translation to KO | Strict 구조적 + Selective 의미 |

## 신규 검증기 5종 (원문 §3)

| 검증기 | 패턴 | 🏷️ |
|---|---|---|
| **A. Citation Faithfulness** | OCR(crop(page,bbox)) ≈ NFC(quote), Levenshtein≥0.97 | LOCAL-OK |
| **B. Source Existence** | SHA-256 매니페스트 일치 | LOCAL-OK |
| **C. Quote-in-Context** | ±2 문단 + 주장 → 부정 뒤집힘 검사 (다른 모델 권장) | LOCAL-PARTIAL |
| **D. Self-Consistency** | N=3 드래프트, citation Jaccard≥0.7 | LOCAL-OK |
| **E. Adversarial Reviewer** | reviewer.md + Citation Adversary lens, A(Attestability) 차원 | LOCAL-OK |

신규 스크립트: `validate_citations.py` (CF1-CF5), `validate_self_consistency.py`, `validate_source_cache.py` — `validate_traceability.py` 형태 그대로.

## 비용·지연 (원문 §4)

답변별: 40-60K tokens, 60-120s wall-clock.
- 드래프트 4.5K
- self-consistency × 3 (4.5K × 3 = 13.5K)
- reviewer 13K
- quote-in-context (5 cites × 2.5K = 12.5K)
- 결정적 Python (Faithfulness + Existence): 0 tokens, 1-2s/citation

verifier-loop divergence는 RB3 (max 10/15 ULW) 경계. **소진 후 자동 PASS 금지** — 명시적 인간 escalation.

## 규제 환각 패턴 8종 (원문 §5)

1. 가짜 §번호 (21 CFR §211.196 - 실재 §211.194)
2. 올바른 문서·잘못된 §
3. Superseded 버전 (1998 vs 2024)
4. **verbatim-but-out-of-context** (오직 C만 잡음)
5. 부정 뒤집힘 (permitted unless → permitted if)
6. Cross-jurisdiction 혼동 (FDA vs EU GMP)
7. Composite citation (두 단락 결합)
8. Plausible-but-fictional 가이드라인 (ICH Q14 §3.2.1.7)

문헌: GPT-4o 19.9% 인용 fabrication / GPT-4 의학 18% / Llama2 법률 88% / 인문 DOI 89%.

## Reverse Check (원문 §6)

- **상관 오류** — Quote-in-Context Verifier(C)와 answerer가 같은 모델 패밀리면 함께 fail. 다른 모델 패밀리(local Qwen/Llama) 권장.
- **verbatim-but-misleading** — A는 trivially pass, C가 low recall이면 "verified" 뱃지가 거짓 안심 제공 (no badge보다 나쁨).
- **Self-Consistency**는 진실 아닌 shared prior 보상.
- **녹색 뱃지 금지** — 검증기별 결과 노출.

## 파킹 로트 (원문 §7)

- 다른 모델 패밀리 검증기 (Ollama Qwen/Llama)
- Counterfactual verifier (negation flip 가드)
- PDF integrity hook (digital vs scanned 라우팅)
- Audit trail SOT (`answer.audit.json` per answer)
- No-green-badge UI 원칙 user manual 명문화
- 신규 스크립트: validate_citations.py, validate_self_consistency.py, validate_source_cache.py
