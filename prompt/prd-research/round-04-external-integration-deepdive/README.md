---
type: index
round: round-04
purpose: 4차 라운드 인덱스 — 외부 연동 기술 축 심층조사
created: 2026-04-28
absolute-anchor:
  - 1-quality-first
  - 2-local-execution-only
  - 3-approval-before-final-output
  - domain-fixed-rule-openai-gemini-subscription-cli-only
status: completed
---

# round-04 — External Integration Deep-Dive (외부 연동 기술 축)

> **본 라운드는 PRD 본문이 아니다.** 8개 teammate 병렬 조사 결과(raw + distilled + cross-cutting)를 저장한 누적 자료다.

## 1. 조사 축

**`외부 시스템·도구·서비스 연동 — LLM 구독 CLI(2축, 도메인 고정 제약) + MCP 생태계(1축) + 로컬 CLI(1축) + 공공 데이터 소스(1축) + 데이터 흐름(1축) + 신뢰성·폴백(1축) + 사각지대(1축) = 8 teammate 변형`**

**상속 (1·2·3차 누적)**:
- round-01 Branch B(완전 오프라인 로컬) 채택
- round-02 anchor ②(데이터 외부 전송 ZERO) + 5축 기술·이론 결정
- round-03 8영역 코딩·구현 패턴
- **신규 anchor (사용자 4차 turn)**: OpenAI/Gemini는 *반드시 구독 CLI 인증* 경로만. API 키 경로 금지.

## 2. teammate 구성 (8 변형)

| # | role | LLM-축 | LOCAL 카운트 (ok/partial/blocked) | 비고 |
|---|---|---|---|---|
| 1 | mcp-server-specialist | MCP 생태계 + 커스텀 MCP 후보 | (raw 본문 참조) | framework Branch 1.1+1.2 결합 |
| 2 | local-tool-integration-expert | macOS CLI·PDF·OCR·browser·watch | (raw 본문 참조) | framework Branch 2.1+2.2 결합 |
| 3 | openai-subscription-cli-specialist | **도메인 고정 제약 — Codex CLI** | (raw 본문 참조) | framework Branch 3 분기 NEW (구독 CLI만) |
| 4 | gemini-subscription-cli-specialist | **도메인 고정 제약 — gemini-cli** | (raw 본문 참조) | framework Branch 3 분기 NEW (구독 CLI만) |
| 5 | public-data-source-connector | FDA/EMA/MFDS/ICH/PIC-S/PubMed/Wayback | (raw 본문 참조) | 도메인 임계 NEW (인용 deep-link) |
| 6 | data-flow-architect | 5 state surfaces + APFS atomic write + evidence chain DDL | (raw 본문 참조) | framework Branch 4.1+4.2 결합 |
| 7 | reliability-fallback-engineer | 인용 fail-fast / 보강 graceful + 폴백 체인 | (raw 본문 참조) | framework Branch 5.1+5.2 결합 |
| 8 | adversarial-coverage-auditor | 20개 미커버 축 + 11 사용자 결정 질문 + 5 충돌 예측 | (raw 본문 참조) | framework PHASE 4 별도 teammate화 (round-03 동일 패턴) |

## 3. 폴더 구조

```
round-04-external-integration-deepdive/
├── README.md                                         # 이 파일
├── 00-context/
│   ├── original-prompt.md                            # 사용자 4차 원본 지시
│   ├── assumption-axis.md                            # 채택 가정 축
│   ├── teammate-config.md                            # 8 teammate Agent prompt 원문
│   └── open-questions-for-user.md                    # 신규 8 + 이월 미해결 (Q-ω 신규 series)
├── raw/                                              # teammate 원문 (불변)
│   ├── teammate-1-mcp-server-specialist.md
│   ├── teammate-2-local-tool-integration-expert.md
│   ├── teammate-3-openai-subscription-cli-specialist.md
│   ├── teammate-4-gemini-subscription-cli-specialist.md
│   ├── teammate-5-public-data-source-connector.md
│   ├── teammate-6-data-flow-architect.md
│   ├── teammate-7-reliability-fallback-engineer.md
│   └── teammate-8-adversarial-coverage-auditor.md
├── distilled/                                        # teammate 요약 (1:1 source-raw)
│   ├── teammate-1-summary.md ~ teammate-8-summary.md
└── cross-cutting/                                    # 횡단 분석
    ├── self-validation-3layer.md                     # 1·2·3층위 자기 점검
    ├── parking-lot.md                                # 8 teammate 파킹로트 통합
    ├── inter-teammate-questions.md                   # 합의·충돌·미해결
    ├── conflicts-with-rounds-01-02-03.md             # 1·2·3차와의 정합·충돌·신규 박제
    ├── framework-deviation.md                        # framework 5×2 대비 8 변형 + 재실행 incident 박제
    └── subscription-cli-compliance-matrix.md         # 신규 kind — 도메인 고정 제약 매트릭스
```

## 4. 본 라운드의 한계 (사용자 결정 대기)

본 라운드는 **PHASE 1 조사**만 실행. PHASE 2(4 토론), PHASE 3(3 시나리오 — Full/Selective/Self-Contained), PHASE 4(통합 보고서) 미실행 — 1·2·3차 패턴과 동일.

**Q-ω 신규 사용자 결정 질문 8개** (`00-context/open-questions-for-user.md` 참조):
- ω-A License 확약 (Bash 호출 ToS), ω-C PII 처리, ω-D Audit retention, ω-E 내부 SOP 위치, ω-F 약전 라이선스, ω-G 한국어 우선순위, ω-I 출력 매트릭스, ω-J 구독 lapse 정책

**이월**: round-01 Q-α(부분), round-01 Q-γ/δ/ε/ζ, round-02 Q-η~ρ, round-03 Q-σ~ψ — 미해결 누적.

## 5. 다음 라운드 후보

- round-05: PHASE 2 외부 연동 토론 (4 가치관) — 본 8 teammate 결과 위
- round-05 대안: PHASE 3 시나리오 (Full Integration / Selective / Self-Contained)
- round-05 대안: 사용자 입력 라운드 (Q-ω + 이월 일괄 답변)
- round-05 대안: framework 원본 5×2 재실행 (8 변형 검증)
- round-05 대안: 누적 종합 (`synthesis/r01-r04-merge.md`)

→ 사용자 승인 후 결정.
