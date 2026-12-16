# Next-agent brief

Use this document as a standalone task brief for work on **SEED-G**, the research project at <https://github.com/clickbytes/SEED-G>. The repository is written in English. Conversation with the owner may be in Polish.

## Mission

Build and evaluate an auditable map of relationships among physical equations, quantities, assumptions and observations. Use that map to determine which information is reused across models and which inputs remain independent. It will support the SEED programme's search for compact generators and transparent decoders.

The project permits several independent families. A single common root, the nonfundamentality of particular fields, or a new numerical generator is a hypothesis to test. No such result follows from drawing a connected graph. Do not force the output into a tree: use jointly required premises for derivations, separate alternative derivations, and distinguish feedback in a coupled physical system from circular reasoning in a proof.

## Read this packet first

1. Read [AGENTS.md](../AGENTS.md), then [build/BRIEF.md](../build/BRIEF.md). Inspect the working tree and branch before modifying anything.
2. Run `python research.py work` and `python research.py stat`; select the applicable existing task or question.
3. Read [HYPOTHESIS.md](../HYPOTHESIS.md), [PROBLEM.md](PROBLEM.md), [DATA_MODEL.md](DATA_MODEL.md) and [RESEARCH_PROTOCOL.md](RESEARCH_PROTOCOL.md).
4. Read [WORKFLOW.md](WORKFLOW.md), [STACK.md](STACK.md) and [SUBMODULES.md](SUBMODULES.md) for the commands, environment and dependency boundaries.
5. Use `python research.py context ID` for the actual records involved. Open upstream files only as required by the chosen question.
6. Use the [programme work graph](WORK_GRAPH.md) for cross-task dependencies and the [R01 preparation notes](../experiments/R01/PREPARATION.md) for the current draft comparison and known examples.

The bootstrap includes a record framework, a graph contract and known instrument examples. Determine the exact implemented status from the current brief and tests. Do not infer completion of a scientific benchmark from the existence of files or a green structural validator.

## Scientific distinctions to preserve

- A law, an assumption, a parameter, a degree of freedom, a field and an observable are different objects. Their counts are not interchangeable.
- An algebraic rewrite, a derivation, a limit, an approximation, a shared structure, a shared input, dynamic coupling and statistical correlation are different relations.
- Quantities have meanings, units, domains and model-dependent roles. Include scale and scheme when a coupling or parameter requires them. Record the initial and boundary conditions needed to produce a specific prediction.
- A local sensitivity matrix describes the specified model and point. Its rank is not a count of the fundamental ingredients of nature. Similar derivatives at one point do not prove a global relation.
- A concise generator must be assessed together with its rules, decoder, fitted parameters, imported information and residuals. Choosing units or encoding a table in a number does not by itself explain the data.
- Structural checks, numerical agreement, symbolic verification and empirical validation are separate evidence levels. A finite set of numerical checks does not prove a general identity.
- Reused upstream evidence and re-executed code share provenance. Label what is a reproduction, what is a new implementation and what has an independent data source.

## Upstream responsibilities

**SEED**, available through the direct reference `related/SEED`, owns the earlier generator, parameter and decoder investigations. Read the pinned files on reusable equation fragments and limit relations before proposing those analyses as new work:

- `findings/F005-laws-are-compressible-by-shared-pieces.md`
- `findings/F006-limit-relations-between-laws.md`

The owner recalls an earlier promising candidate and an incomplete list of roughly twenty-two items. Its exact identity remains an investigation. Do not equate that recollection with twenty-two decoders, independent parameters or fundamental laws. Inspect the historical candidate, code and report before choosing it as a baseline.

**AVED**, available through `related/AVED`, supplies a specific conditional scalar-potential model. Read its pinned `HYPOTHESIS.md` and `proofs/C-0058.md` before extending that branch. Its local double-zero structure uses a logarithmic energy-scale variable. Do not identify it with physical time or assume a local expansion remains valid globally. Reduced dependence of selected observables on microscopic parameters does not establish that the microscopic fields are absent.

The gitlinks and dependency document specify exact upstream revisions. Initialize direct dependencies selectively; do not recursively clone every upstream relationship. Any further engine or physical-domain project needs a concrete use case and interface before becoming a required dependency.

Follow [D-0004](../decisions/D-0004.md) when a concrete task requires concurrent work in a submodule. Record the upstream deliverable, the SEED-G integration point and the checks for each. GERG is permanently frozen and may be cited only as a read-only source at a fixed revision.

## Immediate assignment: prepare the bounded pilot

For the owner's recollection of “clues” and a “formula framework,” see the [electron and historical leads review](../reviews/2026-12-11-electron-leads-review.md). It distinguishes pinned SEED leads and framework records from the preview of a new conversation. The full electron proposal and the identity of the earlier framework remain unresolved. Keep the electron thread exploratory under Q-0005 while preparing R01.

Take the next open pilot question through **corpus design and protocol freeze**. The intended initial budget is approximately twenty to thirty equations distributed across oscillator, transport, atomic and AVED examples. This is a practical budget, not a census of physics or a statistical power claim. Adjust the allocation transparently before observing evaluation results.

While T-0011 awaits the author's evaluator choice, advance source inventory and draft case design in T-0002. Apply the choice before independent review and freeze. The known diffusion rehearsal and the historical SEED trace are development material. The AVED remainder control is a candidate for review under T-0004.

Produce the following artifacts within the repository's existing formats:

1. **Corpus manifest.** Give each selected object its source locator, provenance, physical context, family labels and inclusion reason. Distinguish equations from measured observations and derived constants.
2. **Control catalogue.** Include known valid derivations and deliberately invalid proposals. Controls should expose missing constitutive laws, missing domain conditions, incompatible variable meanings, unsupported inversions, or confusion between analogy and physical identity.
3. **Input accounting.** For each branch, list assumptions, physical parameters, units, external context, fitted quantities and observables. State which inputs the proposed decoder imports.
4. **Preregistered plan.** Freeze eligible relations, allowed transformations, validation method, comparison baseline, null construction if relevant, split rules, resource budget and interpretation of failure or inconclusiveness before the confirmatory run.
5. **Handoff.** Name the next reproducible command and remaining blockers. Keep a proposed rule separate from an implemented check and a checked relation separate from an empirical result.

Group related formulas and duplicate representations when creating splits. A randomly shuffled formula list can leak the same family into training and evaluation. Historical textbook controls are already known to agents; call them instrument tests. A new source or held-out family can measure transfer under the declared protocol, but do not describe an LLM as blind to widely published physics.

If the corpus or criteria have already been frozen in the current repository, preserve that snapshot and continue its authorized next step. Do not restart a completed preparation stage or silently replace a preregistration. Read the relevant intervening records first.

## Working and validation commands

The normal bootstrap checks are:

```sh
python init.py
python graph.py validate
python graph.py summary
python build.py --check
python build.py --test
```

Run `python build.py` after changing record or presentation sources. Use `python graph.py export --format mermaid --output build/graph.mmd` to generate a view for inspection. Use `python research.py check ID` to execute the evidence named by a particular claim. Replace `ID` with an existing identifier.

Respect the active branch and record reservations. One coordinator owns record creation and integration; parallel writers receive disjoint file packets. Submit work to an independent reviewer. Generated files are rebuilt from their sources. Follow the normal version-branch and release process once the initial draft bootstrap has been published; the owner's setup request is not blanket authorization for future changes of scientific scope.

## Expected report

Lead with what was established or remains unresolved. Then report the affected records, source revisions, commands actually run and observed outcomes, limits of the evidence, and one recommended next question. Report a missing calculation as missing, a failed test as failed, and an inconclusive analysis as inconclusive. Keep software readiness separate from claims about physics.

Successful completion of this assignment prepares a defensible pilot. It does not establish a universal SEED, eliminate a field, or validate every physical equation represented in the atlas.

## Proposed follow-up: physical sector separation

Read [PSS](physical-sector-separation.md) after the R01 pilot. Attach it to Q-0003/Q-0004/Q-0005 with the normal record workflow; preserve the R01 freeze and generated files. It proposes a finite cross-sector test, not a result or new formulation.
