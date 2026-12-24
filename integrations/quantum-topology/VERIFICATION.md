# Qualification record — QT-INT-20261223-001

Date: 2026-12-23 (America/New_York). Scope: integration, not mathematical certification.

## Reproducibility environment

- Runtime: Python 3.12.16; Git 2.56.1; Linux sandbox; standard-library tests.
- No Lean, Lake, or elan executable available.
- Deterministic temporary Git fixtures; no random sampling or seed required.
- Branch base: the existing math main revision at time of branch creation.
- Upstream revision and toolchain recorded in upstream.lock.json.

## Executed evidence

| ID | Test | Status |
| --- | --- | --- |
| M01 | Read upstream README, licenses and security notice at pinned revision | PASS |
| M02 | Toolchain, Mathlib manifest and Lake declaration match lock | PASS |
| M03 | R0001 source prints expected proof axioms | PASS |
| M04 | Result and axiom catalogue records match chosen smoke target | PASS |
| T01 | Python syntax and CLI nonzero failure on nonexistent checkout | PASS |
| T02 | Offline unittest suite with actual temporary origin/checkouts | PASS (22/22) |
| T03 | Real upstream fetch through checkout command | BLOCKED (exit 1: TLS certificate verification failure) |
| T04 | Actual upstream source preflight | NOT RUN (T03 blocked) |
| T05 | Lean cache, build, recheck and real compiler axiom log | NOT RUN (T03 blocked; toolchain unavailable) |
| T06 | Independent source-level semantic review | NOT RUN |
| T07 | Full library build or research validation | NOT RUN |

T02 covers successful basic checkout/verification, failure for missing revision,
invalid pin, existing destination, origin mismatch, HEAD mismatch, nested root,
tracked modification, untracked file, mismatched toolchain, manifest and Lake
declaration, missing print target and license. The log parser is tested with valid,
permuted, missing, duplicated and additional axioms (including sorryAx), unrelated or
absent theorem report and duplicate reports. Fixtures are synthetic and not claims
that any upstream theorem has been independently proved.

The actual fetch failure was:
```
fatal: unable to access 'https://github.com/formal-math-library/quantum-topology.git/':
SSL certificate problem: self-signed certificate in certificate chain
```

TLS verification was not disabled. GitHub connector reads of pinned metadata were
successful but cannot substitute for the Git checkout and compiler run.

## Decision

G0 PASS (metadata); G1 local logic PASS (repository preservation checked separately
against GitHub branch diff); G2 BLOCKED; G3–G5 OPEN. Keep as an isolated candidate
until the external trusted replay required for the intended use is recorded.
