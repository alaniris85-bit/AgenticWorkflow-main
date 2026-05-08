---
type: cross-cutting
analysis-kind: parking-lot
round: round-02
sources:
  - ../raw/teammate-1-platform-capability-researcher.md
  - ../raw/teammate-2-configuration-architect.md
  - ../raw/teammate-3-orchestration-engineer.md
  - ../raw/teammate-4-integration-specialist.md
  - ../raw/teammate-5-theory-foundation-expert.md
created: 2026-04-27
purpose: 5 teammate가 자기 축 범위 밖에서 발견한 항목을 카테고리별 통합. 후속 라운드 트리거 우선순위 결정용.
total-items: 51  # 원본 합계 (T1=5 + T2=12 + T3=7 + T4=10 + T5=11 + 횡단 6)
deduplicated-items: 38
local-execution-conflict: false
---

# Round 02 — Parking Lot (Merged)

5 teammate가 자기 관점 범위 밖에서 발견한 항목을 **후속 카테고리별** 통합.
PHASE 2(토론)·PHASE 3(시나리오)·후속 라운드에서 트리거 우선순위 결정 시 입력 자료.

**카테고리** (Technology DeepDive 프레임워크 기준):
- **사용자·도메인** (User Profile / Domain Expert 라운드 후보)
- **운영·자원** (Infra / DevOps 라운드 후보)
- **법적·정책** (Legal / Compliance 라운드 후보)
- **기술 미해결** (round-03 Coding/External Integration 후보)
- **자식 DNA 유전** (Workflow-generator 자식 시스템 검증)

---

## 카테고리 1 — 사용자·도메인 (5+ 항목, T1·T4 출처)

| ID | 항목 | 출처 | 우선순위 |
|---|---|---|---|
| U-01 | **도메인 명확화** — 의료기기 vs 제약 vs 식품 vs 화학 vs 화장품. 인용 형식·기관·문서 유형·권위 사이트 모두 다름 | T1 E-2, T4 G-1 | **Critical** — PRD §3·§5 진입 전 필수 |
| U-02 | **사용자 직무 단계** — QA 검사관(현장) vs QA 감사 vs RA(규제 신청). 답변 형식·검증 강도 다름 | T1 E-3 | High |
| U-03 | **상사·유관부서 질문 패턴 분포** — (a)조항 해석 (b)변경 영향 분석 (c)타사 동향 (d)신규 규제 방향성 비율 | T1 E-3, T3 G-5 | High |
| U-04 | **답변 사용처 분포** — 본인 학습 vs 상사 보고 vs 유관부서 회신 vs 규제기관 제출 초안 | T1 E-3 | High |
| U-05 | **답변 형식·언어 선호** — 한국어 강제? 영어 가능? 답변 길이 표준? Markdown/PDF/HWP? | T1 E-3 | Mid |
| U-06 | **사용자 기존 코퍼스** — 사내 SOP, 심사 의견서, 회의록. 1차 코퍼스 = 시스템 기반 | T4 G-6 | **Critical** |

## 카테고리 2 — 운영·자원 (8+ 항목)

| ID | 항목 | 출처 | 우선순위 |
|---|---|---|---|
| O-01 | **컴퓨팅 자원 명세** — M1/M2/M3, RAM(16/32/64/96GB), 디스크. Marker+BGE-M3+Qwen14B 동시 운용 가능성 결정 | T4 파킹 | **Critical** — Phase 2-3 진입 가능성 결정 |
| O-02 | **macOS 버전** (Sequoia 26.x?) — `screencapture` 옵션·권한 절차 | T1 E-5 | Mid |
| O-03 | **macOS LaunchAgent vs cron vs Claude Headless 스케줄링** | T1 E-5 | Mid |
| O-04 | **로컬 SQLite/DuckDB로 변경 이력 보관 vs 외부 DB** | T1 E-5 | Mid |
| O-05 | **백업·복구 전략** (`.claude/context-snapshots/`) | T1 E-5 | Low (이미 구축됨) |
| O-06 | **응답 시간 SLA** — 즉답<10초 vs 심층<5분 vs 보고서<1시간 | T3 J-1 | High |
| O-07 | **인용 검증 임계값** — 95%↓ abstain? 90%↓? | T3 J-2, T5 Q | High |
| O-08 | **사람 spot-check 빈도** — Defense in Depth 외층. 일 N건? 무작위 vs 위험 가중? | T5 Q-6 | Mid |

## 카테고리 3 — 법적·정책 (4 항목)

| ID | 항목 | 출처 | 우선순위 |
|---|---|---|---|
| L-01 | **회사 데이터 Claude API 송출 컴플라이언스** — anchor ②와 Q-λ 결합 결정 | T1 E-4, T4 ❌ 배제 정책 | **🚨 Critical** — 시스템 정체성 결정 |
| L-02 | **GMP 영역 데이터의 외부 클라우드 전송 가능 여부** | T1 E-4 | Critical |
| L-03 | **Wayback Machine 활용 정책** — 공개 자료 한정 ⚠️ 예외 vs ❌ 절대 금지 | T4 G-7 | Mid |
| L-04 | **EXAONE 라이선스** — 1인 개인 비상용 사용 부합? 법적 검토 후 채택 | T4 1, T5 Q-1 | High |

## 카테고리 4 — 기술 미해결 (15+ 항목)

### 4-A. PDF/문서 (T4 출처)

| ID | 항목 | 우선순위 |
|---|---|---|
| T-01 | **macOS Apple Silicon에서 PaddleOCR 설치 안정성** — 빌드 이슈 다수 보고 | High (실측 필요) |
| T-02 | **MinerU의 macOS MPS 지원 성숙도** — 공식 지원 명시 없음 | Mid |
| T-03 | **MTEB-ko 한국어 임베딩 벤치마크 최신성** — BGE-M3 vs KoE5 vs multilingual-e5-large 1인 코퍼스 실측 | High |
| T-04 | **HWPX 라이브러리 성숙도** — 신규 한컴 형식. libreoffice headless 변환 폴백 필수 | High |
| T-05 | **Marker vs Docling vs PyMuPDF 한글 PDF 정확도 실측** — 사용자 코퍼스 100p 샘플로 비교 | High |

### 4-B. 검색·인덱스

| ID | 항목 | 우선순위 |
|---|---|---|
| T-06 | **vector dimension 폭발 대응** — 25만 페이지 × 5 chunk = 125만 벡터. ChromaDB 단일 인스턴스 한계 | High |
| T-07 | **하이브리드 검색 RRF 가중치 튜닝** — BM25 vs dense 가중치 도메인별 최적값 | Mid |
| T-08 | **MFDS 사이트 rate limit 실측** — 공식 수치 없음. 야간 배치 + 1초 딜레이 보수 운영 | Mid |
| T-09 | **MCP 서버 도입 가능성** — 식약처 안전나라 API, openFDA, EMA EPAR DB | Mid |

### 4-C. 오케스트레이션·이론

| ID | 항목 | 우선순위 |
|---|---|---|
| T-10 | **Self-RAG reflection 시뮬레이션 깊이** — 4토큰 모두 흉내 vs 일부. [IsSup] 우선순위 | Mid |
| T-11 | **ToT 사용 정책** — "큰 사건" 정의 기준 (새 고시 영향 분석? 다중 규제 충돌?) | Low |
| T-12 | **GraphRAG 수작업 메타 그래프 범위** — 핵심 50건? 200건? | High |
| T-13 | **인용 메타 스키마 표준화** — PROV-DM 그대로 vs 단순화 자체 스키마 | Mid |

### 4-D. Claude Code 플랫폼

| ID | 항목 | 우선순위 |
|---|---|---|
| T-14 | **Anthropic prompt caching 5분 TTL** — 본 시스템 활용 가능성 | Mid |
| T-15 | **GitHub Issue #34600 (Stop hook exit 2 버그) 우회책 검증** | High |
| T-16 | **Auto memory(v2.1.59+) vs 수동 SOT 분리** 어느 것이 1차? | Mid |
| T-17 | **`--append-system-prompt` launcher script로 인용 강제 시스템 수준 격상** | High |
| T-18 | **Skill 6+ 운영 시 `SLASH_COMMAND_TOOL_CHAR_BUDGET` 확장** 부작용 | Low |
| T-19 | **`InstructionsLoaded` hook으로 path-scoped rules 디버깅 자동화** | Low |
| T-20 | **TaskCreate/TaskUpdate** 활용한 워크플로우 추적 | Mid |
| T-21 | **Agent Teams (별도 세션 간 통신)** — 비동기 fact-checking | Low |

## 카테고리 5 — 자식 DNA 유전 (3 항목)

| ID | 항목 | 출처 | 우선순위 |
|---|---|---|---|
| W-01 | **AgenticWorkflow 부모 게놈 8요소가 자식 QA 참모에 내장됐는지의 W1-W8 결정적 검증** | T5 11번 파킹 | High (자식 시스템 정체성) |
| W-02 | **다국어 평가** — KoNLI 한국어 강함, 평가 LLM은 한국어 약함 | T5 Q-9 | Mid |
| W-03 | **Reflexion 메모리의 SOT 파일화 후 폭발 방지 압축 정책** | T5 Q-7 | Mid |

---

## 후속 라운드 트리거 우선순위

### 즉시 트리거 권장 (Critical 5)
1. **U-01 (도메인 명확화)** — 사용자 답변 1턴
2. **U-06 (기존 코퍼스)** — 사용자 답변 1턴
3. **O-01 (컴퓨팅 자원)** — 사용자 답변 1턴
4. **L-01 (Claude API 송출 정책 = Q-λ)** — 시스템 정체성 결정
5. **L-02 (GMP 데이터 클라우드 전송 가능 여부)** — 컴플라이언스

### High 트리거 (다음 라운드)
- U-02, U-03, U-04, O-06, O-07, L-04
- T-01, T-03, T-04, T-05, T-06, T-12, T-15, T-17
- W-01

### Mid·Low (필요 시)
- 기타 항목 — 종합 또는 PRD §11 참조 자료로 활용

---

## 통계

- **원본 합계**: 51개 (T1=5 + T2=12 + T3=7 + T4=10 + T5=11 + 횡단 6)
- **중복 제거 후**: 38개
- **카테고리 1 (사용자·도메인)**: 6개 (Critical 2, High 4)
- **카테고리 2 (운영·자원)**: 8개
- **카테고리 3 (법적·정책)**: 4개 (Critical 2)
- **카테고리 4 (기술 미해결)**: 21개
- **카테고리 5 (자식 DNA)**: 3개

**3층위 점검 결과와의 매핑**: `self-validation-3layer.md` G/H/I/J/K/L 24개 빠진 항목 중 19개가 본 파킹 로트와 중첩 — 5개는 기술 미해결 신규.
