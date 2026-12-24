# Research evidence interface — candidate

This interface is for downstream scientific projects such as Gold Standard, WIDS,
PPEM and Genesis. It is staged in the math repository; it does not update those
other repositories or change their authority ledgers.

## Required claim-level evidence

A downstream record must carry a unique claim identifier; the exact mathematical
proposition and all assumptions; source DOI/locator and definition crosswalk;
proof identifier and exact upstream Git revision; pinned Lean/Mathlib versions;
compiler run link, observed exit status, axiom report and negative control; and
review disposition. Record any unproved conjecture or known deviation explicitly.

| Evidence class | Allowed interpretation |
| --- | --- |
| Upstream metadata only (G0) | Candidate formal result, not independently replayed |
| Integration preflight (G0–G2) | The toolchain and source can be retrieved |
| Compiler proof + axiom gate (G3) | The specified formal proposition has a checked proof in the recorded environment |
| Independent semantic audit (G4) | The formal proposition has been checked against a particular mathematical source, within its documented scope |
| Scientific/engineering qualification (G5) | Additional model-to-physical-system justification, independent empirical evidence and uncertainty analysis as applicable |

Never infer G4 or G5 from G3. A theorem from a mathematical library does not by
itself prove metric actuation, inertial dampening, nonlocal signalling or any
other physical capability. A numerical or discrete property screen is supporting
evidence only; it does not replace mathematical proof. Refuse to promote a result
when the compiler failed, the evidence is missing, axioms exceed the agreed set,
or the intended physical application is unspecified.

## Initial registered result

R0001: G0–G3 PASS; G4 OPEN; G5 OPEN. Scope: the pinned library's formal braid
word-problem theorem. Refer to [REPLAY_RECORD_002.md](REPLAY_RECORD_002.md).
Use [source_scope_crosswalk.csv](source_scope_crosswalk.csv) for candidate
semantic audit work. Additional targets remain separate records and do not
inherit R0001's pass state.

## Rollback and updates

Keep this repository integration independent of the existing math Lean package.
An update to the external dependency invalidates compiler qualification until the
selected claims are replayed, and a change in formal definitions or physical
interpretation requires a re-review. Keep previous runs and failed results.
