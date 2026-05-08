---
type: context
context-kind: open-questions
round: round-03
created: 2026-04-27
purpose: 본 라운드 종료 시점에 사용자 결정이 필요한 변수 목록. 종합·PRD 진입 전 닫혀야 할 항목 박제.
local-execution-conflict: false
inherited-from-round-01: ["Q-α"]   # Q-β는 r02 anchor ②로 닫힘. Q-γ/δ/ε/ζ는 r02에서 이월된 채로 본 라운드도 미해소
inherited-from-round-02: ["Q-α-domain", "Q-γ", "Q-δ", "Q-ε", "Q-ζ", "Q-η", "Q-θ", "Q-ι", "Q-κ", "Q-λ", "Q-μ", "Q-ν", "Q-ξ", "Q-ο", "Q-π", "Q-ρ"]
new-questions-this-round: 6
---

# Round 03 — Open Questions for User

본 라운드 8 teammate 보고 + 3층위 점검에서 식별된 **사용자 결정 대기 변수**.
1·2차 미해소 항목 + 본 라운드 신규 6개를 통합.

> ⚠️ **이 질문들이 닫히기 전 PRD.md 본문 작성 진입 금지** (절대 기준 ③).

---

## 1·2차에서 이월된 미해소 변수 (요약 — 상세는 각 라운드 파일 참조)

- **Q-α (도메인 명확화)** — 의료기기/제약/식품/화학/백신/바이오 중 어느 것? (1차 식별, 2차에서 부분 해소되었으나 도메인 미상)
- **Q-γ (사용자 컴퓨팅 자원)** — Mac 모델·RAM·디스크. 본 라운드 RAG 스택 결정에 직결 (BGE-M3 2.3GB + 리랭커 + 페이지 캐시 GB 단위).
- **Q-δ (기존 코퍼스·자산)** — 사내 SOP·심사의견서·회의록 보유 여부·형식.
- **Q-ε (답변 형식·언어)** — 한국어/영어/혼합? 답변 길이 선호?
- **Q-ζ (사용자 기술 숙련도)** — Python·Bash 운영 가능성 → 부트스트랩·디버그 난이도 결정.
- **Q-λ (anchor ② 의미 재확인)** — "데이터·코퍼스만 로컬" vs "추론까지 100% 로컬" — Claude Code Max 자체가 클라우드 추론이므로 후자이면 시스템 전면 재설계.

(Q-η~ρ 11개 신규는 round-02 파일 참조 — 본 라운드와 직결되는 것은 Q-λ 외 부분적.)

---

## 본 라운드 신규 사용자 결정 변수 (6개)

### Q-σ — Anthropic API egress of confidential question text (T8 Top-1 갭)
- **상태**: 미해소 (HIGH — 1·2차 미언급).
- **질문**: 사내 InfoSec이 *질문 텍스트 + SOP 발췌의 Anthropic API 송출*을 승인했는가?
- **영향**: 미승인 시 (a) 사전 redactor sub-agent 필수 또는 (b) 로컬 LLM(Ollama+Qwen/Llama) 폴백 필수 — v1 범위 ↔ v2 deferral 결정.
- **근거**: 기존 `output_secret_filter.py`는 *출력*만 필터. 프롬프트 송출은 미보호.
- **의존성 — 다음 라운드 트리거 가능성**: 미승인 답변 시 round-N에서 로컬 LLM 추론 라운드 별도 트리거.

### Q-τ — 회고적 질의(as-of date) 필요 여부 (T8 Top-2 갭)
- **상태**: 미해소.
- **질문**: 답변이 *과거 시점의 규정으로* 판단해야 하는 회고적 질의를 다루는가? (예: "2024 배치가 당시 규정으로 적합했는가?")
- **영향**: 필요 시 lifecycle 태깅(effective_date·valid_from·valid_to·supersedes)이 *하드 요구사항*. 단순 RAG로 해결 불가 → 임시 코퍼스 스냅샷·시점 인식 retrieval 필수.
- **근거**: T2 Local RAG가 식별한 "supersession contamination" 실패 모드. T8 G3.

### Q-υ — 인바운드 채널 (T8 갭 G15)
- **상태**: 미해소.
- **질문**: 상사·유관부서가 어떻게 질문을 던지는가? (a) 사용자가 직접 Claude Code에 입력(중계자) (b) Telegram/Slack/카톡/이메일로 도착 → 자동 수신·답변 시스템 필요?
- **영향**: (b)이면 telegram skill 활용 + 인증·접근 제어 + 응답 채널 양방향 구현 필수. v1 범위 결정 변수.
- **근거**: 기존 하네스에 telegram:configure/access 스킬이 harness 레벨로만 존재 — 워크플로우 브리지는 미구현.

### Q-φ — 토큰·달러 예산 cap (T8 갭 G12)
- **상태**: 미해소.
- **질문**: 답변별·일별·월별 토큰 또는 USD 예산 cap?
- **영향**: T5의 풀스택 verifier 루프(self-consistency × 3 + reviewer + quote-in-context per citation)는 답변당 40~60K 토큰. Opus 가격 기준 50 질문/일 = 실질 비용. cap 정의 없으면 verifier 루프 깊이 결정 불가능.
- **근거**: T5 비용 현실 + T8 G12.

### Q-χ — 답변 정식 기록물화 의무 (T8 갭 G19)
- **상태**: 미해소.
- **질문**: 답변이 사내 감사·규제 감사 시 제출 가능한 *정식 기록물*(PDF + content hash + timestamp)이어야 하는가? 아니면 informal 답변?
- **영향**: 정식이면 PDF 출력 + SHA-256 + (선택) 디지털 서명 + 보관 정책 PRD 필수. 비정식이면 markdown 출력으로 충분.
- **근거**: T8 G19. QA 도메인은 전형적으로 감사 대상.

### Q-ψ — 다국어 인용 verbatim 정책 (T8 갭 G9 + T3·T5 합의)
- **상태**: 미해소.
- **질문**: 한국어 질문 ↔ 영어 규정 인용 시, 인용 텍스트는 *원문 언어 그대로 verbatim 보존*하고 번역은 footnote로? 또는 인용도 번역?
- **영향**: 권고는 *verbatim 비번역* (T3·T5 합의 + T8 G9). 사용자 확인 필요. 변경 시 인용 검증 알고리즘(NFC verbatim 비교) 변경 필요.
- **근거**: T3 verifier loop pseudocode. T5 negation flip 위험. T8 G9.

---

## 사용자가 답해야 닫히는 변수 우선순위 (PRD 진입 전)

| 우선순위 | 변수 | 미답 시 영향 |
|---|---|---|
| BLOCKING | Q-α (도메인) | RAG 코퍼스·권위 위계·언어 비율 결정 불가 |
| BLOCKING | Q-σ (API egress 승인) | v1 아키텍처(API vs 로컬 LLM 폴백) 결정 불가 |
| BLOCKING | Q-λ (anchor ② 의미) | 시스템 전체 재설계 vs 현 설계 결정 |
| HIGH | Q-γ (자원) | 도구 채택 폭 결정 |
| HIGH | Q-υ (채널) | UX 범위·인증 PRD 섹션 결정 |
| HIGH | Q-φ (예산) | verifier 루프 깊이 결정 |
| HIGH | Q-τ (as-of date) | RAG schema 결정 |
| MED | Q-χ (정식 기록물) | 출력 산출물 결정 |
| MED | Q-ψ (verbatim 정책) | 인용 검증 알고리즘 결정 |
| MED | Q-δ (기존 코퍼스) | v1 인입 범위 결정 |
| LOW | Q-ε, Q-ζ | UX·DX 미세 조정 |

---

## 본 라운드 미해소 항목이 다음 라운드에 미치는 영향

- **Q-σ 미승인 답변 시**: round-N에서 *로컬 LLM 추론 라운드* 트리거 필요 (Ollama+Qwen2.5/Llama3 + 임베딩+리랭커 stack 검증). 본 3차 조사가 이 가능성을 미리 식별만 했고 깊이 미수행.
- **Q-α 도메인 답변 시**: round-N에서 *도메인 특화 라운드* 트리거 가능 (해당 도메인의 권위 위계·KFDA notification·ICH guidelines 매핑).
- **Q-υ (b) 답변 시**: round-N에서 *채널 브리지 라운드* 트리거 가능 (telegram skill 확장).
- **6개 신규 변수 모두 답변 + 1·2차 이월 모두 답변 시**: synthesis 진입 가능.
