---
type: distilled
round: round-02
teammate-id: 5
teammate-role: theory-foundation-expert
source-raw: ../raw/teammate-5-theory-foundation-expert.md
distillation-method: "원문의 결론·핵심 표·Top-N·파킹로트만 추출. 새로운 종합·해석 없음."
distilled-by: claude-opus-4-7
created: 2026-04-27
axis-name: tech-theory
local-execution-conflict: true
local-execution-note: "Self-RAG 파인튜닝 전제·CRAG web fallback·RAGAS LLM judge SaaS는 ⚠️/❌. Modern 평가 인프라는 부분 구현. raw에서 상속."
local-execution-tag-counts:
  ok: 16
  partial: 7
  blocked: 2
---

# Teammate 5 — Theory Foundation Expert (Distilled)

> ⚠️ **요약 한정**: 원문은 [raw/teammate-5-theory-foundation-expert.md](../raw/teammate-5-theory-foundation-expert.md). 25+ 1차 논문 인용 포함.

## 핵심 결론 (원문 §핵심 권고)

**"결정적 골격 + LLM 윤활"**. 검색·인덱스·인용 검증·audit는 결정적 코드(Classical 5.2 우세). LLM은 의미 해석·생성·번역·비판에 한정(Modern 5.1 우세). **위치 식별과 수정은 분리** — Tyen(2023) 보강 Self-Refine.

**근거 3건 (LLM 자기 평가 약점)**:
- Huang et al. (2023) arXiv 2310.01798 — LLM Cannot Self-Correct Reasoning Yet
- Stechly et al. (2023) arXiv 2310.12397 — GPT-4 Doesn't Know It's Wrong
- Tyen et al. (2023) arXiv 2311.08516 — LLMs cannot find errors but can correct given location

## 25+ 1차 논문 인용 (원문 §B 5.1, 5.2)

### Modern (5.1)
- ReAct (Yao 2022, ICLR 2023, arXiv 2210.03629)
- Reflexion (Shinn 2023, NeurIPS, arXiv 2303.11366)
- Tree-of-Thoughts (Yao 2023, NeurIPS, arXiv 2305.10601)
- Plan-and-Solve (Wang 2023, ACL, arXiv 2305.04091)
- Multi-Agent Debate (Du 2024, ICML, arXiv 2305.14325)
- Self-Refine (Madaan 2023, NeurIPS, arXiv 2303.17651)
- Vanilla RAG (Lewis 2020, NeurIPS, arXiv 2005.11401)
- Self-RAG (Asai 2024, ICLR, arXiv 2310.11511)
- CRAG (Yan 2024, arXiv 2401.15884)
- GraphRAG (Microsoft 2024, arXiv 2404.16130)
- HyDE (Gao 2023, ACL, arXiv 2212.10496)
- Adaptive RAG (Jeong 2024, NAACL, arXiv 2403.14403)
- RAPTOR (Sarthi 2024, ICLR, arXiv 2401.18059)
- LongRAG (Jiang 2024, arXiv 2406.15319)
- Lost-in-Middle (Liu 2023, TACL, arXiv 2307.03172)
- Attributed QA (Bohnet 2022, arXiv 2212.08037)
- ALCE (Gao 2023, EMNLP, arXiv 2305.14627)
- RAGAS (Es 2024, EACL, arXiv 2309.15217)
- ARES (Saad-Falcon 2024, NAACL, arXiv 2311.09476)
- FActScore (Min 2023, EMNLP, arXiv 2305.14251)
- SAFE (Wei 2024, arXiv 2403.18802)

### Classical (5.2)
- McIlroy 1978 / Kernighan-Plauger 1976 / Raymond 2003 — Unix Philosophy
- Fielding 2000 / RFC 9110 — Idempotency
- Nygard 2007 *Release It!* — Bulkhead, Circuit Breaker
- Harel 1987 / Hopcroft-Ullman 1979 — Statecharts, FSM
- Dijkstra 1974 / Parnas 1972 — Separation of Concerns
- Hunt-Thomas 1999 — DRY / SOT
- Morris 2016 — Infrastructure as Code
- Robertson-Zaragoza 2009 — BM25
- Salton 1975 — Vector Space Model
- W3C PROV-DM 2013 — Provenance
- Garfield 1955 — Citation Theory
- NIST SP 800-53 — Defense in Depth
- Shore 2004 — Fail-fast
- Schneier-Kelsey 1998 — Audit Log Hash Chain
- ACM Artifact Review 2020 — Reproducibility

## Modern × Classical 통합 매트릭스 (원문 §통합 1)

| 차원 | Classical | Modern | 시너지 |
|---|---|---|---|
| 인용 강제 | PROV, Garfield, Inverted Index | Attributed QA, ALCE | 결정적 lineage + LLM 평가 |
| 환각 억제 | Defense in Depth, Fail-fast, Audit Log | Self-RAG, CRAG, FActScore | 다층 통제 + 평가 루프 |
| 검색 품질 | BM25, Vector Space | HyDE, Adaptive, GraphRAG | Hybrid retrieval |
| 시스템 설계 | Unix Philosophy, Bulkhead, SoC, DRY | Multi-Agent Debate, Plan-and-Execute | 격벽 + LLM 협력 |
| 신뢰성 | Reproducibility, Idempotency | LLM-as-judge calibration | 외부 효과 재현 + 통계 품질 |

## 8개 이론↔Claude Code 갭 (원문 §통합 2)

| # | 이론 | Claude 현실 | 해결 방향 |
|---|------|-----------|---------|
| 1 | Self-RAG reflection token | 파인튜닝 불가 → 프롬프트 흉내만 | 외부 휴리스틱으로 reflection 결정 |
| 2 | Multi-Agent Debate N×R | 1인 비용 폭발 | 비대칭 (Claude+로컬LLM+결정적 grep) |
| 3 | GraphRAG 자동 인덱싱 | 비용 폭발 | 수작업 메타 그래프 50건 + 질의 알고리즘만 |
| 4 | LongRAG 1M 컨텍스트 | Lost-in-Middle 잔존 | 선택적 풀로드 + 끝부분 reorder |
| 5 | RAGAS LLM judge | SaaS 데이터 송출 위험 | 결정적 매칭 + 로컬 judge |
| 6 | Reflexion 메모리 누적 | 세션 단위 손실 | SOT 파일 영속 + Knowledge Archive 압축 |
| 7 | ToT 분기 탐색 비용 | 실시간 부담 | 큰 사건만 한정, 일반 질의는 CoT+verifier |
| 8 | Plan-and-Execute brittleness | 첫 질의 도메인 무지 | 결정적 검색 시드 + LLM이 정제 |

## 이론 → 구현 결정 맵 (원문 §통합 4 요건)

### 요건 A: 인용 강제
- **데이터 모델**: PROV-DM + Citation Theory → `{source_id, url, page, sha256, fetched_at}`
- **검색**: BM25 + Dense (BGE-M3) + HyDE
- **생성**: Attributed QA + ALCE Recall/Precision (인라인 토큰 강제)
- **검증**: Defense in Depth + FActScore + Provenance (1차 결정적, 2차 LLM, 3차 사람)
- **기록**: append-only `citations.jsonl` + hash chain
- **실패**: Fail-fast + `[IsSup]` (인용 누락 → abstain)

### 요건 B: 환각 억제
- **사전 차단**: CRAG + 권위 도메인 화이트리스트 (MFDS/FDA/EMA/ICH/ISO)
- **추론 구조**: ReAct + Plan-and-Execute hybrid
- **자기 검증**: Self-Refine (단 Tyen 2023 보강 — 결정적 grep으로 위치 식별)
- **사후 평가**: RAGAS Faithfulness + FActScore atomic claim 분해
- **안전망**: Defense in Depth + Fail-fast (원문 부재 시 abstain)
- **운영 가시성**: TruLens RAG Triad (자체 호스팅)

### 요건 C: 로컬 실행
- 임베딩: BGE-M3 / E5 (다국어)
- 인덱싱: SQLite FTS5 + BM25 (Lucene/Tantivy)
- LLM: Claude Code Max + 로컬 LLM (Qwen 14B / Llama 70B 양자화)
- 평가: 결정적 매칭 우선, 로컬 LLM judge 보조 (RAGAS·TruLens SaaS ❌)
- 그래프: 수작업 메타 (NetworkX 50건)
- 외부: 권위 사이트 fetch만, 일반 웹 ❌

### 요건 D: 1인 운용
- 추론 기본값: ReAct + Self-Refine (결정적 보강)
- 인덱싱: 자동 GraphRAG ❌ → 수작업 메타 + BM25
- 평가: 결정적 + 가벼운 LLM judge
- 메모리: SOT 파일 (Reflexion 영속)
- 설정: IaC (settings.json + YAML)
- 단순성: Unix Philosophy + CAP-2

## 두 관점 충돌 6건 (원문)

1. 비결정성 vs 재현성 → 약한 재현성 타협
2. LLM-as-Judge vs Defense in Depth → judge는 중간 통제로
3. Self-Refine vs 외부 진실 신호 → Tyen 2023 보강
4. Plan-and-Execute vs ReAct → 매크로 FSM + 마이크로 ReAct
5. 1M 컨텍스트 vs Bulkhead → 단계별 격벽 + reorder
6. GraphRAG 자동 추출 vs SOT → 자동은 제안만, 검증 후 SOT 반영

## 두 관점 합의 6건

1. 단일 출처 진실 원칙 (SOT + Attributed QA 같은 지점)
2. 방어 다층화 (Defense in Depth + Self-RAG/CRAG)
3. 결정적 골격 + 학습된 윤활
4. 실패 정책 보수성 (abstain 우선)
5. 분해 + 합성 (Unix + Plan-and-Execute)
6. 재현 가능 audit

## 파킹 로트 11건

1. 로컬 LLM 모델 선택 (Qwen 14B vs Llama 70B vs Mistral Small)
2. 임베딩 모델 (BGE-M3 vs E5 vs KoSBERT)
3. 인용 메타 스키마 (PROV-DM vs 단순화)
4. GraphRAG 메타 그래프 범위 (50? 200건?)
5. 인용 매칭율 임계값 (95%? 90%?)
6. 사람 spot-check 빈도 정책
7. 세션 메모리 압축 정책
8. Self-RAG reflection 시뮬레이션 깊이 (4토큰 모두? [IsSup] 우선?)
9. 다국어 평가 (KoNLI 활용)
10. ToT 사용 정책 ("큰 사건" 정의)
11. 자식 시스템 DNA 유전 검증 W1-W8
