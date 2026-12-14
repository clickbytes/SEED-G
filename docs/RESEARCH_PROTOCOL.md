# Research protocol

> Additional proposed controls: distinguish calibration/validation/reserved targets, trace matching inputs, count model-selection and decoder information, and scope negative evidence. See [candidate interchange](CANDIDATE_INTERCHANGE.md).

## Scope and status

This protocol governs experiments on equation relationships, independent inputs and candidate generators. Repository and record procedures remain defined by [AGENTS.md](../AGENTS.md). The scientific question is defined in [PROBLEM.md](PROBLEM.md).

The bootstrap examples are public, familiar, deliberately selected instrument fixtures. Their answers are already known to the contributors. Passing them demonstrates specified behaviour of a tool; it does not constitute a blind benchmark, independent discovery, or confirmation of a universal generator. The larger pilot described below must acquire its own frozen manifest, controls and iteration record before it is treated as a registered experiment.

## Evidence levels

Each result identifies what was actually checked:

| Level | What it can establish | What it does not establish alone |
| --- | --- | --- |
| Structural validation | References, required fields and implemented representation constraints are satisfied | Correct physics or a sound proof |
| Manual derivation review | A reviewer has examined stated steps and assumptions | Machine-checked correctness or empirical agreement |
| Symbolic check | A specified mathematical obligation holds under the solver's supplied assumptions | All unstated domain conditions or physical interpretation |
| Numerical check | The stated computation agrees at specified points and tolerances | A general identity or validity outside the sampled domain |
| Empirical comparison | A model's prediction is compared with identified observations and uncertainties | Uniqueness of the model's ontology |

The graph's verification metadata is a claim about a check, not an automatic promotion between levels. An LLM's confidence is not an evidence level. Unknown validity remains visible.

## The unit of work

One experiment addresses one question under one declared comparison. Before running its evaluation, the responsible agent prepares:

1. A question and prediction in the repository's permanent records.
2. The eligible models, quantities, relations and physical regimes.
3. A manifest of input files, source revisions, checksums and licences.
4. The transformation grammar and independent parameter basis.
5. Positive controls, negative controls and comparison baselines.
6. Evaluation partitions, metrics, stopping rule and computation budget.
7. An explicit statement of what each possible result would justify.

The orchestrator reserves record identifiers before assigning parallel work. The evaluator is separated from candidate construction where practical. Roles, files and known prior exposure are recorded. After freezing the plan, changes create a dated amendment; results from the earlier plan remain available.

## Phase A: corpus construction

### Select a finite population

The proposed pilot contains approximately 20–30 laws or model equations across oscillator, transport, simple atomic and AVED families. This is an engineering budget. The final count follows explicit inclusion rules and is frozen in the pilot manifest. No percentage of “all physics covered” is inferred from it.

Keep laws, definitions, fitted response formulas and measurement relations distinguishable. A corpus of quantity definitions has different expected connections from a corpus containing both general laws and their limiting cases. Report these populations separately before any pooled result.

Each entry includes the mathematical expression, symbol meanings, dimensions, domain, assumptions and source locator. For a numerical input, retain the value, unit, uncertainty, convention, energy scale where applicable, and data revision. For observations, retain shared calibration and covariance information when available.

### Preserve source boundaries

Record whether a source was read in full, in an extract, through its abstract, or secondarily. A successful retrieval of a document does not imply it has all been read. Source status follows the record conventions, and the exact passage used is identified.

The source revision of a reused SEED or AVED result is part of the manifest. Copying that result into another repository creates a dependency, not a new experiment. Candidate extraction should retain the upstream assumptions and unresolved issues.

### Group duplicates before splitting

Record aliases, equivalent forms, parent/generalization pairs, and formulas sharing a fitted coefficient. Assign related entries to groups before selecting training and evaluation partitions. A held-out formula written in different letters from a training formula is usually not an independent transfer test.

Public textbook examples are useful controls, but an LLM may have encountered them during training. Report that limitation. A family holdout tests transfer within the chosen setup; a source holdout tests sensitivity to source selection. Neither is automatically a genuinely unseen physical prediction.

## Phase B: candidate construction

Candidate discovery can use literature review, symbolic rewriting, dimensional analysis, graph search and numerical exploration. Every candidate must enter the common relation format before evaluation. Free prose suggesting a link is not an accepted edge.

The relation record identifies the input set, output set, required conditions, transformation, source and verification obligation. All members of an AND premise set are required. Separate sufficient derivations are alternative relation records. An exploratory hypothesis cannot enter an equivalence class merely because it looks plausible.

### Obligations of transformations

| Proposed step | Required information |
| --- | --- |
| Algebraic rearrangement | Nonzero divisors, branches, real or complex domain |
| Variable substitution | Meaning-preserving mapping, invertibility where claimed, transformed units |
| Differentiation or integration | Regularity, constants and boundary data that are lost or introduced |
| Approximation | Small parameter or regime, retained order and error estimate or unresolved error bound |
| Limit | Path, fixed quantities, singularities and whether limiting operations commute |
| Integral or spectral transform | Function space and boundary assumptions; inverse domain |
| Change of effective description | Matching conditions, discarded information, scales and residual terms |
| New exponent, sign or dynamics | A new model proposal unless equivalence is separately established |

Dimensional consistency is necessary for many physical equations but is insufficient to identify a law. Numerical agreement on sampled inputs is a diagnostic. A certificate of exact equivalence requires the relevant mathematical argument, including domains.

An equality-saturation implementation, if later adopted, must receive only justified equality rewrites. The [egg paper](https://arxiv.org/abs/2004.03082) is a software-method reference; the abstract alone does not supply a physically sound rewrite grammar. Analogy, approximation and hypothesis edges remain outside exact equivalence classes.

## Phase C: freeze the candidate and the evaluation

Freeze a candidate revision after exploratory development and before reading its evaluation outputs. Save the input manifest, code revision, grammar, fitted values, environment lock, random seeds where used, and resource limits.

Define what the decoder may know. Common mathematical background can be shared by all competitors, but a candidate-specific lookup table, coefficient, boundary adjustment or exception must be counted. Parameters of the experimental preparation are documented separately from universal model parameters; they cannot be silently reclassified to favour one candidate.

If a result motivates a new coefficient or a broader grammar, that is a new candidate and a new evaluation. The original prediction remains in the record. Retrospective reinterpretations are labelled exploratory.

## Phase D: instrument controls

### Positive controls

Use known relationships with explicit expected outcomes. Suitable controls include the ideal mechanical/LC oscillator correspondence, continuity plus a specified flux law, the distinction between an atomic parameter and a derived atomic scale, and a local double-zero expansion under stated smoothness conditions.

Control construction must be disclosed. A relation written with the expected solution in view tests an instrument's ability to recover that relation; it does not estimate its success rate over unknown physics.

### Negative controls

Use invalid relations that resemble realistic errors:

| Control | Expected rejection or qualification |
| --- | --- |
| Derive diffusion from continuity with no flux law | Missing constitutive information |
| Apply the constant-coefficient diffusion form to spatially varying transport | An omitted term or a narrower domain is required |
| Treat a squared equation as globally equivalent to its unsquared form | Branch/domain information is missing |
| Identify a temperature with an electric potential by relabelling | A structural analogy does not establish physical identity |
| Replace the AVED scale variable by physical time | Variable meaning and model assumptions have changed |
| Count an energy and the same energy divided by fixed Planck constant as independent constraints | The dependency and data provenance must be retained |

Some controls are schema failures; others are scientifically false statements in structurally valid files. Report the two categories separately. A schema validator must not be credited for detecting semantic errors it does not implement.

### Freeze evaluation controls

Development controls may be inspected repeatedly. Evaluation controls are frozen separately and evaluated after the candidate is fixed. Include a range of valid and invalid cases, and record failure mechanisms rather than only a total pass count. Unexpected ambiguous cases are reported as ambiguous, with a stated adjudication procedure.

## Phase E: comparisons and transfer

### Required baselines

Start with simple baselines: independent equations, an explicit dictionary of known shared pieces, and a forest of separate family models. A forced one-root hierarchy must compete against the forest under the same decoder and parameter accounting.

Compare reuse against simple alias removal and dimensional normalization. Otherwise a large improvement may only measure duplicate names or changes of units. For search-based methods, match input access and computational budget, and report variation with budget rather than silently giving the preferred method more attempts.

Null models must address the question actually asked. Shuffling symbol names or operators can destroy dimensions, domains and ordinary algebraic structure. Such a null may be useful for a narrow syntactic question, but cannot automatically support a claim about physical unity. Where feasible, nulls preserve relevant types, dimensions, family composition and source selection. State which invariants each null preserves and breaks.

### Measures

Report at least:

- recovery of eligible known relations, with the denominator and unresolved cases;
- invalid accepted relations and their severity;
- missing or incorrectly inherited assumptions;
- the independent inputs still required by each reconstructed family;
- performance on each frozen family/source partition;
- description length under the registered code and residual model;
- runtime, memory and search budget when they affect the comparison.

An implementation gate can require all deterministic contract controls to behave as specified. A scientific performance threshold requires a population and a justification. A small curated pilot should usually produce a descriptive error ledger before supporting a general statistical claim.

If inferential tests are used, register the statistic, null sampling, effect size, uncertainty, power considerations and treatment of multiple attempts. Do not equate a posterior probability, a description-length difference and a frequentist p-value. Report unsuccessful branches as part of the search history.

## Parameter identifiability and uncertainty

For positive quantities, local logarithmic sensitivities can be defined using fixed reference values:

\[
J_{ij}=\frac{\partial\ln(O_i/O_i^0)}{\partial\ln(p_j/p_j^0)}.
\]

The reference point, parameter basis, constraints, numerical step and singular-value threshold are part of the result. A zero or small derivative is a local statement. Crossing a threshold, moving far from the reference, or adding different observables can change the conclusion. For quantities that vanish or change sign, use a suitable alternative to logarithmic coordinates.

Distinguish a rank estimate from elementwise thresholding; the latter can change matrix rank in misleading ways. Under regular invertible coordinate changes, exact local rank has an invariance property, but a numerical estimate and a metric-based similarity depend on scaling and conditioning. Similar derivative rows at one point do not establish a global functional identity.

Propagate correlated input uncertainty where relevant. Measurements used to calibrate a model cannot also serve as independent validation without an appropriate joint analysis. The [CODATA reference](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf) is a primary starting point for the adjustment of physical constants; each imported quantity must retain its own provenance.

## Interpretation and stopping rules

When a candidate fails, classify the failure: representation error, invalid mathematical step, missing condition, numerical issue, inadequate approximation, incompatible data convention, or unresolved physical discrepancy. The last category does not by itself establish a new field or new interaction.

Stop expanding a branch when its registered budget is exhausted, its required controls fail, or it requires undeclared answer-specific information. Preserve the result and explain what would justify reopening it. Do not compensate for a failed family by adding unrelated successful formulas to a pooled score.

A field-elimination or common-generator claim needs an explicit alternative model, the observables it preserves, the regime it covers and a discriminating test. If both descriptions remain observationally equivalent in that regime, report that non-identifiability.

## Closing an iteration

The closure reports the question, frozen method, observed result, limitations, and decision. It separates implemented capability, mathematical verification and empirical validation. Attach commands and immutable inputs, update the permanent records, and regenerate the public views through the framework.

A reviewer who did not construct the candidate checks whether the conclusion follows at the stated evidence level. The next question is selected because it resolves a specific uncertainty, not because it increases the number of nodes or branches. The roadmap in [ROADMAP.md](ROADMAP.md) defines the staged expansion.
