# Roadmap and completion gates

> M4/M5 extension: implement candidate/experiment sidecars and scoped UV development cases according to [candidate interchange](CANDIDATE_INTERCHANGE.md), only after the existing R01 gates. No milestone is completed by this documentation.

## Two tracks of progress

SEED-G has an engineering track and a scientific track. A working loader, graph validator or diagram exporter is an engineering result. A verified relation between known equations is a mathematical result within stated assumptions. A successful independent physical prediction requires an additional empirical evaluation.

Report these tracks separately. The number of stored equations does not measure the percentage of physics explained. The current state belongs to the permanent records and [generated brief](../build/BRIEF.md); this document defines the milestones and their gates.

| Milestone | Main deliverable | What completion means |
| --- | --- | --- |
| M0 — Bootstrap | Research framework, graph contract, sourced fixtures and commands | The declared engineering checks pass and the published revision is verified |
| M1 — Pilot corpus | Frozen corpus, controls, source ledger and evaluation plan | The pilot is eligible to run under a recorded protocol |
| M2 — Instrument evaluation | Error ledger for known relation recovery and rejection | Measured capabilities and failure modes are reported |
| M3 — Cross-family transfer | A reusable method tested on frozen additional families/sources | Transfer is measured without answer-specific changes |
| M4 — Decoder and parameter audit | Explicit independent-input accounting for selected models | Imported information and unresolved parameter directions are exposed |
| M5 — Candidate generators | Budgeted comparisons of alternative generators and forests | A bounded hypothesis receives a documented result |
| M6 — Independent physical tests | Predictions and discriminating observations | Physical claims receive evidence beyond reconstruction of known examples |

These are dependencies, not promised outcomes. A negative result at one stage may close a direction while leaving the mapping instrument useful.

## M0 — Reproducible bootstrap

The delivery includes the problem statement, evidence rules, data model, source references, and a small set of known instrument fixtures. The inherited research framework maintains questions, tasks, decisions, sources, claims and iterations. Graph tooling has its own documented scope.

M0 is complete only after the actual build, graph checks and appropriate tests have been seen to pass, and the remote repository is verified to contain the intended revision. A hand-written “complete” label is insufficient. Infrastructure publication carries no claim that the larger pilot has run.

The fixtures should expose multi-premise derivations and the distinction between a physical correspondence and a shared mathematical form. A documented unsupported semantic check is preferable to a false claim of general proof verification.

## M1 — Freeze the pilot corpus and controls

Select approximately 20–30 laws or model equations from oscillator, transport, simple atomic and AVED families. The number is a practical budget; finalize the corpus from inclusion criteria. Definitions, assumptions and observations are additional graph objects, not extra laws counted to reach a target.

For each entry, capture the source version, reading level, equation locator, variable meanings, regime and imported data. Before splitting, group duplicates, equivalent forms and closely related parent/generalization pairs. Separate development fixtures from the controls used for evaluation.

Complete the experiment record described by [RESEARCH_PROTOCOL.md](RESEARCH_PROTOCOL.md), including exact comparison rules, stopping conditions, source/family partitions and resources. The initial documentation is a design, not retroactive preregistration. The pilot becomes registered only when its finalized plan and input manifest are fixed before evaluation.

**Exit:** another contributor can identify every eligible case and reproduce the intended evaluation without the conversation history. **Stop:** the corpus cannot be sourced or the proposed comparison lacks meaningful positive/negative controls; resolve that problem before increasing scope.

## M2 — Measure the instrument

Evaluate explicit known relations and plausible errors. Record each accepted, rejected and unresolved edge with its reason. Separate structural-file failures from semantic or physical failures. Report denominators by family and relation type.

A review checks for hidden premises, untracked units, invalid inversion and unjustified evidence promotion. Numerical coincidences must not be labelled exact identities. Known examples that were selected with their answers in view remain instrument checks.

**Exit:** the capabilities, unsupported operations and recurring errors are documented, and the agreed contract controls behave correctly. **Stop:** the system accepts known-invalid relations as established results. Correct the representation or verifier and rerun only the affected registered evaluation with a documented amendment.

## M3 — Test transfer and comparison baselines

Freeze the reusable grammar and evaluate an additional physical family or independent source. Compare with simple alias removal, independent formulas and a dictionary of known pieces. If the method needs a bespoke rule for each held-out answer, record that cost and classify the outcome accordingly.

Use source-aware and family-aware partitions. A third publication repeating the same derivation is not necessarily independent evidence. With an LLM, acknowledge prior exposure to public textbook material; avoid calling such a test genuinely blind.

**Exit:** a transfer result is reported with its uncertainty, coding choices, search budget and strongest competing explanation. Passing is not required for honest completion. **Stop:** evaluation data influenced candidate selection without disclosure; redesign a future test and retain the exploratory run as such.

## M4 — Audit decoders and independent inputs

Recover the earlier SEED candidate mentioned by the owner from an exact artifact or revision. Preserve it as a historical baseline before constructing a new version. The historical table with 22 observables is a lead to inspect, not proof of the recalled candidate's identity or completeness.

For selected models, trace each output to its source rules, free parameters, measured inputs, context and decoder choices. Identify outputs that are algebraically dependent or share the same calibration. Add local sensitivity analysis only with explicit coordinates, reference point and numerical method.

In AVED, audit the conditional steps from criticality assumptions to local expansions and observable predictions. Keep the scope of each approximation and unresolved valley-following assumptions visible. Consult the pinned upstream records when applying these steps.

**Exit:** the project can state what information it has compressed, what remains externally supplied, and which observations would reduce the remaining ambiguity. **Stop:** an apparent reduction comes solely from reclassifying a fitted value as fixed background knowledge.

## M5 — Compare candidate generators

Candidate roots may be a scalar, a small parameter vector, an operator, a geometry, a discrete rule, or several family-specific models. Each is evaluated under declared representation and decoder costs. The baseline set includes a forest; one common root is not required by the evaluation.

Measure reconstruction and transfer on frozen targets. If a candidate asserts a lower-dimensional physical parameter manifold, state the new constraints explicitly; a sensitivity calculation in an unconstrained baseline model does not itself rule such a manifold in or out.

**Exit:** a candidate receives a result confined to its tested domain and comparison. **Stop:** complexity moves into hidden tables, unconstrained precision, arbitrary spectral assignments or unregistered selection among many candidates.

## M6 — Seek independent physical consequences

A candidate that survives prior stages must specify a prediction not consumed by its calibration or selection. Record how competing models differ and which available observation or feasible future measurement can discriminate between them. Propagate uncertainty and model approximation errors.

Field-emergence hypotheses are considered here through explicit alternative descriptions and their consequences. Counting fewer fields or writing a more compact equation alone does not settle ontology.

**Exit:** a documented empirical result, an honest observational degeneracy, or a concrete statement of what evidence is missing. **Stop:** the claimed novelty is only a known identity or a post hoc fit. Move it to the appropriate earlier evidence level.

## Work allocation and handoff

The orchestrator maintains scope, identifiers, source pins and integration. Domain readers extract equations and assumptions with locators. Implementers build only the assigned capability. Independent reviewers inspect both implementation failures and scientific overclaims. The governing rules and publication authorization remain those in [AGENTS.md](../AGENTS.md).

Every handoff identifies the exact revision, current question, commands already run, observed failures, unresolved assumptions and next bounded action. An unresolved branch is recorded before another branch is opened. Broader computation and additional dependencies are introduced only to resolve a demonstrated need in these milestones.

The immediate next research action after bootstrap is M1: finalize a small eligible corpus and meaningful controls. The goal is to make the first evaluation interpretable before making the graph large.
