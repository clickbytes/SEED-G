# R01 graph plan — one-hour preparation and review

**State:** working plan; not frozen, not an experiment protocol, and not a result.
**Owner:** I-0001 / Q-0002 / T-0002.
**Depth:** six forward edges from the objective (level 0) through review (level 5) to readiness (level 6). Adaptive return edges are feedback loops outside this forward-depth count; they deliberately revisit an earlier level and may add work before readiness. The author decision, scope-matched protocol amendment, independent review, and freeze are ordered gates within the level-6 continuation; none is silently treated as already passed.
**Timebox:** one 60-minute planning sprint. The sprint is expected to produce a reviewable readiness package and partial inventories, not to source and freeze all 24 equations or all 24 controls. If review changes the graph, return to the named earlier level and revise the remaining schedule; do not preserve a time slot at the expense of the evidence gate.

This planning overlay organizes the existing R01 draft. It does not change the question, prediction, 24-equation proposal, controls, or acceptance criteria in `PLAN.md`. Any proposed change to those criteria remains a draft until recorded and frozen before a confirmatory run.

## Six-edge graph

```mermaid
flowchart TD
  L0["0 · Objective: make R01 reproducible and eligible to run"] --> L1["1 · Q-0002: retain valid relations and reject misleading links"]

  L1 --> L2a["2 · Corpus and source evidence"]
  L1 --> L2b["2 · Relation semantics and controls"]
  L1 --> L2c["2 · Candidate, baselines, metrics and budget"]
  L1 --> L2d["2 · Provenance, splits and freeze record"]

  L2a --> L3a["3 · Enumerate equations; capture source, meaning, units, regime, inputs"]
  L2b --> L3b["3 · Draft positive, negative and unresolved cases with source-based expected outcomes"]
  L2c --> L3c["3 · Define candidate response, decision-maker, allowed transformations, baselines and measures"]
  L2d --> L3d["3 · Pin revisions, group duplicates, disclose exposure, record hashes and commands"]

  L3a --> L4a["4 · Corpus manifest with inclusion/exclusion reasons"]
  L3b --> L4b["4 · Control catalogue with expected decision and evidence"]
  L3c --> L4c["4 · Comparison sheet: denominators, error classes, time and resource limits"]
  L3d --> L4d["4 · Draft manifest and reproducible run recipe"]

  L4a --> L5["5 · Review: source fidelity, contexts, units, missing premises, leakage and claim scope"]
  L4b --> L5
  L4c --> L5
  L4d --> L5

  L5 -->|"source cannot support case"| R1["Return to 3a: exclude or mark unresolved; never fill a source gap by inference"]
  L5 -->|"oracle depends on candidate or premise is missing"| R2["Return to 3b/3c: separate oracle, revise case or mark inconclusive"]
  L5 -->|"duplicate or source/family leakage"| R3["Return to 3d: regroup before splitting; retain the earlier draft"]
  L5 -->|"schema passes but physics is unsupported"| R4["Keep structural acceptance separate; revise evidence/labels, not validator scope"]
  L5 -->|"no operational accept/reject procedure"| R5["Return to 3c: define human workflow or constrained checker; otherwise R01 cannot score semantic rejection"]
  L5 -->|"review clear; candidate choice still required"| L6["6 · Readiness: author decides T-0011 → amend protocol to chosen scope → independent review → freeze only after review passes"]

  R1 --> L4a
  R2 --> L4b
  R3 --> L4d
  R4 --> L4b
  R5 --> L3c
```

The graph has four independent workstreams under one question. They must converge at review before any confirmatory execution. The six-edge path ends at readiness; the level-6 label preserves the sequence of later gates without adding a seventh graph edge or claiming that this hour completes them. The review labels are not votes: source evidence, physical interpretation, and software behavior remain separate.

## Repository readiness snapshot

This inventory is a feasibility check, not the R01 corpus. Each of the five family-specific source anchors below is marked `extract`; none is recorded as `fulltext`. The bootstrap manifest still has an empty `corpus_files` list.

| Proposed family | Existing source anchor | Current reading level | Readiness implication |
|---|---|---|---|
| Oscillator / linear response | S-0003, Feynman I.23 | `extract` | A known oscillator fixture exists; it is not an independent holdout. |
| Transport / balance | S-0004, Feynman II.12 (with II.3 sections) | `extract` | A known diffusion fixture exists; each additional law still needs its own locator and context review. |
| Atomic scales / parameter accounting | S-0005, NIST DLMF 33.22; S-0006, CODATA 2022 | `extract` | These are starting references, not a populated list of eight cases. |
| AVED / local expansion | S-0002, pinned AVED revision | `extract` | The inspected hypothesis and local double-zero proof are a candidate anchor; their conditions and scope still need case-level review. |

The next inventory pass should select representative candidate equations and confirm each locator, meaning, units, regime, and assumptions against the exact extract read. Do not count the existing bootstrap graph fixtures as held-out corpus entries or use the existence of these source anchors to imply that the proposed 24 cases are ready.

## Timebox and outputs

| Elapsed | Level(s) | Work and review question | Output / exit condition |
|---:|---|---|---|
| 00–06 min | 0–1 | Restate the registered scope and prediction. Check that the question is still Q-0002 and that no evaluation result has been inspected. | Scope note; stop if the task has shifted or an outcome has already influenced the criteria. |
| 06–18 min | 2–3 | Define what receives a proposed relation and who/what returns accept, reject, qualify, or inconclusive. Compare the current structural validator with the semantic task Q-0002 appears to ask. | Candidate decision contract or an explicit blocker/options note; do not proceed as if JSON validation measures physical rejection. |
| 18–30 min | 2–3 | Inspect representative corpus candidates and source locators. Check meanings, units, independent variables, domains and assumptions at each source's reading level. | Feasibility inventory with representative examples; not a fully sourced 24-equation corpus. |
| 30–40 min | 2–4 | Draft control patterns and a few source-based cases. Separate structural rejection from a scientifically invalid relation that is structurally well-formed. | Draft catalogue plus unresolved oracle questions; no case is scored until its oracle is independently reviewed. |
| 40–48 min | 2–4 | Identify likely duplicate groups and propose source/family holdouts. List required revisions, checksums, environment and commands; compute hashes only after inputs are settled. | Draft split and manifest checklist; not a frozen manifest. |
| 48–56 min | 5 | Red-team the draft against the review checklist below. Correct only the draft; preserve any already-frozen snapshot unchanged. | Severity-ranked defect list and corrections. Independent review remains required before a formal freeze. |
| 56–60 min | 6 | Present the remaining candidate/scope fork to the author; classify the preparation as ready for protocol amendment, requiring another preparation loop, or blocked by missing source/data. | Readiness decision and next bounded action. The author's choice is followed by a scope-matched protocol amendment and a separate independent review before freeze; no scientific result is claimed. |

If the session is interrupted, record the elapsed stage and next return edge in the handoff. Do not count elapsed wall time as completion evidence.

## Adaptive review rules

1. **Source gap or locator mismatch → Level 3a.** Re-open the source or remove the case from the eligible set. Do not promote an abstract or a guess into full-text evidence.
2. **Ambiguous domain, variable role, units, or AND premise → Level 3b.** Keep the case out of the scored set until the ambiguity has a declared adjudication rule; unresolved is a valid outcome.
3. **Oracle written from the candidate output → Level 3b/3c.** Draft the expected answer from source evidence before running the candidate, then have a reviewer who did not construct that case check it before freeze.
4. **Duplicate formula, shared source, or parent/generalization crosses a split → Level 3d.** Regroup the family before splitting; do not move a case after observing performance.
5. **A check only proves JSON structure → Level 4b.** Do not score it as a physics rejection or derivation check. Add a separate semantic obligation or label it unsupported.
6. **Baseline receives less information or a smaller budget → Level 3c.** Match inputs, grammar access, and resource limits before comparing performance.
7. **Result depends on a new fitted parameter, exception, or decoder lookup → Level 3c/3d.** Count it as imported information and register a new candidate before a new evaluation.
8. **Work appears to need GPU/large-scale compute → pause at Level 3c.** R01 is a finite graph-instrument pilot, and no scientific runner is registered. First establish a deterministic CPU reference and demonstrate a measured bottleneck; no CUDA requirement is assumed for this pilot.
9. **Review detects a change to the formulation or scope → stop at Level 6.** The author decides that fork and records it as a decision; do not silently repurpose I-0001 or Q-0002.
10. **No operational semantic decision procedure exists → pause at Level 3c.** Choose, with the author, whether R01 evaluates a specified human encoding workflow or a constrained checker. If only structural validation is evaluated, do not report that as semantic rejection; a scope change needs its own recorded decision.

## Review checklist

- Every selected equation has a source locator and an honest reading level.
- Context, variable meaning, units, regime, assumptions, and external inputs are explicit.
- Derivations retain all jointly required premises; alternatives are separate relations.
- Analogy, approximation, limit, equivalence, coupling, and correlation are not conflated.
- The oracle is drafted from source evidence before candidate execution; a reviewer who did not construct the case checks it before freeze. Unresolved cases remain visible.
- Known bootstrap fixtures are not called blind data; public textbook exposure is disclosed.
- Family/source grouping precedes splits; no near-duplicate leakage crosses a holdout.
- The candidate and every baseline receive matched inputs and budgets.
- For each proposed relation, define the candidate's observable response and reason; specify whether the decision-maker is a person, a fixed workflow, or executable code.
- For each case, enumerate observable obligations for context/domain retention, jointly required premises, source/provenance retention, and the relation decision (accept, reject, qualify, or inconclusive), with a recorded reason.
- Report completion and error rates per obligation and per case, with explicit denominators and separately identified missing/unresolved observations. Structural schema failures and semantic/physical rejections have separate denominators and evidence.
- Metrics report incorrect acceptances, missed valid links, context/premise/provenance losses, inconclusive cases, and human effort; do not collapse these into one pass rate.
- Freeze happens before the confirmatory run; the frozen manifest is immutable thereafter.
- Every conclusion is labeled structural, manual, symbolic, numerical, empirical, or unresolved.

## Review performed while drafting

This first pass was checked against the current R01 draft, Q-0002, T-0002, I-0001, the graph contract, and the repository workflow. The plan preserves their scope and adds routing for review findings. The review found that the original schedule could be read as expecting the full 24-equation corpus and oracle to be finished in one hour; the timebox now explicitly targets a readiness package and representative cases only. This was an authoring-agent review, **not an independent review**. It has not curated or frozen the proposed corpus, constructed the full oracle, computed input hashes, or run the scientific pilot.

### Review log

**R1 — 2026-12-11, authoring-agent review of this planning overlay**

- **Critical — unresolved in R01, added as a gate:** Q-0002 asks whether misleading links can be rejected, but the current graph validator checks structure and declared safeguards; the graph contract explicitly says it cannot infer omitted premises or prove physics. No scientific runner or decision protocol defines who/what rejects a proposed relation. R01 must operationalize its candidate and its accept/reject/qualify/inconclusive response before it can score semantic rejection. The overlay records this; it does not resolve the author's choice of candidate.
- **Should-fix — corrected:** the first schedule implied that all 24 equations and the complete oracle could be finished within one hour. The schedule now asks only for representative feasibility checks and a readiness package; a full corpus and independent review remain later gates.
- **Should-fix — corrected:** “independent oracle” could be read as already independently reviewed. The graph now describes a source-based draft prepared before candidate execution, with reviewer confirmation required before freeze.
- **Nit — corrected:** the final branch now ends at readiness for independent review and a later freeze, rather than implying the hour itself freezes R01.
- **Should-fix — corrected:** the stated depth now counts six forward edges through the level-6 readiness node; adaptive return edges are identified as feedback outside that count. The author's choice, protocol amendment, independent review, and freeze are shown as separate ordered gates inside the level-6 continuation.
- **Should-fix — corrected:** the observable response and scoring checklist now gives context, premises, provenance, and relation decision their own obligations and denominators, including unresolved cases.
- **Remaining:** the reviewer was also the author of this plan. A reviewer who did not construct the cases has not reviewed the corpus, oracle, or protocol. No scientific result was generated.

**R2 — 2026-12-11, independent read-only review of the planning overlay**

- **Should-fix — corrected:** the first R2 pass found that Level 4d called its manifest frozen even though scope choice, amendment, and independent review precede any freeze. The deliverable is now explicitly a draft manifest and run recipe. Freeze remains a later gate after the selected protocol is amended and independently reviewed.
- **Follow-up review:** the reviewer confirmed the forward path is six edges (L0 to L6) and the author-choice → amendment → independent-review → freeze sequence is clear within the level-6 readiness continuation.
- **Remaining:** T-0011 is still an author decision. This review covers the planning overlay only; it does not review a complete corpus, oracle, or final protocol.

**R3 — 2026-12-11, independent read-only review of the readiness snapshot**

- **No correction requested:** the reviewer confirmed the S-0002–S-0006 family anchors and their `extract` reading levels, the existing fixture wording, and the empty `corpus_files` list in the draft manifest. These remain feasibility anchors only; they do not complete or freeze the corpus.
- **Remaining:** case-level locators and context reviews remain open as listed below.

## Current blockers after review R1

- R01 corpus inventory and per-case source locators are not complete.
- The current source anchors for all four proposed families are extracts; case-level locator and context review is still required, and no full-text reading is recorded for them.
- The proposed 12 positive and 12 negative cases do not yet have a complete manifest or independent oracle.
- Q-0002's semantic accept/reject operation is not defined; the structural validator alone cannot measure it.
- Case-level observables and denominators for context, premise, provenance, and semantic-decision retention still need to be specified in the final protocol after T-0011 is resolved.
- Author choice T-0011 is open; no operational candidate has been selected.
- Comparison grammar, splits, budgets, and final stop rule remain draft.
- `experiments/R01/manifest.json` has no corpus files, input hashes, freeze commit, candidate commit, command, or results.
- The scientific runner is not implemented or registered.

These are planning facts from the current repository snapshot, not newly measured research results.
