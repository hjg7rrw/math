# UMVI-20261223-R001 — catalogue and evidence interface

Scope: source discovery, not scientific release. The master index contains 379 OpenAI manuscript family records (IDs are not contiguous) and 1,883 quantum topology catalogue records: 1,819 marked proved upstream, 58 stated without proof, 1 published but not proved here, 4 formal-reading contradictions, 1 open expert-check case. Total 2,262 catalogue records; they are not 2,262 independent proofs. Titles and statuses are extracted from the two source catalogues; downstream semantic and physics qualification remains separate.

Sources: OpenAI collection `CONTENTS.md` on main (379 family entries); pinned quantum topology `pinnacles/results.csv` per upstream.lock.json. Upstream English data CC BY 4.0, attributed to Anthropic PBC and named contributors in upstream NOTICE; OpenAI catalogue attribution to OpenAI. Index only titles/statuses/locators; upstream files remain authoritative.

Observed CI replay: run 51477064638 R0001 PASS; run 51477951554 R0701, R1300, R1601 PASS; R0100, R0353, R1000, R1800 exit 124 (300-second build timeout). Overall sample workflow failure due to four timeouts, not proof refutation. R004 requests separate longer bounded runners for the four targets. A passing replay establishes only G3 for a named declaration, under the pinned toolchain and axiom audit. G4 semantics and G5 physical applicability remain open. Prior runs never inherit later passes.

## Downstream contract
Each proposal records: stable claim ID, source collection and exact result ID, proposition and hypotheses, source definition alignment, physical model and units (where applicable), actual checked Lean declaration, source and toolchain pins, compiler exit and axiom report, negative control, independent review, applicability disposition, rollback version. Use the catalogue for candidate discovery, never as a proxy for proof. A missing source, empirical calibration or physical model cannot be supplied by a formal theorem. Do not publish private downstream records into this repository.

Next: inspect the candidate source and its definitions; replay the selected proof; compare to independently obtained literature; explicitly document the modeling assumptions and physical validation requirements. No automatic merge or release.

## Successor work (R002)
- [Primary-source R0971 scope audit](UMVI_R002_R0971_scope.md): preliminary alignment only; G3 and G4 open for R0971.
- [Generic weighted-square inequality proof and omitted-premise counterexample](UMVI_WeightedSquare.lean), compiler [pilot run 51486015802](https://github.com/hjg7rrw/math/actions/runs/51486015802), launched; result pending.
- [Four-target timeout recovery run 51485527332](https://github.com/hjg7rrw/math/actions/runs/51485527332), launched; results pending.

## R003 successor — reusable identifiability diagnostics
The weighted-square pilot completed successfully, including an explicit false-inequality rejection: [CI run](https://github.com/hjg7rrw/math/actions/runs/51486015802). R0100 (Fox–Milnor) subsequently recovered successfully under the isolated longer timeout: [recovery run](https://github.com/hjg7rrw/math/actions/runs/51485527332). Other recovery targets remain pending at this snapshot.

[UMVI_Diagnostics.lean](UMVI_Diagnostics.lean) introduces scoped candidate identities for axial trace closure, a common-shift nullspace, positive nonuniqueness, product calibration ambiguity, and uniqueness of a two-channel linear system with nonzero determinant. The [isolated CI workflow](../../.github/workflows/umvi-identifiability-proof.yml) checks compilation, reported axioms and a false-inequality negative control. These are mathematical candidates until CI completes; no empirical inference or full-connection qualification is implied. Private application-specific data are not included.

### R003 CI receipt — PASS
[Run 51487362499](https://github.com/hjg7rrw/math/actions/runs/51487362499), job 159114413966, completed successfully. Actual log lists `UMVI.axis_trace_zero`, `UMVI.axis_common_shift`, `UMVI.axial_positive_nonunique`, `UMVI.product_calibration_ambiguity`, `UMVI.two_channel_unique`, each depending only on `propext`, `Classical.choice`, `Quot.sound`. Deliberately false inequality was rejected with unsolved goals. Scope: the five exact algebraic statements only, no physical model or other theorem promotion. This receipt supersedes the pending CI status above.

## R004 — formal attribution diagnostics
[UMVI_Attribution.lean](UMVI_Attribution.lean) gives exact identities for offset-canceling endpoint differences, source-shaped aliasing, endpoint bias, the positive-contrast bias bound, and shared-reference aliasing. [CI run 51488496341](https://github.com/hjg7rrw/math/actions/runs/51488496341), job 159118150914, completed successfully. Actual proof logs list the five statements with only `propext`, `Classical.choice`, `Quot.sound`; the false-inequality control was rejected. These are scoped mathematical results, not claims about any apparatus. R0353 (Alexander determinant) also recovered successfully under [the isolated recovery run](https://github.com/hjg7rrw/math/actions/runs/51485527332); R1000/R1800 remain in progress at this snapshot. Application-specific data remain in the authorized private research workspace.
