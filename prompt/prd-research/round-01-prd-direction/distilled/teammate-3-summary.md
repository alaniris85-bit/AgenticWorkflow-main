---
type: distilled
round: round-01
teammate-id: 3
teammate-role: operator-analyst
source-raw: ../raw/teammate-3-operator-analyst.md
distillation-method: "원문의 결론·핵심 표·Top-N·파킹로트만 추출. 새로운 종합·해석 없음."
distilled-by: claude-opus-4-7
created: 2026-04-26
local-execution-conflict: true
local-execution-note: "Branch A v1 출시 권고(P1 한정). raw에서 상속."
---

# Teammate 3 — Operator Analyst (Distilled)

> ⚠️ **요약 한정**: 원문은 [raw/teammate-3-operator-analyst.md](../raw/teammate-3-operator-analyst.md). 페르소나 4명 × 여정 5단계 마찰 상세는 raw 참조 의무.

## 핵심 결론 (원문 §4)

**P1(1인 컨설턴트)을 공통 우선 페르소나로**. **두 Branch는 동일 페르소나의 옵션이 아니라 서로 다른 페르소나에 매칭되는 별개 product line**.

**PRD 권고**: Branch A를 **v1으로 우선 출시**(P1 단일, NDA 안내), Branch B를 **v2 별도 트랙**으로 병행 R&D. v1·v2는 **동일 코퍼스·sub-agent 정의·hooks** 공유 + LLM backend만 교체 가능 추상화 레이어.

## 페르소나 4명 적합도 매트릭스 (원문 §1)

| 페르소나 | Branch A | Branch B | 비고 |
|---|---|---|---|
| **P1** 1인 QA/RA 컨설턴트 (전문가, IT 중급) | ★★★★ | ★★★ | 양 Branch 수용. NDA 조건부. 시간당 단가 $150-300 |
| **P2** 중소 바이오텍 인하우스 QA Manager | ★ | ★★★★ | A 사실상 차단(IT 보안). 한국 시장 시리즈 B-C 바이오텍 |
| **P3** 학계 연구자 / R&D 단계 | ★★★★ | ★★★ | A 선호(예산 제한). 도메인 fit 부분적 |
| **P4** CRO/CMO QA 부서 | ★★ | ★★★★★ | A 계약상 차단. 본 시스템 정의(단독 실행) 초과 |

## 사용자 여정 5단계 마찰 요약 (원문 §2)

### Stage 1: 설치
- Branch A: P1 npm/Node 마찰(이탈 15-20%), P2 IT 정책 위반(이탈 70%+)
- Branch B: P1 Ollama 양자화·GPU 튜닝 마찰(첫 실행 4-8h, 30-40% 포기)

### Stage 2: 초기 설정 (도메인 코퍼스 로딩)
- 수백 PDF 정리 부담: P1 1-2주, P2 2-4주(누가? 미해결), P3 1주, P4 클라이언트 분리 별개 프로젝트
- CLAUDE.md 직접 편집: P1·P3 가능, P2·P4 부담
- sub-agent 정의: 사실상 P3만 자력 가능

### Stage 3: 첫 실행
- **추천 첫 워크플로우**: SOP 갭 분석 (즉시 가치 인식)
- Branch A: API 비용 가시성 부족, 한국어 번역 품질 저하 우려
- Branch B: 첫 추론 30-60초 대기 (KV cache warm-up), 영문 규제 정확도 GPQA·MedQA 30-40% 손실

### Stage 4: 반복 사용
- 신뢰도 검증: 모든 페르소나 공통 마찰. 인용 검증 sub-agent 별도 정의 필요
- Branch B 환각률 70B 모델은 Claude 대비 2-3배 높음

### Stage 5: 확장
- 새 도메인·SOP 등록·멀티 클라이언트 분리: P1·P3만 자력. P2·P4 별도 indexing daemon·context isolation 필요

## 규제 도메인 특수 마찰 (원문 §3)

### 신뢰성 부담 — UX 요구사항
- 모든 산출물 자동 워터마크: "AI-generated draft. Requires QA Manager review and approval."
- ALCOA+ Attributable: AI 작성자 + 검토자(human) + 승인자(human) 3자 표기 의무

### 인용 검증 — Hallucination 방어
- (i) RAG-only mode (LLM 외부 지식 사용 금지)
- (ii) 인용 검증 sub-agent (`@fact-checker`)
- (iii) 인용 미검증 시 산출물 차단 게이트

### 감사 추적 — ALCOA+ 9속성 매핑
- Attributable: user ID + AI model ID
- Legible: 평문 로그
- Contemporaneous: 실시간 (post-hoc 편집 차단)
- Original: prompt 원문 보존
- Accurate: SHA-256 무결성 hash
- Complete: retry·tool call 모두 포함
- Consistent: 동일 포맷
- Enduring: 7-30년 보존
- Available: 검색·추출 가능
- 본 시스템 hooks (update_work_log.py, save_context.py) 이미 정합. 승급 요건: tamper-evident WORM, e-signature, retention policy

### 변경 통제 — Configuration Management
- CLAUDE.md, sub-agent 정의, RAG 코퍼스 모두 "AI 시스템 configuration item"
- `.claude/` 전체 git 관리 + change request ID 태깅 권장

### CSV 부담 — 가장 큰 전략적 분기점
- **GAMP 5 카테고리**: Cat 4(Configured) ~ Cat 5(Custom) 경계
- 공식 GxP 환경 들이면 IQ/OQ/PQ 6-12개월, 1-3억 원 비용
- **포지셔닝 분기**:
  - **(α) Advisory Tool** — CSV 면제, 인간 QA 재검증 의무. **권장**
  - **(β) GxP-Validated Tool** — IQ/OQ template 동봉, 별도 product line

## 우선 페르소나·Branch 결정 (원문 §4)

- **공통 우선**: P1 (1인 컨설턴트) — 한국 시장 추정 1,500-3,000명, 백신/바이오 특화 200-400명
- **부차**: P2 (Branch B 한정), P3 (Branch A 한정)
- **범위 외**: P4 (멀티유저 별도 시스템)

**v1·v2 분리 전략**:
- v1 = Branch A + P1 단일 (즉시 출시 가능, NDA 안내 명시)
- v2 = Branch B + P2 (R&D 트랙)
- 양 트랙 공유: 코퍼스, sub-agent 정의, hooks
- 분기점: LLM backend만 교체 가능한 추상화 레이어

## 다른 3관점에 던진 질문 3개 (원문 §6)

1. **(→ Domain Expert)** GMP audit에서 inspector(KFDA·FDA·EMA)가 'AI 작성 SOP draft' 발견 시 실제 반응 사례? "advisory tool" 포지셔닝이 충분 면책인가, 아니면 추가 심층 audit trigger인가?
2. **(→ Architect)** Branch A·B를 동일 sub-agent·hooks로 backend 교체 가능 추상화할 때 Claude Code의 tool use·sub-agent 호출 메커니즘이 로컬 LLM(Llama·Qwen via Ollama/vLLM)에서 동등 작동하는가? quality-gates·context preservation hooks 비-Anthropic 모델 재현 가능?
3. **(→ Product Strategist)** P1 200-400명 × $200-500/월 ARR vs P2 20-50개사 × $10K-50K/년 ARR 어느 쪽이 큰가? P1→P2 확장 기술 부채(멀티유저·SSO·온프레미스 패키징) 규모?

## 파킹 로트 (원문 §5, 11개 항목)

- P4 멀티유저 시스템 (CRO/CMO용 별도 product line)
- 모바일/태블릿 UX (GMP 현장 검토)
- 다국어 동시성 (한·영·중·일)
- Validation package 상품화 (IQ/OQ/PQ template)
- Continuous learning (사용자 교정 피드백 환류)
- 타 도메인 확장 (medical device ISO 13485, 화장품 GMP, 식품 HACCP)
- 로컬 LLM 모델 선택 가이드 동봉
- 클라우드 선택지 추가 (AWS Bedrock 한국 region — ② 위반 가능)
- 인증 보조 컨설팅 상품 (별도 매출 라인)
- 가격 정책 분기 (1인 vs 회사 vs CRO)
- OSS vs proprietary 전략 (sub-agent OSS 공개 + 코퍼스 유료 분리?)
