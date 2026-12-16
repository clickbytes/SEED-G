# Which parameter directions can clock ratios identify?

**Research proposal · 16 December 2026.** This note records a question and proposed checks. It does not change the active hypothesis, register an experiment, advance a milestone or certify a result. H1–H8 and R01–R15 below are local discussion labels. Existing project IDs retain their meanings.

Given the SEED sensitivity matrix, determine exactly which directions observations can constrain. This is a proposed mathematical exercise outside the accepted records.

## Model and inputs

Let B contain log-rate sensitivities and C form independent differences against one reference. K = CB removes the common mode. For positive definite observation covariance V use a whitened matrix V^(−1/2)K. Redundant ratios require projection onto independent contrasts first.

## Proposed checks

Example rows B = [(1,0),(1,1),(1,2)]. Subtracting the first gives [(0,1),(0,2)] with rank one. The first parameter is invisible. A fourth row (2,0) adds (1,0) and restores rank two. Permute references with covariance transformed consistently. Test near-collinearity as well as exact zeros.

## Decision and handoff

Report rank, null basis, singular values, noise threshold and uncertainty in K. For a single SEED direction a, zero Ka leaves Δs unidentified to first order. Nonzero Ka still cannot separate unknown normalization of a from Δs. Do not edit generated tables or promote this toy matrix to a measurement.

Record the source revision, units, initial conditions, uncertainty, control outcomes and unresolved alternatives with any future run. Keep synthetic examples separate from measurements.

[Full derivation, H1–H8 and R01–R15](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/blob/b6afc6585b7673bc3b98d76ac459cf52f4e7e346/docs/material-evolution.md) · [Integration review](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/15).
