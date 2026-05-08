---
type: distilled
round: round-01
teammate-id: 4
teammate-role: sustainability-strategist
source-raw: ../raw/teammate-4-sustainability-strategist.md
distillation-method: "원문의 결론·핵심 표·Top-N·파킹로트만 추출. 새로운 종합·해석 없음."
distilled-by: claude-opus-4-7
created: 2026-04-26
local-execution-conflict: true
local-execution-note: "Branch A 우선 결론. raw에서 상속."
---

# Teammate 4 — Sustainability Strategist (Distilled)

> ⚠️ **요약 한정**: 원문은 [raw/teammate-4-sustainability-strategist.md](../raw/teammate-4-sustainability-strategist.md). 토큰 비용 추정·하드웨어 실측 표·24개월 시나리오는 raw 참조 의무.

## TL;DR (원문 §0)

**24개월 지속가능성 균형점은 Branch A(Claude API)** — 단 "API가 우월해서"가 아니라 백신 QA 도메인 특수성(ALCOA+·Annex 22 동적 LLM 금지·1인 인프라 한계) 때문. Branch B는 "추론은 가능하지만 GxP 신뢰성 입증 사실상 불가능"한 구조 함정. 단 Branch A는 **모델 deprecation 60일 통지 + 주간 사용 한도** 두 시한폭탄. **현실해: 하이브리드 + 추적성 격리**.

**6개월 운영 확률**: A 89% vs B 47% (정성 추정).

## Branch A — 핵심 사실 (원문 §1)

### 가격 (2026-04 기준)
- Opus 4.7: $5/MTok 입력, $25/MTok 출력 (2026-04-16 출시)
- Sonnet 4.6: $3/MTok 입력, $15/MTok 출력
- 프롬프트 캐싱: 캐시 쓰기 1.25×, 캐시 읽기 0.1× → 최대 90% 절감
- Batch API: 50% 할인
- Opus 4.7 신 토크나이저 +35% 토큰 생성 (실제 청구액 상승 가능)

### 백신 QA 워크플로우 토큰 추정 (원문 §1.1)

| 워크플로우 | in | out | 단가 | 월 50건 |
|---|---|---|---|---|
| SOP gap analysis | 35K | 8K | $0.375 | $19 |
| eCTD Module 3.2.S 초안 | 80K | 25K | $1.025 | $51 |
| Deviation 조사 보고서 | 20K | 6K | $0.250 | $13 |
| CAPA 작성 | 15K | 5K | $0.200 | $10 |
| 정기 trend review (월) | 120K | 15K | $0.975 | $0.975 |
| **소계 (월 100건)** | — | — | — | **약 $186/월** |

캐싱 적용 시 **$80-110/월** 실효.

### Deprecation 정책
- 4단계: Active → Legacy → Deprecated → Retired
- 최소 60일 사전 통지
- **연 2-3회 모델 마이그레이션이 기본 주기**
- GxP 시스템 재밸리데이션 부담으로 60일은 빡빡

### Anthropic Max 한도
- Max 5x ($100/월), Max 20x ($200/월)
- 2025-08-28부터 주간 한도 도입
- 위 100건/월은 Max 20x로 흡수 가능, 단 1M context 동시 사용 시 충돌

## Branch B — 핵심 사실 (원문 §2)

### 70B 클래스 모델 실측 (2025-2026)

| 모델 | Q4 VRAM | M4 Max 128GB MLX | RTX 5090 32GB×2 |
|---|---|---|---|
| Llama 3.3 70B | 43-46 GB | 30-45 tok/s | ~27 tok/s |
| Qwen 2.5 72B | ~50 GB | 8-12 tok/s | 24-28 tok/s |
| Qwen3-30B-A3B (MoE) | ~18 GB | M3 Ultra 2,320 tok/s peak | 100+ tok/s |

- M4 Max (546 GB/s) / M3 Ultra (819 GB/s)가 1인 sweet spot
- 컨설팅 워크플로우는 15 tok/s 이상이면 운영 가능
- Mac Studio M4 Ultra 256GB: ₩9,000,000-11,000,000

### 도구 호출 정확도 (치명적)
- Llama 3.3 70B: 약 78%
- Qwen 2.5 72B: 약 82%
- vs Claude Opus 4.7: 약 96%
- → tool-calling 실패 = 워크플로우 중단

### 라이선스
- Llama 3.3: Llama Community License (재배포 시 의무 명시)
- Qwen 2.5/3: Apache 2.0 (대부분, "Built with Qwen" 명시)
- DeepSeek-R1: MIT 또는 customized

## 3년 TCO 비교 (원문 §2.1)

- Branch A: $186/월 × 36 = **$6,696 (₩9,000,000)**
- Branch B: ₩10M 하드웨어 + ₩540K 전기 + ₩7.2M 운영시간(인건비) = **₩17,740,000**
- **순수 토큰 비용으로 B가 1.97배 더 비쌈** (인건비 환산 시) — 일반 통념 반대

## 6/12/24개월 시나리오 (원문 §3)

### Branch A
| 시점 | 운영 확률 | 누적 부담 |
|---|---|---|
| 6개월 (2026-10) | **89%** | 마이그레이션 1회 (40h) + Calibration re-baseline. 월 비용 $80-150 |
| 12개월 (2027-04) | **78%** | 마이그레이션 2-3회. Annex 22 대응. 월 비용 $150-250 |
| 24개월 (2028-04) | **64%** | 누적 마이그레이션 5-6회. 도메인 KB v3 갱신. 진화 가능 |

### Branch B
| 시점 | 운영 확률 | 누적 부담 |
|---|---|---|
| 6개월 (2026-10) | **47%** | Llama 3.3→4 마이그레이션. tool-use 깨짐 1-2회. 인프라 80h 누적 |
| 12개월 (2027-04) | **31%** | Annex 22 critical 금지 인지. 사용 범위 R&D QA로 축소. 인프라 200h |
| 24개월 (2028-04) | **17%** | 재구축 또는 A로 이전이 합리적. 매몰비용 ₩15M+ |

### 핵심 차이의 출처
- Branch A 위험: **외부 의존성** (가격·deprecation·약관)
- Branch B 위험: **운영자 본인의 시간·전문성·규제 입증**
- 1인 컨설턴트 시간이 가장 비싼 자원 → A가 시간 보존

## 두 Branch 비교 결론 (원문 §4)

| 차원 | 우위 |
|---|---|
| 토큰/컴퓨팅 비용 (3년 TCO) | A |
| 유지보수 부담 | A |
| 규제 적합성 (GMP/Annex 22) | A 근소 |
| 데이터 주권 (개인정보보호법) | **B** |
| 결과물 품질 | A 압도 |
| 6개월 후 운영 확률 | A 89% vs B 47% |
| 라이선스 리스크 | A 근소 |
| "멈출 위험" 성격 | A: 구독한도/약관 \| B: 인프라 폭발/규제 입증 실패 |

## 최종 권고 (원문 §4)

1. **Branch A 우선 채택** + 도메인 지식베이스 캐싱 최적화
2. **하이브리드 보조**: 가명화·민감 데이터는 로컬 Qwen 2.5 32B로 1차 전처리 후 Claude API 호출
3. **Annex 22 시행 전 (2027-2028) "decision-support / draft tool" 포지셔닝 명문화**
4. 모델 마이그레이션 SOP를 **GAMP 5 Cat 4 변경관리 형식**으로 사전 작성

## 다른 3관점에 던진 질문 3개 (원문 §6)

1. **(→ Teammate 1, 도메인)** Annex 22 "generative LLM의 GMP-critical 금지" 적용 시, 컨설턴트가 검토·서명하면 LLM 출력의 거버넌스 책임이 컨설턴트로 이전되는가, 아니면 시스템이 여전히 Annex 22 적용 대상인가? **이 답이 시스템 사용 범위 자체를 결정**.
2. **(→ Teammate 2, UX)** 모델 마이그레이션 60일 알림 시 사용자 자동/수동 처리의 인지부하 한계? Calibration re-baseline을 사용자가 직접 vs Orchestrator 백그라운드?
3. **(→ Teammate 3, 기술 아키텍처)** Branch A의 클라이언트별 prompt cache namespace 격리(sentinel token + 캐시 키 분리 + SOT 디렉터리)가 충분한가? 모델 마이그레이션 시 calibration baseline·pACS rating의 자동 회귀 테스트 인프라 hook 위에 구현 가능?

## 파킹 로트 (원문 §5, 8개 항목)

- P-1: Anthropic Enterprise BAA 옵션의 1인 사업자 가용성·가격
- P-2: 한국 AI기본법 (2026 시행) 세부 시행령
- P-3: Annex 22 "정적 결정론적 모델"의 정확한 정의
- P-4: Opus 4.7 1M 컨텍스트 prompt cache 최대 효율 실측
- P-5: MLX 기반 70B tool-use 정확도 자체 벤치마크
- P-6: 백신 lot release record "lifetime 보존" 실제 사례
- P-7: 클라이언트별 prompt cache namespace 격리 구현
- P-8: Claude Code CLI 버전 핀 메커니즘 (`.claude-code-version` 부재)
