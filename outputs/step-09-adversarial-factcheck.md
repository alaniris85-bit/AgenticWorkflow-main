# Step 9 Adversarial Fact-Check Report

> **Persisted by**: orchestrator (Team Lead per workflow.md Step 9 SOT-write protocol — `@fact-checker` returned findings inline, orchestrator wrote to disk).
> **Fact-checker agent**: `@fact-checker` (parent-borrowed, model: opus, tools: Read, Glob, Grep, WebSearch, WebFetch — NO Bash exec)
> **Date**: 2026-05-07
> **Verdict**: **PASS-WITH-WARNINGS** (1 Warning + 3 Suggestions)
> **Independent pACS**: F=92 / C=86 / L=88 → **min=86**
> **Claims sampled**: 18 of 46 + 8 cross-step + 4 honest-limitation propagations + 1 hash-chain integrity = 31 verifications

## Pre-mortem Assessment

1. **Most likely fabricated claim**: Receipt §3.4 row #43 G-1 "FR-1·2·3·10·11·15 = 80% star-value coverage *hypothesis*" — verified as hypothesis-only in workflow-idea §3.0.5.1 line 247–249. (Not fabricated — properly hedged in source.)
2. **Most likely outdated information**: D-2 count narrative — receipt header says "46 = 7+10+12+17" but item-counting elsewhere says "47→49→46". Internally consistent but historical drift was high.
3. **Highest-impact error candidate**: U-3 leaf-only-4 enumeration. Step 7 lists T2-A + @translator + @reviewer + @fact-checker (4 active); Step 8 §3 row (4) downgrades @fact-checker to "reserved Phase 1+ activation, active=3". This is a substantive narrowing not flagged adversarially in Step 9 inputs.

## Sampled-Claim Verification (18 of 46)

| # | Recommendation | Source claim | Verified | Evidence |
|---|---|---|---|---|
| 1 | BM8-α (PRD load → receipt → 1× NL alias → build) | workflow-idea.md §3.1.2 + anchor ④ | ✅ Verified | workflow-idea L323 BM8-α defines verbatim |
| 2 | S4-rec-α (red cell in receipt single position) | workflow-idea.md §3.17.4 | ✅ Verified | workflow-idea L1470, L1473 S4-rec-α 권장 |
| 3 | D-1-(b) 4-area separated | workflow-idea.md §3.9.1 | ✅ Verified | step-06 §0 D-1 row + workflow-idea D-1 dialect |
| 4 | A-1-rec-α NFR-7 ≤1 utterance/session | workflow-idea.md §3.13.5.1 | ✅ Verified | workflow-idea L1088 + Step 7 §3 |
| 5 | A-2-rec-α Phase 0=Claude-only | workflow-idea.md §3.13.5.2 | ✅ Verified | workflow-idea L1100 A-2-γ-3 권장 |
| 6 | N3-Math-α (T4-B+T2-D O2+T3-F RCS) | workflow-idea.md §3.17.5 | ✅ Verified | workflow-idea L1507 |
| 7 | V10-Audit-α (macOS access log, ALCOA+ Attributable) | workflow-idea.md §3.17.1 | ✅ Verified | workflow-idea L1401–1404 |
| 8 | ICH Q5E (R&D) | workflow-idea.md §3.9.1 D-2 | ✅ Verified | workflow-idea L830 + corpus PDF resident |
| 11 | ICH Q8 (Pilot) | workflow-idea.md §3.9.1 D-2 | ✅ Verified | workflow-idea L831 + Pilot/ICH-Q8.pdf 28p |
| 14 | ICH Q11 (Pilot) | workflow-idea.md §3.9.1 D-2 | ✅ Verified | workflow-idea L831 + corpus 30p |
| 15 | 21 CFR 211/600 GMP | workflow-idea.md §3.9.1 D-2 | ✅ Verified | workflow-idea L832 + FDA-21CFR-Part211-600.xml |
| 17 | ICH M4Q substantive (RA-CMC) | workflow-idea.md §3.9.1 D-2 | ✅ Verified | step-3 R3 M4Q decision; assertions.jsonl record 9 |
| 18 | P1-Patch-α + Q-1-β consolidated dispatcher | workflow-idea.md §3.17.2 | ✅ Verified | workflow-idea L1418 + L1421 P1-Patch-rec |
| 19 | P4-Patch-rec (≤4·≤3) | workflow-idea.md §3.17.3 | ✅ Verified | workflow-idea L1451 |
| 26 | Q-1-β SOT serialization | workflow-idea.md §3.15.1 | ✅ Verified | workflow-idea L1223 + L1225 Q-1-rec |
| 27 | Q-2-β leaf-only | workflow-idea.md §3.15.2 | ✅ Verified | workflow-idea L1234 + L1236 Q-2-rec |
| 30 | AD-1 decorrelated jitter | workflow-idea.md §3.16.3.1 + N4-23/24/25 | ✅ Verified | workflow-idea L331 AD-1 + L1337 |
| 31 | O4 Claude-only fallback | workflow-idea.md §3.16.3.1 | ✅ Verified | workflow-idea L430, L1338 |
| 38 | S-2-α English verbatim + Korean banner | §3.12.2 | ✅ Verified | workflow-idea L1010 |
| 39 | S-3-α single-position only | §3.12.3 | ✅ Verified | workflow-idea L1020 |
| 44 | Z-1-α sequential Order 1→5 | §3.16.1 Z-1 | ✅ Verified | workflow-idea L1299, L1302 Z-1-rec |
| 46 | EV-1 Frozen PNG L-1-ε T0 permanent | §3.10.3.1 | ✅ Verified | workflow-idea L919, L929 |

★ verbatim at PRD §0.1 byte-checked: receipt §1 quote = PRD line 68 quote = PRD line 106 quote — zero character delta. ✅

## Cross-Step Consistency

| Check | Result | Evidence |
|---|---|---|
| state.yaml.decisions.order_round vs Step 7 U-1~5 | ✅ MATCH | state.yaml = step-07 §1 verbatim |
| state.yaml.decisions.phase0_combination 17 areas | ✅ MATCH | state.yaml areas_total=17 = step-08 §2 17/17 |
| assertions_snapshot.v8_primary_per_area = step-06 D-3 row | ✅ MATCH | RnD=interp, Pilot=direction, GMP=interp, RA-CMC=[interp,direction] all match |
| Step 7 U-3 leaf-only-4 = Step 8 §3 enumeration | ⚠️ **PARTIAL** | Step 7 enumerates 4 active; Step 8 §3 splits "budget=4 / active=3 / reserved=1" — substantive narrowing not in U-3 original |
| Step 7 U-2 BM8-α = Step 1 receipt entry | ✅ MATCH | Receipt #1 + Step 7 U-2 both = BM8-α |
| Step 8 NFR-7 arithmetic 1+3+0+0+1=5 ≤ 10 | ✅ MATCH | step-08 §5 = state.yaml |
| Receipt §3 total = 46 (47→49→46) | ✅ MATCH | Receipt header + step-07 §22 + state.yaml d2_count_decision |

## Honest Limitation Propagation

| Source step | Limitation | Carried forward to Step 8? | Evidence |
|---|---|---|---|
| Step 6 §6 #1 | EMA PV / FDA PV corpus gap | ✅ YES | step-08 §7 #4 |
| Step 7 §6 #1 | A-1-rec-α aspirational vs actual=3 | ✅ YES | step-08 §7 #3 |
| Step 5 §9 | W4 validate_workflow.py target mismatch | ❌ **NO** | Step 8 does not re-acknowledge; should appear under §7 honest gaps for downstream G8-1 PASS check |
| Steps 3·4 | corpus-loader / health-check unregistered fallback | ⚠️ **PARTIAL** | state.yaml fallback_executions retains it; Step 8 §2 row #1 (T2-A) does NOT explicitly warn the same registration risk applies |

## Hash Chain Re-verification

Cannot execute `python3` (Bash blocked for fact-checker per agent tool policy). Structural integrity verified by inspection:

- assertions.jsonl record count: **9** (matches state.yaml.assertions_record_count = 9) ✅
- Record 1 prev_hash = `8096f1af1838f513…` (= state.yaml Step 5 §1 "Genesis hash SHA-256") ✅
- Records 1→9 prev_hash = previous record's this_hash (manually traced 8 links — all continuous) ✅
- Record 9 this_hash = `4007d74601b0d005a243846ffe8446a51964a7fccb13dfaf96d03689fc025f44` = state.yaml.assertions_last_hash ✅

Cryptographic SHA-256 recomputation **Unable to Verify Independently** (no exec). Structural chain self-consistency: PASS.

## Findings & Verdict

Issues:
1. **Warning** — Step 8 §3 silently downgrades @fact-checker from active to reserved (4→3 active), inconsistent with Step 7 U-3's "leaf-only 4 sub-agents" wording.
2. **Suggestion** — Step 8 §7 omits Step 5 W4 validate_workflow.py mismatch acknowledgment; recommend including it as Watch item since G8-1(a) gate runs validate_workflow.py W1.
3. **Suggestion** — Step 8 §2 row #1 (T2-A new sub-agent) should explicitly cite Step 3·4 fallback_executions evidence and require T2-A registration verification at Step 11 child-build entry.
4. **Suggestion** — Hash chain SHA-256 self-test should be embedded in Step 5 verification log (with hex digests of each link) so downstream fact-checkers can verify without execution.

**Verdict: PASS-WITH-WARNINGS**

No False claims found. No Critical fabrications. 1 Warning (U-3 narrowing) + 3 Suggestions.
