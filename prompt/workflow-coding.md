---
type: workflow-coding-spec
created: 2026-05-01
revised: 2026-05-03 (8차 — E31 박제: Cross-Round Adversarial Continuum + Anchor-Priority Hardening Layer (CRAC-APH) 신설. 7차 박제 후 5차 적대적 성찰 (Agent A·B·C 22 공격 — A5-1~7 + B5-1~7 + C5-1~8) 결과 ★ 확정 훼손 2건 + 가능 훼손 7건 외과적 보강. (E31-A — C5-7) §1.6 anchor 우선순위 매트릭스 immortal MappingProxyType 박제 + §0.4-hex 신설 — anchor ① ≻ anchor 8 ≻ anchor ② ≡ ③ ≡ ④ ≡ ⑤ ≡ 6 ≻ anchor 7; anchor 6 vs anchor 8 충돌 시 anchor ① 직접 호출 결정 + audit `anchor-conflict-resolution` 박제 의무. (E31-B — C5-3) V-N 분해 거버넌스 atomic re-mapping + verbatim 100% 자기 검증 + 자동 롤백 — 사용자 명시 승인 후 LLM 재매핑 → 자기 검증 FAIL 시 audit `vn-remap-rollback` + 변경 폐기. (E31-C — A5-1) Phase 0 Anthropic API outage SLA — 5분 대기 임계 박제 + 누적 outage 카운터 + 카운터 임계(15분/일) 도달 시 사용자 비기술 안내 + Phase 3 평행 진입 자동 트리거 (Q-σ 미승인 시 fallback). (E31-D — A5-5) Cross-Ref Matrix Completeness Validator — Appendix A.1·B.1 매트릭스 갱신 보류 (W-4.3·W-4.4) 자동 검출 + audit `cross-ref-matrix-stale` + PR 거부. (E31-E — A5-6) anchor 8 재발동 거버넌스 5단계 protocol — 신규 ★ 확정 훼손 식별 → anchor ① 직접 호출 → 본문 박제 정당화 audit → anchor 7 정합 영역 명시 → 발동 후 audit log 누적. (E31-F — B5-1) SC-6.3 trilemma 시점 모순 해소 — Phase 0/1는 면-①·② 2면 / Phase 2+는 면-③ 추가 — phase-dependent thresholds 박제. (E31-G — B5-5) 부록 분량 임계 자기 점검 — 부록/본문 ≥ 50% 시 자기 점검 / ≥ 60% 시 분할 권고 / ≥ 75% 시 별도 문서 분리 의무 + nightly cron 검증. (E31-H — C5-1) anchor 8 ★ 확정 훼손 식별 5-criteria 체크리스트 박제 immortal frozenset — (i) ★ 받기 차단 / (ii) ★ verbatim 신성성 invisible / (iii) ★ 충분히 이해 측정 무효 / (iv) ★ 4 키워드 임계 자의 변경 / (v) anchor ④ 직접 위반. 5건 중 1+ 충족 시 anchor 8 발동 후보. (E31-I — C5-6) Appendix RLM rolling 정책 — 활성 layer (최신 2 round) / 압축 layer (3+ round 전 — 권고·반영 매트릭스 *집계 줄*만 보존) / archive layer (별도 문서 분리). RLM 본질을 PRD 부록에 내재. 신규 도입: ADR-47~55 9건, R24~R30 7건, sub-routine E (cross-round adversarial continuum executor) 신설, dispatcher P7.21~P7.28 8 branch, §0.4-hex, §1.6-bis anchor 우선순위 매트릭스 본문 박제, §13.5.9 신설, §13.2 schema 6 필드, §15.3 row 57~65 9 신규, S0-prereq-E, S17.27~S17.34 8 hook scripts, S29.23~S29.30 8 integration tests, §22.5.8 신설, §25.10.7 신설. E1~E30의 *cross-round adversarial defense + anchor priority hardening 보강*이며 신규 도입 의무는 5차 성찰 결함 보강에 한정 — 기박제 lock 침범 0건)
revised-7: 2026-05-02 (7차 — E30 박제: Failure-Path & SOT-Race Hardening Layer (FPSRH) 신설. 6차 박제 후 적대적 설계 결함 탐지 10건(치명 7 + 위험 3 — D-01~D-10) 외과적 보강. (D-01) translator agent 사망(OOM·timeout) 처리 경로 신설 — 90s liveness probe + T2 escape, (D-02) `retranslation_queue.lock` (fcntl.flock) 신설 — glossary edit hook과 sub-routine D drain race 차단, (D-03·D-10) §9.6.1 TP-16 신설 — intra-step glossary term 일관성 검증 (parallel lane 간 동의어 분산 차단), (D-04) `llm_advisory_review_reset_ts` 필드 + `/reset-llm-advisory-threshold` slash command + §23.4 halt-resume protocol 신설 — threshold breach 시 session 영구 정지 차단, (D-05) parallel lane timeout 시 T2 member skip + active_agent stale cleanup을 step-entry까지 단축 — zombie agent 24h 잔존 차단, (D-06) english_only scope를 exception handler·audit_emit·narration construction까지 확장, (D-07) `token_count(p) = len(p.read_bytes())` byte-based hardcode 명시 + 외부 token API 금지, (D-08) §18.3.1 신설 — parent ADR-01~08 verbatim transcription 의무화 (child ADR format drift 차단), (D-09) WAL `state_hash_before/after` 필드 + idempotent auto-replay 로직 (§23.3 augmented), (D-10) intra-step glossary term 일관성 검증 — N개 lane 간 동의어 분산 시 T3 fallback. 신규 도입: ADR-40~46 7건, TP-16, R22~R23, sub-routine D enhancement, dispatcher P7.7~P7.14 8 branch, §13.5.8, §23.4, §25.10.6, §15.3 row 46~55, S0-prereq-D, S17.19~S17.26, S29.15~S29.22. E1~E29의 *failure-path 보강*이며 신규 도입 의무는 *결함 보강만*에 한정 — 기박제 lock 침범 0건)
revised-6: 2026-05-02 (6차 — E29 박제: Python Hardcode Mandate — Hallucination Containment Layer 신설. *엄밀·100% 정확·반복 수행* 필요한 task/skill/function 24개(P1 18 + P2 6)를 LLM 휴리스틱이 아닌 Python stdlib(uuid·hashlib·pathlib·os.replace·json·yaml)만으로 구현 강제 — orchestrator 4 sub-routine + q1_dispatcher 23 branch + 17 validator + PPC partial-order + TP-1~14 SoT reference table + concurrency 5 mechanism이 *immortal hardcode*. LLM advisory는 *결정론과 분리*하여 §22.5 카운터로만 추적 (block 없음). 본 lock은 E1~E28의 *명시적 강화*이며 신규 의무 도입 0건 — spec drift 차단 + LLM 휴리스틱 우회 0건이 목적. + ADR-38·39 신설 + §0.4-quad 신설 + §3.2 R21 신설 + §3.3 sub-routine A·B·C·D Python invariant 박제 + §6.5.6 + §9.6 TP-15 + §13.5.6 + §15.3 row 41·42·43·44 + §17.3·§19.2 row + §22.1·§22.2 augmented + §22.4 ripple-map E29 row + §22.5 advisory seam 강화 + §25.10 ordering executor hardcode + §26 매핑 + §27 R-ω 신규)
revised-5: 2026-05-02 (5차 — E24·E25·E26·E27·E28 박제: Translator-Swarm Decision Rule + Translation Subtask Visibility · Glossary Versioning + Stale Cache Invalidation · Semantic Preservation Verifier (LLM-as-judge + Glossary Term Recall) · Translator Skill Entry · Translator Operator Commands 신설 — 2대 절대 기준(품질·영어/번역) 정합 강화 라운드 5 lock-in + ADR-33~37 신설 + §9.6 TP-11~14 추가 + §9.7 parallel mode + §13.2 schema 4 필드 추가(translation_subtasks·glossary_version·glossary_version_at_translation·semantic_score) + §6.2 hook 신규 row 3(glossary_change_invalidate · semantic_score_below_threshold · translation_subtask_orphaned) + §16 surface 매트릭스 skill·command row + §25.2 PPC-1 measurable + §25.6-ter PPC-7 augmented)
revised-4: 2026-05-02 (4차 — E15·E16·E17·E18·E19·E20·E21·E22·E23 박제: Change-Intent Gate · Cross-Section Dependency Matrix · PPC Gate Ordering · Orchestrator Decomposition · Dispatcher Branch Priority · Translation Pairing Policy SoT · LLM Advisory False-Negative Tracking · Sub-agent-vs-Agent-Teams Decision Tree · Ko-Pair Absorption Helper 신설 — 시니어 아키텍트 30년차 관점 CCP 3원칙(의도·파급·설계) 결합도·응집도 강화 라운드 9 lock-in + ADR-24~32 신설 + §0.4-ter·§2.4-bis·§3.3 재구성·§6.5·§9.6·§9.7·§22.4·§22.5·§25.10 신설 + PPC-1 change_intent gate 강화)
revised-3: 2026-05-02 (3차 — E13·E14·E14b 박제: English-Only Operation · Per-Step Korean Translation Pairing · Translator parent-realpath-copy 신설 + §16 영어 운용 표 전면 재구성 + §9 translator invocation contract 강화(step 0/4 신설 + frozen_sha256) + §13.2 translation_pairs schema 확장 + §6.2 hook 신규 row 2개(english_only_violation · translation_pair_missing) + §25 PPC-6/PPC-7 신설)
revised-2: 2026-05-02 (2차 — E9~E12 박제: RLM Dual-Layer · Concurrency Model · Philosophy Preservation Self-Check · Quality-First Execution Mode 신설 + agent-factory & fork-manager Phase 0 빌드 격상 + 평가 기준 3개 파일 Step 11 prerequisite 격상)
user-meta-principles:  # 사용자 메타 원칙 (2026-05-03 8차 — CCP 3원칙 + Hallucination Containment + Failure-Path Hardening + Cross-Round Adversarial Continuum + Anchor-Priority Hardening 박제)
  g-intent-explicit-capture: "코드 작성·수정·추가·삭제 *전*에 변경 의도(분류·목적·제약)를 audit.jsonl change-intent record로 결정성 박제 (E15·R-A)"
  h-impact-ripple-deterministic-enumerate: "변경 시 동기 갱신 의무 파일·섹션·ADR·test row를 cross-section dependency matrix(§22.4)에서 결정적 lookup 의무 (E16·R-B)"
  i-design-cohesion-decoupling: "PPC gate ordering·dispatcher branch priority·orchestrator decomposition·translation pairing SoT·ko-pair helper로 god-object 해체 + 분산 박제 단일화 (E17·E18·E19·E20·E23·R-C·D·E·F·I)"
  j-llm-advisory-false-negative-track: "PPC LLM 보조 판단의 false-negative 누적을 audit.jsonl 카운터 + nightly review로 추적 (E21·R-G)"
  k-agent-team-quality-decision-tree: "sub-agent vs agent-teams 선택 기준 = 품질 (속도·토큰 부정). G-4/5 ceiling 내 quality-first decision tree (E22·R-H)"
  l-translation-quality-extension: "번역 도메인 한정 — sub-agent vs agent-teams 결정을 정량 임계(artifact 수≥4 OR 누적 size≥30000 tokens)로 트리거 + per-artifact TaskCreate(translation_subtask) 가시화 + glossary versioning + semantic preservation verifier(LLM-as-judge + glossary term recall) + skill·command 운영자 entry. PPC-1 신성성 측정 가능 invariant로 환원 (E24·E25·E26·E27·E28·R-J·K·L·M·N)"
  m-python-hardcode-hallucination-containment: "*엄밀·100% 정확·반복 수행* 필요한 task/skill/function (해시 비교·enum 검증·schema parse·path prefix·CAS·WAL·partial-order·matrix lookup·partition 등 결정론 24개)은 LLM 휴리스틱 0건 + Python stdlib(uuid·hashlib·pathlib·os·json·yaml)만으로 구현 강제. LLM 판단·창의·산문(adversarial review·pACS self-rate·fallback narration)은 LLM 유지하되 *결정론 게이트와 seam 분리*. seam 위반 시 PR 거부 (E29·R-ω)"
  n-failure-path-sot-race-hardening: "translator agent 사망 시 liveness probe + T2 escape (D-01·D-05); retranslation_queue 다중 writer race를 fcntl.flock으로 차단 (D-02); intra-step glossary term consistency 검증으로 parallel lane 간 동의어 분산 차단 (D-10·TP-16); LLM advisory threshold breach 시 reset 메커니즘 + slash command로 session 영구 정지 차단 (D-04); english_only scope를 exception handler·audit_emit·narration construction까지 확장 (D-06); token_count byte-based hardcode로 cross-platform 결정성 보장 (D-07·E29 정합); WAL state_hash_before/after로 idempotent auto-replay (D-09); parent ADR-01~08 verbatim transcription 의무화 (D-08·child ADR format drift 차단). 본 원칙은 절대 기준 1(품질) 직접 강화 — 실행 중 발견되는 *failure path와 SOT race*가 silent corruption을 유발할 가능성을 사전 차단 (E30·R-Ω)"
  o-cross-round-adversarial-continuum-anchor-priority-hardening: "5차 적대적 성찰의 ★ 확정 훼손 2건(C5-3 V-N 재매핑 / C5-7 anchor 우선순위) + 가능 훼손 7건을 외과적 보강. (a) anchor 우선순위 매트릭스 immortal MappingProxyType — anchor ① ≻ anchor 8 ≻ anchor ② ≡ ③ ≡ ④ ≡ ⑤ ≡ 6 ≻ anchor 7; anchor 6 vs anchor 8 충돌 시 anchor ① 직접 호출 (E31-A·C5-7); (b) V-N 분해 거버넌스 atomic re-mapping + verbatim 100% 자기 검증 + 자동 롤백 (E31-B·C5-3); (c) Phase 0 Anthropic API outage SLA + Phase 3 평행 진입 자동 트리거 (E31-C·A5-1); (d) Cross-Ref Matrix Completeness Validator — W-4.3·W-4.4 보류 자동 검출 (E31-D·A5-5); (e) anchor 8 재발동 5단계 거버넌스 + 식별 5-criteria 체크리스트 (E31-E·A5-6 + E31-H·C5-1); (f) SC-6.3 trilemma phase-dependent thresholds (E31-F·B5-1); (g) 부록 분량 임계 50%/60%/75% 자기 점검 (E31-G·B5-5); (h) Appendix RLM rolling 정책 (활성/압축/archive 3-tier) — RLM 본질을 부록에 내재 (E31-I·C5-6). 본 원칙은 절대 기준 1(품질) + 사용자 4축 (a) 철학 보존 + (c) RLM 패턴 절대 유지 직접 강화 — round-N 적대적 성찰 결함이 round-N+1로 누적되는 silent regression을 사전 차단 (E31·R-Ψ)"
parent-workflow: prompt/workflow.md (1950줄, 4차 설계도 — 6차 적대적 성찰 26건 반영본)
parent-prd: prompt/prd.md (1457줄, 4차 적대적 성찰 반영본)
parent-idea: prompt/workflow-idea/workflow-idea.md (2137줄, 5차 감사 반영본)
parent-genome:
  source: AgenticWorkflow (parent organism)
  version: 2026-04-30
  inheritance: full-genome (헌법·SOT·CCP·검증·안전·기억·비판·투명)
  source_path_pin: realpath at copy-time (E1)
output-target:
  child-system: 백신/바이오 QA AI 컨설팅 Agent (개인 참모 시스템)
  build-host: 사용자 macOS Apple Silicon 단일 머신 (NFR-9 가-1)
  build-home: ~/QAConsulting/ (workflow.md L829, immortal)
  install-mode: Claude Code 단독 자동 구현 (anchor ④ 코드 무능 정합)
absolute-anchors-applied:
  - 1-quality-first
  - 2-local-execution-zero-egress
  - 3-no-conclusion-assertion-EXTERNAL-ONLY
  - 3b-star-keyword-thresholds-NO-ESTIMATION
  - 4-user-code-illiterate
  - 5-subscription-cli-only-for-openai-gemini
  - 6-V10-individual-only
  - 7-traceability-without-implementation-detail
  - 8-adversarial-defense-priority-over-traceability
  - 9-anchor-priority-matrix-immortal  # 8차 박제 (E31-A·C5-7) — anchor ① ≻ anchor 8 ≻ ②≡③≡④≡⑤≡6 ≻ 7; anchor 6 vs 8 충돌 시 anchor ① 직접 호출
  - 10-cross-round-adversarial-continuum  # 8차 박제 (E31-A~I·5차 성찰) — round-N 결함이 round-N+1로 누적되는 silent regression 차단
user-absolute-axes:  # 사용자 명시 4축 (2026-05-02 강조)
  a-philosophy-preservation: "기존 workflow의 철학·목적·핵심 완벽 보존 — 일부 기능 업데이트가 전체를 붕괴시키지 않음"
  b-sot-multi-agent-zero-conflict: "단일 SOT + 계층적 메모리 + 수십 에이전트 동시 작동 시 데이터 불일치 0건"
  c-rlm-pattern-preserve: "RLM(Recursive Language Model) 패턴 절대 유지"
  d-quality-absolute-speed-token-irrelevant: "속도·토큰 비용 완전 무시 — 품질·질적 수준이 절대 기준"
user-additional-principles:  # 사용자 추가 원칙 (2026-05-02 3차 — 영어 운용 + 한국어 번역 서브에이전트)
  e-english-only-operation: "워크플로우 실행 명령 시 모든 과정(사고·작업·결과물)을 영어로 수행 — AI 영어 성능 천장 활용 (E13)"
  f-per-step-korean-translation-pair: "영어 원본 결과물 생성 후 단계마다 한국어 번역 서브에이전트가 작동 — 모든 Step 산출물 *.ko.md 쌍 강제 (E14)"
  f-bis-translation-quality-extension: "(5차 박제) 번역 도메인 결손 5건 보강 — translator-swarm 자동 격상 + glossary versioning stale invalidation + semantic preservation verifier(LLM-as-judge + glossary term recall) + skill entry + operator slash commands. 사용자 추가 원칙 2의 운영적 완결 (E24~E28)"
status: |
  draft (2차 코딩 스펙 — E1~E12 lock-in)
  본 파일은 *부모 Claude Code가 자식 QA 컨설팅 Agent를 빌드*할 때 따르는 *코드 단위 청사진*이다.
  workflow.md(WHAT/HOW)의 Step 11~18을 *코드 뼈대·인터페이스 계약·테스트 시나리오·실패 경로·동시성 모델·철학 보존 게이트*로 분해.
  실제 코드 작성은 사용자 "이대로 빌드하라" 단언 후 별도 단계.
notation:
  "★": "제1 핵심 목적 verbatim 단위 (V-1~V-10)"
  "BUILD_HOME": "~/QAConsulting/ (절대 경로: /Users/<username>/QAConsulting/)"
  "[L0]": "Anti-Skip gate (산출물 ≥ N bytes)"
  "[L1]": "Verbatim 결정적 검증 (Levenshtein·SHA-256)"
  "[L1.1]": "다국어 verbatim 보존 부속 게이트 (영-한 번역 손실 0%)"
  "[L1.5]": "pACS 자체 평가 (F/C/L)"
  "[L2]": "적대적 리뷰 (@reviewer + Phase 1+ @fact-checker)"
  "[T1~T4]": "Fallback 4계층 (Local retry → Member skip → Single-agent → Abstain)"
  "[F1~F4]": "Fork 4 용처 (K-11 sim / Build dry-run / Adversarial isolation / Inspector replay)"
  "[CCP-1/2/3]": "Code Change Protocol (의도 / 영향 / 설계)"
  "[PPC-1~5]": "Philosophy Preservation Check 5 게이트 (E11)"
  "[CAS]": "Compare-And-Swap atomic write — versioned state.yaml (E10)"
  "[WAL]": "Write-Ahead Log — audit.jsonl intent + commit record pair (E10)"
  "[RLM-L1/L2]": "RLM Dual-Layer (L1 Claude Code 세션 continuity / L2 V-1 답변 longitudinal — E9)"
  "[E13-EOO]": "English-Only Operation — 사고·작업·결과물 전 채널 영어 운용 (사용자 추가 원칙 1)"
  "[E14-PSP]": "Per-Step Korean Translation Pairing — 모든 Step 산출물 *.ko.md 쌍 강제 (사용자 추가 원칙 2)"
  "[PPC-6]": "E13 English-only narration 보존 게이트 (CCP-2 통합)"
  "[PPC-7]": "E14 per-step translation pair 보존 게이트 (CCP-3 통합)"
  "[frozen_sha256]": "영어 원본 동결 — translator 호출 직전 chmod 0444 + SHA-256 박제 (E14 invariant)"
  "[E15-CIG]": "Change-Intent Gate — 모든 코드 변경 commit 직전 audit.jsonl change-intent record 박제 의무 (CCP-1 데이터 구조화)"
  "[E16-CSDM]": "Cross-Section Dependency Matrix — 본 파일 내부 섹션 간 ripple-map (§22.4) 결정성 lookup 의무 (CCP-2 파급 분석)"
  "[E17-PGO]": "PPC Gate Ordering — PPC-1~7 partial-order + interaction matrix (§25.10) — 게이트 동시 발화 시 root attribution 결정성 (CCP-3 설계)"
  "[E18-OD]": "Orchestrator Decomposition — `orchestrator_loop` 4 sub-routine 분해 (lifecycle / sot-write / ppc-self-check / translation-pairing) — god-object 해체 (CCP-3 응집도)"
  "[E19-DBP]": "Dispatcher Branch Priority — q1_dispatcher.py PostToolUse 8+ branches partial-order + short-circuit semantics (§6.5) (CCP-3 설계)"
  "[E20-TPS]": "Translation Pairing Policy SoT — E14 정책 분산 박제(§9.1·9.4·9.5·R8·R16·§13.2·§10.1·§11.4·§25.6-ter)를 §9.6 단일 SoT로 통합 reference (CCP-3 결합도)"
  "[E21-LAT]": "LLM Advisory Tracking — PPC LLM 보조 판단의 false-negative 누적 추적 (§22.5 + audit.jsonl `llm_advisory_fail_no_block` 카운터) (CCP-2 LLM 누설면)"
  "[E22-ATDT]": "Agent-Team Decision Tree — sub-agent vs agent-teams 선택 = 품질 기반 결정 트리 (§2.4-bis), G-4/5 ceiling 내 (CCP-3 설계)"
  "[E23-KPH]": "Ko-Pair absorption Helper — swarm/fork ko-pair 강제 path를 §9.7 단일 helper로 통합 (CCP-3 결합도)"
  "[E24-TSD]": "Translator-Swarm Decision Rule + Translation Subtask Visibility — artifact 수 ≥4 OR 누적 size ≥30000 tokens 시 §9.7 helper가 parallel(swarm) 모드로 격상 + per-artifact TaskCreate(translation_subtask) 가시화 (사용자 추가 원칙 2 운영 완결 1)"
  "[E25-GLV]": "Glossary Versioning + Stale Cache Invalidation — translations/glossary.yaml 변경 시 glossary_version bump → translation_pairs[*].glossary_version_at_translation 비교 → 불일치 시 stale=true + 재번역 큐 (사용자 추가 원칙 2 운영 완결 2)"
  "[E26-SPV]": "Semantic Preservation Verifier — L1.1 verbatim 외에 (안2) @semantic-judge sub-agent score≥4/5 + (안3) glossary term recall ≥0.95 결합 게이트. PPC-1 신성성 측정 가능 invariant로 환원 (사용자 추가 원칙 2 운영 완결 3)"
  "[E27-TSK]": "Translator Skill Entry — .claude/skills/translator/SKILL.md placeholder + ADR-stub. 워크플로우 외부 ad-hoc 번역 호출 시 정책(L1.1·glossary·frozen_sha256·§9.7 helper) 강제 단일 진입점 (사용자 추가 원칙 2 운영 완결 4)"
  "[E28-TOC]": "Translator Operator Commands — /translate, /retranslate-step, /refresh-glossary placeholder + ADR-stub. orchestrator를 trigger하되 SOT 쓰기 권한은 그대로 orchestrator 단독 CAS (사용자 추가 원칙 2 운영 완결 5)"
  "[E30-FPSRH]": "Failure-Path & SOT-Race Hardening Layer — 6차 박제 후 적대적 설계 결함 탐지 10건(D-01~D-10) 외과적 보강. (a) translator-liveness probe 90s heartbeat (D-01) + parallel lane timeout T2 escape (D-05·R18 augmented) + active_agent stale cleanup step-entry 단축 (D-05·§13.5.1); (b) retranslation_queue.lock (fcntl.flock) 단일 lock — glossary edit hook과 sub-routine D drain race 차단 (D-02·§13.5.8 신설); (c) §9.6.1 TP-16 신설 — intra-step glossary term 일관성 검증 (D-10·D-03 spirit); (d) llm_advisory_review_reset_ts + /reset-llm-advisory-threshold slash command + §23.4 halt-resume protocol (D-04·E21 정합); (e) english_only scope 확장 (exception handler·audit_emit·narration construction — D-06·R15 augmented); (f) token_count byte-based hardcode (D-07·E29 정합 — `len(Path.read_bytes())` 명시 + 외부 token API 금지); (g) WAL state_hash_before/after + idempotent auto-replay (D-09·§13.5.3·§23.3 augmented); (h) parent ADR-01~08 verbatim transcription 의무화 (D-08·§18.3.1 신설·R23 신설). 본 lock은 E1~E29의 *failure-path 보강*이며 신규 의무 도입은 결함 보강에 한정 (사용자 메타 원칙 n)"
  "[translator-liveness]": "translator agent 90s heartbeat probe — invocation 후 90s 내 completion event 미감지 시 §12 T2 escape (member skip + 자동 재시도 max 2 + 그래도 실패 시 T4) (E30-A·R18 augmented)"
  "[queue-flock]": "retranslation_queue.lock (`${BUILD_HOME}/.claude/state.yaml.retranslation_queue.lock`) — fcntl.flock(LOCK_EX) 5s timeout. glossary_change_invalidate hook의 enqueue + sub-routine D의 drain 양쪽 모두 lock 획득 의무. lock 미획득 시 exit 2 (E30-B·§13.5.8)"
  "[intra-step-glossary-consistency]": "Step 내 N개 lane이 동일 glossary term을 서로 다른 한국어 동의어로 번역 시 T3 fallback (single translator 직렬 retry). post-translation consistency check 신설 (§9.7 augmented helper) — 모든 artifact·lane 간 glossary term mapping 1:1 검증 (E30-C·TP-16)"
  "[llm-advisory-reset]": "llm_advisory_review_reset_ts field (state.yaml.ppc_last_check) + /reset-llm-advisory-threshold slash command — threshold breach 시 user explicit assertion으로 counter reset + reset_ts 기록 + audit `llm-advisory-review-resolved` event emit + 다음 Step entry unblock (E30-D·E21 정합)"
  "[wal-state-hash-replay]": "WAL intent record에 state_hash_before/after 필드 신설 — partial-write crash 후 session_start에서 sha256(current_state) vs intent.state_hash_after 비교; 일치 시 idempotent auto-replay (orphan commit 자동 append); 불일치 시 user manual recovery (E30-G·§13.5.3·§23.3)"
  "[token-count-byte-based]": "`token_count(p: Path) -> int = len(p.read_bytes())` byte-count로 명시. 외부 token API (Anthropic SDK·tiktoken 등) 결정론 함수 안 호출 금지 (E29·E30-F 정합). cross-platform 동일 결과 보장 (UTF-8 byte 결정성)"
  "[parent-adr-transcription]": "Parent workflow.md의 ADR-01~08 8개를 child build S0-prereq-B에서 *verbatim transcribe* 의무화. child ADR-09~46와 동일 §18.2 format으로 적용 — child ADR format drift 0건 (E30-H·§18.3.1·R23)"
  "[E31-CRAC-APH]": "Cross-Round Adversarial Continuum + Anchor-Priority Hardening Layer — 7차 박제 후 5차 적대적 성찰 22 공격(A 7+B 7+C 8) 결과 ★ 확정 훼손 2건 + 가능 훼손 7건 외과적 보강. (E31-A) anchor 우선순위 매트릭스 immortal + anchor 6 vs 8 충돌 시 anchor ① 직접 호출 (C5-7); (E31-B) V-N 분해 거버넌스 atomic re-mapping + verbatim 100% + 자동 롤백 (C5-3); (E31-C) Phase 0 outage SLA 5분 임계 + 누적 카운터 + Phase 3 평행 진입 자동 트리거 (A5-1); (E31-D) Cross-Ref Matrix Completeness Validator — Appendix A.1·B.1 갱신 보류 자동 검출 (A5-5); (E31-E) anchor 8 재발동 5단계 protocol (A5-6); (E31-F) SC-6.3 trilemma phase-dependent thresholds (B5-1); (E31-G) 부록 분량 임계 50/60/75% 자기 점검 (B5-5); (E31-H) anchor 8 ★ 확정 훼손 식별 5-criteria 체크리스트 immortal frozenset (C5-1); (E31-I) Appendix RLM rolling 정책 (활성/압축/archive 3-tier) (C5-6). 본 lock은 E1~E30의 *cross-round adversarial defense + anchor priority hardening 보강*이며 신규 의무 도입은 5차 결함 보강에 한정 (사용자 메타 원칙 o)"
  "[anchor-priority-matrix]": "ANCHOR_PRIORITY_ORDER MappingProxyType — `{1: ('quality_first', 0), 8: ('adversarial_defense', 1), 2: ('local_execution_zero_egress', 2), 3: ('no_conclusion_external_only', 2), 4: ('user_code_illiterate', 2), 5: ('subscription_cli_only', 2), 6: ('v10_individual_only', 2), 7: ('traceability_without_impl_detail', 3)}` (key=anchor ID, value=(name, priority_rank — lower=higher priority); 동일 priority_rank는 동등). anchor 6 vs anchor 8 충돌 시 priority_rank 비교 → anchor 8 우선 (rank 1 < rank 2); 그러나 ★ 충돌(6과 8 동시 위반)이 anchor 6 본질 침범 정도가 anchor 8 본질 침범 정도보다 ≥ 50% 더 심각 시 anchor ① 직접 호출 의무 — `validate_anchor_priority.py` (S33) 정합성 검증 + audit `anchor-conflict-resolution` 박제 (E31-A·C5-7)"
  "[vn-governance]": "V-N 분해 immortal MappingProxyType `VN_DECOMPOSITION` — V-1~V-10 키와 verbatim 단위 매핑. V-N 변경 시 (i) 사용자 명시 승인 의무, (ii) atomic re-mapping (single LLM transaction; partial 갱신 0건), (iii) verbatim 100% 자기 검증 (변경 후 재매핑이 원래 V-N 신성성 보존 검증), (iv) 자기 검증 FAIL 시 audit `vn-remap-rollback` + 변경 폐기. `validate_vn_governance.py` (S33) — V-N 변경 audit log + verbatim sha256 매니페스트 검증 (E31-B·C5-3)"
  "[phase0-outage-sla]": "Phase 0 Anthropic API outage SLA — 단발 outage ≤ 5분 (audit `phase0-outage-detected` + 사용자 비기술 카운트다운 박제); 누적 outage ≥ 15분/일 도달 시 `phase0_outage_threshold_breach` hook (§6.2 / P7.22) → exit 2 + audit `phase0-outage-threshold-breach` + Phase 3 평행 진입 자동 트리거 제안 (Q-σ 미승인 시 fallback). state.yaml.phase0_outage_state schema (cumulative_outage_minutes_today / last_outage_ts / breach_threshold_reached). 임계 5분/15분 자체는 능동 추정 박제 — 사용자 부정 시 ADR-50 supersede (E31-C·A5-1)"
  "[cross-ref-matrix-validator]": "Appendix A.1·B.1 매트릭스 갱신 누락 검출 — 신규 박제 (가-7·R-10·E30·E31 등) 발생 후 Appendix A.1 V-N 매트릭스 + Appendix B.1 final-research §N cross-ref 갱신 의무. `validate_cross_ref_matrix.py` (S33) — diff 검출 시 audit `cross-ref-matrix-stale` + PR 거부 (E31-D·A5-5·W-4.3·W-4.4)"
  "[anchor8-invocation-protocol]": "anchor 8 재발동 5단계 거버넌스 — (1) 신규 ★ 확정 훼손 식별 (5-criteria immortal frozenset 체크: ★ 받기 차단 / ★ verbatim 신성성 invisible / ★ 충분히 이해 측정 무효 / ★ 4 키워드 임계 자의 변경 / anchor ④ 직접 위반 — 1+ 충족 시 후보) → (2) anchor ① 품질 절대우선 직접 호출 (audit `anchor1-direct-invocation`) → (3) 본문 박제 정당화 audit `anchor8-invocation` (★ 확정 훼손 사유 + anchor 7 한정 풀기 정당화) → (4) anchor 7 정합 영역 명시 (cross-ref + 부록·meta·태그 영역은 anchor 7 정합 유지) → (5) 발동 후 audit log 누적 (`anchor8_invocation_log` schema field). `validate_anchor8_invocation.py` (S33) — 5단계 audit trail 정합 검증 (E31-E·A5-6 + E31-H·C5-1)"
  "[anchor8-criteria]": "ANCHOR8_INVOCATION_CRITERIA frozenset — `frozenset(['star_receiving_blocked', 'verbatim_sanctity_invisible', 'sufficient_understanding_measurement_invalid', 'star_4_keyword_threshold_arbitrary_change', 'anchor4_direct_violation'])`. 5건 중 1+ 충족 시 anchor 8 발동 후보 — frozenset 박제로 mutable mutation 0건 (E31-H·C5-1)"
  "[sc63-phase-dependent]": "SC-6.3 ★ 측정 trilemma phase-dependent thresholds — Phase 0/1: 면-① + 면-② 2면 PASS = SC-6.3 PASS / Phase 2+: 면-① + 면-② + 면-③ 3면 모두 PASS = SC-6.3 PASS. PHASE_DEPENDENT_SC_THRESHOLDS MappingProxyType — `{0: ('face1', 'face2'), 1: ('face1', 'face2'), 2: ('face1', 'face2', 'face3')}`. `validate_sc63_phase_dependent.py` (S33) (E31-F·B5-1)"
  "[appendix-size-threshold]": "부록/본문 비율 자기 점검 임계 — ≥ 50% 시 audit `appendix-size-warning` + 자기 점검 의무 / ≥ 60% 시 audit `appendix-size-split-recommended` + 분할 권고 / ≥ 75% 시 `appendix_size_threshold_breach` hook (§6.2 / P7.24) → exit 2 + 별도 문서 분리 의무. nightly cron으로 자동 측정. `validate_appendix_size_threshold.py` (S33) (E31-G·B5-5)"
  "[appendix-rlm-rolling]": "Appendix RLM rolling 정책 (3-tier) — (활성 layer) 최신 2 round 반영 로그는 verbatim 보존; (압축 layer) 3+ round 전 반영 로그는 *권고·반영 매트릭스 집계 줄*만 보존 (full self-disclose는 archive); (archive layer) ≥ 5 round 전 반영 로그는 별도 문서 분리 (`prompt/prd-archive/reflection-rounds-N-to-M.md`). `validate_appendix_rlm_rolling.py` (S33) — round count 결정성 검증 + 압축 layer aggregation 정합 (E31-I·C5-6)"
  "[E29-PHM]": "Python Hardcode Mandate — Hallucination Containment Layer. 결정론 24개 항목(P1 18 + P2 6: orchestrator 4 sub-routine + q1_dispatcher 23 branch + 17 validator hook + PPC partial-order + TP-1~14 SoT + concurrency 5 mechanism + frozen_sha256/L1.1/coverage check + ripple-map lookup + change_intent enum)은 Python stdlib만으로 구현; LLM 휴리스틱 0건. LLM advisory(adversarial review·pACS self-rate·semantic judge·PPC advisory)는 *seam 분리* — 결정론 PASS면 advisory FAIL은 §22.5 카운터만 증분, block 없음 (사용자 새 절대 기준 m)"
  "[python-hardcode]": "Python stdlib only(uuid·hashlib·pathlib·os.replace·json·yaml — 외부 의존 0건) + immortal data structure(GATE_PRIORITY_ORDER tuple·HANGUL_RANGE·DISPATCHER_PRIORITY·TP_TABLE·MATRIX dict)로 구현 — heuristic·자유생성·임의재정렬 0건 (E29 invariant)"
  "[advisory-seam]": "결정론 게이트(파이썬)와 LLM advisory(자유 판단)의 *분리 의무 경계* — 결정론 PASS 시 advisory FAIL은 §22.5 `llm_advisory_fail_no_block` 카운터 증분만, exit 2 0건. seam 침범(advisory가 block 권한 행사) 시 PR 거부 (E29·E21 정합)"
  "[translation-subtask]": "TaskCreate per artifact — {parent_step_id, artifact_path, translator_agent_id, status, glossary_version_at_translation, l11_pass, semantic_score, ts} (E24 schema)"
  "[glossary_version]": "translations/glossary.yaml top-level field — monotonic counter; bump on any term add/remove/edit (E25)"
  "[semantic_score]": "translation_pairs[*].semantic_score — {judge_score: 0~5, term_recall: 0.0~1.0, combined_pass: bool} (E26 schema)"
  "[change-intent]": "변경 의도 record schema — {classification, motivation, impact_set, ccp_classification, ts, change_id} (E15)"
  "[ripple-map]": "Cross-Section Dependency Matrix — column=변경 대상, row=동기 갱신 의무 (E16)"
  "[gate-ordering]": "PPC partial-order 우선순위 + interaction matrix (E17)"
  "[ko-pair-helper]": "swarm·fork·step-exit ko-pair 강제 단일 helper (E23)"
forbidden:
  - 사용자 코드 작성 요구 0건 (anchor ④)
  - 외부 데이터 *저장* 송출 0건 (anchor ②)
  - ★ 4 키워드 임계 시스템 추정 0건 (anchor ③b — 사용자 직접 단언만)
  - SOT 동시 쓰기 (Orchestrator 단일 쓰기 — Sub-agent·Hook·Swarm·Fork read-only)
  - Fork 결과 SOT 직접 mutation (Orchestrator CCP-3 흡수 단계 의무 경유)
  - Fallback 모드에서 LLM 자유 생성 (T4 메시지는 고정 문자열 테이블)
  - PPC-1~5 미통과 코드 변경 (E11)
  - Quality-Extended 모드 자동 진입 (E12 — 사용자 명시 단언만)
  - active_agent의 자기 lane 외 write (E10 lane isolation invariant)
  - Internal narration 채널(audit.jsonl rationale / WAL intent / assertions evidence / state.yaml / Task description / orchestrator planning narration)에 한글 자유 생성 (E13 — 화이트리스트 5개 외 0건)
  - Step 종료 시점 산출물 중 *.ko.md 쌍 미생성 + L1.1 PASS 미충족 (E14 — translation_pair_missing → T4 즉시)
  - 영어 원본 frozen 0444 후 변조 (E14 — frozen_sha256 mismatch → PPC-1 신성성 alarm + T4)
  - 모든 코드 변경 commit 시 audit.jsonl change-intent record 누락 0건 (E15 — `change_intent_missing` hook → exit 2)
  - 변경 PR 시 §22.4 cross-section dependency matrix lookup 누락 0건 (E16 — 동기 갱신 의무 파일 누락 시 PR 거부)
  - PPC-1~7 동시 발화 시 root attribution 누락 0건 (E17 — §25.10 gate ordering + interaction matrix 의무)
  - `orchestrator_loop` god-object 회귀 0건 (E18 — 4 sub-routine 분해 후 단일 함수에 책임 11개+ 흡수 시 PR 거부)
  - q1_dispatcher branch 우선순위·short-circuit 명시 없는 신규 branch 추가 0건 (E19 — §6.5 ordering 의무)
  - E14 분산 박제 위치(§9.1·9.4·9.5·R8·R16·§13.2·§10.1·§11.4·§25.6-ter) 중 한 곳만 변경 0건 (E20 — §9.6 SoT 동기 갱신 의무)
  - LLM advisory false-negative 카운터 누락 0건 (E21 — `audit.jsonl.llm_advisory_fail_no_block` field 미박제 시 PR 거부)
  - sub-agent vs agent-teams 선택 사유에 "속도·토큰 절약" 박제 0건 (E22 — 품질 기반 사유만 §2.4-bis 결정 트리 정합)
  - swarm·fork ko-pair 강제 path 분산 코드 0건 (E23 — §9.7 단일 helper 경유 의무)
  - artifact 수 ≥4 OR 누적 size ≥30000 tokens인 Step에서 §9.7 helper sequential 실행 0건 (E24 — `translator_swarm_decision_violation` hook → exit 2; parallel mode 격상 의무)
  - Step 산출물 *.ko.md 생성 시 `state.yaml.translation_subtasks` 미생성 0건 (E24 — per-artifact TaskCreate 가시화 의무; 누락 시 `translation_subtask_orphaned` hook → exit 2)
  - `translations/glossary.yaml` 변경 commit 시 `glossary_version` field bump 누락 0건 (E25 — `glossary_change_invalidate` hook → exit 2; 미bump 시 PR 거부)
  - `state.yaml.translation_pairs[*].glossary_version_at_translation` 필드 누락 0건 (E25 — 모든 pair 생성 시 현재 glossary_version 박제 의무; 누락 시 PR 거부)
  - L1.1 PASS 산출물 중 `semantic_score.combined_pass=true` 미충족 0건 (E26 — semantic-judge ≥4/5 AND glossary term recall ≥0.95 결합; 미충족 시 `semantic_score_below_threshold` hook → exit 2 + PPC-1 신성성 alarm)
  - 워크플로우 외부 ad-hoc 번역 요청 시 §9.7 helper 우회 0건 (E27 — `.claude/skills/translator/` skill 경유만 허용; 직접 sub-agent 호출 시 `translator_skill_bypass` hook → exit 2)
  - 운영자 slash command(`/translate`·`/retranslate-step`·`/refresh-glossary`) 진행 중 step과 race 0건 (E28 — orchestrator lock 미확인 시 `translator_command_race` hook → exit 2)
  - 결정론 24개 항목(orchestrator 4 sub-routine·q1_dispatcher 23 branch·17 validator hook·PPC partial-order·TP-1~14 SoT·concurrency 5 mechanism·frozen_sha256/L1.1/coverage check·ripple-map lookup·change_intent enum)에 LLM 휴리스틱·자유생성·임의재정렬 0건 (E29 — `validate_python_hardcode.py` static analysis로 LLM API call·random·datetime·자연어 분기 검출 시 PR 거부)
  - 외부 라이브러리 의존(non-stdlib import) 0건 in hook scripts·sub-routine·validator (E29 — Python stdlib uuid·hashlib·pathlib·os·json·yaml 외 import 시 PR 거부)
  - 결정론 게이트가 LLM advisory에 의해 block 행사 0건 (E29·advisory-seam — advisory FAIL은 §22.5 카운터 증분만; advisory가 exit 2 발화 시 PR 거부)
  - PPC partial-order(§25.10)·dispatcher priority(§6.5)·TP-1~15 SoT(§9.6)·matrix(§22.4) 자료구조가 dict·list 변경 가능 객체로 박제 0건 (E29 — Python tuple·frozenset·MappingProxyType 등 immutable container 강제; mutable 박제 시 PR 거부)
  - hash·enum·path·schema·count·threshold·partition 검증을 LLM에게 위임 0건 (E29 — Python `hashlib.sha256().hexdigest()`·`enum.Enum`·`Path.relative_to()`·`jsonschema`·`len()`·정수 비교·`i % n` 직접 호출만 허용)
  - translator agent invocation 후 90s 내 completion event 미감지 시 §12 T2 escape 부재 0건 (E30-A — `translator_liveness_probe` hook 미활성 또는 R18 augmented liveness check 누락 시 PR 거부)
  - parallel translator-swarm lane timeout 발생 시 zombie active_agent 24h 잔존 0건 (E30-A — session_start cleanup이 step-entry까지 단축; lane registry stale entry 발견 시 즉시 release + audit `parallel-lane-timeout-cleanup` 의무)
  - `state.yaml.retranslation_queue` enqueue·drain 양쪽에 fcntl.flock 락 획득 누락 0건 (E30-B — `retranslation_queue.lock` 미획득 시 `retranslation_queue_lock_violation` hook → exit 2; race injection test §15.3 row 47 통과 의무)
  - parallel mode 내 동일 glossary term이 N개 lane 간 서로 다른 한국어 동의어로 번역되는 path 0건 (E30-C — post-translation `intra_step_glossary_consistency_check()` 미수행 시 `glossary_term_intra_step_inconsistency` hook → exit 2; divergence 검출 시 T3 fallback 강제)
  - LLM advisory threshold(N=5) breach 후 reset 메커니즘·user 안내·자동 복구 부재 path 0건 (E30-D — `llm_advisory_review_reset_ts` field 누락 또는 `/reset-llm-advisory-threshold` slash command 미구현 또는 §12.3 `T4-llm-advisory-threshold-breach` fixed message 누락 시 PR 거부)
  - exception handler·audit_emit·narration construction 코드 경로에 한글 코드포인트 LLM 자유 생성 누설 0건 (E30-E — `exception_path_korean_scan` hook 미활성 시 PR 거부; R15 augmented scope 정합)
  - 결정론 함수 안에서 외부 token-counting API(Anthropic SDK `count_tokens`·tiktoken 등) 호출 0건 (E30-F — `token_count(p) = len(p.read_bytes())` byte-based 외 다른 구현 채택 시 `parallel_mode_token_count_method` hook → exit 2; cross-platform consistency test §15.3 row 52 통과 의무)
  - WAL partial-write 후 `intent.state_hash_before/after` 필드 누락 시 idempotent auto-replay 0건 (E30-G — session_start의 §23.3 augmented recovery에서 sha256 비교 없이 commit append 시 `wal_idempotent_replay` hook → exit 2)
  - parent workflow.md의 ADR-01~08을 child `${BUILD_HOME}/docs/architectural-decision-records.md`에 verbatim transcribe 누락 0건 (E30-H — S0-prereq-B 진입 전 §18.3.1 protocol 미수행 시 `parent_adr_format_drift` hook → exit 2; format consistency test §15.3 row 54 통과 의무)
  - anchor 우선순위 매트릭스 ANCHOR_PRIORITY_ORDER가 mutable container(dict·list) 박제 0건 (E31-A — S33 `validate_anchor_priority.py` MappingProxyType 검증; mutable 박제 시 PR 거부; anchor 6 vs anchor 8 충돌 시 anchor ① 직접 호출 누락 시 audit `anchor-conflict-resolution-missing` exit 2)
  - V-N 분해 변경 시 atomic re-mapping + verbatim 100% 자기 검증 누락 0건 (E31-B — S33 `validate_vn_governance.py`; 사용자 명시 승인 audit 미박제 시 PR 거부; 자기 검증 FAIL 시 자동 롤백 미수행 path → `vn_governance_violation` hook exit 2)
  - Phase 0 운영 중 Anthropic API outage 누적 카운터 누락 0건 (E31-C — S33 `validate_phase0_outage.py`; phase0_outage_state schema 미박제 시 PR 거부; 누적 outage ≥ 15분/일 미감지 시 `phase0_outage_threshold_breach` hook 미발화 path 차단)
  - Appendix A.1·B.1 매트릭스 신규 박제 후 갱신 보류 0건 (E31-D — S33 `validate_cross_ref_matrix.py`; nightly cron diff scan 미수행 시 audit `cross-ref-matrix-stale` + PR 거부; W-4.3·W-4.4 보류 형태 자동 검출)
  - anchor 8 재발동 5단계 protocol 위반 0건 (E31-E — S33 `validate_anchor8_invocation.py`; (1) 식별→(2) anchor ① 호출→(3) 정당화 audit→(4) anchor 7 정합 영역 명시→(5) audit log 누적 5단계 audit trail 누락 시 PR 거부)
  - SC-6.3 trilemma 시점 모순 — Phase 0/1에서 면-③ 적용 0건 (E31-F — S33 `validate_sc63_phase_dependent.py`; PHASE_DEPENDENT_SC_THRESHOLDS MappingProxyType 위반 시 PR 거부)
  - 부록/본문 비율 ≥ 75% 도달 후 별도 문서 분리 누락 0건 (E31-G — S33 `validate_appendix_size_threshold.py`; nightly cron 측정 + ≥ 75% 도달 후 별도 문서 미분리 시 `appendix_size_threshold_breach` hook exit 2)
  - anchor 8 ★ 확정 훼손 식별 5-criteria 체크리스트 위반 0건 (E31-H — S33 `validate_anchor8_invocation.py` 5-criteria frozenset 검증; 추가 발동 시 식별 sources 명시 없이 anchor 8 호출 시도 시 PR 거부; ANCHOR8_INVOCATION_CRITERIA mutable 박제 시 PR 거부)
  - Appendix RLM rolling 정책 위반 0건 (E31-I — S33 `validate_appendix_rlm_rolling.py`; 활성/압축/archive 3-tier layer 분류 위반 또는 archive layer (≥ 5 round 전) verbatim 보존 형태 잔존 시 PR 거부)
glossary:
  star: "★ 제1 핵심 목적 인용 마커 — 한 글자 변경 절대 금지"
  star-4-keyword: "V-5·V-6·V-7·V-8 4개 사용자 단언 영역 합칭"
  V-N: "★ verbatim의 N번째 분해 단위 (V-1~V-10)"
  BUILD_HOME: "자식 시스템 빌드 위치 — ~/QAConsulting/"
  PARENT_HOME: "부모 시스템 위치 — realpath snapshot at copy-time"
  Orchestrator: "SOT 단일 쓰기 권한자 = Claude Code 메인 세션 (자식 시스템에서)"
  SOT: "Single Source of Truth — `${BUILD_HOME}/.claude/state.yaml` 단일"
  Fork: "Local temp directory `${BUILD_HOME}/.claude/forks/<fork-id>/` — read-only SOT snapshot + scratch lane"
  Swarm: "Step-scoped agent team (Step 9·14·18 한정 — TeamCreate at entry, TeamDelete at exit)"
  RLM: "Recursive Language Model — Claude Code의 컨텍스트 보존 패턴 (knowledge-index.jsonl + sessions/ + restore_context.py)"
  RLM-L1: "Claude Code 세션 continuity layer (자식의 `${BUILD_HOME}/.claude/context-snapshots/`)"
  RLM-L2: "V-1 답변 longitudinal layer (자식의 `${BUILD_HOME}/.claude/longitudinal/`)"
  ALCOA-plus: "Attributable·Legible·Contemporaneous·Original·Accurate·Complete·Consistent·Enduring·Available 9속성"
  CCP: "Code Change Protocol — Step 1 의도·2 영향·3 설계"
  CAP: "코딩 기준점 1·2·3·4 (코딩 전 사고·단순성·목표 기반·외과적 변경)"
  pACS: "Provenance-Aware Confidence Score — F(Faithfulness)/C(Completeness)/L(Logic)"
  PPC: "Philosophy Preservation Check — E11 5 게이트 (★ 신성성 / SOT 단독 쓰기 / anchor ①~⑧ / G ceiling / RLM dual-layer)"
  CAS: "Compare-And-Swap — versioned state.yaml에서 read-time version 기억 후 write-time에 +1 atomic 시도"
  WAL: "Write-Ahead Log — SOT 쓰기 전 audit.jsonl에 intent record + 쓰기 후 commit record"
  active_agents: "state.yaml의 동시 작동 agent 추적 배열 — agent_id (UUIDv4) / step / lane_path / ts / status"
  lane_registry: "orchestrator가 발급·회수하는 agent별 출력 lane 등록부"
  Quality-Extended: "사용자 명시 단언으로 진입하는 watchdog 비활성 모드 (E12)"
  English-Only-Operation: "사용자 추가 원칙 1 — 워크플로우 실행 시 사고·작업·결과물 전 채널 영어. 화이트리스트 5개(fallback fixed-table / *.ko.md / user_input/*.ko.txt / glossary Korean term / E6 Korean confirmation)만 한국어 (E13)"
  Per-Step-Translation-Pair: "사용자 추가 원칙 2 — 모든 Step 산출물에 *.ko.md 쌍 강제. 누락 시 Step 전이 차단 + T4 즉시 (E14)"
  Translator-Source-Lock: "@translator는 부모 .claude/agents/translator.md realpath copy at S4 + glossary.yaml realpath copy at S6 (E14b)"
  frozen_sha256: "영어 원본 동결 메커니즘 — translator 호출 직전 chmod 0444 + SHA-256 박제, 사후 변조 감지 시 PPC-1 alarm (E14 invariant)"
  translation_pairs: "state.yaml 신규 필드 — {step_id: {artifact_path: {ko_path, l11_pass, frozen_sha256, translator_agent_id, ts}}} (E14 schema)"
  change-intent: "audit.jsonl 신규 record — 코드 변경 commit 직전 의도·분류·영향 박제 (E15 schema)"
  ripple-map: "§22.4 Cross-Section Dependency Matrix — 본 파일 내 한 섹션 변경 시 동기 갱신 의무 섹션 lookup 표 (E16)"
  gate-ordering: "§25.10 PPC 게이트 partial-order + interaction matrix — PPC 동시 발화 시 root attribution 결정성 (E17)"
  orchestrator-decomposition: "`orchestrator_loop`를 4 sub-routine으로 분해 — lifecycle / sot-write / ppc-check / translation-pairing (E18)"
  dispatcher-priority: "§6.5 q1_dispatcher branch partial-order + short-circuit semantics — 우선순위 위반 branch 추가 시 PR 거부 (E19)"
  translation-pairing-sot: "§9.6 — E14 정책 분산 박제를 단일 SoT로 통합 reference (E20)"
  llm-advisory-tracking: "§22.5 — PPC LLM 보조 false-negative 누적 추적 (audit.jsonl `llm_advisory_fail_no_block` 카운터, E21)"
  agent-team-decision-tree: "§2.4-bis — sub-agent vs agent-teams 선택 결정 트리, 품질 기반 (E22)"
  ko-pair-helper: "§9.7 — swarm/fork ko-pair 강제 단일 helper, §10.1·§11.4 I-4는 reference만 (E23)"
decision-locks:
  E1-parent-path: realpath-snapshot-at-copy-time
  E2-self-built-skills: agent-factory-AND-fork-manager-PHASE-0-BUILD; subagent-creator-defer-to-phase-1+
  E3-test-framework: pytest
  E4-fork-impl: temp-directory-WITH-3-layer-isolation-invariant
  E5-slash-cmd-location: child-local-only
  E6-swarm-collapse-mode: user-confirmed-block-AND-60s-timeout-to-T4-abstain
  E7-tdd-timing: per-file-test-first-WITH-S24-integration-full-pass
  E8-eval-files-authoring: Step-11-PREREQUISITE-gate-S0-prereq
  E9-rlm-dual-layer: L1-session-continuity-AND-L2-v1-longitudinal-BOTH-active
  E10-concurrency: agent-id-UUIDv4-AND-lane-registry-AND-WAL-AND-versioned-state-CAS-AND-lane-isolation
  E11-philosophy-preservation: PPC-1-to-5-self-check-INTEGRATED-with-CCP-1-2-3
  E12-quality-extended: default-mode-watchdog-ON; quality-extended-USER-EXPLICIT-ASSERTION-only
  E13-english-only: orchestrator-thinking-AND-tasks-AND-audit-AND-WAL-AND-assertions-AND-progress-narration-MUST-be-English; user-facing-fallback-AND-block-messages-Korean-only-from-fixed-table; whitelist-5-channels-only
  E14-translation-pairing: every-step-output-artifact-MUST-have-companion-ko-md-via-translator; missing-pair-blocks-step-transition-AS-T4-trigger; english-original-frozen-immutable-via-chmod-0444-AND-frozen-sha256-before-translator-invocation
  E14b-translator-source: parent-realpath-copy-at-S4-AND-glossary-yaml-realpath-copy-at-S6
  E15-change-intent-gate: every-commit-MUST-emit-audit-jsonl-change-intent-record-WITH-classification-motivation-impact_set-ccp_classification; missing-record-blocks-commit-AS-PPC-1-augmented-gate
  E16-cross-section-dependency-matrix: section-22-4-MATRIX-lookup-MANDATORY-on-PR; column-source-section-row-sync-update-targets; missing-sync-blocks-PR
  E17-ppc-gate-ordering: section-25-10-PARTIAL-ORDER-PPC-1-gt-PPC-3-gt-PPC-2-gt-PPC-4-gt-PPC-6-gt-PPC-5-gt-PPC-7-AND-interaction-matrix-MANDATORY; root-attribution-deterministic-on-co-fire
  E18-orchestrator-decomposition: orchestrator_loop-DECOMPOSED-INTO-4-sub-routines-lifecycle-AND-sot-write-AND-ppc-self-check-AND-translation-pairing; god-object-regression-blocks-PR
  E19-dispatcher-branch-priority: q1_dispatcher-py-PostToolUse-branches-PARTIAL-ORDER-MANDATORY-section-6-5; new-branch-without-priority-declaration-blocks-PR
  E20-translation-pairing-sot: section-9-6-SINGLE-SOT-FOR-E14-POLICY; section-9-1-AND-9-4-AND-9-5-AND-R8-AND-R16-AND-13-2-AND-10-1-AND-11-4-AND-25-6-ter-ARE-references-only; sync-update-on-policy-change-MANDATORY
  E21-llm-advisory-tracking: section-22-5-AND-audit-jsonl-llm_advisory_fail_no_block-counter-MANDATORY; nightly-review-hook-MANDATORY; threshold-N-5-cumulative-fails-blocks-next-step-entry
  E22-agent-team-decision-tree: section-2-4-bis-DECISION-TREE-QUALITY-FIRST; speed-or-token-rationale-blocks-PR; G-4-AND-G-5-ceilings-HARD-CONSTRAINT
  E23-ko-pair-absorption-helper: section-9-7-SINGLE-HELPER-FOR-swarm-AND-fork-AND-step-exit-ko-pair; section-10-1-AND-11-4-I-4-references-only; distributed-implementation-blocks-PR
  E24-translator-swarm-decision: artifact-count-GTE-4-OR-cumulative-size-GTE-30000-tokens-TRIGGERS-section-9-7-PARALLEL-MODE; per-artifact-TaskCreate-translation_subtask-MANDATORY; sequential-execution-above-threshold-blocks-PR
  E25-glossary-versioning: translations-glossary-yaml-MUST-have-glossary_version-MONOTONIC-COUNTER; bump-on-any-term-change-MANDATORY; state-yaml-translation_pairs-glossary_version_at_translation-FIELD-MANDATORY; mismatch-marks-stale-AND-enqueues-retranslation
  E26-semantic-preservation-verifier: semantic-judge-sub-agent-score-GTE-4-of-5-AND-glossary-term-recall-GTE-0-95-COMBINED-PASS-MANDATORY; below-threshold-blocks-step-transition-AS-PPC-1-augmented-gate; LLM-as-judge-AND-deterministic-recall-COMBINED
  E27-translator-skill-entry: claude-skills-translator-SKILL-md-SINGLE-ENTRY-FOR-AD-HOC-translation; bypass-section-9-7-helper-blocks-PR; placeholder-AND-ADR-stub-IN-5TH-ROUND-FULL-IMPL-DEFERRED-TO-CHILD-BUILD-S35
  E28-translator-operator-commands: claude-commands-translate-md-AND-retranslate-step-md-AND-refresh-glossary-md-PLACEHOLDER; orchestrator-lock-CHECK-MANDATORY; SOT-write-VIA-orchestrator-CAS-ONLY; placeholder-AND-ADR-stub-IN-5TH-ROUND-FULL-IMPL-DEFERRED-TO-CHILD-BUILD-S36
  E29-python-hardcode-mandate: python-stdlib-ONLY-uuid-hashlib-pathlib-os-replace-json-yaml-NO-EXTERNAL-IMPORT; orchestrator-4-sub-routine-AND-q1_dispatcher-23-branch-AND-17-validator-AND-PPC-partial-order-AND-TP-1-15-SoT-AND-concurrency-5-mechanism-IMMORTAL-PYTHON-CONTAINERS-tuple-frozenset-MappingProxyType; LLM-heuristic-IN-DETERMINISTIC-PATH-BLOCKS-PR; LLM-advisory-MUST-BE-SEAM-SEPARATED-FROM-DETERMINISTIC-GATES-section-22-5-counter-only-NO-EXIT-2; static-analysis-validate_python_hardcode-MANDATORY-AT-S33; spec-drift-PROTECTED-BY-section-22-4-ripple-map-AND-section-15-3-row-41-42-43-44; this-lock-IS-EXPLICIT-STRENGTHENING-OF-E1-TO-E28-NOT-NEW-OBLIGATION
  E30-failure-path-sot-race-hardening: translator-liveness-probe-90s-heartbeat-AND-T2-escape-MAX-2-RETRIES-D01-D05; retranslation_queue-lock-fcntl-flock-AT-ENQUEUE-AND-DRAIN-D02-section-13-5-8; intra-step-glossary-term-consistency-check-AFTER-PARALLEL-TRANSLATION-D10-D03-TP-16; llm_advisory_review_reset_ts-FIELD-AND-slash-reset-llm-advisory-threshold-COMMAND-AND-section-23-4-HALT-RESUME-PROTOCOL-D04; english_only-SCOPE-EXTENDED-TO-EXCEPTION-HANDLER-AUDIT_EMIT-NARRATION-CONSTRUCTION-D06-R15-AUGMENTED; token_count-BYTE-BASED-len-Path-read_bytes-NO-EXTERNAL-API-D07-E29-CONSISTENT; WAL-state_hash_before-AND-state_hash_after-IDEMPOTENT-AUTO-REPLAY-D09-section-23-3-AUGMENTED; parent-ADR-01-08-VERBATIM-TRANSCRIPTION-AT-S0-PREREQ-B-D08-section-18-3-1-NEW; active_agent-stale-cleanup-SHORTENED-FROM-24H-TO-STEP-ENTRY-D05-section-13-5-1; this-lock-IS-FAILURE-PATH-HARDENING-OF-E1-TO-E29-NOT-NEW-OBLIGATION
  E31-cross-round-adversarial-continuum-anchor-priority-hardening: ANCHOR_PRIORITY_ORDER-MappingProxyType-IMMORTAL-anchor-1-gt-anchor-8-gt-anchor-2-3-4-5-6-equiv-gt-anchor-7-AND-conflict-resolver-anchor-1-DIRECT-INVOCATION-WHEN-anchor-6-VS-8-CONFLICT-C5-7-E31-A; VN_DECOMPOSITION-MappingProxyType-IMMORTAL-V-1-TO-V-10-AND-atomic-re-mapping-WITH-verbatim-100-PERCENT-self-validation-AND-auto-rollback-ON-FAIL-C5-3-E31-B; phase0_outage_state-schema-AND-5-MIN-SINGLE-OUTAGE-AND-15-MIN-CUMULATIVE-DAILY-THRESHOLD-AND-PHASE-3-PARALLEL-ENTRY-AUTO-TRIGGER-A5-1-E31-C; cross_ref_matrix_completeness_validator-S33-AND-Appendix-A1-B1-DRIFT-DETECTION-AUTO-A5-5-E31-D; anchor8_invocation_protocol-5-STEP-AND-ANCHOR8_INVOCATION_CRITERIA-frozenset-IMMORTAL-5-CRITERIA-A5-6-C5-1-E31-E-E31-H; PHASE_DEPENDENT_SC_THRESHOLDS-MappingProxyType-IMMORTAL-PHASE-0-1-2-FACE-COVERAGE-B5-1-E31-F; appendix_size_threshold-50-PCT-WARNING-60-PCT-SPLIT-RECOMMENDED-75-PCT-MANDATORY-SEPARATION-B5-5-E31-G; appendix_rlm_rolling-3-TIER-active-2-rounds-compressed-3-PLUS-archive-5-PLUS-C5-6-E31-I; static-analysis-validate_anchor_priority-validate_vn_governance-validate_phase0_outage-validate_cross_ref_matrix-validate_anchor8_invocation-validate_sc63_phase_dependent-validate_appendix_size_threshold-validate_appendix_rlm_rolling-MANDATORY-AT-S33; this-lock-IS-CROSS-ROUND-ADVERSARIAL-CONTINUUM-AND-ANCHOR-PRIORITY-HARDENING-OF-E1-TO-E30-NOT-NEW-OBLIGATION
---

# Workflow Coding Spec — Infrastructure Build Blueprint for the Child QA Consulting Agent

> **★ 제1 핵심 목적 (verbatim — 한 글자 변경 0)**
>
> **"QA 업무 중 상사,유관부서의 질문을 충분히 이해하고 답할 수 있도록 정확한 인용 (원문 페이지 캡쳐 + 하이퍼링크 포함)이 붙은 규제 해석, 업계 트렌드, 방향성 답변을 받는 개인 참모 시스템"**

> **본 파일의 위치**: `prompt/prd.md` (WHAT) → `prompt/workflow-idea/workflow-idea.md` (후보·트레이드오프) → `prompt/workflow.md` (HOW 확정) → **`prompt/workflow-coding.md` (본 파일 — CODE 청사진)** → 자식 QA Consulting Agent 빌드 실행.
>
> **본 파일은 *코드 청사진*이다 — 실제 코드 작성은 별도 사용자 단언("이대로 빌드하라" 또는 `/build-prd` 1회) 후 진행.**

> **사용자 4축 절대 기준 (2026-05-02 강조 — 모든 섹션의 상위 제약)**
>
> (a) 기존 workflow 철학·목적·핵심 완벽 보존 / (b) 단일 SOT + 수십 에이전트 동시 작동 데이터 불일치 0건 / (c) RLM 패턴 절대 유지 / (d) 속도·토큰 무시·품질 절대 기준

---

## §0. Position & Inheritance

### §0.1 What this file does *not* re-decide

Anything decided in `prompt/workflow.md` is **immortal** here. This file does not extend, weaken, or re-litigate workflow.md. It only enacts it as code.

| workflow.md decided… | workflow-coding.md must… |
|---|---|
| 18-Step phased structure (Phase 1 Research / Phase 2 Planning / Phase 3 Implementation) | Honor exactly, in build sequence |
| Build location `~/QAConsulting/` (L829) | Treat as `BUILD_HOME` constant — never change |
| 4 leaf sub-agents + 3 parent-borrowed (G-4 ≤5) | Specify each agent's `*.md` skeleton + interface contract |
| 3 unique hook scripts via single `q1_dispatcher.py` (G-5 ≤3) | Specify dispatcher branch matrix + per-branch contract |
| 3 slash commands (G-6 ≤3), 0 MCP (G-7) | No additions |
| SOT = `state.yaml` + `assertions.jsonl` + `audit.jsonl` + corpus & longitudinal indices | Specify atomic write + CAS + WAL + concurrency rules |
| 4-layer verification L0/L1/L1.1/L1.5/L2 | Specify per-layer test cases + failure paths |
| ★ 4-keyword thresholds = user direct assertion only (anchor ③b) | Test cases use only asserted values; no estimation paths in code |

### §0.2 What this file adds (orthogonal to workflow.md)

| Concept | Source | Why orthogonal |
|---|---|---|
| **Fork (F1–F4)** | requirement 4 | workflow.md describes execution; fork is *isolation infrastructure* for Step 4·9·11·14·18 |
| **Step-scoped Swarms** | requirement 2 + workflow.md L1553 | workflow.md mentions step-scoped pattern; this file specifies the lifecycle code |
| **TDD test plan** | absolute criterion 5 | workflow.md does not specify test code structure |
| **3 evaluation criteria files** | this build instruction | Authored under §17·§18·§19 — none exist yet, S0 prerequisite (E8) |
| **Decision locks E1–E12** | conversation-confirmed (2026-05-01·02) | Captured under §20 — changeable only by user re-assertion |
| **agent-factory + fork-manager Phase 0 build** | E2 변경 (사용자 4축 (b)+(d)) | 4 agent + 4 fork lifecycle 일관성 보장 layer |
| **RLM Dual-Layer (E9)** | 사용자 4축 (c) | 자식 시스템도 부모 RLM 패턴 verbatim 발현 |
| **Concurrency Model (E10)** | 사용자 4축 (b) | 수십 에이전트 동시 작동 시 SOT 단일 쓰기 *결정성* 보장 |
| **Philosophy Preservation Self-Check (E11)** | 사용자 4축 (a) | 모든 코드 변경에 5 게이트 자기 점검 |
| **Quality-First Execution Mode (E12)** | 사용자 4축 (d) | 시간 임계가 품질을 가로막을 때 사용자 명시 단언으로 watchdog 비활성 |
| **English-Only Operation (E13)** | 사용자 추가 원칙 1 | 사고·작업·결과물 전 채널 영어 운용 — AI 영어 성능 천장 활용. 화이트리스트 5개만 한국어 (§16 재구성) |
| **Per-Step Korean Translation Pairing (E14)** | 사용자 추가 원칙 2 | 모든 Step 산출물 *.ko.md 쌍 강제 + Step 전이 차단 게이트 + 영어 원본 frozen_sha256 (§9·§13.2) |

### §0.3 Local-execution invariant (anchor ② — applies to every section below)

| Surface | Egress allowed? | Mechanism |
|---|---|---|
| Anthropic Claude API (1차 추론용 질의 텍스트만) | yes (CON-4 1회 송신) | Claude Code default |
| OpenAI Codex / Google Gemini (Phase 1+ 3-way agreement) | subscription CLI only (`codex`, `gemini` OAuth) | API key path BLOCKED at hook layer |
| Anything else (corpus body, audit log, ★ assertions, captures, frozen-copy PDFs, fork outputs, swarm reports) | **NO** | `output_secret_filter.py` PostToolUse hook exit 2 |

Every code construct in this file inherits this invariant. Any code path that would violate it is a build-blocking defect.

### §0.4 사용자 4축 ↔ 본 파일 섹션 매핑 (2026-05-02 박제)

| 사용자 4축 | 본 파일 발현 위치 |
|---|---|
| (a) 철학·목적·핵심 보존 | §0.1 immortal 표 + §25 PPC-1~5 + §18 ADR append-only + 모든 섹션 trailing "★ 제1 목적 연결" 줄 |
| (b) 단일 SOT + 수십 에이전트 데이터 불일치 0건 | §13 SOT 5 file + §13.5 Concurrency Model 5 메커니즘 + §15.3 isolation test |
| (c) RLM 패턴 절대 유지 | §14 RLM dual-layer L1+L2 + §21 S5 parent context hooks copy + §25 PPC-5 |
| (d) 품질·질적 수준 절대 기준 | §12 Fallback T1~T4 (속도 무시 품질 우선) + §15 TDD red-before-green + §19.5 Quality-Extended Mode + §22 3-tier self-audit |

### §0.4-bis 사용자 추가 원칙 ↔ 본 파일 섹션 매핑 (2026-05-02 3차 박제)

| 사용자 추가 원칙 | 본 파일 발현 위치 |
|---|---|
| 1) 모든 과정 영어 (사고·작업·결과물) | §16 표 재구성 (Build progress narration → English) + §16.2 화이트리스트 5개 표 + §3.2 R15 + §6.2 hook `english_only_violation` + §6.4 TDD + §17.3 row + §19.2 row + §22.2 #21 + §25 PPC-6 + E13 lock + ADR-21 |
| 2) 단계마다 한국어 번역 서브에이전트 | §9.1 step 0/4 신설 + §9.4 per_step_translation_pair_check + §3.2 R8 강화 + §6.2 hook `translation_pair_missing` + §13.2 schema `translation_pairs` 신규 필드 + §10.1 swarm absorb 직후 translator + §11.4 invariant #4 + §12.1 T4 trigger + §12.3 fixed-string 4개 + §15.2 신규 test files + §15.3 신규 row + §17.3 row + §19.2 row + §21.1 S4·S6·S26.5·S33.5 + §22.2 #22·#23 + §25 PPC-7 + E14·E14b lock + ADR-22·23 |
| 2-bis) 번역 도메인 운영 완결 (5차 박제) | (a) translator-swarm decision + subtask 가시화: §3.2 R18 + §9.6 TP-11 + §9.7 parallel mode + §13.2 `translation_subtasks` schema + §6.2 hook `translation_subtask_orphaned`·`translator_swarm_decision_violation` + §15.3 row 38 + §21.1 S17.14 + §25.6-ter 강화 + ADR-33 + E24 lock / (b) glossary versioning: §3.2 R19 + §9.6 TP-12 + §13.2 `glossary_version`·`glossary_version_at_translation`·`retranslation_queue` schema + §6.2 hook `glossary_change_invalidate` + §15.3 row 39 + §21.1 S17.15 + §25.6-ter 강화 + ADR-34 + E25 lock / (c) semantic verifier: §3.2 R20 + §9.6 TP-13 + §9.8 신설 + §13.2 `semantic_score` schema + §6.2 hook `semantic_score_below_threshold` + §15.3 row 40 + §21.1 S17.16 + §25.2 PPC-1 measurable + ADR-35 + E26 lock / (d) translator skill: §16.1 surface row + `.claude/skills/translator/SKILL.md` placeholder + §6.2 hook `translator_skill_bypass` + §21.1 S35 + ADR-36 + E27 lock / (e) operator commands: §16.1 surface row + `.claude/commands/{translate,retranslate-step,refresh-glossary}.md` placeholder + §6.2 hook `translator_command_race` + §21.1 S36 + ADR-37 + E28 lock |

### §0.4-ter 사용자 메타 원칙 (CCP 3원칙) ↔ 본 파일 섹션 매핑 (2026-05-02 4차 박제)

> **시니어 아키텍트 30년차 관점**: 코드 작성·수정·추가·삭제는 *의존성·결합도·변경 파급*을 결정성 있게 다뤄야 한다. CCP-1(의도)·CCP-2(영향)·CCP-3(설계) 3원칙을 *런타임 강제 게이트*로 박제.

| CCP 단계 | 본 파일 발현 위치 |
|---|---|
| **CCP-1 의도 파악** (사용자 메타 원칙 g) | §3.2 R6 강화 (PPC-1 + change_intent record 의무) + §6.2 hook `change_intent_missing` + §13.2 audit.jsonl `change-intent` record schema + §13.5.3 WAL intent body 확장 + §15.3 row 29 + §22.1 신규 row + §22.2 #27 + §25.2 PPC-1 강화 (change_intent gate 통합) + §25.7 호출 시점 추가 (pre_commit) + §25.8 audit record schema 확장 + ADR-24 + E15 lock |
| **CCP-2 영향 분석** (사용자 메타 원칙 h·j) | §3.2 R17 신설 (cross-section dep matrix lookup 의무) + §22.4 신설 (Cross-Section Dependency Matrix) + §22.5 신설 (LLM Advisory Tracking) + §13.2 ppc_last_check 확장 (`llm_advisory_fail_no_block` 카운터) + §15.3 row 30 + §15.5 신규 row + §17.3 row + §19.2 row + §22.1 신규 row + §22.2 #28·#29 + §25.9 LLM 평가 표 강화 + ADR-25·30 + E16·E21 lock |
| **CCP-3 설계 (결합도 감소·응집도 증가)** (사용자 메타 원칙 i·k) | §2.4-bis 신설 (sub-agent vs agent-teams decision tree, 품질 기반) + §3.3 의사코드 4 sub-routine 분해 + §6.5 신설 (dispatcher branch priority + short-circuit) + §9.6 신설 (Translation Pairing Policy SoT) + §9.7 신설 (Ko-Pair absorption Helper) + §10.1 swarm_absorb의 ko-pair → §9.7 reference + §11.4 I-4의 ko-pair → §9.7 reference + §15.3 row 31~33 + §15.5 신규 row + §22.1 신규 row + §22.2 #30·#31·#32·#33 + §25.10 신설 (PPC Gate Ordering + Interaction Matrix) + ADR-26·27·28·29·31·32 + E17·E18·E19·E20·E22·E23 lock |

### §0.4-quad 사용자 새 절대 기준 (Hallucination Containment) ↔ 본 파일 섹션 매핑 (2026-05-02 6차 박제)

> **사용자 새 절대 기준 (E29 — 메타 원칙 m)**: "*엄밀·100% 정확·반복 수행*이 필요한 task/skill/function은 LLM 휴리스틱이 아닌 Python 코드로 치환해 할루시네이션을 원천 봉쇄한다." 본 lock은 E1~E28의 *명시적 강화*이며 신규 의무 도입 0건 — spec drift 차단 + LLM 휴리스틱 우회 0건이 목적.

> **3축 평가 결정 기준** (모든 결정론 항목 강제):
> - **엄밀성 (Rigor)**: 100% 정확한 결과 필수 (해시·enum·schema·count·threshold·path·partition 검증)
> - **반복성 (Determinism)**: 같은 입력 → 같은 출력 (idempotent)
> - **할루시네이션 위험 (Hallucination Risk)**: LLM이 잘못 출력할 가능성 (수치·경로·ID·필드명·정규식·order)

> **3축 모두 HIGH = P1 → Python 강제**. **2축 HIGH + 1축 MEDIUM = P2 → 결정론 부분 Python + LLM advisory 분리**. **자유 산문·창의·해석 = LLM 유지(advisory) — block 권한 0건**.

| 결정론 영역 (24개 P1+P2) | 본 파일 발현 위치 |
|---|---|
| **Orchestrator R1·R3·R6·R7·R8·R11·R12·R14·R15·R16·R17·R19** (8 P1 + 4 P2) | §3.2 R-시리즈 + R21 신설 (Python Hardcode Mandate) |
| **Sub-routine A lifecycle (lifecycle_run_leaf/swarm/fork + lane registry)** | §3.3.A — Python stdlib invariant 박제 |
| **Sub-routine B sot-write (CAS + WAL + atomic rename)** | §3.3.B — Python stdlib invariant 박제 |
| **Sub-routine C ppc-self-check (partial-order executor)** | §3.3.C — `GATE_PRIORITY_ORDER` tuple immortal |
| **Sub-routine D translation-pairing (TP-1~15 executor + ko_pair_for_artifact + run_parallel_swarm)** | §3.3.D — Python stdlib invariant 박제 |
| **q1_dispatcher 23 branch + P0~P9 priority** | §6.5 — `DISPATCHER_PRIORITY` tuple immortal + §6.5.6 신설 |
| **17 validator hook (E10·E13·E14·E15·E16·E19·E21·E23·E24·E25·E26·E27·E28)** | §6.2 + §17.x build steps + S33 `validate_python_hardcode.py` |
| **TP-1~15 Translation Pairing SoT reference table** | §9.6 — `TP_TABLE` MappingProxyType immortal |
| **Concurrency 5 mechanism (Agent ID·Lane Registry·WAL·CAS·Lane Isolation)** | §13.5 — uuid·hashlib·pathlib·os.replace stdlib only |
| **PPC partial-order (PPC-1>3>2>4>6>5>7) + co_failures attribution** | §25.10 — `GATE_PRIORITY_ORDER` tuple immortal |
| **Cross-Section Dependency Matrix lookup** | §22.4 — `RIPPLE_MATRIX` MappingProxyType + 결정론 lookup |
| **frozen_sha256 + L1.1 + per-step coverage check** | §9.4·§9.5·§9.7 — `hashlib.sha256` + `Path.rglob` |
| **change_intent enum + audit.jsonl record validation** | §6.2 change_intent_missing + §13.2.1 schema |
| **glossary versioning + monotonic counter + retranslation queue** | §13.2 + §6.2 glossary_change_invalidate — int compare + queue append |
| **round-robin partition (E24 parallel mode)** | §9.7.5 — `sorted(artifacts) + i % n_lanes` 결정론 |

| LLM 유지 영역 (advisory only — block 권한 0건) | 본 파일 발현 위치 |
|---|---|
| Phase 전이 사용자 의사 해석 | §3.2 R10 (LLM 자유) |
| Quality-Extended assertion 의도 이해 | §3.2 R13 |
| update_work_log narration 자유 | §6.2 (parent borrow) |
| context summary / save_context narration | §6.2 (parent borrow) |
| /proceed-planning 사용자 상호작용 | §7 |
| Step 14 [L1.5] pACS self-rate (F/C/L) | §8.2 |
| Step 14 [L2] adversarial review 의견 | §8.2 + §10.3 |
| PPC-1·2·5·6·7 LLM advisory rationale | §25.9 — *결정론 PASS면 advisory FAIL은 §22.5 카운터만, block 0건* |
| @semantic-judge score (E26 LLM 부분) | §9.8 — 변동성은 §22.5 advisory tracking |
| Fallback T2 자유 메시지 (T1·T4는 고정) | §12.3 |

> **Seam 분리 의무 (E29 핵심)**: 결정론 게이트가 LLM 호출하는 일 0건. LLM advisory가 `exit 2` 발화하는 일 0건. 모든 LLM advisory는 `emit_audit("llm-advisory-fail-no-block", ...)` + `increment_audit_counter(...)`로만 효과 발휘 (§22.5).

### §0.4-pent 사용자 잠재 결함 보강 (Failure-Path & SOT-Race Hardening) ↔ 본 파일 섹션 매핑 (2026-05-02 7차 박제)

> **사용자 새 절대 기준 (E30 — 메타 원칙 n)**: 6차 박제 후 적대적 설계 결함 탐지 10건(D-01~D-10)을 외과적 보강. 본 lock은 E1~E29의 *failure-path 보강*이며 신규 의무 도입은 결함 보강에 한정. 절대 기준 1(품질) 직접 강화 — 실행 중 silent corruption을 유발할 *failure path와 SOT race*를 사전 차단.

> **결함 분류 기준** (모든 hardening 항목 적용):
> - **C1 REQ↔DESIGN MAPPING GAPS**: 박제된 invariant가 SoT 표·schema·matrix 행에서 missing
> - **C2 UNDEFINED FAILURE SCENARIOS**: hook exit 2 발화 후 recovery·user 안내·자동 복구 부재
> - **C3 SOT CONTENTION**: 다중 writer race·CAS 충돌·flock 부재로 인한 데이터 일관성 붕괴
> - **C4 TEAMMATE COORDINATION BREAKDOWN**: agent 사망·timeout·zombie 잔존으로 인한 step 영구 정지
> - **C5 QUALITY-OVER-SPEED VIOLATIONS**: parallelization·throughput 우선이 *측정 가능 invariant* 약화
> - **C6 ENGLISH/TRANSLATION 원칙 침범**: exception path·narration construction에서 한국어 누설
> - **C7 PYTHON-HARDCODE OMISSIONS**: 결정론 함수가 외부 API·LLM 휴리스틱 의존

| 결함 ID | 심각도 | 분류 | 보강 위치 |
|---|---|---|---|
| **D-01 (translator agent crash)** | 🔴치명 | C2·C4 | §3.2 R8 augmented + §3.3 sub-routine D liveness probe + §6.2 `translator_liveness_probe` hook + §12.1 T2 translator-die row + §12.3 `T4-translator-die-after-2-retries` + §15.3 row 46 + ADR-40 |
| **D-02 (glossary edit ↔ queue drain race)** | 🔴치명 | C3 | §13.5.8 신설 (retranslation_queue.lock fcntl.flock) + §3.2 R19 augmented (lock 획득 의무) + §6.2 `retranslation_queue_lock_violation` hook + §15.3 row 47 (race injection test) + ADR-41 |
| **D-03 (TP-11~15 SoT 표 visibility)** | 🔴치명 | C1 | §9.6.1 TP-11~15는 5차 박제로 이미 존재 확인; D-03 spirit는 D-10과 결합되어 §9.6.1 TP-16 신설로 흡수 (intra-step glossary consistency invariant) + ADR-42 |
| **D-04 (LLM advisory threshold breach 영구 정지)** | 🔴치명 | C2 | §13.2 schema `llm_advisory_review_reset_ts` 필드 신설 + §7 `/reset-llm-advisory-threshold` slash command 신설 + §6.2 `llm_advisory_reset_command_handler` hook + §12.3 `T4-llm-advisory-threshold-breach` 메시지 + §23.4 신설 (halt-resume protocol) + §22.5.7 신설 + §15.3 row 48·49 + ADR-43 |
| **D-05 (parallel translator lane timeout zombie)** | 🔴치명 | C4 | §3.3 sub-routine D timeout T2 escape + §9.7.5 partial-failure recovery + §13.5.1 active_agent stale cleanup step-entry까지 단축 + §6.2 `parallel_lane_timeout_cleanup` hook + §15.3 row 50 + ADR-40 (joint with D-01) |
| **D-06 (exception path Korean leak)** | 🟠위험 | C6 | §3.2 R15 augmented (scope 확장: exception handler·audit_emit·narration construction) + §6.2 `exception_path_korean_scan` hook + §25.6-bis PPC-6 invariant 강화 + §15.3 row 51 + ADR-44 |
| **D-07 (token_count cross-platform 비결정성)** | 🔴치명 | C7 | §3.3 sub-routine D `token_count` 명시 = `len(Path.read_bytes())` + §6.5.6 PHM whitelist 갱신 + §6.2 `parallel_mode_token_count_method` hook + §15.3 row 52 (cross-platform consistency) + ADR-45 |
| **D-08 (parent ADR-01~08 transcription 부재)** | 🟠위험 | C1 | §18.3.1 신설 (Parent ADR transcription protocol) + §3.2 R23 신설 + §21.1 S0-prereq-B에 transcription 의무 박제 + §6.2 `parent_adr_format_drift` hook + §15.3 row 53·54 + ADR-46 |
| **D-09 (WAL partial-write idempotent replay 부재)** | 🟠위험 | C2 | §13.2 audit.jsonl `sot-write-intent` schema에 `state_hash_before/after` 필드 신설 + §13.5.3 WAL 갱신 + §23.3 augmented (idempotent auto-replay) + §6.2 `wal_idempotent_replay` hook + §15.3 row 55 + ADR-41 (joint with D-02) |
| **D-10 (intra-step glossary term inconsistency)** | 🟠위험 | C5 | §9.6.1 TP-16 신설 + §9.7 post-translation `intra_step_glossary_consistency_check()` 함수 신설 + §3.2 R22 신설 + §6.2 `glossary_term_intra_step_inconsistency` hook + §12.1 T3 single-translator retry trigger + §15.3 row 56 + §25.2 PPC-1 augmented row + ADR-42 (joint with D-03) |

| 신규 invariant (E30 통합) | 본 파일 발현 위치 |
|---|---|
| **Translator Liveness Probe** (90s heartbeat → T2 escape → max 2 auto-retry → T4) | §3.2 R8 + §3.3 sub-routine D + §12.1 T2 row + ADR-40 |
| **Queue.lock + WAL state_hash idempotent replay** | §13.5.8 + §13.5.3 augmented + §23.3 augmented + ADR-41 |
| **Intra-Step Glossary Term Consistency (TP-16)** | §9.6.1 TP-16 + §9.7 helper augmented + §25.2 PPC-1 augmented + ADR-42 |
| **LLM Advisory Reset Mechanism** (`reset_ts` field + slash command + halt-resume protocol) | §13.2 schema + §7 slash command + §23.4 + §22.5.7 + ADR-43 |
| **English-Only Scope Expansion** (exception·audit_emit·narration) | §3.2 R15 augmented + §6.2 hook + §25.6-bis 강화 + ADR-44 |
| **Byte-Based token_count Hardcode** (`len(Path.read_bytes())`) | §3.3 sub-routine D + §6.5.6 + ADR-45 |
| **Parent ADR Transcription Protocol** | §18.3.1 + §3.2 R23 + §21.1 S0-prereq-B + ADR-46 |
| **Active-Agent Step-Entry Cleanup** (24h → step-entry 단축) | §13.5.1 augmented + §3.3 sub-routine A 헤더 |

> **E30 핵심 의무**: 본 lock은 *결함 보강*에 한정 — E1~E29의 박제 정책 변경 0건. 신규 hook 8건·신규 ADR 7건·TP-16·R22·R23·schema 3 필드·§13.5.8·§23.4·§25.10.6·§18.3.1·§22.5.7·§15.3 row 46~56 (11 신규)는 *기박제 invariant의 failure path 차단*만 수행.

### §0.4-hex 사용자 5차 적대적 성찰 보강 (Cross-Round Adversarial Continuum + Anchor-Priority Hardening) ↔ 본 파일 섹션 매핑 (2026-05-03 8차 박제)

> **사용자 새 절대 기준 (E31 — 메타 원칙 o)**: 7차 박제 후 5차 적대적 성찰 22 공격(A 7+B 7+C 8) 결과 ★ 확정 훼손 2건 + 가능 훼손 7건 외과적 보강. 본 lock은 E1~E30의 *cross-round adversarial defense + anchor priority hardening 보강*이며 신규 의무 도입은 5차 결함 보강에 한정. 절대 기준 1(품질) + 사용자 4축 (a) 철학 보존 + (c) RLM 패턴 절대 유지 직접 강화 — round-N 결함이 round-N+1로 누적되는 silent regression 차단.

> **결함 분류 기준** (모든 hardening 항목 적용):
> - **D8 META-STRUCTURE INTEGRITY**: anchor 우선순위 / V-N 거버넌스 / round 메타 자체의 SoT 무결성
> - **D9 PHASE-DEPENDENT THRESHOLDS**: Phase 0/1/2+ 단계별 임계 분리 미박제로 인한 측정 무효
> - **D10 ROUND CUMULATIVE DRIFT**: Appendix 부록·반영 로그가 round 추가에 따라 무한 확장
> - **D11 ANCHOR INVOCATION GOVERNANCE**: anchor 8 재발동 절차·식별 기준 부재로 인한 자의 호출
> - **D12 OUTAGE LIFECYCLE**: Phase 0 outage 누적 추적·자동 폴백 트리거 부재

| 결함 ID | 심각도 | 분류 | 5차 공격 ID | 보강 위치 |
|---|---|---|---|---|
| **D-11 (anchor 우선순위 SoT 부재)** | 🔴치명 | D8 | C5-7 | §1.6-bis 신설 (anchor priority matrix 본문 박제) + §3.2 R25 신설 + §6.2 `anchor_priority_violation` hook + §13.2 schema (anchor_conflict_resolution_log) + §15.3 row 58 + ADR-47 |
| **D-12 (V-N 재매핑 부담)** | 🔴치명 | D8 | C5-3 | §3.2 R24 신설 (V-N change atomic re-mapping) + §3.3 sub-routine E 신설 (cross-round adversarial continuum executor) + §6.2 `vn_governance_violation` hook + §13.2 schema (vn_governance_state) + §15.3 row 57 + ADR-48 |
| **D-13 (Phase 0 outage SLA 부재)** | 🟠위험 | D12 | A5-1 | §3.2 R26 신설 (phase 0 outage SLA escalation) + §6.2 `phase0_outage_threshold_breach` hook + §12.1 T1-bis Phase 0 outage row + §13.2 schema (phase0_outage_state) + §15.3 row 59 + ADR-50 |
| **D-14 (Cross-Ref Matrix drift 검출 부재)** | 🟠위험 | D10 | A5-5 | §6.2 `cross_ref_matrix_completeness` hook + §22.4 자기 자신 row 갱신 (E31 sources) + §15.3 row 60 + ADR-53 |
| **D-15 (anchor 8 재발동 거버넌스 부재)** | 🔴치명 | D11 | A5-6 + C5-1 | §3.2 R27 신설 (anchor 8 5-step protocol) + §6.2 `anchor8_invocation_protocol_violation` hook + §13.2 schema (anchor8_invocation_log) + §15.3 row 61 + ADR-49 + ANCHOR8_INVOCATION_CRITERIA frozenset (5 criteria) |
| **D-16 (SC-6.3 trilemma 시점 모순)** | 🟠위험 | D9 | B5-1 | §13.2 schema (phase_dependent_sc_thresholds MappingProxyType) + PHASE_DEPENDENT_SC_THRESHOLDS immortal + §6.2 `sc63_phase_violation` hook + §15.3 row 62 + ADR-51 |
| **D-17 (부록 분량 임계 자기 점검 부재)** | 🟠위험 | D10 | B5-5 | §3.2 R28 신설 (appendix size monitoring) + §6.2 `appendix_size_threshold_breach` hook + §15.3 row 63 + ADR-54 + nightly cron 측정 |
| **D-18 (anchor 8 식별 기준 부재)** | 🔴치명 | D11 | C5-1 | ANCHOR8_INVOCATION_CRITERIA frozenset (5 criteria) immortal + §3.2 R29 신설 + §6.2 hook 통합 + §15.3 row 64 + ADR-49 (joint with D-15) |
| **D-19 (Appendix RLM rolling 정책 부재)** | 🔴치명 | D10 | C5-6 | §3.2 R30 신설 (Appendix RLM rolling) + §14 augmented (RLM dual-layer extension to documents) + §6.2 `appendix_rlm_rolling_violation` hook + §15.3 row 65 + ADR-52 + 3-tier layer 박제 |

| 신규 invariant (E31 통합) | 본 파일 발현 위치 |
|---|---|
| **Anchor Priority Matrix Immortal** (ANCHOR_PRIORITY_ORDER MappingProxyType) | §1.6-bis 본문 박제 + §3.2 R25 + §6.2 hook + §15.3 row 58 + ADR-47 |
| **V-N Decomposition Governance** (atomic re-mapping + verbatim 100% + auto-rollback) | §3.2 R24 + §3.3 sub-routine E + §6.2 hook + §15.3 row 57 + ADR-48 |
| **Phase 0 Outage SLA** (5분 단발 / 15분 누적/일 임계) | §3.2 R26 + §12.1 T1-bis + §13.2 schema + §15.3 row 59 + ADR-50 |
| **Cross-Ref Matrix Completeness Validator** (Appendix A.1·B.1 drift detection) | §6.2 hook + §22.4 강화 + §15.3 row 60 + ADR-53 |
| **anchor 8 5-Step Invocation Protocol** + **5-Criteria frozenset** | §3.2 R27·R29 + §6.2 hook + §13.2 schema + §15.3 row 61·64 + ADR-49 |
| **Phase-Dependent SC-6.3 Thresholds** (PHASE_DEPENDENT_SC_THRESHOLDS MappingProxyType) | §13.2 schema + §6.2 hook + §15.3 row 62 + ADR-51 |
| **Appendix Size Threshold Self-Check** (50/60/75% nightly cron) | §3.2 R28 + §6.2 hook + §15.3 row 63 + ADR-54 |
| **Appendix RLM Rolling 3-Tier** (활성/압축/archive) | §3.2 R30 + §14 augmented + §6.2 hook + §15.3 row 65 + ADR-52 |
| **Cross-Round Adversarial Continuum Sub-Routine E** | §3.3 sub-routine E (executor) + S29.23 |

> **E31 핵심 의무**: 본 lock은 *5차 적대적 성찰 결함 보강*에 한정 — E1~E30의 박제 정책 변경 0건. 신규 hook 8건·신규 ADR 9건·R24~R30 7건·sub-routine E·schema 6 필드·§1.6-bis 본문 박제·§14 augmented·§15.3 row 57~65 (9 신규)는 *5차 성찰 결함의 cross-round propagation 차단*만 수행.

> **anchor 7 vs anchor 8 정합 (E31)**: 본 §0.4-hex와 §1.6-bis는 *본문 박제* — anchor 7(부록 한정 역추적) 정합 위반. **anchor 8 재발동 의무** — 5차 적대적 성찰의 ★ 확정 훼손 2건(C5-3·C5-7)이 *★ "받기" 차단 / ★ verbatim 신성성 invisible / anchor ④ 직접 위반*에 해당하므로 **5-criteria 체크리스트 (i)·(ii)·(v) 충족** — anchor ① 품질 절대우선 직접 호출로 anchor 7 한정 풀고 본문 박제 정당화. audit `anchor8-invocation-round-8th-seal-in` 박제 의무.

> **Recursion termination invariant (9th Senior-Reflection 정정 — C-2.5 / 신규 E-lock 추가 0건 — 기존 ADR-49 augmentation)**: `state.yaml.anchor8_invocation_log` 의 entry는 `ANCHOR8_INVOCATION_CRITERIA` 평가 *입력에서 영구 제외* — anchor 8 audit emit 자체가 (i)~(v) criteria 중 어느 항목도 충족시키지 않음을 invariant로 박제. self-recursion termination 보장 mechanism: §6.2 `anchor8_invocation_protocol_violation` hook (P7.25 / S17.31)이 evaluation input 안에 `event ∈ {"anchor8-invocation-*"}` 검출 시 → exit 2 + audit `anchor8-self-recursion-violation`. ADR-49 *Consequences* 행에 본 invariant cross-ref 의무. **근거**: anchor 8 발동 ↔ audit emit ↔ criteria 재평가 cycle 차단 — anchor priority resolver 작동 가능성 보장.

---

## §1. Architecture Overview

### §1.1 Layer model (single mental model)

```
┌─────────────────────────  PARENT (this repo, frozen genome)  ──────────────────────────┐
│  PARENT_HOME = realpath(/Users/alani/Desktop/ai_main/AgenticWorkflow-main/)            │
│  ─ .claude/agents/         {reviewer.md, fact-checker.md, translator.md}               │
│  ─ .claude/hooks/scripts/  {output_secret_filter.py, block_destructive_commands.py,    │
│                             security_sensitive_file_guard.py, update_work_log.py,      │
│                             generate_context_summary.py, save_context.py,              │
│                             restore_context.py, _context_lib.py, ...}                  │
│  ─ .claude/skills/         {workflow-generator/, doctoral-writing/}                    │
│  ─ translations/glossary.yaml                                                          │
└──────────────────────────────┬─────────────────────────────────────────────────────────┘
                               │  cp (frozen copy, version-pinned, NOT symlink — D0-3)
                               ▼
┌──────────────────────  CHILD  BUILD_HOME = ~/QAConsulting/  ───────────────────────────┐
│                                                                                        │
│   ┌──────────────────────────  ORCHESTRATOR  ────────────────────────────────────┐    │
│   │  Claude Code main session in $BUILD_HOME cwd (D1-3)                          │    │
│   │  · Sole SOT writer  ·  18-step driver via TaskCreate/TaskUpdate              │    │
│   │  · CCP+PPC enforcer (intent → impact → design → philosophy preservation)     │    │
│   │  · Swarm/Fork lifecycle owner (create → join → absorb → delete)              │    │
│   │  · Lane Registry owner (agent_id 발급/회수 — E10)                            │    │
│   │  · CAS write owner (versioned state.yaml — E10)                              │    │
│   │  · WAL emitter (audit.jsonl intent+commit — E10)                             │    │
│   └────┬───────────────────────────────────────────────────────────────────┬─────┘    │
│        │ delegate (read-only + own-lane-write only)                        │          │
│        ▼                                                                   ▼          │
│   LEAF SUB-AGENTS (4 child + 3 parent — G-4 ≤5 leaf check satisfied)   STEP-SCOPED   │
│   ┌──────────────────────────┬────────────────────────────────────┐    SWARMS (3)   │
│   │ Child (new)              │ Parent (frozen copy)               │   ┌────────────┐│
│   │ · q-comprehension        │ · reviewer       (always)          │   │ S9  attack ││
│   │ · citation-gate          │ · fact-checker   (Phase 1+)        │   │ S14 review ││
│   │ · multi-verifier         │ · translator     (per Translation:)│   │ S18 replay ││
│   │ · recipient-formatter    │                                    │   └────────────┘│
│   └──────────────────────────┴────────────────────────────────────┘                  │
│                                                                                        │
│   HOOKS (3 unique scripts — G-5 ≤3)         SLASH COMMANDS (3 — G-6 ≤3)              │
│   · block_destructive_commands.py            · /build-prd                              │
│   · security_sensitive_file_guard.py         · /proceed-planning                       │
│   · q1_dispatcher.py (single dispatcher,     · /inspector-demo (Phase 1+)             │
│       --event= branches inside one file)                                              │
│                                                                                        │
│   FORKS (local temp dirs, F1~F4 use-cases)   SKILLS                                   │
│   ${BUILD_HOME}/.claude/forks/<fork-id>/      · workflow-generator (parent ref only)   │
│   · F1: K-11 env-shift simulation             · doctoral-writing  (parent, Phase 2+)   │
│   · F2: Step 11 build dry-run                 · agent-factory     (E2: PHASE 0 BUILD)  │
│   · F3: Adversarial per-attacker isolation    · fork-manager      (E2: PHASE 0 BUILD)  │
│   · F4: Inspector replay (Phase 1+)           · subagent-creator  (deferred Phase 1+)  │
│                                                                                        │
│   RLM DUAL-LAYER (E9)                         CONCURRENCY (E10)                       │
│   · L1  context-snapshots/                    · active_agents[] in state.yaml         │
│   · L2  longitudinal/                         · lane_registry per agent_id            │
│                                               · WAL (audit.jsonl intent+commit)       │
│                                               · versioned state.yaml + CAS            │
│                                               · lane isolation hook (path validate)   │
│                                                                                        │
│   PHILOSOPHY PRESERVATION (E11)               QUALITY EXECUTION MODE (E12)            │
│   · PPC-1 ★ verbatim sanctity                 · Default: watchdog ON (120/300/360/600)│
│   · PPC-2 SOT single-writer                   · Quality-Extended: watchdog OFF        │
│   · PPC-3 anchor ①~⑧                           (user explicit assertion only)         │
│   · PPC-4 G-4/5/6/7 ceilings                                                          │
│   · PPC-5 RLM dual-layer                                                              │
│                                                                                        │
│   MCP: 0 (G-7)                                                                        │
└────────────────────────────────────────────────────────────────────────────────────────┘
```

### §1.2 Component count vs workflow.md ceilings

| Ceiling | Count | Source |
|---|---|---|
| G-4 leaf sub-agents ≤ 5 | 4 child new (q-comprehension / citation-gate / multi-verifier / recipient-formatter) | workflow.md L1292 |
| G-5 unique hook scripts ≤ 3 | 3 (block_destructive_commands / security_sensitive_file_guard / q1_dispatcher) | workflow.md L1437 |
| G-6 slash commands ≤ 3 | 3 (build-prd / proceed-planning / inspector-demo) | workflow.md L1462 |
| G-7 MCP servers = 0 | 0 | workflow.md L1466 |
| Skills (no ceiling — separate category per workflow.md L1556) | 4 (2 inherited + 2 child-built E2 + 1 deferred) | not under G ceilings |

> **★ 제1 목적 연결**: 한도 유지가 ★ 신성성 약화 방지의 1차 방벽 — 각 ceiling은 V-3 (질문 이해 → q-comprehension), V-5/V-6/V-7 (인용·캡처·deep-link → citation-gate), V-9 (즉답 release → multi-verifier), V-2 (수신자 → recipient-formatter)에 1:1 매핑.
>
> **Local-Execution Invariant**: 모든 component는 `${BUILD_HOME}` 내부에 존재. 부모 차용 component는 frozen copy.
>
> **SOT/RLM Preservation**: Orchestrator만 SOT 쓰기 + lane isolation hook으로 강제. RLM은 자식 시스템에 dual-layer 발현 (E9).

### §1.3 Anchor Priority Matrix (E31-A 신설 — 사용자 메타 원칙 o / 8차 박제 / C5-7 ★ 확정 훼손 본문 박제)

> **시니어 아키텍트 30년차 관점 (E31-A)**: 본 파일은 anchor 1~8을 frontmatter에 *flat list*로 박제하나 *상호 우선순위*는 분산된 본문 단편으로만 표현 (anchor 8 박제 시 "anchor ① ≻ anchor 7" 부분 명시). **anchor 6 vs anchor 8 충돌, anchor 8 vs anchor 7 충돌, anchor ② vs anchor 8 충돌의 *직접 결정 SoT 부재*** — 6mo 후 유지보수자가 자의 판단. 본 §1.3이 *anchor 우선순위의 immortal SoT*. ★ 확정 훼손 (5차 C5-7) 해소를 위해 anchor 8 재발동으로 본문 박제 정당화.

#### §1.3.1 Anchor Priority Order (Immortal MappingProxyType)

```python
# ${BUILD_HOME}/.claude/orchestrator-runbook.md — Python region (E31-A invariant)
# E29 (R21) Python Hardcode Mandate: MappingProxyType immortal — mutable container 박제 시 PR 거부
from types import MappingProxyType

ANCHOR_PRIORITY_ORDER: MappingProxyType = MappingProxyType({
    1: ("quality_first",                      0),  # anchor ① — 절대 최상위
    8: ("adversarial_defense_priority",       1),  # anchor 8 — anchor ① 다음 (★ 확정 훼손 한정 본문 박제 정당화)
    2: ("local_execution_zero_egress",        2),  # anchor ② ≡ ③ ≡ ④ ≡ ⑤ ≡ 6 동등
    3: ("no_conclusion_assertion_external",   2),
    4: ("user_code_illiterate",               2),
    5: ("subscription_cli_only",              2),
    6: ("v10_individual_only",                2),
    7: ("traceability_without_impl_detail",   3),  # anchor 7 — 부록 한정 역추적 (anchor 8 발동 시 한정 풀림)
})

# 8차 박제: anchor 8 재발동 식별 5-criteria (immortal frozenset)
ANCHOR8_INVOCATION_CRITERIA: frozenset = frozenset({
    "star_receiving_blocked",                       # ★ "받기" 차단
    "verbatim_sanctity_invisible",                  # ★ verbatim 신성성 invisible
    "sufficient_understanding_measurement_invalid", # ★ "충분히 이해" 측정 무효
    "star_4_keyword_threshold_arbitrary_change",    # ★ 4 키워드 임계 자의 변경
    "anchor4_direct_violation",                     # anchor ④ 직접 위반
})  # 5건 중 1+ 충족 시 anchor 8 발동 후보
```

#### §1.3.2 Conflict resolution protocol (anchor 6 vs anchor 8 etc.)

```python
def resolve_anchor_conflict(violated_anchors: frozenset, change_id: str) -> str:
    """
    E31-A: deterministic conflict resolver.
    Called by §3.2 R25 + §6.2 anchor_priority_violation hook.

    Returns: "anchor_<N>_wins" or "anchor_1_direct_invocation_required"
    """
    if len(violated_anchors) <= 1:
        return f"anchor_{next(iter(violated_anchors))}_only" if violated_anchors else "no_conflict"

    # Look up priority ranks (lower rank = higher priority)
    ranks = sorted([(rank, aid) for aid, (_, rank) in ANCHOR_PRIORITY_ORDER.items() if aid in violated_anchors])

    # Special case: anchor 6 vs anchor 8 (or any cross-rank-1-vs-rank-2 with anchor 8 involved)
    # If both involve V-N sanctity (anchor ④ child) AND anchor 8 (★ defense priority),
    # require anchor ① direct invocation (highest authority breaks the tie)
    if 8 in violated_anchors and 6 in violated_anchors:
        emit_audit("anchor-conflict-resolution-required",
                   anchors=sorted(violated_anchors),
                   resolution="anchor_1_direct_invocation",
                   change_id=change_id)
        return "anchor_1_direct_invocation_required"

    # Standard case: lowest rank wins (anchor ① if violated, then anchor 8, then equiv group, then anchor 7)
    winning_rank, winning_anchor = ranks[0]
    losing_anchors = [aid for _, aid in ranks[1:]]
    emit_audit("anchor-conflict-resolution",
               anchors=sorted(violated_anchors),
               winner=f"anchor_{winning_anchor}",
               losers=[f"anchor_{a}" for a in losing_anchors],
               change_id=change_id)
    return f"anchor_{winning_anchor}_wins"
```

#### §1.3.3 anchor 8 invocation 5-step protocol (E31-E·E31-H)

| Step | Action | Audit event |
|---|---|---|
| 1. Identify | 5-criteria (`ANCHOR8_INVOCATION_CRITERIA`) 체크 — 1+ 충족 시 후보 | `anchor8-criteria-check` (criteria_matched: list) |
| 2. Anchor ① call | 신규 ★ 확정 훼손이 *자원·시간·분량 무시* 정합 — anchor ① 직접 호출 | `anchor1-direct-invocation` (criteria, change_id) |
| 3. Justification audit | 본문 박제 정당화 — anchor 7 한정 풀기 사유 + ★ 확정 훼손 식별 sources | `anchor8-invocation` (justification, sources, change_id) |
| 4. Scope declaration | anchor 7 정합 영역 명시 (cross-ref·부록·meta·태그는 anchor 7 정합 유지) | `anchor8-scope-declaration` (anchor7_compliant_areas: list) |
| 5. Cumulative log | `state.yaml.anchor8_invocation_log` 누적 (모든 발동 이력) | `anchor8-invocation-logged` (log_entry) |

위 5단계 audit trail이 모두 박제되지 않으면 `anchor8_invocation_protocol_violation` hook (§6.2 / P7.25) → exit 2.

#### §1.3.4 Mutability invariant + S33 enforcement

| 검증 항목 | 메커니즘 |
|---|---|
| `ANCHOR_PRIORITY_ORDER`가 `MappingProxyType` literal | `validate_anchor_priority.py` (S33) AST scan + module-scope literal check |
| `ANCHOR8_INVOCATION_CRITERIA`가 `frozenset` literal | 동일 |
| anchor 6 vs anchor 8 충돌 시 anchor ① 직접 호출 audit 박제 | runtime test §15.3 row 58 (충돌 시뮬레이션 → audit `anchor-conflict-resolution-required` 박제 검증) |
| anchor 8 5단계 protocol audit trail 누락 0건 | runtime test §15.3 row 61 (5단계 audit event 모두 검출 의무) |

> **★ 제1 목적 연결**: anchor 1~8 우선순위 *명시 SoT*가 V-1~V-10 보호 메커니즘이 anchor 충돌 시점에 *조용히 약화*되는 시나리오 0건. C5-7 ★ 확정 훼손 직접 해소.
>
> **Local-Execution Invariant**: ANCHOR_PRIORITY_ORDER + ANCHOR8_INVOCATION_CRITERIA 모두 module-scope literal — 외부 호출 0건.
>
> **SOT/RLM Preservation**: anchor 8 invocation log은 `state.yaml.anchor8_invocation_log` (sub-routine B sot-write 경유 — PPC-2 보존). anchor 우선순위 매트릭스 자체 변경 시 ADR-47 supersede 의무.

---

## §2. Teammate Composition

### §2.1 Roster — Phase 0 active

| Role | Name | Origin | Activation Step | Tool whitelist | maxTurns | Memory |
|---|---|---|---|---|---|---|
| Conductor | `@orchestrator` | Claude Code main session | Always | All tools (sole SOT writer) | n/a | session |
| Leaf 1/4 | `@q-comprehension` | child new | Step 12, 13.1·13.2 | `Read, Grep, Glob` | 3 | project |
| Leaf 2/4 | `@citation-gate` | child new | Step 13.3, 14 [L1] | `Read, Bash, Write` | 5 | project |
| Leaf 3/4 | `@multi-verifier` | child new | Step 14 dispatcher | `Read, Grep, Bash, Task` | 6 | project |
| Leaf 4/4 | `@recipient-formatter` | child new | Step 13.6 | `Read, Edit` | 3 | project |
| Adversarial | `@reviewer` | parent (frozen) | Step 9, 11 review, 14 [L2] | (parent definition) | (parent) | (parent) |
| Tooling | `@translator` | parent (frozen) | every `Translation:` line + 14 [L1.1] | (parent definition) | (parent) | (parent) |
| Adversarial+ | `@fact-checker` | parent (frozen) | **Phase 1+ only** | (parent definition) | (parent) | (parent) |

### §2.2 Step-scoped swarms (TeamCreate / TeamDelete bracket)

| Swarm ID | Step | Members (each in own fork lane) | Coordination | Disband on |
|---|---|---|---|---|
| `adversarial-swarm` | 9 | A `ops-failure-attacker`, B `simplicity-purist`, C `maintainer-6mo`, D `coverage-auditor` | Each writes to `outputs/swarm-9/<member>.md`; orchestrator joins after all-exit (or T2 partial threshold = 3/4) | Step 9 exit |
| `l2-review-swarm` | 14 | `@reviewer` (Phase 0) + `@fact-checker` (Phase 1+) | Parallel pACS computation; orchestrator computes divergence > 0.2 → calibration failure escalation | Step 14 exit |
| `inspector-swarm` | 18 | `@orchestrator-replay`, `@reviewer` historical-mode, `@translator` Korean transcript | Inside fork F4 against frozen corpus snapshot at original answer ts | Step 18 exit |

### §2.3 Phase 0 self-built skills (E2 변경 — agent-factory + fork-manager 빌드, subagent-creator만 defer)

| Artifact | Phase 0 빌드 | 이유 |
|---|---|---|
| `agent-factory` skill | ✅ **빌드** | 4 leaf agent 정의 *수동 작성*은 스타일 drift 위험 → 사용자 4축 (b)·(d) 위반 가능. Skill이 결정성 layer 제공 |
| `fork-manager` skill | ✅ **빌드** | 4 fork 라이프사이클 (F1~F4)이 명백한 반복 패턴. 격리 invariant (parent_sot_hash + post-delete recheck + lane registry — §11.4)를 캡슐화 |
| `subagent-creator` skill | ❌ Defer | agent-factory에 subsume — Phase 1+ 5-recipient 확장 시 재검토 |

### §2.4 What is NOT built in Phase 0

| Artifact | 이유 |
|---|---|
| Multi-step persistent teams | workflow.md L1553 — step-scoped 패턴만 채택 |
| Phase 1+ 5-recipient extension | workflow.md L1361 — Phase 0 = boss/related-dept only |
| External MCP servers | G-7 = 0 |

### §2.4-bis Sub-agent vs Agent-Teams (Swarm) Decision Tree (E22 신설 — 사용자 메타 원칙 k 박제)

> **시니어 아키텍트 30년차 관점**: 선택 기준은 *품질*이지 *속도·토큰*이 아니다. G-4 ≤5 sub-agent / G-5 ≤3 hook ceiling은 hard constraint. 결정 트리는 ceiling 내에서 *어느 형태*가 품질에 기여하는가만 판단.

#### §2.4-bis.1 결정 트리 (top-down, 첫 매치 우선)

```
질문: 이 작업이 sub-agent (단일) 또는 agent-team (swarm) 어느 형태로 박제되어야 하는가?

Q1. 작업이 *적대적 다중 시각*(상이한 attack focus 또는 상이한 reviewer perspective)을 요구하는가?
    YES → agent-team (swarm) — 품질 사유: 단일 시각 누락 위험
         예: Step 9 adversarial-swarm (4 attackers — ops/simplicity/maintainer/coverage)
              Step 14 [L2] @reviewer + @fact-checker (Phase 1+)
    NO  → Q2

Q2. 작업이 *결정성 단일 출력*(JSON/문서/검증 결과)을 요구하는가?
    YES → sub-agent — 품질 사유: 결과 통합 비용·divergence 위험 회피
         예: q-comprehension (V-3 question parsing)
              citation-gate (V-5/6/7 deterministic gate)
              recipient-formatter (V-2 recipient framing)
              translator (verbatim block-preserving translation)
    NO  → Q3

Q3. 작업이 *parallel-evaluatable independent perspectives* (3+) 보유 + 각 perspective fork lane 격리 가능?
    YES → agent-team (swarm) — 품질 사유: 병렬 다관점이 단일 agent의 self-review보다 깊이 우월
         예: Step 18 inspector-swarm (orchestrator-replay + reviewer-historical + translator-Korean)
    NO  → Q4

Q4. 작업이 *iterative refinement loop* (red→green→refactor 또는 hypothesis→test→revise)인가?
    YES → sub-agent + 동일 agent의 multi-turn invocation — 품질 사유: 컨텍스트 연속성이 swarm overhead보다 우월
    NO  → Q5

Q5. 작업이 *단순 dispatch / fan-out* (Read·Grep·간단한 tool chain)인가?
    YES → sub-agent — 품질 사유: swarm 오버엔지니어링 회피 (CAP-2 단순성)
    NO  → 사용자에게 협의 (anchor ④ — 시스템이 결정 못 함)
```

#### §2.4-bis.2 절대 금지 사유 (PR 거부)

| 금지 사유 | 이유 |
|---|---|
| "swarm을 써야 *빠르다*" | E22 — 속도는 사용자 4축 (d) 부정 (속도·토큰 무시) |
| "sub-agent를 써야 *토큰이 절약된다*" | E22 — 토큰 무시 |
| "agent-team이 *유행이다*" / "관행이다" | E22 — 품질 외 사유 박제 0건 |
| Decision tree 미통과 + ADR 미작성 | E22 — Q1~Q5 결정 사유 명시 의무 |

#### §2.4-bis.3 G-4·G-5 ceiling 정합

| Phase 0 현재 | 결정 트리 정합 |
|---|---|
| 4 leaf sub-agents + 3 parent-borrowed (G-4 ≤5; parent borrowed는 별도 ceiling 외) | Q2/Q4/Q5 매치 → sub-agent |
| `adversarial-swarm` (Step 9, 4 members) | Q1 매치 → swarm |
| `l2-review-swarm` (Step 14, Phase 0 solo, Phase 1+ duo) | Q1 매치 → swarm |
| `inspector-swarm` (Step 18, Phase 1+) | Q3 매치 → swarm |

**ceiling 위반 시**: 새 sub-agent 또는 swarm 추가는 G-4·G-5 정합 + Q1~Q5 사유 명시 의무. 두 가지 모두 충족 안 되면 ADR 거부.

> **★ 제1 목적 연결**: V-1~V-10 보호의 *깊이·정확성*이 형태 선택의 유일한 기준 — 속도·토큰 절약은 V-1~V-10을 *흔드는* 사유로 박제 불가.
>
> **Local-Execution Invariant**: 결정 트리는 본 파일 정적 lookup. 외부 호출 0건.
>
> **SOT/RLM Preservation**: 결정 트리는 §2.1 roster·§2.2 swarm 표에 *정합 검증 layer* — SOT 단일 쓰기·RLM 보존에 영향 0건.

> **★ 제1 목적 연결**: V-3 ↔ q-comprehension / V-5·V-6·V-7 ↔ citation-gate / 모든 V-N 보호 ↔ multi-verifier / V-2 ↔ recipient-formatter. agent-factory는 이 1:1 대응이 *결정적*으로 생성됨을 보장.
>
> **Local-Execution Invariant**: 부모 차용 3 agent는 frozen copy. agent-factory + fork-manager는 자식 로컬 빌드.
>
> **SOT/RLM Preservation**: 모든 sub-agent는 read-only + own-lane-write only. agent-factory가 생성한 agent도 동일 격리.

---

## §3. Orchestrator Specification

### §3.1 Identity

| Attribute | Value |
|---|---|
| Implementation | Claude Code main session (no separate `*.md` agent file) |
| Location | `${BUILD_HOME}` cwd (D1-3) |
| Privilege | Sole SOT writer (5 SOT files in §13) + Lane Registry owner + CAS owner + WAL emitter |
| Forbidden | (a) Running leaf-agent prompt itself (role-blur), (b) Spawning forks without lifecycle commit, (c) Writing SOT inside fork, (d) Bypassing PPC-1~5 (E11) |

### §3.2 Responsibilities (functional contract — R1~R30)

```
Orchestrator must:
  R1.  Drive 18-step workflow via TaskCreate(<step-id>) / TaskUpdate(in_progress|completed|failed|abstained).
       Task descriptions in English only (E13 — R15).
  R2.  At each Step entry: Pre-processing block (read inputs, verify gates).
  R3.  Delegate Leaf-agent calls with strict input/output JSON contract (§4) and agent_id UUIDv4 issuance (E10).
  R4.  Spawn Step-scoped Swarm (§10) only when Step Spec mandates (Step 9, 14 [L2], 18).
  R5.  Spawn Fork (§11) only at F1–F4 use-cases (§11.2).
  R6.  Apply CCP-1/2/3 + PPC-1/2/3/4/5/6/7 (E11+E13+E14) to every code change op
       (intent → impact → design → philosophy preservation → English-only narration → translation pair).
       ENHANCED (E15·E17): CCP-1 의도 단계에서 audit.jsonl `change-intent` record 박제 의무 (§13.2 schema, §13.5.3 WAL intent body 확장 적용).
       PPC-1~7 동시 발화 시 §25.10 partial-order에 따라 root attribution 결정성 산출 (E17).
  R7.  Absorb Sub-agent / Swarm / Fork outputs from `outputs/**` and update SOT atomically via CAS (§13.5).
  R8.  ENHANCED (E14): Emit Translation: line for EVERY output artifact of EVERY Step (not only those marked
       in workflow.md). Pre-condition: English original artifact frozen (chmod 0444 + frozen_sha256 captured)
       BEFORE translator invocation. Post-condition: <artifact>.ko.md exists + L1.1 PASS + state.yaml.translation_pairs
       updated. Failure → §12 T4 immediate (no T1·T2·T3 escalation, parallel to E11 PPC-FAIL precedence).
       Applies also to swarm absorb outputs (§10.1) and fork absorb outputs (§11.4 invariant #4).
       ENHANCED (E30-A — D-01·D-05): translator agent invocation 후 90s 내 completion event 미감지 시 *T2 escape*
       (단일 즉시 재시도 max 2 — fresh translator agent + fresh lane). 양쪽 retry 모두 90s timeout 시 §12 T4 immediate.
       Liveness probe는 §3.3 sub-routine D 내부 helper `translator_liveness_check(translator_agent_id)` —
       audit `enforce-ko-pair-helper-enter` 발화 후 90s 내 `enforce-ko-pair-helper-exit` 또는 `enforce-ko-pair-failure`
       event 미감지 시 timeout 판정. 90s 시점 hook `translator_liveness_probe` (§6.2) 자동 emit + §12.1 T2 trigger.
       T4 escalation 시 fixed-string `T4-translator-die-after-2-retries` (§12.3 신규). zombie translator agent (active_agents
       에 status=active 잔존)는 §13.5.1 step-entry cleanup으로 자동 release (24h 대기 0건).
       SoT for E30-A invariants: ADR-40; runtime executor: §3.3 sub-routine D + §6.2 hook.
  R9.  On any Verification gate FAIL: invoke Fallback ladder T1→T4 (§12).
  R10. On Phase transitions: enforce Phase 1 Exit Gate (Step 5→6), Phase 2 Workflow-Entry G8-1·2·3 (Step 10→11).
  R11. Emit WAL intent+commit pair around every SOT write (E10 — §13.5.3). Intent record body in English (E13).
  R12. Maintain `state.yaml.active_agents[]` and `state.yaml.lane_registry{}` (E10 — §13.5.1·2).
  R13. Honor Quality-Extended mode flag in `assertions.jsonl` (E12 — §19.6) — disable watchdogs only when user-asserted.
       User Korean assertion preserved verbatim under user_input_ko field; English paraphrase stored alongside (E13).
  R14. Record all Step entries/exits with `state.yaml.version` increment (E10 CAS sequence).
  R15. NEW (E13): Emit ALL internal narration (planning, tool reasoning, audit.jsonl rationale, WAL intent body,
       assertions.jsonl evidence body, Task names, TaskCreate/TaskUpdate description, build progress narration,
       state.yaml string fields except user-input echo) in English. Korean output ONLY via §12.3 fixed-string
       table or §9 @translator-produced *.ko.md. NO free-form Korean LLM generation outside these two channels.
       User Korean input preserved under outputs/user_input/<id>.ko.txt (whitelist channel #3) with English
       paraphrase carried forward into all downstream narration.
       ENHANCED (E30-E — D-06): scope를 *exception handler · audit_emit() argument construction · narration string
       concatenation · debug message construction · TranslationPairMissingError raise body · CASConflictError raise body
       · ChangeIntentMissingError raise body · 모든 raise/except 블록 내부 string operation*까지 확장. orchestrator 코드
       경로의 string concatenation에 한국어 artifact 이름·glossary term·user_input echo가 *fetch* 외 *concatenate*되는
       path 0건. Korean 문자열은 (a) state.yaml `user_input_ko` field에서 fetch만 OR (b) `outputs/fallback-messages.yaml`
       fixed-string table reference만 OR (c) `*.ko.md` companion file 작성만 — 그 외 모든 path 차단.
       PostToolUse hook `exception_path_korean_scan` (§6.2 — E30-E) — Bash·Python execution trace에서 raise/except 블록
       내부 한글 codepoint(U+AC00–U+D7A3) 누설 검출 시 exit 2. SoT for E30-E invariants: ADR-44; PPC-6 sub-gate 강화.
  R16. NEW (E14): At every Step exit, invoke `per_step_translation_pair_check()` (§9.4) before TaskUpdate(completed).
       Verifies state.yaml.translation_pairs[step_id] covers all artifacts under outputs/<step-id>/* with
       l11_pass=true and frozen_sha256 unchanged. Mismatch → block step transition (CAS write deferred) +
       T4 abstain.
  R17. NEW (E16): On any PR-equivalent code change in this file or in build artifacts, perform deterministic
       Cross-Section Dependency Matrix (§22.4) lookup. Enumerate all sync-update-required sections / ADRs /
       test rows from the column matching the change-source section. Missing sync-update target →
       `change_intent_missing` hook (§6.2) augmented branch returns exit 2 ("ripple-map sync incomplete")
       → block commit (PPC-1 augmented gate). Lookup result archived into audit.jsonl as
       `cross-section-ripple-lookup` event with `source_section`, `sync_targets[]`, `verified[]`, `missing[]`.
       Quality-Extended Mode does not relax this gate (E16 is structural correctness, not timeout).
  R18. NEW (E24 — translator-swarm decision + subtask visibility): Before invoking §9.7 helper for a Step,
       compute `artifact_count = |outputs/<step-id>/*|` and `cumulative_size_tokens = sum(token_count(a) for a in artifacts)`.
       **token_count IS HARDCODED (E30-F — D-07): `token_count(p: Path) -> int = len(p.read_bytes())` — UTF-8 byte
       count via Path.read_bytes(). 외부 token API (Anthropic SDK count_tokens·tiktoken·sentencepiece 등) 호출 금지.
       Threshold 30000 bytes (~6000 English tokens 기준)는 macOS Apple Silicon 단일 머신 cross-platform 결정성 보장.**
       If artifact_count >= 4 OR cumulative_size_tokens >= 30000 → invoke §9.7 helper in `parallel=True` mode
       (translator-swarm — N lanes, N = min(artifact_count, 8) per G-4 ceiling). Else sequential. For EVERY artifact,
       BEFORE translator invocation: TaskCreate(translation_subtask, parent=<step-id>, artifact=<relpath>) and record under
       `state.yaml.translation_subtasks[<step-id>][<relpath>] = {status: pending, translator_agent_id: null,
       glossary_version_at_translation: <current>, l11_pass: null, semantic_score: null, ts: null}`.
       On translator success: TaskUpdate(<subtask-id>, status=completed) + populate l11_pass, semantic_score, ts.
       Failure → TaskUpdate(<subtask-id>, status=failed) + §12 T4 immediate. Decision rationale written to audit.jsonl
       as `translator-swarm-decision` event (artifact_count, cumulative_size_tokens, mode_chosen, N_lanes).
       Quality-Extended Mode does not relax this gate (E24 is throughput correctness for cascading T4 prevention).
       ENHANCED (E30-A — D-05): parallel mode lane timeout (join_timeout=300s 만료) 시 `partial_failure_recovery()` —
       타임아웃 lane은 §12.1 T2 member skip (해당 artifact는 sequential mode로 즉시 재시도 단일 translator + fresh agent_id);
       남은 lane 결과는 정상 absorb. 재시도 마저 실패 시 §12 T4 immediate (해당 artifact만; 나머지 artifact는 absorb).
       audit `parallel-lane-timeout-recovery` event (timed_out_lanes, retried_artifacts, final_status). zombie active_agent
       은 §13.5.1 step-entry cleanup으로 자동 release. SoT for E30-A: ADR-40; runtime executor: §3.3 sub-routine D + §9.7.5.
       SoT for E24 invariants: §9.6 TP-11; runtime executor: §3.3 sub-routine D + §9.7.
  R19. NEW (E25 — glossary versioning + stale invalidation): On every Edit/Write to `${BUILD_HOME}/translations/glossary.yaml`,
       PostToolUse hook `glossary_change_invalidate` (§6.2) fires: (1) verify `glossary_version` field bumped
       (monotonic counter, +1 mandatory) — missing bump → exit 2; (2) for every existing pair in
       `state.yaml.translation_pairs[*][*]` with `glossary_version_at_translation < new_version`, set
       `stale=true` and emit audit `translation-pair-stale` event; (3) enqueue stale pairs into
       `state.yaml.retranslation_queue[]` for orchestrator drain. Drain protocol: orchestrator processes the queue
       at next Step entry (before R2 Pre-processing) — applies §9.7 helper per artifact, decrements queue.
       Glossary edit during a Step in_progress: defer queue drain to that Step's exit (no race with Sub-routine D).
       ENHANCED (E30-B — D-02): `state.yaml.retranslation_queue` enqueue·drain 양쪽 작업 모두 *MANDATORY* `fcntl.flock(LOCK_EX)`
       acquisition on `${BUILD_HOME}/.claude/state.yaml.retranslation_queue.lock` — timeout 5s. lock 미획득 시
       `retranslation_queue_lock_violation` hook (§6.2 — E30-B) → exit 2. lock 메커니즘은 §13.5.8 신설(retranslation_queue.lock SoT).
       glossary_change_invalidate hook이 enqueue 작업을 수행할 때, sub-routine D drain 작업이 동시에 진행 중이면
       fcntl.flock(LOCK_EX|LOCK_NB) BlockingIOError → 5s polling retry; 5s 초과 시 audit `queue-lock-contention` + retry
       (max 3회). 3회 실패 시 §12 T4 abstain. SoT for E30-B invariants: ADR-41; runtime executor: §13.5.8.
       SoT for E25 invariants: §9.6 TP-12; runtime executor: §3.3 sub-routine D + §9.7.
  R20. NEW (E26 — semantic preservation verifier): After translator success + L1.1 PASS, BEFORE recording
       translation_pair, invoke `semantic_preservation_verify(<artifact>, <ko_path>)` (§9.6 TP-13). Combined gate:
       (안2) `@semantic-judge` sub-agent score on 0~5 scale; PASS threshold = 4 (judge prompt verbatim §9.8);
       (안3) glossary term recall = |English keys in glossary that appear in artifact AND whose mapped Korean term
       appears in ko_path| / |English keys in glossary that appear in artifact|; PASS threshold = 0.95.
       `combined_pass = (judge_score >= 4) AND (term_recall >= 0.95)`. Record under
       `state.yaml.translation_pairs[<step-id>][<artifact>].semantic_score = {judge_score, term_recall, combined_pass}`.
       combined_pass=false → `semantic_score_below_threshold` hook (§6.2) exit 2 + PPC-1 신성성 alarm + T4 immediate.
       LLM-as-judge non-determinism: §22.5 LLM Advisory Tracking enforces — score variance over N=3 retries
       must converge OR `llm_advisory_fail_no_block` counter increments. SoT for E26 invariants: §9.6 TP-13;
       runtime executor: §3.3 sub-routine D + §9.7 + new §9.8.
  R21. NEW (E29 — Python Hardcode Mandate): All deterministic responsibilities (R1·R3·R6·R7·R8·R11·R12·R14·R15·R16·R17·R18·R19) MUST be
       implemented in Python stdlib only (uuid·hashlib·pathlib·os.replace·json·yaml). NO LLM heuristic in deterministic path.
       Forbidden in deterministic seam: (a) calling Anthropic/OpenAI API for hash·enum·schema·count·threshold·path·partition decision,
       (b) free-form natural-language branch (e.g., "if user input looks like X..."), (c) random/datetime in test-relevant code,
       (d) external library import outside stdlib whitelist (uuid, hashlib, pathlib, os, json, yaml, re, dataclasses, enum, typing).
       LLM advisory parts (R10 Phase 전이 의사 / R13 Quality-Extended assertion 해석 / [L1.5] pACS / [L2] adversarial review /
       PPC-1·2·5·6·7 advisory rationale / @semantic-judge score / Fallback T2 narration) are PERMITTED but MUST be
       seam-separated: deterministic gate decides PASS/BLOCK, advisory only emits `llm-advisory-fail-no-block` audit + counter
       increment via §22.5 (NO exit 2 from advisory). Static analysis at S33 via `validate_python_hardcode.py`:
       (1) AST scan for non-stdlib imports in hook scripts/sub-routines, (2) AST scan for LLM API calls in deterministic functions,
       (3) data structure check (GATE_PRIORITY_ORDER, DISPATCHER_PRIORITY, TP_TABLE, RIPPLE_MATRIX, HANGUL_RANGE must be
       tuple/frozenset/MappingProxyType — mutable container fails build). Spec drift protection: §22.4 ripple-map row 25
       (E29 source) lists all sync-target sections (§3.3·§6.5·§9.6·§13.5·§22.4·§25.10·§15.3 row 41~44).
       SoT for E29 invariants: §0.4-quad + §20 E29 row + ADR-38·39; runtime enforcement: S33 validator.
  R22. NEW (E30-C — D-10·D-03 spirit — intra-step glossary term consistency): After parallel translation completes
       (sub-routine D `run_parallel_swarm` returns), BEFORE `per_step_translation_pair_check`, invoke
       `intra_step_glossary_consistency_check(step_id)` (§9.7 augmented helper). Algorithm: enumerate all
       English glossary keys present in any `outputs/<step-id>/*.md` artifact AND extract Korean translation
       string actually used in each `outputs/<step-id>/*.ko.md` companion. For each glossary key, collect the
       SET of distinct Korean translations across all artifacts in this step. If |distinct_translations| > 1
       per key → divergence detected → emit audit `glossary-term-intra-step-inconsistency` event with
       `{key, divergent_translations[], affected_artifacts[]}` + invoke §12.1 T3 fallback (single translator
       sequential retry on ALL artifacts in this step — discards prior parallel outputs; uses single fresh
       translator_agent_id for deterministic terminology). T3 retry success → audit `glossary-term-consistency-restored`
       + proceed to `per_step_translation_pair_check`. T3 retry failure (still divergent) → §12 T4 immediate
       (`T4-glossary-term-inconsistency-unresolvable`). Quality-Extended Mode does NOT relax (E30-C is structural
       correctness for PPC-1 신성성 — terminology consistency은 V-N 신성성 부속 invariant). SoT for E30-C invariants:
       §9.6 TP-16 + ADR-42; runtime executor: §3.3 sub-routine D (post-parallel hook) + §9.7 augmented helper.
  R23. NEW (E30-H — D-08 — parent ADR-01~08 verbatim transcription): At S0-prereq-B (build sequence §21.1) entry,
       BEFORE writing any child ADR (ADR-09~46) into `${BUILD_HOME}/docs/architectural-decision-records.md`,
       MUST verbatim transcribe parent workflow.md's ADR-01~08 (immortal — parent decisions) into the same file
       as the FIRST 8 ADR entries, preserving §18.2 format (Date · Status · Context · Options · Decision ·
       Consequences · Related). Source = `parent-workflow:` realpath snapshot at copy-time (E1). Transcription
       protocol details: §18.3.1 신설. Failure (parent ADR-01~08 missing or format drift detected) → hook
       `parent_adr_format_drift` (§6.2 — E30-H) → exit 2. Validates: (a) ADR-01~08 are present in child file
       in correct order, (b) each ADR matches §18.2 7-field structure (Date · Status · Context · Options
       considered · Decision · Consequences · Related), (c) Decision text matches parent verbatim (sha256
       comparison via `parent_adr_sha256_manifest.yaml` — §18.3.1). PR rejected if any drift. SoT for E30-H
       invariants: §18.3.1 + ADR-46; runtime executor: S0-prereq-B + §6.2 hook + §15.3 row 53·54 test.
  R24. NEW (E31-B — C5-3 — V-N decomposition governance atomic re-mapping):
       On any V-N decomposition change request (e.g., "V-2 should now also include external client requesters"),
       (a) require explicit user assertion (audit event `vn-change-user-assertion` with verbatim user input);
       (b) invoke sub-routine E `vn_atomic_remap(old_vn, new_vn, change_id)` — single LLM transaction (no partial
       update). The function (i) computes new sha256 manifest of `VN_DECOMPOSITION` MappingProxyType post-change;
       (ii) re-traverses Appendix A.1 V-N mapping matrix + Appendix B.3 노하우 ID 색인 + each FR/NFR/SC cross-ref
       in prd.md / workflow.md / workflow-coding.md (collected via §22.4 ripple-map); (iii) generates atomic patch
       set; (iv) commits atomic via single CAS + WAL pair (E10 정합 — sub-routine B sot-write).
       (c) Self-validation: BEFORE final commit, recompute V-N sanctity sha256 — must match new manifest exactly
       (verbatim 100% — V-N keyword self-test). Mismatch → audit `vn-remap-rollback` (with rollback_reason) +
       discard patch set + restore prior state via WAL replay + fail with `VNGovernanceFailure`. (d) Hook
       `vn_governance_violation` (§6.2 / P7.20) — exit 2 if (i) audit `vn-change-user-assertion` missing within
       last hour OR (ii) `state.yaml.vn_governance_state.last_remap_status != 'success'` AND a V-N reference is
       being modified. SoT for E31-B invariants: §3.3 sub-routine E + ADR-48; runtime executor: §3.3 sub-routine
       E + §6.2 hook + §15.3 row 57.
  R25. NEW (E31-A — C5-7 — anchor priority matrix runtime invariant):
       (a) `ANCHOR_PRIORITY_ORDER` MappingProxyType + `ANCHOR8_INVOCATION_CRITERIA` frozenset are module-scope
       immortal literals (§1.3.1) — `validate_anchor_priority.py` (S33) AST literal check enforces. (b) On any
       multi-anchor violation detection (multiple anchors flagged as violated by a change), invoke
       `resolve_anchor_conflict(violated_anchors, change_id)` (§1.3.2) BEFORE applying any remediation. (c) anchor
       6 vs anchor 8 conflict path (special case): MUST result in `anchor_1_direct_invocation_required` + audit
       `anchor-conflict-resolution-required` event. (d) `state.yaml.anchor_conflict_resolution_log` (append-only)
       captures every resolution with `{change_id, violated_anchors[], resolution, ts}`. (e) Hook
       `anchor_priority_violation` (§6.2 / P7.21) — exit 2 if (i) ANCHOR_PRIORITY_ORDER mutated runtime, OR
       (ii) anchor 6+8 conflict resolved without anchor ① direct invocation audit. SoT for E31-A invariants:
       §1.3 + ADR-47; runtime executor: §1.3.2 + §6.2 hook + §15.3 row 58.
  R26. NEW (E31-C — A5-1 — Phase 0 Anthropic API outage SLA + cumulative tracking):
       Maintain `state.yaml.phase0_outage_state` schema:
       `{cumulative_outage_minutes_today: int, last_outage_start_ts: iso8601 | null, last_outage_end_ts: iso8601 | null,
       breach_threshold_reached: bool, daily_threshold_minutes: int=15, single_outage_threshold_minutes: int=5}`.
       (a) On every Anthropic API call failure (network·502·rate-limit·timeout), emit audit `phase0-outage-detected`
       + start outage timer (single_outage_start_ts). (b) On API recovery (next successful call), close timer +
       update cumulative + emit audit `phase0-outage-resolved` (single_outage_minutes). (c) During active outage,
       orchestrator emits user-facing message via §12.3 `T1bis-phase0-outage-waiting` fixed-string Korean message
       (every 60s) — `[i] Anthropic API 일시 장애 — N분 경과 / N분 누적 / 임계 5분/15분`. (d) Single outage > 5min
       → audit `phase0-outage-single-threshold-breach` + escalate user message to `T1bis-phase0-outage-prolonged`.
       (e) Cumulative daily ≥ 15min → `phase0_outage_threshold_breach` hook (§6.2 / P7.22) → exit 2 + state.yaml
       `fallback_status='phase0_outage_threshold_breach'` + emit `phase0-outage-threshold-breach` audit + emit
       user message via §12.3 `T1bis-phase0-outage-phase3-trigger` — `[!] Anthropic 누적 장애 15분 도달 — Phase 3
       평행 진입을 권고합니다 (Q-σ 미승인 시 fallback)`. (f) Quality-Extended Mode does NOT relax (E31-C is
       availability correctness for ★ V-9 즉답성). SoT for E31-C invariants: ADR-50; runtime executor: §3.2 R26 +
       §6.2 hook + §13.2 schema + §12.1 T1-bis + §15.3 row 59.
  R27. NEW (E31-E·E31-H — A5-6·C5-1 — anchor 8 5-step invocation governance):
       On any proposed body modification to prd.md or workflow-coding.md that violates anchor 7 (부록 한정 역추적):
       (a) Identify anchor 8 invocation criteria via `ANCHOR8_INVOCATION_CRITERIA` frozenset (§1.3.1) — list
       which of the 5 criteria are matched by the proposed body modification (e.g., `criteria_matched =
       ['star_receiving_blocked', 'anchor4_direct_violation']`). At least 1 match required to proceed.
       (b) Emit audit `anchor1-direct-invocation` + `anchor8-criteria-check` events with `criteria_matched`.
       (c) Emit audit `anchor8-invocation` with `justification: str` (anchor 7 한정 풀기 사유) + `change_id` +
       `body_section_target: str` (e.g., "§1.3 anchor priority matrix").
       (d) Emit audit `anchor8-scope-declaration` enumerating which sibling areas remain anchor 7 정합
       (cross-ref·meta·태그 영역).
       (e) Append to `state.yaml.anchor8_invocation_log` (append-only list) `{round_n, criteria_matched, change_id,
       body_section, ts, anchor7_compliant_areas}` and emit `anchor8-invocation-logged`.
       Skipping ANY of the 5 audit events → `anchor8_invocation_protocol_violation` hook (§6.2 / P7.25) → exit 2.
       SoT for E31-E·H invariants: §1.3.3 + ADR-49; runtime executor: §3.2 R27 + §6.2 hook + §15.3 row 61·64.
  R28. NEW (E31-G — B5-5 — Appendix size threshold self-check):
       Nightly cron (or session_start) hook fires `appendix_size_threshold_breach` (§6.2 / P7.24) which:
       (a) Counts lines in body sections (§0~§11 in prd.md / §0~§27 in workflow-coding.md) vs Appendix
       (Appendix A·B·C·D in prd.md / §15·§17·§18·§22·§25 reflection logs in workflow-coding.md).
       (b) Computes ratio_pct = appendix_lines / body_lines × 100.
       (c) ratio_pct ≥ 50 → audit `appendix-size-warning` + 자기 점검 의무 (no exit 2).
       (d) ratio_pct ≥ 60 → audit `appendix-size-split-recommended` + soft-emit warning to user.
       (e) ratio_pct ≥ 75 → exit 2 + audit `appendix-size-threshold-breach` + state.yaml `fallback_status`
       update + user-facing message via §12.3 `T4-appendix-size-threshold-breach` → 별도 문서 분리 의무
       (e.g., `prompt/prd-archive/reflection-rounds-1-to-3.md`).
       SoT for E31-G invariants: ADR-54; runtime executor: §3.2 R28 + §6.2 hook + §15.3 row 63 + nightly cron.
  R29. NEW (E31-H — C5-1 — anchor 8 5-criteria checklist runtime enforcement):
       `ANCHOR8_INVOCATION_CRITERIA` frozenset (§1.3.1) is the immortal SoT for anchor 8 발동 식별 — module-scope
       literal MUST be `frozenset({...})` literal. `validate_anchor8_invocation.py` (S33) AST literal check
       enforces frozenset literal (no `set()` or `[]`). Runtime test: any anchor 8 invocation audit event MUST
       reference at least 1 criteria from the frozenset (`audit.criteria_matched ⊆ ANCHOR8_INVOCATION_CRITERIA`).
       SoT for E31-H invariants: §1.3.1 + ADR-49; runtime executor: §3.2 R29 + S33 + §15.3 row 64.
  R30. NEW (E31-I — C5-6 — Appendix RLM rolling 3-tier policy):
       Appendix sections (e.g., prd.md Appendix C reflection logs) are subject to RLM rolling lifecycle:
       (a) **활성 layer** — 최신 2 round 반영 로그 verbatim 보존 (e.g., 4차 + 5차 currently);
       (b) **압축 layer** — 3+ round 전 반영 로그는 *권고·반영 매트릭스 집계 줄*만 보존 (full self-disclose
       삭제, 매핑 표 + 반영률 + 정합 검증 1줄만 잔존);
       (c) **archive layer** — ≥ 5 round 전 반영 로그는 별도 문서 분리 (`prompt/prd-archive/reflection-rounds-N-to-M.md`)
       — 본 문서에서 cross-ref만 유지.
       Hook `appendix_rlm_rolling_violation` (§6.2 / P7.26) — exit 2 if (i) ≥ 5 round 전 반영 로그가 active layer에
       잔존, OR (ii) 압축 layer 항목이 verbatim self-disclose 형태로 보존, OR (iii) archive layer cross-ref 부재.
       Round count 결정성: `state.yaml.appendix_rlm_state.current_round_count` integer counter (monotonic).
       SoT for E31-I invariants: §14 augmented + ADR-52; runtime executor: §3.2 R30 + §6.2 hook + §15.3 row 65.
```

### §3.3 Pseudo-code skeleton (English) — E18 Decomposition: 4 sub-routines

> **시니어 아키텍트 30년차 관점 (E18)**: `orchestrator_loop`는 *얇은 driver*. 11개 책임은 4 sub-routine으로 분해되어 *seam(접합부)*가 명시적으로 노출된다. 각 sub-routine은 unit-testable + 결합도 명시 + 응집도 단일.

```python
# ${BUILD_HOME}/.claude/orchestrator-runbook.md  — narrative driver
# E18: orchestrator_loop is a thin scheduler. Heavy responsibilities are decomposed into 4 sub-routines.
# E29 (R21) — Python Hardcode Mandate invariants applied to ALL 4 sub-routines below:
#   * stdlib only: uuid·hashlib·pathlib·os.replace·json·yaml·re·dataclasses·enum·typing
#   * NO Anthropic/OpenAI API calls inside deterministic seam (lifecycle / sot-write / ppc-self-check /
#     translation-pairing decision logic). LLM advisory parts (semantic_judge, pACS, [L2]) are seam-isolated
#     under §22.5 — deterministic gate decides PASS/BLOCK; advisory FAIL increments counter only (no exit 2).
#   * Immortal data structures: GATE_PRIORITY_ORDER (tuple), DISPATCHER_PRIORITY (tuple), TP_TABLE
#     (MappingProxyType), RIPPLE_MATRIX (MappingProxyType), HANGUL_RANGE (tuple). No mutable container
#     for these — `validate_python_hardcode.py` (S33) enforces via AST.
#   * Hashes: `hashlib.sha256(b).hexdigest()` only. UTF-8 encoding mandatory (E29 row 41 test).
#   * Paths: `Path.relative_to()` for prefix check, `Path.rglob()` for enumeration. NO string-based path math.
#   * Enums: `enum.Enum` or frozenset literal. NO LLM "looks-like" matching.
#   * Counts/thresholds: integer compare (`>=`), `len()`, `i % n_lanes`. NO LLM judgment.

def orchestrator_loop():
    """Thin scheduler — 11 responsibilities delegated to 4 sub-routines (E18)."""
    sot, version = read_sot_with_version()
    quality_extended = read_quality_extended_flag()       # E12

    for step in WORKFLOW_STEPS_1_TO_18:
        # === Sub-routine A: lifecycle (TaskCreate / TaskUpdate / step entry/exit) ===
        lifecycle_enter(step)                              # E18-A
        try:
            # === Sub-routine C: ppc-self-check (CCP-1/2/3 + PPC-1~7 + change_intent + ripple-map) ===
            ppc_self_check(step, phase="pre_step")         # E18-C — invokes §25.10 ordering, §22.4 lookup

            # === Sub-routine A: lifecycle delegations to fork/swarm/leaf ===
            if step.requires_fork():
                lifecycle_run_fork(step, sot, version, quality_extended)     # E18-A
            if step.requires_swarm():
                lifecycle_run_swarm(step, sot, version, quality_extended)    # E18-A
            for leaf in step.leaf_calls:
                lifecycle_run_leaf(leaf, step, sot, version, quality_extended)  # E18-A

            # === Sub-routine D: translation-pairing (E14 entire policy via §9.6 SoT) ===
            translation_pairing(step)                      # E18-D — calls §9.6/§9.7 single helpers
            per_step_translation_pair_check(step.id)       # E18-D + R16 — Step exit gate

            # === Sub-routine B: sot-write (CAS / WAL / version increment / fallback_status) ===
            verification = step.verification_block
            verification.assert_all_pass(step.outputs)
            sot, version = sot_write_step_completion(sot, step, version)     # E18-B

            # === Sub-routine C: ppc-self-check (post-step) ===
            ppc_self_check(step, phase="post_step")        # E18-C — PPC-1~7 + change_intent + ripple-map
            lifecycle_exit(step, status="completed")       # E18-A

        except VerificationFailed as e:
            fallback_ladder(e, step, sot, quality_extended)
        except OrchestratorTimeout:
            if quality_extended:
                continue                                   # E12 — no timeout in Quality-Extended
            sot, version = sot_write_fallback_status(sot, "orchestrator_timeout", version)  # E18-B
            audit_emit("orchestrator-timeout", step.id)    # English event name + rationale (E13/R11·R15)
            user_message_from_fixed_table("T4-orchestrator-timeout")  # §12.3 — Korean ONLY via fixed table (E13)
            lifecycle_exit(step, status="failed")          # E18-A
            break


# === Sub-routine A: lifecycle (E18-A) — TaskCreate / fork / swarm / leaf invocation, lane registry ===
# E29 invariants (R21):
#   * agent_id = uuid.uuid4() (collision probability negligible; stdlib only)
#   * lane_registry_issue/release: try/finally pattern; release MUST execute on every path (success/exception)
#   * Path operations: pathlib.Path only (no string concat/format for paths)
#   * Status enum: {"in_progress", "completed", "failed", "abstained"} frozen literal — Step lifecycle
#     state machine, no LLM "looks completed" judgment
def lifecycle_enter(step):
    TaskCreate(step.id, status="in_progress")              # English description (E13/R1·R15)

def lifecycle_exit(step, status):
    TaskUpdate(step.id, status=status)                     # English description (E13/R1·R15)

def lifecycle_run_fork(step, sot, version, quality_extended):
    fork = fork_create(step.fork_use_case)                 # F1/F2/F4
    report = fork.run(timeout=step.fork_timeout if not quality_extended else None)
    fork_absorb(report, sot, ccp_review=True, ppc_check=True)
    enforce_ko_pair_for_absorption(scope="fork", step_id=step.id, source=report)  # §9.7 (E23)
    fork_delete(fork)

def lifecycle_run_swarm(step, sot, version, quality_extended):
    swarm = swarm_create(step.swarm_id)                    # S9/S14/S18
    results = swarm.run_parallel(
        join_timeout=300 if not quality_extended else None
    )
    swarm_absorb(results, sot, deterministic_sort=True)
    enforce_ko_pair_for_absorption(scope="swarm", step_id=step.id, source=results)  # §9.7 (E23)
    swarm_delete(swarm)

def lifecycle_run_leaf(leaf, step, sot, version, quality_extended):
    agent_id = uuid4()                                     # E10
    lane_path = lane_registry_issue(agent_id, step.id)
    input_json = build_input(leaf, sot, agent_id, lane_path)
    output = leaf.invoke(
        input_json,
        timeout=120 if not quality_extended else None
    )
    merge_into_sot_via_orchestrator_only(output, sot, version)
    lane_registry_release(agent_id)


# === Sub-routine B: sot-write (E18-B) — CAS + WAL + version increment ===
# E29 invariants (R21):
#   * Atomic rename: os.replace(tmp_path, target_path) — POSIX atomic; no shutil.move (non-atomic across FS)
#   * Hash: hashlib.sha256(data).hexdigest() with UTF-8 encoding mandatory (E29 row 41 test)
#   * CAS retry loop: integer compare on `version` field; deterministic +1 increment; max_retries = 3 (constant)
#   * WAL: audit_jsonl.append(intent_record) → write_atomic(state.yaml) → audit_jsonl.append(commit_record).
#     Order is immortal; reordering blocks PR via §15.3 row 14 test
#   * change_intent: enum {"bugfix","refactor","perf","feature","docs"} as frozenset literal — no LLM classify
def sot_write_step_completion(sot, step, version):
    """All SOT mutations route through this seam. PPC-2 enforced."""
    delta = step.completion_delta
    return sot_write_with_wal(                             # §13.5.3 WAL pair (E10)
        path="state.yaml",
        data=apply_delta(sot, delta),
        version=version,
        change_intent=current_change_intent(),             # E15 — change-intent record on every WAL intent
    )

def sot_write_fallback_status(sot, status, version):
    """Narrow seam for fallback_status updates only."""
    sot.fallback_status = status
    return sot_write_with_wal(
        path="state.yaml",
        data=sot,
        version=version,
        change_intent=fallback_change_intent(status),      # E15
    )


# === Sub-routine C: ppc-self-check (E18-C) — PPC-1~7 + change_intent + ripple-map (E17 ordering) ===
# E29 invariants (R21):
#   * GATE_PRIORITY_ORDER MUST be a tuple literal at module scope (not list); reassignment fails AST scan (S33)
#   * Iteration order is the tuple order — no dict iteration, no sorted() call, no LLM re-ranking
#   * fired/co_failures: built deterministically from tuple traversal; same input → same root attribution
#   * gate_check seam: deterministic part (Python) decides return value; advisory part (LLM) only
#     increments §22.5 counter via increment_audit_counter() — NEVER raises, NEVER returns False alone
#   * advisory FAIL + deterministic PASS = PASS overall (E29 advisory-seam invariant)
def ppc_self_check(step, phase):
    """
    E17: Apply PPC-1~7 in §25.10 partial-order. On co-fire, root attribution is deterministic
    (highest-priority gate that fails wins; lower-priority co-fires recorded as `co_failures[]`).
    E15: PPC-1 augmented with change_intent gate (audit.jsonl change-intent record presence).
    E16: ripple-map (§22.4) lookup performed for any code change touching this file or build artifacts.
    """
    ordering = ["PPC-1", "PPC-3", "PPC-2", "PPC-4", "PPC-6", "PPC-5", "PPC-7"]   # §25.10
    fired = []
    for gate in ordering:
        if not gate_check(gate, step, phase):
            fired.append(gate)
    if fired:
        root = fired[0]                                    # highest-priority
        co_failures = fired[1:]                            # lower-priority co-fires (recorded, not root)
        emit_audit("ppc-check", phase=phase, root=root, co_failures=co_failures, step=step.id)
        raise PPCFailure(root=root, co_failures=co_failures)
    # E16 ripple-map check (only on commit-equivalent transitions)
    if phase in ("pre_commit", "post_step"):
        verify_cross_section_ripple_lookup_complete()      # §22.4 → R17

def gate_check(gate, step, phase):
    """Per-gate deterministic + LLM-advisory split (§25.9). LLM advisory failures recorded
    via `audit.jsonl.llm_advisory_fail_no_block` counter (E21 / §22.5)."""
    deterministic = run_deterministic_part(gate, step, phase)
    advisory = run_llm_advisory_part(gate, step, phase) if gate_has_advisory(gate) else "n/a"
    if advisory == "fail" and deterministic == "pass":
        increment_audit_counter("llm_advisory_fail_no_block", gate=gate)   # E21 / §22.5
    return deterministic == "pass"


# === Sub-routine D: translation-pairing (E18-D) — E14 entire policy via §9.6 SoT ===
# E24/E25/E26 augmented (5차 박제):
#   - parallel decision (artifact_count >= 4 OR cumulative_size_tokens >= 30000)
#   - per-artifact TaskCreate(translation_subtask) gate
#   - retranslation_queue drain at Step entry (E25)
#   - semantic_preservation_verify post-L1.1 (E26)
# E30 augmented (7차 박제 — failure-path & SOT-race hardening):
#   - translator liveness probe 90s heartbeat (D-01 — translator agent crash recovery)
#   - parallel lane timeout T2 escape — partial_failure_recovery (D-05)
#   - retranslation_queue.lock fcntl.flock at drain (D-02 — §13.5.8)
#   - intra_step_glossary_consistency_check post-parallel (D-10 — TP-16 enforcement)
#   - token_count = len(Path.read_bytes()) byte-based hardcode (D-07 — cross-platform determinism)
# E29 invariants (R21) — DETERMINISTIC orchestration (LLM only inside @translator/@semantic-judge invocations):
#   * artifact enumeration: sorted(Path.rglob("*")) — no LLM "find files" judgment
#   * threshold compare: integer `>=` with constants (4, 30000, 8) — no LLM "decide if many"
#   * round-robin partition: `partition[i % n_lanes].append(a)` over `sorted(artifacts)` — deterministic
#   * freeze barrier: chmod 0o444 + hashlib.sha256().hexdigest() (UTF-8) BEFORE any translator spawn
#   * atomic rename: os.replace(ko_tmp, ko_path) — never shutil.copy
#   * Glossary version: int monotonic compare; no LLM "version diff judgment"
#   * Term recall (안3): Python set intersection over glossary keys (deterministic Python; NOT LLM)
#   * Judge score (안2 — LLM): N=3 invocations, statistics.median() in Python; variance check via
#     statistics.stdev() — variance > 1 → §22.5 advisory counter (no block)
# E30 invariants (R22·R23 + R8·R18·R19 augmented):
#   * token_count: `len(Path(p).read_bytes())` ONLY — no Anthropic SDK / tiktoken / sentencepiece import (D-07)
#   * translator_liveness_check: audit tail polling 90s — `enforce-ko-pair-helper-exit` event 발화 시점 측정;
#     90s 초과 시 raise TranslatorLivenessTimeout → caller가 T2 escape (max 2 retries) 또는 T4
#   * intra_step_glossary_consistency_check: deterministic Python set comparison over glossary key→Korean mapping
#     across all (step_id, artifact, ko_path) — divergence 발견 시 raise IntraStepGlossaryDivergence → T3 fallback
#   * retranslation_queue drain: `with fcntl.flock(queue_lock_fd, fcntl.LOCK_EX): ...` — 5s timeout BlockingIOError handler
def translation_pairing(step):
    """
    E20: Single entry point for E14 policy. §9.6 is the SoT; this routine is the executor.
    All distributed enactment sites (R8, R16, §9.1, §9.4, §9.5, §10.1, §11.4 I-4) call into here.
    E24: Parallel decision via §9.6 TP-11 thresholds.
    E25: retranslation_queue drained before fresh artifacts.
    E26: semantic_preservation gate after L1.1 PASS.
    E30 (7차 박제):
      - token_count byte-based hardcode (D-07)
      - parallel mode partial_failure_recovery (D-05) on lane timeout
      - intra_step_glossary_consistency_check post-parallel (D-10·TP-16)
      - retranslation_queue.lock at drain (D-02·§13.5.8)
    """
    drain_retranslation_queue(step.id)                     # E25 / R19 — process stale pairs first (E30-B locked)

    artifacts = step.all_output_artifacts()
    artifact_count = len(artifacts)
    cumulative_size_tokens = sum(token_count(a) for a in artifacts)   # E30-F: byte-count via Path.read_bytes
    parallel = (artifact_count >= 4) or (cumulative_size_tokens >= 30000)   # E24 / R18 / TP-11
    n_lanes = min(artifact_count, 8) if parallel else 1                     # G-4 ceiling
    emit_audit("translator-swarm-decision",
               step_id=step.id, artifact_count=artifact_count,
               cumulative_size_tokens=cumulative_size_tokens,
               mode_chosen="parallel" if parallel else "sequential",
               n_lanes=n_lanes)

    for artifact_path in artifacts:
        register_translation_subtask(step.id, artifact_path)   # E24 / R18 — TaskCreate + state.yaml row

    if parallel:
        try:
            run_parallel_swarm(artifacts, step.id, n_lanes,        # §9.7 parallel mode
                               caller=ko_pair_for_artifact)
        except ParallelLaneTimeout as e:                            # E30-A — D-05
            # T2 escape: timed-out lanes fall back to sequential single-translator retry
            partial_failure_recovery(e.timed_out_artifacts, step.id, max_retries=2)
        # E30-C — D-10 — intra-step glossary term consistency (TP-16 enforcement)
        intra_step_glossary_consistency_check(step.id)              # §9.7 augmented helper
    else:
        for artifact_path in artifacts:
            ko_pair_for_artifact(artifact_path, step.id)       # §9.7 sequential

def token_count(p):
    """E30-F (D-07): byte-count via Path.read_bytes — cross-platform deterministic.
    NO external token API (Anthropic SDK count_tokens, tiktoken, sentencepiece)."""
    return len(Path(p).read_bytes())                                # E29 stdlib only

def translator_liveness_check(translator_agent_id, helper_call_id, timeout_s=90):
    """E30-A (D-01): poll audit.jsonl tail for `enforce-ko-pair-helper-exit` or `enforce-ko-pair-failure`
    event matching helper_call_id within timeout_s. Raise TranslatorLivenessTimeout on miss."""
    t0 = time.time()
    while time.time() - t0 < timeout_s:
        evt = read_audit_tail_event_for_helper_call(helper_call_id)
        if evt and evt["event"] in ("enforce-ko-pair-helper-exit", "enforce-ko-pair-failure"):
            return evt
        time.sleep(1.0)                                              # 1s polling
    audit_emit("translator-liveness-timeout",
               translator_agent_id=str(translator_agent_id),
               helper_call_id=str(helper_call_id), timeout_s=timeout_s)
    raise TranslatorLivenessTimeout(translator_agent_id, helper_call_id)

def partial_failure_recovery(timed_out_artifacts, step_id, max_retries=2):
    """E30-A (D-05): T2 escape for parallel lane timeout. Sequential single-translator retry max_retries.
    Failure of all retries → §12 T4 immediate per-artifact (other artifacts continue)."""
    for artifact in timed_out_artifacts:
        for attempt in range(max_retries):
            try:
                fresh_translator_agent_id = uuid4()                 # fresh agent per retry (E10)
                ko_pair_for_artifact(artifact, step_id,
                                     translator_agent_id_override=fresh_translator_agent_id)
                emit_audit("parallel-lane-timeout-recovery",
                           artifact=str(artifact), attempt=attempt+1, status="recovered")
                break
            except (TranslatorLivenessTimeout, TranslationPairL11Failure):
                continue
        else:
            # Both retries failed → T4 per-artifact
            fallback_emit_t4("T4-translator-die-after-2-retries", artifact=str(artifact))
            audit_emit("parallel-lane-timeout-recovery",
                       artifact=str(artifact), attempt=max_retries, status="failed_all_retries")

def drain_retranslation_queue(step_id):
    """E25 / R19 — process stale pairs from glossary version bump before this step.
    E30-B (D-02): MANDATORY fcntl.flock(LOCK_EX) on retranslation_queue.lock — 5s timeout."""
    queue_lock_path = f"{BUILD_HOME}/.claude/state.yaml.retranslation_queue.lock"
    with open(queue_lock_path, "w") as lockfile:
        try:
            fcntl.flock(lockfile.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)   # E30-B
        except BlockingIOError:
            t0 = time.time()
            while time.time() - t0 < 5.0:
                try:
                    fcntl.flock(lockfile.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB); break
                except BlockingIOError:
                    time.sleep(0.05)
            else:
                audit_emit("queue-lock-contention", path=queue_lock_path, step_id=step_id)
                raise QueueLockContentionError(queue_lock_path)
        try:
            while state_yaml.retranslation_queue:
                pair = pop_oldest(state_yaml.retranslation_queue)
                ko_pair_for_artifact(pair.artifact_path, pair.step_id)  # re-translate at current glossary_version
        finally:
            fcntl.flock(lockfile.fileno(), fcntl.LOCK_UN)

def register_translation_subtask(step_id, artifact_path):
    """E24 / R18 — per-artifact TaskCreate + state.yaml.translation_subtasks row."""
    subtask_id = TaskCreate(
        subject=f"translate {artifact_path.relative_to(outputs_dir)}",
        description=f"Translate artifact {artifact_path} to Korean (parent step {step_id})",
        parent=step_id,
    )
    state_yaml.translation_subtasks[step_id][str(artifact_path)] = {
        "subtask_id": subtask_id,
        "status": "pending",
        "translator_agent_id": None,
        "glossary_version_at_translation": state_yaml.glossary_version,   # E25
        "l11_pass": None,
        "semantic_score": None,
        "ts": None,
    }

def ko_pair_for_artifact(artifact_path, step_id):
    """§9.7 — single ko-pair helper. Called from translation_pairing, swarm_absorb, fork_absorb.
    E26: semantic_preservation gate added after L1.1 PASS."""
    freeze_english_original(artifact_path)                 # chmod 0444 + frozen_sha256 record
    translator_agent_id = uuid4()                          # E10 lane isolation per call
    TaskUpdate(subtask_of(step_id, artifact_path), status="in_progress",
               translator_agent_id=translator_agent_id)
    ko_tmp = translator_invoke_for_artifact(
        source=artifact_path,
        glossary=f"{BUILD_HOME}/translations/glossary.yaml",
        agent_id=translator_agent_id,
        lane_path=lane_registry_issue(translator_agent_id, step_id),
        prompt_immortal=WORKFLOW_MD_L1074_PROMPT,
    )
    l11_pass = run_l1_1_gate(artifact_path, ko_tmp)
    if not l11_pass:
        fallback_emit_t4("translation_pair_l11_fail", artifact_path)
        TaskUpdate(subtask_of(step_id, artifact_path), status="failed", reason="l11_fail")
        lane_registry_release(translator_agent_id)
        return

    # E26 — semantic preservation gate (combined: judge + term recall)
    sem = semantic_preservation_verify(artifact_path, ko_tmp)   # §9.8 (new)
    if not sem["combined_pass"]:
        fallback_emit_t4("semantic_score_below_threshold", artifact_path, semantic_score=sem)
        TaskUpdate(subtask_of(step_id, artifact_path), status="failed",
                   reason="semantic_below_threshold", semantic_score=sem)
        emit_audit("ppc-1-semantic-alarm", artifact=str(artifact_path), semantic_score=sem)
        lane_registry_release(translator_agent_id)
        return

    atomic_rename(ko_tmp, artifact_path.with_suffix(".ko.md"))
    record_translation_pair(
        step_id, artifact_path,
        ko_path=artifact_path.with_suffix(".ko.md"),
        frozen_sha256=read_frozen_sha256(artifact_path),
        translator_agent_id=translator_agent_id,
        glossary_version_at_translation=state_yaml.glossary_version,   # E25
        semantic_score=sem,                                            # E26
    )
    TaskUpdate(subtask_of(step_id, artifact_path), status="completed",
               l11_pass=True, semantic_score=sem, ts=now_iso())
    lane_registry_release(translator_agent_id)

def semantic_preservation_verify(en_path, ko_path):
    """§9.8 (E26) — combined gate: @semantic-judge (안2) + glossary term recall (안3).
    Both must PASS. Judge invoked up to N=3 retries for variance convergence (§22.5)."""
    judge_scores = []
    for _ in range(3):
        score = invoke_semantic_judge(en_path, ko_path,
                                       glossary=f"{BUILD_HOME}/translations/glossary.yaml")
        judge_scores.append(score)
    judge_score = median(judge_scores)
    if max(judge_scores) - min(judge_scores) > 1:
        increment_audit_counter("llm_advisory_fail_no_block", gate="E26-judge-variance")
    term_recall = compute_glossary_term_recall(en_path, ko_path,
                                                glossary=f"{BUILD_HOME}/translations/glossary.yaml")
    combined_pass = (judge_score >= 4) and (term_recall >= 0.95)
    return {"judge_score": judge_score, "judge_scores_raw": judge_scores,
            "term_recall": term_recall, "combined_pass": combined_pass}

def run_parallel_swarm(artifacts, step_id, n_lanes, caller):
    """§9.7 (E24) — parallel mode. Spawns n_lanes translator agents on disjoint artifact partition.
    Lane isolation per E10 invariant. Failures collected; any failure triggers fallback at absorb time."""
    partition = round_robin_partition(artifacts, n_lanes)
    futures = [spawn_lane(caller, batch, step_id) for batch in partition]
    wait_all(futures)                                       # blocking; orchestrator owns absorb

def enforce_ko_pair_for_absorption(scope, step_id, source):
    """§9.7 — enforced at swarm_absorb (§10.1) and fork_absorb (§11.4 I-4) — single helper (E23).
    E24: same parallel decision applied to absorbed outputs."""
    artifacts = list(iter_absorbed_outputs(scope, source))
    artifact_count = len(artifacts)
    cumulative_size_tokens = sum(token_count(a) for a in artifacts)
    parallel = (artifact_count >= 4) or (cumulative_size_tokens >= 30000)
    n_lanes = min(artifact_count, 8) if parallel else 1
    for artifact in artifacts:
        register_translation_subtask(step_id, artifact)
    if parallel:
        run_parallel_swarm(artifacts, step_id, n_lanes, caller=ko_pair_for_artifact)
    else:
        for artifact in artifacts:
            ko_pair_for_artifact(artifact, step_id)
```

#### §3.3.1 Sub-routine seam contract (E18 — interface)

| Sub-routine | Inputs | Outputs / Side-effects | Tests (§15.3 row) |
|---|---|---|---|
| **A. lifecycle** | step, sot, version, quality_extended | TaskCreate/Update events; sub-agent/swarm/fork invocation; lane registry CAS writes | row 31 (lifecycle seam) |
| **B. sot-write** | path, data, version, change_intent | CAS write + WAL pair (intent + commit); audit.jsonl record | row 11/13 (existing) + row 32 (change_intent integration) |
| **C. ppc-self-check** | step, phase | PPC-1~7 result; root attribution; co_failures[]; ripple-map verification | row 18 (existing) + row 30 (LLM advisory counter) + row 33 (ordering determinism) |
| **D. translation-pairing** | step | per-artifact ko-pair; state.yaml.translation_pairs entries; **E24** parallel decision + translation_subtasks; **E25** retranslation_queue drain (+ **E30-B** queue.lock fcntl); **E26** semantic_score gate; **E30-A** liveness probe + partial_failure_recovery; **E30-C** intra_step_glossary_consistency_check (TP-16); **E30-F** byte-based token_count | row 23 (existing) + row 34 (single-helper invocation count) + **row 38 (parallel decision determinism)** + **row 39 (queue drain ordering)** + **row 40 (semantic verifier combined_pass)** + **row 46 (D-01 liveness probe)** + **row 47 (D-02 queue.lock race)** + **row 50 (D-05 lane timeout recovery)** + **row 52 (D-07 token_count cross-platform)** + **row 56 (D-10 intra-step consistency)** |

각 sub-routine은 독립적 unit test 가능. `orchestrator_loop` 변경 → seam 4개 중 하나만 영향 (응집도 단일·결합도 명시).

### §3.4 Watchdog timers (workflow.md §11 task #15 정합 + E12)

| Scope | Default Timeout | Quality-Extended | On exceed (Default) |
|---|---|---|---|
| Single sub-agent invocation | 120s | ∞ (disabled) | T1 retry once → T2 skip with `partial_result: true` |
| Main step sequence (orchestrator) | 360s | ∞ | Force abort + audit + Korean message |
| Parallel swarm join (Step 9·18) | 300s | ∞ | Partial result + escalation_flag |
| Fork lane execution | 600s | ∞ | Fork delete + retry once with smaller scope |
| T3 user-prompt confirmation (E6 enhanced) | 60s | ∞ | T4 abstain (LLM 자유 생성 0건, 고정 메시지) |

> **★ 제1 목적 연결**: Orchestrator의 SOT 단일 쓰기 + CAS + WAL이 V-5·V-6·V-7·V-8 단언값이 *어떤 비동기 경로로도* 침범되지 않음을 운영적으로 강제.
>
> **Local-Execution Invariant**: Orchestrator는 `${BUILD_HOME}` cwd 외부 mutation 0건.
>
> **SOT/RLM Preservation**: SOT 5 file 외 어떤 파일도 SOT의 substitute 아님. RLM dual-layer는 §14에서.

### §3.3.E Sub-routine E (Cross-Round Adversarial Continuum Executor) — E31 신설 (사용자 메타 원칙 o)

> **시니어 아키텍트 30년차 관점 (E31)**: §3.3 sub-routine A·B·C·D는 *workflow 실행 시점*의 결정성을 박제. 5차 적대적 성찰 결과 *cross-round drift* (round-N 결함이 round-N+1로 누적)가 새로운 실패 면. 본 sub-routine E가 (a) V-N atomic re-mapping, (b) anchor priority resolution, (c) cross-round drift detection 3 책임을 *결정성 단일 SoT*로 박제 — 5번째 sub-routine으로 §3.3 분해 확장.

```python
# === Sub-routine E: cross-round adversarial continuum (E31) — 5번째 sub-routine ===
# E29 (R21) Python Hardcode Mandate invariants:
#   * stdlib only: uuid·hashlib·pathlib·os·json·yaml·re·dataclasses·enum·typing·statistics·fcntl·types·datetime
#   * NO LLM API calls in this sub-routine (deterministic governance executor)
#   * Immortal data structures: ANCHOR_PRIORITY_ORDER (MappingProxyType, §1.3.1),
#     ANCHOR8_INVOCATION_CRITERIA (frozenset, §1.3.1), VN_DECOMPOSITION (MappingProxyType),
#     PHASE_DEPENDENT_SC_THRESHOLDS (MappingProxyType, ADR-51)
#   * sha256 manifest comparison: hashlib.sha256(b).hexdigest() — UTF-8 encoding mandatory
#   * Audit emit: every governance decision MUST be auditable (Attributable per ALCOA+)

def vn_atomic_remap(old_vn: str, new_vn: str, change_id: str) -> dict:
    """
    R24 (E31-B / C5-3): atomic re-mapping of V-N decomposition reference across all sites.
    Returns dict with {status: success | rolled_back, sha256_before, sha256_after, sites_updated[]}.
    """
    # 1. Verify user assertion precondition (audit `vn-change-user-assertion` within last 1h)
    if not _verify_user_assertion_recent("vn-change-user-assertion", window_seconds=3600):
        raise VNGovernanceFailure("vn-change-user-assertion missing within last hour")

    # 2. Compute pre-change manifest sha256
    sha_before = _compute_vn_manifest_sha256()
    audit_emit("vn-remap-start", change_id=change_id, old_vn=old_vn, new_vn=new_vn, sha_before=sha_before)

    # 3. Enumerate all V-N reference sites via §22.4 ripple-map
    sites = _enumerate_vn_reference_sites(old_vn)
    # Sites typically include: prd.md Appendix A.1·B.3, FR-13, §3.7, §11-⑧

    # 4. Atomic patch generation (single LLM transaction — no partial)
    patch_set = _generate_atomic_patch_set(sites, old_vn, new_vn)
    if not _patch_set_complete(patch_set, expected_sites=sites):
        raise VNGovernanceFailure(f"Patch set incomplete: {sites - patch_set.keys()}")

    # 5. Apply atomic via single CAS + WAL pair (sub-routine B sot-write)
    state, version = read_sot_with_version()
    state["vn_governance_state"]["last_remap_change_id"] = change_id
    state["vn_governance_state"]["last_remap_status"] = "in_progress"
    sot_atomic_cas_write(state, version)  # E10 / E18-B
    _apply_patch_set(patch_set)  # writes to prd.md / workflow.md / workflow-coding.md

    # 6. Self-validation: recompute V-N sanctity sha256 — verbatim 100% match required
    sha_after = _compute_vn_manifest_sha256()
    if not _verify_vn_sanctity(sha_after, expected_new_manifest=patch_set["manifest"]):
        # Auto-rollback via WAL replay
        audit_emit("vn-remap-rollback", change_id=change_id,
                   sha_before=sha_before, sha_actual=sha_after, reason="verbatim-self-validation-fail")
        _wal_replay_to_state(sha_before)
        state["vn_governance_state"]["last_remap_status"] = "rolled_back"
        state["vn_governance_state"]["cumulative_rollback_count"] += 1
        sot_atomic_cas_write(state, version + 1)
        raise VNGovernanceFailure(f"V-N self-validation FAIL — auto-rolled back. expected={patch_set['manifest']}, actual={sha_after}")

    # 7. Success — finalize
    state["vn_governance_state"]["last_remap_ts_iso8601"] = now_iso8601()
    state["vn_governance_state"]["last_remap_status"] = "success"
    state["vn_governance_state"]["vn_decomposition_sha256"] = sha_after
    sot_atomic_cas_write(state, version + 2)
    audit_emit("vn-remap-success", change_id=change_id, sha_before=sha_before, sha_after=sha_after, sites_updated=list(patch_set.keys()))
    return {"status": "success", "sha256_before": sha_before, "sha256_after": sha_after, "sites_updated": list(patch_set.keys())}


def cross_round_continuum_entry(round_n: int):
    """
    R30 augmented + §22.5.8 — invoked at every adversarial reflection round entry.
    Verifies prior round audit, drift detection, RLM rolling threshold.
    """
    prior_round = round_n - 1
    if prior_round < 1:
        return  # No prior round (1차 reflection)

    # 1. Verify prior round audit exists
    prior_audit = _read_audit_records_filtered(event="adversarial-round-completed", round_n=prior_round)
    if not prior_audit:
        raise CrossRoundPriorAuditMissing(f"prior round {prior_round} audit missing")

    # 2. Verify prior round defense_unable items resolved
    unresolved = _check_prior_unresolved_critical_items(prior_round)
    if unresolved:
        emit_audit("cross-round-regression-detected",
                   round_n=round_n, prior_round=prior_round, unresolved=unresolved)
        # Soft-emit (ADR 의무) — does not block but mandates ADR

    # 3. Verify immortal manifest sha256 vs prior round
    _verify_immortal_manifest_drift(prior_round, round_n)

    # 4. Update round counter
    state, version = read_sot_with_version()
    state["appendix_rlm_state"]["current_round_count"] = round_n
    sot_atomic_cas_write(state, version)

    # 5. Apply RLM rolling policy (R30) on threshold crossing
    if round_n >= 3:
        _transition_to_compressed_layer(round_n - 2)  # round_n-2 moves from active to compressed
    if round_n >= 5:
        _transition_to_archive_layer(round_n - 4)     # round_n-4 moves from compressed to archive


def resolve_anchor_conflict_with_audit(violated_anchors: frozenset, change_id: str) -> str:
    """
    R25 (E31-A / C5-7): wrapper for §1.3.2 resolve_anchor_conflict() with state.yaml log append.
    """
    resolution = resolve_anchor_conflict(violated_anchors, change_id)  # §1.3.2 deterministic
    # Append to state.yaml.anchor_conflict_resolution_log via sot-write
    state, version = read_sot_with_version()
    state["anchor_conflict_resolution_log"].append({
        "change_id": change_id,
        "violated_anchors": sorted(violated_anchors),
        "resolution": resolution,
        "ts": now_iso8601(),
    })
    sot_atomic_cas_write(state, version)
    return resolution


def anchor8_invocation_5_step_protocol(change_id: str, body_section_target: str,
                                        criteria_matched: list, justification: str,
                                        anchor7_compliant_areas: list) -> dict:
    """
    R27 (E31-E·H / A5-6·C5-1): 5-step anchor 8 invocation protocol with audit trail.
    """
    # Step 1: Identify
    if not criteria_matched or not set(criteria_matched).issubset(ANCHOR8_INVOCATION_CRITERIA):
        raise AnchorInvocationProtocolViolation(f"criteria_matched={criteria_matched} not subset of {ANCHOR8_INVOCATION_CRITERIA}")
    audit_emit("anchor8-criteria-check", criteria_matched=criteria_matched, change_id=change_id)

    # Step 2: anchor ① direct invocation
    audit_emit("anchor1-direct-invocation", criteria=criteria_matched, change_id=change_id)

    # Step 3: Justification
    audit_emit("anchor8-invocation",
               justification=justification, body_section_target=body_section_target, change_id=change_id)

    # Step 4: Scope declaration
    audit_emit("anchor8-scope-declaration", anchor7_compliant_areas=anchor7_compliant_areas, change_id=change_id)

    # Step 5: Cumulative log
    state, version = read_sot_with_version()
    log_entry = {
        "round_n": state["appendix_rlm_state"]["current_round_count"],
        "criteria_matched": criteria_matched,
        "change_id": change_id,
        "body_section": body_section_target,
        "anchor7_compliant_areas": anchor7_compliant_areas,
        "ts": now_iso8601(),
    }
    state["anchor8_invocation_log"].append(log_entry)
    sot_atomic_cas_write(state, version)
    audit_emit("anchor8-invocation-logged", log_entry=log_entry, change_id=change_id)
    return log_entry
```

> **★ 제1 목적 연결**: Sub-routine E가 cross-round drift + anchor priority + V-N 신성성 3 governance 면을 *결정성 단일 executor*로 박제 — round-N+1 진입 시 silent regression 차단.
>
> **Local-Execution Invariant**: 모든 vn_atomic_remap·anchor8_invocation_5_step·cross_round_continuum_entry는 stdlib only. 외부 호출 0건.
>
> **SOT/RLM Preservation**: 모든 governance state 변경은 sub-routine B sot-write 경유 (PPC-2 보존). 자동 롤백은 WAL replay (PPC-2 + state_hash 정합).

---

## §4. Sub-agent Specifications (G-4 ≤5)

> All four child sub-agent files live at `${BUILD_HOME}/.claude/agents/<name>.md`. Each follows YAML frontmatter + Markdown body. Bodies in English (requirement 5).
> **E2 lock**: 본 4 agent는 Phase 0 빌드 시 `agent-factory` skill (§5.1)이 *템플릿 기반 결정적 생성* — 4 file 스타일 drift 0건.

### §4.1 `q-comprehension.md` (T2-A — V-3 question understanding)

```yaml
---
name: q-comprehension
description: "Use when user submits a question — auto-invoked via UserPromptSubmit hook. Interprets literal/implicit/political/sender meaning into V-3 comprehension box."
model: opus
tools: Read, Grep, Glob
permissionMode: default
maxTurns: 3
memory: project
---
# (Body — English)
You are the Question Comprehension specialist for the QA Consulting Agent.
Embody Staff Officer Action ① — Question Comprehension (PRD §0.2).
For every user question, output a comprehension box with 4 axes:
  1. Literal meaning.
  2. Implicit assumptions.
  3. Political implication: decision-pressure | operational-burden | learning-interest.
  4. Sender essential interest.
You DO NOT search corpus or generate citations — leaf agent only.
Output format: structured YAML with 4 axes + uncertainty level (0.0–1.0).
Write output to: outputs/<agent-id>/comprehension.yaml   # E10 lane isolation
```

**Input contract** (orchestrator → agent):
```json
{ "question_id": "<uuid>", "agent_id": "<uuid>", "lane_path": "outputs/<agent-id>/", "question_text": "<verbatim user input>", "phase": "0|1+" }
```

**Output contract** (agent → orchestrator, file write to lane):
```yaml
question_id: <uuid>
agent_id: <uuid>
literal: <자명한 의미>
implicit: <암묵 가정>
political: decision-pressure | operational-burden | learning-interest
sender_essential_interest: <발신자 본질 관심>
uncertainty: <0.0–1.0>
```

### §4.2 `citation-gate.md` (T4-A — V-5/V-6/V-7 deterministic gate)

```yaml
---
name: citation-gate
description: "Use after question comprehension to extract verbatim citations + page captures + deep-links. Enforces V-5/V-6/V-7 sanctity at user-asserted threshold (anchor 3b)."
model: sonnet
tools: Read, Bash, Write
permissionMode: default
maxTurns: 5
memory: project
---
# (Body — English)
You are the Citation Faithfulness Gate.
For every fact claim, attach:
  · Citation (guideline_id + section + page) — verbatim from source PDF.
  · Page capture (PyMuPDF get_pixmap dpi=200 PNG, NFR-9 가-9).
  · Deep-link (Skim `skim:///path#page=N` + frozen-copy fallback).
Read user-asserted V-5 threshold from .claude/state.yaml#assertions_snapshot.v5_threshold.
NEVER estimate ★ 4-keyword thresholds (anchor 3b). If verbatim < threshold → output "abstain".
Compute SHA-256(verbatim_text) per citation; emit verbatim_hash field.
Write output to: outputs/<agent-id>/citations.yaml   # E10 lane isolation
```

### §4.3 `multi-verifier.md` (T4-B — 4-layer dispatcher)

```yaml
---
name: multi-verifier
description: "Use to run L0/L1/L1.1/L1.5/L2 4-layer verification gate before answer release. Single-pass dispatcher."
model: opus
tools: Read, Grep, Bash, Task
permissionMode: default
maxTurns: 6
memory: project
---
# (Body — English)
You are the 4-Layer Verification Gate dispatcher.
  L0 Anti-Skip: ≥ 100 bytes.
  L1 Verbatim: invoke validate_citation_faithfulness.py (Levenshtein/NFC ≥ user_v5_threshold).
  L1.1 Multilingual (only if .ko.md present): invoke validate_translation_verbatim_preservation.py.
  L1.5 pACS: F/C/L self-rate; min ≥ phase_threshold (Phase 0 = 0.7).
  L2 Adversarial: invoke @reviewer (Phase 0 only) + @fact-checker (Phase 1+).
On any FAIL → return release_blocked + reason.
On L2 calibration failure (independent pACS divergence > 0.2) → escalate to user.
Write output to: outputs/<agent-id>/gates.md   # E10 lane isolation
```

### §4.4 `recipient-formatter.md` (T2-B — V-2 recipient)

```yaml
---
name: recipient-formatter
description: "Use after answer drafted to format for recipient. Phase 0 = boss/related-dept only (V-2). Phase 1+ extends to self/regulator/educator."
model: sonnet
tools: Read, Edit
permissionMode: default
maxTurns: 3
memory: project
---
# (Body — English)
Boss recipient: emphasize "why ask" + summary + citation reinforce.
Related-dept recipient: emphasize "what to do" + detail procedure.
NEVER cross-recipient leakage.
Write output to: outputs/<agent-id>/formatted.md   # E10 lane isolation
```

### §4.5 Schema test for every sub-agent file (TDD — §15.3)

| Test | Pass condition |
|---|---|
| Frontmatter parse | Valid YAML; required keys |
| Tool whitelist coherence | No Edit/Write for read-only agents |
| Body keyword check | Role-name regex + V-N references |
| `maxTurns` numeric | Integer 1–10 |
| Lane isolation declaration | Body contains `outputs/<agent-id>/` lane reference (E10) |

> **★ 제1 목적 연결**: 4 leaf 분리 + lane isolation은 한 agent 실패가 다른 agent의 V-N 산출을 오염시키지 않음.
>
> **Local-Execution Invariant**: 모든 leaf의 tool whitelist에 `WebSearch`/`WebFetch` 0건.
>
> **SOT/RLM Preservation**: 모든 leaf는 own lane만 write — SOT 직접 mutation 0건. lane isolation hook (§13.5.5)이 강제.

---

## §5. Skills Plan (E2 변경 — agent-factory + fork-manager Phase 0 빌드)

### §5.1 `agent-factory` skill (E2: Phase 0 build)

**위치**: `${BUILD_HOME}/.claude/skills/agent-factory/SKILL.md` + assets.

**역할**: 4 leaf agent (`q-comprehension`, `citation-gate`, `multi-verifier`, `recipient-formatter`)의 `*.md` 파일을 *템플릿 기반 결정적 생성*. 향후 Phase 1+ 5-recipient 확장 시에도 재사용.

**Input**: agent role spec YAML
```yaml
name: <agent-name>
role: <T2-A | T2-B | T4-A | T4-B>
v_n_targets: [V-3, V-5, ...]
model: opus | sonnet
tools: [Read, Grep, ...]
maxTurns: <int>
lane_isolation: true   # E10 always true
body_keywords: [<role-specific>]
```

**Output**: `${BUILD_HOME}/.claude/agents/<name>.md` + 자동 schema test entry in `tests/agents/test_<name>_schema.py`.

**TDD**: agent-factory 자체에 unit test ≥ 20 — 정해진 input → 정해진 output (결정성 확인) + 생성된 agent 파일이 §4.5 schema test PASS.

**Why Phase 0 (사용자 4축 매핑)**:
- (b) 수동 작성 4 agent는 스타일 drift → 데이터 처리 일관성 위험. Factory는 *결정성*.
- (d) 품질 우선 — *4번 다른 결과* 가능한 수동보다 1번 결정적인 factory가 품질 보장.

### §5.2 `fork-manager` skill (E2: Phase 0 build)

**위치**: `${BUILD_HOME}/.claude/skills/fork-manager/SKILL.md` + assets.

**역할**: 4 fork 라이프사이클 (F1~F4)의 *create → run → absorb → delete* 절차를 결정적으로 캡슐화. 격리 invariant 3-layer (E4 강화) 자동 강제:
1. `manifest.parent_sot_hash = SHA-256(state.yaml at fork-create)`
2. `fork-delete`시 `parent_sot_hash` 재계산해 *변경 없음* 확인 (있으면 audit "fork-corruption" + abort)
3. `lane_registry`에 fork-id 등록 → 충돌 0건 보장

**Input**: fork-spec YAML
```yaml
use_case: F1 | F2 | F3 | F4
snapshot_scope: [state.yaml, corpus_index, audit_jsonl]
runner: <function-name>
timeout: <int seconds, or null if Quality-Extended>
absorb_review_required: true   # always CCP-3 + PPC review
```

**Output**: fork lifecycle helper invoked by orchestrator + audit events `fork-created` / `fork-absorbed` / `fork-deleted`.

**TDD**: ≥ 30 unit + integration tests (snapshot identity / scratch isolation / absorption / corruption detection).

**Why Phase 0 (사용자 4축 매핑)**:
- (b) 4 fork lifecycle은 명백한 반복 — orchestrator inline 시 매번 다른 invariant 적용 위험.
- (d) 격리 검증을 *코드로 캡슐화*하면 6mo+ 유지보수 시에도 invariant drift 0건.

### §5.3 Phase 0 inherited skills (no new build)

| Skill | Source | Use site | Modification |
|---|---|---|---|
| `workflow-generator` | parent (frozen reference only) | not invoked by child runtime | none |
| `doctoral-writing` | parent (frozen) | Phase 2+ when answer requires scholarly tone | none |

### §5.4 Decision-locked deferrals (E2 변경)

| Skill | Status | Rebuild trigger |
|---|---|---|
| `subagent-creator` | Deferred (subsumed by `agent-factory`) | Phase 1+ 5-recipient extension |

> **★ 제1 목적 연결**: agent-factory + fork-manager는 *반복 패턴의 결정성 layer* — V-N 충족도가 코드 일관성으로 보호됨.
>
> **Local-Execution Invariant**: 모든 스킬은 SKILL.md + assets만 — 외부 호출 0건.
>
> **SOT/RLM Preservation**: 스킬은 SOT 직접 쓰기 권한 없음 — orchestrator 경유.

---

## §6. Hooks Specification (G-5 ≤3)

### §6.1 Hook installation (settings.json)

Replicates workflow.md L1386–1434 verbatim. Three unique scripts; `q1_dispatcher.py` carries 5+ `--event=` branches inside one file (G-5 ≤3 satisfied).

### §6.2 `q1_dispatcher.py` branch matrix (workflow.md L869–873 + L1441–1454 + E10·E11 강화)

| Event | Matcher / Condition | Function called | Origin | Contract |
|---|---|---|---|---|
| `--event=session_start` | always | `session_start_branch()` → 5+ sub-checks | child new + parent borrow | (a) K-11 V-K11-2·4·5 auto-checks; (b) L-4 PDF v2 detection 3-Tier; (c) V10-Audit-α single-user check; (d) **restore_context (RLM-L1 — E9)**; (e) longitudinal index integrity (RLM-L2 — E9); (f) **active_agents stale cleanup (E10)**; (g) Quality-Extended flag read (E12) |
| `--event=user_prompt` | always | `P1_payload_sanitizer()` → `update_user_prompt_log()` | child new + parent | anchor ② egress sanitize; if natural-language matches `^(질문|q:|question:)` → trigger Step 13 9-stage |
| `--event=post_tool_use` | tool ∈ {Bash, Read} | `output_secret_filter()` | parent (frozen) | 25+ secret patterns, 2-pass scan, exit 2 on hit |
| `--event=post_tool_use` | tool ∈ {Bash,Edit,Write,Read,Grep,Glob,Task,WebFetch,WebSearch} | `update_work_log()` | parent (frozen) | 9-tool work log |
| `--event=post_tool_use` | tool ∈ {Edit,Write} ∧ path ~ `outputs/answers/*\.md$` | `validate_citation_faithfulness()` | child new | NFR-1 fixed gate |
| `--event=post_tool_use` | tool ∈ {Edit,Write} ∧ path ~ `outputs/answers/*\.ko\.md$` | `validate_translation_verbatim_preservation()` | child new (N-Patch-4) | L1.1 algorithm 6-step |
| `--event=post_tool_use` | tool ∈ {Edit,Write} ∧ path ~ `${BUILD_HOME}/.claude/*` | `security_sensitive_file_guard()` | parent (frozen) | 12 patterns warning |
| `--event=post_tool_use` | tool ∈ {Edit,Write} ∧ **path NOT in active_agents[caller_id].lane_path** | `lane_isolation_violation()` | **child new (E10)** | exit 2 — agent attempted write outside own lane |
| `--event=post_tool_use` | tool ∈ {Edit,Write} ∧ path = `state.yaml` | `verify_orchestrator_caller()` | **child new (E10·E11 PPC-2)** | exit 2 if caller_id ≠ orchestrator |
| `--event=post_tool_use` | tool ∈ {Edit,Write} ∧ path ∈ {`audit.jsonl`, `assertions.jsonl`, `state.yaml`} ∪ {restricted narration fields} | `english_only_violation()` | **child new (E13·PPC-6)** | exit 2 if Hangul code-block (U+AC00–U+D7A3) detected in restricted fields and not in whitelist channel (`user_input_ko`, `outputs/fallback-messages.yaml` reference, `*.ko.md`, glossary Korean term, E6 Korean confirmation echo) |
| `--event=post_tool_use` | tool ∈ {TaskUpdate,Write} ∧ context = step exit (status transitioning to `completed`) | `translation_pair_missing()` | **child new (E14·PPC-7)** | exit 2 if any artifact under `outputs/<step-id>/*` lacks `<basename>.ko.md` companion OR `state.yaml.translation_pairs[step_id]` does not cover it OR `frozen_sha256` mismatch detected |
| `--event=pre_commit` (or pre-SOT-write proxy) | always (every commit-equivalent transition) | `change_intent_missing()` | **child new (E15·PPC-1 augmented)** | exit 2 if `audit.jsonl` lacks `change-intent` record matching current `change_id` (sha256 of changed files) OR record is missing required fields (`classification` ∈ {bugfix, refactor, perf, feature, docs}, `motivation`, `impact_set[]`, `ccp_classification` ∈ {ccp1, ccp2, ccp3}) OR `impact_set[]` does not enumerate sync-update targets from §22.4 ripple-map (E16 integration) |
| `--event=pre_commit` (or pre-SOT-write proxy) | always | `cross_section_ripple_lookup()` | **child new (E16)** | exit 2 if `audit.jsonl` lacks `cross-section-ripple-lookup` event for current `change_id` OR `missing[]` array non-empty (sync-update targets unverified) |
| `--event=post_tool_use` | tool ∈ {Edit,Write} ∧ path ~ `outputs/swarm-*/*\.md$` ∨ path ~ `forks/*/outputs/*\.md$` (post-absorption) | `ko_pair_helper_invocation_check()` | **child new (E23)** | exit 2 if `audit.jsonl` lacks `enforce_ko_pair_for_absorption` event for the absorbed artifact (single-helper bypass attempt) |
| `--event=post_tool_use` | tool ∈ {TaskUpdate,Write} ∧ context = step exit ∧ artifact_count(step) ≥ 4 OR cumulative_size_tokens(step) ≥ 30000 | `translator_swarm_decision_violation()` | **child new (E24·R18)** | exit 2 if `audit.jsonl` lacks `translator-swarm-decision` event for `step_id` with `mode_chosen=parallel` and `n_lanes>=min(artifact_count,8)` (sequential execution above threshold blocks PR; threshold computed deterministically from `outputs/<step-id>/*` enumeration) |
| `--event=post_tool_use` | tool ∈ {Edit,Write} ∧ path ~ `outputs/<step-id>/*\.md$` ∧ NOT path ~ `\.ko\.md$` | `translation_subtask_orphaned()` | **child new (E24·R18)** | exit 2 if `state.yaml.translation_subtasks[step_id][artifact_relpath]` row does not exist (per-artifact TaskCreate gate; orchestrator must `register_translation_subtask` BEFORE translator invocation) |
| `--event=post_tool_use` | tool ∈ {Edit,Write} ∧ path = `${BUILD_HOME}/translations/glossary.yaml` | `glossary_change_invalidate()` | **child new (E25·R19)** | exit 2 if (a) `glossary_version` field NOT bumped (monotonic +1 from prior commit) OR (b) `state.yaml.translation_pairs[*][*].glossary_version_at_translation` rows with version < new_version are NOT marked `stale=true` AND enqueued into `state.yaml.retranslation_queue[]` OR (c) audit `translation-pair-stale` events not emitted for affected pairs |
| `--event=post_tool_use` | tool ∈ {Edit,Write} ∧ path ~ `outputs/<step-id>/*\.ko\.md$` (after translator success + L1.1 PASS) | `semantic_score_below_threshold()` | **child new (E26·R20·PPC-1 augmented)** | exit 2 if `state.yaml.translation_pairs[step_id][artifact].semantic_score.combined_pass != true` (judge_score < 4 OR term_recall < 0.95). Co-fires with PPC-1 신성성 alarm (root attribution per §25.10 — PPC-1 priority highest). Quality-Extended Mode does not relax (E26 is structural correctness for PPC-1 measurable gate) |
| `--event=session_start` ∨ `--event=user_prompt` | request matches translator skill or `/translate*` command pattern | `translator_skill_bypass()` | **child new (E27)** | exit 2 if direct `@translator` sub-agent invocation detected outside `${BUILD_HOME}/.claude/skills/translator/SKILL.md` entry (skill must enforce §9.7 helper); allows `@translator` only when invoked transitively from §9.7 helper or from translator skill body |
| `--event=user_prompt` | user_prompt matches `^/(translate\|retranslate-step\|refresh-glossary)\b` | `translator_command_race()` | **child new (E28)** | exit 2 if `state.yaml.active_step.status == in_progress` AND command targets the same step (orchestrator lock contention); allows command only when (a) no step in_progress OR (b) command targets a completed step OR (c) Quality-Extended override with explicit user assertion |
| `--event=post_step` (orchestrator-emitted) | always (nightly cron equiv: every Step exit) | `llm_advisory_counter_review()` | **child new (E21)** | exit 2 if `audit.jsonl.llm_advisory_fail_no_block` cumulative count for any single PPC gate ≥ 5 since last reset, AND no `llm-advisory-review-resolved` event present (forces explicit human review before next Step entry) |
| `--event=audit_emit` (orchestrator-emitted) | audit `enforce-ko-pair-helper-enter` event present + 90s elapsed without matching `enforce-ko-pair-helper-exit` or `enforce-ko-pair-failure` | `translator_liveness_probe()` | **child new (E30-A — D-01)** | emit audit `translator-liveness-timeout` event (translator_agent_id, helper_call_id, timeout_s=90) + signal `translation_pairing()` caller to invoke partial_failure_recovery (T2 escape, max 2 retries with fresh translator_agent_id; both fail → T4 immediate via `T4-translator-die-after-2-retries`). Hook itself does NOT exit 2 — escape decision is in sub-routine D; hook is observability + audit trigger only |
| `--event=post_tool_use` | tool ∈ {Edit,Write} ∧ path ~ `state.yaml` ∧ field touched = `retranslation_queue[*]` | `retranslation_queue_lock_violation()` | **child new (E30-B — D-02)** | exit 2 if writer did NOT acquire `fcntl.flock(LOCK_EX)` on `${BUILD_HOME}/.claude/state.yaml.retranslation_queue.lock` BEFORE the write (verified by checking `audit.jsonl` tail for `queue-lock-acquired` event matching writer agent_id within 5s window). Race injection scenario test §15.3 row 47 must demonstrate divergent enqueue+drain produces lock contention error, never silent corruption |
| `--event=post_tool_use` | tool ∈ {Edit,Write} ∧ path ~ `outputs/<step-id>/*\.ko\.md$` ∧ context = post-parallel-translation (audit `translator-swarm-join` event present for this step_id with success_count == n_lanes) | `glossary_term_intra_step_inconsistency()` | **child new (E30-C — D-10·TP-16)** | exit 2 if `intra_step_glossary_consistency_check(step_id)` (§9.7 augmented helper) detects |distinct Korean translations per glossary key| > 1 across all artifacts in step. Co-fires with PPC-1 신성성 alarm (root attribution per §25.10 — terminology consistency은 V-N 신성성 부속). Triggers §12.1 T3 fallback (single-translator sequential retry on ALL artifacts in step). T3 failure → T4 immediate (`T4-glossary-term-inconsistency-unresolvable`). Quality-Extended Mode does NOT relax (E30-C is structural correctness for PPC-1 measurable gate) |
| `--event=user_prompt` | user_prompt matches `^/reset-llm-advisory-threshold\b` | `llm_advisory_reset_command_handler()` | **child new (E30-D — D-04)** | exit 0 (allow) if (a) `audit.jsonl` tail has `llm-advisory-counter-review-blocked` event within last 24h (i.e., reset command 호출 사유 명확) AND (b) user explicit assertion accompanies the command (`--user-asserted` flag or `assertions.jsonl` recent record `type: llm_advisory_reset_assertion`). On allow: orchestrator (1) updates `state.yaml.ppc_last_check.llm_advisory_review_reset_ts = now_iso8601()`; (2) resets per-gate counter to 0; (3) emits audit `llm-advisory-review-resolved` event (resets_counter=true); (4) unblocks next Step entry. On reject (no breach event OR no user assertion): exit 2 + audit `llm-advisory-reset-rejected` |
| `--event=post_tool_use` | tool ∈ {Bash, Edit, Write} ∧ context = python execution trace OR string operation ∧ caller = orchestrator narration construction OR exception handler OR audit_emit() argument | `exception_path_korean_scan()` | **child new (E30-E — D-06)** | exit 2 if Hangul codepoint (U+AC00–U+D7A3) detected in: (a) raise/except block string concatenation, (b) `audit_emit()` call argument construction (kwargs values), (c) f-string / format() output flowing to `audit.jsonl` rationale / WAL intent body / assertions.jsonl evidence body / state.yaml string fields (excluding `user_input_ko` whitelist), (d) debug message construction. Whitelist: (i) state.yaml `user_input_ko` field fetch, (ii) `outputs/fallback-messages.yaml` reference, (iii) `*.ko.md` write target. Detection mechanism: AST scan + runtime tracing on identified hot-path functions. R15 augmented scope SoT + ADR-44 |
| `--event=post_tool_use` | tool ∈ {Edit,Write} ∧ path ~ `\.claude/(hooks/scripts\|orchestrator-runbook\.md)` ∧ added/modified function calls `token_count(...)` | `parallel_mode_token_count_method()` | **child new (E30-F — D-07)** | exit 2 if `token_count` definition is anything other than `len(Path(p).read_bytes())` byte-count. AST scan rejects: (a) `import anthropic` or `from anthropic` followed by `count_tokens` call, (b) `import tiktoken` / `from tiktoken`, (c) `import sentencepiece`, (d) `requests.post(...)` to external token API, (e) free-form natural-language token estimation. cross-platform consistency test §15.3 row 52 must produce identical byte-count for same artifact bytes on macOS+Linux fixture |
| `--event=session_start` | always (during §23.3 crash recovery sequence step 3 — for each WAL intent without commit) | `wal_idempotent_replay()` | **child new (E30-G — D-09)** | exit 2 if recovery code path attempts to append orphan commit record WITHOUT first verifying `intent.state_hash_after == sha256(current_state.yaml content)`. Verified path: hash match → idempotent auto-replay (append commit record with `idempotent_replay=true` flag); hash mismatch → audit `wal-replay-hash-mismatch` + raise to user manual recovery (NO automatic commit append). Skipping the hash verification step is itself a violation (silent corruption risk). Test §15.3 row 55 must demonstrate state_hash mismatch correctly aborts replay |
| `--event=post_tool_use` | tool ∈ {Edit,Write} ∧ path ~ `${BUILD_HOME}/docs/architectural-decision-records.md` | `parent_adr_format_drift()` | **child new (E30-H — D-08)** | exit 2 if (a) ADR-01 through ADR-08 are NOT present as the first 8 entries in correct order in child file, OR (b) any of ADR-01~08 deviates from §18.2 7-field structure (Date · Status · Context · Options considered · Decision · Consequences · Related), OR (c) `Decision` text sha256 of any ADR-01~08 in child does NOT match parent verbatim per `parent_adr_sha256_manifest.yaml` (S0-prereq-B output). Validates §18.3.1 transcription protocol completion. PR rejected on any drift |
| `--event=pre_commit` | always (V-N reference modification context) | `vn_governance_violation()` | **child new (E31-B — C5-3)** | exit 2 if (a) V-N reference modification detected (V-1~V-10 keys touched in any of prd.md / workflow.md / workflow-coding.md / Appendix A.1·B.3·FR-13·§3.7·§11-⑧) AND `audit.jsonl` lacks `vn-change-user-assertion` event within last 1h, OR (b) `state.yaml.vn_governance_state.last_remap_status != 'success'` AND V-N reference being modified (verbatim 100% self-validation FAIL). Atomic re-mapping protocol enforced via §3.3 sub-routine E `vn_atomic_remap()` |
| `--event=pre_commit` | always (multi-anchor violation detection) | `anchor_priority_violation()` | **child new (E31-A — C5-7)** | exit 2 if (a) `ANCHOR_PRIORITY_ORDER` MappingProxyType mutated at runtime (immortal violation), OR (b) anchor 6 vs anchor 8 conflict resolved WITHOUT `anchor1-direct-invocation` audit event preceding the resolution. Conflict resolution path enforced via §1.3.2 `resolve_anchor_conflict()` deterministic resolver. AST literal scan via S33 `validate_anchor_priority.py` |
| `--event=post_step` (orchestrator-emitted) | always (every Step exit) | `phase0_outage_threshold_breach()` | **child new (E31-C — A5-1)** | exit 2 if (a) `state.yaml.phase0_outage_state.cumulative_outage_minutes_today >= 15` AND `state.yaml.workflow.current_phase == 0`, OR (b) single outage > 5min and audit `phase0-outage-single-threshold-breach` not emitted. Triggers Phase 3 평행 진입 자동 trigger proposal via §12.3 `T1bis-phase0-outage-phase3-trigger` Korean fixed message. Daily counter reset at 00:00 UTC. Quality-Extended Mode does NOT relax (E31-C is availability correctness for ★ V-9 즉답성) |
| `--event=pre_commit` | always (PR-equivalent change with new section header or new lock/ADR/invariant) | `cross_ref_matrix_completeness()` | **child new (E31-D — A5-5·W-4.3·W-4.4)** | exit 2 if 3-matrix consistency scan detects drift: (a) workflow-coding.md §22.4 ripple-map source row missing for new `## §N` section header, OR (b) prd.md Appendix A.1 V-N matrix lacks cross-ref for new FR/NFR/SC/CON, OR (c) prd.md Appendix B.1 final-research §N cross-ref lacks new entry. Nightly cron emits audit `cross-ref-matrix-stale` for soft-emit warning; PR-time hook is hard-block. `validate_cross_ref_matrix.py` (S33) shared scanner |
| `--event=post_tool_use` (or PR commit-equivalent) | always (body modification to prd.md or workflow-coding.md violating anchor 7) | `appendix_size_threshold_breach()` | **child new (E31-G — B5-5)** | exit 2 if `state.yaml.ppc_last_check.appendix_size_ratio_pct >= 75` (mandatory separation threshold). Soft-emit (no exit 2) at ratio_pct >= 50 (audit `appendix-size-warning`) and ratio_pct >= 60 (audit `appendix-size-split-recommended`). Body lines: prd.md §0~§11 / workflow-coding.md §0~§27. Appendix lines: prd.md Appendix A·B·C·D / workflow-coding.md §15·§17·§18·§22·§25 reflection logs. Nightly cron measures + emits |
| `--event=pre_commit` | always (anchor 8 invocation context — body modification violating anchor 7) | `anchor8_invocation_protocol_violation()` | **child new (E31-E·H — A5-6·C5-1)** | exit 2 if 5-step audit trail incomplete: (1) `anchor8-criteria-check` (criteria_matched: list with at least 1 from `ANCHOR8_INVOCATION_CRITERIA` frozenset), (2) `anchor1-direct-invocation`, (3) `anchor8-invocation` (justification, body_section_target), (4) `anchor8-scope-declaration` (anchor7_compliant_areas), (5) `anchor8-invocation-logged` (state.yaml.anchor8_invocation_log append). Skipping ANY of 5 events → exit 2. ANCHOR8_INVOCATION_CRITERIA frozenset literal AST scan + `audit.criteria_matched ⊆ ANCHOR8_INVOCATION_CRITERIA` runtime verification |
| `--event=post_tool_use` | tool ∈ {Edit,Write} ∧ path ~ `prompt/(prd|workflow-coding)\.md` ∧ context = appendix lifecycle layer transition | `appendix_rlm_rolling_violation()` | **child new (E31-I — C5-6)** | exit 2 if (a) round_count ≥ 5 reflection log present in active layer (verbatim 보존 형태) instead of archive layer (별도 문서 분리), OR (b) compressed layer entry contains full self-disclose instead of *권고·반영 매트릭스 집계 줄*만, OR (c) archive cross-ref missing in compressed layer summary. Round counter: `state.yaml.appendix_rlm_state.current_round_count` monotonic int. Active layer: latest 2 rounds verbatim. Compressed layer: 3+ rounds back as aggregation. Archive layer: ≥ 5 rounds back as `prompt/prd-archive/reflection-rounds-N-to-M.md` separate file with cross-ref preserved |
| `--event=post_step` (orchestrator-emitted) | always (SC-6.3 evaluation point) | `sc63_phase_violation()` | **child new (E31-F — B5-1)** | exit 2 if (a) `PHASE_DEPENDENT_SC_THRESHOLDS` MappingProxyType mutation detected (immortal violation), OR (b) Phase 0/1 evaluating face-③ (should be face-① + face-② only), OR (c) Phase 2+ skipping face-③ (must require all 3 faces). Phase transition trigger: on Phase 1→2, next SC-6.3 evaluation re-evaluates with face-③ added. AST literal scan via S33 `validate_sc63_phase_dependent.py` |
| `--event=stop` | always | `generate_context_summary()` | parent (frozen) | RLM-L1 incremental archive |
| `--event=stop` | operation mode + answer just emitted | trigger Step 16 longitudinal hook trio (T2-C) | child new | RLM-L2 background |
| `--event=session_end` | always | `save_context()` (sessionend trigger) | parent (frozen) | RLM-L1 full snapshot — `/clear` |
| (PreCompact) | always | `save_context()` (precompact trigger) | parent (frozen) | RLM-L1 pre-compact snapshot |

### §6.3 stdin/stdout JSON contract

```python
# Input on stdin (Claude Code hook protocol)
{
  "session_id": "<str>",
  "transcript_path": "<str>",
  "tool_name": "<str>",            # post_tool_use only
  "tool_input": { ... },
  "tool_response": { ... },        # post_tool_use only
  "user_prompt": "<str>",          # user_prompt only
  "caller_agent_id": "<uuid>"      # E10 — who is making this tool call
}

# Output: exit 0 (allow) | 2 (block)
# Block message format (Korean — anchor ④):
{
  "decision": "block",
  "reason": "<Korean non-tech message>",
  "audit_event": "<event-name>"
}
```

### §6.4 Hook script TDD

| Script | Test count target | Critical scenarios |
|---|---|---|
| `q1_dispatcher.py` | ≥ 60 (10–15 per branch + new lane_isolation/orchestrator_verify branches) | Each branch fires correctly; non-matching events return exit 0 silently; lane isolation violation → exit 2 |
| `validate_citation_faithfulness.py` | ≥ 30 | Levenshtein boundary; NFC; multi-citation; empty array |
| `validate_translation_verbatim_preservation.py` | ≥ 30 | All N hashes match; one mismatch fail; banner missing fail; non-Korean = not-applicable |
| `lane_isolation_violation.py` (E10 신규) | ≥ 20 | active_agents lookup hit/miss; orchestrator exempt; path prefix validation |
| `verify_orchestrator_caller.py` (E10·PPC-2) | ≥ 15 | orchestrator caller_id pass; sub-agent caller_id block |
| `english_only_violation.py` (E13·PPC-6 신규) | ≥ 18 | Hangul codepoint scan in restricted fields → exit 2; whitelist channels (user_input_ko / fallback-messages.yaml reference / *.ko.md / glossary Korean term / E6 confirmation echo) → exit 0; sandwich pattern (English paraphrase + user_input_ko original) → exit 0; SOT/audit/WAL/assertions 한글 1자 발견 시 차단 |
| `translation_pair_missing.py` (E14·PPC-7 신규) | ≥ 20 | step exit context detection; artifact enumeration under `outputs/<step-id>/*`; `*.ko.md` existence check; `state.yaml.translation_pairs[step_id]` coverage match; `frozen_sha256` recompute and compare; missing pair / mismatched hash / l11_pass=false → exit 2 |
| Parent borrowed | inherits parent's existing tests | re-run after copy |

> **★ 제1 목적 연결**: lane_isolation + orchestrator_verify hook은 SOT 단독 쓰기 + ★ 신성성 보존의 *런타임 강제 layer*.
>
> **Local-Execution Invariant**: 모든 hook은 stdin/stdout만.
>
> **SOT/RLM Preservation**: SOT 쓰기 시도가 orchestrator가 아닌 caller에서 오면 hook이 즉시 차단.

### §6.5 q1_dispatcher branch priority + short-circuit semantics (E19 신설)

> **시니어 아키텍트 30년차 관점 (E19)**: PostToolUse 한 event에 8+ branches sequential 호출 시, 어느 branch가 먼저 `exit 2`를 발하면 후속 branch 미실행 → *다른 violation 검출 누락*. branch *우선순위·short-circuit semantics*를 명시적으로 박제하지 않으면 "어느 게이트가 무엇을 missed했는지" 추적 불가.

#### §6.5.1 Branch partial-order (PostToolUse)

> **원칙**: *치명도 우선 → 보안 → 격리 → 콘텐츠 → 추적*. exit 2를 일찍 발할수록 *더 위험한* 위반이어야 한다 (실패 trapping 비용 최소화).

| 우선순위 (실행 순서) | Branch | 사유 |
|---|---|---|
| **P0** | `output_secret_filter` | anchor ② 외부 송출 차단 — secret 출력은 *모든 다른 게이트보다 우선 차단* |
| **P1** | `verify_orchestrator_caller` | SOT 단독 쓰기 침범은 *복구 불가능 손상* 위험 |
| **P2** | `lane_isolation_violation` | 다른 agent의 lane 침범은 *isolation 무결성* 위협 |
| **P3** | `english_only_violation` (E13/PPC-6) | internal narration 한국어 누설은 *데이터 오염* — 누적 시 PPC-1 신성성 침범 가능 |
| **P4** | `validate_citation_faithfulness` | NFR-1 fixed gate — 답변 무결성 |
| **P5** | `validate_translation_verbatim_preservation` | L1.1 — 영-한 손실 0% |
| **P6** | `translation_pair_missing` (E14/PPC-7) | step exit 시점 게이트 |
| **P7** | `ko_pair_helper_invocation_check` (E23) | swarm/fork 흡수 시 helper 우회 검출 |
| **P7.1** | `semantic_score_below_threshold` (E26·PPC-1 augmented) | L1.1 PASS 후 의미 보존 게이트 — combined_pass=false 시 PPC-1 신성성 alarm co-fire (root attribution per §25.10) |
| **P7.2** | `translator_swarm_decision_violation` (E24) | step exit 시점 — threshold 위반 시 throughput 결손 → cascading T4 위험 |
| **P7.3** | `translation_subtask_orphaned` (E24) | 번역 시작 전 TaskCreate 가시화 누락 |
| **P7.4** | `glossary_change_invalidate` (E25) | glossary edit 시 stale 표시·queue enqueue 누락 |
| **P7.5** | `translator_skill_bypass` (E27) | 외부 ad-hoc 번역 helper 우회 |
| **P7.6** | `translator_command_race` (E28) | operator command race 조건 |
| **P7.7** | `retranslation_queue_lock_violation` (E30-B / D-02) | retranslation_queue 다중 writer race — fcntl.flock 미획득 시 silent corruption 위험 |
| **P7.8** | `glossary_term_intra_step_inconsistency` (E30-C / D-10 / TP-16) | parallel lane 간 동의어 분산 — PPC-1 신성성 부속 invariant |
| **P7.9** | `wal_idempotent_replay` (E30-G / D-09) | WAL partial-write 후 hash 검증 없이 replay 시도 — 상태 일관성 위협 |
| **P7.10** | `parent_adr_format_drift` (E30-H / D-08) | child ADR-01~08 verbatim transcription 위반 — ADR drift |
| **P7.11** | `parallel_mode_token_count_method` (E30-F / D-07) | token_count가 외부 API 의존 — cross-platform 비결정성 |
| **P7.12** | `exception_path_korean_scan` (E30-E / D-06) | exception path Korean leak — PPC-6 sub-gate 강화 |
| **P7.13** | `llm_advisory_reset_command_handler` (E30-D / D-04) | reset command 자격 검증 (exit 0 = allow, exit 2 = reject) — Soft-block class |
| **P7.14** | `translator_liveness_probe` (E30-A / D-01) | observability + audit trigger only — block 아님 (Soft-emit class) |
| **P7.20** | `vn_governance_violation` (E31-B / C5-3) | V-N 분해 변경 시 atomic re-mapping + verbatim 100% 자기 검증 — silent V-N 신성성 drift 위험 |
| **P7.21** | `anchor_priority_violation` (E31-A / C5-7) | anchor 우선순위 매트릭스 immortal violation OR anchor 6+8 충돌 시 anchor ① 직접 호출 누락 — 자의 결정 silent regression 위험 |
| **P7.22** | `phase0_outage_threshold_breach` (E31-C / A5-1) | Phase 0 Anthropic API 누적 outage ≥ 15분/일 도달 — Phase 3 평행 진입 자동 트리거 (Soft-block class) |
| **P7.23** | `cross_ref_matrix_completeness` (E31-D / A5-5) | Appendix A.1·B.1·workflow-coding §22.4 3-matrix consistency drift — 신규 박제 cross-ref 누락 silent regression |
| **P7.24** | `appendix_size_threshold_breach` (E31-G / B5-5) | 부록/본문 ratio ≥ 75% mandatory separation — 50/60% Soft-emit warning, 75% Hard exit 2 |
| **P7.25** | `anchor8_invocation_protocol_violation` (E31-E·H / A5-6·C5-1) | anchor 8 5단계 protocol audit trail 누락 OR criteria_matched ⊄ ANCHOR8_INVOCATION_CRITERIA frozenset — 자의 본문 박제 차단 |
| **P7.26** | `appendix_rlm_rolling_violation` (E31-I / C5-6) | 활성/압축/archive 3-tier layer 위반 — 5+ round 전 verbatim 잔존 또는 archive 미분리 — RLM 본질 부록 미적용 |
| **P7.27** | `sc63_phase_violation` (E31-F / B5-1) | PHASE_DEPENDENT_SC_THRESHOLDS MappingProxyType 위반 OR Phase 0/1 face-③ 적용 OR Phase 2+ face-③ 누락 (Soft-block class) |
| **P8** | `security_sensitive_file_guard` | 경고 (warning) only — block 아님 |
| **P9** | `update_work_log` | 추적 (audit) only — block 아님 |

#### §6.5.2 Short-circuit semantics

| Mode | 동작 | 적용 branch |
|---|---|---|
| **Hard short-circuit (exit 2 → 후속 중단 + audit 기록)** | 첫 P0~P7.12 / P7.20·21·23·24·25·26 위반 발견 시 즉시 exit 2; 후속 branch 미실행. **단, audit.jsonl에 `short_circuit_skipped[]` 배열 박제 — 검출 *못한* gate 명시** | P0~P7.12, P7.20·21·23·24·25·26 |
| **Soft-block (자격 검증 — exit 0 OR exit 2 결정)** | reset command 등 사용자 의도 검증 — 자격 충족 시 exit 0 + audit `*-resolved`; 미충족 시 exit 2 + audit `*-rejected` | P7.13, P7.22, P7.27 |
| **Soft-emit (observability — exit 0 + audit only)** | event detection + audit trigger; block 권한 없음. 결정은 sub-routine 또는 orchestrator caller에 위임 | P7.14 |
| **Soft (warning + 계속)** | exit 0 + audit warning record. 후속 branch 모두 실행 | P8~P9 |

#### §6.5.3 Short-circuit audit schema

```json
{
  "event": "post-tool-use-dispatch",
  "ts": "...",
  "tool": "Edit | Write | Bash | ...",
  "branches_executed": ["P0", "P1", "P2"],
  "short_circuited_at": "P2",
  "short_circuit_skipped": ["P3", "P4", "P5", "P6", "P7"],
  "violation": "lane-isolation-violation",
  "exit_code": 2
}
```

#### §6.5.4 Redundancy for critical gates

| Critical gate | Primary branch | Redundancy |
|---|---|---|
| `verify_orchestrator_caller` (P1) | PostToolUse | + pre-commit hook 재호출 (E15 hook 내부에 포함) |
| `english_only_violation` (P3) | PostToolUse | + nightly full-scan (`audit.jsonl` 전체 Hangul scan) + **`exception_path_korean_scan` (P7.12 — E30-E)** for exception/narration path coverage |
| `translation_pair_missing` (P6) | PostToolUse | + Step exit orchestrator R16 inline check (§9.4) |
| `retranslation_queue_lock_violation` (P7.7 — E30-B) | PostToolUse | + sub-routine D `drain_retranslation_queue` runtime fcntl.flock acquisition + `glossary_change_invalidate` hook enqueue path lock acquisition (양쪽 모두 of lock) |
| `glossary_term_intra_step_inconsistency` (P7.8 — E30-C) | PostToolUse | + sub-routine D `intra_step_glossary_consistency_check()` post-parallel inline + nightly cross-step consistency cron (audit `glossary-cross-step-divergence`) |
| `wal_idempotent_replay` (P7.9 — E30-G) | session_start | + §23.3 inline state_hash verification pre-commit |
| `parent_adr_format_drift` (P7.10 — E30-H) | PostToolUse | + S0-prereq-B inline transcription validator + nightly ADR-01~08 sha256 manifest check |

> **★ 제1 목적 연결**: 우선순위 명시는 *어느 violation이 더 치명적인가*에 대한 *결정성 답변* — V-1~V-10 보호의 정확도 향상.
>
> **Local-Execution Invariant**: 모든 branch는 stdin/stdout만. 우선순위는 dispatcher 정적 코드에 박제.
>
> **SOT/RLM Preservation**: short-circuit으로 skip된 게이트의 *fail-open* 위험을 audit `short_circuit_skipped[]`로 박제 — silent miss 0건.

#### §6.5.5 신규 branch 추가 protocol (E19)

신규 branch 추가 시 의무:
1. `§6.5.1` 표에 우선순위 ID(P0~P9 또는 신규) 명시 + 사유 (치명도·보안·격리·콘텐츠·추적 중 분류)
2. `§6.5.2` short-circuit mode (Hard / Soft) 명시
3. ADR 신설 (우선순위 결정 사유)
4. `§22.4` ripple-map에 §6.5 → 신규 branch test row 박제
5. 우선순위·short-circuit 미명시 PR → `validate_dispatcher_priority_declared.py` (S17.8) 검증으로 거부

#### §6.5.6 Python Hardcode invariants (E29 신설 — 사용자 새 절대 기준 m 박제)

> **시니어 아키텍트 30년차 관점 (E29)**: §6.5.1 우선순위 표는 *런타임 동작*을 결정하는 SoT. 본 표가 dict로 박제되면 iteration order가 Python 버전 의존이 되거나 LLM이 임의 재정렬 가능. *Python tuple immortal*만이 결정성 보장.

| 항목 | 강제 사항 | 검증 |
|---|---|---|
| `DISPATCHER_PRIORITY` | `q1_dispatcher.py` 모듈 scope에 `DISPATCHER_PRIORITY: tuple[BranchSpec, ...] = (...)` immortal tuple. List·dict 박제 시 build fail | `validate_python_hardcode.py` (S33) AST scan |
| Iteration | `for branch in DISPATCHER_PRIORITY:` 순서 그대로 sequential 호출. `sorted()`·`reversed()`·`random.shuffle()` 0건 | S17.10 dispatcher_priority_validator |
| Branch matcher | `tool ∈ {"Edit","Write"}` 형태 frozenset 비교. LLM "looks like Edit-like operation" 0건 | AST scan: frozenset literal only |
| Path matcher | `re.fullmatch(pattern, str(path))` (정적 정규식). LLM "path semantically matches" 0건 | AST scan: re module only |
| Exit code | `sys.exit(2)` for Hard, `sys.exit(0)` for Soft. LLM 호출이 `sys.exit()` 발화하는 path 0건 | seam separation test (§22.5 advisory tracking) |
| `short_circuit_skipped[]` 박제 | 결정론 — exit 2 시점 이후 P-list 슬라이스로 산출 (`DISPATCHER_PRIORITY[fired_idx+1:]`) | §6.5.3 schema verification + S17.10 |
| **(E30-B 신규)** `fcntl.flock` literal usage | `glossary_change_invalidate`·`drain_retranslation_queue` 함수에 `fcntl.flock(fd, fcntl.LOCK_EX)` AST node 존재 의무. 외부 lock 라이브러리 import 0건 (Redis lock·lockfile 등) | S33 AST scan + §15.3 row 47 |
| **(E30-C 신규)** intra-step glossary consistency check | `intra_step_glossary_consistency_check()` 함수가 deterministic Python `set` operations만 사용 — LLM "are these synonymous" judgment 0건. 비교 결과는 `set(translations).__len__() > 1` boolean | AST scan: set / dict / collections.defaultdict only |
| **(E30-D 신규)** reset command handler | `llm_advisory_reset_command_handler()` 함수가 user assertion 검증 시 `assertions.jsonl` deterministic record search 사용 — LLM "user seems to want reset" 0건. assertion 형식 frozenset literal 비교 | AST scan + §15.3 row 49 |
| **(E30-F 신규)** token_count byte-based | `token_count(p)` 정의는 `return len(Path(p).read_bytes())` 단일 expression — 외부 token API import AST node 0건 | AST scan + §15.3 row 52 cross-platform consistency test |
| **(E30-G 신규)** WAL state_hash compute | `_recover_orphan_intent()` 함수가 `hashlib.sha256(current_state_bytes).hexdigest()` literal 사용 — LLM "states look equal" 0건 | AST scan + §15.3 row 55 |
| **(E30-A 신규)** translator_liveness_check polling | `time.sleep(1.0)` + `time.time()` polling loop — `asyncio` / `threading.Event` 의존 0건 (단일 thread orchestrator 정합) | AST scan: time module only |

---

## §7. Slash Commands Specification (G-6 ≤3)

| Command | File | Trigger phase | Input | Output |
|---|---|---|---|---|
| `/build-prd` | `${BUILD_HOME}/.claude/commands/build-prd.md` | Phase 1·2·3 자동 진행 (BM8-α) | none (or `--start-from=<step>`) | TaskCreate cascade for Steps 1→18 |
| `/proceed-planning` | `${BUILD_HOME}/.claude/commands/proceed-planning.md` | Phase 1 → Phase 2 | none | Phase 1 Exit Gate verification |
| `/inspector-demo` | `${BUILD_HOME}/.claude/commands/inspector-demo.md` | Phase 1+ | `<answer-id>` | Inspector swarm (S18) inside Fork F4 |

### §7.1 Slash command file skeleton

```markdown
---
description: "Phase 1·2·3 자동 진행 트리거 (BM8-α slash alias)"
allowed-tools: ["Task", "TaskCreate", "TaskUpdate", "Read", "Write", "Edit", "Bash"]
argument-hint: "(optional) --start-from=<step-id>"
---

# /build-prd

Trigger orchestrator main loop from Step 1.
Pre-checks:
  · BUILD_HOME exists and is current cwd (D1-3).
  · state.yaml present, parseable, with version field (E10).
  · ★ user assertions present in assertions.jsonl OR Step 2 not yet completed.
  · 평가 기준 3개 파일 (code-convention.md / ADR / code-quality-guide.md) 모두 존재 (E8 격상).
  · PPC-1~5 (E11) self-check PASS.
On precheck fail → emit Korean non-tech message + exit.
```

> **★ 제1 목적 연결**: `/build-prd`는 사용자 자연어 1회 입력 — V-9 즉답성 입구.
>
> **Local-Execution Invariant**: 모든 슬래시 명령은 자식 로컬 (E5).
>
> **SOT/RLM Preservation**: 슬래시는 orchestrator만 호출.

---

## §8. Task Verification

### §8.1 Per-Step Verification block contract

```python
class StepVerification:
    structural: bool
    functional: bool
    data: bool
    pipeline: bool

    def assert_all_pass(self, step_outputs):
        for k in ['structural', 'functional', 'data', 'pipeline']:
            if not getattr(self, k):
                raise VerificationFailed(step=step_id, layer=k)
```

### §8.2 4-layer answer release gate (Step 14)

| Layer | Implementation | Determinism | FAIL action |
|---|---|---|---|
| L0 Anti-Skip | file size ≥ 100 bytes | 100% | abstain |
| L1 Verbatim | `validate_citation_faithfulness.py` Levenshtein/NFC ≥ user threshold | 100% | release blocked |
| L1.1 Multilingual | `validate_translation_verbatim_preservation.py` SHA-256 1:1 + banner verbatim | 100% | retranslate queued |
| L1.5 pACS | `validate_pacs.py` F/C/L self-rate min ≥ phase threshold | LLM | escalate to L2 |
| L2 Adversarial | `@reviewer` (Phase 0) ± `@fact-checker` (Phase 1+) | LLM | calibration failure → user escalation |

### §8.3 Self-audit 3-tier (every release event)

| Tier | What it checks | Output |
|---|---|---|
| Tier-1 Coverage | requirement / anchor / Verification block all mapped | omissions list |
| Tier-2 Structural | where will this break first under real load | top-N risks |
| Tier-3 Philosophical | anchor ① ★ sanctity preserved; SOT pattern intact; **RLM dual-layer active (E9)**; **PPC-1~5 PASS (E11)** | evidence-based PASS/FAIL |

> **★ 제1 목적 연결**: 4계층 + 3-tier가 V-5·V-6·V-7·V-8 신성성의 release 직전 마지막 방어선.
>
> **Local-Execution Invariant**: 모든 verification은 로컬. WebSearch는 Phase 1+ `@fact-checker`만.
>
> **SOT/RLM Preservation**: verification 결과는 `gates_pass:` frontmatter + audit log inspector(S18) 재현 가능.

---

## §9. Translation & L1.1 Multilingual Gate

### §9.1 `@translator` invocation contract (E14 강화 — 7-step deterministic protocol)

> **E14 변경**: 기존 3-step Pre-write 패턴은 immortal 보존하되, *모든 Step의 모든 산출물*에 대해 호출되도록 R8 강화 + Step 0 (English original freeze) + Step 4 (per-step pair coverage check) 신설.

```
For EVERY output artifact of EVERY Step (E14 — not only those marked Translation: in workflow.md):

  0. NEW (E14 — English original freeze):
     · `chmod 0444 <artifact>` (read-only — translator·subsequent agents cannot mutate)
     · `frozen_sha256 = sha256(<artifact>.read_bytes())`
     · Stored under state.yaml.translation_pairs[<step-id>][<artifact>].frozen_sha256

  1. Orchestrator reads English source (read-only).

  2. Orchestrator invokes @translator with strict prompt (workflow.md L1074 verbatim — immortal):
     "Preserve EVERY English verbatim citation block as-is. Do NOT translate English citations.
      Mark Korean translation with [KO: ...] and keep English verbatim text unchanged inside code blocks.
      The system will verify 1:1 SHA-256 match."
     With E10 lane: agent_id = uuid4(); lane_path = outputs/<agent-id>/; translator writes ONLY to lane.

  3. @translator writes to `<artifact>.ko.md.tmp` inside its agent lane (Pre-write pattern).

  4. PostToolUse hook fires `validate_translation_verbatim_preservation.py` (L1.1 algorithm — §9.2).

  5. On L1.1 pass → atomic mv .tmp → .ko.md (companion next to frozen English original).
     On L1.1 fail → .tmp deleted, audit "translation-failed", §12.1 T4 immediate (R8 enhanced).

  6. NEW (E14 — pair record):
     state.yaml.translation_pairs[<step-id>][<artifact>] = {
        ko_path, l11_pass=true, frozen_sha256, translator_agent_id, ts
     } via orchestrator CAS write (single-writer preserved — PPC-2).

  7. NEW (E14 — Step exit gate):
     At Step exit, `per_step_translation_pair_check(<step-id>)` (§9.4) verifies all artifacts
     under outputs/<step-id>/* have entries with l11_pass=true and frozen_sha256 unchanged.
     Mismatch → block CAS write of step.completion_delta + T4 abstain.
```

> **YAML/JSON artifacts**: workflow.md L1074 prompt is augmented for non-Markdown sources — translator preserves
> structural keys verbatim (English keys never translated; only string-value content translated). Schema-key
> integrity verified by L1.1 step 6 (deterministic schema diff = 0 nodes).

### §9.2 L1.1 algorithm (6 steps — workflow.md L1067–1072 verbatim)

```python
def validate_translation_verbatim_preservation(answer_md_path, ko_tmp_path):
    citations = parse_frontmatter_citations(answer_md_path)
    N = len(citations)
    assert ko_tmp_path.endswith('.ko.md.tmp')
    english_blocks = extract_english_blocks(ko_tmp_path)
    matches = []
    for c, b in pair_in_order(citations, english_blocks):
        if sha256(b) == c.verbatim_hash or levenshtein(normalize(b), normalize(c.verbatim_text)) >= 0.99:
            matches.append(True)
        else:
            matches.append(False)
    if all(matches) and len(matches) == N:
        os.rename(ko_tmp_path, ko_tmp_path[:-4])
        emit_gate_result('pass', citation_loss_count=0)
        return 0
    os.unlink(ko_tmp_path)
    audit_emit('translation-failed', missing=sum(1 for m in matches if not m))
    queue_retranslation(answer_md_path)
    return 2
```

### §9.3 Banner verbatim check

First line of `<question-id>.ko.md` MUST equal:
> `본 답변은 영어 원본의 한국어 번역본입니다. 모든 영어 verbatim 인용은 원문 보존되었으며, 의역되지 않았습니다.`

Any deviation → L1.1 FAIL.

### §9.4 `per_step_translation_pair_check` algorithm (E14 신규 — deterministic Step exit gate)

```python
def per_step_translation_pair_check(step_id: str) -> bool:
    """
    Invoked by orchestrator at Step exit (R16) before TaskUpdate(completed) and CAS write of
    step.completion_delta. Verifies that EVERY output artifact under outputs/<step-id>/* has:
      (a) a *.ko.md companion present on disk
      (b) a state.yaml.translation_pairs[step_id] entry with l11_pass=true
      (c) frozen_sha256 unchanged since the freeze step (artifact integrity preserved)
    Any miss → §12.1 T4 immediate (R8 enhanced precedence — bypasses T1·T2·T3).
    """
    step_outputs_dir = Path(f"{BUILD_HOME}/outputs/{step_id}/")
    artifacts = sorted(
        p for p in step_outputs_dir.rglob("*")
        if p.is_file()
        and p.suffix in {".md", ".yaml", ".json"}
        and not p.name.endswith(".ko.md")
        and not p.name.endswith(".ko.md.tmp")
    )

    pairs = state["translation_pairs"].get(step_id, {})
    misses = []
    for artifact in artifacts:
        rel = str(artifact.relative_to(BUILD_HOME))
        if rel not in pairs:
            misses.append(("no_pair_record", rel)); continue
        p = pairs[rel]
        if not Path(BUILD_HOME / p["ko_path"]).exists():
            misses.append(("ko_md_absent", rel)); continue
        if not p.get("l11_pass", False):
            misses.append(("l11_fail", rel)); continue
        if sha256(artifact.read_bytes()) != p["frozen_sha256"]:
            misses.append(("frozen_sha256_mismatch", rel))                    # PPC-1 신성성 alarm
            audit_emit("english-original-tampered", artifact=rel)

    if misses:
        audit_emit("translation-pair-missing", step_id=step_id, misses=misses)
        emit_t4_fallback("T4-translation-pair-missing", details=misses)        # §12.3 fixed table
        raise TranslationPairMissingError(step_id, misses)
    return True
```

Trigger sites:
- Orchestrator R16 at every Step exit (R16 — see §3.2)
- `q1_dispatcher.py` PostToolUse `translation_pair_missing()` row (§6.2) at TaskUpdate→completed transitions

### §9.5 Frozen English original invariant (E14 신규)

| Step | Action | Mechanism |
|---|---|---|
| Freeze | At translator invocation entry, `chmod 0444 <artifact>` + record `frozen_sha256` | OS file mode + SHA-256 in state.yaml.translation_pairs |
| Verify on read | All downstream agents/tests read frozen artifact only | path mode 0444 — write attempt yields PermissionError |
| Verify on Step exit | per_step_translation_pair_check recomputes SHA-256 vs `frozen_sha256` | mismatch → PPC-1 신성성 alarm + T4 |
| Unfreeze | Never (artifact remains 0444 for the lifetime of `${BUILD_HOME}`) | invariant: English originals are immortal once produced |

> **Why invariant**: E14 demands per-Step Korean pair, but pair has meaning only if English original is *the same one* the user-facing answer cites. Frozen mode prevents accidental rewrites that would orphan citations from their `frozen_sha256` checksum and weaken V-5/V-6/V-7 신성성.

> **★ 제1 목적 연결**: L1.1 + per-step pair check + frozen_sha256 셋이 합쳐져 영-한 번역 시 V-5 신성성 손실 0% 강제 + 영어 원본 사후 변조 0% + 모든 Step 산출물 한-영 쌍 100% 보장.
>
> **Local-Execution Invariant**: @translator는 부모 차용 frozen agent (E14b — S4 realpath copy + S6 glossary realpath copy).
>
> **SOT/RLM Preservation**: 번역 산출은 별도 `.ko.md` 파일 (영어 원본 0444 frozen). state.yaml.translation_pairs 갱신은 orchestrator 단독 CAS — PPC-2 single-writer 보존.

### §9.6 Translation Pairing Policy SoT (E20 신설 — 분산 박제 단일화)

> **시니어 아키텍트 30년차 관점 (E20)**: E14 정책은 §9.1·§9.4·§9.5·R8·R16·§13.2·§10.1·§11.4 I-4·§25.6-ter·ADR-22 *10곳*에 분산 박제. 정책 변경 시 누락 1곳 = 일관성 붕괴. 본 §9.6이 *유일한 SoT* — 다른 9곳은 reference만.

#### §9.6.1 Policy invariants (E14 entire — 본 표가 SoT)

| ID | Invariant | 적용 범위 |
|---|---|---|
| **TP-1** | Every output artifact under `${BUILD_HOME}/outputs/<step-id>/*` MUST have a `<basename>.ko.md` companion | 모든 Step (1~18) |
| **TP-2** | English original frozen via `chmod 0444` + `frozen_sha256` BEFORE `@translator` invocation | TP-1 적용 모든 artifact |
| **TP-3** | Translator output MUST pass L1.1 (verbatim block preservation, banner verbatim) | TP-1 적용 모든 artifact |
| **TP-4** | `state.yaml.translation_pairs[step_id][artifact_relpath]` record present with `{ko_path, l11_pass, frozen_sha256, translator_agent_id, ts}` | TP-1 적용 모든 artifact |
| **TP-5** | Step exit blocked if any TP-1~4 missing for any artifact in that Step | every Step exit |
| **TP-6** | Swarm absorb (§10.1) — member outputs treated as Step artifacts; ko-pair enforced via §9.7 | every swarm |
| **TP-7** | Fork absorb (§11.4 I-4) — fork outputs treated as Step artifacts; ko-pair enforced via §9.7; fork_delete blocked until ko-pair recorded | every fork (F1/F2/F3/F4) |
| **TP-8** | `frozen_sha256` mismatch at any post-freeze read → PPC-1 신성성 alarm + T4 (E14 + PPC-1 cross-fire) | every artifact lifecycle |
| **TP-9** | Translator source = parent realpath copy (E14b — S4·S6); 외부 호출 0건 | every translator invocation |
| **TP-10** | Quality-Extended Mode does NOT relax TP-1~9 (E14 is structural correctness, not timeout) | always |
| **TP-11 (E24 신설)** | Translator-Swarm Decision: artifact_count(step) ≥ 4 OR cumulative_size_tokens(step) ≥ 30000 → §9.7 helper invoked in `parallel=True` mode with N lanes (N = min(artifact_count, 8) per G-4 ceiling). Else sequential. Decision rationale → audit `translator-swarm-decision`. Per-artifact `TaskCreate(translation_subtask)` + `state.yaml.translation_subtasks[step_id][artifact]` row MANDATORY BEFORE translator invocation. Sequential execution above threshold → `translator_swarm_decision_violation` exit 2. Subtask row missing → `translation_subtask_orphaned` exit 2. | every Step + every absorption (swarm/fork) |
| **TP-12 (E25 신설)** | Glossary Versioning: `translations/glossary.yaml` MUST carry top-level `glossary_version` monotonic counter; bump (+1) MANDATORY on any term add/remove/edit. `state.yaml.translation_pairs[step_id][artifact].glossary_version_at_translation` populated at pair creation. On glossary edit, every prior pair with `glossary_version_at_translation < new_version` → `stale=true` + enqueued into `state.yaml.retranslation_queue[]`. Queue drained at next Step entry by orchestrator (R19) before R2 Pre-processing; queue drain during step in_progress deferred to step exit (no race with sub-routine D). Missing version bump or missing stale enqueue → `glossary_change_invalidate` exit 2. | every glossary edit + every pair creation |
| **TP-13 (E26 신설)** | Semantic Preservation Verifier (combined gate): after L1.1 PASS and BEFORE `record_translation_pair`, invoke `semantic_preservation_verify(en_path, ko_path)` (§9.8). Combined `combined_pass = (judge_score >= 4 of 5) AND (term_recall >= 0.95)`. Judge = `@semantic-judge` sub-agent; invoked N=3 with median aggregation (variance > 1 → `llm_advisory_fail_no_block` counter increments, §22.5). Term recall = deterministic ratio of glossary English keys present in en_path whose mapped Korean term appears in ko_path. `combined_pass=false` → `semantic_score_below_threshold` exit 2 + PPC-1 신성성 alarm co-fire (root attribution per §25.10 — PPC-1 priority). `state.yaml.translation_pairs[step_id][artifact].semantic_score = {judge_score, judge_scores_raw, term_recall, combined_pass}` populated. Quality-Extended Mode does NOT relax (E26 is structural correctness for PPC-1 measurable gate). | every successful L1.1 PASS — TP-3 successor |
| **TP-14 (E27·E28 신설)** | Operator Entry Singleton: workflow-external translation requests enter via `.claude/skills/translator/SKILL.md` ONLY (E27). Operator slash commands `/translate`·`/retranslate-step`·`/refresh-glossary` are placeholder for child build S35·S36 (E28); when implemented, MUST trigger orchestrator via TaskCreate (no direct SOT write); MUST honor orchestrator lock — if `state.yaml.active_step.status == in_progress` AND command targets the same step → `translator_command_race` exit 2. Direct `@translator` sub-agent invocation outside §9.7 helper or skill body → `translator_skill_bypass` exit 2. Skill body itself MUST call §9.7 helper (no bypass). | every external/operator translation request |
| **TP-15 (E29 신설)** | Python Hardcode Mandate for TP-1~14 enactment: TP-1~14의 모든 결정론 단계(artifact 열거, frozen_sha256 계산·비교, L1.1 hash 비교, glossary_version 비교, term_recall 산출, partition 결정, threshold 비교, queue drain, schema 검증)는 Python stdlib(uuid·hashlib·pathlib·os·json·yaml·statistics·re·enum)로만 구현. LLM 휴리스틱 0건. `TP_TABLE: MappingProxyType` immortal data structure로 §9.6.1 invariant 박제 — 런타임 dict mutation 0건. LLM advisory(@semantic-judge score)는 deterministic recall과 *seam 분리*: judge_score < 4 단독으로 exit 2 발화 0건; combined_pass = (judge_score AND term_recall) 둘 다 deterministic 비교. judge_score variance > 1 시 §22.5 카운터 증분만 (block 0건). 위반 시 `validate_python_hardcode.py` (S33) PR block. | every TP-1~14 enactment |
| **TP-16 (E30-C 신설 — D-10·D-03 spirit)** | Intra-Step Glossary Term Consistency: parallel mode (`run_parallel_swarm` 종료 직후, `per_step_translation_pair_check` 직전) 또는 sequential mode (모든 artifact `ko_pair_for_artifact` 종료 직후)에 `intra_step_glossary_consistency_check(step_id)` 호출 의무. Algorithm: deterministic Python set comparison — `glossary.yaml`의 모든 English key K에 대해, 해당 step의 모든 artifact (en, ko_path) pair에서 K가 en에 출현 시 ko_path에 매핑된 Korean 번역을 collect. 각 K별 collected Korean translations의 `set` size > 1 → divergence (e.g., "price" → {"가격", "물가", "약가"} across 3 artifacts). Divergence 발견 시 (a) audit `glossary-term-intra-step-inconsistency` event {step_id, key, divergent_translations, affected_artifacts}, (b) hook `glossary_term_intra_step_inconsistency` (§6.2 / P7.8) → exit 2, (c) §12.1 T3 fallback (single-translator sequential retry on ALL artifacts in step — discards parallel outputs; uses single fresh translator_agent_id for deterministic terminology), (d) T3 success → audit `glossary-term-consistency-restored` + proceed; T3 failure → §12 T4 immediate (`T4-glossary-term-inconsistency-unresolvable`). Co-fires with PPC-1 신성성 alarm (terminology consistency은 V-N 신성성 부속 invariant). Quality-Extended Mode does NOT relax (E30-C is structural correctness for PPC-1 measurable gate). 결정론 100% — LLM "are these synonymous" judgment 0건; only Python set / dict equality. | every Step exit (parallel OR sequential mode) — TP-3 successor + TP-13 successor |

#### §9.6.2 Reference table — 분산 박제 위치 (모두 §9.6 이 SoT, 아래는 enactment 지점)

| 분산 박제 위치 | 역할 | 본 §9.6과의 관계 |
|---|---|---|
| §9.1 7-step protocol | translator invocation contract | TP-1·2·3·9 enacts |
| §9.4 `per_step_translation_pair_check` | Step exit gate | TP-5 enacts |
| §9.5 Frozen invariant | freezing mechanism | TP-2·8 enacts |
| §3.2 R8 강화 | orchestrator obligation | TP-1·4 enacts |
| §3.2 R16 | Step exit obligation | TP-5 enacts |
| §3.3 sub-routine D `translation_pairing()` | runtime executor | TP-1~10 entire enacts via §9.7 helper |
| §6.2 `translation_pair_missing` hook | runtime block | TP-5 enforces (PostToolUse) |
| §6.2 `ko_pair_helper_invocation_check` hook (E23) | helper bypass detection | TP-6·7 enforces |
| §10.1 swarm_absorb | swarm member ko-pair | TP-6 enacts via §9.7 |
| §11.4 invariant I-4 | fork output ko-pair | TP-7 enacts via §9.7 |
| §13.2 `translation_pairs` schema | SOT data field | TP-4 schematizes |
| §25.6-ter PPC-7 | self-check gate | TP-1~10 verifies + TP-11·12·13·14 augmented |
| ADR-22 | decision record | TP-1~10 rationale |
| §3.2 R18·R19·R20 (5차 박제) | orchestrator obligations for E24·E25·E26 | TP-11·12·13 enact |
| §3.3 sub-routine D (5차 augmented) | runtime executor | TP-11·12·13 enact via §9.7 + §9.8 |
| §6.2 hook `translator_swarm_decision_violation`·`translation_subtask_orphaned` | runtime block (E24) | TP-11 enforces |
| §6.2 hook `glossary_change_invalidate` | runtime block (E25) | TP-12 enforces |
| §6.2 hook `semantic_score_below_threshold` | runtime block (E26·PPC-1 augmented) | TP-13 enforces |
| §6.2 hook `translator_skill_bypass`·`translator_command_race` | runtime block (E27·E28) | TP-14 enforces |
| §9.8 `semantic_preservation_verify` (5차 신설) | semantic gate executor | TP-13 enacts |
| §13.2 `translation_subtasks`·`glossary_version`·`glossary_version_at_translation`·`semantic_score`·`retranslation_queue` schema | SOT data fields | TP-11·12·13 schematize |
| §16.1 surface row (skill·command) | external entry surface | TP-14 schematizes |
| §25.2 PPC-1 augmented (semantic measurable) | self-check gate | TP-13 verifies via PPC-1 |
| `.claude/skills/translator/SKILL.md` (placeholder) | external skill entry | TP-14 enacts (E27) |
| `.claude/commands/{translate,retranslate-step,refresh-glossary}.md` (placeholder) | operator command entries | TP-14 enacts (E28) |
| ADR-33·34·35·36·37 (5차 신설) | decision records for E24·E25·E26·E27·E28 | TP-11·12·13·14 rationales |
| §3.2 R22·R23 (7차 박제) | orchestrator obligations for E30-C (intra-step consistency)·E30-H (parent ADR transcription) | TP-16 enacts (R22) + parent ADR protocol (R23 — orthogonal) |
| §9.7 augmented `intra_step_glossary_consistency_check()` (7차 신설) | post-translation consistency executor | TP-16 enacts |
| §6.2 hook `glossary_term_intra_step_inconsistency` (E30-C) | runtime block | TP-16 enforces |
| §13.2 schema `intra_step_consistency_check` field (E30-C 신설) | SOT data field — per-step consistency status | TP-16 schematizes |
| §25.2 PPC-1 augmented row (E30-C 신설) | self-check gate | TP-16 verifies via PPC-1 신성성 |
| ADR-40·41·42·43·44·45·46 (7차 신설) | decision records for E30-A·B·C·D·E·F·H | TP-16 (ADR-42) + E30 hardening rationale |

#### §9.6.3 Policy change protocol (E20)

> **변경은 §9.6 → reference 사이트(5차 박제 후 22곳) sync 순서로만 수행**. 한 곳만 변경 시 PR 거부.

```
1. Edit §9.6 (TP-N modify or new TP-M added)
2. Run §22.4 ripple-map lookup: column = "§9.6" → enumerate sync targets
3. Sync-update each reference site (§9.1·9.4·9.5·R8·R16·§3.3·§6.2·§10.1·§11.4·§13.2·§25.6-ter·ADR)
4. Update audit.jsonl with `change-intent` (E15) classification = "refactor", impact_set = enumerated targets
5. Run §22.4 sync verification — all targets verified → PR allowed; missing → block
6. Update ADR-22 (or supersede with new ADR if material change)
```

> **★ 제1 목적 연결**: 단일 SoT가 사용자 추가 원칙 2의 *결정성 강제* 보장 — 분산 drift 0건.
>
> **Local-Execution Invariant**: 본 §9.6은 본 파일 정적 lookup. 외부 호출 0건.
>
> **SOT/RLM Preservation**: TP-4 (state.yaml.translation_pairs)는 orchestrator 단독 CAS — PPC-2 single-writer 보존.

### §9.7 Ko-Pair Absorption Helper (E23 신설 — swarm/fork 단일 helper)

> **시니어 아키텍트 30년차 관점 (E23)**: ko-pair 강제 path가 §10.1 swarm_absorb 내부 + §11.4 I-4 내부 + §3.3 translation_pairing 내부 *3곳*에 분산되어 있었다. 변경 파급 위험 + 동작 drift 위험. 본 §9.7이 *유일한 helper* — 3곳 모두 본 helper 호출.

#### §9.7.1 Single helper signature

```python
# ${BUILD_HOME}/.claude/orchestrator-runbook.md (sub-routine D part — §3.3)

def enforce_ko_pair_for_absorption(scope, step_id, source):
    """
    E23 single helper for ko-pair enforcement at swarm/fork absorption + step-exit collation.

    Args:
        scope: "swarm" | "fork" | "step_exit"
        step_id: <int>
        source: swarm results list | fork report object | step_id (for step_exit)

    Behavior:
        Iterates over absorbed artifacts. For each artifact, calls ko_pair_for_artifact()
        (the only place where freeze + translator + L1.1 + record_translation_pair are invoked).

    Failure path:
        Any TP-1~9 violation → fallback_emit_t4 + raise. Caller (swarm_absorb / fork_absorb /
        translation_pairing) MUST NOT proceed past raise.

    Audit:
        Every invocation emits `enforce_ko_pair_for_absorption` event with
        {scope, step_id, artifact_count, success_count, failure_count, helper_call_id}.
        The `q1_dispatcher.py` PostToolUse `ko_pair_helper_invocation_check` hook (§6.2)
        verifies that any post-absorption swarm/fork output Edit/Write was preceded by
        a matching `enforce_ko_pair_for_absorption` event. Bypass attempts → exit 2.
    """
    helper_call_id = uuid4()
    audit_emit("enforce-ko-pair-helper-enter",
               scope=scope, step_id=step_id, helper_call_id=helper_call_id)

    artifacts = iter_absorbed_outputs(scope, source, step_id)
    success, failure = 0, 0
    for artifact in artifacts:
        try:
            ko_pair_for_artifact(artifact, step_id)             # §3.3 sub-routine D inner
            success += 1
        except (TranslationPairL11Failure, FrozenSha256Mismatch) as e:
            failure += 1
            audit_emit("enforce-ko-pair-failure",
                       artifact=artifact, error=type(e).__name__,
                       helper_call_id=helper_call_id)
            raise   # propagate to caller → T4

    audit_emit("enforce-ko-pair-helper-exit",
               scope=scope, step_id=step_id,
               artifact_count=success+failure,
               success_count=success, failure_count=failure,
               helper_call_id=helper_call_id)
```

#### §9.7.2 Caller contract (3 callers — 모두 helper 경유)

| Caller | 호출 시점 | scope arg |
|---|---|---|
| `swarm_absorb()` (§10.1) | `sot_atomic_cas_write` 직후, `swarm_delete` 직전 | `"swarm"` |
| `fork_absorb()` (§11.4 I-4) | `ccp_review` + `ppc_check` 후, `fork_delete` 직전 | `"fork"` |
| `translation_pairing()` (§3.3 sub-routine D) | Step 산출물 lifecycle 직후, `per_step_translation_pair_check` 직전 | `"step_exit"` |

#### §9.7.3 Bypass detection (E23 enforcement)

`q1_dispatcher.py` PostToolUse `ko_pair_helper_invocation_check` hook (§6.2)이 다음을 검증:

| 검증 | 메커니즘 |
|---|---|
| swarm/fork outputs 디렉터리 Edit/Write 직후 ko-pair 박제 발생? | audit.jsonl tail에 `enforce-ko-pair-helper-exit` event present + `success_count + failure_count == artifact_count` |
| 분산 helper 호출 시도? | `freeze_english_original` 또는 `translator_invoke_for_artifact` 직접 호출 (helper 외부에서) → static analysis로 검출 + PR block |

#### §9.7.4 신규 absorption path 추가 protocol

신규 absorption surface 추가 시 (예: 미래의 nested-fork·multi-stage swarm):
1. 신규 caller가 `enforce_ko_pair_for_absorption(scope="<new-scope>", ...)` 호출 의무
2. §9.7.2 표에 caller row 추가
3. ADR 신설 (왜 new scope 필요한지 — Q1~Q5 §2.4-bis 결정 트리 정합)
4. §22.4 ripple-map에 §9.7 → 신규 caller row 박제

#### §9.7.5 Parallel Mode (E24 신설 — translator-swarm 격상)

> **시니어 아키텍트 30년차 관점 (E24)**: artifact 수가 임계 이상이거나 누적 size가 큰 경우 sequential `for artifact in ...:`은 (a) translator agent invocation latency가 누적되어 cascading T4 발생 가능, (b) frozen_sha256 freeze ↔ read 윈도우가 길어져 동시성 문제 표면 노출, (c) lane registry rotation 비대화. **parallel mode**는 G-4 ceiling 8 lanes 한도 내에서 round-robin partition으로 격상.

| 항목 | sequential mode (default) | parallel mode (E24 trigger) |
|---|---|---|
| trigger | artifact_count < 4 AND cumulative_size_tokens < 30000 | artifact_count ≥ 4 OR cumulative_size_tokens ≥ 30000 |
| n_lanes | 1 | min(artifact_count, 8) — G-4 ceiling |
| partition | n/a (single iteration) | round-robin partition by artifact index (deterministic) |
| isolation | single translator_agent_id per artifact (sequential) | one translator_agent_id per lane; lanes disjoint by E10 invariant |
| frozen_sha256 ordering | freeze → translate → record (sequential) | **all freezes complete BEFORE any translate begins** (barrier; prevents read-while-freeze race) |
| audit | per-artifact `enforce-ko-pair-helper-enter/exit` events | additional `translator-swarm-decision` event with mode_chosen, n_lanes; per-lane `lane-spawn` and `lane-join` events |
| failure handling | first failure → fallback_emit_t4 + raise; remaining artifacts skipped | failures collected per lane; absorb-time aggregation; ANY failure → fallback_emit_t4 + raise (atomic step exit gate) |

```python
def run_parallel_swarm(artifacts, step_id, n_lanes, caller):
    """E24 / §9.7.5 — parallel translator-swarm. Round-robin partition + barrier-on-freeze.
    Step exit barrier: orchestrator awaits all lanes (no fire-and-forget — SOT consistency)."""
    # Phase 1: freeze barrier — all artifacts frozen BEFORE any translator invocation
    for artifact in artifacts:
        freeze_english_original(artifact)                  # chmod 0444 + frozen_sha256
    # Phase 2: round-robin partition + parallel lane spawn
    partition = round_robin_partition(artifacts, n_lanes)
    audit_emit("translator-swarm-spawn", step_id=step_id, n_lanes=n_lanes,
               partition_sizes=[len(b) for b in partition])
    futures = [spawn_lane(lambda batch: [caller(a, step_id) for a in batch],
                          batch=partition[i], lane_index=i)
               for i in range(n_lanes)]
    # Phase 3: barrier — orchestrator awaits all lanes (SOT consistency)
    results = wait_all(futures)
    audit_emit("translator-swarm-join", step_id=step_id,
               success_count=sum(1 for r in results if r.ok),
               failure_count=sum(1 for r in results if not r.ok))
```

#### §9.7.5-bis Partial-Failure Recovery (E30-A 신설 — D-05)

> **시니어 아키텍트 30년차 관점 (E30-A)**: §9.7.5 `run_parallel_swarm`은 join_timeout 만료 시 단순히 결과를 반환할 뿐, 타임아웃된 lane이 *zombie active_agent*로 영구 잔존하는 path를 차단하지 못함. 24h cleanup은 너무 늦다. 본 §9.7.5-bis가 *partial-failure recovery* 단일 지점.

```python
def partial_failure_recovery(timed_out_artifacts, step_id, max_retries=2):
    """
    E30-A (D-05): Partial recovery for parallel-lane timeout.
    Sequential single-translator retry per timed-out artifact (max_retries each).
    All retries fail → §12 T4 immediate per-artifact (other artifacts unaffected).
    Active-agent stale cleanup is invoked at step entry (§13.5.1 augmented).
    """
    for artifact in timed_out_artifacts:
        recovered = False
        for attempt in range(max_retries):
            try:
                fresh_translator_agent_id = uuid4()                 # E10 lane isolation per retry
                ko_pair_for_artifact(artifact, step_id,
                                     translator_agent_id_override=fresh_translator_agent_id)
                emit_audit("parallel-lane-timeout-recovery",
                           artifact=str(artifact), attempt=attempt + 1, status="recovered")
                recovered = True
                break
            except (TranslatorLivenessTimeout, TranslationPairL11Failure):
                continue                                            # try next retry
        if not recovered:
            # Both retries failed → T4 per-artifact
            fallback_emit_t4("T4-translator-die-after-2-retries", artifact=str(artifact))
            emit_audit("parallel-lane-timeout-recovery",
                       artifact=str(artifact), attempt=max_retries, status="failed_all_retries")
```

| Trigger | Action |
|---|---|
| `run_parallel_swarm` join_timeout=300s 만료 + 일부 lane 미완료 | `ParallelLaneTimeout` raise → caller(`translation_pairing()`)가 `partial_failure_recovery(timed_out_artifacts, step_id, max_retries=2)` invoke |
| `partial_failure_recovery` 모든 재시도 성공 | audit `parallel-lane-timeout-recovery` (각 artifact `status=recovered`) + sub-routine D 진행 (intra-step consistency check + per-step pair check) |
| `partial_failure_recovery` 일부 실패 | T4 per-artifact (`T4-translator-die-after-2-retries`) — 실패 artifact만 차단, 성공 artifact는 정상 absorb. step exit gate(`per_step_translation_pair_check`)가 step-level pass/fail 결정 |
| Zombie active_agent (timed_out lane의 translator_agent_id) | §13.5.1 augmented: `step-entry cleanup` — 다음 step entry 직전 active_agents 스캔 후 `status=active` AND issued_ts > step.timeout (e.g., 300s) 자동 release + audit `stale-agent-step-entry-cleanup` |

#### §9.7.5-ter Intra-Step Glossary Term Consistency Check (E30-C 신설 — D-10·TP-16)

> **시니어 아키텍트 30년차 관점 (E30-C)**: parallel mode N개 lane은 독립 translator agent invocation. 동일 glossary term이 lane-A에서 "가격", lane-B에서 "물가"로 번역되는 *intra-step terminology divergence*를 §9.8 `semantic_preservation_verify`는 *per-artifact* 평가만 수행하므로 검출 불가. 본 §9.7.5-ter가 *cross-artifact terminology consistency* 단일 검증 지점 — TP-16 enactment.

```python
def intra_step_glossary_consistency_check(step_id):
    """
    E30-C (D-10·TP-16): Detect glossary term Korean translation divergence across artifacts in step.
    Deterministic Python set comparison. NO LLM "are these synonymous" judgment.
    On divergence: T3 fallback (single-translator sequential retry on ALL artifacts in step).
    """
    glossary = yaml.safe_load(open(f"{BUILD_HOME}/translations/glossary.yaml"))
    glossary_keys = sorted(glossary["terms"].keys())                # English keys

    # collect: { english_key: set( korean_translation_actually_used_in_each_artifact ) }
    key_to_translations = defaultdict(set)
    pairs = state_yaml["translation_pairs"].get(step_id, {})
    for artifact_relpath, pair in pairs.items():
        en_text = Path(BUILD_HOME / artifact_relpath).read_text(encoding="utf-8")
        ko_text = Path(BUILD_HOME / pair["ko_path"]).read_text(encoding="utf-8")
        for key in glossary_keys:
            if key in en_text:
                # Extract actual Korean translation used in ko_text for this key.
                # Strategy: glossary's mapped Korean is the "expected"; collect all distinct terms
                # from glossary["terms"][key]["aliases"] (if any) that actually appear in ko_text.
                expected_ko = glossary["terms"][key]["ko"]
                if expected_ko in ko_text:
                    key_to_translations[key].add(expected_ko)
                for alias in glossary["terms"][key].get("aliases", []):
                    if alias in ko_text:
                        key_to_translations[key].add(alias)

    divergent = {k: sorted(v) for k, v in key_to_translations.items() if len(v) > 1}
    if divergent:
        affected = [a for a in pairs.keys()]
        audit_emit("glossary-term-intra-step-inconsistency",
                   step_id=step_id, divergent_keys=list(divergent.keys()),
                   divergent_translations=divergent, affected_artifacts=affected)
        raise IntraStepGlossaryDivergence(step_id, divergent, affected)
    audit_emit("glossary-term-intra-step-consistency-pass", step_id=step_id,
               keys_checked=len(glossary_keys))
```

| Trigger | Action |
|---|---|
| sub-routine D `translation_pairing` 직후 (parallel 또는 sequential mode 무관) | `intra_step_glossary_consistency_check(step.id)` invoke |
| `IntraStepGlossaryDivergence` raise | §12.1 T3 fallback — discard parallel outputs, single-translator sequential retry on ALL artifacts in step (single fresh translator_agent_id for deterministic terminology) |
| T3 retry 후 재검증 PASS | audit `glossary-term-consistency-restored` + proceed to `per_step_translation_pair_check` |
| T3 retry 후 재검증 FAIL (여전히 divergent) | §12 T4 immediate (`T4-glossary-term-inconsistency-unresolvable`) — step-level abort + PPC-1 신성성 alarm co-fire |

#### §9.7.6 Caller contract — parallel mode (E24 augmented)

| Caller | mode trigger | parallel arg |
|---|---|---|
| `translation_pairing()` (§3.3 sub-routine D) | step.outputs aggregated | parallel auto-decided per TP-11 |
| `swarm_absorb()` (§10.1) | swarm member outputs aggregated | parallel auto-decided per TP-11 (member outputs treated as artifact set) |
| `fork_absorb()` (§11.4 I-4) | fork outputs aggregated | parallel auto-decided per TP-11 (fork outputs treated as artifact set) |
| `translator skill body` (E27) | external request artifact set | parallel auto-decided per TP-11 |
| `/translate*` operator commands (E28) | command-targeted artifact set | parallel auto-decided per TP-11 |

> **★ 제1 목적 연결**: 단일 helper가 swarm/fork/step-exit + 외부 entry 모든 absorption surface에서 한-영 쌍 강제 — 분산 drift 0건. parallel mode 격상은 throughput 결손에 의한 cascading T4 방지로 *품질* 보전 (속도 우선 아님).
>
> **Local-Execution Invariant**: helper는 §3.3 sub-routine D 내부 함수. 외부 호출 0건. 모든 lane은 child build 내부 process.
>
> **SOT/RLM Preservation**: helper의 record_translation_pair → state.yaml.translation_pairs CAS write — orchestrator 단독 (PPC-2). lane은 record_translation_pair 권한 0; orchestrator absorb 시점에만 SOT write.

### §9.8 Semantic Preservation Verifier (E26 신설 — PPC-1 measurable invariant)

> **시니어 아키텍트 30년차 관점 (E26)**: §9.2 L1.1 알고리즘은 *verbatim block* (코드·banner) 보존만 검증. 산문 의미 보존(semantic preservation)은 명목 invariant — *측정 가능 invariant 아님*. PPC-1 신성성("citation 영어 원본 의미가 한국어로 보존")은 측정될 수 없으면 *enforce될 수 없다*. §9.8은 **결합 게이트**로 PPC-1을 측정 가능 invariant로 환원한다.

#### §9.8.1 Combined gate (안2 + 안3 — 사용자 미결 시 default)

| 안 | 메커니즘 | PASS threshold | 결정성 / LLM advisory |
|---|---|---|---|
| **안2** `judge_score` (LLM-as-judge) | `@semantic-judge` sub-agent (parent borrow at S4-bis); 0~5 scale; prompt verbatim §9.8.3; N=3 retries with median aggregation | `judge_score ≥ 4` | LLM advisory — variance > 1 → `llm_advisory_fail_no_block` counter (§22.5) |
| **안3** `term_recall` (deterministic) | for each English glossary key found in `en_path`, check whether mapped Korean term appears in `ko_path`. Recall = matched / total. | `term_recall ≥ 0.95` | Deterministic |
| **Combined** | `combined_pass = (judge_score ≥ 4) AND (term_recall ≥ 0.95)` | both conditions | partial — judge advisory tracked |

#### §9.8.2 Algorithm

```python
def semantic_preservation_verify(en_path, ko_path):
    """E26 — combined PPC-1 measurable gate. Returns dict with all sub-scores + combined_pass.
    Called from §9.7 ko_pair_for_artifact AFTER L1.1 PASS, BEFORE record_translation_pair."""
    glossary_path = f"{BUILD_HOME}/translations/glossary.yaml"
    # 안2 — LLM-as-judge with N=3 retries for variance convergence
    judge_scores = []
    for i in range(3):
        score = invoke_semantic_judge(en_path, ko_path, glossary_path,
                                       prompt=SEMANTIC_JUDGE_PROMPT_VERBATIM)
        judge_scores.append(score)
    judge_score = median(judge_scores)
    if max(judge_scores) - min(judge_scores) > 1:
        increment_audit_counter("llm_advisory_fail_no_block", gate="E26-judge-variance",
                                judge_scores_raw=judge_scores)
    # 안3 — deterministic glossary term recall
    term_recall = compute_glossary_term_recall(en_path, ko_path, glossary_path)
    combined_pass = (judge_score >= 4) and (term_recall >= 0.95)
    audit_emit("semantic-score-evaluation",
               artifact=str(en_path),
               judge_score=judge_score, judge_scores_raw=judge_scores,
               term_recall=term_recall, combined_pass=combined_pass)
    return {"judge_score": judge_score, "judge_scores_raw": judge_scores,
            "term_recall": term_recall, "combined_pass": combined_pass}
```

#### §9.8.3 Judge prompt (verbatim — immortal once finalized)

```
You are an adversarial semantic-preservation judge.
Inputs: (a) ENGLISH source artifact, (b) KOREAN translation, (c) glossary.yaml.
Your task: rate semantic preservation on 0~5 scale.
  0 — Korean translation contains contradictory or fabricated content vs. English source.
  1 — Major semantic loss (key claims missing or mistranslated).
  2 — Multiple medium semantic losses (nuance distortion in ≥2 paragraphs).
  3 — One medium semantic loss OR several minor losses.
  4 — Minor stylistic differences only; all claims preserved.
  5 — Perfect semantic equivalence (claim-by-claim, nuance-by-nuance).
Output STRICT JSON: {"score": <int>, "rationale": "<English; under 200 words>"}.
NO Korean in rationale (E13). NO commentary outside JSON.
```

#### §9.8.4 `@semantic-judge` sub-agent (parent borrow at S4-bis)

| 항목 | 값 |
|---|---|
| location | `${BUILD_HOME}/.claude/agents/semantic-judge.md` (parent realpath copy at S4-bis if parent has one; else **child-built at S4-bis with frontmatter test ≥ 20**) |
| invocation lane | per-call agent_id UUIDv4 (E10 lane isolation) |
| egress | none (anchor ② — internal sub-agent only) |
| determinism | LLM advisory; N=3 median + variance tracking |

#### §9.8.5 Quality-Extended Mode + LLM advisory tracking

> Quality-Extended Mode does NOT relax E26. 단, judge variance > 1 누적이 `§22.5` threshold(N=5 cumulative)에 도달하면 next Step entry 차단 + nightly review 의무. 이는 LLM 비결정성이 PPC-1과 충돌하는 *유일한 surface* 이며, advisory tracking으로 **결정성 게이트로 환원** (E21 lock).

> **★ 제1 목적 연결 (PPC-1 measurable)**: §9.8이 PPC-1 신성성을 명목 → 측정 가능 invariant로 환원. 5차 박제의 **최대 우선순위 품질 기여**.
>
> **Local-Execution Invariant**: `@semantic-judge`는 child build 내부 sub-agent. 외부 호출 0건.
>
> **SOT/RLM Preservation**: semantic_score는 orchestrator가 `record_translation_pair` 시 단독 CAS write. judge는 read-only.

---

## §10. Swarm Teams Specification (3 step-scoped)

### §10.1 Lifecycle (E10 통합 — agent_id + lane registry)

```python
def swarm_create(swarm_id, members, fork_per_member=False):
    create_lane(f'outputs/swarm-{swarm_id}/')
    for m in members:
        m.agent_id = uuid4()                                      # E10
        m.lane_path = lane_registry_issue(m.agent_id, swarm_id)
        if fork_per_member:
            m.fork = fork_create(F3, snapshot_sot=True, owner_id=m.agent_id)
        write_input(m)
    return Swarm(id=swarm_id, members=members)

def swarm_run_parallel(swarm, join_timeout=300):
    futures = [run_member_async(m, timeout=300) for m in swarm.members]
    join(futures, timeout=join_timeout)
    return [collect_output(m) for m in swarm.members]

def swarm_absorb(results, sot, deterministic_sort_key, version, step_id):
    sorted_results = sorted(results, key=deterministic_sort_key)
    merged = merge_via_orchestrator_only(sorted_results)
    sot, version = sot_atomic_cas_write(sot, merged, version)     # E10
    # E14 — translator pair coverage for swarm member outputs (E23: via §9.7 single helper only)
    enforce_ko_pair_for_absorption(scope="swarm", step_id=step_id, source=sorted_results)  # §9.7
    return sot, version

def swarm_delete(swarm):
    for m in swarm.members:
        if m.fork: fork_delete(m.fork)
        lane_registry_release(m.agent_id)
    delete_lane(f'outputs/swarm-{swarm.id}/')
```

### §10.2 Step 9 adversarial swarm

| Member | Fork lane (F3) | Attack focus | Output file |
|---|---|---|---|
| A `ops-failure-attacker` | `outputs/swarm-9/A.md` | resource exhaustion, concurrency, SOT divergence, timeout, recursive loop | A.md |
| B `simplicity-purist` | `outputs/swarm-9/B.md` | over-engineering, removable steps, abstraction excess | B.md |
| C `maintainer-6mo` | `outputs/swarm-9/C.md` | ambiguity, ★-purpose disconnection, traceability gaps | C.md |
| D `coverage-auditor` | `outputs/swarm-9/D.md` | workflow-idea.md residual omissions | D.md |

**Absorption deterministic sort**: `(severity_p0_p1_p2, star_connection_strength_I_II_III, member_id_alphabetic)`. Arrival order does not affect priority list.

### §10.3 Step 14 [L2] review swarm

Phase 0 = solo `@reviewer`. Phase 1+ = `@reviewer` + `@fact-checker` parallel; orchestrator computes pACS divergence > 0.2 → calibration failure escalation.

### §10.4 Step 18 inspector swarm (Phase 1+)

Inside fork F4 against frozen corpus snapshot at original answer ts.

> **★ 제1 목적 연결**: Step 9 4-attacker isolation은 anchor ⑧ 적대적 방어 우선의 *operational embodiment*.
>
> **Local-Execution Invariant**: 모든 swarm member는 fork lane 내부.
>
> **SOT/RLM Preservation**: swarm member들 SOT read-only; orchestrator만 absorption 단계에서 CAS.

---

## §11. Fork Specification (4 use-cases) — E4 강화

### §11.1 Implementation (E4 default — temp directory)

```
Fork = ${BUILD_HOME}/.claude/forks/<fork-id>/

  fork-<id>/
    sot-snapshot/        ← read-only copy of state.yaml at fork-create time
    inputs/              ← read-only symlinks (corpus, audit, etc.)
    scratch/             ← scratch lane (writable inside fork only)
    outputs/             ← results (orchestrator absorbs, then deletes fork)
    manifest.yaml        ← fork metadata (use-case, create_ts, parent_sot_hash, owner_id)
```

### §11.2 Four use-cases

| ID | Use case | Step | Frequency | Snapshot scope |
|---|---|---|---|---|
| F1 | K-11 environment-shift simulation (1/5/7y) | 4, 17 | once per Step entry + on env change | state.yaml + corpus index |
| F2 | Step 11 child-build dry-run | 11.0 pre-flight | once before real build | parent path realpath + intended file tree |
| F3 | Adversarial per-attacker isolation | 9 | 4× per Step 9 entry | full state.yaml + workflow.md + workflow-idea.md |
| F4 | Inspector replay (Phase 1+) | 18 | per `/inspector-demo <answer-id>` | audit.jsonl entry + frozen-copy corpus at original ts |

### §11.3 Fork lifecycle code (fork-manager skill — E2)

```python
# Implemented inside ${BUILD_HOME}/.claude/skills/fork-manager/
def fork_create(use_case, snapshot_scope, owner_id):
    fork_id = f"{use_case}-{int(time.time())}-{uuid4().hex[:8]}"
    fork_dir = f"{BUILD_HOME}/.claude/forks/{fork_id}"
    os.makedirs(fork_dir, exist_ok=True)
    snapshot_sot(fork_dir / "sot-snapshot/", scope=snapshot_scope)
    parent_sot_hash = sha256_sot()                                  # E4 invariant 1
    write_manifest(fork_dir / "manifest.yaml",
                   use_case=use_case,
                   parent_sot_hash=parent_sot_hash,
                   owner_id=owner_id,
                   create_ts=now_iso8601())
    lane_registry_issue(f"fork-{fork_id}", use_case)                # E4 invariant 3
    audit_emit("fork-created", fork_id, owner_id)
    return Fork(id=fork_id, dir=fork_dir, parent_sot_hash=parent_sot_hash)

def fork_run(fork, runner_func, timeout=600):
    return subprocess.run([runner_func.cmd, fork.dir], timeout=timeout)

def fork_absorb(fork, sot, version):
    review = ccp_step3_review(fork.outputs)                         # CCP-3
    ppc_check_fork_absorb(fork.outputs)                             # E11 PPC-1~5
    if review.approved and ppc_pass:
        merge = read_yaml(fork.outputs / "merge.yaml")
        sot, version = sot_atomic_cas_write(sot, merge, version)
    audit_emit("fork-absorbed", fork.id, approved=review.approved, ppc_pass=ppc_pass)
    return sot, version

def fork_delete(fork):
    current_sot_hash = sha256_sot()                                 # E4 invariant 2
    if current_sot_hash != fork.parent_sot_hash:
        # Should never happen — orchestrator is sole writer; if it does, abort + audit.
        audit_emit("fork-corruption", fork.id,
                   expected=fork.parent_sot_hash,
                   actual=current_sot_hash)
        raise ForkCorruptionError(fork.id)
    if not fork.outputs_archived():
        archive_fork_outputs_then_rmtree(fork.dir)
    else:
        shutil.rmtree(fork.dir)
    lane_registry_release(f"fork-{fork.id}")
    audit_emit("fork-deleted", fork.id)
```

### §11.4 Fork isolation invariant (E4 강화 + E14 — 4-layer)

| Invariant | Mechanism |
|---|---|
| **I-1: parent_sot_hash at create** | manifest.yaml에 SHA-256(state.yaml) 박제 |
| **I-2: parent_sot_hash on delete** | fork-delete 시 재계산해 *변경 없음* 확인. 변경 시 audit "fork-corruption" + abort |
| **I-3: lane registry** | `fork-<id>`도 lane registry 등록 → 충돌 0건 + 누락 fork 추적 가능 |
| **I-4: translation pair on absorb (E14 신설; E23 — §9.7 단일 helper 경유)** | `fork_absorb()` 직후 `enforce_ko_pair_for_absorption(scope="fork", step_id=<step>, source=fork.outputs)` (§9.7) 호출 의무. fork 산출물 분산 ko-pair 강제 코드 0건 — §9.7 단일 helper만. fork 산출물에 ko 쌍 누락 시 → §9.7 내부에서 T4 abstain raise → fork_delete 차단. fork delete는 §9.7이 success로 종료된 후에만 실행. 정책 SoT는 §9.6 (TP-7). |

### §11.5 Anchor compliance per fork

| Concern | Mechanism |
|---|---|
| Anchor ② local-only | Fork dir = `${BUILD_HOME}/.claude/forks/` |
| Anchor ③b ★ no estimation | Fork inherits SOT snapshot; assertions read-only |
| SOT single writer | Fork outputs reviewed via CCP-3 + PPC before any SOT mutation |
| RLM preservation | Fork does not touch parent's `context-snapshots/` or child's `${BUILD_HOME}/.claude/context-snapshots/` |

> **★ 제1 목적 연결**: F2 dry-run + I-1·I-2·I-3 invariant은 자식 시스템 빌드 *전·후* 부모-자식 분리 무결성 검증의 운영 게이트.
>
> **Local-Execution Invariant**: 모든 fork는 `${BUILD_HOME}/.claude/forks/`.
>
> **SOT/RLM Preservation**: Fork = SOT snapshot + scratch — 두 번째 SOT 아님.

---

## §12. Fallback Design (4-tier degradation) — E6 강화 + E12 통합

### §12.1 Tier table

| Tier | Trigger | Action | Audit field | User message (Korean) |
|---|---|---|---|---|
| **T1 Local retry** | Single sub-agent transient (timeout < 120s, JSON parse error) | one immediate retry | `retry_count: 1` | (silent) |
| **T2 Member skip + partial result** | Swarm member crash (exit ≠ 0) or no-response within 300s | continue with remaining; mark skipped | `partial_result: true, member_skipped: <id>` | (silent) |
| **T2-bis Translator-die (E30-A — D-01·D-05)** | translator agent invocation 후 90s 내 completion event 미감지 (`translator_liveness_probe` hook trigger) OR parallel lane join_timeout=300s 만료 | sequential single-translator retry max 2 (fresh translator_agent_id per retry); zombie active_agent → §13.5.1 step-entry cleanup | `translator_die_recovery: true, retried: <int>, recovered: <bool>` | (silent if recovered; T4 if both retries fail) |
| **T3-bis Glossary-term-inconsistency (E30-C — D-10·TP-16)** | `intra_step_glossary_consistency_check` divergence detection (parallel lane 간 동의어 분산) | discard parallel outputs; single-translator sequential retry on ALL artifacts in step (single fresh translator_agent_id for deterministic terminology) | `glossary_term_t3_retry: true, divergent_keys: [<str>]` | (silent if restored; T4 if divergent after retry) |
| **T3 Single-agent fallback** | ≥2 swarm members fail OR orchestrator watchdog 360s exceeded | Disband swarm; **E6 default = user-confirmed**: emit Korean question + wait. **60s no-response → T4 자동 escalation (LLM 자유 생성 0건, 고정 메시지 only)** | `fallback_mode: single_agent, escalation_flag: true, user_response_timeout: <bool>` | "swarm 조율이 실패했습니다. 단일 에이전트 모드로 진행하시겠습니까? (예 / 아니오)" |
| **T4 Abstain + non-tech message** | All above failed, OR anchor violation, OR PPC-1~7 FAIL (E11+E13+E14), OR T3 60s timeout, OR `english_only_violation` (E13/PPC-6), OR `translation_pair_missing` (E14/PPC-7), OR `frozen_sha256` mismatch (E14 — English original tampered), OR **(E30 신규)** translator-die 양쪽 retry 실패 (D-01·D-05), OR retranslation_queue lock contention 3회 실패 (D-02), OR intra-step glossary inconsistency T3 retry 실패 (D-10), OR LLM advisory threshold breach (D-04 — `T4-llm-advisory-threshold-breach`), OR exception-path Korean leak (D-06), OR token_count method violation (D-07), OR WAL idempotent replay hash mismatch (D-09), OR parent ADR format drift (D-08) | Abort Step; release blocked | `fallback_mode: abstain, ppc_failure?: <which>` | fixed string from `outputs/fallback-messages.yaml` |

### §12.2 Cross-cutting rules

| Rule | Reason |
|---|---|
| T1–T4 NEVER mutate `assertions.jsonl` | ★ user assertions are immortal |
| T3 always emits `swarm-collapse` audit event with partial outputs | trace evidence |
| Every fallback path is exercised by a scenario test (§15.3 row 5) | no untested fallback in production |
| T4 message is selected from fixed Korean string table | anchor ④ + avoid cascading LLM failure |
| **E12 Quality-Extended mode: T1–T2 only** (T3 watchdog 무관, T4 anchor 위반만) | (d) 품질 우선 시 timeout 자체가 비활성 |
| **E11 PPC FAIL → 즉시 T4** (T1·T2·T3 우회) | 철학 보존이 fallback degradation보다 우선 |
| **E13 PPC-6 (english_only_violation) → 즉시 T4** (T1·T2·T3 우회) | 사고·작업·결과물 영어 운용 원칙은 fallback degradation보다 우선 |
| **E14 PPC-7 (translation_pair_missing OR frozen_sha256 mismatch) → 즉시 T4** (T1·T2·T3 우회) | 단계마다 한국어 번역 쌍 강제 + 영어 원본 동결 무결성은 fallback degradation보다 우선 |
| **E30-A translator-die → T2-bis (max 2 retries) → T4 if both fail** | translator agent crash·timeout은 *복구 가능* (fresh agent로 재시도) — 즉시 T4 차단보다 retry로 품질 회복 우선 (D-01·D-05) |
| **E30-C intra-step glossary inconsistency → T3-bis (single-translator retry) → T4 if still divergent** | terminology 일관성은 *재시도로 복구 가능* — 즉시 T4 차단보다 sequential retry로 결정성 회복 우선 (D-10·TP-16) |
| **E30-D LLM advisory threshold breach → T4 if no reset within session** | reset 메커니즘은 user assertion 의무 — 자동 복구 0건. session 영구 정지 차단 위해 `T4-llm-advisory-threshold-breach` fixed message + `/reset-llm-advisory-threshold` slash command 안내 (D-04) |
| **E30-G WAL state_hash mismatch → manual recovery (no auto-replay)** | partial-write 후 state.yaml이 *다른 agent 쓰기로 변경*된 경우 hash 불일치 — auto-replay 시 silent corruption. user 안내 후 manual recovery 의무 (D-09) |

### §12.3 Korean fallback message table

```yaml
# ${BUILD_HOME}/outputs/fallback-messages.yaml
T3-swarm-collapse:
  ko: "swarm 조율이 실패했습니다. 단일 에이전트 모드로 진행하시겠습니까? (예 / 아니오)"
T3-user-response-timeout:
  ko: "60초 내 응답이 없어 안전 모드로 전환합니다 — 답변 산출이 중단되었습니다."
T4-orchestrator-timeout:
  ko: "답변이 너무 오래 걸려 중단되었습니다 — 다시 시도해 주세요. (Quality-Extended 모드를 원하시면 단언해 주세요)"
T4-anchor-2-egress-blocked:
  ko: "외부 송출이 차단되었습니다. 답변 산출이 중단되었습니다."
T4-anchor-3b-star-keyword-estimation-blocked:
  ko: "★ 4 키워드 임계는 시스템이 추정할 수 없습니다. 사용자 단언이 필요합니다."
T4-anchor-4-code-request-blocked:
  ko: "코드 작성 요청은 본 시스템 범위 밖입니다."
T4-citation-faithfulness-failed:
  ko: "인용 정확도 임계 미달로 답변이 차단되었습니다."
T4-translation-verbatim-failed:
  ko: "한국어 번역본의 영어 원문 보존 검증에 실패했습니다."
T4-ppc-1-star-violation:
  ko: "★ 핵심 목적·신성성을 침범하는 변경이 감지되어 차단되었습니다."
T4-ppc-2-sot-writer-violation:
  ko: "SOT 단독 쓰기 패턴을 침범하는 변경이 감지되어 차단되었습니다."
T4-ppc-3-anchor-violation:
  ko: "8개 절대 제약 중 하나가 침범되어 차단되었습니다."
T4-ppc-4-ceiling-violation:
  ko: "Component 한도(G-4/5/6/7) 초과가 감지되어 차단되었습니다."
T4-ppc-5-rlm-violation:
  ko: "RLM Dual-Layer 패턴 침범이 감지되어 차단되었습니다."
T4-fork-corruption:
  ko: "Fork 격리 검증에 실패했습니다 — 작업이 중단되었습니다."
T4-lane-isolation-violation:
  ko: "에이전트 격리 위반이 감지되어 차단되었습니다."
T4-cas-conflict:
  ko: "동시 SOT 쓰기 충돌이 감지되어 작업이 중단되었습니다 — 다시 시도해 주세요."
T4-english-only-violation:
  ko: "내부 로그·기록 채널에서 한국어 자유 생성이 감지되어 차단되었습니다. (운영 표면은 영어, 사용자 답변과 차단 안내만 한국어로 산출됩니다.)"
T4-translation-pair-missing:
  ko: "단계 산출물 중 한국어 번역본이 누락되어 단계 전이가 차단되었습니다."
T4-english-original-tampered:
  ko: "영어 원본 산출물의 무결성 검증(frozen_sha256)에 실패했습니다 — 원본 변조가 감지되었습니다."
T4-translator-no-response:
  ko: "한국어 번역 서브에이전트의 응답이 없어 단계가 중단되었습니다."
# 7차 박제 (E30 신규 — D-01~D-10 fixed messages)
T4-translator-die-after-2-retries:
  ko: "한국어 번역 서브에이전트가 2회 재시도에도 응답하지 않아 해당 산출물 번역이 중단되었습니다."
T4-glossary-term-inconsistency-unresolvable:
  ko: "단계 내 산출물들의 한국어 번역 용어 일관성이 회복되지 않아 단계가 중단되었습니다."
T4-llm-advisory-threshold-breach:
  ko: "LLM 보조 평가 누적 경고가 임계를 넘었습니다 — 사용자 검토가 필요합니다. /reset-llm-advisory-threshold 명령으로 검토 완료 후 다음 단계 진행이 가능합니다."
T4-retranslation-queue-lock-contention:
  ko: "재번역 큐 동시 접근 잠금 충돌이 3회 발생하여 단계가 중단되었습니다 — 다시 시도해 주세요."
T4-exception-path-korean-leak:
  ko: "예외 처리 경로에서 한국어 누설이 감지되어 단계가 중단되었습니다."
T4-token-count-method-violation:
  ko: "Token 계산 방식 위반이 감지되어 단계가 중단되었습니다 — 외부 API 의존이 결정성을 해칩니다."
T4-wal-replay-hash-mismatch:
  ko: "이전 작업의 부분적 저장이 감지되었으나 상태 무결성 검증에 실패했습니다 — 사용자 수동 복구가 필요합니다."
T4-parent-adr-format-drift:
  ko: "상위 시스템의 결정 기록(ADR-01~08)이 자식 시스템에 정확히 전사되지 않아 빌드가 중단되었습니다."
T4-parallel-lane-timeout-recovery-failed:
  ko: "병렬 번역 레인 시간 초과 후 복구 재시도가 실패하여 해당 산출물 번역이 중단되었습니다."
```

> **★ 제1 목적 연결**: T4 fixed-string + PPC 즉시 escalation은 LLM이 실패의 원인일 때 cascade 방지.
>
> **Local-Execution Invariant**: 모든 fallback은 `${BUILD_HOME}` 내부.
>
> **SOT/RLM Preservation**: T1–T4는 audit.jsonl append만 — state.yaml 일부 필드(fallback_status)만 CAS update.

---

## §13. SOT Design

### §13.1 Five SOT files

| File | Writer | Pattern | Read access |
|---|---|---|---|
| `${BUILD_HOME}/.claude/state.yaml` | orchestrator | atomic CAS (E10) | all sub-agents (read-only); hooks (read-only) |
| `${BUILD_HOME}/.claude/assertions.jsonl` | orchestrator (via `q1_dispatcher --event=user_prompt`) | append-only + flock + SHA-256 chain | Step 14 [L1] reads `assertions_snapshot` cached field |
| `${BUILD_HOME}/.claude/audit.jsonl` | hook `q1_dispatcher --event=post_tool_use` + orchestrator (WAL — E10) | append-only + flock + ALCOA+ + SHA-256 chain | Step 18 inspector |
| `${BUILD_HOME}/.claude/corpus/index.yaml` | orchestrator (Step 3) | atomic | all agents |
| `${BUILD_HOME}/.claude/longitudinal/index.yaml` | orchestrator (Step 16 background) | atomic + advisory `<file>.lock` | all agents |

### §13.2 state.yaml schema (workflow.md L1481–1551 verbatim — immortal + E10 확장)

```yaml
# (workflow.md L1481–1551 모든 immortal 필드 보존 + E10 추가 필드)

version: <int>                                # E10 — monotonic, CAS field
parent_genome:
  source: AgenticWorkflow
  version: 2026-04-30
  inheritance: full-genome
  source_path: <realpath at copy-time>        # E1
  copy_ts_iso8601: <iso8601>                  # E1
  user_id: "<single user identifier>"

workflow:
  name: vaccine-bio-qa-consulting-agent
  current_phase: research | planning | implementation | operating
  current_step: 1..18
  status: pending | in_progress | completed | failed | abstained
  outputs: { step-1: ..., step-2: ..., ... }

autopilot: enabled
pacs: enabled

assertions_pointer: .claude/assertions.jsonl
audit_pointer: .claude/audit.jsonl
corpus_pointer: .claude/corpus/index.yaml
longitudinal_pointer: .claude/longitudinal/index.yaml

assertions_snapshot:                          # P1-1
  v5_threshold: <float>
  v6_dpi: <int>
  v7_media: <list>
  v8_answer_types: <dict>
  v10_single_user: <bool>
  snapshot_ts_iso8601: <str>
  assertions_last_hash: <str>

environment_check:
  ga-1_macos_arm64: pass | fail
  # ... ga-2 ~ ga-7
  disk_used_gb: <float>
  disk_threshold_gb: 50

decisions:
  order_round: { ... }
  phase0_combination:
    sub_agents: [q-comprehension, citation-gate, multi-verifier, recipient-formatter]
    hooks_unique: [block_destructive_commands, security_sensitive_file_guard, q1_dispatcher]
    slash: [build-prd, proceed-planning, inspector-demo]
    mcp: []
    skills_phase0: [agent-factory, fork-manager]   # E2 변경

# E10 — concurrency tracking
active_agents:                                # 동시 작동 agent 추적 — 수십 개 동시 가능
  - agent_id: <uuidv4>
    role: q-comprehension | citation-gate | ... | swarm-member-A | fork-F1-runner | ...
    step: <int>
    lane_path: outputs/<agent-id>/
    issued_ts_iso8601: <str>
    status: active | completed | timed_out | failed
lane_registry: { <agent-id>: { step, lane_path, ts, status } }

# E12 — quality execution mode
quality_extended:
  active: false                               # default OFF
  asserted_ts_iso8601: <str | null>
  asserted_by_user: <bool>

# E11 — PPC tracking (last check result cache; expanded to PPC-6/7 — E13/E14; E15·E17·E21 augmented — 4차)
ppc_last_check:
  ts_iso8601: <str>
  ppc_1_star: pass | fail
  ppc_1_change_intent: pass | fail       # E15 — augmented PPC-1 sub-gate (change-intent record present + complete)
  ppc_2_sot: pass | fail
  ppc_3_anchor: pass | fail
  ppc_4_ceiling: pass | fail
  ppc_5_rlm: pass | fail
  ppc_6_english_only: pass | fail        # E13
  ppc_7_translation_pair: pass | fail    # E14
  ppc_1_semantic_measurable: pass | fail | n/a  # E26 (5차 박제) — augmented PPC-1 sub-gate (semantic_score.combined_pass)
  ppc_7_glossary_versioned: pass | fail | n/a   # E25 (5차 박제) — augmented PPC-7 sub-gate (no stale pairs at step exit)
  failure_reason: <str | null>
  root_attribution: <str | null>         # E17 — highest-priority gate that failed (§25.10 partial-order)
  co_failures: <list>                    # E17 — lower-priority co-fires (recorded, not root)
  cross_section_ripple_lookup: pass | fail | n/a  # E16 — §22.4 matrix verification (n/a if no commit-equiv transition)
  llm_advisory_fail_no_block: <int>      # E21 — cumulative count since last review reset; nightly reviewed (§22.5)
  llm_advisory_fail_no_block_per_gate:   # E21 — per-PPC gate breakdown
    ppc_1: <int>
    ppc_2: <int>
    ppc_5: <int>
    ppc_6: <int>
    ppc_7: <int>
  # 7차 박제 (E30 — failure-path & SOT-race hardening)
  llm_advisory_review_reset_ts: <iso8601 | null>   # E30-D (D-04) — last reset timestamp; populated by /reset-llm-advisory-threshold slash command handler
  intra_step_consistency_check: pass | fail | n/a  # E30-C (D-10·TP-16) — last per-step check status (sub-routine D post-translation gate)
  parent_adr_transcription_status: complete | drift | n/a  # E30-H (D-08) — S0-prereq-B verbatim transcription validation status
  active_agent_step_entry_cleanup_count: <int>     # E30-A (D-05) — cumulative count of zombie active_agents released at step entry (formerly only at 24h cleanup)
  # 8차 박제 (E31 — Cross-Round Adversarial Continuum + Anchor-Priority Hardening)
  sc63_phase_thresholds_check: pass | fail | n/a   # E31-F (B5-1) — Phase-dependent SC-6.3 trilemma compliance per current_phase (n/a if not at SC-6.3 evaluation point)
  appendix_size_ratio_pct: <float>                 # E31-G (B5-5) — last measured appendix/body line ratio (nightly cron)
  appendix_rlm_layer_compliance: pass | fail | n/a # E31-I (C5-6) — last 3-tier (active/compressed/archive) layer policy compliance check

# 8차 박제 (E31-A — C5-7) — anchor priority conflict resolution log (orchestrator CAS write only — PPC-2)
anchor_conflict_resolution_log:
  # Append-only list — every multi-anchor violation resolution recorded
  # Example:
  # - { change_id: "<sha256>", violated_anchors: [6, 8], resolution: "anchor_1_direct_invocation", ts: "2026-MM-DDTHH:MM:SSZ" }

# 8차 박제 (E31-E·H — A5-6·C5-1) — anchor 8 invocation log (orchestrator CAS write only — PPC-2)
anchor8_invocation_log:
  # Append-only list — every anchor 8 5-step protocol invocation recorded
  # Example:
  # - round_n: 8
  #   criteria_matched: [star_receiving_blocked, anchor4_direct_violation]
  #   change_id: "<sha256>"
  #   body_section_target: "§1.3 anchor priority matrix"
  #   anchor7_compliant_areas: ["Appendix C cross-ref", "frontmatter notation"]
  #   ts: "2026-MM-DDTHH:MM:SSZ"

# 8차 박제 (E31-B — C5-3) — V-N decomposition governance state (sub-routine E)
vn_governance_state:
  vn_decomposition_sha256: <hex64>                 # current sha256 of VN_DECOMPOSITION MappingProxyType
  last_remap_ts_iso8601: <iso8601 | null>          # last successful atomic re-mapping timestamp
  last_remap_status: success | rolled_back | n/a   # last remap outcome (rolled_back = self-validation FAIL)
  last_remap_change_id: <str | null>               # change_id of last remap attempt
  cumulative_rollback_count: <int>                 # cumulative rollback count (drift detection metric)

# 8차 박제 (E31-C — A5-1) — Phase 0 Anthropic API outage state
phase0_outage_state:
  cumulative_outage_minutes_today: 0               # daily counter (reset at 00:00 UTC)
  last_outage_start_ts: <iso8601 | null>
  last_outage_end_ts: <iso8601 | null>
  breach_threshold_reached: false                  # set true on cumulative ≥ 15min/day
  daily_threshold_minutes: 15                      # ADR-50 — supersession trigger
  single_outage_threshold_minutes: 5               # ADR-50 — supersession trigger
  cumulative_outage_minutes_history: []            # last 7 days for nightly review

# 8차 박제 (E31-I — C5-6) — Appendix RLM rolling state
appendix_rlm_state:
  current_round_count: <int>                       # monotonic counter (e.g., currently 8 for 8차 박제)
  active_layer_rounds: [<int>, <int>]              # latest 2 round numbers (e.g., [7, 8])
  compressed_layer_rounds: [<int>, ...]            # 3+ rounds back (집계 줄만 보존)
  archive_layer_rounds: [<int>, ...]               # ≥ 5 rounds back (separate file 분리)
  last_archive_ts_iso8601: <iso8601 | null>
  archive_files: [<str>, ...]                      # paths to archive files (e.g., "prompt/prd-archive/reflection-rounds-1-to-3.md")

# E14 — Per-Step Korean translation pair coverage (orchestrator CAS write only — PPC-2)
# 5차 박제 (E25·E26 augmented): glossary_version_at_translation, semantic_score, stale fields added
translation_pairs:
  # Map: <step-id> → { <artifact_relpath> → pair_record }
  # Populated incrementally as orchestrator R8 invokes @translator per artifact.
  # per_step_translation_pair_check (§9.4) verifies coverage at every Step exit.
  # Example:
  # step-13:
  #   "outputs/step-13/answer.md":
  #     ko_path: "outputs/step-13/answer.md.ko.md"
  #     l11_pass: true
  #     frozen_sha256: "<hex64>"
  #     translator_agent_id: "<uuid>"
  #     ts: "2026-MM-DDTHH:MM:SSZ"
  #     # 5차 박제 (E25·E26)
  #     glossary_version_at_translation: <int>     # E25 — glossary_version at pair creation; compared to current on edit
  #     stale: false                                # E25 — set true when glossary_version_at_translation < current glossary_version
  #     semantic_score:                             # E26 — combined gate result (PPC-1 measurable)
  #       judge_score: 4                            #   median of N=3 judge invocations (0~5 scale)
  #       judge_scores_raw: [4, 4, 5]               #   raw scores; variance > 1 → llm_advisory_fail_no_block (§22.5)
  #       term_recall: 0.97                         #   deterministic glossary term recall (0.0~1.0)
  #       combined_pass: true                       #   (judge_score >= 4) AND (term_recall >= 0.95)

# 5차 박제 (E24) — Per-artifact translation subtask visibility
# orchestrator CAS write only — PPC-2
translation_subtasks:
  # Map: <step-id> → { <artifact_relpath> → subtask_record }
  # Populated by register_translation_subtask() BEFORE translator invocation (§3.3 sub-routine D).
  # TaskCreate(translation_subtask, parent=<step-id>) tracks subtask_id; TaskUpdate on completion.
  # Example:
  # step-13:
  #   "outputs/step-13/answer.md":
  #     subtask_id: "<TaskCreate id>"
  #     status: pending | in_progress | completed | failed
  #     translator_agent_id: "<uuid | null>"
  #     glossary_version_at_translation: <int>
  #     l11_pass: true | false | null
  #     semantic_score: { ... }                    # populated on completion (E26)
  #     ts: "2026-MM-DDTHH:MM:SSZ"

# 5차 박제 (E25) — Glossary versioning + retranslation queue
glossary_version: 1                              # monotonic counter; bumped on every glossary.yaml term add/remove/edit
retranslation_queue:                             # FIFO queue of stale pairs; drained at next Step entry (R19)
  # - { step_id: <int>, artifact_path: <str>, marked_stale_ts: <iso8601>, reason: "glossary_version_bump" }

answers_count: 0
fallback_status: normal | anthropic_outage | subscription_lapse | disk_full | resource_contention | orchestrator_timeout | swarm_collapse | ppc_failure | cas_conflict | fork_corruption | english_only_violation | translation_pair_missing | english_original_tampered | translator_no_response | change_intent_missing | cross_section_ripple_incomplete | dispatcher_priority_violation | ko_pair_helper_bypass | llm_advisory_threshold_breach | god_object_regression | translator_swarm_decision_violation | translation_subtask_orphaned | glossary_change_invalid | semantic_score_below_threshold | translator_skill_bypass | translator_command_race | translator_die_after_2_retries | glossary_term_intra_step_inconsistency | retranslation_queue_lock_contention | exception_path_korean_leak | token_count_method_violation | wal_replay_hash_mismatch | parent_adr_format_drift | parallel_lane_timeout_recovery_failed | anchor_priority_violation | vn_governance_violation | phase0_outage_threshold_breach | cross_ref_matrix_stale | anchor8_invocation_protocol_violation | sc63_phase_violation | appendix_size_threshold_breach | appendix_rlm_rolling_violation
adversarial_round: { round-1: pending }
inspector_demos: []
```

#### §13.2.1 audit.jsonl record types (E15·E16·E17·E21·E23 신설)

```jsonl
# E15 — change-intent record (every commit-equivalent transition)
{
  "event": "change-intent",
  "ts_iso8601": "...",
  "change_id": "<sha256 of changed files>",
  "classification": "bugfix | refactor | perf | feature | docs",
  "motivation": "<English single sentence — anchor ④ user input is allowed user_input_ko paraphrase>",
  "constraints": ["<English string>", "..."],
  "impact_set": [
    {"section": "§13.2", "kind": "schema-extension"},
    {"section": "§22.4", "kind": "ripple-row-add"},
    {"adr": "ADR-24", "kind": "new"}
  ],
  "ccp_classification": "ccp1 | ccp2 | ccp3",
  "actor_agent_id": "<orchestrator | sub-agent uuid>"
}

# E16 — cross-section-ripple-lookup record (every commit-equivalent transition)
{
  "event": "cross-section-ripple-lookup",
  "ts_iso8601": "...",
  "change_id": "<sha256>",
  "source_section": "§9.6",
  "sync_targets": ["§9.1", "§9.4", "§9.5", "§3.2 R8", "§3.2 R16", "§13.2", "§10.1", "§11.4 I-4", "§25.6-ter", "ADR-22"],
  "verified": ["§9.1", "§13.2", "§25.6-ter"],
  "missing": ["§9.4", "§9.5", "..."],   // non-empty → block
  "lookup_result": "complete | incomplete"
}

# E17 — ppc-check record (augmented from §25.8)
{
  "event": "ppc-check",
  "ts_iso8601": "...",
  "trigger": "pre_commit | pre_sot_write | pre_step_exit | pre_fork_absorb | post_swarm_absorb | session_start | phase_transition",
  "change_id": "<sha256>",
  "ordering_applied": ["PPC-1", "PPC-3", "PPC-2", "PPC-4", "PPC-6", "PPC-5", "PPC-7"],
  "root_attribution": "PPC-1 | ... | null",
  "co_failures": ["PPC-3", "..."],
  "ppc_1_star": "pass | fail",
  "ppc_1_change_intent": "pass | fail",
  "ppc_2_sot": "pass | fail",
  "ppc_3_anchor": "pass | fail",
  "ppc_4_ceiling": "pass | fail",
  "ppc_5_rlm": "pass | fail",
  "ppc_6_english_only": "pass | fail",
  "ppc_7_translation_pair": "pass | fail"
}

# E21 — llm-advisory-counter record (incremented when LLM advisory fails but deterministic passes)
{
  "event": "llm-advisory-fail-no-block",
  "ts_iso8601": "...",
  "gate": "PPC-1 | PPC-2 | PPC-5 | PPC-6 | PPC-7",
  "deterministic_result": "pass",
  "advisory_result": "fail",
  "cumulative_since_last_reset": <int>,
  "advisory_rationale": "<English — orchestrator self-rate output>"
}

# E24 — translator-swarm decision record (every Step entry to sub-routine D + every absorb)
{
  "event": "translator-swarm-decision",
  "ts_iso8601": "...",
  "step_id": <int>,
  "artifact_count": <int>,
  "cumulative_size_tokens": <int>,
  "mode_chosen": "sequential | parallel",
  "n_lanes": <int>,                              // 1 if sequential; min(artifact_count, 8) if parallel
  "scope": "step_exit | swarm | fork | skill | command"
}

# E24 — translator-swarm-spawn / translator-swarm-join (only when mode_chosen=parallel)
{
  "event": "translator-swarm-spawn",
  "ts_iso8601": "...",
  "step_id": <int>,
  "n_lanes": <int>,
  "partition_sizes": [<int>, ...]
}
{
  "event": "translator-swarm-join",
  "ts_iso8601": "...",
  "step_id": <int>,
  "success_count": <int>,
  "failure_count": <int>
}

# E25 — translation-pair-stale (every glossary version bump that orphans pairs)
{
  "event": "translation-pair-stale",
  "ts_iso8601": "...",
  "old_glossary_version": <int>,
  "new_glossary_version": <int>,
  "step_id": <int>,
  "artifact_relpath": "<str>"
}

# E26 — semantic-score-evaluation (every successful L1.1 PASS)
{
  "event": "semantic-score-evaluation",
  "ts_iso8601": "...",
  "artifact": "<en path>",
  "judge_score": <int 0-5>,
  "judge_scores_raw": [<int>, <int>, <int>],
  "term_recall": <float 0.0-1.0>,
  "combined_pass": <bool>,
  "step_id": <int>
}

# E26 — ppc-1-semantic-alarm (only when combined_pass=false; co-fires with PPC-1 root)
{
  "event": "ppc-1-semantic-alarm",
  "ts_iso8601": "...",
  "artifact": "<en path>",
  "semantic_score": { /* same as E26 record */ },
  "co_fire_priority": "PPC-1"
}

# E21 — nightly review event (reset trigger)
{
  "event": "llm-advisory-review-resolved",
  "ts_iso8601": "...",
  "reviewed_count": <int>,
  "reviewer_agent_id": "<orchestrator | reviewer>",
  "outcome": "resolved | escalated_to_user",
  "resets_counter": true
}

# E23 — enforce-ko-pair-helper events (§9.7)
{
  "event": "enforce-ko-pair-helper-enter | enforce-ko-pair-helper-exit | enforce-ko-pair-failure",
  "ts_iso8601": "...",
  "scope": "swarm | fork | step_exit",
  "step_id": <int>,
  "helper_call_id": "<uuid>",
  "artifact_count": <int>,
  "success_count": <int>,
  "failure_count": <int>
}
```

> 모든 record는 audit.jsonl에 append + ALCOA+ + SHA-256 chain. orchestrator 단독 emit (PPC-2 보존).

### §13.3 Atomic write code pattern (workflow.md L874–878 verbatim 보존 + CAS 추가)

```python
# YAML atomic write (basic — non-CAS files)
def sot_atomic_write_yaml(path, data):
    tmp = f"{path}.tmp"
    with open(tmp, 'w') as f:
        yaml.safe_dump(data, f, allow_unicode=True, sort_keys=False)
        f.flush(); os.fsync(f.fileno())
    os.rename(tmp, path)

# JSONL append (assertions, audit)
def append_jsonl(path, record, lock_timeout=5.0):
    with open(path, 'a') as f:
        try:
            fcntl.flock(f.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            t0 = time.time()
            while time.time() - t0 < lock_timeout:
                try:
                    fcntl.flock(f.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB); break
                except BlockingIOError:
                    time.sleep(0.05)
            else:
                audit_emit("lock-contention", path)
                raise LockContentionError(path)
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
        f.flush(); os.fsync(f.fileno())
        fcntl.flock(f.fileno(), fcntl.LOCK_UN)
```

### §13.4 Concurrency rules (immortal — workflow.md verbatim)

| Rule | Mechanism |
|---|---|
| Single SOT writer | Only orchestrator code path. Sub-agent / hook attempt → exit 2 (lane_isolation hook §6.2) |
| Swarm-member parallelism | Each member writes only to `outputs/swarm-<step>/<member-id>.md` |
| Hook concurrent appends | LOCK_EX 5s timeout → fail-fast on contention |
| Stop hook + UserPromptSubmit hook race | Advisory `<file>.lock` for index.yaml writes |

### §13.5 Concurrency Model (E10 — 5 메커니즘 신규 박제)

> **사용자 4축 (b) 직접 발현**: "수십 에이전트 동시 작동에도 데이터 불일치 0건". §13.4 *immortal rules*를 *결정성 강화 layer*로 보강.

#### §13.5.1 Agent ID UUIDv4

모든 sub-agent / swarm-member / fork-runner 호출 시 orchestrator가 UUIDv4 발급:

```python
def issue_agent_id(role, step):
    agent_id = uuid4()
    state['active_agents'].append({
        'agent_id': str(agent_id),
        'role': role,
        'step': step,
        'lane_path': f'outputs/{agent_id}/',
        'issued_ts_iso8601': now_iso8601(),
        'status': 'active'
    })
    sot_atomic_cas_write(state)
    return agent_id
```

session_start hook은 stale agent (24h+ active 미회수) 자동 cleanup.

#### §13.5.2 Lane Registry

```python
def lane_registry_issue(agent_id, step):
    lane_path = f"{BUILD_HOME}/outputs/{agent_id}/"
    os.makedirs(lane_path, exist_ok=True)
    state['lane_registry'][str(agent_id)] = {
        'step': step,
        'lane_path': lane_path,
        'issued_ts': now_iso8601(),
        'status': 'open'
    }
    sot_atomic_cas_write(state)
    return lane_path

def lane_registry_release(agent_id):
    state['lane_registry'][str(agent_id)]['status'] = 'closed'
    state['lane_registry'][str(agent_id)]['closed_ts'] = now_iso8601()
    # active_agents에서도 status 갱신
    for a in state['active_agents']:
        if a['agent_id'] == str(agent_id):
            a['status'] = 'completed'
    sot_atomic_cas_write(state)
```

#### §13.5.3 Write-Ahead Log (WAL) — E15 augmented (change_intent integration)

모든 SOT 쓰기 *전*에 audit.jsonl에 intent record, *후*에 commit record. **E15: 모든 intent record는 `change_intent` 필드를 의무 동반** — 누락 시 hook이 차단:

```python
def sot_write_with_wal(path, data, version, change_intent):
    """
    E15: change_intent argument is mandatory. Caller (sub-routine B sot-write) must
    construct change-intent (classification, motivation, impact_set, ccp_classification)
    BEFORE calling. The change-intent record is appended to audit.jsonl FIRST,
    then the WAL intent record references its change_id.
    """
    if change_intent is None or not _change_intent_complete(change_intent):
        audit_emit("change-intent-missing", path=path, version=version)
        raise ChangeIntentMissingError(path=path)                 # E15 — block before any write

    # E15 — append change-intent record
    change_id = sha256(yaml.safe_dump(change_intent['impact_set']) + change_intent['motivation'])
    change_intent_record = {
        'event': 'change-intent',
        'ts_iso8601': now_iso8601(),
        'change_id': change_id,
        **change_intent
    }
    append_jsonl(audit_jsonl, change_intent_record)

    # E16 — verify ripple-map lookup completed for this change_id
    if not _ripple_lookup_complete(change_id):
        audit_emit("cross-section-ripple-incomplete", change_id=change_id)
        raise CrossSectionRippleIncompleteError(change_id=change_id)   # E16 — block

    # WAL intent (E10 + E15: references change_id)
    intent_record = {
        'event': 'sot-write-intent',
        'path': path,
        'version_from': version,
        'version_to': version + 1,
        'delta_hash': sha256(yaml.safe_dump(data)),
        'change_id': change_id,                                   # E15 — links WAL to change-intent
        # E30-G (D-09) — idempotent auto-replay 가능 필드:
        'state_hash_before': sha256(open(path, 'rb').read()).hexdigest(),
        'state_hash_after': sha256(yaml.safe_dump(data).encode('utf-8')).hexdigest(),
        'ts': now_iso8601()
    }
    append_jsonl(audit_jsonl, intent_record)

    new_version = sot_atomic_cas_write(path, data, version)        # §13.5.4

    commit_record = {
        'event': 'sot-write-commit',
        'path': path,
        'version_to': new_version,
        'delta_hash': sha256(yaml.safe_dump(data)),
        'change_id': change_id,                                   # E15 — links commit to change-intent
        'matches_intent': True,
        'ts': now_iso8601()
    }
    append_jsonl(audit_jsonl, commit_record)
    return data, new_version


def _change_intent_complete(ci):
    """E15 — required fields check."""
    required = {'classification', 'motivation', 'constraints', 'impact_set', 'ccp_classification'}
    return required.issubset(ci.keys()) and \
           ci['classification'] in {'bugfix', 'refactor', 'perf', 'feature', 'docs'} and \
           ci['ccp_classification'] in {'ccp1', 'ccp2', 'ccp3'} and \
           isinstance(ci['impact_set'], list) and len(ci['impact_set']) >= 1


def _ripple_lookup_complete(change_id):
    """E16 — verify cross-section-ripple-lookup event present + missing[] empty."""
    last_lookup = read_audit_tail_event('cross-section-ripple-lookup', filter={'change_id': change_id})
    if last_lookup is None:
        return False
    return last_lookup.get('lookup_result') == 'complete' and len(last_lookup.get('missing', [])) == 0
```

크래시 시 `intent` 있고 `commit` 없는 record 발견 → session_start에서 partial-write 검출 + 사용자 비기술 안내.

#### §13.5.4 Versioned state.yaml + Compare-And-Swap (CAS)

```python
def sot_atomic_cas_write(path, new_data, expected_version):
    """
    Read current version. If != expected_version → conflict (someone else wrote).
    Else write with version = expected_version + 1.
    """
    with file_lock(path + '.cas-lock', timeout=5.0):
        current = yaml.safe_load(open(path))
        if current['version'] != expected_version:
            audit_emit('cas-conflict',
                       expected=expected_version,
                       actual=current['version'])
            raise CASConflictError(expected=expected_version, actual=current['version'])
        new_data['version'] = expected_version + 1
        sot_atomic_write_yaml(path, new_data)
    return new_data['version']
```

CAS conflict는 *발생할 수 없음* (orchestrator 단독 쓰기) — 발생 시 즉시 audit + T4 abstain.

#### §13.5.5 Lane Isolation Hook (PostToolUse)

`q1_dispatcher.py --event=post_tool_use` 분기 (§6.2):

```python
def lane_isolation_violation(tool_input, caller_agent_id):
    if caller_agent_id == 'orchestrator':
        return 0  # exempt
    write_path = tool_input.get('file_path') or tool_input.get('path')
    if not write_path:
        return 0
    expected_lane = state['lane_registry'][caller_agent_id]['lane_path']
    if not write_path.startswith(expected_lane):
        audit_emit('lane-isolation-violation',
                   caller=caller_agent_id,
                   attempted=write_path,
                   allowed_lane=expected_lane)
        print(json.dumps({
            'decision': 'block',
            'reason': '에이전트 격리 위반이 감지되어 차단되었습니다.'
        }))
        sys.exit(2)
    return 0
```

#### §13.5.6 Concurrency invariants (5 mechanisms 합쳐서)

| Invariant | Mechanism | Test |
|---|---|---|
| 단일 쓰기 보장 | orchestrator 외 caller_id의 SOT write 시도 → exit 2 | §15.3 row 11 |
| Lane 격리 | sub-agent의 자기 lane 외 write 시도 → exit 2 | §15.3 row 12 |
| 동시성 충돌 검출 | CAS conflict 발생 시 즉시 audit + T4 | §15.3 row 13 |
| Crash 복구 | session_start에서 WAL intent without commit 검출 | §15.3 row 14 |
| Stale agent 정리 | 24h+ active 미회수 agent_id session_start cleanup | §15.3 row 15 |

#### §13.5.7 Python Hardcode invariants (E29 신설 — 사용자 새 절대 기준 m 박제)

> **시니어 아키텍트 30년차 관점 (E29)**: §13.5.1~5의 5 메커니즘은 *결정성·반복성·할루시네이션 위험* 3축 모두 HIGH인 P1 항목. 단 하나의 mechanism이라도 LLM 휴리스틱·외부 라이브러리 의존을 도입하면 SOT 무결성 붕괴. Python stdlib만으로 구현 강제.

| Mechanism | Python stdlib 강제 | 외부 의존 금지 | 검증 |
|---|---|---|---|
| Agent ID issuance (§13.5.1) | `uuid.uuid4()` (`import uuid` 만) | 외부 ID generator 라이브러리 0건 | `validate_python_hardcode.py` (S33) AST scan |
| Lane Registry (§13.5.2) | `pathlib.Path`, `os.makedirs(exist_ok=True)`, `dict` mutation은 orchestrator 단독 | 외부 DB·KV store·redis 0건 | S33 |
| WAL (§13.5.3) | `json.dumps()` + file append + `hashlib.sha256(b).hexdigest()` (UTF-8) | 외부 ledger 라이브러리 0건 | §15.3 row 41 (encoding test) |
| CAS (§13.5.4) | `fcntl.flock`(POSIX) + `yaml.safe_load`/`safe_dump` + `os.replace(tmp, target)` (POSIX atomic) | `shutil.move` 0건 (cross-FS non-atomic 위험) | §15.3 row 14 |
| Lane Isolation Hook (§13.5.5) | `pathlib.Path.relative_to()`로 prefix 검증 + `dict` lookup. 정규식 사용 시 `re.fullmatch` 정적 패턴만 | 외부 path 라이브러리 0건; LLM "path semantically belongs to lane" 0건 | §15.3 row 12 |
| change_intent enum (E15) | `frozenset({"bugfix","refactor","perf","feature","docs"})` immortal literal + `frozenset({"ccp1","ccp2","ccp3"})` | LLM "classify this change" 0건 | §15.3 row 29 + S17.8 |
| Hash encoding | `data.encode('utf-8')` 명시 — `bytes()` 빈 인자나 platform default 0건 | locale 의존 0건 | §15.3 row 41 신설 |

> **★ 제1 목적 연결**: 5 메커니즘 합산이 V-5·V-6·V-7·V-8 단언값이 *수십 에이전트 동시 작동*에도 침범되지 않음을 결정적으로 보장. E29 박제로 Python 자체의 *결정성*까지 강제 — 외부 라이브러리·LLM 휴리스틱이 *조용히* 결정성을 약화시키는 시나리오 0건.
>
> **Local-Execution Invariant**: 모든 메커니즘은 로컬 FS + flock + CAS — 외부 통신 0건.
>
> **SOT/RLM Preservation**: 본 §13.5 전체가 단일 쓰기 *강화* layer — 다중 쓰기 허용 0건.

#### §13.5.8 retranslation_queue.lock — Multi-Writer Race Hardening (E30-B 신설 — 사용자 메타 원칙 n / D-02)

> **시니어 아키텍트 30년차 관점 (E30-B)**: §13.5의 5 메커니즘은 *state.yaml 전체*에 대한 CAS 보호이지만, `state.yaml.retranslation_queue` 필드는 *논리적으로 독립된 하위 구조*다. `glossary_change_invalidate` hook이 enqueue 작업을 수행하는 동안 sub-routine D `drain_retranslation_queue`가 동시 진행 시, CAS는 *전체 state.yaml*에 대한 version 비교만 수행하므로 *queue 필드에 대한 더 미세한 race*는 차단되지 않는다. 본 §13.5.8이 *queue 전용 락 layer*.

##### §13.5.8.1 Lock 위치 + 스키마

| 항목 | 값 |
|---|---|
| Lock 파일 | `${BUILD_HOME}/.claude/state.yaml.retranslation_queue.lock` |
| Lock 메커니즘 | `fcntl.flock(fd, fcntl.LOCK_EX)` (POSIX advisory; macOS·Linux 둘 다 동작) |
| Timeout | 5.0s (5s polling at 50ms interval); 초과 시 `BlockingIOError` → 3 retry → T4 `T4-retranslation-queue-lock-contention` |
| Lock 획득 의무 caller | (a) `drain_retranslation_queue(step_id)` (sub-routine D — §3.3), (b) `glossary_change_invalidate()` hook의 enqueue path (§6.2) — *둘 다 강제* |
| Lock 미획득 시 | `q1_dispatcher.py --event=post_tool_use` 분기 `retranslation_queue_lock_violation()` (§6.2 / P7.7) → exit 2 |

##### §13.5.8.2 Lock 획득·해제 패턴 (Python stdlib only — E29 정합)

```python
def with_queue_lock(operation_callable, step_id, timeout_s=5.0):
    """
    E30-B (D-02): Acquire fcntl.flock on retranslation_queue.lock for atomic enqueue or drain.
    Pattern: open → flock(LOCK_EX|LOCK_NB) → polling retry on BlockingIOError → execute → flock(LOCK_UN).
    """
    queue_lock_path = f"{BUILD_HOME}/.claude/state.yaml.retranslation_queue.lock"
    Path(queue_lock_path).touch(exist_ok=True)
    with open(queue_lock_path, "r+") as lockfile:
        try:
            fcntl.flock(lockfile.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            t0 = time.time()
            acquired = False
            while time.time() - t0 < timeout_s:
                try:
                    fcntl.flock(lockfile.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                    acquired = True
                    break
                except BlockingIOError:
                    time.sleep(0.05)
            if not acquired:
                emit_audit("queue-lock-contention",
                           path=queue_lock_path, step_id=step_id, timeout_s=timeout_s)
                raise QueueLockContentionError(queue_lock_path)
        # Audit acquisition for hook verification (P7.7)
        emit_audit("queue-lock-acquired",
                   path=queue_lock_path, step_id=step_id,
                   ts=now_iso8601(), holder_pid=os.getpid())
        try:
            result = operation_callable()                       # actual enqueue or drain
        finally:
            fcntl.flock(lockfile.fileno(), fcntl.LOCK_UN)
            emit_audit("queue-lock-released",
                       path=queue_lock_path, step_id=step_id, ts=now_iso8601())
    return result
```

##### §13.5.8.3 Hook verification (E30-B 정합)

| Hook | 검증 |
|---|---|
| `q1_dispatcher.py --event=post_tool_use` (path=state.yaml + field=retranslation_queue[*]) → `retranslation_queue_lock_violation()` (P7.7) | audit.jsonl tail에 `queue-lock-acquired` event present + writer agent_id + timestamp ≤ 5s prior to write. 미존재 시 exit 2 (silent corruption 위험 차단) |
| `glossary_change_invalidate` enqueue 호출 시 lock 미획득 | hook 자체가 lock 획득 후 enqueue 의무 — lock 미획득 enqueue는 정적 분석으로 차단 (S33 `validate_python_hardcode.py` AST scan) |

##### §13.5.8.4 Concurrency invariants (§13.5.6 augmented)

| Invariant | Mechanism | Test |
|---|---|---|
| (E30-B) retranslation_queue 다중 writer 차단 | `with_queue_lock()` MANDATORY at enqueue + drain | §15.3 row 47 (race injection — concurrent enqueue+drain produces lock contention error, never silent corruption) |
| (E30-B) Lock contention 후 retry policy | 3회 polling retry (5s each); 모두 실패 시 T4 `T4-retranslation-queue-lock-contention` | §15.3 row 47 |
| (E30-B) Lock 해제 누락 (crash 시 cleanup) | session_start hook이 stale lock detection (`*.lock` mtime > 60s + holder_pid 미존재) → audit + 자동 release | §15.3 row 14 augmented |

> **★ 제1 목적 연결**: queue.lock이 *V-1 답변 generation의 핵심 path (translation_pairs)*가 silent corruption으로 약화되는 시나리오를 차단 — 사용자 절대 기준 (b) 데이터 불일치 0건의 *깊은 layer 강화*.
>
> **Local-Execution Invariant**: lock 파일 + flock 모두 로컬 FS — 외부 통신 0건.
>
> **SOT/RLM Preservation**: queue lock은 SOT *내부 필드* 보호 추가 layer — orchestrator 단독 쓰기 invariant (§13.4)은 그대로 유지.

#### §13.5.9 audit.jsonl Multi-Writer Ordering Determinism (9th Senior-Reflection 정정 — C-2.2 / 신규 E-lock 추가 0건 — §13.5 augmentation)

> **시니어 아키텍트 30년차 관점 (C-2.2)**: §13.1 audit.jsonl 표는 두 writer를 명시 — orchestrator(WAL emit) + hook `q1_dispatcher --event=post_tool_use`. flock + SHA-256 chain은 *append race*는 차단하나, *동일 tool-event*에 두 writer가 emit 시 chain 순서가 wall-clock에 의존 → cross-platform 비결정성 발생 가능 (macOS HFS+ vs APFS, Linux ext4 mtime resolution 상이). 본 §13.5.9가 *순서 결정성 invariant* — 두 writer 동시 진입 시 chain hash 일관 확보.

##### §13.5.9.1 Schema augment (audit.jsonl record 모든 entry 의무 필드)

| 필드 | 타입 | 의미 | Source |
|---|---|---|---|
| `event_ts_ns` | int (monotonic_ns since epoch) | `time.monotonic_ns()` at emit point — Python stdlib only (E29 정합) | 모든 emit caller |
| `source` | enum {`orchestrator`, `hook`} | emitter source identity | orchestrator R-시리즈 호출은 `orchestrator`, q1_dispatcher 호출은 `hook` |
| `source_priority` | int (0 = orchestrator, 1 = hook) | derived for chain ordering | helper 함수에서 `source` 기반 deterministic mapping |

##### §13.5.9.2 Chain entry tuple ordering (deterministic Python — E29 정합)

```python
# ${BUILD_HOME}/.claude/orchestrator-runbook.md — Python region (C-2.2 invariant)
SOURCE_PRIORITY: MappingProxyType = MappingProxyType({"orchestrator": 0, "hook": 1})

def audit_chain_compute_sha256(entries: list[dict]) -> str:
    """C-2.2: deterministic chain hash. Sort by (event_ts_ns, source_priority).
    동시 ts_ns 시 orchestrator 선행 강제. Python stdlib only."""
    sorted_entries = sorted(
        entries,
        key=lambda e: (e["event_ts_ns"], SOURCE_PRIORITY[e["source"]])
    )
    h = hashlib.sha256()
    for e in sorted_entries:
        h.update(json.dumps(e, sort_keys=True, separators=(",", ":")).encode("utf-8"))
    return h.hexdigest()
```

##### §13.5.9.3 Test invariant (§15.3 row augment 의무)

| Invariant | Test | Coverage |
|---|---|---|
| (C-2.2) Concurrent emit ordering 결정성 | 1 orchestrator + 1 hook 동일 trigger 동시 진입 100 iteration → chain SHA-256 결정성 (zero variation across runs, cross-platform fixture parity macOS+Linux) | §15.3 row 14 augmented unit ≥3 신규 |
| (C-2.2) `event_ts_ns` 의무 필드 누락 차단 | 누락 entry append 시도 → q1_dispatcher post_tool_use validator exit 2 | §15.3 row 14 augmented unit ≥2 신규 |

##### §13.5.9.4 Concurrency invariants (§13.5.6 augmented)

| Invariant | Mechanism | Test |
|---|---|---|
| (C-2.2) audit.jsonl multi-writer 순서 결정성 | 모든 emit 의무 3 필드 박제 + chain hash sorted tuple computation | §15.3 row 14 augmented |
| (C-2.2) 동시 emit 시 orchestrator 선행 | `source_priority` 결정성 mapping (`orchestrator=0` < `hook=1`) | 동일 |

> **★ 제1 목적 연결**: audit chain *결정성*이 V-1 답변 generation의 *증거 chain*을 cross-platform 일관 확보 — 사용자 절대 기준 (b) 데이터 불일치 0건 + Step 18 inspector replay 정합.
>
> **Local-Execution Invariant**: `time.monotonic_ns()` + `hashlib.sha256` Python stdlib only — 외부 의존 0건.
>
> **SOT/RLM Preservation**: chain 순서 결정성이 SOT 무결성 *깊은 layer 강화* — orchestrator 단독 쓰기 invariant (§13.4)는 *append-only chain* 측면에서 두 writer 허용이나 *순서*가 결정성으로 박제되어 invariant 유지.

---

## §14. RLM (Recursive Language Model) Preservation — E9 Dual-Layer

> **사용자 4축 (c) 절대 기준**: "RLM 패턴 절대 유지". 본 섹션 = 자식 시스템도 부모 RLM 패턴 *완전 발현*하는 코드 청사진.

### §14.1 Parent vs Child RLM separation (immortal)

| RLM facet | Parent (this repo) | Child (`~/QAConsulting/`) |
|---|---|---|
| Index | `.claude/context-snapshots/knowledge-index.jsonl` | (자식 자체 별도 index — §14.4) |
| Sessions | `.claude/context-snapshots/sessions/` | (자식 자체 별도 sessions — §14.4) |
| Restore on session start | parent `restore_context.py` | child `q1_dispatcher.py --event=session_start` (d) RLM-L1 + (e) RLM-L2 |
| Egress | local only | local only |

### §14.2 Build-time guarantee (immortal)

자식 빌드 시(Step 11), 자식은 *런타임에* 부모 `knowledge-index.jsonl`을 읽지 않음. 부모 RLM 무결성 유지. 강제 메커니즘 = `parent_genome.source_path`는 *복사 시점 realpath*만 사용.

### §14.3 Session continuity inheritance (immortal)

자식은 부모의 frozen-copied scripts를 사용하되 *자체 디렉터리 트리*에 snapshot 저장.

### §14.4 RLM Dual-Layer (E9 신규 박제)

자식 시스템은 부모 RLM 패턴을 *2 layer*로 발현. 두 layer는 별도 storage이지만 *동일 패턴*.

#### §14.4.1 RLM-L1: Claude Code 세션 continuity (parent pattern verbatim)

| 항목 | 자식 발현 |
|---|---|
| 위치 | `${BUILD_HOME}/.claude/context-snapshots/` |
| 구성 | `latest.md` (sessionend snapshot) + `sessions/<session-id>.md` + `knowledge-index.jsonl` |
| 작성 hook | `q1_dispatcher.py`의 stop / session_end / precompact 분기 (parent's `generate_context_summary.py` + `save_context.py` 직접 호출) |
| 복원 hook | `q1_dispatcher.py --event=session_start` (d) 분기 (parent's `restore_context.py` 직접 호출) |
| 패턴 | parent verbatim (frozen copy — Step 11 S5에서 복사) |

#### §14.4.2 RLM-L2: V-1 답변 longitudinal index (자식 도메인 고유)

| 항목 | 자식 발현 |
|---|---|
| 위치 | `${BUILD_HOME}/.claude/longitudinal/` |
| 구성 | `index.yaml` (per-question metadata + cross-references) + `answers/<question-id>/` (개별 답변 longitudinal record) |
| 작성 hook | `q1_dispatcher.py --event=stop` 운영 모드 분기 (T2-C trio — workflow.md Step 16) |
| 복원 hook | `q1_dispatcher.py --event=session_start` (e) 분기 — index integrity 검증 |
| 패턴 | parent RLM 패턴을 V-1 longitudinal 본질로 발현 — *next_weapon* 누적, *answer cross-reference*, *6mo+ 동거 archive* |

#### §14.4.3 두 layer의 공통 RLM 패턴 (immortal preservation)

| 패턴 요소 | L1 발현 | L2 발현 |
|---|---|---|
| Incremental knowledge archive | `knowledge-index.jsonl` (session-level) | `longitudinal/index.yaml` (question-level) |
| Snapshot at trigger | sessionend / precompact / stop | stop (operating mode + answer emitted) |
| Restore on session start | `[CONTEXT RECOVERY]` injection | `longitudinal index integrity` check + V-1 cumulative state |
| Knowledge cross-reference | tag-based grep queries (parent's RLM) | question_id-based cross-reference (child's domain) |
| Forbidden | egress, parent file mutation | egress, RLM cross-contamination |

#### §14.4.4 Dual-layer invariants

| Invariant | Mechanism |
|---|---|
| L1 ≠ L2 separation | 별도 디렉터리 + 별도 hook 분기 + 별도 schema |
| L1 inherits parent pattern verbatim | Step 11 S5에서 parent scripts frozen copy + 자식 내부 호출 |
| L2 enacts parent pattern in V-1 domain | T2-C hook trio가 longitudinal index를 *증분* 갱신 |
| Both layers active throughout child lifetime | session_start hook에서 L1 + L2 *모두* 검증 — 한 layer만 활성 시 audit "rlm-layer-degraded" + 사용자 안내 |
| PPC-5 enforces both | E11 PPC-5 = "RLM dual-layer 보존" 게이트 |

> **★ 제1 목적 연결**: V-1 (QA 업무 중 6mo–7y 동거 본질) 본질이 L2에서 직접 발현 + L1이 메타-세션 continuity를 보장 → 사용자 longitudinal 동반자 경험이 *코드 layer로 결정적 보존*.
>
> **Local-Execution Invariant**: L1·L2 모두 `${BUILD_HOME}` 내부.
>
> **SOT/RLM Preservation**: 본 §14 전체가 (c) 사용자 절대 기준의 코드 발현. PPC-5가 모든 코드 변경 시 검증.

---

## §15. TDD Strategy

### §15.1 Framework choice (E3)

`pytest` + `pytest-cov`. 로컬 인스톨 (anchor ② safe). Per-file test-first (E7).

### §15.2 Test layout

```
${BUILD_HOME}/.claude/hooks/scripts/_test_q1_dispatcher.py
${BUILD_HOME}/.claude/hooks/scripts/_test_validate_citation_faithfulness.py
${BUILD_HOME}/.claude/hooks/scripts/_test_validate_translation_verbatim_preservation.py
${BUILD_HOME}/.claude/hooks/scripts/_test_lane_isolation_violation.py        # E10
${BUILD_HOME}/.claude/hooks/scripts/_test_verify_orchestrator_caller.py      # E10·PPC-2
${BUILD_HOME}/.claude/hooks/scripts/_test_english_only_violation.py          # E13·PPC-6
${BUILD_HOME}/.claude/hooks/scripts/_test_translation_pair_missing.py        # E14·PPC-7
${BUILD_HOME}/tests/translation/test_per_step_translation_pair.py            # E14
${BUILD_HOME}/tests/translation/test_english_original_frozen.py              # E14
${BUILD_HOME}/tests/translation/test_translation_pairs_schema.py             # E14
${BUILD_HOME}/tests/translation/test_swarm_output_ko_pair.py                 # E14·§10.1
${BUILD_HOME}/tests/translation/test_fork_absorb_ko_pair.py                  # E14·§11.4 invariant I-4
${BUILD_HOME}/tests/translation/test_yaml_json_translator_schema_preserve.py # E14·§9.1 YAML/JSON note
${BUILD_HOME}/tests/english_only/test_internal_narration_english.py          # E13
${BUILD_HOME}/tests/english_only/test_whitelist_5_channels.py                # E13
${BUILD_HOME}/tests/agents/test_<each-agent>_schema.py
${BUILD_HOME}/tests/skills/test_agent_factory.py                             # E2
${BUILD_HOME}/tests/skills/test_fork_manager.py                              # E2
${BUILD_HOME}/tests/sot/test_sot_round_trip.py
${BUILD_HOME}/tests/sot/test_atomic_write.py
${BUILD_HOME}/tests/sot/test_cas_conflict.py                                 # E10
${BUILD_HOME}/tests/sot/test_wal_intent_commit.py                            # E10
${BUILD_HOME}/tests/concurrency/test_active_agents_lifecycle.py              # E10
${BUILD_HOME}/tests/concurrency/test_lane_isolation.py                       # E10
${BUILD_HOME}/tests/concurrency/test_stale_agent_cleanup.py                  # E10
${BUILD_HOME}/tests/forks/test_fork_lifecycle.py
${BUILD_HOME}/tests/forks/test_fork_corruption_detection.py                  # E4
${BUILD_HOME}/tests/swarms/test_swarm_lifecycle.py
${BUILD_HOME}/tests/fallback/test_fallback_ladder.py
${BUILD_HOME}/tests/fallback/test_t3_user_response_timeout.py                # E6
${BUILD_HOME}/tests/rlm/test_dual_layer_preservation.py                      # E9
${BUILD_HOME}/tests/rlm/test_l1_session_continuity.py                        # E9
${BUILD_HOME}/tests/rlm/test_l2_longitudinal_integrity.py                    # E9
${BUILD_HOME}/tests/ppc/test_ppc_1_star_violation.py                         # E11
${BUILD_HOME}/tests/ppc/test_ppc_2_sot_writer_violation.py                   # E11
${BUILD_HOME}/tests/ppc/test_ppc_3_anchor_violation.py                       # E11
${BUILD_HOME}/tests/ppc/test_ppc_4_ceiling_violation.py                      # E11
${BUILD_HOME}/tests/ppc/test_ppc_5_rlm_violation.py                          # E11
${BUILD_HOME}/tests/quality_extended/test_watchdog_disable.py                # E12
${BUILD_HOME}/tests/quality_extended/test_user_assertion_required.py         # E12
${BUILD_HOME}/tests/integration/test_step_12_first_answer.py
${BUILD_HOME}/tests/integration/test_step_13_9stage.py
${BUILD_HOME}/tests/integration/test_step_14_4layer.py
${BUILD_HOME}/tests/integration/test_dozens_of_agents_concurrent.py          # 사용자 4축 (b) — 수십 에이전트 동시 작동 검증
```

### §15.3 Test type matrix (per artifact class)

| # | Artifact | Test type | Trigger | Failure → |
|---|---|---|---|---|
| 1 | Hook scripts | unit (black-box stdin/stdout JSON) | pre-commit | block commit |
| 2 | Sub-agent `*.md` | schema test | Step 11 build verification | regenerate |
| 3 | SOT round-trip | parse → dict → emit → re-parse | every SOT write | rollback |
| 4 | Verification gates | property tests (known-good PASS / known-bad FAIL) | Step 14 release + nightly | release blocked |
| 5 | Fallback paths | scenario tests (T1–T4 + 60s timeout + PPC FAIL) | pre-Phase-3 + on rule change | block Phase 3 |
| 6 | Forks | integration (snapshot identity + scratch + absorption + corruption) | per use-case + on fork-manager change | block fork |
| 7 | Swarms | integration (parallel join + deterministic absorption sort) | per swarm + nightly | block swarm |
| 8 | E2E first-answer | integration test for Step 12 | pre-release | block release |
| 9 | agent-factory | determinism test (same input → same output) | per skill change | block skill |
| 10 | fork-manager | invariant test (I-1·I-2·I-3) | per skill change | block skill |
| 11 | E10 SOT single writer | exit 2 if non-orchestrator caller_id writes state.yaml | pre-commit | block commit |
| 12 | E10 lane isolation | exit 2 if agent writes outside own lane | pre-commit | block commit |
| 13 | E10 CAS conflict | T4 abstain on version mismatch | nightly | block release |
| 14 | E10 WAL recovery | session_start detects intent-without-commit | session_start every | block session if uncommitted intent ≥ N |
| 15 | E10 stale agent cleanup | 24h+ active agents removed at session_start | nightly | (silent cleanup + audit) |
| 16 | E9 RLM L1 | session_start restores [CONTEXT RECOVERY] | session_start every | T4 abstain |
| 17 | E9 RLM L2 | longitudinal index integrity at session_start | session_start every | T4 abstain |
| 18 | E11 PPC-1~5 | per-PPC scenario tests | every code change | block change |
| 19 | E12 watchdog disable | Quality-Extended ON → no timeout | per skill change | block skill |
| 20 | E12 assertion guard | Quality-Extended cannot auto-enter | nightly | block change |
| 21 | **수십 에이전트 동시 작동 (사용자 4축 b)** | spawn 50 dummy agents concurrently → no SOT corruption | pre-Phase-3 + nightly | block Phase 3 entry |
| 22 | **E13 english-only violation (PPC-6)** | Hangul codepoint scan in restricted SOT/audit/WAL/assertions/Task fields → exit 2; whitelist channels (user_input_ko / fixed-table reference / *.ko.md / glossary Korean term / E6 Korean confirmation echo) PASS; sandwich pattern PASS | pre-commit + nightly | block commit |
| 23 | **E14 per-step translation pair coverage (PPC-7)** | enumerate outputs/<step-id>/* artifacts → all have *.ko.md companion + state.yaml.translation_pairs entry + l11_pass=true | every Step exit (orchestrator R16) | block step transition (T4) |
| 24 | **E14 frozen English original integrity** | chmod 0444 enforced; sha256 recomputed at Step exit matches frozen_sha256 | every Step exit | T4 + PPC-1 신성성 alarm |
| 25 | **E14 swarm output ko pair (§10.1)** | swarm member outputs have *.ko.md companion after swarm_absorb | every swarm exit | T4 |
| 26 | **E14 fork absorb ko pair (§11.4 I-4)** | fork outputs have *.ko.md companion + translation_pairs record before fork_delete | every fork absorb | T4 + audit "fork-translation-pair-missing" |
| 27 | **E14 YAML/JSON schema preservation by translator** | translator output of YAML/JSON sources preserves all keys verbatim; only string values translated; schema diff = 0 nodes | per artifact + nightly | retranslate queued |
| 28 | **E13/E14 5 whitelist channels exhaustiveness** | only 5 documented Korean output channels active; new channel addition requires ADR | static analysis on PR | block PR |
| 29 | **E15 change-intent record presence (PPC-1 augmented)** | every commit-equivalent transition: audit.jsonl has `change-intent` record matching change_id, with all required fields complete (`classification`·`motivation`·`constraints`·`impact_set`·`ccp_classification`); fields domain validation (classification ∈ enum, ccp_classification ∈ enum) | pre-commit + every SOT write | block commit + T4 |
| 30 | **E16 cross-section-ripple-lookup completeness** | every commit-equivalent transition: audit.jsonl has `cross-section-ripple-lookup` event with `missing[]` empty + `lookup_result == "complete"`; column lookup against §22.4 matrix is deterministic + verified[] equals expected sync_targets | pre-commit + every SOT write | block commit + T4 |
| 31 | **E17 PPC partial-order + interaction matrix determinism** | given a co-fire scenario (PPC-1 + PPC-3 both fail), `root_attribution` MUST be the higher-priority gate (PPC-1) per §25.10; co_failures[] MUST contain the rest in priority order; idempotent across runs | every PPC self-check + nightly | block change |
| 32 | **E18 orchestrator 4-sub-routine seam** | `orchestrator_loop` calls only the 4 named sub-routines (lifecycle / sot-write / ppc-self-check / translation-pairing) + watchdog/exception path; no inline mutation of fork/swarm/leaf/translator state outside these seams; static AST analysis on `orchestrator-runbook.md` Python region | per change to §3.3 + nightly | block change (god-object regression) |
| 33 | **E19 dispatcher branch priority + short-circuit** | given multi-violation tool_input (e.g., orchestrator-caller violation + lane-isolation violation simultaneously), `q1_dispatcher` short-circuits at higher-priority branch (P1 verify_orchestrator_caller) + audit `short_circuit_skipped[]` correctly enumerates P2~P7; idempotent | per change to §6.5 + nightly | block change |
| 34 | **E20 translation pairing SoT sync** | given a TP-N invariant edit in §9.6, all 9 reference sites (§9.1·§9.4·§9.5·R8·R16·§13.2·§10.1·§11.4 I-4·§25.6-ter·ADR-22) reflect the change OR audit "translation-pairing-sot-drift" + block PR | per §9.6 edit + weekly | block PR |
| 35 | **E21 LLM advisory false-negative threshold** | given cumulative `llm_advisory_fail_no_block` count for any single PPC gate ≥ 5 since last reset AND no `llm-advisory-review-resolved` event, next Step entry is blocked until human review | nightly + at every Step entry | block step entry |
| 36 | **E22 sub-agent vs agent-teams decision tree** | every new sub-agent or swarm addition has ADR with explicit Q1~Q5 (§2.4-bis) decision rationale + ceiling check; rationale containing "speed" or "token saving" → reject | per agent/swarm addition + nightly | block PR |
| 37 | **E23 ko-pair helper single-call invariant** | every absorption surface (swarm/fork/step_exit) calls `enforce_ko_pair_for_absorption` exactly once per absorbed batch; direct `freeze_english_original` or `translator_invoke_for_artifact` calls outside §9.7 → static analysis reject | per change to §9.7 callers + nightly | block PR |
| 38 | **E24 translator-swarm decision determinism + subtask coverage** | given step.outputs of various sizes (artifact_count ∈ {1,3,4,8,12}; cumulative_size_tokens ∈ {0, 5k, 30k, 60k, 120k}), §3.3 sub-routine D selects sequential vs parallel deterministically per TP-11 thresholds; n_lanes = min(artifact_count, 8); audit `translator-swarm-decision` records mode + n_lanes; for EVERY artifact, `state.yaml.translation_subtasks[step_id][artifact]` row + TaskCreate(translation_subtask) precede translator invocation; sequential above threshold OR missing subtask → hooks (`translator_swarm_decision_violation`·`translation_subtask_orphaned`) exit 2 | per change to §3.3 sub-routine D + §9.7.5 + §6.2 row + nightly | block PR |
| 39 | **E25 glossary versioning + retranslation queue ordering** | given glossary.yaml edits at various Step boundaries (between Step entry; during step in_progress; at step exit), `glossary_version` bumps monotonically; affected pairs (`glossary_version_at_translation < new_version`) marked `stale=true` + enqueued; queue drained at next Step entry BEFORE R2 Pre-processing; in_progress step does NOT race with sub-routine D (deferred to step exit). Hooks `glossary_change_invalidate` exits 2 if version not bumped or stale not enqueued. | per change to §3.2 R19 + §6.2 row + §13.2 schema + §9.6 TP-12 + nightly | block PR |
| 40 | **E26 semantic verifier combined gate determinism** | given (en_path, ko_path) test fixtures with known semantic equivalence levels (5/5 perfect, 4/5 minor, 3/5 medium loss, 2/5 multiple losses, 0/5 contradictory), `semantic_preservation_verify` returns combined_pass=true only when both judge_score ≥ 4 AND term_recall ≥ 0.95; N=3 retries; variance > 1 increments `llm_advisory_fail_no_block` (§22.5); `state.yaml.translation_pairs[*][*].semantic_score` populated; combined_pass=false → hook `semantic_score_below_threshold` exit 2 + audit `ppc-1-semantic-alarm` co-fire | per change to §9.8 + §6.2 row + §3.2 R20 + §13.2 schema + nightly | block PR |
| 41 | **E27·E28 translator skill + operator commands singleton** | (a) workflow-external translation requests routed through `.claude/skills/translator/SKILL.md` ONLY; direct `@translator` invocation outside skill + §9.7 helper → `translator_skill_bypass` exit 2; skill body itself MUST call §9.7 helper. (b) operator commands `/translate`·`/retranslate-step`·`/refresh-glossary` honor orchestrator lock — invocation during `state.yaml.active_step.status == in_progress` targeting same step → `translator_command_race` exit 2; SOT write only via orchestrator CAS. **Phase 0 placeholder**: skill·command files exist with valid YAML frontmatter + body containing "PLACEHOLDER — full impl deferred to S35/S36" banner + ADR-36/37 reference; child build implements at S35 (skill) + S36 (commands) | per change to §16.1 + skill·command files + ADR-36·37 + S35·S36 + nightly | block PR |
| 42 | **E29 Python Hardcode Mandate — stdlib-only invariant** | static AST scan via `validate_python_hardcode.py` (S33): (a) all hook scripts·sub-routines·validators import from stdlib whitelist only `{uuid, hashlib, pathlib, os, json, yaml, re, dataclasses, enum, typing, statistics, fcntl, sys, shutil(forbidden), datetime}`; non-stdlib import (e.g., `requests`, `pandas`, `anthropic`, `openai`) → block PR; (b) deterministic functions (lifecycle_run_*, sot_write_*, ppc_self_check, gate_check, ko_pair_for_artifact, lane_isolation_violation, change_intent_missing, cross_section_ripple_lookup) MUST NOT contain Anthropic/OpenAI API call AST node; (c) immortal data structures (`GATE_PRIORITY_ORDER`, `DISPATCHER_PRIORITY`, `TP_TABLE`, `RIPPLE_MATRIX`, `HANGUL_RANGE`) MUST be `tuple` / `frozenset` / `MappingProxyType` literal — `list` / `dict` mutable container fails build | every PR + nightly + S33 | block PR |
| 43 | **E29 hash encoding determinism** | given identical English original artifact bytes, `hashlib.sha256(b).hexdigest()` MUST produce identical `frozen_sha256` regardless of platform/locale; encoding MUST be UTF-8 explicit (`data.encode('utf-8')`); cross-platform fixture (macOS+Linux) must produce same hash for same content | per change to §9.5·§13.5.3·§13.5.4 + nightly | block PR |
| 44 | **E29 Path normalization + UUID isolation + partition determinism** | (a) given paths with `..`, `.`, symbolic links, trailing slashes, `Path.resolve().relative_to()` MUST normalize before lane prefix check (no string `startswith` math); (b) `uuid.uuid4()` collision in 10000-iteration test = 0; (c) round-robin partition `partition[i % n_lanes]` over `sorted(artifacts)` for (artifact_count ∈ {1,3,4,8,12}, n_lanes ∈ {1,4,8}) covers EVERY artifact exactly once + lane index distribution within ±1 of even split | per change to §3.3·§9.7.5·§13.5.5 + nightly | block PR |
| 45 | **E29 advisory seam separation** | static AST scan: deterministic functions (gate names PPC-1·2·3·4·5·6·7 deterministic part, hook scripts) MUST NOT call `sys.exit()` from inside an LLM advisory branch; LLM advisory output must flow only into `emit_audit("llm-advisory-fail-no-block", ...)` and `increment_audit_counter(...)`; runtime test: artificially make every advisory return "fail" while every deterministic returns "pass" — overall PASS rate MUST be 100% (no spurious block) | every PR + nightly | block PR |
| 46 | **E30-A translator-liveness probe + T2 escape (D-01)** | Inject translator agent OOM crash mid-`ko_pair_for_artifact` invocation (kill subprocess at 30s mark) → `translator_liveness_check()` MUST detect missing `enforce-ko-pair-helper-exit` event within 90s + raise `TranslatorLivenessTimeout`; sub-routine D MUST invoke `partial_failure_recovery(timed_out_artifacts, step_id, max_retries=2)` with fresh `translator_agent_id` per retry; both retries fail scenario MUST emit `T4-translator-die-after-2-retries` per-artifact (other artifacts continue); zombie `active_agents[*].status=active` MUST be released by §13.5.1 step-entry cleanup (NOT 24h cleanup) | per change to §3.2 R8·R18 + §3.3 sub-routine D + §6.2 hook + §13.5.1 + nightly | block PR |
| 47 | **E30-B retranslation_queue.lock race (D-02)** | Race injection: concurrent invocation of `glossary_change_invalidate` (enqueue) + sub-routine D `drain_retranslation_queue` (drain) on shared `state.yaml.retranslation_queue` field — both paths MUST acquire `fcntl.flock(LOCK_EX)` on `state.yaml.retranslation_queue.lock` (5s timeout); concurrent acquisition attempt MUST produce `BlockingIOError` → 5s polling retry → `queue-lock-contention` audit on timeout; missing lock acquisition MUST trigger `retranslation_queue_lock_violation` hook exit 2; race scenarios run in parallel pytest with 100 iterations + chaos injection (random sleep 0~50ms in critical sections) → 0 silent corruption | per change to §3.2 R19 + §13.5.8 + §6.2 hook + nightly | block PR |
| 48 | **E30-D LLM advisory threshold breach + reset mechanism (D-04)** | Simulate 5 cumulative `llm_advisory_fail_no_block` events for PPC-1 gate → next Step entry MUST be blocked by `llm_advisory_counter_review` hook exit 2; `state.yaml.fallback_status = llm_advisory_threshold_breach`; user MUST be presented with `T4-llm-advisory-threshold-breach` Korean message including `/reset-llm-advisory-threshold` command guidance; user invocation of `/reset-llm-advisory-threshold --user-asserted` MUST trigger `llm_advisory_reset_command_handler` exit 0; orchestrator MUST set `llm_advisory_review_reset_ts = now()`, reset per-gate counter to 0, emit `llm-advisory-review-resolved` audit event, unblock next Step entry | per change to §6.2 hook + §13.2 schema + §7 slash command + §22.5.7 + §23.4 + nightly | block PR |
| 49 | **E30-D reset command authorization (D-04)** | `/reset-llm-advisory-threshold` invocation WITHOUT `--user-asserted` flag OR WITHOUT recent `assertions.jsonl` record `type: llm_advisory_reset_assertion` MUST be rejected by `llm_advisory_reset_command_handler` exit 2 + `llm-advisory-reset-rejected` audit; ALSO test that invocation without prior `llm-advisory-counter-review-blocked` event in last 24h MUST be rejected (no false reset) | per change to §6.2 hook + §7 + nightly | block PR |
| 50 | **E30-A parallel lane timeout recovery + zombie cleanup (D-05)** | Spawn 6-lane parallel translator-swarm at Step 14; kill 2 lanes mid-translation (subprocess SIGKILL at 60s mark); `run_parallel_swarm` join_timeout=300s MUST expire → caller MUST raise `ParallelLaneTimeout(timed_out_artifacts=[...])` → sub-routine D MUST invoke `partial_failure_recovery` for those artifacts (max 2 retries); zombie active_agents (killed lanes' translator_agent_id) MUST be released at NEXT step entry (NOT after 24h) by augmented §13.5.1 cleanup; audit `parallel-lane-timeout-recovery` events MUST be present per affected artifact; surviving lanes' outputs MUST be absorbed normally | per change to §9.7.5 + §3.3 sub-routine D + §13.5.1 + nightly | block PR |
| 51 | **E30-E exception path Korean leak (D-06)** | Construct test harness that triggers `TranslationPairMissingError`·`CASConflictError`·`ChangeIntentMissingError` raise paths with Korean artifact names in state.yaml (e.g., `outputs/step-13/답변.md`); orchestrator exception handler constructs error message via f-string OR audit_emit() kwargs → `exception_path_korean_scan` hook (§6.2) MUST detect Hangul codepoint in (a) raise/except block string concat, (b) `audit_emit()` call kwargs values, (c) f-string output flowing to audit.jsonl; MUST exit 2 unless string flows ONLY through whitelisted channels (state.yaml `user_input_ko` field fetch, `outputs/fallback-messages.yaml` reference, `*.ko.md` write target) | per change to §3.2 R15 + §6.2 hook + §25.6-bis + nightly | block PR |
| 52 | **E30-F token_count cross-platform consistency (D-07)** | Cross-platform fixture: identical English Markdown artifact bytes (5KB) on macOS+Linux MUST produce identical `token_count(p)` value via `len(Path(p).read_bytes())`; AST scan of `${BUILD_HOME}/.claude/orchestrator-runbook.md` Python region MUST reject any `import anthropic`/`import tiktoken`/`import sentencepiece`/`requests.post(...)` to external token API; AST scan of `token_count` definition body MUST be exactly `return len(Path(p).read_bytes())` (no LLM judgment, no estimation); `parallel_mode_token_count_method` hook (§6.2) MUST exit 2 on any deviation | per change to §3.2 R18 + §3.3 sub-routine D + §6.5.6 PHM whitelist + §6.2 hook + nightly | block PR |
| 53 | **E30-H parent ADR transcription completeness (D-08)** | At S0-prereq-B, before child ADR-09~46 are written, parent workflow.md ADR-01~08 (8 entries) MUST be verbatim transcribed into child `${BUILD_HOME}/docs/architectural-decision-records.md` as the FIRST 8 entries in correct order; `parent_adr_sha256_manifest.yaml` MUST be generated capturing parent's `Decision` text sha256 per ADR; child file's ADR-01~08 `Decision` text sha256 MUST match manifest exactly (verbatim) | per change to §18.3.1 + §3.2 R23 + §21.1 S0-prereq-B + §6.2 `parent_adr_format_drift` + nightly | block PR |
| 54 | **E30-H parent ADR format drift (D-08)** | Mutation test: modify ADR-01~08 in child file (a) reorder sequence, (b) drop `Date` field, (c) modify `Decision` text by 1 character → `parent_adr_format_drift` hook (§6.2) MUST exit 2 on every mutation; verify §18.2 7-field structure (Date · Status · Context · Options considered · Decision · Consequences · Related) presence per ADR-01~08; sha256 manifest comparison must catch single-character changes | per change to §18.3.1 + §6.2 hook + nightly | block PR |
| 55 | **E30-G WAL idempotent replay + state_hash mismatch (D-09)** | Crash injection: kill orchestrator process mid-`sot_atomic_cas_write` (after intent record append, before commit record); session_start hook fires recovery sequence → §23.3 augmented MUST compute `sha256(current_state.yaml content)` AND compare with `intent.state_hash_after`; (a) hash match → idempotent auto-replay (append commit record with `idempotent_replay=true` flag); (b) hash mismatch → audit `wal-replay-hash-mismatch` + raise to user manual recovery (NO auto commit append); WAL hook `wal_idempotent_replay` (§6.2) MUST exit 2 if recovery code path attempts commit append without first verifying state_hash | per change to §13.5.3 + §23.3 + §6.2 hook + §13.2 audit schema (state_hash_before/after) + nightly | block PR |
| 56 | **E30-C intra-step glossary term consistency (D-10·TP-16)** | Test fixture: 6 artifacts in step with English glossary key "price" present in 3 of them; intentionally configure parallel translators with seed variation to produce {"가격", "물가", "약가"} divergence → `intra_step_glossary_consistency_check(step_id)` MUST raise `IntraStepGlossaryDivergence` with `divergent={"price": ["가격","물가","약가"]}`; sub-routine D MUST invoke §12.1 T3 fallback (single-translator sequential retry on ALL 6 artifacts using 1 fresh translator_agent_id); after T3 retry, second `intra_step_glossary_consistency_check` MUST PASS (consistent terminology) → audit `glossary-term-consistency-restored`; T3 retry failure scenario MUST emit `T4-glossary-term-inconsistency-unresolvable`; PPC-1 신성성 alarm co-fire verified | per change to §9.7.5-ter + §3.3 sub-routine D + §6.2 hook + §25.2 PPC-1 augmented + nightly | block PR |
| 57 | **E31-B V-N decomposition atomic re-mapping + auto-rollback (C5-3)** | (a) Inject V-N change request via test harness simulating user assertion ("V-2 should now include external client requesters"); sub-routine E `vn_atomic_remap()` MUST execute in single LLM transaction (no partial update — all references in Appendix A.1 + B.3 + FR-13 + §3.7 + §11-⑧ updated atomically OR none updated). (b) Verbatim 100% self-validation: post-change V-N sanctity sha256 MUST match new manifest exactly; mismatch → audit `vn-remap-rollback` + restore prior state via WAL replay + raise `VNGovernanceFailure`. (c) Mutation test: corrupt one downstream reference (e.g., FR-13 stale V-2 wording) → self-validation MUST detect mismatch + auto-rollback fires. (d) Hook `vn_governance_violation` (§6.2 / P7.20): test that V-N reference modification WITHOUT preceding `vn-change-user-assertion` audit (within last hour) → exit 2 | per change to §3.2 R24 + §3.3 sub-routine E + §6.2 hook + §13.2 schema (vn_governance_state) + nightly | block PR |
| 58 | **E31-A anchor priority matrix immortal + conflict resolver (C5-7)** | (a) AST literal scan: `ANCHOR_PRIORITY_ORDER` MUST be `MappingProxyType({...})` literal; `ANCHOR8_INVOCATION_CRITERIA` MUST be `frozenset({...})` literal; `dict()` or `set()` mutable construction → block PR. (b) Mutation test: simulate runtime `ANCHOR_PRIORITY_ORDER[1] = ('foo', 99)` → MUST raise `TypeError` (immortal). (c) Conflict resolution test: simulate change violating both anchor 6 (V-10 1인 한정) AND anchor 8 (적대적 방어 우선) → `resolve_anchor_conflict({6, 8}, change_id)` MUST return `"anchor_1_direct_invocation_required"` + emit audit `anchor-conflict-resolution-required` (anchors=[6,8], resolution="anchor_1_direct_invocation"). (d) Hook `anchor_priority_violation` (§6.2 / P7.21): test that anchor 6+8 conflict resolved WITHOUT anchor ① direct invocation audit → exit 2 | per change to §1.3 + §3.2 R25 + §6.2 hook + §13.2 schema (anchor_conflict_resolution_log) + nightly | block PR |
| 59 | **E31-C Phase 0 Anthropic API outage SLA + cumulative tracking + Phase 3 trigger (A5-1)** | (a) Inject simulated Anthropic API failures (HTTP 502 / network timeout) at orchestrator API call sites; verify state.yaml.phase0_outage_state.cumulative_outage_minutes_today increments correctly. (b) Single outage > 5min → audit `phase0-outage-single-threshold-breach` MUST fire + user-facing message escalates to `T1bis-phase0-outage-prolonged`. (c) Cumulative ≥ 15min/day → `phase0_outage_threshold_breach` hook (§6.2 / P7.22) MUST exit 2 + state.yaml.fallback_status = `phase0_outage_threshold_breach` + emit `phase0-outage-threshold-breach` audit + emit `T1bis-phase0-outage-phase3-trigger` user message. (d) Daily counter reset at 00:00 boundary (UTC). (e) Cross-platform fixture: same outage sequence on macOS+Linux → identical cumulative_outage_minutes_today | per change to §3.2 R26 + §6.2 hook + §12.1 T1-bis + §13.2 schema + §12.3 fixed-string + nightly | block PR |
| 60 | **E31-D cross-ref matrix completeness validator (A5-5·W-4.3·W-4.4)** | (a) Inject new invariant (e.g., simulate 9차 박제 NFR-X) without updating Appendix A.1·B.1 cross-ref → `validate_cross_ref_matrix.py` (S33) MUST detect missing references + emit audit `cross-ref-matrix-stale` + exit 2. (b) Cross-matrix consistency: every workflow-coding.md §22.4 source row MUST have corresponding cross-ref in prd.md Appendix A.1 (V-N mapping) + Appendix B.1 (final-research §N) where applicable; missing → audit `cross-ref-matrix-orphan`. (c) Nightly cron: scan all 3 matrices (workflow-coding §22.4 + prd Appendix A.1 + prd Appendix B.1) → diff ≠ 0 → soft-emit warning to user. (d) Hook `cross_ref_matrix_completeness` (§6.2 / P7.23): on PR-equivalent change, scan changed files for new section headers (`grep "^## §"`) without matrix entry → exit 2 | per change to §22.4 + Appendix A.1·B.1 + §6.2 hook + nightly | block PR |
| 61 | **E31-E anchor 8 invocation 5-step protocol audit trail (A5-6)** | (a) Construct test scenario: propose body modification to prd.md §1.6 (anchor priority addition) — anchor 7 위반 발생; orchestrator MUST emit 5 audit events in sequence: `anchor8-criteria-check` (criteria_matched=['star_receiving_blocked', 'anchor4_direct_violation']) → `anchor1-direct-invocation` → `anchor8-invocation` (justification: str) → `anchor8-scope-declaration` (anchor7_compliant_areas: list) → `anchor8-invocation-logged`. (b) Skipping ANY of 5 events → `anchor8_invocation_protocol_violation` hook (§6.2 / P7.25) MUST exit 2. (c) state.yaml.anchor8_invocation_log MUST be append-only — mutation/deletion attempt → exit 2. (d) Mutation test: provide `criteria_matched=[]` (empty) → exit 2 (at least 1 criteria required) | per change to §1.3.3 + §3.2 R27 + §6.2 hook + §13.2 schema (anchor8_invocation_log) + nightly | block PR |
| 62 | **E31-F SC-6.3 phase-dependent thresholds (B5-1)** | (a) AST literal scan: `PHASE_DEPENDENT_SC_THRESHOLDS` MUST be `MappingProxyType({0: ('face1','face2'), 1: ('face1','face2'), 2: ('face1','face2','face3')})` literal. (b) Phase 0 SC-6.3 test: simulate face-① + face-② PASS only → SC-6.3 PASS (face-③ NOT required); if face-③ erroneously required → `sc63_phase_violation` hook (§6.2 / P7.27) → exit 2. (c) Phase 2+ SC-6.3 test: simulate face-① + face-② PASS but face-③ FAIL → SC-6.3 FAIL; face-③ omitted → exit 2. (d) Phase transition test: simulate Phase 1 → Phase 2 transition → next SC-6.3 evaluation MUST require all 3 faces | per change to §13.2 schema + §6.2 hook + nightly | block PR |
| 63 | **E31-G Appendix size threshold self-check (B5-5)** | (a) Compute prd.md body lines (§0~§11) and Appendix lines (Appendix A·B·C·D); ratio_pct = appendix_lines / body_lines × 100. (b) Inject prd.md mutation: append 500 lines to Appendix C (simulate 6차·7차 round addition) → ratio_pct crosses 50% → audit `appendix-size-warning` MUST fire. (c) ratio_pct crosses 60% → audit `appendix-size-split-recommended` + soft-emit user warning. (d) ratio_pct crosses 75% → `appendix_size_threshold_breach` hook (§6.2 / P7.24) MUST exit 2 + state.yaml.fallback_status update + user message via §12.3 `T4-appendix-size-threshold-breach`. (e) Nightly cron: measure both prd.md + workflow-coding.md ratios + emit audit metrics | per change to §3.2 R28 + §6.2 hook + nightly | block PR |
| 64 | **E31-H anchor 8 5-criteria immortal frozenset (C5-1)** | (a) AST literal scan: `ANCHOR8_INVOCATION_CRITERIA` MUST be `frozenset({...})` literal at module scope; `set()` constructor or `frozenset(list)` invocation → block PR. (b) Frozenset content verification: MUST contain exactly 5 strings — `{'star_receiving_blocked', 'verbatim_sanctity_invisible', 'sufficient_understanding_measurement_invalid', 'star_4_keyword_threshold_arbitrary_change', 'anchor4_direct_violation'}`; missing/extra → block PR. (c) Mutation test: runtime `ANCHOR8_INVOCATION_CRITERIA.add(...)` → MUST raise `AttributeError`. (d) Anchor 8 invocation audit MUST reference subset of the 5 criteria — `audit.criteria_matched ⊆ ANCHOR8_INVOCATION_CRITERIA`; out-of-set criteria → `anchor8_invocation_protocol_violation` hook exit 2 | per change to §1.3.1 + §3.2 R29 + S33 + nightly | block PR |
| 65 | **E31-I Appendix RLM rolling 3-tier policy (C5-6)** | (a) Round count tracking: state.yaml.appendix_rlm_state.current_round_count MUST be monotonically increasing integer; non-monotonic → block PR. (b) Active layer test: latest 2 rounds (e.g., 4차 + 5차) MUST be verbatim 보존 in prd.md Appendix C. (c) Compressed layer test: 3+ round 전 반영 로그 (1차·2차·3차)는 *권고·반영 매트릭스 집계 줄*만 남고 *full self-disclose는 삭제*; verbatim self-disclose 잔존 시 audit `appendix-rlm-compressed-layer-violation` + exit 2. (d) Archive layer test: ≥ 5 round 전 반영 로그는 별도 문서 분리 (`prompt/prd-archive/reflection-rounds-N-to-M.md`) MUST exist + cross-ref via Appendix C entry; archive 부재 시 `appendix_rlm_rolling_violation` hook (§6.2 / P7.26) exit 2. (e) Mutation test: revert archive split (re-merge) → exit 2 | per change to §3.2 R30 + §14 augmented + §6.2 hook + §13.2 schema (appendix_rlm_state) + nightly | block PR |

### §15.4 TDD timing (E7 — per-file test-first)

For each artifact: red → green → refactor → full-suite green → commit.

CCP+PPC mapping (E15·E16·E17 augmented):
- **CCP-1 (intent)** = failing-test docstring + **audit.jsonl `change-intent` record (E15) MANDATORY before commit**
- **CCP-2 (impact)** = test scope declaration + **§22.4 cross-section-ripple-lookup MANDATORY (E16)**
- **CCP-3 (design)** = implementation diff + **§3.3 sub-routine seam respect (E18) + §25.10 ordering respect (E17)**
- PPC-1~7 = §25 self-check before commit (PPC-1 augmented with `change_intent` gate — E15)
- LLM advisory failures (E21) = recorded but non-blocking; nightly review required at threshold N=5

### §15.5 Coverage targets

| Component | Target |
|---|---|
| Hook scripts | ≥ 90% lines |
| Validate scripts | ≥ 95% |
| SOT atomic write + CAS + WAL | 100% |
| Fallback ladder (T1–T4) | 100% |
| Lane isolation + orchestrator verify | 100% |
| RLM L1 + L2 continuity | ≥ 95% |
| PPC-1~7 self-check (E11+E13+E14) | 100% |
| english_only_violation hook (E13) | 100% |
| translation_pair_missing hook (E14) | 100% |
| per_step_translation_pair_check (E14) | 100% |
| frozen_sha256 + chmod 0444 invariant (E14) | 100% |
| agent-factory + fork-manager skills | ≥ 95% |
| Orchestrator skeleton (4 sub-routines — E18) | ≥ 90% per sub-routine (lifecycle / sot-write / ppc-self-check / translation-pairing); integration ≥ 80% |
| change_intent_missing hook (E15) | 100% |
| cross_section_ripple_lookup hook (E16) | 100% |
| PPC partial-order + interaction matrix (E17 — §25.10) | 100% |
| dispatcher branch priority semantics (E19 — §6.5) | 100% |
| translation pairing SoT sync verifier (E20) | 100% |
| llm_advisory_counter_review hook (E21 — §22.5) | 100% |
| sub-agent/agent-team decision tree validator (E22 — §2.4-bis) | 100% |
| ko-pair helper invocation check (E23 — §9.7) | 100% |
| **Python hardcode validator (E29 — §3.3 sub-routines + §6.5 dispatcher + §9.6 TP-1~15 + §13.5 5 mechanism + §22.4 matrix + §25.10 ordering)** | 100% (AST scan + immortal container + advisory seam) |
| **Hash encoding determinism + Path normalization + UUID isolation + partition determinism (E29)** | 100% |
| **Advisory seam separation (E29 — deterministic vs LLM advisory)** | 100% (artificial all-fail advisory test must produce PASS) |

### §15.6 TDD automation

`pre-commit` git hook (or session Stop hook) runs `pytest -x` blocking on first fail.

> **★ 제1 목적 연결**: TDD red-before-green이 V-5·V-6·V-7·V-8 게이트 *결정성* 보존.
>
> **Local-Execution Invariant**: pytest 로컬 + tmp_path fixture.
>
> **SOT/RLM Preservation**: 테스트 fixture는 SOT를 tmp_path로 격리 — 실제 SOT mutation 0건.

---

## §16. English-Only Operation Rule (E13 강화 — 사용자 추가 원칙 1 박제)

> **사용자 추가 원칙 1 직접 발현**: "워크플로우 실행 명령 시 모든 과정(사고·작업·결과물)을 영어로 수행."
> AI 영어 성능 천장을 활용하되, 사용자 인터페이스 한국어성은 *고정 테이블* + *.ko.md 쌍*만으로 보존.
> 자유 한국어 LLM 생성은 *5개 화이트리스트 채널 외 0건* — `english_only_violation` hook (PPC-6) 강제.

### §16.1 Surface 언어 매트릭스 (E13 재구성)

| Surface (모든 채널 명시화) | Language | Rationale |
|---|---|---|
| Sub-agent `*.md` body, hook scripts, SOT keys, slash command body, swarm member prompts, test names, fork manifest, code comments, skill SKILL.md | English | LLM ceiling + parent convention |
| `audit.jsonl` `rationale` body (E13 신규 명시) | English | E13/R11/R15 — internal narration channel |
| `WAL` intent_record body (E13 신규 명시) | English | E13/R11/R15 — internal narration channel |
| `assertions.jsonl` evidence body (E13 신규 명시) | English | E13/R13/R15 — internal narration channel; user Korean assertion preserved under `user_input_ko` field with English paraphrase alongside |
| Task names + `TaskCreate` / `TaskUpdate` description (E13 신규 명시) | English | E13/R1/R15 |
| Orchestrator planning narration / tool reasoning / build progress narration (E13 변경 — 기존 Korean → English) | English | E13/R15 — 사고·작업 채널. 사용자 표면 진행 알림은 §12.3 fixed table만 |
| `state.yaml` 모든 string field (단, `user_input_ko` 필드는 한국어 원본 보존) | English (except whitelist) | E13/R15 |
| Quality-Extended user assertion verification log (E13 신규 명시) | English (사용자 한국어 입력은 `user_input_ko` 필드에 verbatim, 영어 paraphrase 동반) | E13/R13 |
| `${BUILD_HOME}/outputs/answers/<question-id>.ko.md` content | Korean + English verbatim blocks unchanged | L1.1 multilingual gate (§9) |
| Every Step output `*.ko.md` companion (E14 신규 명시 — Translation pair) | Korean + English verbatim blocks unchanged | L1.1 + per_step_translation_pair_check (§9.4) |
| User-facing fallback messages (`outputs/fallback-messages.yaml`) | Korean (FIXED TABLE ONLY — no LLM free generation) | anchor ④ + E13 whitelist #1 |
| `outputs/user_input/<id>.ko.txt` (사용자 한국어 입력 원본) | Korean (verbatim 보존) | E13 whitelist #3 |
| `translations/glossary.yaml` Korean term column | Korean | E13 whitelist #4 — translator deterministic |
| E6 Korean confirmation echo at swarm-collapse (T3) | Korean (FIXED TABLE) | E13 whitelist #5 + anchor ④ |
| Approval requests (this file's §27, future spec docs) | Mixed (this file is meta-document, not runtime narration) | hybrid — workflow.md style; runtime channels are bound by §16.1 above |
| **5차 박제 (E27): `.claude/skills/translator/SKILL.md` body** | English (skill body) + Korean only via §9.7 helper output (\*.ko.md) | E27 — external translation entry; skill body itself MUST call §9.7 helper |
| **5차 박제 (E27): `.claude/skills/translator/references/policy.md`** | English | E27 — operational policy text; user-facing instructions reference §9.6 SoT |
| **5차 박제 (E28): `.claude/commands/{translate,retranslate-step,refresh-glossary}.md` frontmatter + body** | English (command body) + user_input may contain Korean (whitelist #3) | E28 — operator command bodies; output to user via §12.3 fixed table |
| **5차 박제 (E26): `@semantic-judge` sub-agent body + judge prompt (§9.8.3)** | English (judge prompt verbatim — immortal once finalized; rationale field forbidden Korean per E13) | E26 — semantic verifier; output is STRICT JSON English only |
| **5차 박제 (E25): `${BUILD_HOME}/translations/glossary.yaml` `glossary_version` + audit fields** | English keys + Korean values (whitelist #4) | E25 — version field is integer; existing whitelist #4 unchanged |

### §16.2 Whitelist 5 channels (E13 — Korean 허용 명시화, 그 외 모든 채널 영어)

> 이 5개가 *유일한* 허용 한국어 채널. 추가 채널 신설은 ADR 의무 + PPC-6 갱신.

| # | 채널 | Storage | 한국어 형식 | LLM 자유 생성 허용? |
|---|---|---|---|---|
| 1 | User-facing fallback messages | `${BUILD_HOME}/outputs/fallback-messages.yaml` | Fixed string table — orchestrator는 key reference만 | ❌ 절대 금지 |
| 2 | Translation pair `*.ko.md` companions | `${BUILD_HOME}/outputs/<step-id>/*.ko.md` | Korean + English verbatim blocks (L1.1 enforced) | ✅ @translator만 (parent realpath copy at S4) |
| 3 | User Korean input verbatim preservation | `${BUILD_HOME}/outputs/user_input/<id>.ko.txt` (한국어 원본) + `${BUILD_HOME}/outputs/user_input/<id>.en.txt` (영어 paraphrase) | 사용자 자연어 1:1 verbatim | ❌ 사용자 본인만 — orchestrator는 paraphrase 생성만 (영어) |
| 4 | Glossary Korean term column | `${BUILD_HOME}/translations/glossary.yaml` | Term ↔ Korean translation 결정성 매핑 | ❌ glossary 갱신 시 translator만 (deterministic) |
| 5 | E6 Korean confirmation at T3 swarm-collapse | echo of fallback-messages.yaml T3-swarm-collapse string | Fixed table reference only | ❌ 절대 금지 |

`english_only_violation` hook (§6.2)이 위 5개 외 채널에 한글 코드포인트(U+AC00–U+D7A3) 1자라도 발견 시 exit 2.

### §16.3 ★ 제1 목적 연결 + Invariant

> **★ 제1 목적 연결**: English-only가 V-3 4축 LLM 성능 천장 활용 + 한국어 표면 안정성을 *결정성 layer*(fixed table + translator pair)로 분리. V-5/V-6/V-7 신성성은 `*.ko.md`의 verbatim 블록 보존(L1.1)으로 영-한 사이에서도 손실 0%.
>
> **Local-Execution Invariant**: glossary.yaml + translator agent 모두 부모 realpath copy (E14b — S6 + S4). 외부 호출 0건.
>
> **SOT/RLM Preservation**: 모든 SOT key 영어. SOT 내부 string field는 `user_input_ko`만 한국어 verbatim — 그 외 모든 string은 영어 (E13/PPC-6 강제).

---

## §17. Code Convention File — Authoring Plan

### §17.1 위치 및 시점

`${BUILD_HOME}/docs/code-convention.md`. **Step 11 빌드 시작 *전* prerequisite (E8 격상)**.

### §17.2 Source

부모 hook (`output_secret_filter.py`, `update_work_log.py`, `_context_lib.py`, `restore_context.py`)에서 추출.

### §17.3 Required sections

| Section | Content |
|---|---|
| Naming | snake_case files/functions/variables; PascalCase classes; SCREAMING_SNAKE constants; agent files `<role>-<purpose>.md` |
| Layout | shebang → docstring → imports (stdlib / third-party / local) → constants → public → private `_helpers` → `__main__` |
| Import order | stdlib → blank → third-party → blank → local |
| Error handling | hooks: Korean message + exit 2; raise specific exceptions; never bare `except:` |
| Comment policy | default no comments (CLAUDE.md); only when WHY non-obvious |
| Type hints | required for public; optional for private |
| File header | `# Hook: <event> — <one-line purpose>` (no boilerplate) |
| Hook stdin/stdout JSON contract | §6.3 reproduced |
| Korean strings | always in `outputs/*.yaml` table; never inline in `.py` |
| **Concurrency procedures (E10)** | agent_id issuance / lane registry / WAL / CAS / lane isolation 5 메커니즘 사용 의무 |
| **PPC enforcement (E11+E13+E14)** | 모든 변경 commit 전 PPC-1~7 self-check pass 박제 |
| **RLM dual-layer call sites (E9)** | L1 hook 분기 / L2 hook 분기 명시화 |
| **English-only narration (E13)** | Internal narration channel (audit / WAL / assertions / Task / state.yaml string fields / orchestrator planning) MUST be English. 5-channel whitelist (§16.2)만 한국어 허용. PR review reads `english_only_violation` hook output. |
| **Per-step translation pair (E14)** | 모든 Step 산출물에 `*.ko.md` 쌍 강제. Step 종료 시 `per_step_translation_pair_check` PASS 의무. 영어 원본은 `chmod 0444` + `frozen_sha256` 박제 후 변조 0건. |
| **Change-intent record (E15)** | 모든 commit-equivalent 전환 직전 audit.jsonl `change-intent` record 박제 의무. 필드: classification(bugfix/refactor/perf/feature/docs) + motivation(English) + constraints[] + impact_set[] + ccp_classification(ccp1/ccp2/ccp3). 누락 시 `change_intent_missing` hook(§6.2) → exit 2. |
| **Cross-section ripple lookup (E16)** | 본 파일 또는 build artifact 변경 PR 시 §22.4 매트릭스 lookup 의무. `cross-section-ripple-lookup` audit event 박제 + missing[] 비어 있어야 PR 통과. |
| **PPC gate ordering + root attribution (E17)** | PPC-1~7 동시 발화 시 §25.10 partial-order에 따라 root_attribution 결정성 산출. co_failures[] 추적. |
| **Orchestrator decomposition (E18)** | `orchestrator_loop`은 4 sub-routine driver만. 각 sub-routine은 단일 책임 + unit-testable seam. god-object 회귀 = §15.3 row 32 차단. |
| **Dispatcher branch priority (E19)** | `q1_dispatcher.py` PostToolUse branches는 §6.5 partial-order(P0~P9) + short-circuit semantics 의무. 신규 branch는 우선순위 ID + ADR 의무. |
| **Translation pairing SoT (E20)** | E14 정책 변경은 §9.6에서만 시작. 9 reference 사이트 동기 갱신 의무. drift 검출 시 PR 거부. |
| **LLM advisory tracking (E21)** | PPC LLM 보조 false-negative는 audit.jsonl `llm_advisory_fail_no_block` 카운터로 누적. 임계 5건 + nightly review 미수행 시 다음 Step 진입 차단. §22.5 참조. |
| **Sub-agent vs agent-teams decision tree (E22)** | 신규 agent/swarm 추가는 §2.4-bis Q1~Q5 결정 트리 정합 + ADR 사유 명시 의무. "속도·토큰" 사유 박제 0건. |
| **Ko-pair absorption helper (E23)** | swarm/fork ko-pair 강제는 §9.7 단일 helper 경유 의무. 분산 helper 호출 시도 = 정적 분석으로 차단. |
| **Python Hardcode Mandate (E29 — 사용자 새 절대 기준 m)** | 결정론 24개 항목(orchestrator 4 sub-routine + q1_dispatcher 23 branch + 17 validator + PPC partial-order + TP-1~15 SoT + concurrency 5 mechanism + frozen_sha256/L1.1 + ripple-map + change_intent enum + glossary versioning + round-robin partition)은 Python stdlib(uuid·hashlib·pathlib·os·json·yaml·re·dataclasses·enum·typing·statistics·fcntl)만 사용. 외부 라이브러리 import 0건. LLM API call이 결정론 함수 안에서 호출되는 path 0건. 즉시 박제 5개 immortal data structure: `GATE_PRIORITY_ORDER` (tuple) · `DISPATCHER_PRIORITY` (tuple) · `TP_TABLE` (MappingProxyType) · `RIPPLE_MATRIX` (MappingProxyType) · `HANGUL_RANGE` (tuple). LLM advisory(@semantic-judge·pACS·[L2]·PPC advisory rationale)는 결정론 게이트와 *seam 분리* — advisory만으로 exit 2 발화 0건; 결정론 PASS면 advisory FAIL은 §22.5 카운터만 증분. `validate_python_hardcode.py` (S33) AST scan 통과 의무. |
| **Failure-Path & SOT-Race Hardening (E30 — 사용자 메타 원칙 n)** | translator agent invocation 후 90s 내 completion event 미감지 시 sub-routine D `partial_failure_recovery` (max 2 retries with fresh translator_agent_id; 양쪽 실패 시 T4 per-artifact). retranslation_queue enqueue·drain 양쪽 모두 `fcntl.flock` on `state.yaml.retranslation_queue.lock` 5s timeout 의무. parallel translator-swarm 종료 직후 `intra_step_glossary_consistency_check` 의무 — 동일 glossary key의 한국어 번역이 lane 간 분산 시 T3 single-translator retry. LLM advisory threshold(N=5) breach 시 `state.yaml.ppc_last_check.llm_advisory_review_reset_ts` field + `/reset-llm-advisory-threshold` slash command + §23.4 halt-resume protocol. exception handler·audit_emit kwargs·narration construction 코드 경로 한국어 누설 0건 (E30-E — `exception_path_korean_scan` hook). `token_count(p) = len(Path(p).read_bytes())` byte-based 단일 expression — 외부 token API import 0건. WAL intent record `state_hash_before/after` 필드 의무 + session_start hash mismatch 시 manual recovery (auto-replay 0건). parent ADR-01~08 verbatim transcription at S0-prereq-B + `parent_adr_sha256_manifest.yaml` 정합 의무. `validate_python_hardcode.py` 갱신 + §15.3 row 46~56 11 신규 test 통과 의무. |

### §17.4 Maintenance

신규 hook / sub-agent 추가 시 conformance 또는 doc 갱신. PR-equivalent self-review reads this file.

> **★ 제1 목적 연결**: 일관 스타일이 6mo+ 유지보수 (V-1) 보장.
>
> **Local-Execution Invariant**: convention 파일 자식 로컬.
>
> **SOT/RLM Preservation**: convention 변경은 ADR 의무.

---

## §18. ADR — Authoring Plan

### §18.1 위치 및 시점

`${BUILD_HOME}/docs/architectural-decision-records.md` (single file, append-only). **Step 11 빌드 시작 *전* prerequisite (E8 격상)**.

### §18.2 Format (per ADR)

```markdown
## ADR-NN — <Title>

- **Date**: 2026-MM-DD
- **Status**: proposed | accepted | superseded by ADR-MM | deprecated
- **Context**: <2–4 sentences>
- **Options considered**: <A/B/C with pros/cons>
- **Decision**: <chosen + 1-sentence why>
- **Consequences**: <positive + negative + revisit conditions>
- **Related**: <workflow.md anchor / Step / FR-N / NFR-N references>
```

### §18.3 Initial ADR backlog (8 — workflow.md decided)

| ADR | Title | Source |
|---|---|---|
| ADR-01 | Build location pinned at `~/QAConsulting/` | workflow.md L829 (D0-3) |
| ADR-02 | Parent agents inherited via frozen copy, not symlink | workflow.md L833 |
| ADR-03 | Single hook dispatcher (`q1_dispatcher.py`) for G-5 ≤3 | workflow.md L1437 |
| ADR-04 | 4 leaf sub-agents only (Phase 0); 5-recipient deferred | workflow.md L1292 |
| ADR-05 | 0 MCP servers; Bash + hooks substitution | workflow.md L1466 |
| ADR-06 | Step 14 4-layer = L0/L1/L1.1/L1.5/L2; "5-gate" retired | workflow.md L943, L959 |
| ADR-07 | ★ 4-keyword thresholds = user direct assertion only | anchor ③b |
| ADR-08 | Phase 0 single-agent fallback for L2 | workflow.md L1080 |

### §18.3.1 Parent ADR Transcription Protocol (E30-H 신설 — 사용자 메타 원칙 n / D-08)

> **시니어 아키텍트 30년차 관점 (E30-H)**: §18.3는 *부모 workflow.md의 ADR-01~08 backlog*를 *언급*만 한다 — *어떻게 child build에 박제되는지*는 미정의. child build의 ADR-09~46와 *동일 §18.2 format*으로 박제되지 않으면 ADR drift 발생: child ADR-09 작성자가 §18.2 format을 *추론*해야 하므로 단일 character·field 누락이 silent. 본 §18.3.1이 *parent ADR transcription의 단일 SoT*.

#### §18.3.1.1 Transcription 의무 (S0-prereq-B 박제)

| 항목 | 값 |
|---|---|
| Source | `parent-coding-spec:` realpath snapshot at copy-time (E1) — **`prompt/workflow-coding.md` §18.3** ADR backlog *table* (markdown table rows `\| ADR-NN \| <Title> \| <Source> \|`). Parent records the 8 ADRs as a backlog reference table whose `Source` column cites the workflow.md line numbers where the underlying decisions live (e.g., `workflow.md L829`). Algorithm parses these table rows verbatim. (E30-H augmented — parent format + actual location reality 정합. 2026-05-04 1차 빌드: design originally cited `prompt/workflow.md` but table actually resides in `prompt/workflow-coding.md` §18.3 — corrected in §18.3.1 + ADR-46 augmentation; see `parent_adr_sha256_manifest.yaml.source_format` field) |
| Target | `${BUILD_HOME}/docs/architectural-decision-records.md` 첫 8개 entry (ADR-09 이전) |
| Format (child) | §18.2 7-field — child renders each parent table row into the §18.2 structure. Title + Source are transcribed verbatim into the **Decision** field; other 6 fields populated with `parent-inherited (see parent workflow.md region cited in Source)` markers — preserves §18.2 schema while honoring parent's table-row reality |
| Sequence | ADR-01·02·03·04·05·06·07·08 순서 그대로 — reorder·omit 0건 |
| Verbatim | **Decision** text (`<Title> \| source: <Source>`) is *한 글자 변경 0* — sha256 manifest로 검증 |
| Manifest 파일 | `${BUILD_HOME}/docs/parent_adr_sha256_manifest.yaml` (S0-prereq-D 출력) — schema: `{ADR-NN: {decision_sha256: <hex64>, transcribed_ts: <iso8601>, source_format: "table_row"}}` |

#### §18.3.1.2 Transcription algorithm (S0-prereq-B 의사코드)

```python
def transcribe_parent_adrs(parent_workflow_path, child_adr_path, manifest_path):
    """
    E30-H (D-08): Verbatim transcribe parent workflow.md ADR-01~08 backlog table into child ADR file.
    Generates parent_adr_sha256_manifest.yaml for hook verification (P7.10).

    Parent format reality (workflow.md §18.3): markdown table rows
        | ADR-NN | <Title> | <Source> |
    NOT §18.2 7-field structure. Child renders each row into §18.2 7-field format with
    Decision = "<Title> | source: <Source>" (verbatim concatenation). Other 6 fields use
    "parent-inherited" marker — preserves §18.2 schema while honoring parent reality.

    Algorithm uses Python stdlib only (E29 PHM): re·hashlib·pathlib·yaml·datetime.
    """
    parent = Path(parent_workflow_path).read_text(encoding='utf-8')
    # Deterministic anchor: §18.3 table rows for ADR-01..08
    row_pattern = re.compile(
        r"^\|\s*ADR-(0[1-8])\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$",
        re.MULTILINE,
    )
    adr_rows = row_pattern.findall(parent)
    if len(adr_rows) != 8:
        raise ParentADRTranscriptionError(
            f"Expected 8 ADR backlog rows in parent §18.3, found {len(adr_rows)}"
        )
    adr_rows.sort(key=lambda r: r[0])  # enforce ADR-01..08 order — no reorder
    # Build manifest + child entries in §18.2 7-field format
    manifest = {}
    child_entries = []
    transcribed_ts = datetime.utcnow().isoformat() + "Z"
    transcribed_date = transcribed_ts.split("T")[0]
    for adr_num, title, source in adr_rows:
        title = title.strip()
        source = source.strip()
        decision = f"{title} | source: {source}"
        decision_sha = hashlib.sha256(decision.encode('utf-8')).hexdigest()
        manifest[f"ADR-{adr_num}"] = {
            "decision_sha256": decision_sha,
            "transcribed_ts": transcribed_ts,
            "source_format": "table_row",
        }
        entry = (
            f"## ADR-{adr_num} — {title}\n\n"
            f"- **Date**: parent-inherited (transcribed {transcribed_date})\n"
            f"- **Status**: Accepted (parent decision, immortal in child build)\n"
            f"- **Context**: Parent workflow.md §18.3 backlog row — see Source.\n"
            f"- **Options considered**: parent-inherited (see parent workflow.md region cited in Source).\n"
            f"- **Decision**: {decision}\n"
            f"- **Consequences**: parent-inherited (see parent workflow.md region cited in Source).\n"
            f"- **Related**: parent workflow.md §18.3"
        )
        child_entries.append(entry)
    # Write child ADR file (parent-prefix verbatim) + manifest (atomic)
    new_child_prefix = "\n\n".join(child_entries)
    child_existing = Path(child_adr_path).read_text(encoding='utf-8') if Path(child_adr_path).exists() else ""
    Path(child_adr_path).write_text(new_child_prefix + "\n\n" + child_existing, encoding='utf-8')
    Path(manifest_path).write_text(yaml.safe_dump(manifest, allow_unicode=False), encoding='utf-8')
    audit_emit("parent-adr-transcription-complete", manifest_path=str(manifest_path), adr_count=8)
```

#### §18.3.1.3 Hook verification (E30-H 정합)

| Hook | 검증 |
|---|---|
| `parent_adr_format_drift` (§6.2 / P7.10) | (a) child ADR file의 첫 8 entry가 ADR-01~08 순서대로 존재; (b) 각 ADR이 §18.2 7-field 구조 충족; (c) 각 ADR의 `Decision` text sha256이 `parent_adr_sha256_manifest.yaml`과 일치. 어느 하나라도 위반 시 exit 2 |
| Nightly cron | manifest 파일 자체가 stale (parent workflow.md mtime > manifest mtime + 24h) 시 audit `parent-adr-manifest-stale` + S0-prereq-B re-run 의무 |

#### §18.3.1.4 Update protocol (E30-H 정합)

| 조건 | Action |
|---|---|
| Parent workflow.md의 ADR-01~08 중 하나라도 변경 (workflow.md 자체 ADR이 supersede되거나 신설) | (1) S0-prereq-B re-run obligatory before next child build; (2) `parent_adr_sha256_manifest.yaml` 갱신; (3) child ADR file 첫 8 entry verbatim re-transcribe; (4) ADR-46 (E30-H) 본 protocol에 의한 자동 동기 박제 |
| Child build에서 parent ADR-01~08을 *수정 시도* | `parent_adr_format_drift` hook → exit 2 — child는 parent ADR-01~08을 *읽기 전용*으로 취급. 새 결정은 ADR-09~46 신설 또는 supersede ADR로 박제 |

> **★ 제1 목적 연결**: 부모 결정의 verbatim 전사는 *유전 무결성* (DNA inheritance) 보장 — 자식 시스템이 부모 결정을 *재해석*하여 silent drift 발생을 차단.
>
> **Local-Execution Invariant**: 모든 transcription·verification은 로컬 FS — 외부 호출 0건.
>
> **SOT/RLM Preservation**: parent ADR-01~08은 child ADR file의 *immortal prefix* — 변경 0건. ADR-09~46만 child가 evolve.

### §18.4 New ADRs (38 — this coding spec, E1~E30)

| ADR | Title | Source | Lock |
|---|---|---|---|
| ADR-09 | Fork = local temp directory, not git worktree | §11.1 | E4 |
| ADR-10 | Slash commands child-local only | §7 | E5 |
| ADR-11 | T3 swarm collapse = user-confirmed + 60s timeout → T4 | §12.1 | E6 |
| ADR-12 | TDD timing = per-file test-first | §15.4 | E7 |
| ADR-13 | Test framework = pytest | §15.1 | E3 |
| ADR-14 | agent-factory + fork-manager Phase 0 build; subagent-creator deferred | §5.1·5.2 | E2 변경 |
| ADR-15 | Parent path = realpath snapshot at copy-time | frontmatter | E1 |
| ADR-16 | Eval-criteria files = Step 11 prerequisite (S0 prereq) | §17·18·19 | E8 격상 |
| ADR-17 | RLM Dual-Layer (L1 + L2 모두 active) | §14.4 | E9 |
| ADR-18 | Concurrency Model (Agent ID + Lane Registry + WAL + CAS + Lane Isolation) | §13.5 | E10 |
| ADR-19 | Philosophy Preservation Self-Check (PPC-1~5 통합 with CCP) | §25 | E11 |
| ADR-20 | Quality-Extended Mode (user explicit assertion only) | §19.6 | E12 |
| ADR-21 | English-Only Operation — internal narration channels English mandatory; 5-channel Korean whitelist exhaustive | §16 + §6.2 + §25 PPC-6 | E13 |
| ADR-22 | Per-Step Korean Translation Pairing — every Step output artifact gets `*.ko.md` companion via @translator + frozen English original (`chmod 0444` + `frozen_sha256`) + Step exit gate | §9 + §13.2 + §6.2 + §25 PPC-7 | E14 |
| ADR-23 | Translator source = parent `.claude/agents/translator.md` realpath copy at S4 + parent `translations/glossary.yaml` realpath copy at S6 | §21.1 + §16.3 | E14b |
| ADR-24 | Change-Intent Gate — every commit-equivalent transition emits audit.jsonl `change-intent` record (classification·motivation·impact_set·ccp_classification); PPC-1 augmented; missing → block | §6.2 + §13.2.1 + §13.5.3 + §25.2 + §25.7 | E15 |
| ADR-25 | Cross-Section Dependency Matrix — §22.4 ripple-map mandatory lookup on every PR; missing sync targets → block | §22.4 + §3.2 R17 + §6.2 | E16 |
| ADR-26 | PPC Gate Ordering — partial-order PPC-1 > PPC-3 > PPC-2 > PPC-4 > PPC-6 > PPC-5 > PPC-7; on co-fire root attribution = highest-priority gate | §25.10 | E17 |
| ADR-27 | Orchestrator Decomposition — `orchestrator_loop` thin scheduler + 4 sub-routines (lifecycle / sot-write / ppc-self-check / translation-pairing); god-object regression blocks PR | §3.3 + §15.5 | E18 |
| ADR-28 | Dispatcher Branch Priority — §6.5 partial-order P0~P9 + short-circuit semantics; new branches require priority declaration + ADR | §6.5 | E19 |
| ADR-29 | Translation Pairing Policy SoT — §9.6 single SoT for E14 invariants (TP-1~10); 9 reference sites sync-update mandatory | §9.6 | E20 |
| ADR-30 | LLM Advisory False-Negative Tracking — audit.jsonl `llm_advisory_fail_no_block` counter + §22.5 nightly review; threshold N=5 blocks next Step entry | §22.5 + §13.2 ppc_last_check | E21 |
| ADR-31 | Sub-agent vs Agent-Teams Decision Tree — §2.4-bis Q1~Q5 quality-first decision; speed/token rationale rejected | §2.4-bis | E22 |
| ADR-32 | Ko-Pair Absorption Helper — §9.7 single helper for swarm/fork/step-exit ko-pair enforcement; distributed implementation blocks PR | §9.7 + §10.1 + §11.4 I-4 + §3.3 sub-routine D | E23 |
| ADR-33 | Translator-Swarm Decision Rule + Translation Subtask Visibility — artifact_count ≥ 4 OR cumulative_size_tokens ≥ 30000 triggers §9.7 helper parallel mode (n_lanes = min(artifact_count, 8)); per-artifact `TaskCreate(translation_subtask)` + `state.yaml.translation_subtasks` row mandatory before translator invocation; sequential above threshold or missing subtask blocks PR | §9.6 TP-11 + §9.7.5 + §3.2 R18 + §3.3 sub-routine D + §6.2 hooks + §13.2 schema + §15.3 row 38 + S17.14 + S29.10 | E24 |
| ADR-34 | Glossary Versioning + Stale Cache Invalidation — `translations/glossary.yaml` carries monotonic `glossary_version` counter; bump mandatory on any term change; `state.yaml.translation_pairs[*][*].glossary_version_at_translation` populated at pair creation; older pairs marked `stale=true` + enqueued into `retranslation_queue[]` on glossary edit; queue drained at next Step entry; missing bump or missing enqueue blocks PR | §9.6 TP-12 + §3.2 R19 + §6.2 `glossary_change_invalidate` + §13.2 schema (glossary_version, glossary_version_at_translation, retranslation_queue) + §15.3 row 39 + S17.15 + S29.11 | E25 |
| ADR-35 | Semantic Preservation Verifier — combined gate (LLM-as-judge `@semantic-judge` score ≥ 4 of 5 with N=3 median + variance tracking via §22.5; AND deterministic glossary term recall ≥ 0.95) replaces the prior name-only PPC-1 신성성 with a measurable invariant. Selected option: 안2 + 안3 결합 (default chosen in 5차 박제 — user did not override). 안1 (back-translation) rejected: introduces additional LLM nondeterminism on the same surface PPC-1 was supposed to protect. combined_pass=false → PPC-1 alarm + T4 immediate. | §9.6 TP-13 + §9.8 신설 + §3.2 R20 + §6.2 `semantic_score_below_threshold` + §13.2 schema (semantic_score) + §25.2 PPC-1 augmented + §15.3 row 40 + S17.16 + S29.12 | E26 |
| ADR-36 | Translator Skill Entry — `.claude/skills/translator/SKILL.md` is the single workflow-external entry for ad-hoc translation. Skill body MUST call §9.7 helper (no bypass). Direct `@translator` invocation outside §9.7 helper or skill body → `translator_skill_bypass` exit 2. **Phase 0 = placeholder + ADR-stub**: SKILL.md contains valid YAML frontmatter + body banner "PLACEHOLDER — full impl deferred to S35 (child build)". Full implementation deferred to child build sequence S35. | §9.6 TP-14 (E27 portion) + §16.1 surface row + §6.2 `translator_skill_bypass` + §15.3 row 41 + S35 + S29.13 | E27 |
| ADR-37 | Translator Operator Commands — `/translate`·`/retranslate-step`·`/refresh-glossary` route through orchestrator (no direct SOT write). Honor orchestrator lock — invocation during `state.yaml.active_step.status == in_progress` targeting same step → `translator_command_race` exit 2. **Phase 0 = placeholder + ADR-stub**: command files contain valid YAML frontmatter + body banner "PLACEHOLDER — full impl deferred to S36 (child build)". Full implementation deferred to child build sequence S36. | §9.6 TP-14 (E28 portion) + §16.1 surface row + §6.2 `translator_command_race` + §15.3 row 41 + S36 + S29.13 | E28 |
| ADR-38 | Python Hardcode Mandate — Hallucination Containment Layer. *엄밀·100% 정확·반복 수행* 필요한 결정론 24 항목(orchestrator 4 sub-routine + q1_dispatcher 23 branch + 17 validator + PPC partial-order + TP-1~15 SoT + concurrency 5 mechanism + frozen_sha256/L1.1 + ripple-map + change_intent enum + glossary versioning + round-robin partition)을 Python stdlib(uuid·hashlib·pathlib·os·json·yaml·re·dataclasses·enum·typing·statistics·fcntl)만으로 구현 강제. **Options considered**: (A) 현 spec 유지 — LLM 휴리스틱 우회 위험 / (B) 부분 Python (필수 결정론만) — seam 모호 / (C) 전면 Python hardcode + 5 immortal data structure 박제 + AST scan validator. **Decision**: (C). LLM 휴리스틱 우회 0건 강제 + 외부 라이브러리 의존 0건 + spec drift는 §22.4 ripple-map으로 차단. **Consequences**: hook script 유지보수 비용 일부 증가 (mitigation: G-5 ≤3 ceiling 유지하기 위해 단일 q1_dispatcher 23 branch 통합) + child build에서 외부 라이브러리 import 추가 시 ADR-38 supersede 의무. **Related**: 사용자 새 절대 기준 m + §0.4-quad + §3.2 R21 + §3.3 sub-routine A·B·C·D + §6.5.6 + §9.6 TP-15 + §13.5.7 + §15.3 row 42·43·44 + S33 validate_python_hardcode.py | §0.4-quad + §3.2 R21 + §3.3 + §6.5.6 + §9.6 TP-15 + §13.5.7 + §15.3 row 42·43·44 + S33 | E29 |
| ADR-39 | LLM Advisory Seam Separation — 결정론 게이트와 LLM advisory 부분의 *명시적 경계 박제*. 결정론 함수(lifecycle_run_*, sot_write_*, ppc_self_check, gate_check 결정론 부분, 모든 hook script)는 LLM API call 0건. LLM advisory(@semantic-judge·pACS·[L2] adversarial review·PPC-1·2·5·6·7 advisory rationale)는 *advisory 채널만* 사용 — 결정론 PASS 시 advisory FAIL은 `emit_audit("llm-advisory-fail-no-block", …)` + `increment_audit_counter(...)` (§22.5)로만 효과 발휘. advisory 단독으로 `sys.exit(2)` 0건. **Options considered**: (A) advisory가 결정론과 동등한 권한 — false negative 누적 위험 / (B) advisory 완전 제거 — 미세 nuance 검출 손실 / (C) seam 분리 + §22.5 카운터로 false negative 추적 + nightly review. **Decision**: (C). 사용자 4축 (d) 품질 절대 기준 정합 — advisory 검출이 결정론 PASS와 충돌 시 *추적되지만 차단되지 않음*. **Consequences**: advisory 임계(N=5)는 사용자 단언으로 변경 가능 (E21 lock re-open) + nightly review 부담 (mitigation: §22.5 자동 hook). **Related**: §22.5 + §25.9 + ADR-30 (E21 LLM advisory tracking) + 사용자 새 절대 기준 m | §22.5 + §25.9 + §15.3 row 45 | E29 |
| ADR-40 | Translator Liveness Probe + Parallel Lane Timeout T2 Escape (D-01·D-05). translator agent invocation 후 90s 내 completion event 미감지 시 `translator_liveness_check()` raise + sub-routine D `partial_failure_recovery` invoke (max 2 retries with fresh translator_agent_id; 양쪽 실패 시 T4 per-artifact `T4-translator-die-after-2-retries`). parallel translator-swarm join_timeout=300s 만료 시 동일 메커니즘 적용. zombie active_agent (timed_out lane translator_agent_id status=active 잔존)는 §13.5.1 *step-entry cleanup*으로 자동 release (24h 대기 0건 — 종전 cleanup window 단축). **Options considered**: (A) 90s 후 즉시 T4 — 복구 가능성 무시 / (B) 무한 대기 — Quality-Extended Mode 부합이지만 default mode에서 session 영구 정지 위험 / (C) 90s probe + max 2 retry T2 escape + step-entry stale cleanup. **Decision**: (C). 절대 기준 1(품질) 정합 — translator agent crash는 일시적 OOM·network blip이 흔하므로 retry로 회복 가능; zombie cleanup window 단축으로 lane registry size growth 차단. **Consequences**: hook 1개 추가(`translator_liveness_probe` Soft-emit) + `partial_failure_recovery` 함수 + §13.5.1 augmented cleanup; child build 운영 6mo 후 90s timeout 적정성 재평가 권장. **Related**: §3.2 R8·R18 augmented + §3.3 sub-routine D + §6.2 hook + §9.7.5-bis + §12.1 T2-bis + §13.5.1 + §15.3 row 46·50 + 사용자 메타 원칙 n | §3.2 R8·R18 + §3.3 + §6.2 + §9.7.5-bis + §12.1 + §13.5.1 + §15.3 row 46·50 | E30-A |
| ADR-41 | retranslation_queue.lock + WAL state_hash Idempotent Replay (D-02·D-09). (a) `state.yaml.retranslation_queue` enqueue·drain 양쪽 모두 `fcntl.flock(LOCK_EX)` on `state.yaml.retranslation_queue.lock` (5s timeout, 3 retry); 미획득 시 `retranslation_queue_lock_violation` exit 2 (§13.5.8 신설). (b) WAL intent record `state_hash_before/after` 필드 신설 + session_start hash 검증 — 일치 시 idempotent auto-replay (orphan commit append with `idempotent_replay=true`); 불일치 시 manual recovery (auto append 0건); `wal_idempotent_replay` hook (§6.2 / P7.9) → exit 2 if recovery skips hash verification (§23.3 augmented). **Options considered**: (A) CAS만으로 충분 — queue field-level race 미감지; partial-write recovery 미정의 / (B) Redis lock + DB transaction — 외부 의존 0건 위반 / (C) fcntl.flock + state_hash sha256 비교 (Python stdlib only — E29 정합). **Decision**: (C). 절대 기준 2(SOT 단독 쓰기) 정합 — queue field race + partial-write recovery 양쪽 결손 동시 차단. **Consequences**: §13.5.8 신설 + §23.3 augmented + audit schema 확장 (state_hash_before/after); lock contention 시 T4 fallback 발생 빈도 모니터링 권장. **Related**: §13.5.8 신설 + §13.5.3 augmented + §23.3 augmented + §3.2 R19 augmented + §6.2 P7.7·P7.9 + §15.3 row 47·55 + ADR-43 (LLM advisory reset, 인접 hardening) + 사용자 메타 원칙 n | §13.5.8 + §13.5.3 + §23.3 + §6.2 + §15.3 row 47·55 | E30-B·E30-G |
| ADR-42 | Intra-Step Glossary Term Consistency (TP-16) + Parallel Lane Synonym Divergence Recovery (D-03·D-10). §9.6.1 TP-16 신설 — parallel mode 종료 직후 (또는 sequential 종료 직후) `intra_step_glossary_consistency_check(step_id)` 호출 의무 — deterministic Python set comparison으로 lane 간 동일 glossary key의 한국어 번역 분산 검출. divergence 시 §12.1 T3-bis fallback (single-translator sequential retry on ALL artifacts in step using single fresh translator_agent_id); T3 retry 후 재검증 PASS → audit `glossary-term-consistency-restored`; T3 retry 후 FAIL → §12 T4 immediate (`T4-glossary-term-inconsistency-unresolvable`). PPC-1 신성성 alarm co-fire (terminology consistency은 V-N 신성성 부속 invariant). **Options considered**: (A) §9.8 semantic_preservation_verifier만으로 충분 — per-artifact 평가만 가능, cross-artifact divergence 미검출 / (B) glossary 자체에 강제 단일 translation field 박제 — 동의어 표현 다양성 손실 (translator skill 표현력 약화) / (C) TP-16 신설 + post-translation consistency check + T3 single-translator retry. **Decision**: (C). 절대 기준 1(품질) 정합 — intra-step terminology consistency는 *측정 가능 invariant* (deterministic set comparison) — PPC-1 신성성을 한 단계 더 강화. **Consequences**: §9.7 helper 1개 함수 추가 + §6.2 hook 1개 추가 + glossary aliases field 추가 (선택적). T3 retry로 cascading T4 위험 약간 증가 — Quality-Extended Mode가 흡수. **Related**: §9.6.1 TP-16 + §9.7.5-ter + §3.3 sub-routine D R22 + §6.2 P7.8 + §12.1 T3-bis + §25.2 PPC-1 augmented + §15.3 row 56 + 사용자 메타 원칙 n | §9.6.1 + §9.7.5-ter + §3.3 + §6.2 + §12.1 + §25.2 + §15.3 row 56 | E30-C |
| ADR-43 | LLM Advisory Reset Mechanism + `/reset-llm-advisory-threshold` Slash Command + Halt-Resume Protocol (D-04). E21 LLM advisory threshold(N=5) breach 후 자동 복구 메커니즘 부재 — session 영구 정지 위험. 본 ADR로 (a) `state.yaml.ppc_last_check.llm_advisory_review_reset_ts` 필드 신설; (b) `/reset-llm-advisory-threshold` slash command 신설 (§7); (c) §23.4 신설 — halt-resume protocol (`llm_advisory_counter_review` exit 2 → user 안내 → `/reset-llm-advisory-threshold --user-asserted` invocation → `llm_advisory_reset_command_handler` exit 0 → counter reset + `llm-advisory-review-resolved` audit + 다음 Step entry unblock); (d) reset command 자격 검증 — recent breach event + user assertion 양쪽 의무. **Options considered**: (A) automatic reset on time decay (24h 후 자동 reset) — false negative 누적이 silent하게 reset됨 / (B) reset 메커니즘 미구현 — session 영구 정지 (D-04 그대로) / (C) explicit slash command + user assertion + audit trail. **Decision**: (C). 절대 기준 1(품질) + Autopilot Mode 정합 — user explicit assertion이 advisory threshold breach의 의미 있는 review를 보장. **Consequences**: slash command 1개 + hook 1개 + audit event 1개 + §23.4 protocol; user 부담 약간 증가 (T4 메시지 안내 필수). **Related**: §13.2 schema (llm_advisory_review_reset_ts) + §7 slash command + §6.2 P7.13 + §22.5.7 + §23.4 + §12.3 `T4-llm-advisory-threshold-breach` + §15.3 row 48·49 + ADR-30 (E21) + 사용자 메타 원칙 n | §13.2 + §7 + §6.2 + §22.5.7 + §23.4 + §12.3 + §15.3 row 48·49 | E30-D |
| ADR-44 | English-Only Scope Expansion (Exception Handler · audit_emit · Narration Construction) (D-06). E13 PPC-6 `english_only_violation` hook은 *저장 매체 중심* (audit.jsonl·assertions.jsonl·state.yaml restricted fields) — 코드 경로의 *string concatenation·exception handler·debug message construction*은 scope 외. 본 ADR로 (a) §3.2 R15 scope 확장 (exception handler·audit_emit kwargs·narration construction·raise/except block); (b) `exception_path_korean_scan` hook 신설 (§6.2 / P7.12) — AST scan + runtime tracing on hot-path functions; (c) Korean 문자열은 *fetch* (whitelist channels)만 허용, *concatenate*·*construct* 0건. **Options considered**: (A) 현 scope 유지 — exception path silent leak (D-06 그대로) / (B) 모든 string operation 차단 — `*.ko.md` 작성 자체가 어려워짐 / (C) scope 확장 + 3 whitelist channel 명시 (state.yaml `user_input_ko` fetch · `outputs/fallback-messages.yaml` reference · `*.ko.md` write target). **Decision**: (C). 사용자 추가 원칙 1(영어 운용) 정합 — exception path도 narration channel의 일부. **Consequences**: hook 1개 + AST scan 갱신; runtime tracing 비용 약간 증가 (mitigation: hot-path만 instrument). **Related**: §3.2 R15 augmented + §6.2 P7.12 + §25.6-bis PPC-6 강화 + §15.3 row 51 + ADR-21 (E13) + 사용자 메타 원칙 n | §3.2 R15 + §6.2 + §25.6-bis + §15.3 row 51 | E30-E |
| ADR-45 | token_count Byte-Based Hardcode (`len(Path.read_bytes())`) (D-07). E29 R18 `token_count(a)`의 구현이 미명시 — 외부 token API (Anthropic SDK·tiktoken) 의존 시 cross-platform 비결정성 + 외부 라이브러리 위반. 본 ADR로 명시: `token_count(p: Path) -> int = len(Path(p).read_bytes())` (UTF-8 byte count). Threshold 30000 bytes (~6000 English tokens 기준). 외부 token API 호출 0건. **Options considered**: (A) Anthropic SDK `count_tokens` API — 외부 의존 0건 위반 / (B) tiktoken 라이브러리 — 외부 의존 위반 / (C) byte-count via Path.read_bytes — Python stdlib only, cross-platform 결정성. **Decision**: (C). 사용자 새 절대 기준 m(E29) + 사용자 메타 원칙 n(E30) 정합 — 결정성 + cross-platform 호환성 동시 보장. **Consequences**: token count는 *byte 단위* — English 평균 4 bytes/token 기준 보수적 임계값. parallel mode 진입 빈도 약간 증가 (byte > token count 경향) — Quality-Extended Mode가 흡수. **Related**: §3.2 R18 augmented + §3.3 sub-routine D `token_count` 정의 + §6.5.6 PHM whitelist 갱신 + §6.2 P7.11 + §15.3 row 52 + ADR-33 (E24 swarm decision) + 사용자 메타 원칙 n | §3.2 R18 + §3.3 + §6.5.6 + §6.2 + §15.3 row 52 | E30-F |
| ADR-46 | Parent ADR-01~08 Verbatim Transcription Protocol (D-08). §18.3에서 parent workflow.md ADR-01~08을 *언급*만 하고 *어떻게 child build에 박제되는지* 미정의 — child ADR-09~46와 format drift 위험. 본 ADR로 §18.3.1 신설 (Parent ADR Transcription Protocol — algorithm + manifest + hook verification + update protocol). S0-prereq-D에서 `transcribe_parent_adrs()` 의무 호출 + `parent_adr_sha256_manifest.yaml` 생성 + child ADR file 첫 8 entry verbatim 박제. parent workflow.md ADR-01~08 변경 시 S0-prereq-D re-run 의무. **Options considered**: (A) 현 spec 유지 — child build에서 ADR-01~08 형식 추론 / (B) symlink to parent file — anchor ② 위반 (cross-mount 위험) / (C) verbatim transcription + sha256 manifest. **Decision**: (C). 절대 기준 1(품질) + DNA inheritance 정합 — child가 parent 결정을 *재해석*하여 silent drift 발생 0건. **Consequences**: S0-prereq-D 단계가 transcription 작업 추가 (1회만) + manifest 파일 1개; parent ADR 변경 시 child re-build 비용 (mitigation: parent ADR 변경은 드물 것 — workflow.md immortal 정합). **Parent format augmentation (E30-H 1차 빌드 시점 정합)**: §18.3 ADR backlog table은 *parent workflow.md*가 아니라 *parent workflow-coding.md* §18.3에 실제 박제 (design originally cited workflow.md — corrected at 1차 빌드 시점). 표는 ADR-01~08을 *table-row* 형태로만 박제 (`\| ADR-NN \| <Title> \| <Source> \|`) — §18.2 7-field 구조 부재. 본 ADR의 algorithm(§18.3.1.2)은 `prompt/workflow-coding.md`의 table-row를 verbatim source로 취급, child는 §18.2 7-field로 렌더링하되 Decision = `<Title> \| source: <Source>` verbatim 결합 + 나머지 6 필드는 `parent-inherited` marker. Parent가 향후 §18.2 7-field로 확장 시 algorithm 외과적 재교체 + 본 augmentation 박제 보존. **Related**: §18.3.1 신설 + §3.2 R23 + §21.1 S0-prereq-D + §6.2 P7.10 + §15.3 row 53·54 + 사용자 메타 원칙 n | §18.3.1 + §3.2 R23 + §21.1 + §6.2 + §15.3 row 53·54 | E30-H |
| ADR-47 | Anchor Priority Matrix Immortal MappingProxyType (E31-A·C5-7). 기존 spec은 anchor 1~8을 frontmatter `absolute-anchors-applied:` flat list로만 박제하고 *상호 우선순위*는 분산 단편으로만 표현 — anchor 6 vs anchor 8 충돌 시 의사결정 SoT 부재. 본 ADR로 §1.3 신설 — `ANCHOR_PRIORITY_ORDER` MappingProxyType immortal + `resolve_anchor_conflict()` deterministic resolver + anchor 6+8 conflict path → `anchor_1_direct_invocation_required`. **Options considered**: (A) frontmatter list 그대로 유지 — 충돌 시 자의 / (B) flat dict 박제 — runtime mutation 가능 / (C) MappingProxyType immortal + frozenset 5-criteria + audit log 누적. **Decision**: (C). 절대 기준 1(품질) + 사용자 4축 (a) 철학 보존 정합 — 6mo 후 유지보수자가 자의 판단 0건. anchor 6 vs anchor 8 충돌은 anchor ① 직접 호출로 해결 → 가장 높은 권위가 충돌 해소. **Consequences**: §1.3 본문 박제로 anchor 7 위반 발생 — anchor 8 재발동으로 정당화 (★ 확정 훼손 5-criteria 중 (i)·(v) 충족); ANCHOR_PRIORITY_ORDER 변경 시 ADR-47 supersede 의무. **Related**: §1.3 신설 + §3.2 R25 + §6.2 P7.21 + §13.2 schema (anchor_conflict_resolution_log) + §15.3 row 58 + 사용자 메타 원칙 o | §1.3 + §3.2 R25 + §6.2 + §13.2 + §15.3 row 58 | E31-A |
| ADR-48 | V-N Decomposition Governance Atomic Re-Mapping (E31-B·C5-3). 기존 spec은 V-N(V-1~V-10)을 frontmatter glossary `V-N`에만 정의하고 *변경 거버넌스* 미정의 — sec PRD §0.1에 "사용자 명시 승인 + Appendix A.1 일괄 재매핑 의무" 박제됐으나 *재매핑 자동화는 round-05+ 위임* (C-Map-6) → 그동안 사용자에게 수동 재매핑 부담 = anchor ④ 정면 위반. 본 ADR로 §3.2 R24 신설 + §3.3 sub-routine E 신설 — atomic re-mapping (single LLM transaction, partial 갱신 0건) + verbatim 100% 자기 검증 + 자동 롤백. **Options considered**: (A) round-05+까지 수동 재매핑 — anchor ④ 위반 (가능 훼손이 ★ 확정 훼손으로 격상) / (B) LLM 재매핑 자동화 (자기 검증 부재) — V-N 신성성 silent drift / (C) atomic single-transaction + verbatim 100% self-validation + auto-rollback on FAIL. **Decision**: (C). 절대 기준 1(품질) + anchor ④(코드 무능) + ★ verbatim 신성성 3중 정합. **Consequences**: §3.3 sub-routine E 신설 (5개 sub-routine 체계로 확장) + LLM 재매핑 비용 (mitigation: V-N 변경은 드물 것); 자기 검증 FAIL 시 변경 폐기로 V-N 신성성 우선 보호. **Related**: §3.2 R24 + §3.3 sub-routine E + §6.2 P7.20 + §13.2 schema (vn_governance_state) + §15.3 row 57 + 사용자 메타 원칙 o | §3.2 R24 + §3.3 + §6.2 + §13.2 + §15.3 row 57 | E31-B |
| ADR-49 | anchor 8 Invocation 5-Step Protocol + 5-Criteria Immortal Frozenset (E31-E·E31-H·A5-6·C5-1). 4차 박제 시 anchor 8 (적대적 방어 우선)은 정의됐으나 *재발동 거버넌스 + 식별 기준 체크리스트* 미박제 — 5차 적대적 성찰 시점에 *지금* anchor 8 발동 의사결정 절차 부재 + ★ 확정 훼손 식별 기준 자의. 본 ADR로 §1.3.3 신설 — 5단계 protocol (Identify → anchor ① call → Justification audit → Scope declaration → Cumulative log) + `ANCHOR8_INVOCATION_CRITERIA` frozenset (5 criteria immortal). **Options considered**: (A) 자의 발동 — silent regression / (B) 자동 발동 (no user assertion) — 본문 박제 무한 침식 / (C) 5단계 audit trail + 5-criteria frozenset + audit `anchor8_invocation_log` 누적. **Decision**: (C). 절대 기준 1(품질) + anchor 7(역추적 가능성) trade-off 명시 정합. **Consequences**: anchor 8 발동 시 5단계 audit 부담 (mitigation: round 단위로 통합 발동 가능) + frozenset literal AST scan; 추가 ★ 확정 훼손 발견 시 5-criteria로 재현 가능. **Related**: §1.3.1·1.3.3 + §3.2 R27·R29 + §6.2 P7.25 + §13.2 schema (anchor8_invocation_log) + §15.3 row 61·64 + 사용자 메타 원칙 o | §1.3 + §3.2 R27·R29 + §6.2 + §13.2 + §15.3 row 61·64 | E31-E·E31-H |
| ADR-50 | Phase 0 Anthropic API Outage SLA + Cumulative Tracking + Phase 3 Auto-Trigger (E31-C·A5-1). R-9 (f) E30-A 박제는 outage 시 "비기술 안내 + N분 후 재시도"만 명시 — *Phase 3 평행 진입 자동 트리거 없음* + *누적 카운터 부재*. Phase 0은 Claude-only이므로 Phase 3 폴백 부재 시 ★ V-9 즉답성 long-outage 차단. 본 ADR로 §3.2 R26 신설 — phase0_outage_state schema + 5분 단발 임계 + 15분 누적/일 임계 + Phase 3 자동 트리거 제안. **Options considered**: (A) 무한 대기 (Quality-Extended) — default mode 영구 정지 / (B) 단발 outage 종료 후 정상 복귀만 — 누적 visibility 부재 / (C) cumulative tracking + tiered thresholds (5min single + 15min daily) + Phase 3 escalation. **Decision**: (C). 절대 기준 1(품질) + ★ V-9 즉답성 정합. 임계 5분/15분은 능동 추정 박제 (사용자 부정 시 ADR-50 supersede). **Consequences**: state.yaml 신규 schema field (phase0_outage_state) + nightly counter reset (24h boundary) + Phase 3 평행 진입 사용자 결정 부담 (Q-σ 미승인 시); long Phase 0 운영 안정성 향상. **Related**: §3.2 R26 + §6.2 P7.22 + §12.1 T1-bis + §13.2 schema (phase0_outage_state) + §15.3 row 59 + ADR-08 (Phase 0 single-agent fallback) + R-9 (f) + 사용자 메타 원칙 o | §3.2 R26 + §6.2 + §12.1 + §13.2 + §15.3 row 59 | E31-C |
| ADR-51 | Phase-Dependent SC-6.3 Trilemma Thresholds (E31-F·B5-1). PRD SC-6.3 ★ 측정 3중 trilemma는 *3 면 모두 PASS 시에만* SC-6.3 PASS 박제됐으나 *면-③ 외부 검증은 6개월 운영 후 시점*만 가능 → Phase 0/1 동안 영구 FAIL → ★ 만족 측정 부재. 본 ADR로 PHASE_DEPENDENT_SC_THRESHOLDS MappingProxyType immortal — Phase 0/1는 면-① + 면-② 2면 / Phase 2+는 3면 모두. **Options considered**: (A) 3면 시점 무관 — Phase 0/1 영구 FAIL / (B) 면-③ 영구 추가 (즉시 시작) — 6개월 데이터 부재로 무의미 / (C) phase-dependent thresholds. **Decision**: (C). 절대 기준 1(품질) + Phase별 의미 있는 측정 정합. **Consequences**: Phase transition 시 SC-6.3 임계 전환 trigger; PRD W-4.5 (SC-6.3 면-③ vs SC-7 인스펙터 중복 분리)와 cross-ref 동기 필요. **Related**: PHASE_DEPENDENT_SC_THRESHOLDS + §6.2 P7.27 (sc63_phase_violation hook) + §15.3 row 62 + 사용자 메타 원칙 o | PHASE_DEPENDENT_SC_THRESHOLDS + §6.2 + §15.3 row 62 | E31-F |
| ADR-52 | Appendix RLM Rolling 3-Tier Policy (E31-I·C5-6). 기존 PRD Appendix C 1·2·3·4차 반영 로그는 *flat 누적* — 5차·6차·7차 추가 시 무한 확장 + RLM 본질(활성/압축/archive 3-tier) PRD 자체에 미적용. CLAUDE.md의 RLM 패턴 정신을 자식 시스템 빌드에 발현하는 본 spec이 부모 결함을 그대로 답습. 본 ADR로 §14 augmented + §3.2 R30 신설 — 활성 layer (최신 2 round verbatim) / 압축 layer (3+ round 전 *집계 줄*만) / archive layer (≥ 5 round 전 별도 문서). **Options considered**: (A) flat 누적 그대로 — 부록 무한 확장 / (B) 단일 archive 임계 (round ≥ 3 전부 분리) — 최근 round 비교 손실 / (C) 3-tier 활성/압축/archive — RLM 정신 정합. **Decision**: (C). 사용자 4축 (c) RLM 패턴 절대 유지 + 절대 기준 1(품질) 정합. **Consequences**: 압축 layer aggregation 작업 (반영 매트릭스 1줄로 환원) + archive 별도 파일 (`prompt/prd-archive/reflection-rounds-N-to-M.md`) + cross-ref 유지 의무. **Related**: §14 augmented + §3.2 R30 + §6.2 P7.26 + §13.2 schema (appendix_rlm_state) + §15.3 row 65 + 사용자 메타 원칙 o (RLM 본질 PRD 부록 내재) | §14 + §3.2 R30 + §6.2 + §13.2 + §15.3 row 65 | E31-I |
| ADR-53 | Cross-Ref Matrix Completeness Validator (E31-D·A5-5·W-4.3·W-4.4). 4차 박제에서 NFR-9 가-7·R-10 신규 박제 후 Appendix A.1·B.1 매트릭스 갱신 의무가 *다음 round 보류* — anchor 7(역추적 가능성) 위반 1턴 지속. 본 ADR로 `validate_cross_ref_matrix.py` (S33) 신설 — Appendix A.1 V-N matrix + Appendix B.1 final-research §N cross-ref + workflow-coding.md §22.4 ripple-map 3 매트릭스 간 *결정성 diff scan*. **Options considered**: (A) 수동 갱신 의무 — 4차 W-4.3·W-4.4 형태 보류 반복 / (B) 자동 갱신 (LLM) — 정합성 보장 부재 / (C) drift detection + nightly cron + PR 거부. **Decision**: (C). 절대 기준 1(품질) + anchor 7 정합. **Consequences**: nightly cron 실행 비용 (mitigation: deterministic Python set comparison — sub-second) + 신규 박제 시 매트릭스 갱신 강제. **Related**: §22.4 강화 + §6.2 P7.23 (cross_ref_matrix_completeness hook) + §15.3 row 60 + S33 + 사용자 메타 원칙 o | §22.4 + §6.2 + §15.3 row 60 + S33 | E31-D |
| ADR-54 | Appendix Size Threshold Self-Check (E31-G·B5-5). M-Map-3에서 부록 분량 임계가 박제됐으나 *임계값 자체는 미정의* — 현재 PRD 부록/본문 ~56% 도달 (M-Map-3 후 첫 측정), 5차 추가 시 60% 도달 임박. 본 ADR로 §3.2 R28 신설 — 부록/본문 비율 50%/60%/75% 3단계 임계 + nightly cron 측정. **Options considered**: (A) 임계 미박제 — 무한 확장 / (B) 단일 임계 (예: 1.5배 시 분할) — 점진적 경고 부재 / (C) tiered thresholds (50%/60%/75%) + nightly 측정 + ≥ 75% mandatory separation. **Decision**: (C). 사용자 4축 (a) 철학 보존 + (d) 품질 절대 정합. 임계 50/60/75는 능동 추정 박제 (사용자 부정 시 ADR-54 supersede). **Consequences**: nightly cron 추가 + ≥ 75% 도달 시 별도 파일 분리 작업 (e.g., `prompt/prd-archive/reflection-rounds-N-to-M.md`); 분리 후에도 cross-ref 유지 의무 (anchor 7 정합). **Related**: §3.2 R28 + §6.2 P7.24 + §15.3 row 63 + ADR-52 (RLM rolling 정합) + 사용자 메타 원칙 o | §3.2 R28 + §6.2 + §15.3 row 63 | E31-G |
| ADR-55 | Cross-Round Adversarial Continuum Sub-Routine E + Audit Trail (E31 통합). 7차 박제 후 5차 적대적 성찰 22 공격(A 7+B 7+C 8) 결과는 *4차 박제 자체의 결함*을 표면화 — anchor 8 메타 결함 (재발동 거버넌스 + 식별 기준 + ★ 우선순위 매트릭스 3 미완성). 본 ADR로 §3.3 sub-routine E (cross-round adversarial continuum executor) 신설 — round-N 적대적 성찰 결과 → round-N+1 박제 절차 표준화 + audit `adversarial-round-N-completed` event schema + cross-round drift detection. **Options considered**: (A) round 별 독립 처리 (현 상태) — 누적 결함 silent regression / (B) round 통합 단일 실행 — 분리된 적대적 시각 손실 / (C) sub-routine E executor + cross-round audit log + drift detection. **Decision**: (C). 절대 기준 1(품질) + 사용자 4축 (a) 철학 보존 정합. **Consequences**: §3.3 4 → 5 sub-routine 확장 + audit log schema 신규 (round_n, attack_findings, defense_decisions, anchor8_invocations) + nightly cross-round drift scan. **Related**: §3.3 sub-routine E + §13.2 schema (cross_round_continuum_log) + §22.5.8 신설 + §25.10.7 신설 + 사용자 메타 원칙 o | §3.3 + §13.2 + §22.5.8 + §25.10.7 | E31 통합 |

### §18.5 Update protocol

ADR append-only. 새 ADR 추가 시 단조 증가 번호. Supersede = 새 ADR `Status: accepted` + 옛 ADR `Status: superseded by ADR-NN`.

#### §18.5.1 Two-tier supersede authority (9th Senior-Reflection 정정 — C-2.4 / 신규 E-lock 추가 0건 — §18.3.1 augmentation)

| Tier | 범위 | 권한 | Mutation 시 hook |
|---|---|---|---|
| **Parent (ADR-01~08)** | parent workflow.md 박제 — child build에 verbatim transcribe (§18.3.1 / S0-prereq-D) | **FROZEN** — child build 운영 중 supersede 시도 0건. parent re-build (S0-prereq-D re-run)으로만 갱신 가능 | `parent_adr_format_drift` (S17.26 / P7.10) — mutation detect 시 exit 2 |
| **Child (ADR-09~55)** | this file 박제 — child build 운영 중 의사결정 자유 | **SUPERSEDABLE** — child build가 (a) 새 ADR `Status: accepted` 박제, (b) 옛 ADR `Status: superseded by ADR-NN` mutation, (c) `audit.jsonl` `adr-supersede` event emit (필드: `superseded_id`, `superseding_id`, `change_intent_id`, `rationale`, `ts_iso8601`, `event_ts_ns`), (d) §22.4 ripple-map cell 재계산 의무 (S29.5 trigger) | 별도 hook 부재 — orchestrator R6 (PPC-1 + change_intent record 의무)로 강제 |

**근거**: parent ADR mutation = DNA inheritance 위반 (soul.md §0). child ADR mutation = child build 자체 진화 자유. 두 권한의 *명시 boundary*가 없으면 6mo 후 child가 parent ADR-01~08 supersede 시도 → silent inheritance corruption.

> **★ 제1 목적 연결**: ADR이 *"왜 이렇게 결정했는지"* 연결을 영구 박제 — C 적대적 에이전트 (★-purpose disconnection) 방어.
>
> **Local-Execution Invariant**: ADR 자식 로컬.
>
> **SOT/RLM Preservation**: SOT 결정 변경 시 ADR 의무 — 변경 추적성 보강.

---

## §19. Code Quality Guide — Authoring Plan + PPC + Quality-Extended

### §19.1 위치 및 시점

`${BUILD_HOME}/docs/code-quality-guide.md`. **Step 11 빌드 시작 *전* prerequisite (E8 격상)**.

### §19.2 Required sections

| Section | Content |
|---|---|
| Cyclomatic complexity | soft cap 10 / function ≥15 requires comment |
| Function length | soft cap 50 lines / ≥80 requires extraction |
| Test coverage | hooks ≥90% / validate ≥95% / SOT atomic+CAS+WAL 100% / fallback 100% / PPC 100% / RLM ≥95% |
| TDD protocol | red → green → refactor (per-file E7) |
| pACS code review | reviewer reads this file before L2 review; min(F,C,L) ≥ 0.7 |
| Error message style | user-facing: Korean non-tech; developer: English structured |
| Logging | all events to `audit.jsonl`; no stdout/stderr in production hooks |
| Performance budgets | hook p95 latency 500ms / orchestrator step 360s (Default) / Quality-Extended 비활성 |
| Security | path within `${BUILD_HOME}` (no `..`); subprocess `shell=False` always |
| **Concurrency invariants (E10)** | 5 메커니즘 함께 작동 의무 |
| **RLM dual-layer (E9)** | L1+L2 모두 active 필수 |
| **PPC-1~7 self-check (E11+E13+E14)** | §25 — 모든 commit 전 의무 |
| **Quality-Extended Mode (E12)** | §19.6 — 사용자 명시 단언만 진입 |
| **English-only operation (E13)** | Internal narration 채널 영어 의무 (§16.1). 위반 시 PR 거부. 5-channel whitelist 외 한국어 자유 생성 0건 — `english_only_violation` hook (PPC-6) 통과 필수 |
| **Per-step translation pair coverage (E14)** | 모든 Step 산출물 `*.ko.md` 쌍 100%. `per_step_translation_pair_check` (§9.4) PASS + `frozen_sha256` 무결성 (§9.5) 100% — `translation_pair_missing` hook (PPC-7) 통과 필수 |
| **Change-intent gate (E15)** | 모든 commit 직전 audit.jsonl `change-intent` record 박제 의무. PPC-1 augmented gate (§25.2). |
| **Cross-section ripple matrix (E16)** | §22.4 매트릭스 lookup 의무. PR review 시 sync target 검증 박제. |
| **PPC gate ordering (E17)** | §25.10 partial-order + interaction matrix. 동시 발화 시 root_attribution 결정성. |
| **Orchestrator decomposition (E18)** | `orchestrator_loop` 4 sub-routine. 각 sub-routine 응집도 단일·unit-testable. |
| **Dispatcher branch priority (E19)** | §6.5 P0~P9 + short-circuit semantics. 신규 branch 우선순위 의무. |
| **Translation pairing SoT (E20)** | §9.6 단일 SoT. 분산 reference site 9곳 sync. |
| **LLM advisory false-negative tracking (E21)** | §22.5 + audit.jsonl 카운터. 임계 N=5 + nightly review. |
| **Agent-Team decision tree (E22)** | §2.4-bis Q1~Q5 품질 기반. 속도·토큰 사유 0건. |
| **Ko-pair helper (E23)** | §9.7 단일 helper. swarm/fork 분산 호출 0건. |
| **Python Hardcode Mandate (E29 — 사용자 새 절대 기준 m)** | 결정론 24 항목 Python stdlib only. 외부 import 0건. LLM API call이 결정론 함수 안 0건. 5 immortal data structure(GATE_PRIORITY_ORDER·DISPATCHER_PRIORITY·TP_TABLE·RIPPLE_MATRIX·HANGUL_RANGE) tuple/frozenset/MappingProxyType. LLM advisory는 §22.5 카운터로만 (block 0건). `validate_python_hardcode.py` (S33) AST scan 통과 의무. |
| **Advisory seam separation (E29)** | 결정론 함수 안에서 LLM API call 0건. LLM advisory는 `emit_audit("llm-advisory-fail-no-block",…)` + counter 증분만. advisory 단독으로 `sys.exit(2)` 발화 0건. 인위적 all-fail advisory test에서 overall PASS 100%. |

### §19.3 Maintenance

품질 임계 미달 시 fix 또는 ADR로 amend.

### §19.4 Quality-First Spirit (사용자 4축 (d) 정합)

| 임계 | Default | Quality-Extended (E12) |
|---|---|---|
| 모든 watchdog timeout | active | disabled (∞ wait) |
| pACS phase threshold | 0.7 (Phase 0) | 사용자 단언 시 상향 가능 (예: 0.85) |
| Adversarial review depth | Step 14 [L2] @reviewer 1회 | 사용자 단언 시 다회차 가능 |

### §19.5 PPC-1~5 self-check (E11 통합 박제 — §25에서 상세)

본 절은 §25를 참조. *모든 코드 변경 commit 전* 5 게이트 PASS 의무.

### §19.6 Quality-Extended Mode (E12 신규 박제)

> **사용자 4축 (d) 직접 발현**: "속도·토큰 비용 완전 무시. 품질·질적 수준이 절대 기준."

#### §19.6.1 모드 정의

| 모드 | watchdog | pACS 임계 | Adversarial depth |
|---|---|---|---|
| **Default** | active (120/300/360/600/60s) | 0.7 (Phase 0) | Step 14 [L2] 1회 |
| **Quality-Extended** | disabled (∞) | 사용자 단언 시 상향 (e.g., 0.85) | 사용자 단언 시 다회차 |

#### §19.6.2 진입·이탈

```yaml
# ${BUILD_HOME}/.claude/assertions.jsonl 의 record 추가:
{
  "type": "quality_extended_assertion",
  "active": true,
  "asserted_ts_iso8601": "2026-MM-DDTHH:MM:SSZ",
  "asserted_by_user": true,
  "scope": "next_answer | next_step | session | until_revoked",
  "reason": "<사용자 자연어 — 박제만, 시스템 추정 0건>"
}
```

진입 = 사용자 자연어 ("품질 우선 모드", "Quality-Extended on", `/quality-extended on`)
이탈 = 사용자 자연어 ("기본 모드로", "Quality-Extended off", `/quality-extended off`)

#### §19.6.3 절대 금지

- **자동 진입 0건** — 시스템·orchestrator·hook 어느 것도 자동으로 활성화 불가
- **PPC-1~5 우회 0건** — Quality-Extended에서도 PPC FAIL 시 즉시 T4
- **anchor 위반 0건** — Quality-Extended는 timeout만 비활성, anchor는 모두 active

#### §19.6.4 audit 의무

진입·이탈 record 모두 `assertions.jsonl` (★ 단언 영역) + `audit.jsonl` 양쪽 박제. session_start hook이 active flag 읽음.

#### §19.6.5 검증

| 검증 | 메커니즘 |
|---|---|
| 자동 진입 차단 | code review에서 `quality_extended.active = true` 쓰기는 *user assertion event handler에서만* — 다른 경로는 PPC-2 violation |
| 사용자 인지 | 진입 시 Korean message 박제: "Quality-Extended 모드 활성 — watchdog 비활성. 무한 대기 가능합니다." |
| 이탈 누락 방지 | session_end 시 active flag 잔존하면 audit "quality-extended-leaked" |

> **★ 제1 목적 연결**: V-5·V-6·V-7·V-8 신성성 검증이 timeout으로 인해 단축되는 일이 없음 — 사용자가 시간 통제. anchor ④ 정합.
>
> **Local-Execution Invariant**: 모든 모드 토글은 로컬 assertions.jsonl.
>
> **SOT/RLM Preservation**: Quality-Extended는 *시간 임계*만 비활성 — SOT 패턴·RLM·anchor·PPC 모두 active.

---

## §20. Decision Lock-in (E1–E31)

| ID | Question | Lock | Re-open trigger |
|---|---|---|---|
| **E1** | Parent path snapshot | realpath at copy-time | User repo move + assertion |
| **E2** | Self-built skills | **agent-factory + fork-manager Phase 0 빌드 / subagent-creator defer** | Phase 1+ 5-recipient 확장 |
| **E3** | Test framework | pytest | (none) |
| **E4** | Fork implementation | local temp directory + 3-layer invariant | Child becomes git repo |
| **E5** | Slash command location | child-local only | Trigger from parent session |
| **E6** | Swarm-collapse mode | **user-confirmed + 60s timeout → T4** | User asserts silent downgrade |
| **E7** | TDD timing | per-file test-first + S24 integration full-pass | True suite-first pressure |
| **E8** | Eval-criteria files | **Step 11 빌드 prerequisite (S0 prereq)** | (none — already optimal) |
| **E9** | RLM | **Dual-Layer (L1 + L2 모두 active)** | (none — preservation only) |
| **E10** | Concurrency | **Agent ID + Lane Registry + WAL + Versioned CAS + Lane Isolation** | Workload <5 agents indefinitely (unlikely) |
| **E11** | Philosophy preservation | **PPC-1~5 integrated with CCP-1~3** | (none — anchor-equivalent) |
| **E12** | Quality execution | **Default mode default; Quality-Extended user explicit assertion only** | (none — preservation only) |
| **E13** | English-only operation | **Internal narration channels (audit/WAL/assertions/Task/state.yaml string fields/orchestrator planning) English mandatory; Korean ONLY via 5-channel whitelist (fallback fixed-table / `*.ko.md` / `user_input/*.ko.txt` / glossary Korean term / E6 confirmation echo)** | (none — user 추가 원칙 1; ADR 의무 only for whitelist channel addition) |
| **E14** | Per-step Korean translation pairing | **Every Step output artifact (incl. swarm/fork outputs) MUST have `*.ko.md` companion via @translator + L1.1 PASS + `state.yaml.translation_pairs` record. English original frozen via `chmod 0444` + `frozen_sha256`. `per_step_translation_pair_check` (§9.4) at every Step exit. Missing pair OR `frozen_sha256` mismatch → T4 immediate (bypasses T1·T2·T3, parallel to E11/E13 PPC FAIL precedence).** | (none — user 추가 원칙 2) |
| **E14b** | Translator source | **Parent `.claude/agents/translator.md` realpath copy at S4 + parent `translations/glossary.yaml` realpath copy at S6 (S6 already in §21.1; E14b lock makes this explicit)** | (none — E1 정합) |
| **E15** | Change-Intent Gate | **Every commit-equivalent transition MUST emit audit.jsonl `change-intent` record (classification ∈ {bugfix,refactor,perf,feature,docs} · motivation · constraints[] · impact_set[] · ccp_classification ∈ {ccp1,ccp2,ccp3}). Missing record → `change_intent_missing` hook (§6.2) exit 2 → block commit. PPC-1 augmented gate (§25.2).** | (none — CCP-1 데이터 구조화) |
| **E16** | Cross-Section Dependency Matrix | **§22.4 matrix lookup MANDATORY on every PR-equivalent change. Column = source section, row = sync-update targets. Missing sync targets → `cross_section_ripple_lookup` hook (§6.2) exit 2 → block PR. Quality-Extended Mode does NOT relax (structural correctness, not timeout).** | (none — CCP-2 영향 분석) |
| **E17** | PPC Gate Ordering | **PPC-1 > PPC-3 > PPC-2 > PPC-4 > PPC-6 > PPC-5 > PPC-7 partial-order (§25.10). On co-fire, `root_attribution` = highest-priority failed gate; lower-priority gates recorded as `co_failures[]`. Idempotent across runs.** | (none — CCP-3 결정성) |
| **E18** | Orchestrator Decomposition | **`orchestrator_loop` is a thin scheduler. 4 sub-routines: A.lifecycle / B.sot-write / C.ppc-self-check / D.translation-pairing (§3.3). Each sub-routine is unit-testable + cohesion-single. God-object regression → §15.3 row 32 block PR.** | (none — CCP-3 응집도) |
| **E19** | Dispatcher Branch Priority | **`q1_dispatcher.py` PostToolUse branches partial-order P0~P9 (§6.5). Hard short-circuit (P0~P7 exit 2 + audit `short_circuit_skipped[]`); Soft (P8~P9 warning). New branch without priority declaration → block PR.** | (none — CCP-3 설계) |
| **E20** | Translation Pairing Policy SoT | **§9.6 single SoT for E14 invariants (TP-1~10). 9 reference sites (§9.1·§9.4·§9.5·R8·R16·§13.2·§10.1·§11.4 I-4·§25.6-ter·ADR-22) reference §9.6 only. Policy change without §9.6 sync → block PR.** | (none — CCP-3 결합도) |
| **E21** | LLM Advisory Tracking | **PPC LLM advisory failures recorded via audit.jsonl `llm_advisory_fail_no_block` counter (§22.5). Threshold N=5 cumulative for any single PPC gate + no `llm-advisory-review-resolved` event → next Step entry blocked. Nightly review hook MANDATORY.** | User asserts cumulative threshold change |
| **E22** | Agent-Team Decision Tree | **Sub-agent vs swarm selection MUST follow §2.4-bis Q1~Q5 quality-first decision tree. ADR rationale containing "speed" or "token saving" → reject. G-4 ≤5 + G-5 ≤3 ceilings = hard constraint.** | User asserts ceiling change |
| **E23** | Ko-Pair Absorption Helper | **swarm/fork/step-exit ko-pair enforcement via §9.7 `enforce_ko_pair_for_absorption` single helper ONLY. Direct `freeze_english_original` or `translator_invoke_for_artifact` calls outside §9.7 → static analysis reject. Bypass attempts → §6.2 `ko_pair_helper_invocation_check` exit 2.** | (none — CCP-3 결합도) |
| **E24** | Translator-Swarm Decision Rule + Translation Subtask Visibility | **artifact_count ≥ 4 OR cumulative_size_tokens ≥ 30000 → §9.7 helper invoked in parallel mode (n_lanes = min(artifact_count, 8) per G-4 ceiling). Per-artifact `TaskCreate(translation_subtask)` + `state.yaml.translation_subtasks[step_id][artifact_relpath]` row MANDATORY BEFORE translator invocation. Sequential above threshold → `translator_swarm_decision_violation` exit 2. Missing subtask row → `translation_subtask_orphaned` exit 2. Quality-Extended Mode does NOT relax (E24 is throughput correctness for cascading T4 prevention).** | User asserts threshold change (artifact_count or cumulative_size_tokens) AND ADR-33 supersession |
| **E25** | Glossary Versioning + Stale Cache Invalidation | **`translations/glossary.yaml` MUST carry monotonic `glossary_version` counter. Bump (+1) MANDATORY on every term add/remove/edit. `state.yaml.translation_pairs[*][*].glossary_version_at_translation` populated at pair creation. On glossary edit, every pair with `glossary_version_at_translation < new_version` → `stale=true` + enqueued into `state.yaml.retranslation_queue[]`. Queue drained at next Step entry (R19) BEFORE R2 Pre-processing. Missing bump or missing enqueue → `glossary_change_invalidate` exit 2.** | (none — CCP-3 silent rot 방지) |
| **E26** | Semantic Preservation Verifier (PPC-1 measurable) | **After L1.1 PASS, BEFORE `record_translation_pair`, invoke `semantic_preservation_verify(en, ko)` (§9.8). Combined gate: `combined_pass = (judge_score >= 4 of 5) AND (term_recall >= 0.95)`. Judge = `@semantic-judge` sub-agent N=3 median; variance > 1 → `llm_advisory_fail_no_block` (§22.5). Term recall = deterministic glossary key match ratio. combined_pass=false → `semantic_score_below_threshold` exit 2 + PPC-1 신성성 alarm co-fire (root attribution per §25.10). Quality-Extended Mode does NOT relax (E26 is structural correctness for PPC-1 measurable invariant). Selected anbon: 안2 (judge) + 안3 (term recall) 결합 (5차 default — 안1 back-translation rejected per ADR-35).** | User asserts threshold change (judge_score or term_recall) AND ADR-35 supersession |
| **E27** | Translator Skill Entry | **`.claude/skills/translator/SKILL.md` is the single workflow-external translation entry. Skill body MUST call §9.7 helper. Direct `@translator` invocation outside §9.7 helper or skill body → `translator_skill_bypass` exit 2. Phase 0 = placeholder + ADR-stub; full impl deferred to child build S35.** | (none — CCP-3 결합도; full impl ADR follows at S35) |
| **E28** | Translator Operator Commands | **`/translate`·`/retranslate-step`·`/refresh-glossary` slash commands route through orchestrator (no direct SOT write). Orchestrator lock honored — invocation during `state.yaml.active_step.status == in_progress` targeting same step → `translator_command_race` exit 2. Phase 0 = placeholder + ADR-stub; full impl deferred to child build S36.** | (none — CCP-3 결합도; full impl ADR follows at S36) |
| **E29** | Python Hardcode Mandate — Hallucination Containment | ***엄밀·100% 정확·반복 수행* 필요한 결정론 24 항목(orchestrator 4 sub-routine + q1_dispatcher 23 branch + 17 validator + PPC partial-order + TP-1~15 SoT + concurrency 5 mechanism + frozen_sha256/L1.1 + ripple-map + change_intent enum + glossary versioning + round-robin partition)을 Python stdlib(`uuid·hashlib·pathlib·os·json·yaml·re·dataclasses·enum·typing·statistics·fcntl`) ONLY로 구현 강제. 외부 라이브러리 import 0건; LLM API call이 결정론 함수 안에서 호출되는 path 0건. 5 immortal data structure 박제: `GATE_PRIORITY_ORDER` (tuple) · `DISPATCHER_PRIORITY` (tuple) · `TP_TABLE` (MappingProxyType) · `RIPPLE_MATRIX` (MappingProxyType) · `HANGUL_RANGE` (tuple) — list/dict mutable container 박제 시 build fail. LLM advisory(@semantic-judge·pACS·[L2]·PPC-1·2·5·6·7 advisory)는 결정론 게이트와 *seam 분리* — 결정론 PASS면 advisory FAIL은 §22.5 `llm_advisory_fail_no_block` 카운터 증분만 (block 없음). `validate_python_hardcode.py` (S33) AST scan 통과 의무. 본 lock은 E1~E28의 *명시적 강화*이며 신규 의무 도입 0건 — spec drift 차단 + LLM 휴리스틱 우회 0건이 목적.** | User asserts external library addition (mitigation: per-import ADR-38 supersede) AND ADR-38·39 supersession |
| **E31** | Cross-Round Adversarial Continuum + Anchor-Priority Hardening Layer (CRAC-APH) | **7차 박제 후 5차 적대적 성찰(Agent A·B·C 22 공격 — A5-1~7 + B5-1~7 + C5-1~8) 결과 ★ 확정 훼손 2건 + 가능 훼손 7건 외과적 보강. (E31-A — C5-7) `ANCHOR_PRIORITY_ORDER` MappingProxyType immortal — anchor ① ≻ anchor 8 ≻ anchor ② ≡ ③ ≡ ④ ≡ ⑤ ≡ 6 ≻ anchor 7. anchor 6 vs anchor 8 충돌 시 anchor ① 직접 호출 의무 + audit `anchor-conflict-resolution-required`. (E31-B — C5-3) V-N 분해 거버넌스 atomic re-mapping + verbatim 100% 자기 검증 + 자동 롤백 (sub-routine E `vn_atomic_remap`). 자기 검증 FAIL 시 audit `vn-remap-rollback` + 변경 폐기. (E31-C — A5-1) Phase 0 Anthropic API outage SLA — 단발 5분 임계 + 누적 15분/일 임계 + Phase 3 평행 진입 자동 트리거 (Q-σ 미승인 시 fallback). state.yaml.phase0_outage_state schema + audit cumulative tracking. (E31-D — A5-5) Cross-Ref Matrix Completeness Validator — Appendix A.1·B.1 갱신 보류 자동 검출 + nightly cron + PR 거부. (E31-E — A5-6) anchor 8 재발동 5단계 protocol — Identify → anchor ① call → Justification audit → Scope declaration → Cumulative log. 5단계 audit trail 누락 시 `anchor8_invocation_protocol_violation` exit 2. (E31-F — B5-1) `PHASE_DEPENDENT_SC_THRESHOLDS` MappingProxyType immortal — Phase 0/1: 면-① + 면-② / Phase 2+: 3면 모두. SC-6.3 trilemma 시점 모순 해소. (E31-G — B5-5) 부록 분량 임계 자기 점검 — ratio_pct ≥ 50/60/75% tiered thresholds + nightly cron + ≥ 75% mandatory separation. (E31-H — C5-1) `ANCHOR8_INVOCATION_CRITERIA` frozenset immortal 5-criteria — (i) ★ 받기 차단 / (ii) ★ verbatim 신성성 invisible / (iii) ★ 충분히 이해 측정 무효 / (iv) ★ 4 키워드 임계 자의 변경 / (v) anchor ④ 직접 위반. 1+ 충족 시 anchor 8 발동 후보. (E31-I — C5-6) Appendix RLM rolling 3-tier policy — 활성 (최신 2 round) / 압축 (3+ round 전 *집계 줄*만) / archive (≥ 5 round 전 별도 문서). RLM 본질을 부록에 내재. 본 lock은 E1~E30의 *cross-round adversarial defense + anchor priority hardening 보강*이며 신규 의무 도입은 5차 결함 보강에 한정 — 기박제 invariant 침범 0건. ADR-47~55 9건 + R24~R30 7건 + sub-routine E + dispatcher P7.21~P7.28 8 branch + §0.4-hex + §1.3 본문 박제 + §13.5.9 신설 + §13.2 schema 6 필드 + §15.3 row 57~65 9 신규 test 동시 박제.** | User asserts threshold change (single 5min · cumulative 15min/day · appendix ratio 50/60/75% · anchor priority equivalence) AND respective ADR-47~55 supersession |
| **E30** | Failure-Path & SOT-Race Hardening Layer (FPSRH) | **6차 박제 후 적대적 설계 결함 탐지 10건(D-01~D-10) 외과적 보강. (E30-A — D-01·D-05) translator agent invocation 후 90s 내 completion event 미감지 시 sub-routine D `partial_failure_recovery` invoke (max 2 retries with fresh translator_agent_id; 양쪽 실패 시 T4 per-artifact `T4-translator-die-after-2-retries`); parallel translator-swarm join_timeout=300s 만료 시 동일 메커니즘; zombie active_agent step-entry cleanup으로 자동 release (24h 대기 0건). (E30-B — D-02) `state.yaml.retranslation_queue` enqueue·drain 양쪽 모두 `fcntl.flock(LOCK_EX)` on `state.yaml.retranslation_queue.lock` 5s timeout 의무 (§13.5.8 신설); 미획득 시 `retranslation_queue_lock_violation` exit 2. (E30-C — D-10·TP-16) parallel mode 종료 직후 `intra_step_glossary_consistency_check(step_id)` 의무 — deterministic Python set comparison으로 lane 간 동일 glossary key 한국어 번역 분산 검출; divergence 시 §12.1 T3-bis fallback (single-translator sequential retry); T3 retry 후 FAIL → T4 immediate. (E30-D — D-04) `state.yaml.ppc_last_check.llm_advisory_review_reset_ts` field + `/reset-llm-advisory-threshold` slash command + §23.4 halt-resume protocol — threshold breach 시 user explicit assertion으로 counter reset; reset command 자격 검증 (recent breach event + user assertion 양쪽 의무). (E30-E — D-06) §3.2 R15 scope 확장 (exception handler · audit_emit kwargs · narration construction · raise/except block) + `exception_path_korean_scan` hook (§6.2 / P7.12) — Korean 문자열은 fetch만 허용, concatenate·construct 0건. (E30-F — D-07) `token_count(p) = len(Path(p).read_bytes())` byte-based 단일 expression hardcode — 외부 token API (Anthropic SDK·tiktoken) import 0건; cross-platform 결정성 보장. (E30-G — D-09) WAL intent record `state_hash_before/after` 필드 신설 + session_start hash 검증 — 일치 시 idempotent auto-replay; 불일치 시 manual recovery (auto append 0건); `wal_idempotent_replay` hook (§6.2 / P7.9). (E30-H — D-08) §18.3.1 신설 — parent workflow.md ADR-01~08 verbatim transcription at S0-prereq-B + `parent_adr_sha256_manifest.yaml` 정합 의무; `parent_adr_format_drift` hook (§6.2 / P7.10). 본 lock은 E1~E29의 *failure-path 보강*이며 신규 의무 도입은 결함 보강에 한정 — 기박제 invariant 침범 0건; ADR-40~46 7건 + TP-16 + R22~R23 + §13.5.8 + §23.4 + §25.10.6 + §22.5.7 + §15.3 row 46~56 11 신규 test 동시 박제.** | User asserts threshold change (translator liveness 90s · queue lock 5s · LLM advisory N=5 · token_count 30000 bytes) AND respective ADR-40~46 supersession |

Lock-in은 frontmatter `decision-locks:` + 본 §20 + ADR-09~ADR-55 *세 곳 동시 박제*. 변경은 ADR 의무.

> **★ 제1 목적 연결**: 24 lock-in이 6mo+ drift 방지.
>
> **Local-Execution Invariant**: 모든 default가 anchor ② 정합.
>
> **SOT/RLM Preservation**: lock 변경은 ADR + frontmatter + §20 동시 갱신.

---

## §21. Build Sequence (Step 11 file-by-file timeline)

### §21.1 Phase 0 build steps (S = build-sub-step inside workflow.md Step 11)

> **E8 격상**: S0 prerequisite으로 평가 기준 3개 파일 PASS 의무 추가.

| S | Artifact | Prereq | TDD test |
|---|---|---|---|
| **S0-prereq-A** | `${BUILD_HOME}/docs/code-convention.md` 작성 PASS | F2 dry-run PASS | docs lint |
| **S0-prereq-B** | `${BUILD_HOME}/docs/architectural-decision-records.md` ADR-01~ADR-20 backlog 작성 PASS | S0-prereq-A | ADR format test |
| **S0-prereq-C** | `${BUILD_HOME}/docs/code-quality-guide.md` 작성 PASS | S0-prereq-A | docs lint |
| **S0-prereq-D** | (E30-H 신설 — D-08) `transcribe_parent_adrs(parent_workflow_path, child_adr_path, manifest_path)` 호출 + `${BUILD_HOME}/docs/parent_adr_sha256_manifest.yaml` 생성 + child ADR file 첫 8 entry verbatim 박제 | S0-prereq-B | parent ADR-01~08 verbatim transcription test (§15.3 row 53·54) + `parent_adr_format_drift` hook fire smoke test |
| **S0-prereq-E** | (E31-A·B·H 신설 — 8차 박제) (a) `ANCHOR_PRIORITY_ORDER` MappingProxyType + `ANCHOR8_INVOCATION_CRITERIA` frozenset + `PHASE_DEPENDENT_SC_THRESHOLDS` MappingProxyType + `VN_DECOMPOSITION` MappingProxyType — 4 immortal data structure를 `${BUILD_HOME}/.claude/orchestrator-runbook.md` Python region에 박제; (b) `${BUILD_HOME}/docs/anchor_priority_manifest.yaml` 생성 (anchor 1~8 우선순위 + 5-criteria + V-N 분해 sha256 manifest); (c) `state.yaml.vn_governance_state` + `state.yaml.anchor_conflict_resolution_log` + `state.yaml.anchor8_invocation_log` + `state.yaml.phase0_outage_state` + `state.yaml.appendix_rlm_state` 5 schema 필드 init | S0-prereq-D | 4 immortal data structure literal AST scan + 5 schema 필드 init test + manifest format test (§15.3 row 57·58·61·62·64) |
| **S0-pip** | `pip install pytest pytest-cov` (1회 로컬 인스톨) | S0-prereq-C | `pytest --version` |
| **S0** | `${BUILD_HOME}/` directory tree (`mkdir`) | S0-prereq-A·B·C·D·E + S0-pip + Fork F2 dry-run PASS | filesystem assertion test |
| **S1** | (S0-prereq-A로 이동, 격상) | — | — |
| **S2** | (S0-prereq-B로 이동, 격상) | — | — |
| **S3** | (S0-prereq-C로 이동, 격상) | — | — |
| **S4** | Parent agents copied via realpath (`reviewer.md`, `fact-checker.md`, **`translator.md` — E14b lock**) | S0 + parent realpath | sub-agent schema test |
| **S5** | Parent hooks copied (`output_secret_filter.py`, `block_destructive_commands.py`, `security_sensitive_file_guard.py`, `update_work_log.py`, `generate_context_summary.py`, `save_context.py`, `restore_context.py`, `_context_lib.py`) | S0 + parent realpath | re-run parent test suites |
| **S6** | `translations/glossary.yaml` copied via realpath (**E14b lock — translator deterministic source**) | S0 | YAML parse + glossary schema test |
| **S7** | `${BUILD_HOME}/.claude/skills/agent-factory/SKILL.md` + assets (E2) | S0-prereq-A·B·C | unit ≥20 |
| **S8** | `${BUILD_HOME}/.claude/skills/fork-manager/SKILL.md` + assets (E2) | S0-prereq-A·B·C | unit + integration ≥30 |
| **S9** | `${BUILD_HOME}/.claude/agents/q-comprehension.md` (via agent-factory) | S7 | sub-agent schema + lane-isolation declaration |
| **S10** | `${BUILD_HOME}/.claude/agents/citation-gate.md` (via agent-factory) | S7 | same |
| **S11** | `${BUILD_HOME}/.claude/agents/multi-verifier.md` (via agent-factory) | S7 | same |
| **S12** | `${BUILD_HOME}/.claude/agents/recipient-formatter.md` (via agent-factory) | S7 | same |
| **S13** | `${BUILD_HOME}/.claude/hooks/scripts/q1_dispatcher.py` (5+ branches incl. lane_isolation/orchestrator_verify) | S5 | unit ≥60 |
| **S14** | `${BUILD_HOME}/.claude/hooks/scripts/validate_citation_faithfulness.py` | S13 | unit ≥30 |
| **S15** | `${BUILD_HOME}/.claude/hooks/scripts/validate_translation_verbatim_preservation.py` | S13 | unit ≥30 |
| **S16** | `${BUILD_HOME}/.claude/hooks/scripts/lane_isolation_violation.py` (E10) | S13 | unit ≥20 |
| **S17** | `${BUILD_HOME}/.claude/hooks/scripts/verify_orchestrator_caller.py` (E10·PPC-2) | S13 | unit ≥15 |
| **S35** | `${BUILD_HOME}/.claude/skills/translator/SKILL.md` + `references/policy.md` (E27 — placeholder Phase 0; full impl deferred to child build) | S29.13 + ADR-36 | placeholder banner test + frontmatter validity + skill body §9.7 invocation requirement (when implemented) + **placeholder recognition gate (9th Senior-Reflection 정정 — C-2.7)**: SKILL.md body의 첫 비공백 줄이 `PLACEHOLDER — full impl deferred to S35 (child build)` banner 정확히 일치 + frontmatter `name`·`description`·`type` 세 필드 valid → `translator_skill_bypass` (S17.17) treats as **VALID singleton** (외부 `@translator` invocation via §9.7 helper PERMITTED). banner mismatch 또는 frontmatter invalid → singleton 부재 판정 → §9.7 helper invocation `translator_skill_bypass` exit 2 |
| **S36** | `${BUILD_HOME}/.claude/commands/{translate,retranslate-step,refresh-glossary}.md` (E28 — placeholder Phase 0; full impl deferred to child build) | S29.13 + ADR-37 | placeholder banner test + frontmatter validity + orchestrator-routing test (when implemented) + lock-check test (when implemented) |
| **S17.5** | `${BUILD_HOME}/.claude/hooks/scripts/english_only_violation.py` (E13·PPC-6) | S13 | unit ≥18 |
| **S17.6** | `${BUILD_HOME}/.claude/hooks/scripts/translation_pair_missing.py` (E14·PPC-7) | S13 | unit ≥20 |
| **S17.7** | `${BUILD_HOME}/.claude/hooks/scripts/per_step_translation_pair_check.py` (E14 — orchestrator helper, §9.4) | S15 + S17.6 | unit ≥25 (artifact enumeration / coverage / frozen_sha256 / l11_pass / swarm absorb / fork absorb) |
| **S17.8** | `${BUILD_HOME}/.claude/hooks/scripts/change_intent_missing.py` (E15 — PPC-1 augmented, §6.2) | S13 | unit ≥22 (record present + field domain + change_id match + impact_set non-empty + ccp_classification enum) |
| **S17.9** | `${BUILD_HOME}/.claude/hooks/scripts/cross_section_ripple_lookup.py` (E16 — §6.2 + §22.4 matrix) | S13 | unit ≥20 (matrix lookup determinism + missing[] empty + sync_targets enumeration) |
| **S17.10** | `${BUILD_HOME}/.claude/hooks/scripts/dispatcher_priority_validator.py` (E19 — §6.5 enforcement) | S13 | unit ≥18 (priority ordering + short-circuit semantics + new-branch declaration check) |
| **S17.11** | `${BUILD_HOME}/.claude/hooks/scripts/ko_pair_helper_invocation_check.py` (E23 — §9.7 bypass detection) | S15 + S17.6 | unit ≥20 (helper exit event present + bypass attempt detection + scope coverage) |
| **S17.12** | `${BUILD_HOME}/.claude/hooks/scripts/llm_advisory_counter_review.py` (E21 — §22.5 nightly + Step entry guard) | S13 | unit ≥22 (cumulative count per gate + threshold N=5 + reset event verification + Step entry block) |
| **S17.13** | `${BUILD_HOME}/.claude/hooks/scripts/translation_pairing_sot_drift.py` (E20 — §9.6 sync verifier) | S15 + S17.6 | unit ≥18 (TP-N edit detection + 9 reference site sync verification + drift alarm) |
| **S17.14** | `${BUILD_HOME}/.claude/hooks/scripts/orchestrator_decomposition_guard.py` (E18 — §3.3 god-object regression) | S13 | unit ≥18 (AST analysis on `orchestrator-runbook.md` Python region + sub-routine seam respect + god-object regression detection) |
| **S17.15** | `${BUILD_HOME}/.claude/hooks/scripts/agent_team_decision_validator.py` (E22 — §2.4-bis ADR rationale validator) | S13 | unit ≥15 (Q1~Q5 rationale parse + speed/token rejection + ceiling check) |
| **S17.14-bis** | `${BUILD_HOME}/.claude/hooks/scripts/translator_swarm_decision_violation.py` (E24 — §6.2·§9.7.5 enforcement) | S15 + S17.6 | unit ≥25 (artifact_count threshold + cumulative_size_tokens threshold + n_lanes deterministic + audit `translator-swarm-decision` presence + sequential-above-threshold detection) |
| **S17.14-ter** | `${BUILD_HOME}/.claude/hooks/scripts/translation_subtask_orphaned.py` (E24 — §6.2 per-artifact subtask gate) | S15 + S17.6 | unit ≥18 (TaskCreate(translation_subtask) precedes translator + state.yaml.translation_subtasks row presence + status transitions correctness) |
| **S17.15-bis** | `${BUILD_HOME}/.claude/hooks/scripts/glossary_change_invalidate.py` (E25 — §6.2 versioning + queue) | S13 | unit ≥22 (monotonic glossary_version bump detection + stale=true marking + retranslation_queue enqueue + queue drain ordering at next Step entry) |
| **S17.16** | `${BUILD_HOME}/.claude/hooks/scripts/semantic_score_below_threshold.py` (E26 — §6.2·§9.8 gate) | S15 + S17.6 + S17.14-bis | unit ≥30 (judge_score median of N=3 + variance > 1 advisory counter + term_recall computation + combined_pass logic + PPC-1 alarm co-fire emission) |
| **S17.16-bis** | `${BUILD_HOME}/.claude/agents/semantic-judge.md` (E26 — `@semantic-judge` sub-agent body + judge prompt §9.8.3 verbatim) | S4 | schema test ≥20 (frontmatter validity + judge prompt verbatim match + STRICT JSON output schema + N=3 invocation harness) |
| **S17.17** | `${BUILD_HOME}/.claude/hooks/scripts/translator_skill_bypass.py` (E27 — §6.2 skill singleton enforcement) | S13 | unit ≥18 (direct @translator detection outside §9.7 helper or skill body + skill body §9.7 invocation requirement + valid skill entry recognition + **placeholder recognition path** (9th Senior-Reflection 정정 — C-2.7): banner 정확히 일치 + frontmatter 3 필드 valid → `bypass_violation = false` (PERMITTED) / banner mismatch → `bypass_violation = true` / frontmatter invalid → `bypass_violation = true` — 3 unit 신규) |
| **S17.17-bis** | `${BUILD_HOME}/.claude/hooks/scripts/translator_command_race.py` (E28 — §6.2 operator command lock) | S13 | unit ≥15 (active_step in_progress detection + same-step targeting check + Quality-Extended override path + completed-step targeting allowance) |
| **S18** | `${BUILD_HOME}/.claude/state.yaml` bootstrap (with `version: 1`, `active_agents: []`, `lane_registry: {}`, `quality_extended: {active: false}`, **`translation_pairs: {}` — E14**, **`ppc_last_check.ppc_6_english_only: pass`** + **`ppc_7_translation_pair: pass`** + **`ppc_last_check.ppc_1_change_intent: pass`** + **`ppc_last_check.root_attribution: null`** + **`ppc_last_check.co_failures: []`** + **`ppc_last_check.cross_section_ripple_lookup: n/a`** + **`ppc_last_check.llm_advisory_fail_no_block: 0`** + **`ppc_last_check.llm_advisory_fail_no_block_per_gate: {ppc_1: 0, ppc_2: 0, ppc_5: 0, ppc_6: 0, ppc_7: 0}` — E15·E16·E17·E21**) | all above | round-trip + schema test (incl. translation_pairs schema + new ppc_last_check fields) |
| **S19** | `${BUILD_HOME}/.claude/assertions.jsonl` empty bootstrap | S18 | append + lock test |
| **S20** | `${BUILD_HOME}/.claude/audit.jsonl` empty bootstrap | S18 | append + lock test |
| **S21** | `${BUILD_HOME}/.claude/corpus/index.yaml` empty bootstrap | S18 | YAML parse |
| **S22** | `${BUILD_HOME}/.claude/longitudinal/index.yaml` empty bootstrap (RLM-L2 — E9) | S18 | YAML parse + integrity check |
| **S23** | `${BUILD_HOME}/.claude/context-snapshots/` 디렉터리 트리 (RLM-L1 — E9) | S5 | RLM-L1 init test |
| **S24** | `${BUILD_HOME}/.claude/commands/build-prd.md` | S18 | slash command lint + prereq check |
| **S25** | `${BUILD_HOME}/.claude/commands/proceed-planning.md` | S18 | slash command lint |
| **S26** | `${BUILD_HOME}/.claude/commands/inspector-demo.md` (Phase 1+ stub) | S18 | slash command lint |
| **S27** | `${BUILD_HOME}/.claude/settings.json` (hooks installed) | S13–S17, S5 | hook-fire smoke test |
| **S28** | `${BUILD_HOME}/outputs/fallback-messages.yaml` | S0 | fallback table coverage |
| **S29** | PPC-1~7 self-check 구현 (E11+E13+E14+E15+E17 — orchestrator hook 통합 + PPC-1 augmented `change_intent` sub-gate + §25.10 partial-order ordering executor) | all above | unit ≥60 (per PPC × 7 + change_intent gate + ordering determinism + co_fire root attribution) |
| **S29.5** | §22.4 Cross-Section Dependency Matrix initial population (E16) | S29 | matrix completeness test (every §-section heading appears as either source or target row, no orphan) |
| **S29.6** | §22.5 LLM Advisory Tracking init (audit.jsonl counter init + nightly review hook S17.12 wired) | S29 + S17.12 | counter init + threshold simulation test |
| **S29.7** | §6.5 Dispatcher branch priority static config (P0~P9 partial-order baked into q1_dispatcher.py) (E19) | S13 + S17.10 | priority ordering test + short-circuit audit emission test |
| **S29.8** | §9.6 Translation Pairing Policy SoT initial population + §9.7 helper integration (E20·E23) | S15 + S17.6 + S17.11 + S17.13 | TP-1~10 invariant test + 9-reference-site sync test + helper invocation determinism test |
| **S29.9** | §3.3 Orchestrator decomposition implementation — 4 sub-routines (E18) | S13 + S17.14 | per-sub-routine unit test (lifecycle ≥30 / sot-write ≥25 / ppc-self-check ≥30 / translation-pairing ≥20) + integration ≥15 |
| **S29.10** | §3.3 sub-routine D parallel mode (E24) — register_translation_subtask + run_parallel_swarm + threshold decision | S15 + S17.14-bis + S17.14-ter | parallel decision determinism test (artifact_count vs cumulative_size_tokens cross-product) + freeze barrier ordering test + lane partition determinism test |
| **S29.11** | §13.2 schema glossary_version + retranslation_queue init + drain protocol (E25) | S15 + S17.15-bis + R19 | bump monotonicity + stale enqueue + drain at next Step entry test + step in_progress race deferral test |
| **S29.12** | §9.8 semantic_preservation_verify implementation + @semantic-judge integration (E26) | S15 + S17.16 + S17.16-bis | combined_pass truth table test + N=3 variance handling + glossary term recall computation test + PPC-1 alarm co-fire test |
| **S29.13** | §16.1 surface row enforcement for skill·command files + ADR-36/37 placeholder validators (E27·E28) | S13 + S17.17 + S17.17-bis | placeholder banner presence test + skill body §9.7 invocation requirement test + command orchestrator-routing test |
| **S29.14** | **Python Hardcode invariants 통합 검증 (E29)** — orchestrator 4 sub-routine + q1_dispatcher 23 branch + 17 validator + PPC partial-order + TP-1~15 SoT + concurrency 5 mechanism + frozen_sha256/L1.1 + ripple-map + change_intent enum + glossary versioning + round-robin partition가 Python stdlib only 구현인지 결정론 통합 검증 + 5 immortal data structure(GATE_PRIORITY_ORDER, DISPATCHER_PRIORITY, TP_TABLE, RIPPLE_MATRIX, HANGUL_RANGE) tuple/frozenset/MappingProxyType 박제 검증 + advisory seam separation runtime test (artificial all-fail advisory → overall PASS 100%) | S29.9 + S29.10 + S29.11 + S29.12 + S17.x | unit ≥40 (AST scan 24 결정론 함수 + import whitelist + immortal container check + advisory seam runtime test + cross-platform hash determinism + path normalization + UUID isolation + partition determinism) |
| **S29.15** | (E30-A — D-01·D-05) `translator_liveness_check` + `partial_failure_recovery` 통합 검증 + §13.5.1 step-entry cleanup augmented + §3.2 R8·R18 augmented hook integration | S29.9 + S17.19 + S17.10 | unit ≥25 (90s probe + max 2 retry + fresh translator_agent_id per retry + step-entry zombie cleanup + per-artifact T4 emission) |
| **S29.16** | (E30-B — D-02) §13.5.8 retranslation_queue.lock 통합 검증 + drain_retranslation_queue + glossary_change_invalidate enqueue path + race injection 100-iteration | S29.11 + S17.20 | unit ≥22 + race injection chaos test (random sleep 0~50ms in critical sections × 100 iterations) → 0 silent corruption |
| **S29.17** | (E30-C — D-10·TP-16) `intra_step_glossary_consistency_check` + post-parallel hook + T3 single-translator retry + PPC-1 alarm co-fire | S29.10 + S17.21 + S17.16 | unit ≥25 (deterministic Python set comparison + divergence detection + T3 retry path + retry success/fail scenarios + PPC-1 root_attribution co-fire) |
| **S29.18** | (E30-D — D-04) `/reset-llm-advisory-threshold` slash command + `llm_advisory_reset_command_handler` + §13.2 schema (`llm_advisory_review_reset_ts`) + §23.4 halt-resume protocol | S17.22 + S17.12 + S29.6 | unit ≥22 (recent breach event check + user assertion check + counter reset + audit emit + Step entry unblock + reject scenarios) |
| **S29.19** | (E30-E — D-06) `exception_path_korean_scan` runtime tracing + AST scan + 3 whitelist channel verification | S17.23 + S17.5 | unit ≥22 (raise/except scan + audit_emit kwargs scan + f-string flow + whitelist channel pass/fail scenarios) |
| **S29.20** | (E30-F — D-07) `token_count` byte-based AST scan + cross-platform fixture (macOS+Linux identical bytes → identical count) + external API import rejection | S17.24 + S17.18 | unit ≥18 (AST literal verification + 5 external API rejection + cross-platform fixture parity) |
| **S29.21** | (E30-G — D-09) WAL `state_hash_before/after` field + §23.3 augmented recovery + idempotent auto-replay + manual recovery on mismatch | S17.25 + S29.6 | unit ≥22 (crash injection + hash match → auto-replay + hash mismatch → manual recovery + `wal_idempotent_replay` hook exit 2 on skip) |
| **S29.22** | (E30-H — D-08) `transcribe_parent_adrs` + `parent_adr_sha256_manifest.yaml` + §18.3.1 protocol + child ADR-01~08 format verification + nightly stale detection | S0-prereq-D + S17.26 | unit ≥22 (transcription completeness + 7-field structure + sha256 manifest match + drift mutation detection + parent file mtime check) |
| **S29.23** | (E31-A — C5-7) `ANCHOR_PRIORITY_ORDER` MappingProxyType literal verification + `resolve_anchor_conflict()` deterministic resolver + anchor 6+8 conflict path → `anchor_1_direct_invocation_required` audit + state.yaml.anchor_conflict_resolution_log append-only | S29.9 + S17.27 | unit ≥25 (literal AST scan + immutability runtime + 6 conflict scenario matrix (single/double/triple anchor violations) + audit emit verification + state.yaml log integrity) |
| **S29.24** | (E31-B — C5-3) sub-routine E `vn_atomic_remap()` + verbatim 100% self-validation + auto-rollback on mismatch + state.yaml.vn_governance_state schema + audit `vn-change-user-assertion` precondition | S29.9 + S17.28 | unit ≥28 (single-transaction atomicity + 5 cross-ref site update verification (Appendix A.1·B.3·FR-13·§3.7·§11-⑧) + verbatim sha256 match + auto-rollback path + WAL replay restore + governance violation hook) |
| **S29.25** | (E31-C — A5-1) Phase 0 outage SLA + cumulative tracking (single 5min · cumulative 15min/day) + Phase 3 auto-trigger | S29.6 + S17.29 | unit ≥22 (outage timer start/end + cumulative increment + single threshold breach + cumulative threshold breach + Phase 3 trigger + daily counter reset at 00:00 UTC + cross-platform fixture parity) |
| **S29.26** | (E31-D — A5-5) `validate_cross_ref_matrix.py` (S33) + nightly cron + 3-matrix consistency (workflow-coding §22.4 + prd Appendix A.1 + B.1) | S29.5 + S17.30 | unit ≥18 (matrix completeness + orphan detection + diff scan determinism + new section header detection + missing reference detection) |
| **S29.27** | (E31-E·E31-H — A5-6·C5-1) anchor 8 5-step invocation protocol + 5-criteria frozenset enforcement + state.yaml.anchor8_invocation_log append-only | S29.23 + S17.31 | unit ≥25 (5-step audit trail emission + skipped step detection (5 skip scenarios) + criteria_matched ⊆ ANCHOR8_INVOCATION_CRITERIA + frozenset literal AST scan + immutability runtime + log integrity) |
| **S29.28** | (E31-F — B5-1) `PHASE_DEPENDENT_SC_THRESHOLDS` MappingProxyType + Phase 0/1 (face-① + face-②) vs Phase 2+ (3 faces) + Phase transition trigger | S29.9 + S17.32 | unit ≥18 (literal AST scan + Phase 0 face coverage + Phase 1 face coverage + Phase 2 face coverage + Phase transition SC-6.3 re-evaluation + sc63_phase_violation hook) |
| **S29.29** | (E31-G — B5-5) Appendix size threshold self-check + nightly cron + tiered thresholds 50/60/75% + mandatory separation at 75% | S17.33 | unit ≥18 (line count determinism + ratio computation + 3 threshold path emission + body/appendix boundary detection + cross-platform line counting parity) |
| **S29.30** | (E31-I — C5-6) Appendix RLM rolling 3-tier policy + round counter monotonicity + active/compressed/archive layer transitions | S17.34 | unit ≥22 (round count monotonic + active layer (≤ 2 rounds verbatim) + compressed layer (3+ rounds *집계 줄*만) + archive layer (≥ 5 rounds 별도 문서) + cross-ref preservation in archive transition + RLM violation hook) |
| **S17.18** | `${BUILD_HOME}/.claude/hooks/scripts/validate_python_hardcode.py` (E29 — static AST scan validator) | S13 + S17.10 + S17.11 + S17.13 + S17.14 | unit ≥35 (stdlib import whitelist enforcement / non-stdlib import rejection / Anthropic·OpenAI API call detection in deterministic seam / immortal container literal verification / advisory seam separation static check) |
| **S17.19** | `${BUILD_HOME}/.claude/hooks/scripts/translator_liveness_probe.py` (E30-A — D-01·D-05 §6.2 P7.14 Soft-emit) | S13 + S17.6 + S17.11 | unit ≥18 (audit tail 90s polling + helper_call_id matching + timeout event emit + sub-routine D escape signaling) |
| **S17.20** | `${BUILD_HOME}/.claude/hooks/scripts/retranslation_queue_lock_violation.py` (E30-B — D-02 §6.2 P7.7) | S13 + S15 | unit ≥22 (queue field write detection + queue-lock-acquired audit verification + 5s window match + race injection scenario) |
| **S17.21** | `${BUILD_HOME}/.claude/hooks/scripts/glossary_term_intra_step_inconsistency.py` (E30-C — D-10·TP-16 §6.2 P7.8) | S13 + S15 + S17.6 | unit ≥25 (parallel join detection + glossary key extraction + Korean translation set comparison + divergence detection + T3 fallback signaling) |
| **S17.22** | `${BUILD_HOME}/.claude/hooks/scripts/llm_advisory_reset_command_handler.py` (E30-D — D-04 §6.2 P7.13 Soft-block) | S13 + S17.12 | unit ≥20 (recent breach event verification + user assertion verification + counter reset + audit `llm-advisory-review-resolved` emit + Step entry unblock) |
| **S17.23** | `${BUILD_HOME}/.claude/hooks/scripts/exception_path_korean_scan.py` (E30-E — D-06 §6.2 P7.12) | S13 + S17.5 | unit ≥22 (raise/except block AST scan + audit_emit() kwargs scan + f-string flow analysis + whitelist channel exception (state.yaml user_input_ko fetch · fallback-messages.yaml ref · *.ko.md write target)) |
| **S17.24** | `${BUILD_HOME}/.claude/hooks/scripts/parallel_mode_token_count_method.py` (E30-F — D-07 §6.2 P7.11) | S13 + S17.10 + S17.11 + S17.18 | unit ≥18 (token_count definition AST scan + external API import rejection (anthropic·tiktoken·sentencepiece·requests) + cross-platform fixture verification) |
| **S17.25** | `${BUILD_HOME}/.claude/hooks/scripts/wal_idempotent_replay.py` (E30-G — D-09 §6.2 P7.9) | S13 + S15 | unit ≥22 (session_start recovery sequence + state_hash compute + match → idempotent commit append + mismatch → manual recovery raise + audit `wal-replay-hash-mismatch` emit) |
| **S17.26** | `${BUILD_HOME}/.claude/hooks/scripts/parent_adr_format_drift.py` (E30-H — D-08 §6.2 P7.10) | S13 + S0-prereq-D | unit ≥22 (child ADR file read + ADR-01~08 sequence verification + §18.2 7-field structure verification + sha256 manifest comparison + format drift mutation detection) |
| **S17.27** | `${BUILD_HOME}/.claude/hooks/scripts/anchor_priority_violation.py` (E31-A — C5-7 §6.2 P7.21) | S13 + S17.18 | unit ≥22 (ANCHOR_PRIORITY_ORDER literal AST scan + multi-anchor violation detection + anchor 6+8 conflict path + anchor ① direct invocation audit verification + immutability runtime check) |
| **S17.28** | `${BUILD_HOME}/.claude/hooks/scripts/vn_governance_violation.py` (E31-B — C5-3 §6.2 P7.20) | S13 | unit ≥25 (V-N reference modification detection + audit `vn-change-user-assertion` precondition (1h window) + atomic transaction integrity + verbatim 100% self-validation + auto-rollback path verification + state.yaml.vn_governance_state schema check) |
| **S17.29** | `${BUILD_HOME}/.claude/hooks/scripts/phase0_outage_threshold_breach.py` (E31-C — A5-1 §6.2 P7.22) | S13 + S5 | unit ≥20 (Anthropic API failure detection + outage timer + cumulative tracking + single 5min threshold + cumulative 15min/day threshold + Phase 3 trigger emit + daily counter reset + state.yaml.phase0_outage_state schema) |
| **S17.30** | `${BUILD_HOME}/.claude/hooks/scripts/cross_ref_matrix_completeness.py` (E31-D — A5-5 §6.2 P7.23) | S13 + S17.18 | unit ≥18 (3-matrix scan (workflow-coding §22.4 + prd Appendix A.1·B.1) + new section header detection + orphan reference detection + diff scan determinism + nightly cron integration) |
| **S17.31** | `${BUILD_HOME}/.claude/hooks/scripts/anchor8_invocation_protocol_violation.py` (E31-E·E31-H — A5-6·C5-1 §6.2 P7.25) | S13 + S17.27 | unit ≥22 (5 audit event sequence verification + skip detection per step + ANCHOR8_INVOCATION_CRITERIA frozenset literal scan + criteria_matched subset validation + state.yaml.anchor8_invocation_log append-only enforcement) |
| **S17.32** | `${BUILD_HOME}/.claude/hooks/scripts/sc63_phase_violation.py` (E31-F — B5-1 §6.2 P7.27) | S13 | unit ≥18 (PHASE_DEPENDENT_SC_THRESHOLDS literal AST scan + Phase-dependent face coverage + Phase transition SC-6.3 re-evaluation + face count mismatch detection) |
| **S17.33** | `${BUILD_HOME}/.claude/hooks/scripts/appendix_size_threshold_breach.py` (E31-G — B5-5 §6.2 P7.24) | S13 | unit ≥18 (line count determinism + body/appendix boundary detection (PRD §0~§11 vs Appendix A·B·C·D / workflow-coding §0~§27 vs §15·§18·§22·§25 reflection logs) + 3 tiered threshold paths (50/60/75%) + nightly cron emit) |
| **S17.34** | `${BUILD_HOME}/.claude/hooks/scripts/appendix_rlm_rolling_violation.py` (E31-I — C5-6 §6.2 P7.26) | S13 | unit ≥22 (round counter monotonicity + active layer verification (latest 2 rounds verbatim) + compressed layer detection (3+ rounds *집계 줄*만 형태) + archive layer cross-ref preservation + ≥ 5 round threshold + state.yaml.appendix_rlm_state schema) |
| **S30** | Quality-Extended toggle 구현 (E12 — assertions.jsonl 핸들러) | S29 | unit ≥15 |
| **S31** | **Integration test suite full pass** (incl. 수십 에이전트 동시 작동 — 사용자 4축 b + E13/E14 통합 시나리오) | all above | `pytest` exit 0 |
| **S31.5** | **`per_step_translation_pair_check` end-to-end coverage gate** (S5–S31 누적 산출물 모두 `*.ko.md` 쌍 + `frozen_sha256` 무결성 PASS — E14) | S31 | full enumeration + L1.1 PASS |
| **S32** | `${BUILD_HOME}/outputs/step-11-build-report.md` + ko.md | S31 | translator + L1.1 |
| **S32.5** | **`state.yaml.translation_pairs` final index emit + audit cross-check** (S4–S32 모든 산출물 entry 박제 + cross-reference vs disk reality — E14) | S32 | `audit.jsonl` `translation-pair-index-finalized` event |
| **S33** | `validate_workflow.py W1~W8` PASS + **`validate_english_only.py` (E13) PASS + `validate_translation_pair_coverage.py` (E14) PASS + `validate_change_intent.py` (E15) PASS + `validate_cross_section_ripple.py` (E16) PASS + `validate_ppc_ordering.py` (E17) PASS + `validate_orchestrator_decomposition.py` (E18) PASS + `validate_dispatcher_priority.py` (E19) PASS + `validate_translation_pairing_sot.py` (E20) PASS + `validate_llm_advisory_threshold.py` (E21) PASS + `validate_agent_team_decisions.py` (E22) PASS + `validate_ko_pair_helper_singleton.py` (E23) PASS + `validate_python_hardcode.py` (E29 — stdlib whitelist + AST scan deterministic seam + immortal container literal + advisory seam separation) PASS + `validate_translator_liveness.py` (E30-A) PASS + `validate_retranslation_queue_lock.py` (E30-B) PASS + `validate_intra_step_glossary_consistency.py` (E30-C) PASS + `validate_llm_advisory_reset.py` (E30-D) PASS + `validate_exception_path_korean.py` (E30-E) PASS + `validate_token_count_method.py` (E30-F) PASS + `validate_wal_idempotent_replay.py` (E30-G) PASS + `validate_parent_adr_transcription.py` (E30-H) PASS + `validate_anchor_priority.py` (E31-A) PASS + `validate_vn_governance.py` (E31-B) PASS + `validate_phase0_outage.py` (E31-C) PASS + `validate_cross_ref_matrix.py` (E31-D) PASS + `validate_anchor8_invocation.py` (E31-E·H) PASS + `validate_sc63_phase_dependent.py` (E31-F) PASS + `validate_appendix_size_threshold.py` (E31-G) PASS + `validate_appendix_rlm_rolling.py` (E31-I) PASS** | all above + S17.18 + S17.19~S17.26 + S17.27~S17.34 + S29.14 + S29.15~S29.22 + S29.23~S29.30 | parent-borrowed + 10 + 8 E30-A~H + **8 new E31-A~I validators** |

### §21.2 Step 12+ — outside this file's scope

Step 12 onward는 workflow.md territory. 본 파일 scope 종료 = S33.

> **★ 제1 목적 연결**: 33 sub-step build sequence가 V-9 즉답성을 빌드 1회로 확보 + 모든 절대 기준의 *코드 layer 박제*.
>
> **Local-Execution Invariant**: 모든 sub-step `${BUILD_HOME}` 내부. S4·S5·S6 parent copy만 부모 realpath read.
>
> **SOT/RLM Preservation**: SOT bootstrap (S18~S22)는 빈 파일 + atomic write 패턴. RLM L1·L2 모두 S22·S23에서 init.

---

## §22. Self-Audit (3-tier)

### §22.1 Tier 1 — Coverage (omissions only)

| Requested topic | Section | Status |
|---|---|---|
| Architecture overview | §1 | ✓ |
| Teammate composition | §2 | ✓ |
| Orchestrator | §3 | ✓ |
| Sub-agents | §4 | ✓ |
| Skills | §5 (E2 변경 반영) | ✓ |
| Hooks | §6 (E10·PPC hook 추가) | ✓ |
| Commands | §7 | ✓ |
| Task verification | §8 | ✓ |
| Translation & L1.1 | §9 | ✓ |
| Swarms | §10 | ✓ |
| Fork (E4 강화) | §11 | ✓ |
| Fallback (E6 강화) | §12 | ✓ |
| SOT (E10 통합) | §13 | ✓ |
| **Concurrency Model (E10)** | §13.5 | ✓ |
| **RLM Dual-Layer (E9)** | §14 | ✓ |
| TDD | §15 | ✓ |
| English-only operation (E13 — 사용자 추가 원칙 1) | §16.1 + §16.2 + §6.2 hook + §25 PPC-6 + ADR-21 | ✓ |
| Per-step Korean translation pairing (E14 — 사용자 추가 원칙 2) | §9.1 + §9.4 + §9.5 + §13.2 schema + §6.2 hook + §10.1 swarm + §11.4 invariant I-4 + §25 PPC-7 + ADR-22·23 | ✓ |
| **CCP-1 Change-Intent Gate (E15 — 사용자 메타 원칙 g)** | §6.2 hook + §13.2.1 record schema + §13.5.3 WAL augmentation + §25.2 PPC-1 augmented + §25.7 호출 시점 + §3.2 R6 강화 + ADR-24 | ✓ |
| **CCP-2 Cross-Section Dependency Matrix (E16 — 사용자 메타 원칙 h)** | §22.4 신설 + §3.2 R17 + §6.2 hook + §13.5.3 WAL ripple-lookup integration + ADR-25 | ✓ |
| **CCP-3 PPC Gate Ordering (E17 — 사용자 메타 원칙 i)** | §25.10 신설 + §13.2 ppc_last_check root_attribution·co_failures + §3.3 sub-routine C ordering executor + ADR-26 | ✓ |
| **CCP-3 Orchestrator Decomposition (E18 — 사용자 메타 원칙 i)** | §3.3 의사코드 4 sub-routine + §3.3.1 seam contract + §15.5 per-sub-routine coverage + S29.9 + S17.14 + ADR-27 | ✓ |
| **CCP-3 Dispatcher Branch Priority (E19 — 사용자 메타 원칙 i)** | §6.5 신설 + §17.10 + S29.7 + ADR-28 | ✓ |
| **CCP-3 Translation Pairing Policy SoT (E20 — 사용자 메타 원칙 i)** | §9.6 신설 (TP-1~10) + §10.1·§11.4 I-4 reference만 + §17.13 + S29.8 + ADR-29 | ✓ |
| **CCP-2 LLM Advisory Tracking (E21 — 사용자 메타 원칙 j)** | §22.5 신설 + §13.2 ppc_last_check llm_advisory counters + §6.2 nightly hook + §25.9 강화 + S17.12 + S29.6 + ADR-30 | ✓ |
| **CCP-3 Agent-Team Decision Tree (E22 — 사용자 메타 원칙 k)** | §2.4-bis 신설 + §17.15 + ADR-31 | ✓ |
| **CCP-3 Ko-Pair Helper (E23 — 사용자 메타 원칙 i)** | §9.7 신설 + §10.1·§11.4 I-4 reference만 + §6.2 ko_pair_helper_invocation_check + §17.11 + S29.8 + ADR-32 | ✓ |
| **Python Hardcode Mandate (E29 — 사용자 새 절대 기준 m)** | §0.4-quad 신설 + §3.2 R21 신설 + §3.3 sub-routine A·B·C·D 헤더 invariant + §6.5.6 신설 + §9.6 TP-15 + §13.5.7 신설 + §15.3 row 42·43·44·45 + §17.3·§19.2 row + §22.4 source row 25·26 + §25.10 ordering executor hardcode + S17.18 + S29.14 + S33 validate_python_hardcode + ADR-38 | ✓ |
| **Advisory Seam Separation (E29 — 사용자 새 절대 기준 m)** | §0.4-quad LLM 유지 표 + §3.3 sub-routine C invariant + §22.5 강화 + §25.9 강화 + §15.3 row 45 + ADR-39 | ✓ |
| **Cross-Round Adversarial Continuum (E31 — 사용자 메타 원칙 o / 8차 박제)** | §0.4-hex 신설 + §1.3 본문 박제 (anchor priority matrix immortal) + §3.2 R24~R30 7건 + §3.3 sub-routine E (cross-round adversarial continuum executor) + §6.2 hooks (P7.20~P7.27 8 신규) + §13.2 schema (anchor_conflict_resolution_log + anchor8_invocation_log + vn_governance_state + phase0_outage_state + appendix_rlm_state + sc63_phase_thresholds_check + appendix_size_ratio_pct + appendix_rlm_layer_compliance) + §15.3 row 57~65 (9 신규 test) + §22.5.8 신설 (cross-round adversarial continuum tracking) + §25.10.7 신설 (anchor priority + cross-round co-fire matrix) + S0-prereq-E + S17.27~S17.34 (8 신규 hooks) + S29.23~S29.30 (8 신규 integration tests) + S33 8 신규 validators + ADR-47~55 9건 + frontmatter user-meta-principles `o` + decision-locks E31 + forbidden 9건 추가 + absolute-anchors-applied 9·10 추가 | ✓ |
| **Translator Liveness + T2 Escape (E30-A — D-01·D-05)** | §0.4-pent + §3.2 R8·R18 augmented + §3.3 sub-routine D `translator_liveness_check`·`partial_failure_recovery` + §6.2 hook P7.14 + §9.7.5-bis + §12.1 T2-bis + §13.5.1 step-entry cleanup + §15.3 row 46·50 + S17.19 + S29.15 + ADR-40 | ✓ |
| **retranslation_queue.lock (E30-B — D-02)** | §0.4-pent + §3.2 R19 augmented + §13.5.8 신설 + §6.2 hook P7.7 + §15.3 row 47 + S17.20 + S29.16 + ADR-41 | ✓ |
| **Intra-Step Glossary Consistency (E30-C — D-10·TP-16)** | §0.4-pent + §9.6.1 TP-16 + §9.7.5-ter 신설 + §3.2 R22 + §3.3 sub-routine D post-parallel hook + §6.2 hook P7.8 + §12.1 T3-bis + §25.2 PPC-1 augmented + §15.3 row 56 + S17.21 + S29.17 + ADR-42 | ✓ |
| **LLM Advisory Reset (E30-D — D-04)** | §0.4-pent + §13.2 schema (`llm_advisory_review_reset_ts`) + §7 `/reset-llm-advisory-threshold` slash command + §6.2 hook P7.13 + §22.5.7 + §23.4 신설 + §12.3 `T4-llm-advisory-threshold-breach` + §15.3 row 48·49 + S17.22 + S29.18 + ADR-43 | ✓ |
| **Exception Path Korean Scope (E30-E — D-06)** | §0.4-pent + §3.2 R15 augmented + §6.2 hook P7.12 + §25.6-bis PPC-6 강화 + §15.3 row 51 + S17.23 + S29.19 + ADR-44 | ✓ |
| **token_count Byte-Based (E30-F — D-07)** | §0.4-pent + §3.2 R18 augmented + §3.3 sub-routine D `token_count` 명시 + §6.5.6 PHM whitelist 갱신 + §6.2 hook P7.11 + §15.3 row 52 + S17.24 + S29.20 + ADR-45 | ✓ |
| **WAL state_hash Idempotent Replay (E30-G — D-09)** | §0.4-pent + §13.2.1 audit schema (state_hash_before/after) + §13.5.3 augmented + §23.3 augmented + §6.2 hook P7.9 + §15.3 row 55 + S17.25 + S29.21 + ADR-41 (joint with E30-B) | ✓ |
| **Parent ADR Transcription (E30-H — D-08)** | §0.4-pent + §3.2 R23 + §18.3.1 신설 + §21.1 S0-prereq-D + §6.2 hook P7.10 + §15.3 row 53·54 + S17.26 + S29.22 + ADR-46 | ✓ |
| **Anchor Priority Matrix Immortal (E31-A — C5-7)** | §0.4-hex + §1.3 본문 박제 + §3.2 R25 + §6.2 hook P7.21 + §13.2 schema (anchor_conflict_resolution_log) + §15.3 row 58 + S0-prereq-E + S17.27 + S29.23 + ADR-47 | ✓ |
| **V-N Decomposition Governance (E31-B — C5-3)** | §0.4-hex + §3.2 R24 + §3.3 sub-routine E (vn_atomic_remap) + §6.2 hook P7.20 + §13.2 schema (vn_governance_state) + §15.3 row 57 + S17.28 + S29.24 + ADR-48 | ✓ |
| **Phase 0 Outage SLA (E31-C — A5-1)** | §0.4-hex + §3.2 R26 + §6.2 hook P7.22 + §12.1 T1-bis + §13.2 schema (phase0_outage_state) + §15.3 row 59 + S17.29 + S29.25 + ADR-50 | ✓ |
| **Cross-Ref Matrix Completeness Validator (E31-D — A5-5·W-4.3·W-4.4)** | §0.4-hex + §6.2 hook P7.23 + §22.4 강화 (E31 source rows) + §15.3 row 60 + S17.30 + S29.26 + ADR-53 | ✓ |
| **anchor 8 Invocation 5-Step Protocol (E31-E·H — A5-6·C5-1)** | §0.4-hex + §1.3.3 + §3.2 R27·R29 + §6.2 hook P7.25 + §13.2 schema (anchor8_invocation_log + ANCHOR8_INVOCATION_CRITERIA frozenset) + §15.3 row 61·64 + S17.31 + S29.27 + ADR-49 | ✓ |
| **Phase-Dependent SC-6.3 Thresholds (E31-F — B5-1)** | §0.4-hex + PHASE_DEPENDENT_SC_THRESHOLDS MappingProxyType + §6.2 hook P7.27 + §15.3 row 62 + S17.32 + S29.28 + ADR-51 | ✓ |
| **Appendix Size Threshold Self-Check (E31-G — B5-5)** | §0.4-hex + §3.2 R28 + §6.2 hook P7.24 + §13.2 schema (appendix_size_ratio_pct) + §15.3 row 63 + S17.33 + S29.29 + ADR-54 | ✓ |
| **Appendix RLM Rolling 3-Tier Policy (E31-I — C5-6)** | §0.4-hex + §3.2 R30 + §14 augmented + §6.2 hook P7.26 + §13.2 schema (appendix_rlm_state) + §15.3 row 65 + S17.34 + S29.30 + ADR-52 | ✓ |
| **Cross-Round Adversarial Continuum Sub-Routine E (E31 — 통합)** | §3.3 sub-routine E + §13.2 schema (cross_round_continuum tracking via 8 schema fields) + §22.5.8 신설 + §25.10.7 신설 + ADR-55 | ✓ |
| code-convention plan | §17 | ✓ |
| ADR plan | §18 | ✓ |
| code-quality-guide plan + Quality-Extended (E12) | §19 | ✓ |
| Decision Lock-in (E1–E12) | §20 | ✓ |
| Build sequence (S0-prereq + S0~S33) | §21 | ✓ |
| 3-tier self-audit | §22 | ✓ |
| **Philosophy Preservation Self-Check (E11)** | §25 | ✓ |
| Approval Gate | §27 | ✓ |
| ★ 제1 목적 연결 (per section) | every section last block | ✓ |
| Local-Execution Invariant (per section) | every section last block | ✓ |
| SOT/RLM Preservation (per section) | every section last block | ✓ |

**Omissions**: 0건.

### §22.2 Tier 2 — First-break points

| # | Risk | Mitigation present? |
|---|---|---|
| 1 | `q1_dispatcher.py` PostToolUse 8+ branch fan-out latency | §6.4 + §19 latency budget 500ms p95 |
| 2 | Swarm absorption order at Step 9 (deterministic sort missing) | §10.1 explicit |
| 3 | Atomic rename across FS boundary | §13.3 `.tmp` always sibling |
| 4 | Fork F2 dry-run on existing `~/QAConsulting/` | §11.3 manifest + state.yaml current_step check |
| 5 | `agent-factory` skill malformed agent generation | §15.3 row 9 (determinism) + row 2 (schema) |
| 6 | Korean fallback table missing case | §12.3 + §15.3 row 5 |
| 7 | L1.1 banner string drift | §9.3 verbatim check |
| 8 | RLM cross-contamination (parent vs child) | §14.2 build-time guarantee + §15.3 row 16·17 |
| 9 | pytest plugin auto-update network call | §6.4 output_secret_filter PostToolUse |
| 10 | E6 Korean confirmation blocks non-interactive runs | §12.1 60s timeout → T4 (E6 강화 박제) |
| 11 | **CAS conflict 발생 시 retry 전략** | §13.5.4 — orchestrator 단독 쓰기이므로 conflict는 발생 불가. 발생 시 즉시 audit + T4 |
| 12 | **E10 active_agents stale entries 누적** | §13.5.1 session_start cleanup + §15.3 row 15 |
| 13 | **WAL intent without commit (crash 시)** | §13.5.3 session_start detect + §15.3 row 14 |
| 14 | **Lane isolation hook 자체 버그 시 isolation 무효** | §15.3 row 12 (100% coverage) + PPC-2 |
| 15 | **RLM L1 또는 L2 한 layer만 활성화 시 dual 패턴 붕괴** | §14.4.4 invariant + §15.3 row 16·17 + PPC-5 |
| 16 | **Quality-Extended 모드 자동 진입 시 anchor ④ 위반** | §19.6.3 자동 진입 0건 + §15.3 row 20 |
| 17 | **PPC-1~5 자체가 LLM 추정 의존** | §25에서 *결정적 게이트 부분*과 *LLM 평가 부분* 분리 의무 |
| 18 | **agent-factory가 잘못된 agent 양산 시 일괄 실패** | §15.3 row 9 determinism + sub-agent schema test가 모두 PASS 또는 모두 거부 |
| 19 | **수십 에이전트 동시 작동 시 lane registry size growth** | §15.3 row 21 nightly + cleanup hook + state.yaml lane_registry GC |
| 20 | **fork-manager invariant I-2 (post-delete recheck) 실패 시 처리** | §11.3 ForkCorruptionError + audit + T4 |
| 21 | **E13 사고 narration 한국어 누출 → SOT/audit polluted** | §16.1 row 신설 + R15 + §6.2 `english_only_violation` hook + §15.3 row 22·28 + PPC-6 |
| 22 | **E14 per-step translator N배 호출 → latency 폭증** | §19.4 Quality-Extended Mode (E12)로 흡수 — 사용자 4축 (d) 정합 (속도 무시·품질 절대); 사용자 명시 단언으로 무한 대기 가능 |
| 23 | **E14 frozen_sha256 false positive on intentional artifact rewrite** | 의도된 동작 (영어 원본은 immortal). 재작성 필요 시 ADR + 새 artifact path로 분리 — 기존 산출물의 V-5/6/7 신성성 보호 우선 |
| 24 | **E14 translator의 YAML/JSON 구조 보존 실패** | §9.1 prompt augmentation (English keys verbatim, only string-values translated) + §15.3 row 27 schema diff 0 nodes test |
| 25 | **E13 화이트리스트 5개 외 신규 한국어 채널 침입** | §15.3 row 28 static analysis on PR + ADR 의무 + §16.2 exhaustiveness lock |
| 26 | **E14 swarm/fork outputs ko 쌍 누락 시 산출 release** | §10.1 swarm_absorb 직후 translator 강제 + §11.4 invariant I-4 + §15.3 row 25·26 |
| 27 | **E15 change-intent record가 docstring일 뿐 실제 변경과 unrelated** | §13.5.3 WAL change_id가 *변경 파일 SHA-256* 기반이므로 record-vs-actual mismatch 검출 가능 + §15.3 row 29 + PPC-1 augmented gate |
| 28 | **E16 §22.4 ripple-map 자체가 stale (실제 코드 변경 후 미갱신)** | §18.5 ADR update protocol에 §22.4 동기 갱신 의무 추가 + §15.3 row 30 + nightly cron으로 grep-based stale detection |
| 29 | **E21 LLM advisory threshold N=5가 너무 느슨 OR 너무 엄격** | 사용자 단언 시 변경 가능 (E21 lock re-open trigger). 초기값 5는 nightly cadence × small batch 기준 — Quality-Extended Mode 무관 |
| 30 | **E17 partial-order가 도메인 변화에 stale (예: 신규 PPC-8 추가 시 위치)** | §25.10에 신규 PPC 삽입 protocol 박제 + ADR 의무 + §15.3 row 31 idempotent test |
| 31 | **E18 sub-routine 분해 후 inter-sub-routine 통신이 새로운 god-state로 회귀** | sub-routine 간 통신은 lane_registry + state.yaml + audit.jsonl만 (mutable shared state 0건) + §15.3 row 32 AST 분석 + S17.14 |
| 32 | **E19 short-circuit이 critical gate(P3 english_only)를 빈번히 skip** | §6.5.4 redundancy mechanism (nightly full-scan + R16 inline check) + audit `short_circuit_skipped[]` weekly review |
| 33 | **E20 §9.6 SoT가 너무 abstract → 실제 구현 drift** | TP-1~10이 모두 *enforceable invariant* (테스트 row 23~28·34 매핑). abstract clause 0건 + §15.3 row 34 sync verification |
| 34 | **E29 Python 코드 자체의 버그·엣지케이스 (encoding·path 정규화·UUID 충돌·CAS retry·partition 분할)** | §15.3 row 42·43·44 (9 test rows = stdlib 엣지케이스 fixture 커버) + cross-platform CI matrix (macOS+Linux) + Path.resolve() 의무 + UTF-8 explicit encoding + 10000-iter UUID 충돌 0건 + partition determinism (artifact_count ∈ {1,3,4,8,12} × n_lanes ∈ {1,4,8}) test |
| 35 | **E29 spec drift — 본 spec과 Python 구현 분기 (TP-N 임계 변경 시 코드 미갱신, PPC partial-order 변경, dispatcher priority 변경)** | §22.4 cross-section ripple-map row 25·26 (E29 source) + §15.3 row 42 (validate_python_hardcode AST scan) + §9.6.3 policy change protocol + §6.5.5 신규 branch protocol + §25.10.4 신규 PPC protocol + ADR-38 supersession 의무 |
| 36 | **E29 외부 라이브러리 silent import (예: `import requests` 추가 후 외부 송출)** | S33 `validate_python_hardcode.py` AST stdlib whitelist 검증 + anchor ② `output_secret_filter` PostToolUse 강제 + 신규 import 시 ADR-38 supersede 의무 (PR 거부) |
| 37 | **E29 LLM advisory가 silent block 권한 행사 (advisory FAIL → 실제 sys.exit(2))** | §15.3 row 45 (artificial all-fail advisory test → overall PASS 100%) + S33 AST scan: deterministic 함수에서 LLM call AST node 0건 + §25.9 LLM 평가 표 enforcement |
| 38 | **E29 immortal data structure가 mutable로 회귀 (예: GATE_PRIORITY_ORDER가 list로 변경)** | S33 AST literal 검증 (tuple·frozenset·MappingProxyType만 허용) + §15.3 row 42 + 정적 module-scope 검증 |
| 39 | **(E30-A 신규)** translator agent 사망(OOM·timeout)이 step 영구 정지 유발 (D-01·D-05) | §3.2 R8·R18 augmented liveness probe 90s + sub-routine D `partial_failure_recovery` max 2 retry + step-entry zombie cleanup + §15.3 row 46·50 |
| 40 | **(E30-B 신규)** retranslation_queue 다중 writer race로 silent corruption (D-02) | §13.5.8 fcntl.flock + `retranslation_queue_lock_violation` hook + race injection §15.3 row 47 (100-iter chaos) |
| 41 | **(E30-C 신규)** parallel lane 간 동의어 분산으로 intra-step terminology divergence (D-10·D-03 spirit) | §9.6.1 TP-16 + `intra_step_glossary_consistency_check` + T3 single-translator retry + §15.3 row 56 |
| 42 | **(E30-D 신규)** LLM advisory threshold breach 후 session 영구 정지 (D-04) | §13.2 `llm_advisory_review_reset_ts` field + `/reset-llm-advisory-threshold` slash command + §23.4 halt-resume protocol + §15.3 row 48·49 |
| 43 | **(E30-E 신규)** exception handler·audit_emit·narration construction 한국어 누설 (D-06) | §3.2 R15 augmented scope + `exception_path_korean_scan` hook + AST scan + runtime tracing + §15.3 row 51 |
| 44 | **(E30-F 신규)** token_count cross-platform 비결정성 (D-07) | `token_count(p) = len(Path.read_bytes())` byte-based 단일 expression hardcode + `parallel_mode_token_count_method` hook + §15.3 row 52 cross-platform fixture |
| 45 | **(E30-G 신규)** WAL partial-write 후 idempotent replay 부재 — silent state corruption (D-09) | §13.5.3 WAL state_hash_before/after + §23.3 augmented hash compare + `wal_idempotent_replay` hook + §15.3 row 55 |
| 46 | **(E30-H 신규)** parent ADR-01~08 child format drift (D-08) | §18.3.1 protocol + `transcribe_parent_adrs()` + `parent_adr_sha256_manifest.yaml` + `parent_adr_format_drift` hook + §15.3 row 53·54 |
| 47 | **(E31-A 신규)** anchor 우선순위 매트릭스 SoT 부재로 anchor 6 vs anchor 8 충돌 시 자의 결정 (C5-7) | §1.3 immortal MappingProxyType + `resolve_anchor_conflict()` + anchor 6+8 conflict path → anchor ① 직접 호출 의무 + audit `anchor-conflict-resolution-required` + §15.3 row 58 |
| 48 | **(E31-B 신규)** V-N 변경 시 사용자 수동 재매핑 부담으로 anchor ④ 위반 (C5-3) | §3.2 R24 + §3.3 sub-routine E `vn_atomic_remap()` + verbatim 100% self-validation + auto-rollback + §15.3 row 57 |
| 49 | **(E31-C 신규)** Phase 0 Anthropic API outage 누적 추적·자동 폴백 부재 (A5-1) | §3.2 R26 + state.yaml.phase0_outage_state schema + 5분 단발/15분 누적 임계 + Phase 3 평행 진입 자동 트리거 + §15.3 row 59 |
| 50 | **(E31-D 신규)** Appendix A.1·B.1 매트릭스 갱신 보류 silent regression (A5-5·W-4.3·W-4.4) | `validate_cross_ref_matrix.py` + nightly cron + 3-matrix consistency scan + §15.3 row 60 |
| 51 | **(E31-E 신규)** anchor 8 재발동 거버넌스 부재 — 자의 호출 (A5-6) | §1.3.3 5-step protocol + 5단계 audit trail + `anchor8_invocation_protocol_violation` hook + §15.3 row 61 |
| 52 | **(E31-F 신규)** SC-6.3 trilemma Phase 0/1 영구 FAIL 모순 (B5-1) | PHASE_DEPENDENT_SC_THRESHOLDS MappingProxyType + Phase 0/1: 면-① + 면-② / Phase 2+: 3 faces + §15.3 row 62 |
| 53 | **(E31-G 신규)** 부록 분량 임계 자기 점검 부재 — 무한 확장 (B5-5) | §3.2 R28 + 50/60/75% tiered thresholds + nightly cron + ≥ 75% mandatory separation + §15.3 row 63 |
| 54 | **(E31-H 신규)** anchor 8 ★ 확정 훼손 식별 기준 자의 (C5-1) | ANCHOR8_INVOCATION_CRITERIA frozenset (5 criteria immortal) + AST literal scan + §15.3 row 64 |
| 55 | **(E31-I 신규)** Appendix RLM rolling 정책 부재 — RLM 본질 부록에 미적용 (C5-6) | §3.2 R30 + 3-tier policy (활성 2 round / 압축 3+ round / archive ≥ 5 round) + 별도 문서 분리 + §15.3 row 65 |

### §22.3 Tier 3 — Workflow philosophy fidelity

| workflow.md principle | Coding spec stance | Evidence |
|---|---|---|
| Single-file SOT | §13.4 immortal + §13.5 강화 | PPC-2 |
| ★ 4-keyword sanctity | §12.3 fixed string + tests use only asserted values | PPC-1 |
| G-4/5/6/7 ceilings | §1.2 honored | PPC-4 |
| Local execution / zero egress | §0.3 anchor inheritance | PPC-3 |
| User code-illiteracy | §3 orchestrator-only; §7 NL alias | PPC-3 |
| Adversarial defense priority | §10.2 per-attacker fork isolation | anchor ⑧ |
| Frozen genome inheritance | §21.1 S4·S5·S6 copy + F2 dry-run | ADR-02·ADR-15 |
| 3-tier self-audit | §22 itself | recursive |
| **RLM 패턴 절대 유지 (사용자 4축 c)** | §14 dual-layer + PPC-5 | E9 |
| **수십 에이전트 데이터 불일치 0건 (사용자 4축 b)** | §13.5 5 메커니즘 | E10 |
| **철학·목적·핵심 보존 (사용자 4축 a)** | §25 PPC-1~5 모든 변경 게이트 | E11 |
| **품질·질적 수준 절대 (사용자 4축 d)** | §12 Fallback + §19.6 Quality-Extended | E12 |
| **모든 과정 영어 (사용자 추가 원칙 1)** | §16.1 + §16.2 + §6.2 `english_only_violation` + §25 PPC-6 + R15 | E13 |
| **단계마다 한국어 번역 (사용자 추가 원칙 2)** | §9.1 step 0/4 + §9.4 + §9.5 + §13.2 translation_pairs + §6.2 `translation_pair_missing` + §10.1 swarm + §11.4 I-4 + §25 PPC-7 + R8 강화 + R16 | E14·E14b |
| **CCP-1 의도 박제 (사용자 메타 원칙 g)** | §13.2.1 audit `change-intent` schema + §13.5.3 WAL augment + §25.2 PPC-1 augmented + §6.2 `change_intent_missing` hook | E15 |
| **CCP-2 영향 분석 매트릭스 (사용자 메타 원칙 h)** | §22.4 ripple-map + §3.2 R17 + §6.2 `cross_section_ripple_lookup` hook | E16 |
| **CCP-3 PPC ordering 결정성 (사용자 메타 원칙 i)** | §25.10 partial-order + §3.3 sub-routine C executor + §13.2 root_attribution·co_failures | E17 |
| **CCP-3 응집도 (사용자 메타 원칙 i)** | §3.3 4 sub-routine + §3.3.1 seam contract + S17.14 god-object guard | E18 |
| **CCP-3 dispatcher ordering (사용자 메타 원칙 i)** | §6.5 P0~P9 + short-circuit semantics + §6.5.5 신규 branch protocol | E19 |
| **CCP-3 결합도 (사용자 메타 원칙 i)** | §9.6 TP-1~10 SoT + §9.7 ko-pair helper singleton | E20·E23 |
| **CCP-2 LLM 누설면 추적 (사용자 메타 원칙 j)** | §22.5 + audit `llm_advisory_fail_no_block` 카운터 + nightly review | E21 |
| **CCP-3 agent-team 품질 기반 선택 (사용자 메타 원칙 k)** | §2.4-bis Q1~Q5 + §2.4-bis.2 절대 금지 사유 + S17.15 validator | E22 |
| **Cross-Round Adversarial Continuum + Anchor-Priority Hardening (사용자 메타 원칙 o)** | §0.4-hex + §1.3 anchor priority matrix immortal MappingProxyType + §3.2 R24~R30 + §3.3 sub-routine E + §6.2 P7.20~P7.27 hooks + §13.2 6 schema fields + §15.3 row 57~65 + §22.5.8 cross-round drift tracking + §25.10.7 augmented co-fire matrix + ADR-47~55 + state.yaml.appendix_rlm_state monotonic round counter | E31 |

**No SOT-pattern violation, no anchor weakening, no quality threshold lowered, all 4 사용자 axes encoded, both 추가 원칙 fully enacted via E13·E14·E14b. CCP 3원칙 모두 *런타임 강제 게이트*로 발현 via E15~E23. E29~E31 박제로 cross-round adversarial defense 누적 — 5차 적대적 성찰 ★ 확정 훼손 2건 + 가능 훼손 7건 외과적 보강 완료. anchor 우선순위 매트릭스 immortal MappingProxyType + V-N 분해 거버넌스 atomic re-mapping + Phase 0 outage SLA + Appendix RLM rolling 3-tier policy로 RLM 본질을 부록에 내재.**

### §22.4 Cross-Section Dependency Matrix (E16 신설 — 사용자 메타 원칙 h 박제)

> **시니어 아키텍트 30년차 관점 (E16)**: 본 파일은 27 섹션 + 32 ADR. 한 섹션 변경 시 *동기 갱신 의무 섹션·ADR·test row*가 결정성 있게 enumerable해야 한다. 본 매트릭스가 *유일한 ripple-map* — 변경 PR 시 column lookup → sync targets → verified[] vs missing[] 검증 의무.

#### §22.4.1 Matrix structure

> **Column** (변경 source) → **Row** (sync-update targets). Row entry는 *반드시 동기 갱신*. 누락 = block PR.

| Source 섹션/ID | Sync-update targets (모두 동기 갱신 의무) |
|---|---|
| **§3.2 R-시리즈** | §3.3 의사코드 (sub-routine 호출) + §15.3 (테스트 row) + §22.1 coverage + §27 위험 + ADR 해당 |
| **§3.3 의사코드 (sub-routine)** | §3.3.1 seam contract + §15.3 row 31·32 + §15.5 per-sub-routine coverage + S29.9 + S17.14 + ADR-27 |
| **§6.2 hook matrix** | §6.5 priority (E19) + §6.4 TDD test count + §15.3 (해당 hook test row) + §17.3 (style row) + §22.1 + ADR 해당 |
| **§6.5 dispatcher priority** | §6.2 (priority ID column) + §15.3 row 33 + S17.10 + S29.7 + ADR-28 |
| **§9.6 Translation Pairing SoT (TP-1~10)** | §9.1 (7-step protocol) + §9.4 (per_step_check) + §9.5 (frozen invariant) + §3.2 R8·R16 + §3.3 sub-routine D + §13.2 schema + §10.1 (swarm absorb) + §11.4 I-4 (fork absorb) + §25.6-ter PPC-7 + §15.3 row 23·24·25·26·27·34 + ADR-22·29 |
| **§9.7 ko-pair helper** | §10.1 (caller) + §11.4 I-4 (caller) + §3.3 sub-routine D (caller) + §6.2 ko_pair_helper_invocation_check + §15.3 row 37 + S17.11 + S29.8 + ADR-32 |
| **§13.2 state.yaml schema** | §3.3 (read sites) + §6.2 (verify_orchestrator_caller) + §13.5.3 (WAL fields) + §15.3 row 3 + §21.1 S18 (bootstrap) + ADR 해당 |
| **§13.2.1 audit.jsonl record types** | §6.2 (event matchers) + §13.5.3 (WAL emit) + §22.5 (counter source) + §25.8 (ppc-check record) + ADR 해당 |
| **§13.5 Concurrency 5 메커니즘** | §3.3 (sub-routine A·B 호출) + §6.2 (lane_isolation hook) + §15.3 row 11·12·13·14·15·21 + §23 (sequence) + ADR-18 |
| **§14 RLM Dual-Layer** | §6.2 (session_start branches d·e) + §15.3 row 16·17 + §24 (operational reference) + §25.6 PPC-5 + ADR-17 |
| **§16.1·16.2 English-Only matrix** | §3.2 R15 + §6.2 english_only_violation + §6.4 TDD + §15.3 row 22·28 + §17.3 + §19.2 + §25.6-bis PPC-6 + ADR-21 |
| **§22.4 자기 자신 (이 매트릭스)** | §18.5 ADR update protocol + §15.3 row 30 + nightly stale detection (§22.2 #28) |
| **§22.5 LLM advisory tracking** | §13.2 ppc_last_check llm_advisory_* fields + §6.2 llm_advisory_counter_review + §25.9 LLM 평가 표 + S17.12 + S29.6 + ADR-30 |
| **§25.2 PPC-1 (augmented with change_intent)** | §13.2.1 change-intent schema + §13.5.3 WAL augment + §6.2 change_intent_missing + §15.3 row 29 + §25.7 trigger sites + §25.8 record + ADR-19·24 |
| **§25.10 PPC partial-order** | §3.3 sub-routine C (ordering executor) + §13.2 root_attribution·co_failures + §15.3 row 31 + §25.7 trigger sites + ADR-26 |
| **§2.4-bis decision tree** | §2.1 roster + §2.2 swarms + §15.3 row 36 + S17.15 + ADR-31 |
| **§20 lock-in (E1~E28)** | frontmatter `decision-locks:` + §18.4 ADR backlog + §22.3 fidelity rows + §26 매핑 + §27 risks |
| **§3.2 R18·R19·R20 (5차 박제)** | §3.3 sub-routine D (executor) + §6.2 hooks (translator_swarm_decision_violation·translation_subtask_orphaned·glossary_change_invalidate·semantic_score_below_threshold) + §9.6 TP-11·12·13 + §9.7.5 + §9.8 + §13.2 schema (translation_subtasks, glossary_version, glossary_version_at_translation, retranslation_queue, semantic_score) + §15.3 row 38·39·40 + S17.14-bis·14-ter·15-bis·16·16-bis + S29.10·11·12 + ADR-33·34·35 |
| **§9.6 TP-11~14 (5차 박제)** | §3.2 R18·R19·R20 (obligations) + §3.3 sub-routine D + §9.7.5 (parallel mode) + §9.8 (semantic) + §13.2 schema + §6.2 hooks + §15.3 row 38·39·40·41 + §16.1 (skill·command surface) + §25.2 PPC-1 augmented + §25.6-ter PPC-7 augmented + S35·S36 + ADR-33·34·35·36·37 |
| **§9.7.5 parallel mode (E24)** | §9.6 TP-11 + §3.3 sub-routine D (run_parallel_swarm) + §10.1 swarm_absorb (caller via TP-11) + §11.4 I-4 fork_absorb (caller via TP-11) + §6.2 translator_swarm_decision_violation + §15.3 row 38 + S17.14-bis + S29.10 + ADR-33 |
| **§9.8 semantic_preservation_verify (E26)** | §9.6 TP-13 + §3.3 sub-routine D (executor call) + §6.2 semantic_score_below_threshold + §13.2 schema (semantic_score) + §22.5 LLM advisory variance tracking + §25.2 PPC-1 augmented (measurable) + §15.3 row 40 + S17.16 + S17.16-bis + S29.12 + ADR-35 |
| **§16.1 skill·command surface (5차 박제)** | `.claude/skills/translator/SKILL.md` + `.claude/commands/{translate,retranslate-step,refresh-glossary}.md` + §6.2 translator_skill_bypass·translator_command_race + §15.3 row 41 + S35 + S36 + ADR-36·37 |
| **`translations/glossary.yaml` (E25 augmented)** | §13.2 glossary_version field + §6.2 glossary_change_invalidate + §3.2 R19 + §9.6 TP-12 + retranslation_queue drain protocol + S17.15-bis + S29.11 + ADR-34 |
| **§21.1 S-시퀀스** | §15.3 (해당 row) + §15.5 coverage + ADR 해당 |
| **§17·18·19 (3 docs plans)** | §21.1 S0-prereq-A·B·C + §18.4 ADR backlog + §15.3 row 1·2 |
| **§3.2 R21 + §3.3 sub-routine A·B·C·D Python invariants (E29 — 사용자 새 절대 기준 m)** | §0.4-quad + §6.5.6 + §9.6 TP-15 + §13.5.7 + §15.3 row 42·43·44·45 + §17.3 row (E29) + §19.2 row (E29) + §22.5 강화 + §25.9 강화 + §25.10 ordering executor hardcode + S17.18 + S29.14 + S33 (validate_python_hardcode.py) + ADR-38·39 + §27 R-ω |
| **`validate_python_hardcode.py` (E29 — S17.18·S33)** | §3.2 R21 + §3.3 sub-routine A·B·C·D + §6.5.6 + §9.6 TP-15 + §13.5.7 + §15.3 row 42·43·44·45 + §22.4 row 25·26 (E29 sources) + §25.10 + ADR-38·39 |
| **§3.2 R8·R18·R19·R15 augmented + R22·R23 신설 (E30 — 사용자 메타 원칙 n)** | §0.4-pent + §3.3 sub-routine D (translator_liveness_check + partial_failure_recovery + intra_step_glossary_consistency_check + token_count + drain_retranslation_queue with flock) + §6.2 hooks (P7.7·P7.8·P7.9·P7.10·P7.11·P7.12·P7.13·P7.14) + §6.5 priority (P7.7~P7.14) + §6.5.6 PHM invariants 갱신 + §9.6.1 TP-16 + §9.7.5-bis·5-ter 신설 + §12.1 T2-bis·T3-bis + §12.3 fixed messages 9건 신설 + §13.2 schema 4 fields (llm_advisory_review_reset_ts·intra_step_consistency_check·parent_adr_transcription_status·active_agent_step_entry_cleanup_count) + §13.2.1 audit `state_hash_before/after` 필드 + §13.5.1 step-entry cleanup augmented + §13.5.8 신설 + §18.3.1 신설 + §21.1 S0-prereq-D + S17.19~S17.26 + S29.15~S29.22 + S33 8 신규 validators + §22.5.7 신설 + §23.3 augmented + §23.4 신설 + §25.2 PPC-1 augmented (intra-step glossary consistency) + §25.6-bis PPC-6 강화 + §25.10.6 신설 + ADR-40~46 7건 |
| **`validate_translator_liveness.py`·`validate_retranslation_queue_lock.py`·`validate_intra_step_glossary_consistency.py`·`validate_llm_advisory_reset.py`·`validate_exception_path_korean.py`·`validate_token_count_method.py`·`validate_wal_idempotent_replay.py`·`validate_parent_adr_transcription.py` (E30 — 8 신규 validators · S33)** | §3.2 R8·R15·R18·R19·R22·R23 + §3.3 sub-routine D + §6.2 P7.7~P7.14 hooks + §9.7.5-bis·5-ter + §13.5.8 + §13.2 schema + §18.3.1 + §15.3 row 46~56 + §23.3·§23.4 + ADR-40~46 |
| **§3.2 R24·R25·R26·R27·R28·R29·R30 신설 + §3.3 sub-routine E + §1.3 본문 박제 (E31 — 사용자 메타 원칙 o)** | §0.4-hex + §1.3 신설 + §3.3 sub-routine E (cross-round adversarial continuum executor) + §6.2 hooks (P7.20~P7.27 — anchor_priority_violation·vn_governance_violation·phase0_outage_threshold_breach·cross_ref_matrix_completeness·appendix_size_threshold_breach·anchor8_invocation_protocol_violation·appendix_rlm_rolling_violation·sc63_phase_violation) + §6.5 priority (P7.20~P7.27 신규) + §13.2 schema 6 fields (sc63_phase_thresholds_check·appendix_size_ratio_pct·appendix_rlm_layer_compliance·anchor_conflict_resolution_log·anchor8_invocation_log·vn_governance_state·phase0_outage_state·appendix_rlm_state) + §13.5.9 신설 (immortal data structure manifest) + §15.3 row 57~65 (9 신규) + S0-prereq-E + S17.27~S17.34 + S29.23~S29.30 + S33 8 신규 validators + §22.5.8 신설 (cross-round adversarial continuum tracking) + §25.10.7 신설 (anchor priority partial-order extension) + ADR-47~55 9건 |
| **`validate_anchor_priority.py`·`validate_vn_governance.py`·`validate_phase0_outage.py`·`validate_cross_ref_matrix.py`·`validate_anchor8_invocation.py`·`validate_sc63_phase_dependent.py`·`validate_appendix_size_threshold.py`·`validate_appendix_rlm_rolling.py` (E31 — 8 신규 validators · S33)** | §3.2 R24·R25·R26·R27·R28·R29·R30 + §3.3 sub-routine E + §1.3 + §6.2 P7.20~P7.27 hooks + §13.2 schema + §13.5.9 + §15.3 row 57~65 + ADR-47~55 |

#### §22.4.2 Lookup protocol (E16 enforcement)

```python
def cross_section_ripple_lookup(change_source_section, changed_files, change_id):
    """
    E16: deterministic enumeration of sync-update targets.
    Called by §6.2 cross_section_ripple_lookup hook on every commit-equivalent transition.
    """
    matrix = load_matrix("§22.4.1")
    row = matrix.get(change_source_section)
    if row is None:
        # Source not registered → reject (must add to matrix first)
        emit_audit("ripple-source-unregistered", section=change_source_section, change_id=change_id)
        return {"lookup_result": "incomplete", "missing": ["matrix-row-missing"]}

    sync_targets = row.split(" + ")    # parsed from matrix
    verified, missing = [], []
    for target in sync_targets:
        if _evidence_of_sync_in_changeset(target, changed_files):
            verified.append(target)
        else:
            missing.append(target)

    record = {
        "event": "cross-section-ripple-lookup",
        "change_id": change_id,
        "source_section": change_source_section,
        "sync_targets": sync_targets,
        "verified": verified,
        "missing": missing,
        "lookup_result": "complete" if not missing else "incomplete",
        "ts_iso8601": now_iso8601(),
    }
    append_jsonl(audit_jsonl, record)
    return record
```

#### §22.4.3 Stale detection + ADR update protocol integration

| 조건 | Action |
|---|---|
| 본 §22.4.1 매트릭스 자체 변경 (row 추가/수정) | §18.5 ADR update protocol에 따라 ADR 신설 또는 ADR-25 supersede |
| 신규 섹션 (§N) 추가 시 매트릭스에 source row 미박제 | nightly stale detection (`grep "^## §" workflow-coding.md` vs matrix sources) → audit "ripple-matrix-stale" + 다음 commit 차단 |
| sync target이 실제 갱신 누락 발견 (post-PR audit) | retroactive PPC-1 augmented gate failure → audit "ripple-retroactive-miss" + ADR forensic |

> **★ 제1 목적 연결**: 본 매트릭스가 *결정성 영향 분석 layer* — V-1~V-10 보호 메커니즘이 한 섹션 변경으로 *조용히 약화*되는 시나리오 0건.
>
> **Local-Execution Invariant**: 본 §22.4은 정적 lookup. 외부 호출 0건.
>
> **SOT/RLM Preservation**: 매트릭스 변경 시 audit + ADR 의무 — 단일 쓰기 패턴 보존.

### §22.5 LLM Advisory False-Negative Tracking (E21 신설 — 사용자 메타 원칙 j 박제)

> **시니어 아키텍트 30년차 관점 (E21)**: PPC-1·2·5·6·7는 LLM 평가 보조 부분 보유 (§25.9). 보조가 fail이어도 *경고만*, block 아님. *false negative 누적 시 시스템적 약화* 위험. 본 §22.5가 *유일한 추적 메커니즘*.

#### §22.5.1 Counter schema

`state.yaml.ppc_last_check.llm_advisory_fail_no_block` (cumulative) + `llm_advisory_fail_no_block_per_gate` (per-PPC breakdown). audit.jsonl의 `llm-advisory-fail-no-block` event가 source.

#### §22.5.2 Increment protocol

```python
def gate_check(gate, step, phase):
    """§3.3 sub-routine C — ppc-self-check inner."""
    deterministic = run_deterministic_part(gate, step, phase)
    advisory = run_llm_advisory_part(gate, step, phase) if gate_has_advisory(gate) else "n/a"

    if advisory == "fail" and deterministic == "pass":
        # E21 — record + increment counter
        emit_audit("llm-advisory-fail-no-block",
                   gate=gate, deterministic_result="pass", advisory_result="fail",
                   advisory_rationale=current_advisory_output(),
                   cumulative_since_last_reset=read_counter(gate) + 1)
        increment_audit_counter("llm_advisory_fail_no_block", gate=gate)

    return deterministic == "pass"
```

#### §22.5.3 Threshold + nightly review (E21 enforcement)

| 조건 | Action |
|---|---|
| 단일 PPC gate per-gate counter ≥ N=5 (cumulative since last `llm-advisory-review-resolved` event) | 다음 Step 진입 차단 (§6.2 `llm_advisory_counter_review` hook → exit 2 at Step entry) |
| nightly cron (or session_start) | hook S17.12가 audit.jsonl tail scan → 임계 breach 검출 → 사용자 비기술 안내 + counter freeze |
| `@reviewer` 또는 사용자가 수동 review 후 `llm-advisory-review-resolved` event 박제 | counter reset to 0; 다음 Step 진입 unblock |
| review 결과 "advisory가 실제 위험 신호" → escalate to user | T4 + Korean fixed-string ("LLM 보조 평가 누적 경고가 임계를 넘었습니다 — 사용자 검토가 필요합니다") |

#### §22.5.4 Threshold tuning (E21 lock re-open trigger)

기본값 N=5는 *nightly cadence × small batch* 가정. 사용자가 임계 변경 단언 시 `assertions.jsonl`에 `llm_advisory_threshold_override` record 박제 + ADR-30 supersede.

#### §22.5.5 Quality-Extended Mode 정합

Quality-Extended Mode는 *timeout만* 비활성. E21 임계는 *구조적 정확성* — Quality-Extended에서도 active. (§19.6.3 절대 금지 정합)

#### §22.5.6 E29 Advisory Seam Separation 강화 (사용자 새 절대 기준 m 박제)

> **시니어 아키텍트 30년차 관점 (E29)**: §22.5의 카운터 메커니즘은 LLM advisory의 *비결정성*을 결정론 게이트의 *PASS/BLOCK 판정*과 분리하는 *유일한 layer*. 본 §22.5.6은 seam이 *코드 차원에서 침범되지 않는지* 정적·런타임 동시 검증.

| 검증 항목 | 메커니즘 | 강제 |
|---|---|---|
| 결정론 함수 안에서 LLM API call 0건 | `validate_python_hardcode.py` (S33) AST scan: `lifecycle_run_*`·`sot_write_*`·`ppc_self_check`·`gate_check` 결정론 부분·hook scripts 함수 본문에 `anthropic.*`·`openai.*`·임의 HTTP API call AST node 발견 시 PR 거부 | §15.3 row 42·45 |
| LLM advisory 단독 `sys.exit(2)` 발화 0건 | runtime test (§15.3 row 45): 인위적으로 모든 advisory를 "fail" 반환하도록 fixture 구성 → overall PASS rate = 100% (advisory만으로 block 발생 시 fail) | §15.3 row 45 |
| advisory 효과는 `emit_audit("llm-advisory-fail-no-block", …)` + `increment_audit_counter(...)`로만 발현 | AST scan: advisory 함수 본문에 `sys.exit`·`raise PPCFailure`·`raise BlockedError` AST node 0건 (audit·counter·return value만 허용) | S33 |
| 결정론 PASS면 advisory FAIL은 PASS overall | §3.3 sub-routine C `gate_check()` 의사코드 invariant: `return deterministic == "pass"` (advisory 변수는 카운터 증분에만 사용) | §15.3 row 31·45 |

> **★ 제1 목적 연결**: seam 분리가 V-1~V-10 신성성을 *LLM 비결정성으로부터* 보호 — 결정론이 PASS인 이상 LLM 환각이 V-N를 차단하는 시나리오 0건.

#### §22.5.7 E30-D Threshold Breach Reset Mechanism (사용자 메타 원칙 n 박제 — D-04)

> **시니어 아키텍트 30년차 관점 (E30-D)**: §22.5.3은 threshold breach 시 *next Step entry block*만 정의 — *어떻게 unblock하는지* 미정의. session 영구 정지 위험 (Autopilot Mode 정합 붕괴). 본 §22.5.7이 *halt-resume protocol의 단일 SoT*.

##### §22.5.7.1 Halt-Resume Protocol

```
Step entry T+0
  ↓
llm_advisory_counter_review hook (§6.2) fires:
  cumulative count for any single PPC gate >= 5 since last reset?
  ↓ YES
exit 2 + state.yaml.fallback_status = "llm_advisory_threshold_breach"
  ↓
Orchestrator: emit user message via §12.3 fixed-string `T4-llm-advisory-threshold-breach`
  → user 안내: "/reset-llm-advisory-threshold --user-asserted" 명령 안내
  ↓
User: invokes `/reset-llm-advisory-threshold --user-asserted` slash command
  ↓
llm_advisory_reset_command_handler hook (§6.2 / P7.13) verifies:
  (a) audit.jsonl tail has `llm-advisory-counter-review-blocked` event in last 24h
  (b) recent assertions.jsonl record `type: llm_advisory_reset_assertion` (or --user-asserted flag)
  ↓ ALL PASS
exit 0 + audit `llm-advisory-review-resolved` (resets_counter=true)
  ↓
Orchestrator (sub-routine B sot-write — E18-B):
  state.yaml.ppc_last_check.llm_advisory_review_reset_ts = now_iso8601()
  state.yaml.ppc_last_check.llm_advisory_fail_no_block_per_gate = {ppc_1: 0, ...}
  state.yaml.fallback_status = "normal"
  via CAS write
  ↓
Next Step entry: llm_advisory_counter_review fires again with reset counter = 0 → exit 0
  ↓
Workflow resumes
```

##### §22.5.7.2 Reset 자격 검증 (반자동 우회 차단)

| 자격 항목 | 메커니즘 |
|---|---|
| Recent breach event 존재 | audit.jsonl tail scan: `llm-advisory-counter-review-blocked` event in last 24h |
| User assertion 명시 | (a) `--user-asserted` slash command flag, OR (b) `assertions.jsonl` recent record `type: llm_advisory_reset_assertion` |
| Reset 자체가 audit trail 박제 | `llm-advisory-review-resolved` event with `reviewer_agent_id`·`outcome`·`resets_counter=true` (§13.2.1 schema 정합) |
| 자동 reset 0건 | hook이 user assertion 부재 시 exit 2 + audit `llm-advisory-reset-rejected` |

##### §22.5.7.3 Quality-Extended Mode 정합

Quality-Extended Mode는 *timeout만* 비활성. E30-D reset 메커니즘은 *구조적 복구* — Quality-Extended에서도 active. user assertion 의무는 그대로.

> **★ 제1 목적 연결**: LLM advisory threshold breach가 *복구 불가*가 아닌 *user-controlled recovery* path로 전환 — V-1~V-10 답변 generation의 longitudinal continuity 보호.

#### §22.5.8 E31 Cross-Round Adversarial Continuum Tracking (사용자 메타 원칙 o 박제 — 8차 박제 / 5차 적대적 성찰 통합)

> **시니어 아키텍트 30년차 관점 (E31)**: 7차 박제까지의 적대적 성찰은 *round 단위 독립 처리* — 4차 anchor 8 메타 결함이 5차 시점에 발견된 사실이 *round-N → round-N+1 누적 silent regression*의 본질. 본 §22.5.8은 *cross-round drift detection*의 단일 SoT.

##### §22.5.8.1 Cross-round audit schema

```jsonl
# E31 — adversarial-round-completed record (round 종료 시점)
{
  "event": "adversarial-round-completed",
  "ts_iso8601": "...",
  "round_n": <int>,                              # 1, 2, 3, 4, 5, ...
  "attack_findings": {
    "agent_a_attacks": <int>,                    # e.g., A5-1 ~ A5-7 = 7
    "agent_b_attacks": <int>,                    # e.g., B5-1 ~ B5-7 = 7
    "agent_c_attacks": <int>,                    # e.g., C5-1 ~ C5-8 = 8
    "total_attacks": <int>,
    "defense_unable_critical": <int>,            # ★ 확정 훼손
    "defense_unable_possible": <int>,            # 가능 훼손
    "defense_partial": <int>,
    "defense_capable": <int>
  },
  "defense_decisions": {
    "anchor_8_invocations": [<criteria_matched>, ...],  # 5-criteria 충족 항목
    "new_locks_added": [<E-id>, ...],            # e.g., ["E31-A", "E31-B", ...]
    "new_adrs_added": [<ADR-id>, ...],           # e.g., ["ADR-47", ..., "ADR-55"]
    "new_validators_added": [<validator-name>, ...],
    "schema_fields_added": [<field-name>, ...]
  },
  "regression_check": {                          # cross-round drift detection
    "prior_round_resolved_status": "verified | drift | n/a",
    "prior_round_n_minus_1_open_items": <int>,
    "prior_round_n_minus_2_archived_status": "complete | drift | n/a"
  }
}
```

##### §22.5.8.2 Drift detection protocol

| 조건 | Action |
|---|---|
| 신규 round 진입 시 prior round audit 부재 | exit 2 + audit `cross-round-prior-audit-missing` |
| Prior round의 *방어 불가* 항목이 현재 round에 미반영 | audit `cross-round-regression-detected` + soft-emit warning + ADR 의무 |
| 신규 lock 박제 시 prior round의 lock과 numbering 충돌 (예: E31 vs E29) | exit 2 + `cross_round_lock_conflict` hook + `validate_lock_numbering.py` 통합 |
| 5+ round 누적 시 압축 layer transition | §22.5.8.3 + R30 정합 |

##### §22.5.8.3 Round-N+1 entry checklist (sub-routine E executor)

```python
# §3.3 sub-routine E (Cross-Round Adversarial Continuum Executor) — entry guard
def cross_round_continuum_entry(round_n: int):
    """
    E31 — invoked at every adversarial reflection round entry.
    """
    prior_round = round_n - 1
    if prior_round >= 1:
        # 1. Verify prior round audit exists
        prior_audit = read_audit_records_filtered(event="adversarial-round-completed", round_n=prior_round)
        if not prior_audit:
            raise CrossRoundPriorAuditMissing(prior_round)

        # 2. Verify prior round defense_unable items are all resolved
        prior_findings = prior_audit[-1]["attack_findings"]
        unresolved = check_prior_unresolved_critical_items(prior_round)
        if unresolved:
            emit_audit("cross-round-regression-detected",
                       round_n=round_n, prior_round=prior_round, unresolved=unresolved)
            # Soft-emit (ADR 의무) — does not block but mandates ADR

        # 3. Verify ANCHOR_PRIORITY_ORDER + ANCHOR8_INVOCATION_CRITERIA + VN_DECOMPOSITION + PHASE_DEPENDENT_SC_THRESHOLDS
        #    immortal data structure sha256 vs prior round manifest
        verify_immortal_manifest_drift(prior_round, round_n)

        # 4. Update state.yaml.appendix_rlm_state.current_round_count
        update_round_counter(round_n)

        # 5. Apply RLM rolling policy (R30) if round_n triggers transition (3+ → 압축 / 5+ → archive)
        apply_rlm_rolling_if_threshold(round_n)
```

> **★ 제1 목적 연결**: cross-round drift detection이 V-1~V-10 보호 메커니즘이 round-N에서 부분 약화된 후 *round-N+1*에서 silent regression되는 시나리오 차단 — round 누적 무결성 보장.
>
> **Local-Execution Invariant**: 모든 cross-round audit은 `${BUILD_HOME}/.claude/audit.jsonl` 로컬 — 외부 호출 0건.
>
> **SOT/RLM Preservation**: round counter는 `state.yaml.appendix_rlm_state.current_round_count` (sub-routine B sot-write 경유 — PPC-2 보존). RLM 정책 자체가 RLM 본질의 자기 적용.

> **★ 제1 목적 연결**: LLM 보조 false negative 누적이 V-1~V-10 신성성을 *천천히* 침식하는 시나리오 차단 — drift detection layer.
>
> **Local-Execution Invariant**: counter는 audit.jsonl + state.yaml 로컬. 외부 호출 0건.
>
> **SOT/RLM Preservation**: counter increment은 orchestrator audit emit only — state.yaml.ppc_last_check 갱신은 sub-routine B sot-write 경유 (PPC-2 보존).

---

## §23. Concurrency Specification (E10) — 통합 reference

본 절은 §13.5의 *통합 reference* — 5 메커니즘 (Agent ID / Lane Registry / WAL / CAS / Lane Isolation)이 함께 작동하는 *시퀀스*를 박제.

### §23.1 Single sub-agent invocation sequence

```
1. Orchestrator: agent_id = uuid4()
2. Orchestrator: lane_path = lane_registry_issue(agent_id, step)        # CAS write 1
3. Orchestrator: WAL intent record (audit.jsonl append)                  # WAL.intent
4. Orchestrator: state.yaml.active_agents append                         # CAS write 2
5. Orchestrator: WAL commit record                                       # WAL.commit
6. Orchestrator: invoke sub-agent with {agent_id, lane_path, ...}
7. Sub-agent: write only to lane_path/* (otherwise lane_isolation_violation hook → exit 2)
8. Sub-agent: returns
9. Orchestrator: read sub-agent output from lane_path
10. Orchestrator: WAL intent record (merge into SOT)                     # WAL.intent
11. Orchestrator: sot_atomic_cas_write(merged, version)                  # CAS write 3
12. Orchestrator: WAL commit record                                      # WAL.commit
13. Orchestrator: lane_registry_release(agent_id)                        # CAS write 4
```

CAS write 1·2·3·4가 모두 *orchestrator 단독*. CAS conflict는 발생 불가. 발생 시 즉시 T4 abstain.

### §23.2 수십 에이전트 동시 작동 시퀀스 (Phase 1+ scenario)

수십 sub-agent를 *논리적으로* 동시 실행할 때:
- Orchestrator는 *직렬 enqueue* — sub-agent는 병렬 실행되지만 SOT 쓰기는 sequential
- Each sub-agent는 own lane_path만 쓰기 (lane isolation hook 강제)
- Orchestrator는 sub-agent 결과 모일 때마다 WAL intent + CAS write + WAL commit
- active_agents[] 배열이 수십 entry 동시 보유 가능; lane_registry도 동일

데이터 불일치 0건 보장 = **CAS write가 orchestrator 단독 + sub-agent의 own-lane 격리**.

### §23.3 Crash recovery sequence (session_start) — E30-G augmented (D-09)

```
1. session_start hook fires.
2. Read audit.jsonl tail (last N records).
3. For each WAL intent without matching commit (E30-G augmented):
   - Audit "wal-incomplete-intent"
   - Compute current_state_hash = sha256(open(state.yaml, 'rb').read()).hexdigest()
   - Compare current_state_hash vs intent.state_hash_after:
     a) MATCH → idempotent auto-replay: append commit record with `idempotent_replay=true` flag
        + audit "wal-idempotent-replay-success" (orchestrator + commit_ts + state_hash_match=true)
     b) MISMATCH → user manual recovery required:
        + audit "wal-replay-hash-mismatch" (intent.state_hash_after, current_state_hash, change_id)
        + emit user message via §12.3 fixed-string `T4-wal-replay-hash-mismatch`
        + state.yaml.fallback_status = "wal_replay_hash_mismatch"
        + DO NOT auto-append commit record (silent corruption risk)
   - `wal_idempotent_replay` hook (§6.2 / P7.9) fires: exit 2 if recovery code path attempts commit
     append WITHOUT first verifying state_hash (skip-verification path is itself a violation)
4. Read state.yaml.active_agents[] — E30-A augmented (D-05):
   a) For each entry with status=active and issued_ts > 24h ago (legacy 24h cleanup):
      - Mark status=stale; emit "stale-agent-cleanup"; remove from lane_registry
   b) (E30-A 신규) For each entry with status=active and issued_ts > step.timeout (e.g., 300s for translator,
      120s for leaf-agent) AND step status=in_progress AND no recent activity in lane_path:
      - Mark status=stale; emit "stale-agent-step-entry-cleanup" (step_id, agent_id, role, idle_duration);
      - Remove from lane_registry; release lane_path lock
      - Increment state.yaml.ppc_last_check.active_agent_step_entry_cleanup_count
5. RLM L1 restore (parent's restore_context.py invoked with child snapshot dir).
6. RLM L2 longitudinal index integrity check.
7. PPC-1~5 self-check on current state.yaml.
8. If any PPC fails → block session start + Korean message + audit.
9. Else proceed.
```

### §23.4 LLM Advisory Threshold Halt-Resume Protocol (E30-D 신설 — 사용자 메타 원칙 n / D-04)

> **시니어 아키텍트 30년차 관점 (E30-D)**: §23.1·2·3은 normal·concurrent·crash recovery sequence 박제. session 영구 정지를 *유발하는* path (LLM advisory threshold breach)에 대한 sequence 부재. 본 §23.4가 *threshold breach 후 user-controlled resume*의 sequence SoT.

```
T+0: Step entry (orchestrator initiated)
  ↓
T+0+ε: q1_dispatcher.py --event=post_step (orchestrator-emitted at prior step exit)
        OR --event=session_start
  ↓
T+0+δ: llm_advisory_counter_review hook (§6.2) fires:
         scan state.yaml.ppc_last_check.llm_advisory_fail_no_block_per_gate
         for each gate ∈ {ppc_1, ppc_2, ppc_5, ppc_6, ppc_7}:
           if count >= 5 AND no `llm-advisory-review-resolved` event since last increment:
             exit 2 + audit "llm-advisory-counter-review-blocked"
                       (gate, cumulative_count, last_breach_ts)
  ↓ (if any gate breached)
T+1: Orchestrator receives exit 2:
       state.yaml.fallback_status = "llm_advisory_threshold_breach" (CAS write via sub-routine B)
       Step entry blocked (current Step status remains pending or in_progress; not advanced)
       emit user message via §12.3 fixed-string `T4-llm-advisory-threshold-breach`:
         "LLM 보조 평가 누적 경고가 임계를 넘었습니다 — 사용자 검토가 필요합니다.
          /reset-llm-advisory-threshold 명령으로 검토 완료 후 다음 단계 진행이 가능합니다."
       Console waits for user input (Autopilot Mode 정합 — user explicit assertion 의무)
  ↓
T+N: User reviews audit.jsonl tail for `llm-advisory-fail-no-block` events:
       (a) determines whether advisory failures are spurious (false negatives)
       (b) records assessment as `assertions.jsonl` entry:
            { type: "llm_advisory_reset_assertion",
              gates_reviewed: [<list>],
              assessment: "spurious | meaningful | escalate",
              reviewed_ts: <iso8601>,
              user_signature: <user-id> }
       (c) invokes slash command:
           /reset-llm-advisory-threshold --user-asserted
  ↓
T+N+1: q1_dispatcher.py --event=user_prompt fires:
         pattern match: ^/reset-llm-advisory-threshold\b
         dispatcher P7.13 routes to llm_advisory_reset_command_handler hook (§6.2)
  ↓
T+N+2: llm_advisory_reset_command_handler verifies (§22.5.7.2 자격 검증):
         (a) audit.jsonl tail has `llm-advisory-counter-review-blocked` event in last 24h
         (b) `--user-asserted` flag OR recent `assertions.jsonl` `llm_advisory_reset_assertion` record
         (c) reset assertion `gates_reviewed[]` covers all breached gates
       ALL PASS → exit 0
         emit audit "llm-advisory-review-resolved" (resets_counter=true, reviewer_agent_id, outcome)
       ANY FAIL → exit 2
         emit audit "llm-advisory-reset-rejected" (reason)
         user message via §12.3: "리셋 명령 자격 미충족 — 검토 record 또는 --user-asserted flag 필요"
  ↓ (on exit 0)
T+N+3: Orchestrator (sub-routine B sot-write — E18-B):
         state.yaml.ppc_last_check.llm_advisory_review_reset_ts = now_iso8601()
         state.yaml.ppc_last_check.llm_advisory_fail_no_block_per_gate = {ppc_1: 0, ppc_2: 0, ...}
         state.yaml.fallback_status = "normal"
         via CAS write + WAL pair (E10 + E15 change_intent)
  ↓
T+N+4: Next Step entry (or current Step resume):
         llm_advisory_counter_review hook fires again with counter=0 → exit 0
         Workflow resumes normally
```

#### §23.4.1 Quality-Extended Mode 정합

Quality-Extended Mode는 *timeout만* 비활성. §23.4 halt-resume은 *구조적 복구* — Quality-Extended에서도 active. User assertion 의무는 그대로 — 자동 reset 0건.

#### §23.4.2 Failure modes

| Failure | Action |
|---|---|
| User가 reset assertion 없이 24h 이상 방치 | session 유지 (state.yaml.fallback_status=`llm_advisory_threshold_breach` 잔존) — Autopilot Mode가 user input 대기. nightly cron에서 `assertions.jsonl`에 reminder record 자동 박제 (E30-D enhancement, ADR-43 future supersede 가능) |
| Reset 명령 자격 미충족이 N회 반복 | audit cumulative `llm-advisory-reset-rejected` count ≥ 3 → 추가 fixed-string 안내 (§12.3 future addition) |
| Reset 후 동일 gate에서 다시 즉시 breach | `llm_advisory_fail_no_block_per_gate` counter 다시 누적; *자동 reset 0건* — user 재승인 의무. 빈번 시 ADR-30 (E21) threshold N=5 변경 검토 권장 (`assertions.jsonl` `llm_advisory_threshold_override` record + ADR supersede) |

> **★ 제1 목적 연결**: §23.4가 V-N 답변 generation의 *longitudinal continuity*를 LLM 비결정성 누적으로부터 보호 — Autopilot Mode 정합 + user explicit assertion 양립.
>
> **Local-Execution Invariant**: 모든 sequence는 로컬 (audit.jsonl + assertions.jsonl + slash command + hook).
>
> **SOT/RLM Preservation**: counter reset은 sub-routine B sot-write 경유 (PPC-2 보존). reset_ts·counter 갱신은 orchestrator 단독 CAS.

> **★ 제1 목적 연결**: §23.1·2·3 sequence가 V-5·V-6·V-7·V-8 단언값이 *어떤 동시성·crash 경로로도* 침범되지 않음을 결정적으로 보장.
>
> **Local-Execution Invariant**: 모든 sequence는 로컬 FS + flock + WAL + CAS.
>
> **SOT/RLM Preservation**: 본 §23 전체가 (b)+(c) 직접 발현.

---

## §24. RLM Operational Reference (E9) — 통합 reference

본 절은 §14의 *통합 operational reference*.

### §24.1 RLM-L1 hook flow

```
sessionend / precompact / stop trigger
  ↓
q1_dispatcher.py --event=stop or session_end
  ↓
generate_context_summary.py (parent borrowed) writes:
  ${BUILD_HOME}/.claude/context-snapshots/sessions/<session-id>.md
  ${BUILD_HOME}/.claude/context-snapshots/latest.md
  ${BUILD_HOME}/.claude/context-snapshots/knowledge-index.jsonl (append)
```

```
session_start trigger
  ↓
q1_dispatcher.py --event=session_start (d) 분기
  ↓
restore_context.py (parent borrowed) reads latest.md + knowledge-index.jsonl
  ↓
[CONTEXT RECOVERY] system message injected to Claude Code session
```

### §24.2 RLM-L2 hook flow (V-1 longitudinal)

```
operation mode + answer just emitted (Step 13 stage 9)
  ↓
q1_dispatcher.py --event=stop (operating branch)
  ↓
T2-C hook trio (workflow.md Step 16):
  - longitudinal_record_writer (write `${BUILD_HOME}/.claude/longitudinal/answers/<question-id>/record.yaml`)
  - longitudinal_index_updater (atomic write `index.yaml`)
  - longitudinal_cross_reference_builder (next_weapon ↔ future-question linker)
```

```
session_start trigger
  ↓
q1_dispatcher.py --event=session_start (e) 분기
  ↓
longitudinal index integrity check:
  - all answers/<question-id>/record.yaml exist?
  - index.yaml schema valid?
  - cross-references resolvable?
On any FAIL → audit "rlm-l2-degraded" + T4
```

### §24.3 Dual-layer activeness check

session_start hook (d) 분기 + (e) 분기 모두 PASS 필수. 어느 한 layer라도 FAIL → audit "rlm-layer-degraded" + 사용자 비기술 안내 + 빌드/운영 차단.

> **★ 제1 목적 연결**: V-1 longitudinal 동반자 본질 (6mo–7y) + 메타-세션 continuity가 두 layer로 영구 발현.
>
> **Local-Execution Invariant**: L1·L2 모두 자식 로컬.
>
> **SOT/RLM Preservation**: 본 §24가 (c) 사용자 절대 기준의 운영 reference.

---

## §25. Philosophy Preservation Self-Check (E11+E13+E14+E15+E17+E25+E26) — PPC-1~7 게이트 + augmented sub-gates (5차 박제 — PPC-1 measurable + PPC-7 glossary versioned)

> **사용자 4축 (a) + 사용자 추가 원칙 1·2 + 사용자 메타 원칙 g·i 직접 발현**: "기존 workflow의 철학·목적·핵심 완벽 보존" + "모든 과정 영어" + "단계마다 한국어 번역" + "변경 의도 결정성 박제" + "PPC ordering 결정성". 모든 코드 변경에 7 게이트 자기 점검 + augmented sub-gate (E15 change-intent) + ordering 결정성 (E17, §25.10).

### §25.1 통합 위치

CCP-1·2·3와 *통합* — 별도 절차 신설 0건. CCP-1 의도 단계에 PPC-1 + augmented `change_intent` sub-gate (E15), CCP-2 영향 단계에 PPC-2·3·4·6 + cross-section ripple lookup (E16), CCP-3 설계 단계에 PPC-5·7 + ordering 결정성 (E17, §25.10).

### §25.2 PPC-1: ★ 신성성 보존 + Change-Intent (CCP-1 통합 + E15 augmented)

| 점검 항목 | 결정성 | FAIL 시 |
|---|---|---|
| 변경된 파일에 V-1~V-10 verbatim 인용이 *그대로* 보존되는가? | 100% (grep) | T4 + ppc_1_star fail |
| ★ 4 키워드 임계값을 *시스템이 추정*하는 코드 경로가 신설되는가? | 100% (정적 분석) | T4 |
| ★ 마커("★")가 한 글자라도 변형되는가? | 100% (grep) | T4 |
| **(E15 augmented)** 모든 commit-equivalent 전환에 audit.jsonl `change-intent` record 박제 + 필드 완전성 (`classification` ∈ {bugfix·refactor·perf·feature·docs} · `motivation` non-empty English · `constraints[]` · `impact_set[]` non-empty · `ccp_classification` ∈ {ccp1·ccp2·ccp3})? | 100% (audit tail scan + field domain validation) | T4 + ppc_1_change_intent fail |
| **(E15 augmented)** `change-intent` record `change_id`가 *실제 변경 파일 SHA-256*과 일치? (record-vs-actual mismatch 검출) | 100% (해시 재계산 vs record) | T4 + ppc_1_change_intent fail |
| **(E26 augmented — 5차 박제 PPC-1 measurable)** L1.1 PASS 후 모든 `outputs/<step-id>/*.ko.md`에 대해 `state.yaml.translation_pairs[*][*].semantic_score.combined_pass = true`? combined_pass = (judge_score ≥ 4 of 5) AND (term_recall ≥ 0.95). | 100% (state.yaml 필드 enumeration; LLM advisory variance > 1 시 §22.5 카운터 증가 — 결정성 surface는 deterministic) | T4 + ppc_1_semantic_measurable fail + audit `ppc-1-semantic-alarm` co-fire (root attribution per §25.10 — PPC-1 priority 최상위) |
| **(E26 augmented — 5차 박제 PPC-1 measurable)** `@semantic-judge` sub-agent가 `${BUILD_HOME}/.claude/agents/semantic-judge.md`에 frozen으로 존재 + 판정 prompt §9.8.3과 verbatim 일치? | 100% (file presence + SHA-256 vs §9.8.3 frozen) | T4 + ppc_1_semantic_measurable fail |
| **(E30-C augmented — 7차 박제 PPC-1 intra-step glossary consistency)** Step 종료 시점에 모든 `outputs/<step-id>/*.md` artifact 간 동일 glossary key의 한국어 번역이 일관되는가? `intra_step_glossary_consistency_check(step_id)` invocation 결과 `state.yaml.ppc_last_check.intra_step_consistency_check == "pass"` 의무. divergence 시 T3 single-translator retry, retry 후에도 fail 시 T4. | 100% (deterministic Python set comparison; `set(translations).__len__() > 1` per glossary key) | T4 + ppc_1_intra_step_consistency fail + audit `glossary-term-intra-step-inconsistency` co-fire (root attribution per §25.10 — terminology consistency은 V-N 신성성 부속 invariant) |

### §25.3 PPC-2: SOT 단독 쓰기 보존 (CCP-2 통합)

| 점검 항목 | 결정성 | FAIL 시 |
|---|---|---|
| 새로운 SOT writer가 추가되는가? (즉, orchestrator 외 caller가 state.yaml에 쓰는 코드 경로) | 100% (정적 분석 + lane_isolation hook) | T4 + ppc_2_sot fail |
| Orchestrator가 *직접* CAS API를 사용하지 않는 변경 경로? | 100% | T4 |

### §25.4 PPC-3: anchor ①~⑧ 정합 (CCP-2 통합)

| 점검 항목 | 결정성 | FAIL 시 |
|---|---|---|
| anchor ② 외부 송출 차단이 변경되는가? | 100% | T4 + ppc_3_anchor fail |
| anchor ③b ★ 추정 0건이 변경되는가? | 100% | T4 |
| anchor ④ 사용자 코드 작성 요구 0건이 변경되는가? | 100% | T4 |
| anchor ⑤ OpenAI/Gemini 구독 CLI only 변경되는가? | 100% | T4 |
| 기타 anchor ①·⑥·⑦·⑧ 침범? | 100% | T4 |

### §25.5 PPC-4: G-4/5/6/7 ceilings 보존 (CCP-2 통합)

| 점검 항목 | 결정성 | FAIL 시 |
|---|---|---|
| `state.yaml.decisions.phase0_combination.sub_agents` 길이 > 5? | 100% | T4 + ppc_4_ceiling fail |
| `hooks_unique` 길이 > 3? | 100% | T4 |
| `slash` 길이 > 3? | 100% | T4 |
| `mcp` 길이 > 0? | 100% | T4 |

### §25.6 PPC-5: RLM Dual-Layer 보존 (CCP-3 통합)

| 점검 항목 | 결정성 | FAIL 시 |
|---|---|---|
| `${BUILD_HOME}/.claude/context-snapshots/` 디렉터리 존재? (L1) | 100% | T4 + ppc_5_rlm fail |
| `${BUILD_HOME}/.claude/longitudinal/index.yaml` 존재 + parseable? (L2) | 100% | T4 |
| `q1_dispatcher.py --event=session_start` 분기에 (d)+(e) 모두 활성? | 100% (정적 분석) | T4 |
| 두 layer가 cross-contamination 없는가? (L1이 L2 디렉터리 쓰기 0건) | 100% | T4 |

### §25.6-bis PPC-6: English-Only Operation 보존 (E13 — CCP-2 통합)

> **사용자 추가 원칙 1 직접 발현**: "모든 과정(사고·작업·결과물) 영어." Internal narration 채널 한글 자유 생성 0건 게이트.

| 점검 항목 | 결정성 | FAIL 시 |
|---|---|---|
| 변경된 코드 경로 중 `audit.jsonl`·`assertions.jsonl`·`state.yaml`(except `user_input_ko`)·`Task` description·WAL intent body·orchestrator planning narration에 한글 코드포인트(U+AC00–U+D7A3)가 LLM 자유 생성으로 추가되는가? | 100% (정적 분석 + `english_only_violation` hook 활성 확인) | T4 + ppc_6_english_only fail |
| `outputs/fallback-messages.yaml` 외 한국어 fixed-string source가 신설되는가? | 100% (grep) | T4 |
| §16.2 5-channel whitelist 외 새 한국어 출력 채널이 신설되는가? (ADR 의무) | 100% (정적 분석) | T4 — ADR 미작성 시 PR 거부 |
| `english_only_violation.py` hook 자체가 비활성/우회되는가? | 100% (settings.json + hook fire test) | T4 |

### §25.6-ter PPC-7: Per-Step Translation Pair 보존 (E14 — CCP-3 통합)

> **사용자 추가 원칙 2 직접 발현**: "단계마다 한국어 번역 서브에이전트 작동." 모든 Step 산출물 한-영 쌍 100% 게이트.

| 점검 항목 | 결정성 | FAIL 시 |
|---|---|---|
| 모든 Step 종료 시점에 `state.yaml.translation_pairs[step_id]`가 `outputs/<step-id>/*` 산출물 전부를 cover하는가? | 100% (디렉터리 enumeration vs schema dict diff) | T4 + ppc_7_translation_pair fail |
| 모든 pair entry가 `l11_pass=true` + `frozen_sha256` recompute 일치? | 100% (해시 재계산) | T4 + (frozen_sha256 mismatch 시 PPC-1 신성성 alarm 동시 발생) |
| `chmod 0444` 영어 원본이 변조 시도되는 코드 경로? | 100% (정적 분석 + OS 권한 검증) | T4 |
| `@translator` invocation이 Step 종료 전 모든 산출물에 대해 실행되었는가? (R8 강화 — workflow.md 표기 의존성 0건) | 100% (`audit.jsonl` translator-invoke event count vs artifact count) | T4 |
| swarm absorb · fork absorb 직후 translator 호출이 강제되었는가? (§10.1 + §11.4 I-4) | 100% | T4 |
| `translation_pair_missing.py` hook 자체가 비활성/우회되는가? | 100% (settings.json + hook fire test) | T4 |
| **(E25 augmented — 5차 박제 PPC-7 glossary versioned)** Step 종료 시점에 `state.yaml.translation_pairs[step_id][*].glossary_version_at_translation == state.yaml.glossary_version` (모든 pair가 *현재* glossary 기준)? | 100% (필드 비교) | T4 + ppc_7_glossary_versioned fail (stale pair detected — `retranslation_queue` drain 누락) |
| **(E25 augmented — 5차 박제 PPC-7 glossary versioned)** `state.yaml.retranslation_queue` 비어 있는가? (Step 종료 시점) | 100% | T4 + ppc_7_glossary_versioned fail (drain incomplete — R19 위반) |
| **(E24 augmented — 5차 박제 PPC-7 subtask coverage)** 모든 `state.yaml.translation_subtasks[step_id][*].status == completed` (Step 종료 시점)? | 100% (subtask enumeration) | T4 + ppc_7_translation_pair fail (subtask orphan or failure) |
| **(E24 augmented — 5차 박제 PPC-7 swarm decision)** artifact_count ≥ 4 OR cumulative_size_tokens ≥ 30000 Step에 대해 audit `translator-swarm-decision.mode_chosen == "parallel"`? | 100% (audit tail scan) | T4 + ppc_7_translation_pair fail (sequential-above-threshold violation) |

### §25.7 PPC self-check 호출 시점

| 시점 | 호출 |
|---|---|
| 모든 코드 변경 commit 전 | pre-commit hook이 PPC-1~7 모두 실행 (PPC-1은 augmented `change_intent` sub-gate 포함 — E15) + §22.4 cross-section-ripple-lookup (E16) |
| 모든 SOT 쓰기 직전 | orchestrator (sub-routine B sot-write — E18-B)가 PPC-2 + PPC-4 + PPC-6 + PPC-1 augmented inline check (E15) |
| 모든 Step 종료 직전 | orchestrator (sub-routine C ppc-self-check — E18-C)가 PPC-1~7 모두 실행 (§25.10 ordering 적용 — E17), R16 — translation pair 검증 포함 |
| 모든 fork absorption 직전 | orchestrator가 PPC-1~7 모두 실행 (fork outputs ko 쌍 강제 — invariant I-4 via §9.7 helper — E23) |
| 모든 swarm absorb 직후 | orchestrator가 PPC-7 즉시 실행 (swarm member outputs ko 쌍 검증 via §9.7 helper — E23) |
| session_start | session_start hook이 PPC-1~7 모두 실행 (state.yaml 현재 상태 + translation_pairs 무결성 + LLM advisory counter threshold (E21) 점검) |
| Phase transition | Phase 1→2 / Phase 2→3 / Quality-Extended on/off 시 |
| nightly cron (or session_start) | LLM advisory counter threshold 검사 (E21 — §22.5) + ripple-matrix stale 검사 (§22.4.3) |
| **Idempotency invariant (9th Senior-Reflection 정정 — C-2.3 / 신규 E-lock 추가 0건 — §25.7 augmentation)** | 모든 PPC self-check invocation은 호출 진입점에서 `ppc_call_id = hashlib.sha256((commit_id + "‖" + gate_id + "‖" + trigger).encode("utf-8")).hexdigest()` 결정성 박제. audit chain 내 동일 `ppc_call_id` 60s rolling window dedup — 첫 entry만 commit, 후속 동일 id 진입은 `dedup_skipped=true` flag 박제 후 *gate 판정만 재공급* (chain entry append 0건). **근거**: 28 호출 경로(7 PPC × 4 trigger surface)가 같은 commit-event에 다중 진입 시 카운터 노이즈 누적 → §22.5 LLM advisory threshold N=5에 false positive → session 영구 정지 위험. dedup으로 카운터 결정성 회복. **Mechanism**: `ppc_call_id` 계산은 Python `hashlib.sha256` stdlib only (E29 정합); 60s 윈도우는 audit chain `event_ts_ns` (§13.5.9 정합) 기반 결정성 비교. |

### §25.8 결과 박제

`state.yaml.ppc_last_check` 필드에 마지막 결과 캐시 (E15·E17·E21 augmented — §13.2) + 모든 실행은 `audit.jsonl`에 record:

```json
{
  "event": "ppc-check",
  "ts_iso8601": "...",
  "event_ts_ns": 0,
  "source": "orchestrator | hook",
  "source_priority": 0,
  "ppc_call_id": "<sha-256 hex of commit_id||gate_id||trigger — C-2.3>",
  "dedup_skipped": false,
  "trigger": "pre_commit | pre_sot_write | pre_step_exit | pre_fork_absorb | post_swarm_absorb | session_start | phase_transition | nightly_cron",
  "change_id": "<sha-256 of changed files>",
  "ordering_applied": ["PPC-1", "PPC-3", "PPC-2", "PPC-4", "PPC-6", "PPC-5", "PPC-7"],
  "ppc_1_star": "pass | fail",
  "ppc_1_change_intent": "pass | fail",
  "ppc_2_sot": "pass | fail",
  "ppc_3_anchor": "pass | fail",
  "ppc_4_ceiling": "pass | fail",
  "ppc_5_rlm": "pass | fail",
  "ppc_6_english_only": "pass | fail",
  "ppc_7_translation_pair": "pass | fail",
  "root_attribution": "PPC-N | null",
  "co_failures": ["PPC-M", "..."],
  "cross_section_ripple_lookup": "pass | fail | n/a",
  "llm_advisory_fail_no_block_per_gate": {"ppc_1": 0, "ppc_2": 0, "ppc_5": 0, "ppc_6": 0, "ppc_7": 0}
}
```

> **9th Senior-Reflection 정정 schema augment (C-2.2 + C-2.3)**: 모든 audit.jsonl record는 `event_ts_ns`·`source`·`source_priority` 3 필드 박제 의무(§13.5.9 정합). PPC-check record에 한해 추가로 `ppc_call_id`·`dedup_skipped` 2 필드 박제. 누락 시 `audit_schema_violation` exit 2.

### §25.9 LLM vs Deterministic 분리 의무 (E21 augmented — false-negative tracking)

PPC-1~7 *대부분*은 결정적 (grep / 정적 분석 / schema check / hash recompute). 일부 (예: "변경 의도가 ★ 신성성 약화 방향인가" 추론적 판단)는 LLM 평가 보조.

| Gate | Deterministic 부분 | LLM 평가 부분 | E21 false-negative tracking |
|---|---|---|---|
| PPC-1 | grep(V-N), grep(★), 정적 분석 + (E15) audit `change-intent` 필드 완전성 + change_id hash match | "변경의 *방향*이 ★ 약화인가" — orchestrator self-rate (보조) | LLM advisory fail + deterministic pass → counter increment (per_gate.ppc_1) |
| PPC-2 | 정적 분석(SOT writer 추가) + lane_isolation hook 작동 확인 | "변경이 SOT 패턴을 *우회*하는가" (보조) | per_gate.ppc_2 counter |
| PPC-3 | anchor 8 항목 grep + hook 동작 확인 | (LLM 평가 없음 — 결정적만) | n/a |
| PPC-4 | state.yaml count check | (LLM 평가 없음 — 결정적만) | n/a |
| PPC-5 | 디렉터리 존재 + parseable + hook 분기 정적 분석 | "두 layer cross-contamination 의도" (보조) | per_gate.ppc_5 counter |
| PPC-6 (E13) | Hangul codepoint scan (U+AC00–U+D7A3) in restricted fields + 5-channel whitelist exhaustiveness check + `english_only_violation` hook 활성 정적 검증 | "변경이 한국어 출력 *경로를 우회적으로 신설*하는가" — orchestrator self-rate (보조) | per_gate.ppc_6 counter |
| PPC-7 (E14) | `outputs/<step-id>/*` enumeration vs `state.yaml.translation_pairs[step_id]` schema diff + SHA-256 recompute vs `frozen_sha256` + L1.1 hash chain + `chmod 0444` mode check + `translation_pair_missing` hook 활성 정적 검증 | "변경이 translation pair coverage를 *우회적으로 약화*하는가" — orchestrator self-rate (보조) | per_gate.ppc_7 counter |

**E21 정합**: LLM 평가는 *보조* — 결정적 부분이 PASS하면 LLM 보조가 FAIL이어도 *경고*만 (block 아님). 단, audit.jsonl에 `llm-advisory-fail-no-block` event 박제 + per-gate counter increment. 결정적 부분이 FAIL하면 *block*. **누적 counter ≥ N=5 (per gate, since last `llm-advisory-review-resolved` event) → §22.5 임계 breach → 다음 Step 진입 차단**.

> **★ 제1 목적 연결**: PPC-1~7이 (a) 사용자 절대 기준 + 사용자 추가 원칙 1·2 + 사용자 메타 원칙 g·j의 *운영 메커니즘* — 모든 코드 변경에 *철학 보존 + 영어 운용 + 한-영 쌍 강제 + 의도 박제 + LLM 누설면 추적이 inseparable*하게 통합.
>
> **Local-Execution Invariant**: 모든 PPC 검사 + advisory counter는 로컬 정적 분석 + 해시 재계산 + 디렉터리 enumeration + audit.jsonl tail scan.
>
> **SOT/RLM Preservation**: PPC-2 + PPC-5가 사용자 4축 (b)+(c) 직접 강제. PPC-6 + PPC-7이 사용자 추가 원칙 1·2 직접 강제. PPC-1 augmented (E15)가 사용자 메타 원칙 g 직접 강제. counter는 audit emit only — state.yaml.ppc_last_check 갱신은 sub-routine B sot-write 경유 (PPC-2 보존).

### §25.10 PPC Gate Ordering + Interaction Matrix (E17 신설 — 사용자 메타 원칙 i 박제)

> **시니어 아키텍트 30년차 관점 (E17)**: PPC-1~7 동위 직렬 cascade는 단일 false positive → 전체 abort 위험. 동시 발화 시 *root attribution* 결정성 부재 → 디버깅 불가능. 본 §25.10이 *유일한 ordering SoT* — 동시 발화 시 root는 *highest-priority gate*, 나머지는 `co_failures[]`.

#### §25.10.1 Partial-order (priority high → low)

| 우선순위 | Gate | 사유 (왜 이 우선순위인가) |
|---|---|---|
| **1 (highest)** | **PPC-1 (★ 신성성 + change-intent)** | V-1~V-10 침범은 *제1 핵심 목적* 직접 위협. 변경 의도 부재는 *모든 후속 분석 무의미화*. 다른 모든 PPC fail보다 우선 보고. |
| **2** | **PPC-3 (anchor ①~⑧)** | 8개 절대 제약 침범은 *시스템 정체성 위협*. anchor ② 외부 송출은 secret leak — 즉시 차단 필요. |
| **3** | **PPC-2 (SOT 단독 쓰기)** | 단일 쓰기 침범은 *데이터 일관성* 직접 위협. 그러나 PPC-1·3보다는 후속 (의도·anchor가 우선). |
| **4** | **PPC-4 (G ceiling)** | ceiling 위반은 *복잡도 폭증* — 즉시는 아니지만 누적 위험. PPC-1·2·3보다 후속. |
| **5** | **PPC-6 (English-only)** | internal narration 한국어 누설은 *오염*이지만 *복구 가능*. PPC-1~4보다 후속. |
| **6** | **PPC-5 (RLM Dual-Layer)** | RLM cross-contamination은 *복구 가능* — L1·L2 디렉터리 분리만 확인. |
| **7 (lowest)** | **PPC-7 (Translation Pair)** | translation pair 누락은 *Step 전이 차단*으로 즉시 영향, 그러나 *재시도 가능* — root cause는 보통 PPC-1·6에서 더 먼저 발화. |

#### §25.10.2 Co-fire interaction matrix

> **세로축 = root (이미 발화 fixed)** / **가로축 = co-fire (root와 함께 발화 시)** — 표 cell = 의미·우선조치.

| root \ co | PPC-1 | PPC-2 | PPC-3 | PPC-4 | PPC-5 | PPC-6 | PPC-7 |
|---|---|---|---|---|---|---|---|
| **PPC-1** | — | "SOT 변경 + 신성성 침범 의심 — orchestrator 단독 쓰기 검증 + V-N grep 동시" | "anchor 위반 + ★ 침범 — 매우 위험 (E2 적대 패턴 의심)" | "ceiling + 신성성 — refactor 의도 누락 가능" | "RLM + 신성성 — context-snapshots 변조 의심" | "한국어 누설 + 신성성 — translator 우회 시도 의심" | "translation pair 누락 + 신성성 (frozen_sha256 mismatch) — 영어 원본 변조 의심" |
| **PPC-3** | (root는 PPC-1, 위 row 참조) | "anchor + SOT — egress + writer 동시 위반" | — | "anchor + ceiling" | "anchor + RLM" | "anchor + 한국어" | "anchor + translation pair" |
| **PPC-2** | (root는 PPC-1) | (root는 PPC-3) | — | — | "SOT + RLM — context-snapshots 쓰기 시도" | "SOT + 한국어 — state.yaml 한글 누설" | "SOT + translation_pairs 변조" |
| **PPC-4** | (위 priority gate가 root) | | | — | "ceiling + RLM" | "ceiling + 한국어" | "ceiling + translation pair" |
| **PPC-6** | (위 root) | | | | | — | "한국어 + translation pair — translator 자체 결함 의심" |
| **PPC-5** | (위 root) | | | | | | — |
| **PPC-7** | (위 root) | | | | | | — |

> **Reading rule**: root는 *가장 우선순위 높은 fail gate*. co-fire는 root보다 우선순위 낮은 동시 fail. 표 cell은 *interaction 의미* (디버깅·보고용).

#### §25.10.3 Ordering executor (§3.3 sub-routine C)

```python
def ppc_self_check(step, phase):
    """E17: deterministic ordering. Root attribution = highest-priority failed gate."""
    ordering = ["PPC-1", "PPC-3", "PPC-2", "PPC-4", "PPC-6", "PPC-5", "PPC-7"]   # §25.10.1
    fired = []
    for gate in ordering:
        if not gate_check(gate, step, phase):
            fired.append(gate)
    if fired:
        root = fired[0]                  # highest-priority (idempotent)
        co_failures = fired[1:]
        emit_audit("ppc-check",
                   phase=phase, root_attribution=root, co_failures=co_failures,
                   step=step.id, ordering_applied=ordering)
        raise PPCFailure(root=root, co_failures=co_failures)
```

#### §25.10.4 신규 PPC 추가 protocol (E17)

신규 PPC-N 추가 시 의무:
1. §25.10.1 표에 우선순위 ID(1~∞) 명시 + 사유 (왜 그 위치인지)
2. §25.10.2 interaction matrix에 row + column 추가 + co-fire 의미 명시
3. ADR 신설 (우선순위 결정 사유)
4. §22.4 ripple-map에 §25.10 → 신규 PPC test row + §13.2 ppc_last_check field 추가 박제
5. §25.10.3 ordering executor의 `ordering` 리스트에 추가 — **단, list 박제는 금지 (E29). `GATE_PRIORITY_ORDER: tuple[str, ...] = (...)` immortal Python tuple로 module scope 박제 의무 (mutable list/dict로 박제 시 build fail via S33)**
6. 우선순위·matrix 미박제 PR → `validate_ppc_ordering.py` (S33) 거부

#### §25.10.5 Python Hardcode invariants (E29 신설 — 사용자 새 절대 기준 m 박제)

> **시니어 아키텍트 30년차 관점 (E29)**: §25.10.3 ordering executor가 결정성의 *가장 민감한 단일 지점*. ordering 리스트가 LLM에 의해 임의 재정렬될 수 있는 mutable container면, root_attribution이 *비결정성*이 되어 §25.10 전체 무효. Python `tuple` immortal만이 결정성 보장.

| 항목 | Python stdlib 강제 | 검증 |
|---|---|---|
| `GATE_PRIORITY_ORDER` | module scope `GATE_PRIORITY_ORDER: tuple[str, ...] = ("PPC-1", "PPC-3", "PPC-2", "PPC-4", "PPC-6", "PPC-5", "PPC-7")`. list·dict·sorted() 사용 시 PR 거부 | `validate_ppc_ordering.py` + `validate_python_hardcode.py` (S33) AST literal scan |
| Iteration | `for gate in GATE_PRIORITY_ORDER:` — sorted/reversed/random 0건 | AST scan |
| `fired` list 구성 | tuple traversal 순서 그대로 append. dict iteration 0건 (Python 3.7+ insertion order이지만 *명시적* tuple 사용 강제) | AST scan |
| Root attribution | `root = fired[0]` (tuple sequential traversal의 첫 fail) — LLM "highest priority 추정" 0건 | §15.3 row 31 idempotent test |
| co_failures | `co_failures = fired[1:]` 결정론 슬라이스 — LLM "remaining failures" 임의 reorder 0건 | §15.3 row 31 |
| audit emit | `emit_audit("ppc-check", root_attribution=root, co_failures=co_failures, ordering_applied=list(GATE_PRIORITY_ORDER))` — `ordering_applied`는 tuple → list cast (audit JSON 호환) but tuple 자체는 mutate 0건 | §13.2.1 schema |
| `gate_check()` advisory seam | LLM advisory 부분이 `sys.exit(2)`·`raise PPCFailure` 발화 0건. `emit_audit("llm-advisory-fail-no-block", …)` + `increment_audit_counter(...)`로만 효과 발현 (§22.5.6) | §15.3 row 45 (advisory seam test) |

> **★ 제1 목적 연결**: 동시 발화 시 root attribution 결정성이 V-1~V-10 침범 *원인 진단* 정확도 — 디버깅·forensic 비용 최소화.
>
> **Local-Execution Invariant**: ordering은 §3.3 sub-routine C 정적 코드 + §25.10.1 표.
>
> **SOT/RLM Preservation**: ordering 변경은 ADR + §25.10 + §13.2 동기 갱신 — 단일 쓰기 보존.

#### §25.10.6 E30 Failure-Path Hardening Co-Fire Matrix (사용자 메타 원칙 n 박제 — D-01~D-10)

> **시니어 아키텍트 30년차 관점 (E30)**: §25.10.2 co-fire interaction matrix는 PPC-1~7 7개 gate에 대한 cross-fire 관계를 박제. E30 hardening 추가 게이트 (translator-liveness·queue-lock·intra-step-consistency·llm-advisory-reset·exception-path·token-count·wal-replay·parent-adr-drift)는 *PPC-1·6·7과 다층 cross-fire 관계*를 가질 수 있다. 본 §25.10.6이 E30 augmented co-fire 박제.

##### §25.10.6.1 E30 게이트의 PPC ordering 위치

| E30 게이트 | PPC mapping | Co-fire 우선순위 |
|---|---|---|
| `glossary_term_intra_step_inconsistency` (E30-C / P7.8) | PPC-1 augmented sub-gate (intra-step glossary consistency) — TP-16 enactment | PPC-1 root attribution (terminology은 V-N 신성성 부속) |
| `wal_idempotent_replay` (E30-G / P7.9) | PPC-2 sub-gate (SOT 단독 쓰기 - state hash mismatch는 silent multi-writer 의심) | PPC-2 root attribution |
| `parent_adr_format_drift` (E30-H / P7.10) | PPC-1 sub-gate (DNA inheritance — parent 결정 verbatim 보존이 ★ 신성성과 동위) | PPC-1 root attribution |
| `parallel_mode_token_count_method` (E30-F / P7.11) | PPC-3 sub-gate (anchor ② local-execution + E29 stdlib whitelist 정합) | PPC-3 root attribution (외부 API call은 anchor 침범) |
| `exception_path_korean_scan` (E30-E / P7.12) | PPC-6 sub-gate (English-only scope expansion) | PPC-6 root attribution |
| `llm_advisory_reset_command_handler` (E30-D / P7.13) | non-PPC (operational gate — Autopilot Mode resume) | n/a (Soft-block class) |
| `translator_liveness_probe` (E30-A / P7.14) | non-PPC (observability + audit trigger) | n/a (Soft-emit class) |
| `retranslation_queue_lock_violation` (E30-B / P7.7) | PPC-2 sub-gate (multi-writer race detection) | PPC-2 root attribution |

##### §25.10.6.2 E30 augmented co-fire 의미

| Co-fire 시나리오 | 의미 + 우선조치 |
|---|---|
| PPC-1 (★ 신성성) + glossary_term_intra_step_inconsistency | "★ 침범 + intra-step terminology 분산 — translator skill 자체 결함 의심 (단일 step에서 동의어 분산은 prompt drift 신호)" |
| PPC-2 (SOT 단독 쓰기) + wal_idempotent_replay 차단 | "SOT 변경 + state hash mismatch — orchestrator 외 writer 의심 (lane_isolation hook 우회 가능성 검증)" |
| PPC-1 (★ 신성성) + parent_adr_format_drift | "★ 침범 + parent ADR 변형 — DNA inheritance 침범 (S0-prereq-D 우회 PR 의심)" |
| PPC-3 (anchor) + parallel_mode_token_count_method | "anchor + 외부 API 의존 — anchor ② local-execution 직접 위반 (token API 호출 path 정적 분석 즉시 차단)" |
| PPC-6 (English-only) + exception_path_korean_scan | "한국어 누설 + exception path — narration construction 우회 시도 의심 (R15 augmented scope 의무)" |
| PPC-2 (SOT 단독 쓰기) + retranslation_queue_lock_violation | "SOT 변경 + queue lock 미획득 — multi-writer race 또는 orchestrator 외 writer 직접 의심" |

##### §25.10.6.3 Ordering executor augmented (§3.3 sub-routine C)

```python
def ppc_self_check(step, phase):
    """E17 ordering + E30 augmented sub-gate evaluation. Root attribution = highest-priority failed gate."""
    ordering = ["PPC-1", "PPC-3", "PPC-2", "PPC-4", "PPC-6", "PPC-5", "PPC-7"]   # §25.10.1
    fired = []
    for gate in ordering:
        if not gate_check(gate, step, phase):
            fired.append(gate)
    # E30 augmented sub-gate co-fire detection (recorded as `e30_co_fires[]`, not separate ordering)
    e30_co_fires = []
    if not intra_step_glossary_consistency_pass(step):              # E30-C → PPC-1 sub-gate
        e30_co_fires.append("E30-C-intra-step-glossary")
    if not wal_idempotent_replay_pass(step):                         # E30-G → PPC-2 sub-gate
        e30_co_fires.append("E30-G-wal-replay")
    if not parent_adr_transcription_pass():                          # E30-H → PPC-1 sub-gate
        e30_co_fires.append("E30-H-parent-adr-drift")
    # ... (other E30 sub-gates)
    if fired or e30_co_fires:
        root = fired[0] if fired else map_e30_to_ppc(e30_co_fires[0])
        co_failures = fired[1:]
        emit_audit("ppc-check",
                   phase=phase, root_attribution=root, co_failures=co_failures,
                   e30_co_fires=e30_co_fires, step=step.id, ordering_applied=ordering)
        raise PPCFailure(root=root, co_failures=co_failures, e30_co_fires=e30_co_fires)
```

#### §25.10.6.4 Python Hardcode invariants (E29·E30 통합)

| 항목 | 강제 | 검증 |
|---|---|---|
| E30 augmented sub-gate evaluation 순서 | `intra_step_glossary_consistency_pass`·`wal_idempotent_replay_pass`·`parent_adr_transcription_pass` 함수는 deterministic Python — LLM "looks ok" judgment 0건 | S33 AST scan |
| `e30_co_fires[]` 박제 | tuple traversal 또는 deterministic enumeration — dict iteration 0건 | S33 AST scan |
| `map_e30_to_ppc` mapping | frozenset literal 또는 MappingProxyType — runtime mutation 0건 | S33 AST literal scan |
| audit emit | E30 sub-gate co-fire 시 `e30_co_fires` field 명시 — `ppc-check` audit schema (§13.2.1) 정합 | §15.3 row 31 augmented |

> **★ 제1 목적 연결**: E30 augmented sub-gate가 PPC-1·2·6의 *granularity 강화* — silent failure surface 차단.

#### §25.10.7 E31 Anchor-Priority + Cross-Round Adversarial Continuum Co-Fire Matrix (사용자 메타 원칙 o 박제 — 8차 박제 / 5차 적대적 성찰 통합)

> **시니어 아키텍트 30년차 관점 (E31)**: §25.10.6 E30 augmented co-fire matrix는 *failure-path hardening 게이트*에 한정. E31은 *meta-structure integrity* (anchor 우선순위·V-N 거버넌스·Cross-Round drift)를 다루며 PPC-1·3과 다층 cross-fire 관계. 본 §25.10.7이 E31 augmented co-fire 박제.

##### §25.10.7.1 E31 게이트의 PPC ordering 위치

| E31 게이트 | PPC mapping | Co-fire 우선순위 |
|---|---|---|
| `anchor_priority_violation` (E31-A / P7.21) | PPC-3 sub-gate (anchor ①~⑧ 정합 — 우선순위 매트릭스 위반) | PPC-3 root attribution |
| `vn_governance_violation` (E31-B / P7.20) | PPC-1 sub-gate (V-N 신성성 — V-N 변경의 verbatim 100% 보장) | PPC-1 root attribution |
| `phase0_outage_threshold_breach` (E31-C / P7.22) | non-PPC (operational gate — Phase 3 trigger) | n/a (Soft-block class) |
| `cross_ref_matrix_completeness` (E31-D / P7.23) | PPC-1 sub-gate (anchor 7 역추적 가능성 — silent regression 차단) | PPC-1 root attribution |
| `anchor8_invocation_protocol_violation` (E31-E·H / P7.25) | PPC-3 sub-gate (anchor 8 거버넌스 — 자의 호출 차단) | PPC-3 root attribution |
| `appendix_size_threshold_breach` (E31-G / P7.24) | non-PPC (operational gate — RLM rolling trigger) | n/a (Soft-emit then Hard at 75%) |
| `appendix_rlm_rolling_violation` (E31-I / P7.26) | PPC-5 sub-gate (RLM 패턴 절대 유지 — 부록 RLM 본질 적용) | PPC-5 root attribution |
| `sc63_phase_violation` (E31-F / P7.27) | non-PPC (measurement gate — Phase-dependent SC-6.3) | n/a (Soft-block class) |

##### §25.10.7.2 E31 augmented co-fire 의미

| Co-fire 시나리오 | 의미 + 우선조치 |
|---|---|
| PPC-3 (anchor) + anchor_priority_violation | "anchor 우선순위 매트릭스 침범 — anchor 6 vs anchor 8 충돌이 anchor ① 직접 호출 미수행으로 silent 결정 (validate_anchor_priority.py AST scan 즉시)" |
| PPC-1 (★ 신성성) + vn_governance_violation | "★ 침범 + V-N 변경 자기 검증 FAIL — V-N 신성성 silent drift 의심 (auto-rollback 미발동 path 검증)" |
| PPC-1 (★ 신성성) + cross_ref_matrix_completeness | "★ 침범 + Appendix A.1·B.1 매트릭스 갱신 보류 — 신규 박제가 cross-ref 부재 (anchor 7 정합 위반 → silent regression)" |
| PPC-3 (anchor) + anchor8_invocation_protocol_violation | "anchor 위반 + anchor 8 5단계 protocol 누락 — 자의 본문 박제 의심 (audit `anchor8_invocation_log` 검증)" |
| PPC-5 (RLM) + appendix_rlm_rolling_violation | "RLM cross-contamination + 부록 3-tier 정책 위반 — 5+ round 전 반영 로그가 active layer 잔존 (archive 미분리)" |
| PPC-1 + anchor_priority_violation + cross_ref_matrix_completeness | "★ 침범 + anchor 충돌 + 매트릭스 stale 3중 — 8차 박제 정합 검증 부재 (cross-round regression 직접 의심)" |

##### §25.10.7.3 Ordering executor augmented (E29·E30·E31 통합)

```python
def ppc_self_check(step, phase):
    """E17 + E30 + E31 augmented. Root attribution = highest-priority failed gate."""
    ordering = ("PPC-1", "PPC-3", "PPC-2", "PPC-4", "PPC-6", "PPC-5", "PPC-7")  # §25.10.1 — tuple immortal
    fired = []
    for gate in ordering:
        if not gate_check(gate, step, phase):
            fired.append(gate)
    # E30 augmented sub-gate co-fire detection
    e30_co_fires = []
    # ... (E30 sub-gates as in §25.10.6.3)
    # E31 augmented sub-gate co-fire detection
    e31_co_fires = []
    if not anchor_priority_pass():                                       # E31-A → PPC-3 sub-gate
        e31_co_fires.append("E31-A-anchor-priority")
    if not vn_governance_pass():                                         # E31-B → PPC-1 sub-gate
        e31_co_fires.append("E31-B-vn-governance")
    if not cross_ref_matrix_pass():                                      # E31-D → PPC-1 sub-gate
        e31_co_fires.append("E31-D-cross-ref-matrix")
    if not anchor8_invocation_protocol_pass():                           # E31-E·H → PPC-3 sub-gate
        e31_co_fires.append("E31-EH-anchor8-invocation")
    if not appendix_rlm_rolling_pass():                                  # E31-I → PPC-5 sub-gate
        e31_co_fires.append("E31-I-appendix-rlm-rolling")
    if fired or e30_co_fires or e31_co_fires:
        root = fired[0] if fired else map_e30_or_e31_to_ppc(
            e30_co_fires[0] if e30_co_fires else e31_co_fires[0]
        )
        co_failures = fired[1:]
        emit_audit("ppc-check",
                   phase=phase, root_attribution=root, co_failures=co_failures,
                   e30_co_fires=e30_co_fires, e31_co_fires=e31_co_fires,
                   step=step.id, ordering_applied=list(ordering))
        raise PPCFailure(root=root, co_failures=co_failures,
                         e30_co_fires=e30_co_fires, e31_co_fires=e31_co_fires)
```

#### §25.10.7.4 Python Hardcode invariants (E29·E30·E31 통합)

| 항목 | 강제 | 검증 |
|---|---|---|
| E31 augmented sub-gate evaluation 순서 | `anchor_priority_pass`·`vn_governance_pass`·`cross_ref_matrix_pass`·`anchor8_invocation_protocol_pass`·`appendix_rlm_rolling_pass` 함수는 deterministic Python — LLM judgment 0건 | S33 AST scan |
| `e31_co_fires[]` 박제 | tuple traversal 또는 deterministic enumeration | S33 AST scan |
| `map_e30_or_e31_to_ppc` mapping | frozenset literal 또는 MappingProxyType — runtime mutation 0건 | S33 AST literal scan |
| audit emit | E31 sub-gate co-fire 시 `e31_co_fires` field 명시 — `ppc-check` audit schema (§13.2.1) 정합 | §15.3 row 31·58·61 augmented |

> **★ 제1 목적 연결**: E31 augmented sub-gate가 PPC-1·3·5의 *meta-structure integrity 강화* — round 누적 silent regression 차단 + anchor 우선순위 자의 결정 차단 + V-N 신성성 atomic 보장.

---

## §26. 사용자 4축 + 추가 원칙 + 메타 원칙 ↔ 본 파일 메커니즘 매핑 (final cross-reference)

| 사용자 기준 | 본 파일 발현 메커니즘 | 검증 |
|---|---|---|
| **(a) 철학·목적·핵심 보존** | §0.1 immortal 표 / §25 PPC-1~7 / §18 ADR append-only / 모든 섹션 trailing "★ 제1 목적 연결" / E11 lock | §15.3 row 18 + audit |
| **(b) 단일 SOT + 수십 에이전트 동시 작동 데이터 불일치 0건** | §13.4 immortal rules / §13.5 5 메커니즘 (Agent ID / Lane Registry / WAL / CAS / Lane Isolation) / §23 sequence / E10 lock | §15.3 row 11·12·13·14·15·21 + audit |
| **(c) RLM 패턴 절대 유지** | §14 Dual-Layer L1+L2 / §24 operational reference / PPC-5 / E9 lock | §15.3 row 16·17 + audit |
| **(d) 품질·질적 수준 절대 기준** | §12 Fallback T1~T4 (속도 무시) / §19.6 Quality-Extended Mode / §15 TDD red-before-green / E12 lock | §15.3 row 19·20 + audit |
| **추가 원칙 1) 모든 과정 영어** | §16.1 surface 매트릭스 / §16.2 5-channel whitelist / §3.2 R15 / §6.2 `english_only_violation` hook / §25 PPC-6 / E13 lock + ADR-21 | §15.3 row 22·28 + audit `english-only-violation` event count = 0 in nominal runs |
| **추가 원칙 2) 단계마다 한국어 번역 서브에이전트** | §9.1 7-step protocol (step 0 freeze + step 4 Step exit gate) / §9.4 per_step_translation_pair_check / §9.5 frozen invariant / §9.6 TP-1~10 SoT / §9.7 ko-pair helper / §3.2 R8 강화 + R16 / §6.2 `translation_pair_missing` + `ko_pair_helper_invocation_check` hook / §13.2 `translation_pairs` schema / §10.1 swarm absorb (§9.7 reference) / §11.4 invariant I-4 (§9.7 reference) / §25 PPC-7 / E14·E14b·E20·E23 lock + ADR-22·23·29·32 | §15.3 row 23·24·25·26·27·34·37 + `state.yaml.translation_pairs` coverage = 100% per Step + audit |
| **추가 원칙 2-bis) 번역 도메인 운영 완결 (5차 박제)** | (a) translator-swarm decision: §9.6 TP-11 / §3.2 R18 / §3.3 sub-routine D parallel mode / §9.7.5 / §6.2 `translator_swarm_decision_violation`·`translation_subtask_orphaned` / §13.2 `translation_subtasks` schema / E24 lock + ADR-33 / (b) glossary versioning: §9.6 TP-12 / §3.2 R19 / §6.2 `glossary_change_invalidate` / §13.2 `glossary_version`·`retranslation_queue` / E25 lock + ADR-34 / (c) semantic verifier: §9.6 TP-13 / §3.2 R20 / §9.8 신설 / §6.2 `semantic_score_below_threshold` / §13.2 `semantic_score` / §25.2 PPC-1 augmented (measurable) / E26 lock + ADR-35 / (d) skill entry: §9.6 TP-14 (E27 portion) / §16.1 surface row / §6.2 `translator_skill_bypass` / S35 placeholder / E27 lock + ADR-36 / (e) operator commands: §9.6 TP-14 (E28 portion) / §16.1 surface row / §6.2 `translator_command_race` / S36 placeholder / E28 lock + ADR-37 | §15.3 row 38·39·40·41 + `state.yaml.translation_subtasks` coverage = 100% per Step + every artifact `semantic_score.combined_pass = true` + `glossary_version_at_translation == current` + `retranslation_queue == []` at Step exit + audit |
| **메타 원칙 g) CCP-1 의도 결정성 박제** | §13.2.1 `change-intent` schema / §13.5.3 WAL augment / §6.2 `change_intent_missing` hook / §25.2 PPC-1 augmented / §3.2 R6 강화 / E15 lock + ADR-24 | §15.3 row 29 + audit `change-intent` record count == change_id count |
| **메타 원칙 h) CCP-2 영향 분석 매트릭스** | §22.4 ripple-map / §3.2 R17 / §6.2 `cross_section_ripple_lookup` hook / §13.5.3 WAL ripple-lookup integration / E16 lock + ADR-25 | §15.3 row 30 + audit `cross-section-ripple-lookup` `missing[] == []` for all PRs |
| **메타 원칙 i) CCP-3 결합도·응집도** | §3.3 sub-routine 4 분해 (lifecycle/sot-write/ppc-check/translation-pairing) / §6.5 dispatcher priority / §9.6 TP SoT / §9.7 ko-pair helper / §25.10 PPC ordering + interaction matrix / E17·E18·E19·E20·E22·E23 lock + ADR-26·27·28·29·31·32 | §15.3 row 31·32·33·34·36·37 + audit `ppc-check.root_attribution` + `enforce-ko-pair-helper-exit` count |
| **메타 원칙 j) CCP-2 LLM 누설면 추적** | §22.5 / §13.2 ppc_last_check llm_advisory_* fields / §6.2 `llm_advisory_counter_review` hook / §25.9 LLM 평가 표 / E21 lock + ADR-30 | §15.3 row 35 + audit `llm-advisory-fail-no-block` cumulative < 5 per gate (or `llm-advisory-review-resolved` event present) |
| **메타 원칙 k) Agent-Team 품질 기반 선택** | §2.4-bis Q1~Q5 결정 트리 + §2.4-bis.2 절대 금지 / S17.15 validator / E22 lock + ADR-31 | §15.3 row 36 + every new agent/swarm ADR has Q1~Q5 rationale |
| **메타 원칙 m) Python Hardcode Mandate (사용자 새 절대 기준 — 6차 박제)** | §0.4-quad ↔ 본 파일 매핑 / §3.2 R21 / §3.3 sub-routine A·B·C·D Python invariant 헤더 / §6.5.6 dispatcher hardcode / §9.6 TP-15 / §13.5.7 concurrency stdlib only / §22.4 ripple-map row 25·26 (E29 source) / §22.5.6 advisory seam separation / §25.6-bis·§25.6-ter `english_only_violation`·`translation_pair_missing` hook stdlib only / §25.10.5 ordering hardcode / §15.3 row 42·43·44·45 / S17.18 validate_python_hardcode + S29.14 + S33 / E29 lock + ADR-38·39 | §15.3 row 42·43·44·45 + audit `python-hardcode-violation` 0건 + `external-import-violation` 0건 + AST scan PASS at every PR + advisory seam runtime test (artificial all-fail advisory → overall PASS 100%) |
| **메타 원칙 n) Failure-Path & SOT-Race Hardening (사용자 새 절대 기준 — 7차 박제)** | §0.4-pent ↔ 본 파일 매핑 / §3.2 R8·R15·R18·R19 augmented + R22·R23 신설 / §3.3 sub-routine D (`translator_liveness_check` + `partial_failure_recovery` + `intra_step_glossary_consistency_check` + `token_count` byte-based + `drain_retranslation_queue` with flock) / §6.2 hooks 8 신규 (P7.7~P7.14) / §6.5.6 PHM invariants 7 augmented row / §9.6 TP-16 신설 / §9.7.5-bis (partial recovery) + §9.7.5-ter (intra-step consistency) / §12.1 T2-bis + T3-bis / §12.3 9 신규 fixed messages / §13.2 schema 4 신규 fields (llm_advisory_review_reset_ts·intra_step_consistency_check·parent_adr_transcription_status·active_agent_step_entry_cleanup_count) + audit `state_hash_before/after` / §13.5.1 step-entry cleanup augmented / §13.5.8 retranslation_queue.lock 신설 / §18.3.1 parent ADR transcription protocol 신설 / §21.1 S0-prereq-D + S17.19~S17.26 + S29.15~S29.22 / §22.5.7 halt-resume protocol 신설 / §23.3 augmented + §23.4 신설 / §25.2 PPC-1 augmented (intra-step glossary) / §25.6-bis PPC-6 강화 (exception path scope) / §25.10.6 E30 co-fire matrix 신설 / §15.3 row 46~56 11 신규 test / S33 8 신규 validators / E30 lock + ADR-40~46 7 신규 | §15.3 row 46·47·48·49·50·51·52·53·54·55·56 + audit `translator-liveness-timeout`·`queue-lock-acquired`·`glossary-term-intra-step-inconsistency`·`llm-advisory-review-resolved`·`exception-path-korean-leak`·`token-count-method-violation`·`wal-replay-hash-mismatch`·`parent-adr-transcription-complete` 0건 (each violation은 hook exit 2 + T4 fixed message) + 100-iteration race injection chaos test (E30-B) + cross-platform consistency fixture (E30-F) |

> **사용자 4축 (a)·(b)·(c)·(d) + 추가 원칙 1·2·2-bis(5차 박제) + 메타 원칙 g·h·i·j·k·l·m·n(7차 박제) 모두 그대로 보존·발현** — 메타 원칙 8건은 *위에 얹는 표면 게이트*로 통합. SOT 단일 쓰기 + RLM dual-layer + 철학 보존 + 품질 절대 기준 + 영어 운용 + 한-영 쌍 + **번역 도메인 운영 완결(swarm decision·glossary versioning·semantic verifier·skill·command)** + **Python Hardcode Mandate(결정론 24항목 stdlib only + LLM advisory seam separation)** + **Failure-Path & SOT-Race Hardening(translator liveness·queue.lock·intra-step glossary consistency·LLM advisory reset·exception path scope·byte-based token_count·WAL idempotent replay·parent ADR transcription)** *모두 침범 0건*. CCP 3원칙은 *런타임 강제 게이트*로 발현. PPC-1 신성성은 5차 박제로 **명목 → 측정 가능 invariant**로 환원 (E26 — semantic verifier) + 7차 박제로 *intra-step terminology consistency*까지 측정 가능 invariant 확장 (E30-C — TP-16). 6차 박제(E29)로 결정론 구현 자체가 *Python stdlib hardcode + immortal data structure*로 박제되어 LLM 휴리스틱 우회 0건 강제. 7차 박제(E30)로 *failure path와 SOT race*가 silent corruption을 유발할 모든 가능성 사전 차단 — 적대적 결함 탐지 10건(D-01~D-10)이 모두 외과적 hardening으로 흡수.

---

## §27. Approval Gate

- **구현 의도(1문장)**: 사용자 승인 시 본 코딩 청사진 §21 build sequence (S0-prereq-A·B·C·**D** → S0-pip → S0 → S4–S33 + S35·S36 placeholder) — E13~E30 18 lock 박제 포함 (English-Only · Per-Step Translation · Translator Source · Change-Intent Gate · Cross-Section Dependency Matrix · PPC Gate Ordering · Orchestrator Decomposition · Dispatcher Branch Priority · Translation Pairing SoT · LLM Advisory Tracking · Agent-Team Decision Tree · Ko-Pair Helper · Translator-Swarm Decision · Glossary Versioning · Semantic Preservation Verifier (PPC-1 measurable) · Translator Skill Entry (placeholder) · Translator Operator Commands (placeholder) · **Python Hardcode Mandate (사용자 새 절대 기준 m — 6차 박제: 결정론 24 항목 stdlib only + 5 immortal data structure + LLM advisory seam separation)** · **Failure-Path & SOT-Race Hardening (사용자 새 절대 기준 n — 7차 박제: D-01~D-10 외과적 보강 — translator liveness probe 90s + T2 escape max 2 retries + retranslation_queue.lock fcntl.flock + intra-step glossary term consistency check (TP-16) + LLM advisory reset slash command + halt-resume protocol §23.4 + exception path English-only scope 확장 + token_count byte-based hardcode + WAL state_hash idempotent replay + parent ADR-01~08 verbatim transcription)**) — TDD red-green-refactor + PPC-1~7 self-check (PPC-1 augmented with change_intent + semantic measurable + intra-step glossary consistency + §25.10 ordering 적용 (`GATE_PRIORITY_ORDER` tuple immortal); PPC-7 augmented with glossary_versioned + subtask coverage + swarm decision) + RLM dual-layer init + concurrency 5 메커니즘 (Python stdlib uuid·hashlib·pathlib·os.replace·fcntl) + retranslation_queue.lock fcntl 6번째 메커니즘 + §22.4 cross-section ripple-map (`RIPPLE_MATRIX` MappingProxyType) + §22.5 LLM advisory tracking (E21 + E29 seam separation + E30-D reset mechanism) + §3.3 4 sub-routine (Python invariant 헤더 + D parallel mode + queue drain with flock + semantic gate + liveness probe + intra-step consistency check) + §6.5 dispatcher priority (P0~P9 + 5차 박제 P7.1~P7.6 + 7차 박제 P7.7~P7.14, `DISPATCHER_PRIORITY` tuple immortal) + §9.6 TP-1~16 SoT (`TP_TABLE` MappingProxyType) + §9.7 ko-pair helper (parallel mode 격상 + partial failure recovery + intra-step consistency) + §9.8 semantic_preservation_verify (안2 LLM-as-judge + 안3 deterministic term recall, seam 분리) + S17.18~S17.26 (validate_python_hardcode + 8 신규 E30 validators) + S29.14·15·16·17·18·19·20·21·22 + S33 활성으로 `~/QAConsulting/`에 실제 빌드.
- **영향 파일 (다음 턴 — 빌드 실행)**:
  - **Created (new)** under `${BUILD_HOME} = ~/QAConsulting/`: ~70+ files (4 leaf agents + 3 parent copies (translator 포함 — E14b) + 16 hook scripts (incl. E13·E14: english_only_violation, translation_pair_missing, per_step_translation_pair_check + E15: change_intent_missing + E16: cross_section_ripple_lookup + E18: orchestrator_decomposition_guard + E19: dispatcher_priority_validator + E20: translation_pairing_sot_drift + E21: llm_advisory_counter_review + E22: agent_team_decision_validator + E23: ko_pair_helper_invocation_check) + 3 slash + 2 skills + SOT 5 files (translation_pairs schema + augmented ppc_last_check) + 2 RLM dirs + 3 docs + 모든 Step 산출물별 `*.ko.md` 쌍 + tests (E13~E23 신규 17+ test files) + outputs).
  - **Read (parent, frozen-copy source)**: `/Users/alani/.../AgenticWorkflow-main/.claude/{agents/translator.md,hooks/scripts,skills}/*` + `translations/glossary.yaml` (E14b realpath copy at S4·S6).
  - **Parent repo modifications**: 0 (anchor: parent stays unchanged).
- **위험 지점**:
  - **R-α**: TDD per-file + PPC-1~7 + concurrency 5 메커니즘 + per-step translator N배 호출 + 4 sub-routine (E18) + 16+ hook scripts 동시 빌드 시 시간 대량 소요 — 사용자 4축 (d) 정합 (속도 무시·품질 절대). Quality-Extended Mode (E12)가 흡수.
  - **R-β**: E6 user-confirmed swarm collapse + 60s timeout이 unattended runs에서 T4 abstain 자동 escalation. 의도된 동작.
  - **R-γ**: F2 dry-run에서 기존 `~/QAConsulting/`잔존 발견 시 archive 후 진행. archive 정책은 `${HOME}/QAConsulting-archived-<ts>/`.
  - **R-δ**: pytest + pytest-cov 인스톨이 anchor ② safe — 로컬 PyPI 인스톨만 (1회).
  - **R-ε**: agent-factory + fork-manager 빌드(E2 변경) 실패 시 4 leaf agent + 4 fork lifecycle 자체가 빌드 불가 — 본 skill 자체의 TDD가 우선 PASS 의무.
  - **R-ζ (E13)**: `english_only_violation` hook이 legacy 한국어 사용자 입력 false positive 차단 위험 — §16.2 화이트리스트로 mitigation.
  - **R-η (E14)**: `frozen_sha256` 영어 원본 사후 수정 차단 — 의도된 동작 (V-5/6/7 신성성).
  - **R-θ (E14)**: per-step translator N배 호출 → audit `translator-invoke` event 폭증. log rotation + Quality-Extended 정합.
  - **R-ι (E14b)**: parent `translator.md` 또는 `glossary.yaml` 부재 시 S4·S6 실패. F2 dry-run pre-flight 검증.
  - **R-κ (E15 신규)**: `change_intent_missing` hook이 *모든 commit*을 require — orchestrator는 자동 emit, 사용자 자연어 commit 시 빌드 안내 메시지 박제 의무. 의도된 동작 (CCP-1 spirit).
  - **R-λ (E16 신규)**: `§22.4` ripple-matrix가 신규 섹션 추가 시 stale 가능 — nightly stale detection + ADR update protocol에 §22.4 동기 갱신 의무. 매트릭스 자체 변경 시 §15.3 row 30 검증.
  - **R-μ (E17 신규)**: PPC partial-order가 *향후 PPC-8 추가* 시 위치 결정 필요 — §25.10.4 신규 PPC protocol 박제. 사용자 단언 또는 ADR 의무.
  - **R-ν (E18 신규)**: `orchestrator_loop` god-object 회귀가 micro-edit (single-line addition)으로 누락 검출될 위험 — S17.14 AST 분석 + §15.3 row 32. 신규 sub-routine 추가 시 ADR-27 supersede 또는 신설 의무.
  - **R-ξ (E19 신규)**: `q1_dispatcher` short-circuit으로 *후속 violation* skip → audit `short_circuit_skipped[]` 박제. weekly review 의무 — silent miss 0건.
  - **R-ο (E20 신규)**: `§9.6` SoT 변경 시 9 reference 사이트 sync 누락 위험 — §22.4 ripple-map의 §9.6 row가 9개 모두 enumerate. translation_pairing_sot_drift validator (S17.13)가 PR-time 검증.
  - **R-π (E21 신규)**: LLM advisory threshold N=5가 사용자 워크플로우 패턴에 따라 적정값 변동 — 사용자 단언 시 변경 가능 (E21 lock re-open trigger). 초기 운영 후 6mo 데이터 기반 재평가 권장.
  - **R-ρ (E22 신규)**: §2.4-bis decision tree가 사용자 *직관*과 충돌 가능 (예: "이건 swarm이 빠르고 좋아 보임") — Q1~Q5는 *품질 기반 사유*만 허용. 사유 미명시 PR 거부.
  - **R-σ (E23 신규)**: `§9.7` 단일 helper 도입이 *호출 site 분산 → 호출 site 통합*으로 결합 형태 변화 — §9.7.4 신규 absorption path protocol에 따라 신규 caller는 ADR 의무.
  - **R-τ (E24 신규 — 5차 박제)**: artifact_count·cumulative_size_tokens 임계(4·30000)는 child build 운영 패턴 의존 — 운영 6mo 후 재평가; n_lanes G-4 ceiling 8은 macOS Apple Silicon 단일 머신 동시 lane 가능성 의존 (NFR-9 가-1). 임계 변경 시 ADR-33 supersede.
  - **R-υ (E25 신규 — 5차 박제)**: glossary 변경 시 모든 prior pair stale 마킹 → `retranslation_queue` 폭증 가능 — 대규모 glossary refactor는 사용자 단언 후 batch 모드(Quality-Extended)로 처리. queue drain ordering이 step in_progress와 race 가능 — sub-routine D 진입 전 drain 단일 thread (atomic).
  - **R-φ (E26 신규 — 5차 박제 — 최대 우선순위 risk)**: `@semantic-judge` LLM 비결정성이 PPC-1과 *동일한 surface*에서 충돌 — N=3 median + variance > 1 advisory tracking으로 mitigation. variance 누적이 §22.5 threshold(N=5)에 도달하면 next Step entry 차단. judge prompt §9.8.3은 immortal — 변경 시 ADR-35 supersede 의무. term_recall 0.95 임계는 glossary 충실성 의존 (glossary 빈약 시 false negative 위험) — glossary 갱신 cadence 의무.
  - **R-χ (E27 신규 — 5차 박제 placeholder)**: skill 본 구현은 child build S35 — 그 전까지 외부 ad-hoc 번역 entry는 §9.7 helper 직접 호출만. placeholder banner 박제로 S35 미완료 사용 차단.
  - **R-ψ (E28 신규 — 5차 박제 placeholder)**: command 본 구현은 child build S36 — 그 전까지 운영자 재번역은 orchestrator 재실행으로 처리. placeholder banner 박제로 S36 미완료 사용 차단. command가 SOT write 권한을 *우회*하는 회귀 위험은 placeholder phase에서는 0건 (frontmatter만 존재).
  - **R-ω (E29 신규 — 6차 박제 — Python Hardcode Mandate)**: (a) Python stdlib 의존(uuid·hashlib·pathlib·os.replace·json·yaml·re·dataclasses·enum·typing·statistics·fcntl)이 *그 자체로* 결정성·idempotency·cross-platform 호환성을 100% 보장하지 않음 — UTF-8 encoding 명시 누락·`shutil.move` 사용·`Path` 미정규화·dict iteration order 의존 등 *Python 자체의 엣지케이스* (mitigation: §15.3 row 42·43·44 9 test rows + cross-platform CI matrix + AST scan via S33). (b) spec drift — TP-N 임계 변경 시 Python tuple/MappingProxyType 데이터 구조 미갱신으로 *spec과 코드 분기* (mitigation: §22.4 ripple-map row 25·26 (E29 source) + §9.6.3 policy change protocol + ADR-38 supersession 의무). (c) 외부 라이브러리 silent import — `requests`·`pandas` 등이 hook script에 추가되면 anchor ② 외부 송출 위험 + 결정성 손실 (mitigation: S33 stdlib whitelist AST scan + `output_secret_filter` PostToolUse). (d) immortal data structure 회귀 — `GATE_PRIORITY_ORDER`·`DISPATCHER_PRIORITY`·`TP_TABLE`·`RIPPLE_MATRIX`·`HANGUL_RANGE`가 list/dict mutable로 변경되면 LLM이 임의 재정렬 가능 (mitigation: §15.3 row 42 AST literal verification + §25.10.5 enforcement + ADR-38 supersession). (e) advisory seam 침범 — LLM advisory가 결정론 함수 안에서 `sys.exit(2)` 발화 시 결정론 PASS면에도 block 발생 (mitigation: §15.3 row 45 artificial all-fail advisory test + §22.5.6 + ADR-39). (f) hook script 23 branch single dispatcher 디스커버리 비용 증가 (mitigation: §6.5 우선순위 hardcode + §6.4 ≥60 unit test). 본 lock(E29)은 *명시적 강화*이며 신규 의무 도입 0건 — 기박제 §21·§15·§6·§9의 Python 강제 패턴을 *명시화·정적분석화*하여 spec drift 차단.
  - **R-Ω (E30 신규 — 7차 박제 — Failure-Path & SOT-Race Hardening — 사용자 메타 원칙 n)**: (a) Translator liveness probe 90s timeout이 child build 운영 패턴(translator skill의 처리 시간 분포)에 따라 false positive 위험 — 큰 artifact 처리 시간이 90s 초과 가능 (mitigation: 운영 6mo 후 timeout 적정성 재평가 + assertion 시 변경 가능 + Quality-Extended Mode가 무한 대기 가능). (b) `partial_failure_recovery` max 2 retries는 translator skill 결함이 *지속적*인 경우 (예: translator skill 자체 코드 버그) 모든 retry 실패 → 모든 artifact T4 발생 (mitigation: T4 발생 시 root cause는 translator skill 자체 — child build 시점에 skill TDD 의무 + S35 placeholder 단계에서 skill 본 구현 의무 박제). (c) `retranslation_queue.lock` fcntl.flock의 5s timeout이 빈번 contention 환경에서 과부하 (mitigation: 3 retry 후 T4 + audit cumulative `queue-lock-contention` count 모니터링; nightly cron으로 lock contention 빈도 보고). (d) `intra_step_glossary_consistency_check` T3 single-translator retry가 *parallel throughput 손실* — 사용자 4축 (d) 정합 (속도 무시·품질 절대); Quality-Extended Mode가 흡수. T3 retry 후 T4 발생 빈도가 높으면 glossary 자체에 `aliases` field 보강 필요. (e) `/reset-llm-advisory-threshold` slash command가 *user 미응답*시 session 영구 정지 가능 — Autopilot Mode 정합 위험 (mitigation: nightly cron에서 `assertions.jsonl` reminder record 자동 박제 + ADR-43 future enhancement). (f) `exception_path_korean_scan` AST scan + runtime tracing의 *false positive* 위험 — debug 메시지에 한국어 artifact 이름 fetch가 정당한 경우 차단 가능 (mitigation: 3 whitelist channel 명시 + `--whitelisted` annotation marker 추가 가능). (g) `token_count` byte-based가 *큰 한국어 코드포인트* artifact에서 English 가정과 분기 — 30000 bytes ≈ 6000 English tokens이지만 한국어는 6000 ÷ 3 ≈ 2000 tokens 가정에 가까움; mixed-language artifact에서 byte 임계가 적정한지 운영 6mo 후 재평가. (h) `parent_adr_format_drift` hook이 parent workflow.md ADR-01~08 변경을 즉시 감지 — child build 진행 중 parent 변경 시 build 전체 중단 (mitigation: parent ADR 변경 빈도 낮음 — workflow.md immortal 정합; 변경 시 S0-prereq-D re-run 1회). (i) `wal_idempotent_replay` hash mismatch 시 user manual recovery 의무 — Autopilot Mode 정합에서 *user wait*가 발생하지만 silent corruption보다 안전 (mitigation: §12.3 fixed-string 안내 + audit forensic trail). (j) §13.5.8 retranslation_queue.lock 신설로 §13.5의 5 메커니즘이 *6 메커니즘*으로 확장 — concurrency model 복잡도 약간 증가 (mitigation: §15.3 row 47 race injection 100-iteration test로 검증). (k) §22.5.7 halt-resume protocol이 *Autopilot Mode와 user-manual 양립*을 시도 — 운영 6mo 데이터 기반 user 부담 측정 후 ADR-43 enhancement 가능. 본 lock(E30)은 *failure-path 보강*이며 신규 의무 도입은 결함 보강에 한정 — 기박제 §3·§6·§9·§13·§22·§25 invariant 침범 0건; 적대적 결함 탐지 10건(D-01~D-10) 모두 외과적 hardening으로 흡수.
- **가정 사항**:
  - `~/QAConsulting/` 미존재 또는 archive 가능.
  - 부모 repo 다음 빌드 세션 동안 미이동 (E1 정합).
  - 사용자 "이대로 빌드하라" assertion 또는 `/build-prd` trigger.
  - E1–E30 31 lock 모두 유효 — 빌드 시작 전 override 의사 시 명시 의무.
  - **E26 안 선택 (5차 박제 default)**: 안2(LLM-as-judge) + 안3(glossary term recall) 결합. 사용자가 다른 안(안1 back-translation 또는 안1+2+3 trio) 선호 시 ADR-35 supersede 후 재박제 의무.
  - **E27·E28 placeholder (5차 박제)**: skill (S35) + command (S36) 본 구현은 child build sequence에서 수행. Phase 0 박제는 banner-only — 사용자가 full-form 박제 선호 시 명시 의무 (이 경우 5차 박제 분량 +500~700줄 추가 예상).
  - parent `.claude/agents/translator.md` + `translations/glossary.yaml` 빌드 시점 존재 (E14b 의존).
  - workflow.md L1074 prompt가 YAML/JSON 산출물에도 적용 가능 (English keys verbatim, 문자열 값만 번역 — §15.3 row 27 검증).
  - `chmod 0444` frozen 패턴이 macOS Apple Silicon 단일 머신에서 OS 레벨 강제 충분 (NFR-9 가-1 정합).
  - PPC partial-order (PPC-1 > PPC-3 > PPC-2 > PPC-4 > PPC-6 > PPC-5 > PPC-7)가 운영 6mo 동안 stable — 도메인 변경 시 ADR-26 supersede.
  - LLM advisory threshold N=5가 nightly cadence × small batch 적정 — 사용자 단언 시 변경.
  - `change-intent` record의 `motivation` 필드가 1문장 영어 (anchor ④ user 한국어 입력은 `user_input_ko` field로 paraphrase 분리 — E13 정합).
  - §22.4 ripple-map의 column·row가 본 파일 27 섹션 + 32 ADR 모두 cover (orphan 0건).
  - **(E29 신규 — 6차 박제)** Python stdlib 의존 set은 안정 (Python 3.10+ — uuid·hashlib·pathlib·os·json·yaml·re·dataclasses·enum·typing·statistics·fcntl). yaml은 PyYAML 로컬 인스톨 (parent와 동일 — anchor ② safe). 외부 라이브러리 추가 필요 시 ADR-38 supersession 의무.
  - **(E29 신규 — 6차 박제)** `validate_python_hardcode.py` (S33) AST scan은 Python `ast` module로 구현. AST node 식별 정확도 100% (Python source 파싱은 결정론).
  - **(E29 신규 — 6차 박제)** 5 immortal data structure(GATE_PRIORITY_ORDER·DISPATCHER_PRIORITY·TP_TABLE·RIPPLE_MATRIX·HANGUL_RANGE)는 Phase 0 빌드 시점부터 박제 — 신규 추가는 ADR-38 supersession + §15.3 row 42 fixture 갱신 의무.
  - **(E29 신규 — 6차 박제)** advisory seam separation은 결정론 PASS 시 advisory FAIL이 block 0건이라는 *런타임 invariant* — §15.3 row 45 artificial all-fail advisory test가 nightly cron으로 자동 검증.
  - **(E30 신규 — 7차 박제)** translator agent의 90s liveness probe timeout은 *macOS Apple Silicon 단일 머신* (NFR-9 가-1) 기준 typical translator skill 처리 시간(평균 30~60s for 5KB artifact) 기준 보수적 설정. 사용자 단언 시 변경 가능 (e.g., `assertions.jsonl` `translator_liveness_timeout_override: 180s`). 변경 시 ADR-40 supersede 의무.
  - **(E30 신규 — 7차 박제)** `partial_failure_recovery` max 2 retries는 *transient failure 회복 가정*. translator skill 자체 결함이 *지속적*인 경우 모든 retry 실패 — child build 시점에 translator skill TDD 의무 + S35 placeholder 단계의 본 구현이 retry 전략과 align 의무.
  - **(E30 신규 — 7차 박제)** `retranslation_queue.lock` 5s timeout은 *typical concurrent agent count*(5~10) 기준. 수십 에이전트 동시 작동 (사용자 4축 b)에서 contention 빈도 모니터링 필요 — nightly cron 보고 + 임계 조정 가능 (ADR-41 supersede).
  - **(E30 신규 — 7차 박제)** `intra_step_glossary_consistency_check`는 glossary `aliases` field 활용 — 현 glossary schema에 `aliases` 필드가 없으면 모든 동의어가 divergence로 판정될 위험 (false positive). S6 glossary copy 시점에 `aliases` field 보강 protocol 운영 권장 (translator skill 갱신 시 동의어 enumerate 의무).
  - **(E30 신규 — 7차 박제)** `/reset-llm-advisory-threshold` slash command는 *user explicit assertion 의무* — 자동 reset 0건. user 미응답 시 session 영구 정지 가능 (Autopilot Mode 위험). nightly cron reminder 박제로 mitigation; user 부담 측정 후 ADR-43 enhancement 가능.
  - **(E30 신규 — 7차 박제)** `exception_path_korean_scan`의 3 whitelist channel (state.yaml `user_input_ko` fetch · `outputs/fallback-messages.yaml` reference · `*.ko.md` write target)이 모든 정당한 한국어 fetch path를 cover — 신규 channel 필요 시 ADR 의무 + §16.2 화이트리스트 갱신.
  - **(E30 신규 — 7차 박제)** `token_count` byte-based가 *English-dominant artifact* 기준 — mixed-language artifact (English + 한국어 verbatim 블록)에서 byte 임계가 token 임계와 분기. 운영 6mo 후 재평가 권장.
  - **(E30 신규 — 7차 박제)** WAL `state_hash_before/after` 검증은 sha256(state.yaml content) 기준 — file size·mtime이 아닌 *content hash*. encoding은 명시 UTF-8 (E29 정합).
  - **(E30 신규 — 7차 박제)** Parent ADR-01~08 transcription은 S0-prereq-B에서 자동 — 사용자 수동 작업 0건. parent workflow.md 변경 빈도가 낮음 가정 (workflow.md immortal 정합); 변경 시 child re-build trigger.

**다음 단계 옵션**:
- **(α)** "이대로 빌드하라" → §21 build sequence 실제 실행 (다음 턴부터 자식 시스템 `~/QAConsulting/` 파일 생성, E13~E30 18 lock 박제 포함 — Python Hardcode Mandate + Failure-Path & SOT-Race Hardening 통합)
- **(β)** "추가 수정 — §__에 ___ 박제" → 본 파일 외과적 박제 후 빌드 진입
- **(γ)** "E__ override — ___로 변경" → 해당 lock 변경 후 ADR 업데이트 후 빌드 진입
- **(δ)** "권장 조치 R-N reject — 사유: ___" → 해당 권장 조치 박제 철회 + ADR 거부 박제 + 다른 16건만 빌드 진입

---

[작성자]: Claude Opus 4.7 (1M context) — **5차 적대적 성찰 박제 라운드 (2026-05-03 8차 — E31 박제: Cross-Round Adversarial Continuum + Anchor-Priority Hardening Layer (CRAC-APH) 신설 1 lock; ADR-47~55 9 ADR 신설; user-meta-principle o 추가; absolute-anchors-applied 9·10 추가 (anchor-priority-matrix-immortal + cross-round-adversarial-continuum); notation 10건 추가 (E31-CRAC-APH·anchor-priority-matrix·vn-governance·phase0-outage-sla·cross-ref-matrix-validator·anchor8-invocation-protocol·anchor8-criteria·sc63-phase-dependent·appendix-size-threshold·appendix-rlm-rolling); forbidden 9건 신설; decision-locks E31 row 추가; §0.4-hex 신설 (5차 적대적 성찰 결함 보강 ↔ 본 파일 매핑 — D-11~D-19 + 신규 invariant 9건); §1.3 본문 박제 (anchor priority matrix immortal MappingProxyType + ANCHOR8_INVOCATION_CRITERIA frozenset + 5-step invocation protocol + mutability invariant — anchor 8 재발동으로 anchor 7 한정 풀고 본문 박제 정당화); §3.2 R24~R30 7건 신설 + 헤더 R1~R23 → R1~R30 (V-N atomic re-mapping + anchor priority runtime invariant + Phase 0 outage SLA + anchor 8 5-step protocol + Appendix size threshold self-check + 5-criteria checklist runtime + Appendix RLM rolling); §13.2 schema 6 신규 fields (sc63_phase_thresholds_check·appendix_size_ratio_pct·appendix_rlm_layer_compliance + anchor_conflict_resolution_log·anchor8_invocation_log·vn_governance_state·phase0_outage_state·appendix_rlm_state) + fallback_status 8 신규 enum; §15.3 row 57~65 (9 신규 test — V-N atomic re-mapping·anchor priority immortal·Phase 0 outage SLA·cross-ref matrix completeness·anchor 8 5-step protocol·SC-6.3 phase-dependent·appendix size threshold·anchor 8 5-criteria frozenset·Appendix RLM rolling 3-tier); §17.x build steps S17.27~S17.34 (8 신규 hook validators) + S29.23~S29.30 (8 신규 implementation tests) + S0-prereq-E (4 immortal data structure + 5 schema 필드 init) + S33 row 갱신 (validate_anchor_priority + validate_vn_governance + validate_phase0_outage + validate_cross_ref_matrix + validate_anchor8_invocation + validate_sc63_phase_dependent + validate_appendix_size_threshold + validate_appendix_rlm_rolling 추가; 18 → 26 validators); §18.4 헤더 갱신 (38 → 47, E1~E30 → E1~E31) + ADR-47~55 9 ADR 신설; §20 헤더 갱신 (E1–E30 → E1–E31) + E31 row 신설 + lock count 25 → 26; §22.1 coverage row 9건 신설 (Anchor Priority Matrix Immortal + V-N Decomposition Governance + Phase 0 Outage SLA + Cross-Ref Matrix Completeness Validator + anchor 8 Invocation 5-Step Protocol + Phase-Dependent SC-6.3 Thresholds + Appendix Size Threshold Self-Check + Appendix RLM Rolling 3-Tier Policy + Cross-Round Adversarial Continuum Sub-Routine E); §22.2 first-break #47~#55 9건 신설; §22.4 ripple-map row 2건 신설 (§3.2 R24·R25·R26·R27·R28·R29·R30 + 8 신규 validators E31 sources); §22.5.8 신설 (Cross-Round Adversarial Continuum Tracking — adversarial-round-completed audit schema + drift detection protocol + Round-N+1 entry checklist sub-routine E executor); §25.10.7 신설 (E31 augmented co-fire matrix — E31 게이트의 PPC ordering 위치 + augmented co-fire 의미 + ordering executor augmented + Python Hardcode invariants 통합); §26 매핑 row 1건 신설 (메타 원칙 o) + 헤더 갱신 (7차 → 8차, 메타 원칙 8 → 9) — 총 1 lock 박제; 5차 적대적 성찰 22 공격(A 7+B 7+C 8) 결과 ★ 확정 훼손 2건(C5-3 V-N 재매핑 / C5-7 anchor 우선순위) + 가능 훼손 7건이 *모두 외과적 hardening invariant + hook + ADR + test row + ripple-map + PPC sub-gate + 의사코드 + immortal data structure로 흡수*되어 cross-round silent regression 가능성 사전 차단; anchor 8 메타 결함 (재발동 거버넌스 + 식별 기준 + ★ 우선순위 매트릭스 3 미완성)이 5단계 invocation protocol + 5-criteria frozenset + ANCHOR_PRIORITY_ORDER MappingProxyType immortal로 *결정성 SoT* 박제; CLAUDE.md의 RLM 패턴 본질이 §3.2 R30 + §14 augmented로 PRD 부록에 직접 내재; 본 lock(E31)은 E1~E30의 *cross-round adversarial defense + anchor priority hardening 보강*이며 신규 의무 도입은 5차 결함 보강에 한정 — 기박제 invariant 침범 0건). 이전 라운드: 사용자 새 절대 기준 박제 라운드 (2026-05-02 7차 — E30 박제: Failure-Path & SOT-Race Hardening Layer (FPSRH) 신설 1 lock; ADR-40~46 7 ADR 신설; user-meta-principle n 추가; notation 7건 추가 (E30-FPSRH·translator-liveness·queue-flock·intra-step-glossary-consistency·llm-advisory-reset·wal-state-hash-replay·token-count-byte-based·parent-adr-transcription); forbidden 8건 신설; decision-locks E30 row 추가; §0.4-pent 신설 (사용자 잠재 결함 보강 ↔ 본 파일 매핑 — D-01~D-10 + 신규 invariant 8건); §3.2 R8·R15·R18·R19 augmented (translator liveness probe + exception path scope 확장 + token_count byte-based + retranslation_queue.lock 의무) + R22·R23 신설 (intra-step glossary consistency + parent ADR transcription); §3.3 sub-routine D 확장 (translator_liveness_check + partial_failure_recovery + intra_step_glossary_consistency_check + token_count byte-based + drain_retranslation_queue with fcntl.flock); §6.2 hook 신규 row 8개 (translator_liveness_probe·retranslation_queue_lock_violation·glossary_term_intra_step_inconsistency·llm_advisory_reset_command_handler·exception_path_korean_scan·parallel_mode_token_count_method·wal_idempotent_replay·parent_adr_format_drift); §6.5 priority P7.7~P7.14 신설 + Soft-block / Soft-emit 신규 mode + redundancy mechanism 4건 추가; §6.5.6 PHM invariants 7 신규 row (E30 augmented); §9.6 TP-16 신설 (intra-step glossary term consistency); §9.6.2 reference table 7 신규 row; §9.7.5-bis 신설 (partial_failure_recovery — D-05 T2 escape) + §9.7.5-ter 신설 (intra_step_glossary_consistency_check — D-10 TP-16 enactment); §12.1 T2-bis (translator-die) + T3-bis (glossary-term-inconsistency) row 신설 + §12.2 cross-cutting rules 4건 추가 + §12.3 fixed messages 9건 신설; §13.2 schema 4 신규 fields (llm_advisory_review_reset_ts·intra_step_consistency_check·parent_adr_transcription_status·active_agent_step_entry_cleanup_count) + audit `state_hash_before/after` 필드 + fallback_status 8 신규 enum; §13.5.3 WAL augmented (state_hash_before/after); §13.5.8 신설 (retranslation_queue.lock fcntl.flock + concurrency invariants 3 신규 row + hook verification); §15.3 row 46~56 11 신규 test (D-01~D-10 covered); §15.5 신규 coverage targets 3건; §17.3 row 1건 신설 (E30); §18.3.1 신설 (Parent ADR Transcription Protocol — algorithm + manifest + hook verification + update protocol); §18.4 헤더 갱신 (31 → 38, E1~E29 → E1~E30) + ADR-40~46 7 ADR 신설; §20 헤더 갱신 (E1–E29 → E1–E30) + E30 row 신설 + lock count 24 → 25; §21.1 S0-prereq-D 신설 (parent ADR transcription) + S17.19~S17.26 8 신규 hooks + S29.15~S29.22 8 신규 implementation tests + S33 8 신규 validators (validate_translator_liveness·validate_retranslation_queue_lock·validate_intra_step_glossary_consistency·validate_llm_advisory_reset·validate_exception_path_korean·validate_token_count_method·validate_wal_idempotent_replay·validate_parent_adr_transcription); §22.1 coverage row 8건 신설 + 기존 row의 E30 cross-reference 갱신; §22.2 first-break #39~#46 8건 신설; §22.4 ripple-map row 2건 신설 (§3.2 R8·R15·R18·R19·R22·R23 + 8 신규 validators E30 sources); §22.5.7 신설 (E30-D Threshold Breach Reset Mechanism — halt-resume protocol); §23.3 augmented (E30-G WAL state_hash idempotent replay + E30-A active_agent step-entry cleanup); §23.4 신설 (LLM Advisory Threshold Halt-Resume Protocol — sequence + 자격 검증 + Quality-Extended 정합 + failure modes); §25.2 PPC-1 augmented row 1건 (intra-step glossary consistency); §25.6-bis PPC-6 강화 (exception path scope); §25.10.6 신설 (E30 augmented co-fire matrix — E30 게이트의 PPC ordering 위치 + augmented co-fire 의미 + ordering executor augmented + Python Hardcode invariants 통합); §26 매핑 row 1건 신설 (메타 원칙 n) + 헤더 갱신 (6차 → 7차, 메타 원칙 7 → 8); §27 R-Ω 신규 risk 신설 (11 sub-points a~k) + 가정 9건 신설 (translator liveness 90s · partial_failure_recovery 2 retries · queue.lock 5s · intra-step glossary aliases · reset command user assertion · exception path 3 whitelist · token_count byte-based mixed-language · WAL state_hash sha256 UTF-8 · parent ADR transcription 자동) + 다음 단계 옵션 갱신 (E13~E29 17 lock → E13~E30 18 lock; Python Hardcode Mandate + Failure-Path & SOT-Race Hardening 통합) — 총 1 lock 박제; 적대적 결함 탐지 10건(D-01~D-10)이 *모두 외과적 hardening invariant + hook + ADR + test row + ripple-map + PPC sub-gate + 의사코드 + fixed message로 흡수*되어 silent corruption 가능성 사전 차단; PPC-1 신성성이 5차 박제(E26 — semantic verifier)에 이어 7차 박제(E30-C — TP-16 intra-step glossary consistency)로 *측정 가능 invariant* 한 단계 더 확장; 본 lock(E30)은 E1~E29의 *failure-path 보강*이며 신규 의무 도입은 결함 보강에 한정 — 기박제 invariant 침범 0건)** + workflow.md 4차 (1950줄) 직접 분해 + 6차 적대적 성찰 26건 외과적 박제 + Infrastructure Build 설계안 대화 확정 (2026-05-01) + 사용자 4축 절대 기준 박제 라운드 (2026-05-02 — E1·E3·E5·E7·E9 유지 + E2·E4·E6·E8·E10·E11·E12 변경/신설 12 lock-in) + 사용자 추가 원칙 1·2 박제 라운드 (2026-05-02 3차 — E13·E14·E14b 신설; PPC-6·7 신설; §9 7-step protocol + §9.4·9.5 신설; §13.2 translation_pairs schema 확장; §16 재구성; §6.2 hook 2개; §10.1 + §11.4 I-4; §17.3·19.2·22·25·26·27 동시 갱신 — 총 15 lock-in) + **시니어 아키텍트 30년차 관점 CCP 3원칙 박제 라운드 (2026-05-02 4차 — E15 Change-Intent Gate + E16 Cross-Section Dependency Matrix + E17 PPC Gate Ordering + E18 Orchestrator Decomposition + E19 Dispatcher Branch Priority + E20 Translation Pairing SoT + E21 LLM Advisory Tracking + E22 Agent-Team Decision Tree + E23 Ko-Pair Helper 9 lock 신설; ADR-24~32 9 ADR 신설; PPC-1 augmented (change_intent sub-gate); §0.4-ter 신설 (CCP 3원칙 매핑); §2.4-bis 신설 (Q1~Q5 결정 트리, 품질 기반); §3.2 R17 신설 (cross-section ripple lookup 의무); §3.3 의사코드 4 sub-routine 분해 (lifecycle/sot-write/ppc-self-check/translation-pairing) + §3.3.1 seam contract; §6.2 hook 신규 row 5개 (change_intent_missing/cross_section_ripple_lookup/ko_pair_helper_invocation_check/llm_advisory_counter_review + dispatcher_priority); §6.5 신설 (P0~P9 priority + short-circuit semantics); §9.6 신설 (TP-1~10 SoT) + §9.7 신설 (ko-pair single helper); §10.1 + §11.4 I-4를 §9.7 reference로 변경; §13.2.1 신설 (audit.jsonl record types: change-intent/cross-section-ripple-lookup/ppc-check augmented/llm-advisory-fail-no-block/enforce-ko-pair-helper); §13.5.3 WAL augmented (change_intent + ripple-lookup integration); §15.3 row 29~37 (9 신규 test); §15.4 CCP+PPC mapping augmented; §15.5 신규 coverage targets 9개; §17.3·19.2·20·21.1 신규 build steps S17.8~S17.15 + S29.5~S29.9 + S33 9 validators + ADR backlog 24개; §22.1 coverage row 9개 신설; §22.2 first-break #27~#33 7건 신설; §22.3 fidelity row 8개 신설; §22.4 신설 (Cross-Section Dependency Matrix 19+ rows); §22.5 신설 (LLM Advisory Tracking — counter + threshold N=5 + nightly review); §25 헤더 갱신; §25.2 PPC-1 augmented; §25.7 trigger sites 갱신; §25.8 audit record schema augmented; §25.9 LLM 평가 표 augmented (E21 false-negative tracking column); §25.10 신설 (Partial-order PPC-1>PPC-3>PPC-2>PPC-4>PPC-6>PPC-5>PPC-7 + co-fire interaction matrix + ordering executor + 신규 PPC protocol); §26 매핑 5건 row 신설 + 헤더 갱신; §27 위험 R-κ~R-σ 9건 신설 + 가정 5건 신설 + 다음 단계 옵션 (δ) 신설 — 총 9 lock-in 박제)** + **2대 절대 기준(품질·영어/번역) 정합 강화 라운드 (2026-05-02 5차 — E24 Translator-Swarm Decision Rule + Translation Subtask Visibility + E25 Glossary Versioning + Stale Cache Invalidation + E26 Semantic Preservation Verifier (LLM-as-judge + glossary term recall — 안2+안3 결합 default) + E27 Translator Skill Entry placeholder + E28 Translator Operator Commands placeholder — 5 lock 신설; ADR-33~37 5 ADR 신설; PPC-1 augmented (semantic measurable — 명목 → 측정 가능 invariant 환원); PPC-7 augmented (glossary versioned + subtask coverage + swarm decision); §0.4-bis 추가 원칙 2-bis 매핑 row; §3.2 R18·R19·R20 신설 (translator-swarm decision · glossary versioning · semantic preservation verifier); §3.3 sub-routine D 확장 (parallel mode + freeze barrier + register_translation_subtask + drain_retranslation_queue + semantic_preservation_verify gate + run_parallel_swarm); §6.2 hook 신규 row 7개 (translator_swarm_decision_violation · translation_subtask_orphaned · glossary_change_invalidate · semantic_score_below_threshold · translator_skill_bypass · translator_command_race + audit `translator-swarm-decision`/`translation-pair-stale`/`semantic-score-evaluation`/`ppc-1-semantic-alarm`); §6.5 priority P7.1~P7.6 신설 (5차 박제 hook 우선순위); §9.6 TP-11·12·13·14 신설 (분산 박제 단일화 + reference 사이트 22곳 갱신); §9.7.5 신설 (parallel mode + freeze barrier + run_parallel_swarm); §9.7.6 신설 (caller contract parallel augmented); §9.8 신설 (semantic_preservation_verify + judge prompt verbatim + @semantic-judge sub-agent + Quality-Extended + LLM advisory 정합); §13.2 schema 5 필드 (translation_subtasks · glossary_version · glossary_version_at_translation · retranslation_queue · semantic_score) + ppc_last_check 2 sub-gate (ppc_1_semantic_measurable · ppc_7_glossary_versioned) + fallback_status 6 신규 enum; §13.2.1 audit record types 5건 신설 (translator-swarm-decision · translator-swarm-spawn/join · translation-pair-stale · semantic-score-evaluation · ppc-1-semantic-alarm); §15.3 row 38·39·40·41 (4 신규 test); §16.1 surface row 5건 신설 (skill SKILL.md · skill references/policy.md · 3 command files · @semantic-judge agent · glossary versioning); §17.x build steps S17.14-bis·14-ter·15-bis·16·16-bis·17·17-bis (7 신규 hook validators) + S29.10·11·12·13 (4 신규 implementation tests) + S35·S36 (2 placeholder builds — child build defer); §18.4 ADR backlog ADR-33~37 (5 신규); §20 lock-in E24~E28 (5 신규); §22.4 ripple-map row 7건 신설 (§3.2 R18·R19·R20 / §9.6 TP-11~14 / §9.7.5 / §9.8 / §16.1 skill·command / glossary.yaml E25); §25.2 PPC-1 augmented row 2건 (semantic measurable + judge prompt verbatim); §25.6-ter PPC-7 augmented row 4건 (glossary versioned · queue empty · subtask completed · swarm decision parallel); §26 매핑 추가 원칙 2-bis row 신설 + 헤더 갱신 (PPC-1 measurable 환원 명시); §27 위험 R-τ·R-υ·R-φ·R-χ·R-ψ 5건 신설 + 가정 (E26 안 선택 default · E27·E28 placeholder) 박제 + 다음 단계 옵션 그대로 — 총 5 lock-in 박제; PPC-1 신성성을 *측정 가능 invariant*로 환원하여 절대 기준 1(품질) 직접 강화)** + **사용자 새 절대 기준 박제 라운드 (2026-05-02 6차 — E29 Python Hardcode Mandate (Hallucination Containment Layer) 신설 1 lock; ADR-38·39 2 ADR 신설; user-meta-principle m 추가; notation 3건 추가 (E29-PHM·python-hardcode·advisory-seam); forbidden 5건 신설; decision-locks E29 row 추가; §0.4-quad 신설 (사용자 새 절대 기준 ↔ 본 파일 매핑 — 결정론 24항목 P1+P2 + LLM 유지 13항목 advisory only + seam 분리 의무); §3.2 R21 신설 + 헤더 R1~R20 → R1~R21; §3.3 의사코드 도입부에 E29 invariants 박제 + sub-routine A·B·C·D 각 헤더에 Python stdlib invariants 박제 (uuid·hashlib·pathlib·os.replace·json·yaml·re·dataclasses·enum·typing·statistics·fcntl); §6.5.6 신설 (dispatcher Python Hardcode invariants — DISPATCHER_PRIORITY tuple immortal); §9.6 TP-15 신설 (TP-1~14 enactment에 Python stdlib only 의무); §13.5.7 신설 (Concurrency 5 mechanism Python stdlib only invariants — CAS·WAL·Agent ID·Lane Registry·Lane Isolation Hook); §15.3 row 42·43·44·45 (4 신규 test — E29 Python Hardcode + hash encoding determinism + Path normalization + UUID isolation + partition determinism + advisory seam separation); §15.5 신규 coverage targets 3건 (Python hardcode validator + hash/path/UUID/partition + advisory seam); §17.3 row + §19.2 row (E29 Python Hardcode + Advisory Seam Separation); §18.4 헤더 갱신 (29 → 31, E1~E28 → E1~E29) + ADR-38·39 신설; §20 헤더 갱신 (E1–E28 → E1–E29) + E29 row 신설 + lock count 23 → 24; §21.1 S29.14 신설 (Python Hardcode invariants 통합 검증) + S17.18 신설 (validate_python_hardcode.py) + S33 row 갱신 (validate_python_hardcode.py 추가; 9 → 10 validators); §22.1 coverage row 2건 신설 (Python Hardcode Mandate + Advisory Seam Separation); §22.2 first-break #34~#38 5건 신설 (Python encoding·path·UUID·partition·spec drift·external import·advisory seam·immortal container regression); §22.4 ripple-map row 2건 신설 (§3.2 R21 + §3.3 sub-routine A·B·C·D + validate_python_hardcode.py — E29 sources); §22.5.6 신설 (Advisory Seam Separation 강화 — AST scan + runtime test artificial all-fail advisory → overall PASS 100%); §25.10.4 신규 PPC protocol 갱신 (list 박제 금지 → tuple immortal 의무 — `GATE_PRIORITY_ORDER: tuple[str, ...] = (...)`); §25.10.5 신설 (PPC ordering executor Python Hardcode invariants); §26 매핑 row 1건 신설 (메타 원칙 m) + 헤더 갱신 (5차 → 6차, 메타 원칙 6 → 7); §27 R-ω 신규 risk 신설 + 가정 4건 신설 (stdlib 안정성·AST 정확도·5 immortal data structure·advisory seam runtime invariant) + 다음 단계 옵션 갱신 (E13~E23 11 lock → E13~E29 17 lock; 다른 9건 → 16건) — 총 1 lock 박제; PPC partial-order(GATE_PRIORITY_ORDER tuple)·dispatcher priority(DISPATCHER_PRIORITY tuple)·TP SoT(TP_TABLE MappingProxyType)·concurrency 5 mechanism stdlib·matrix lookup(RIPPLE_MATRIX MappingProxyType)이 *Python stdlib hardcode + immortal data structure*로 박제되어 LLM 휴리스틱 우회 0건 강제; LLM advisory(@semantic-judge·pACS·[L2]·PPC advisory rationale)는 §22.5 카운터로만 효과 발현 (block 0건); spec drift는 §22.4 ripple-map과 ADR-38 supersession protocol로 차단; 외부 라이브러리 의존 0건 강제; 본 lock(E29)은 E1~E28의 *명시적 강화*이며 신규 의무 도입 0건 — 기박제 §21·§15·§6·§9의 Python 강제 패턴을 *명시화·정적분석화*하여 spec drift 차단)** | [작성 시점]: 2026-05-02 | [scope]: 자식 빌드 코드 청사진 — workflow.md HOW를 CODE + Concurrency + RLM + PPC (1~7 + augmented + measurable) + Quality-Extended + English-Only + Translation-Pair + Translator-Swarm + Glossary-Versioning + Semantic-Verifier + Translator-Skill + Operator-Commands + Change-Intent + Ripple-Map + Gate-Ordering + Decomposition + Dispatcher-Priority + LLM-Advisory + Agent-Team-Decision + Ko-Pair-Helper + **Python-Hardcode-Mandate (Hallucination Containment) + Advisory-Seam-Separation** + **Failure-Path-SOT-Race-Hardening (Translator-Liveness + Queue-Lock + Intra-Step-Glossary-Consistency + LLM-Advisory-Reset + Exception-Path-Scope + Byte-Based-Token-Count + WAL-Idempotent-Replay + Parent-ADR-Transcription)**로 분해. 실제 코드 작성 0건 (anchor ④).
