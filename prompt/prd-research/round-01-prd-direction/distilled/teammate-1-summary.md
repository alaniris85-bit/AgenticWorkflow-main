---
type: distilled
round: round-01
teammate-id: 1
teammate-role: workflow-architect
source-raw: ../raw/teammate-1-workflow-architect.md
distillation-method: "원문의 결론·핵심 표·Top-N·파킹로트만 추출. 새로운 종합·해석 없음."
distilled-by: claude-opus-4-7
created: 2026-04-26
local-execution-conflict: true
local-execution-note: "Branch A 권고 일부. raw에서 상속."
---

# Teammate 1 — Workflow Architect (Distilled)

> ⚠️ **요약 한정**: 원문은 [raw/teammate-1-workflow-architect.md](../raw/teammate-1-workflow-architect.md). 종합 단계에서 충돌·뉘앙스 검증 시 raw 참조 의무.

## 핵심 결론 (원문 §0, §3)

본 시스템의 워크플로우 구조 결정은 본질적으로 "LLM 추론을 어디서 하는가"라는 단 하나의 축으로 귀결되며, GMP CSV 범주 자체를 결정한다. EU GMP Annex 22 초안이 "생성형 AI 및 LLM은 GMP 핵심 기능에서 배제"를 명시했기 때문에, 본 시스템은 처음부터 **advisory·drafting·review-aid 영역으로 자기 한정**되어야 한다.

**현실적 권고**: **Hybrid (Branch C)** — 비민감 메타작업은 A, 민감 데이터는 B로 분기. SOT 단일 유지, 게이트만 데이터 분류기로 분기.

## Branch A — Top 5 필수 요소

1. append-only audit log + Hook 자동 부착 (Annex 11/Part 11 충족)
2. 계층적 도메인 CLAUDE.md (컨텍스트 토큰 보존 + 도메인 정확도)
3. `@regulatory-citer` claim-by-claim 검증 (할루시네이션 봉쇄)
4. 인간 sign-off gate를 워크플로우 종단에 강제 (Annex 22 LLM 배제 우회)
5. DECISION-LOG.md 기반 변경 통제 (GAMP 5 Cat 4 등급 운영)

## Branch B — Top 5 필수 요소

1. 결정론적 인용 DB (LLM 정확도 손실을 Python 색인으로 보전)
2. 단일 에이전트 + 강한 검증 루프 (멀티 에이전트 누적 오류 회피)
3. 컨텍스트 압축·계층 메모리 (128K 한계 대응)
4. 모델 weight 동결 + SHA256 매니페스트 (Annex 22 결정론 + GAMP 5)
5. GPU 자원 관리자 (단일 사용자 단일 모델 직렬 실행)

## A vs B 비교 매트릭스 (원문 §3)

| 평가축 | Branch A | Branch B | 우위 |
|---|---|---|---|
| 로컬 불변식 충족 | 부분 | 완전 | B |
| GMP 데이터 거주성 | 약함 | 강함 | B |
| Annex 22 결정론 | 약함 | 중간 | B |
| 도구 호출 정확도 | 0.88+ | 0.75-0.82 | A |
| 컨텍스트 윈도우 | 200K-1M | 128K | A |
| 병렬 에이전트 | 강함 | 약함 (GPU 병목) | A |
| 기존 자산 재사용 | 100% | 0% | A 압도 |
| 운영 비용 | API 종속 | 전기료만 | B |
| 사용자 하드웨어 요구 | 일반 PC | 48GB+ VRAM | A |
| CSV 재검증 주기 | deprecation마다 | 영구 동결 가능 | B |
| 한국어 GMP 정확도 | 검증된 우위 | 미검증 | A |
| 구현 복잡도 (총) | 중 | 매우 높음 | A |
| 워크플로우 안정성 | 높음 | 중 | A |

**정성 결론**: A가 워크플로우 안정성·도메인 정확도·기존 자산 재사용에서 압도. **단 "로컬 전용"을 "데이터 외부 ZERO"로 정의 시 A 자격 미달**.

## 신규 sub-agent 후보 (원문 §1.4)

| 에이전트 | 역할 | 기존 reuse |
|---|---|---|
| `@gmp-reviewer` | SOP/batch record/deviation 검토, ALCOA+ 위반 탐지 | `reviewer.md` 패턴 |
| `@cmc-drafter` | Module 3 S/P 섹션 초안 작성 | 신규 |
| `@regulatory-citer` | ICH/FDA/EMA/KGMP 인용 추적, claim-by-claim | `fact-checker.md` 확장 |
| `@deviation-classifier` | Critical/Major/Minor 분류 + CAPA 트리거 | 신규 |
| `@audit-trail-writer` | 모든 LLM 출력에 ALCOA+ 메타데이터 부착 | 신규, Hook 연동 |
| `@translator` | 영-한 번역, KGMP 용어 사전 | 기존 그대로 |

## 신규 Hooks (원문 §1.4)

- `PostToolUse(Edit|Write)`: `attach_audit_metadata.py`
- `PreToolUse(Edit on regulated_artifacts/*)`: `enforce_change_control.py`
- `Stop`: `generate_validation_log.py`

## 절대 피해야 할 함정 3가지 (원문 §4)

1. LLM 출력을 직접 SOP/배치 기록에 저장 → Annex 22 명시 금지
2. 멀티 에이전트의 "자율 협의"를 GMP 영역에 도입 → ALCOA+ Attributable 위반
3. 모델 버전을 명시 추적 없이 사용 → 검증 무효화

## 본 프로젝트 즉시 활용 가능 자산 (원문 §6 파킹로트 #7)

`validate_pacs.py`(신뢰도), `validate_traceability.py`(추적성), `validate_review.py`(리뷰), `validate_verification.py`(검증 로그) **4개**는 거의 그대로 GAMP 5 IQ/OQ/PQ 증거로 재포장 가능.

## 다른 3관점에 던진 질문 3개 (원문 §7)

1. **시나리오 커버리지 팀에게**: 인간 sign-off gate 종단 강제 시 자동화 가치 희석률? Branch B 시나리오 깊이 상한?
2. **운영자 경험 팀에게**: Branch A 데이터 송신 사실의 사용자 신뢰 형성 임계 투명성? Branch B 단일 추상화 레이어가 GAMP 5 Cat 5 분류로 검증 부담 키우는 모순?
3. **지속 가능성 팀에게**: Branch A 모델 deprecation 12-18개월 주기에서 ROI 임계점? Branch B 모델 영구 동결의 ICH 가이드라인 추종 가능성? 모델 동결 vs 인용 DB 갱신 비대칭의 ALCOA+ Accurate 위반 여부?

## 파킹 로트 (원문 §6, 7개 항목)

- [기술] MCP 서버 도입 (식약처 안전나라, OpenFDA, EMA EPAR 등)
- [기술] Voyage AI / 로컬 임베딩 분리 운용 (인용 검색은 로컬, 추론만 외부)
- [외부연동] eQMS 연동 표준 부재 (Veeva/MasterControl/TrackWise)
- [사용자행동] QA 담당자의 LLM 신뢰도 과대평가 리스크
- [구조적리스크] 한국 식약처 의약품 GMP AI 가이드라인 신설 가능성
- [구조적리스크] Annex 22 최종본(2026 예정) 미확정
- [기술] 본 프로젝트 14개 검증 스크립트의 GMP 친화성 (4개 즉시 재포장 가능)
