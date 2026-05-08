---
type: cross-cutting
analysis-kind: validation
round: round-02
sources:
  - ../raw/teammate-1-platform-capability-researcher.md
  - ../raw/teammate-2-configuration-architect.md
  - ../raw/teammate-3-orchestration-engineer.md
  - ../raw/teammate-4-integration-specialist.md
  - ../raw/teammate-5-theory-foundation-expert.md
created: 2026-04-27
purpose: 사용자 자기 점검 지시(1·2·3층위)에 대한 본 라운드 응답 박제. 종합 단계에서 충돌·구조 한계·역방향 점검 결과 grep용.
local-execution-conflict: false
---

# Round 02 — Self Validation (3-Layer)

> 사용자 지시: "1층위(사실 확인) / 2층위(구조 분석) / 3층위(역방향 점검)" 자기 점검 결과 박제.

---

## 1층위 — 일관성 점검 (불일치 항목만)

5 teammate 보고서 간 직접 충돌·뉘앙스 갭. 합의는 [inter-teammate-questions.md](inter-teammate-questions.md)·[parking-lot.md](parking-lot.md) 참조.

| # | 충돌 지점 | Teammate A 입장 | Teammate B 입장 | 해소 방향 (본 라운드 권고 아님 — 종합 단계 입력) |
|---|---|---|---|---|
| C-01 | **WebSearch 가용성** | T1: WebSearch는 미국 IP만 사용 가능 (Anthropic 공식 제약) | T3·T5: WebSearch 자유 사용 가정 | 한국 IP 우회 또는 MCP fetch + 로컬 BM25 대체 필수 |
| C-02 | **Subagent 컨텍스트 격리 평가** | T1: "부모가 자식 도구 호출 직접 못 봄 → 검증 위임 어려움" | T3: "verbose isolation으로 부모 컨텍스트 보호 강점" | 자식 출력은 SOT 명시 기록 + 부모가 hook으로 sha 재검증 |
| C-03 | **1M 컨텍스트 활용 vs Lost-in-Middle** | T3 3.1-D: "1M으로 다중 규제 동시 추론" 권장 | T5 C5/B8: Lost-in-Middle (Liu 2023, TACL) Claude에서도 잔존 | 선택적 풀로드 (상위 1-5건) + 끝부분 reorder |
| C-04 | **Hook 인용 강제력** | T2 2.1.C: PostToolUse blocking 불가 → ~85-90% best-effort | T3 3.2-D: L0/L1/L1.5/L2 4층으로 ~98% 가능 | 두 입장 모두 부분 옳음 — hook 단독은 ~90%, fact-checker subagent + 결정적 grep 결합 시 ~98% |
| C-05 | **자기 평가 신뢰성** | T3: pACS 자기 채점 + RB1-RB3 재시도 권장 | T5: Huang(2023) / Stechly(2023) / Tyen(2023) — LLM 자기 평가 약함 | 외부 진실 신호(원문 byte-level grep)로 평가 강화 + Pre-mortem Protocol |
| C-06 | **로컬 LLM 도입 시점** | T4: Phase 3에서 실측 후 도입 | T5: 처음부터 비대칭 multi-agent 권장 (Claude 생성 + 로컬 비판) | Phase 1 Claude 단독 → Phase 2 측정 → Phase 3 비대칭. Theory의 비대칭 사상은 Phase 3 도입 시 적용 |
| C-07 | **CRAG 폴백 web search** | T5: 원논문은 web search 의존 | T4: 외부 web 검색 ❌LOCAL-BLOCKED | 폴백을 키워드 변형 + semantic 변경 + 권위 도메인 재검색으로 로컬 변형 |
| C-08 | **GraphRAG 자동 인덱싱** | T5: LLM 자동 추출은 환각 위험 | T4: 자동 인덱싱 비용 폭발 | 합의: 수작업 메타 그래프 50-200건 + GraphRAG 질의 알고리즘만 |

**총 8건 충돌 식별**. 모두 종합 단계에서 해소 후보 정렬됨.

---

## 2층위 — 구조 분석 (PRD 기술 섹션의 첫 붕괴 지점)

본 조사 결과로 PRD 기술 섹션을 구성할 때 어디서 먼저 무너지는가.

| # | 붕괴 지점 | 원인 | PRD에서 무너지는 섹션 |
|---|---|---|---|
| S-01 | **"로컬 실행 불변"의 정의 부재** | (a) 데이터·코퍼스만 로컬 vs (b) 추론까지 로컬 미정. Claude Code Max 자체가 클라우드 추론 | PRD §1 헌법·§5 기술 스택 첫 줄부터 흔들림. (b) 해석 시 시스템 전면 재설계 (Q-λ) |
| S-02 | **WebSearch 미국 IP 제약 미반영** | T2·T3·T5 보고서가 인지 못함 — T1만 인지 | PRD §6(아키텍처) 첫 단계 "검색"부터 한국 사용자에게 작동 안 할 수 있음. MCP fetch + Playwright + 로컬 BM25 대체 설계 필수 |
| S-03 | **인용 페이지 캡처 도구 정책 미정** | Playwright MCP(데이터 송신) vs macOS `screencapture`(완전 로컬) | PRD §3·§5·§9 모두 어느 도구 채택하느냐에 따라 파급 (Q-π) |
| S-04 | **HWPX 폴백 체인 미비** | 신규 한컴 형식 라이브러리 성숙도 낮음 (T4 보고) | MFDS HWP 처리 시 첫 실패에서 운영 중단. **pyhwp → libreoffice headless → PyMuPDF** 3단 폴백 명문화 필요 |
| S-05 | **Stop hook GitHub #34600 버그** | exit 2 표시되나 feedback이 Claude에 도달 안 함 (T2 보고) | 인용 강제의 마지막 보루 손상. PostToolUse + Subagent 검증 보강 필요 |
| S-06 | **선택지 간 호환성 미검토** | 5개 보고서 독립 작성 → Marker(⚠️) + Surya(⚠️) + BGE-M3(⚠️) + Qwen2.5(⚠️) 모두 채택 시 macOS Apple Silicon 메모리·디스크·동시 실행 미평가 | PRD §11 로드맵 Phase 2-3 진입 시 자원 부족으로 실패 가능 (Q-γ 의존) |
| S-07 | **토큰 한도와 cron 충돌** | Max 220K/5h가 사용자 본 작업과 cron(RSS 변경 감지) 공유 | 야간 cron이 한도 소진 시 사용자 본 작업 차단. cron은 Bash+Python 우선, LLM 호출은 변경 발견 시에만 trigger |
| S-08 | **자기 검증의 순환** | 답변 작성자와 검증자가 같은 LLM 인스턴스 시 confirmation bias | Subagent 분리 + isolation worktree 강제하지 않으면 L1·L1.5 의미 없음 |

**총 8건 구조적 한계 식별**. PRD §1·§3·§5·§6·§9·§11 중 §1과 §6이 가장 먼저 무너짐.

---

## 3층위 — 역방향 점검 (다루지 않은 것)

본 조사가 **기술·이론 축에 한정**되어 있고, PRD 작성에 필수임에도 빠진 것을 목록화. 있는 것을 확인하는 점검이 아니라 **없는 것을 찾는 점검**.

### G. 사용자·도메인 (User Profile Branch가 별도 필요)

| # | 빠진 항목 | PRD에서 필요한 이유 |
|---|---|---|
| G-01 | **도메인 명확화** (의료기기/제약/식품/화학/화장품) | 인용 형식·기관·문서 유형이 모두 다름. 코퍼스 구축·인용 형식 결정 불가 |
| G-02 | **사용자 직무 단계** (QA 검사관 vs QA 감사 vs RA) | 답변 형식·깊이·검증 강도 다름 |
| G-03 | **상사·유관부서 질문 패턴 분포** | 워크플로우 우선순위·질문 분류기 분기 설계 |
| G-04 | **답변 사용처 분포** (본인 학습 vs 상사 보고 vs 유관부서 회신 vs 규제 제출) | 검증 강도·인용 형식·언어 결정 |
| G-05 | **답변 형식·언어 선호** | 한국어 강제? 길이 표준? 출력 포맷? |

### H. 기존 자산·운영 환경

| # | 빠진 항목 | PRD에서 필요한 이유 |
|---|---|---|
| H-01 | **사용자 기존 코퍼스** (사내 SOP, 심사 의견서, 회의록) | 1차 코퍼스 = 시스템 기반. 외부 규제만으로 불완전 |
| H-02 | **컴퓨팅 자원 명세** (M1/M2/M3, RAM, 디스크) | 로컬 LLM·Marker·BGE-M3·Surya·MinerU 운영 가능성 결정. 32GB 미만이면 BGE-M3 + Qwen 14B 동시 운용 불가 |
| H-03 | **macOS 버전** (Sequoia 26.x?) | `screencapture` 옵션·화면 녹화 권한 부여 절차 다름 |

### I. 법적·정책적

| # | 빠진 항목 | PRD에서 필요한 이유 |
|---|---|---|
| I-01 | **회사 데이터 외부 송출 컴플라이언스** | Claude API 호출 자체의 적법성. anchor ②와의 정합 |
| I-02 | **Wayback Machine 활용 정책** | 영구 인용 보존 전략 결정 |
| I-03 | **EXAONE 라이선스** (1인 개인 사용 시 비상용 라이선스 부합?) | 보조 LLM 선택 |

### J. 운영 정책 (수치 결정 필요)

| # | 빠진 항목 | PRD에서 필요한 이유 |
|---|---|---|
| J-01 | **응답 시간 SLA** (즉답<10초 vs 심층<5분 vs 보고서<1시간) | 워크플로우 직렬/병렬 결정 |
| J-02 | **인용 검증 임계값** (95%↓ abstain? 90%↓?) | 검증 게이트 동작 |
| J-03 | **재시도 횟수·circuit breaker 임계** | RB1-RB3 그대로 vs 변형 |
| J-04 | **사람 spot-check 빈도** | Defense in Depth 외층 |
| J-05 | **세션 메모리 압축 정책** | Knowledge Archive 보존 기간 |

### K. 거버넌스

| # | 빠진 항목 | PRD에서 필요한 이유 |
|---|---|---|
| K-01 | **권위 출처 화이트리스트 거버넌스** | 누가 추가·수정? 변경 이력 추적? |
| K-02 | **코퍼스 갱신 주기** | RSS 자동 vs 수동 vs 자동 크롤링 |
| K-03 | **답변·인용·SOT 버전 관리** | Git? 다른 시스템? 백업·재해 복구 |
| K-04 | **자식 시스템 DNA 유전 검증 절차** | 부모 게놈 8요소 W1-W8 결정적 검증 |

### L. 미해결 기술 결정 (파킹 통합 일부)

| # | 빠진 항목 | PRD에서 필요한 이유 |
|---|---|---|
| L-01 | **자동 메모리(v2.1.59+) vs 수동 SOT 분리** 어느 것이 1차? | Context preservation 전략 |
| L-02 | **`--append-system-prompt` launcher script로 인용 강제 시스템 수준 격상** | CLAUDE.md adherence 본질 한계 우회 |
| L-03 | **Skill 6+ 운영 시 `SLASH_COMMAND_TOOL_CHAR_BUDGET` 환경변수 확장** 부작용 | 정밀 설계 skill 상한(5개) 돌파 |
| L-04 | **Anthropic prompt caching** 5분 TTL 활용 가능성 | 비용·응답 시간 최적화 |

### 통계
- **총 식별 항목**: 24개 (G:5 + H:3 + I:3 + J:5 + K:4 + L:4)
- **사용자 답변 필수**: 19개 (G/H/I/J 전체 + K-01·K-02)
- **추가 라운드 필요**: 5개 (K-04 + L 전체)

---

## 자기 점검 종합 결론

- **1층위 충돌**: 8건 모두 해소 가능 (종합 단계에서). 절대 모순 없음.
- **2층위 구조**: PRD §1·§6이 가장 먼저 무너짐. Q-λ(Claude API 송출 정책)이 제1 의존성 변수.
- **3층위 빠진 것**: 24개. 본 조사 범위 외(사용자·도메인·법적·운영)가 다수. → **별도 사용자 입력 라운드 또는 PHASE 2/3 라운드**가 PRD 진입 전 필요.
