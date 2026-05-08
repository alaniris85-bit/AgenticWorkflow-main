---
type: index
purpose: PRD 작성을 위한 다회차 심층조사 결과 누적 폴더
created: 2026-04-26
parent-project: AgenticWorkflow-main
domain: 백신/바이오 QA AI 컨설팅 Agent (R&D QA, Pilot, GMP QA, RA CMC)
absolute-anchor:
  - 1-quality-first
  - 2-local-execution-only
  - 3-approval-before-final-output
status: round-01-completed; round-02-completed; round-03-completed; round-04-completed; rounds-05-N-pending
---

# /prompt/prd-research/

PRD.md 제작을 위한 사전 조사 결과를 다회차로 누적·구조화하는 폴더.
**산출물 자체가 PRD가 아니다.** 이 폴더의 모든 파일은 **PRD를 쓰기 위한 입력 자료**다.
이후 종합(synthesis) 단계에서 재조합되어 PRD.md가 생성된다.

---

## 폴더 구조 원칙

1. **확장 전제**: 라운드는 N차까지 누적된다. `round-NN-{topic}/` 디렉터리로 분리.
2. **축별 분리**: 단일 거대 파일 금지. teammate별·조사 축별·raw/distilled 분리.
3. **메타데이터 의무**: 모든 파일에 YAML frontmatter (조사 차수·축·teammate·생성 시점·원본 질문·근거 출처).
4. **Raw 불변**: `raw/`는 teammate 원문 그대로. 가공·요약 금지.
5. **Distilled 명시**: `distilled/`는 raw 출처를 frontmatter `source-raw`로 역참조.
6. **Cross-cutting 격리**: 다중 teammate 횡단 분석은 `cross-cutting/`. 라운드 간 종합은 별도 `synthesis/`.
7. **로컬 실행 충돌 표시 의무 (절대 기준 ②)**: 저장 내용 중 로컬 실행 전제를 흔드는 선택지(예: 외부 API 권고)는 frontmatter `local-execution-conflict: true`로 박제.

## 현재 적재 상태

| 라운드 | 주제 | 상태 | 디렉터리 |
|---|---|---|---|
| round-01 | PRD 제작 방향 사전 조사 (4 teammate × Branch A/B) | ✅ 완료 | `round-01-prd-direction/` |
| round-02 | 기술·이론 축 심층조사 (5 teammate × Branch X.1+X.2, 로컬 실행 가정 하) | ✅ 완료 | `round-02-tech-theory-deepdive/` |
| round-03 | 코딩·구현 기술 축 심층조사 (8 teammate 변형 — framework 5×2 + 도메인 임계 +3 + 역방향 +1) | ✅ 완료 | `round-03-coding-implementation-deepdive/` |
| round-04 | 외부 연동 기술 축 심층조사 (8 teammate 변형 — framework 5×2 결합 4 + 도메인 임계 NEW 3 + 역방향 1, 사용자 anchor 신규: OpenAI/Gemini 구독 CLI 강제) | ✅ 완료 | `round-04-external-integration-deepdive/` |
| round-05+ | (예정 — 사용자 결정 대기) | ⏳ pending | — |

## 폴더 트리

```
prd-research/
├── README.md                                # 이 파일
├── _meta/                                   # 누적 메타데이터·규칙
│   ├── manifest.yaml                        # 모든 라운드·파일 매니페스트
│   ├── assumption-axes-log.md               # 라운드별 채택 가정 축 누적 로그
│   └── naming-convention.md                 # 네이밍·메타데이터·확장 규칙
├── round-01-prd-direction/                  # 1차 라운드
│   ├── README.md                            # 이 라운드의 인덱스
│   ├── 00-context/                          # 라운드 컨텍스트
│   │   ├── original-prompt.md               # 사용자 원본 지시
│   │   ├── assumption-axis.md               # 채택 가정 축
│   │   ├── teammate-config.md               # 4 teammate에게 준 자기 소개·임무
│   │   └── open-questions-for-user.md       # 사용자 결정 대기 질문 6개
│   ├── raw/                                 # teammate 원문 (불변)
│   │   ├── teammate-1-workflow-architect.md
│   │   ├── teammate-2-scenario-explorer.md
│   │   ├── teammate-3-operator-analyst.md
│   │   └── teammate-4-sustainability-strategist.md
│   ├── distilled/                           # teammate 자체 요약·핵심 표 추출
│   │   ├── teammate-1-summary.md
│   │   ├── teammate-2-summary.md
│   │   ├── teammate-3-summary.md
│   │   └── teammate-4-summary.md
│   └── cross-cutting/                       # teammate 횡단 분석
│       ├── self-validation-3layer.md        # 1·2·3층위 자기 점검 결과
│       ├── parking-lot.md                   # 4 teammate 파킹로트 통합
│       └── inter-teammate-questions.md      # teammate 간 미해결 질문 12개
├── round-02-tech-theory-deepdive/           # 2차 라운드 — 기술·이론 축
│   ├── README.md                            # 이 라운드의 인덱스
│   ├── 00-context/                          # 라운드 컨텍스트
│   │   ├── original-prompt.md               # 사용자 원본 지시 (조사+저장+자기점검+출력)
│   │   ├── assumption-axis.md               # 채택 가정 축 (5축 분기)
│   │   ├── teammate-config.md               # 5 teammate Agent prompt 원문
│   │   └── open-questions-for-user.md       # 사용자 결정 대기 (이월 5 + 신규 11)
│   ├── raw/                                 # teammate 원문 (불변)
│   │   ├── teammate-1-platform-capability-researcher.md
│   │   ├── teammate-2-configuration-architect.md
│   │   ├── teammate-3-orchestration-engineer.md
│   │   ├── teammate-4-integration-specialist.md
│   │   └── teammate-5-theory-foundation-expert.md
│   ├── distilled/                           # teammate 요약
│   │   ├── teammate-1-summary.md
│   │   ├── teammate-2-summary.md
│   │   ├── teammate-3-summary.md
│   │   ├── teammate-4-summary.md
│   │   └── teammate-5-summary.md
│   └── cross-cutting/                       # teammate 횡단 분석
│       ├── self-validation-3layer.md        # 1·2·3층위 자기 점검
│       ├── parking-lot.md                   # 5 teammate 파킹로트 통합 (38건)
│       ├── inter-teammate-questions.md      # 합의 10 + 충돌 8 + 미해결 5
│       └── conflicts-with-round-01.md       # 1차와의 정합·충돌 박제
├── round-03-coding-implementation-deepdive/ # 3차 라운드 — 코딩·구현 기술 축
│   ├── README.md
│   ├── 00-context/ (4 files)
│   ├── raw/ (8 files)
│   ├── distilled/ (8 files)
│   └── cross-cutting/ (5 files)
├── round-04-external-integration-deepdive/  # 4차 라운드 — 외부 연동 기술 축
│   ├── README.md                            # 이 라운드의 인덱스
│   ├── 00-context/                          # 라운드 컨텍스트
│   │   ├── original-prompt.md               # 사용자 원본 지시 (조사+저장+자기점검+출력)
│   │   ├── assumption-axis.md               # 채택 가정 축 (8축 분기 + 1·2·3차 의존성 + 신규 anchor)
│   │   ├── teammate-config.md               # 8 teammate Agent prompt 원문
│   │   └── open-questions-for-user.md       # 사용자 결정 대기 (신규 9 Q-ω-A/C/D/E/F/G/I/J/K + 이월 누적)
│   ├── raw/                                 # teammate 원문 (불변, 재실행 시 정상 출력만 저장)
│   │   ├── teammate-1-mcp-server-specialist.md
│   │   ├── teammate-2-local-tool-integration-expert.md
│   │   ├── teammate-3-openai-subscription-cli-specialist.md
│   │   ├── teammate-4-gemini-subscription-cli-specialist.md
│   │   ├── teammate-5-public-data-source-connector.md
│   │   ├── teammate-6-data-flow-architect.md
│   │   ├── teammate-7-reliability-fallback-engineer.md
│   │   └── teammate-8-adversarial-coverage-auditor.md
│   ├── distilled/                           # teammate 요약 (1:1 source-raw)
│   │   └── teammate-1-summary.md ~ teammate-8-summary.md (8 files)
│   └── cross-cutting/                       # teammate 횡단 분석 (6 files)
│       ├── self-validation-3layer.md        # 1·2·3층위 자기 점검
│       ├── parking-lot.md                   # 8 teammate 파킹로트 통합 (raw 70, 카테고리 통합 52)
│       ├── inter-teammate-questions.md      # 합의 15 + 충돌 6 + 미해결 17
│       ├── conflicts-with-rounds-01-02-03.md # 1·2·3차와의 정합 15 / 충돌 6 / 신규 35 박제 (AL4 / CF4 / N4)
│       ├── framework-deviation.md           # framework 원본 5×2 vs 본 라운드 8 변형 + 재실행 incident 박제
│       └── subscription-cli-compliance-matrix.md  # 신규 kind — 사용자 4차 anchor (OpenAI/Gemini 구독 CLI) 횡단 매트릭스
└── synthesis/                               # 종합 단계 산출물 (현재 비어있음)
    └── .gitkeep
```

## 다음 라운드 추가 방법

1. `round-NN-{slug}/` 디렉터리 생성. NN은 zero-padded 2자리(round-01, round-02). 100차 도달 시 3자리로 확장.
2. 라운드별 `README.md`·`00-context/`·`raw/`·`distilled/`·`cross-cutting/` 동일 구조 복제.
3. `_meta/manifest.yaml`에 라운드 항목 추가.
4. `_meta/assumption-axes-log.md`에 채택 축 append.
5. 이전 라운드와 충돌·합의 지점은 `synthesis/round-XX-XX-merge.md`에서 종합.

## 절대 기준 적용 표시

이 폴더의 모든 파일은 다음 원칙에 종속된다:
- **절대 기준 ① (품질)**: 분량·속도·편의보다 추적 가능성·재사용성·재현성 우선.
- **절대 기준 ② (로컬 실행)**: 외부 API·SaaS·원격 실행 전제가 섞인 산출물은 frontmatter 경고 박제.
- **절대 기준 ③ (승인 후 산출)**: 본 폴더는 "조사 결과 저장"만 허용. PRD 본문·종합 결론은 사용자 승인 후 별도 작성.
