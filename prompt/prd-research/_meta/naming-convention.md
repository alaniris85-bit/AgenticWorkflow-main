---
type: meta-rules
purpose: 폴더·파일·메타데이터 네이밍 규칙. 라운드 추가·종합 시 일관성 보장
created: 2026-04-26
authority: 절대 기준 ① (재사용성·추적 가능성)
---

# Naming & Metadata Convention

## 1. 디렉터리 네이밍

| 레벨 | 패턴 | 예시 |
|---|---|---|
| 라운드 | `round-NN-{topic-slug}/` | `round-01-prd-direction/` |
| 라운드 내부 | `00-context/`, `raw/`, `distilled/`, `cross-cutting/` | (고정) |
| 종합 | `synthesis/{round-range}-{topic}.md` | `synthesis/r01-r02-merge.md` |
| 메타 | `_meta/` (언더스코어 prefix로 라운드와 분리) | `_meta/manifest.yaml` |

**라운드 번호**: zero-padded 2자리(01-99). 100차 도달 임박 시 `round-001/` 3자리로 마이그레이션 (정렬 깨짐 방지).

**Topic slug**: 영소문자 + hyphen. 한국어 금지 (파일시스템 호환성).

## 2. 파일 네이밍

### Raw 파일 (teammate 원문)
```
raw/teammate-{id}-{role-slug}.md
```
- `id`: 1자리 숫자 (라운드 내 일련번호)
- `role-slug`: kebab-case (예: `workflow-architect`, `scenario-explorer`)

### Distilled 파일 (요약)
```
distilled/teammate-{id}-summary.md
```
- raw와 1:1 대응. frontmatter `source-raw` 필드로 raw 경로 역참조 의무.

### Cross-cutting 파일 (횡단 분석)
```
cross-cutting/{kind}.md
```
- `kind`: `self-validation-3layer`, `parking-lot`, `inter-teammate-questions`, `conflicts`, `consensus` 등.
- 라운드 간 횡단(라운드 N개 통합)은 `synthesis/`로 이동.

### Context 파일 (라운드 컨텍스트)
```
00-context/{kind}.md
```
- `kind`: `original-prompt`, `assumption-axis`, `teammate-config`, `open-questions-for-user` 등.

## 3. Frontmatter (YAML 메타데이터) — 모든 .md 파일 의무

### 공통 필수 필드
```yaml
---
type: raw | distilled | cross-cutting | context | meta-log | meta-rules | index
round: round-NN
created: YYYY-MM-DD
---
```

### Raw 파일 추가 필드
```yaml
teammate-id: 1
teammate-role: workflow-architect
agent-id: <agent UUID>          # 재현성 추적
assumption-axis: "{axis}"
original-prompt-ref: 00-context/teammate-config.md#teammate-1
sources-count: <N>              # 외부 인용 수
local-execution-conflict: true|false   # 절대 기준 ② 위반 가능성
```

### Distilled 파일 추가 필드
```yaml
source-raw: raw/teammate-N-{role}.md
distillation-method: "원문의 결론·표·Top-N만 추출, 새로운 종합 없음"
distilled-by: claude-opus-4-7
local-execution-conflict: true|false   # raw에서 상속
```

### Cross-cutting 파일 추가 필드
```yaml
sources:
  - raw/teammate-1-{role}.md
  - raw/teammate-2-{role}.md
  ...
analysis-kind: validation | parking-lot | conflicts | consensus | questions
```

### Context 파일 추가 필드
```yaml
context-kind: original-prompt | assumption-axis | teammate-config | open-questions
```

## 4. 라운드 추가 절차 (체크리스트)

새 라운드 N차 시작 시:

```
[ ] mkdir -p prd-research/round-NN-{slug}/{00-context,raw,distilled,cross-cutting}
[ ] round-NN-{slug}/README.md 작성 (라운드 인덱스)
[ ] _meta/manifest.yaml에 라운드 항목 추가
[ ] _meta/assumption-axes-log.md에 채택·미채택 축 append
[ ] 00-context/ 4개 파일 작성
[ ] teammate 실행 후 raw/ 원문 저장 (변경 금지)
[ ] distilled/ 요약 작성 (frontmatter source-raw 필수)
[ ] cross-cutting/ 분석 작성
[ ] 라운드 README와 root README 갱신
```

## 5. 종합(synthesis) 단계 네이밍

```
synthesis/r01-only-{topic}.md          # 단일 라운드 종합
synthesis/r01-r02-merge-{topic}.md     # 다중 라운드 통합
synthesis/r01-r05-final-prd-input.md   # PRD 입력 직전 통합
```

종합 파일은 frontmatter `synthesizes-rounds` 필드로 어느 라운드들을 통합했는지 명시.

## 6. 절대 기준 ② 위반 표시 의무

**Branch A(외부 API)·SaaS·원격 실행 전제를 권고·분석·언급한 모든 파일**은 frontmatter에 다음 박제:
```yaml
local-execution-conflict: true
local-execution-note: "{어떤 권고가 어떤 조건에서 ② 위반 가능한지 1줄}"
```

종합 단계에서 이 플래그를 grep하여 충돌 자동 탐지 가능.

## 7. 변경 통제

이 파일(`naming-convention.md`)을 수정할 때:
- 절대 기준 3 (CCP) 적용: Step 1 의도 → Step 2 영향 범위 → Step 3 변경 설계
- 변경 이유는 `synthesis/` 또는 별도 ADR로 기록 (DECISION-LOG 패턴)
- 하위 호환성 깨지면 마이그레이션 SOP 동봉
