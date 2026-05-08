---
type: context
context-kind: open-questions
round: round-04
created: 2026-04-28
new-questions: 8  # Q-ω-A ~ Q-ω-J (B/H 결번)
inherited-unresolved: round-01: [Q-α-부분, Q-γ, Q-δ, Q-ε, Q-ζ]; round-02: [Q-η ~ Q-ρ 11건]; round-03: [Q-σ ~ Q-ψ 6건, Q-λ]
total-pending: 30+
purpose: 사용자 결정 대기 — PRD 본문 작성 진입 전 닫혀야 하는 변수
---

# round-04 — 사용자 결정 대기 질문

본 파일의 모든 질문이 닫히기 전 PRD 본문 작성 진입 금지(절대 기준 ③).

## 신규 — Q-ω 시리즈 (4차에서 처음 식별)

### Q-ω-A · License 확약 (subscription-CLI ToS interpretation)

> Claude Code가 **OpenAI Codex CLI / Gemini CLI를 Bash 서브프로세스로 호출하는 행위**가 사용자의 ChatGPT Plus/Pro·Google AI Pro/Ultra 구독 약관과 일관된다고 사용자가 인정하는가?

**근거 (T3, T4, T8)**:
- OpenAI ToS §"automatically or programmatically extracting Output"은 *cookie-session reverse-engineering* 대상. **공식 Codex CLI는 sanctioned client**.
- Google ToS는 *third-party software accessing OAuth token* 명시 금지. 공식 `gemini` 바이너리 서브프로세스 호출은 그 항에 해당 안함.
- 그러나 양 사 어느 쪽도 "Claude (다른 LLM)이 자사 CLI를 호출"을 명시 허용한 문서 없음.

**결정 형식**: License 확약 문서를 PRD에 첨부할지(`LICENSE_ATTESTATION.md`), 또는 사용자가 수동으로 매 세션 확인할지.

### Q-ω-C · PII 처리 (default-on PII scrubber?)

> adverse-event 환자 식별자, 임상 narrative, FAERS 데이터가 시스템에 진입할 가능성이 있는가? 있다면 PII 스크러버 default-on?

**근거 (T8)**: GDPR Art. 9 (special category), HIPAA Safe Harbor 18 식별자. PII 누출 시 audit 책임은 사용자.

**옵션**:
- ω-C-1: PII 입력 가능성 ZERO → 스크러버 off, 단순 워크플로우
- ω-C-2: PII 입력 가능 → 스크러버 default-on (Apple Intelligence on-device LLM 또는 Presidio 로컬)
- ω-C-3: PII 입력 가능 + 추가 격리 (별도 sandbox 디렉터리, 별도 SOT)

### Q-ω-D · Audit retention 기간

> audit log·evidence chain·archive 보존 기간은?

**근거 (T8, T6)**: FDA biologics 통상 batch record + 1년 또는 product life + 1년. 21 CFR Part 11 §11.10(e) "as long as the predicate rule requires".

**옵션**: ω-D-1: 1년 / ω-D-2: 5년 / ω-D-3: 7년 (FDA biologics typical) / ω-D-4: 무기한 (디스크 한도까지)

### Q-ω-E · 내부 SOP 위치

> 회사·클라이언트 내부 SOP는 어디에 있는가? Notion / Confluence / SharePoint / 로컬 PDF 폴더 / Google Workspace?

**근거 (T8, T1)**: 위치에 따라 MCP·auth 설계 분기. SharePoint는 corp VPN+ADFS 없으면 LOCAL-BLOCKED.

**옵션 매트릭스**: ω-E-1: 로컬 PDF 폴더만 / ω-E-2: Notion (이미 MCP 있음) / ω-E-3: Confluence (커스텀 MCP 필요) / ω-E-4: SharePoint (LOCAL-BLOCKED 가능성) / ω-E-5: 혼합

### Q-ω-F · 약전 (Pharmacopoeia) 라이선스

> 조직이 USP-NF Online / Ph.Eur EDQM / JP English 좌석 라이선스를 보유하는가?

**근거 (T5)**: 양 약전 모두 paywalled (Ph.Eur는 2025-06부터 online-only 구독). 라이선스 없이 전문 인용 = 저작권 위반.

**옵션**: ω-F-1: 없음 → 약전 인용 금지, 공개 요약만 / ω-F-2: USP-NF만 / ω-F-3: 셋 모두 / ω-F-4: 사용자 수동 PDF 공급 (frontmatter `user-supplied-license` 박제)

### Q-ω-G · 한국어 우선순위 정책

> MFDS 영문 번역은 30–90일 지연 발행. 즉시 비공식 번역 인용 / 공식 영문 대기 / DeepL flag 표시 중?

**근거 (T5, T8)**: 컨설팅 deliverable에서 비공식 번역의 인용 정확도 책임 소재.

**옵션**: ω-G-1: 즉시 비공식 번역 + `[unofficial translation]` banner 의무 / ω-G-2: 공식 영문 발행까지 대기 / ω-G-3: 사용자 매번 결정 (interactive)

### Q-ω-I · 출력 매트릭스

> 출력 포맷은? 내부=Markdown, 클라이언트=DOCX, 규제 제출=PDF/A-3?

**근거 (T8, T2)**: pandoc reference-doc 템플릿, weasyprint PDF/A-3 archival, mermaid 정적 SVG 사전 렌더 — 모두 출력 매트릭스에 의존.

**옵션**: ω-I-1: Markdown만 / ω-I-2: Markdown + DOCX / ω-I-3: Markdown + DOCX + PDF/A-3 (규제 제출 대비) / ω-I-4: 그 외

### Q-ω-J · 구독 lapse 정책

> 세션 중 ChatGPT/Google AI 구독이 lapse하면 fail-fast 또는 Claude-only 자동 전환?

**근거 (T7)**: 구독-CLI 인증 실패 시 자동 폴백이 사용자 anchor를 흔들지 않도록 설계.

**옵션**: ω-J-1: fail-fast (refusal_reason 박제 후 답변 거부) / ω-J-2: Claude-only 자동 폴백 + banner 의무 / ω-J-3: 사용자 매번 결정

---

## 이월 미해결 — round-01 (5건)

| 코드 | 질문 | 영향 |
|---|---|---|
| Q-α (부분) | 시스템의 도메인 (의료기기 / 제약 / 식품 / 화학) | round-01·02·03·04 모두 미상 — 4차에서도 미해소 |
| Q-γ | 사용자의 하드웨어 (M-series Mac 사양·RAM·디스크) | T1·T2·T6 모두 macOS 26.2 Apple Silicon 가정. 미상 시 LOCAL-OK 일부 흔들림 |
| Q-δ | EU GMP Annex 22 시행 시점·범위 | T7·T8 audit 보존·tamper-evidence 요구 영향 |
| Q-ε | CSV (Computer System Validation) 방향 | T6 evidence chain DDL 형태 영향 |
| Q-ζ | 페르소나 명확화 (P1·P2·P3·P4 중) | 모든 teammate가 가정 |

## 이월 미해결 — round-02 (11건, Q-η ~ Q-ρ)

(round-02 `00-context/open-questions-for-user.md` 원본 참조 — 본 4차 라운드는 미해소 그대로 보존)

## 이월 미해결 — round-03 (7건, Q-σ ~ Q-ψ + Q-λ)

(round-03 `00-context/open-questions-for-user.md` 원본 참조 — 본 4차 라운드는 미해소 그대로 보존)

---

## 우선순위 (PRD 본문 작성 전 필수)

| 우선 | 질문 | 닫지 않으면 PRD 어느 섹션 작성 불가? |
|---|---|---|
| **P0** | Q-ω-A License 확약 | §AUTH 전체 — Codex/Gemini 호출 합법성 |
| **P0** | Q-ω-J 구독 lapse 정책 | §RUN 폴백 체인 |
| **P0** | Q-α 도메인 명확화 | §DOMAIN COVERAGE 전체 (의료기기/제약/식품/화학 별 규제 범위 다름) |
| **P1** | Q-ω-D Audit retention | §AUDIT 보존·로그 회전 |
| **P1** | Q-ω-F 약전 라이선스 | §CITE 약전 인용 가능 여부 |
| **P1** | Q-ω-E 내부 SOP 위치 | §MCP 인벤토리 (Notion/Confluence/PDF) |
| **P2** | Q-ω-C PII 처리 | §SEC PII 스크러버 default 설정 |
| **P2** | Q-ω-G 한국어 정책 | §I18N 번역 banner 의무 |
| **P2** | Q-ω-I 출력 매트릭스 | §EXPORT pandoc 템플릿 종류 |
| **P3** | Q-γ/δ/ε/ζ (이월) | NFR/페르소나 |
| **P3** | Q-η~ψ (이월) | (round-02·03 referent) |

P0 3건이 닫히기 전 PRD 본문 작성 절대 금지.
