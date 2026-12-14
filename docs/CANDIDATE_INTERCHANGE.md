# Candidate and experiment interchange — proposed v0.1

2026-12-14. This is a design contract, not an implemented schema or a completed experiment. The existing seed-g.graph/1 contract remains authoritative. The physical dependency graph is distinct from research scheduling and its subjective priorities.

## Candidate metadata sidecar
A candidate has an ID, version, scope, source/revision, structure and law references, assumptions, independent input ledger, observation map, calibration/validation/reserved partitions, prediction records, residuals, numerical uncertainties, complexity budget and status. Input roles include structural choice, fitted coefficient, measured input, initial/boundary state, unit convention, derived quantity and solver setting. A quantity may change roles only across explicit contexts. Count precision and parameter combinations, not just named symbols. Local constraint rank is not a global identification theorem; report null directions, degeneracy and domain. Distinguish algorithmic dependencies, physical derivations, epistemic dependencies and dynamic cycles. Dynamic cycles are not inherently circular arguments.

Research metadata: priority 0–10 (allocation only), evidence maturity 0–5 (0 speculative, 1 formulated, 2 controlled reproduction, 3 robust conditional prediction, 4 independent observational agreement, 5 confirmed novel prediction), decision status, prerequisites and evidence references. Negative evidence is scoped to the exact candidate and test. Evidence maturity is not probability.

## Proposed import interface
The isolated agent exports FINDINGS.md, RESULTS.json, HYPOTHESIS_GRAPH.json, REPRODUCE.py and INPUTS.json plus any actually required code/data/license. A result is accepted only with provenance, source revisions, input hashes, commands, declared controls, full failures and reproducible outputs. No reverse submodule from SEED to SEED-G. Do not execute arbitrary imported expressions or untrusted code automatically.

## Development cases
Use SEED's [UV handoff](https://github.com/clickbytes/SEED/blob/8bc0befd4c154d0a95ac3eb1b4a6698c704d779c/docs/uv-session-handoff.md) as reported session context, not validated evidence. The following are design requirements:
- Litim–Sannino: distinguish one local dimensionless trajectory coordinate from model selection, epsilon, field content and allowed scalar mass.
- H0: gY,g2,g3,yb calibrated, yt and lambda_H retrospective test outputs; expose data flow from any matching formula that uses the target.
- Separate fixed-input sensitivity from recalibrated sensitivity; zero beta at a finite scale is not a trajectory.
- Record H0 failed scoped comparison and H1 finite unsuccessful scan; do not refute all UV theories.
- FOUNDATION is a conditional boundary assumption; not a universal prerequisite.
- Compare one-root and multi-root alternatives with the same encoding, observations and search budget.

## Implementation order
1. Freeze and finish existing R01 independently; these known cases must never be sold as a blind test.
2. Sidecar schema and fixture validation, immutable IDs and provenance.
3. Explicit calibration lineage and cycle checks on derivation dependencies, leaving dynamic cycles intact.
4. Contextual input ledger and local rank diagnostics; positive/negative controls and uncertainty.
5. Decoder cost, candidate/baseline comparisons and scoped failures.
6. Import adapter, evidence dashboard and optional scheduling export.
Every implementation requires executable tests; no feature in this proposal is marked implemented. Keep existing generated files and submodule pins untouched until actual compatible changes and checks are performed.
