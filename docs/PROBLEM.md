# The problem SEED-G investigates

## Purpose

SEED-G studies the relationships between physical models, their equations, the quantities they use, and the observations they predict. Its immediate product is an inspectable map of those relationships. Its longer research question is whether a bounded collection of models can be reconstructed from a smaller, reusable set of rules and independent inputs.

The programme begins with a practical question:

> What information must be supplied to reproduce this prediction, and which of that information can already be obtained from another part of the map?

A common mathematical form is a useful lead. Establishing a physical derivation requires additional work: identifying the variables, matching their meanings, preserving assumptions, and showing that the proposed transformation is valid in the stated domain. Establishing a new physical prediction requires a further comparison with evidence that was not used to construct it.

This document defines the research problem and its boundaries. [RESEARCH_PROTOCOL.md](RESEARCH_PROTOCOL.md) specifies how it is tested; [DATA_MODEL.md](DATA_MODEL.md) defines the implemented graph format; [EXAMPLES.md](EXAMPLES.md) illustrates the intended readings. The current formulation belongs to [HYPOTHESIS.md](../HYPOTHESIS.md), and the current research status comes from the records and [generated brief](../build/BRIEF.md).

## Why a map is needed

Lists of equations conceal several different relationships. One formula may define a symbol used in another. Two equations may express the same model in different coordinates. A limiting case may discard a parameter. Several predictions may depend on the same measured input. Two systems may share an operator while representing different physical quantities. A pair of dynamical equations may also be coupled and require a simultaneous solution.

Treating all of these relationships as an unlabelled arrow creates apparent explanations without showing what was assumed. The problem becomes particularly acute for a proposed **seed and decoder**. A short seed can appear to explain many outputs when the decoder already contains measured constants, fitted coefficients, special-case rules, or a table of the desired answers.

SEED-G makes those imports visible. For a prediction, its record should distinguish:

- rules supplied by the candidate generator;
- parameters imported from measurements or another model;
- preparation, geometry, and initial or boundary data of the particular system;
- transformations and approximations performed by the decoder;
- the observable definition and the measurement used for comparison.

The aim is to reduce independent information while retaining predictive content. Producing more named outputs does not necessarily achieve that reduction.

## The bounded research question

For a versioned corpus and a declared transformation grammar, can a reusable representation recover valid relationships, reject specified invalid relationships, and describe the corpus more economically than appropriate baselines? Can those reusable structures transfer to an additional family or source without adding a separate rule for every answer?

The stronger physical question is whether an additional constraint or generator reduces the number of independently supplied physical parameters and yields a successful independent prediction. The initial mapping instrument does not answer that stronger question by itself.

Several outcomes are legitimate:

1. A useful shared structure exists within a family but does not transfer.
2. The same mathematical method applies across families while their physical inputs remain independent.
3. A proposed relation fails because its domains, assumptions, or measurements are incompatible.
4. A compact generator improves held-out performance under the registered comparison.
5. The tested corpus is best represented by several independent roots.

The number of roots is an output relative to the chosen representation, corpus, and criteria. Adding a node labelled “universe” above every equation supplies no evidence for a common physical origin.

## Four kinds of object

| Object | Information it carries | Example |
| --- | --- | --- |
| Law or rule | Equation, symbol meanings, model and source | A balance law or a spectral equation |
| Quantity | Definition, dimensions, units and role in a model | Mass, temperature, a coupling, an observable |
| Condition | Domain, regime, symmetry, approximation or preparation | Constant transport coefficient; a boundary condition |
| Observation | Measurement or predicted result, uncertainty and provenance | A transition frequency or measured response |

“Parameter”, “constant”, “state variable”, and “observable” are roles a quantity can have in a particular model. A derived output of one calculation can become an input to another. A running coupling requires its scale and convention; a material coefficient requires the material and state to which it refers.

Metadata must preserve these meanings. Renaming a variable is permitted only with a documented mapping. A scalar temperature, vector electric field, and operator cannot become interchangeable merely because their printed symbols have been replaced by the same placeholder.

## Families on two axes

Physical domains and mathematical structures are separate classifications. A model can carry several labels on either axis.

| Physical-domain view | Structural view that may cross it |
| --- | --- |
| Mechanics and circuits | Oscillation, damping, linear response |
| Thermal and particle transport | Balance, constitutive response, diffusion |
| Fields and continuum models | Spatial operators, sources, boundary problems |
| Atomic and molecular systems | Eigenvalue problems and scale relations |
| Statistical descriptions | Ensembles, distributions and collective observables |
| Critical and effective models | Local expansions, limits and scale dependence |

These are working categories, not an asserted inventory of nature. The correspondence between mechanical and electrical oscillators is a standard example of shared mathematical structure. Electrostatic analogues likewise demonstrate both the usefulness and the limits of moving solutions between physical contexts. See the selected sections of [Feynman I.23](https://www.feynmanlectures.caltech.edu/I_23.html) and [Feynman II.12](https://www.feynmanlectures.caltech.edu/II_12.html).

## The relationships are typed

An **equivalence** preserves the represented relation under explicit domain conditions and a suitable reversible mapping. A **derivation** requires all its premises together. An **approximation** declares a regime and a controlled error or an explicit unresolved error estimate. A **limit** specifies what changes, what is held fixed and the path of approach. An **analogy** records a structural correspondence without promoting it to physical identity.

Additional relationships record shared inputs, dynamical coupling, statistical correlation and hypotheses awaiting evaluation. A correlation requires a dataset or probability model. It cannot be computed meaningfully from a list containing one value of each unrelated constant.

Some derivations require several premises simultaneously. Those are AND relationships, represented as directed hyperedges or explicit derivation objects. Alternative sufficient derivations remain separate alternatives. Tree diagrams are projections of this richer structure. Dynamical coupling can contain feedback cycles; that graph is distinct from a graph of proof dependencies.

Equation rearrangement does not establish a causal direction. Squaring can introduce extra branches, differentiation can discard an integration constant, and a reciprocal is undefined at zero. A change of sign, exponent, spacetime dimension, or quantization rule can define a different model. The protocol must establish the obligations of each operation before using it as a bridge.

## What “simpler” must mean

The project distinguishes five quantities that are often conflated:

| Quantity | What it counts |
| --- | --- |
| Independent parameters | Values still free within a specified model and parameter domain |
| Physical degrees of freedom | Independent state information after relevant constraints and redundancies |
| Fields in a representation | Objects used by a particular description |
| Laws or equation records | Items selected for the corpus |
| Independent observational constraints | Information supplied by the chosen measurements and their covariance |

None of these counts can be substituted for another without an argument. Removing a redundant field variable can simplify a representation while preserving the physical degrees of freedom. A small sensitivity rank can instead indicate that the selected observables fail to constrain the selected parameters locally.

For a computational candidate, a useful accounting target is

\[
L_{\mathrm{total}}=
L(\text{generator})+
L(\text{decoder and grammar})+
L(\text{independent parameters})+
L(\text{context})+
L(\text{residuals}).
\]

The coding convention, common background knowledge and treatment of shared context must be fixed for a comparison. The search budget and selection procedure are reported separately and included where the chosen model-selection method requires them. This is a declared operational description length, not a computation of an absolute shortest description of nature.

An arbitrary real number containing the answers in its digits is not an economical explanation when its precision and decoding rule are counted. A shared dictionary can still be useful even when it contains only established physics.

## Relationship to SEED

SEED already contains relevant predecessors. Its [F005 record](https://github.com/clickbytes/SEED/blob/69425004d1baec92c87928e0598b3451e6bcff36/findings/F005-laws-are-compressible-by-shared-pieces.md) examines compression by repeated expression fragments, with limitations on cross-source transfer. Its [F006 record](https://github.com/clickbytes/SEED/blob/69425004d1baec92c87928e0598b3451e6bcff36/findings/F006-limit-relations-between-laws.md) examines limit relations and records the restricted replication evidence. SEED-G should preserve these limitations when importing their methods or examples. Reusing an upstream result is not independent replication.

The [iteration 123 report](https://github.com/clickbytes/SEED/blob/69425004d1baec92c87928e0598b3451e6bcff36/docs/iterations/iter-123-report.md) labels its table as **22 observables**. That is not a census of 22 decoders or 22 fundamental parameters. Its revised conclusions concern local sensitivities in a selected, approximate model, and the report distinguishes revisions made after results were inspected.

The earlier candidate recalled by the project owner has not yet been uniquely identified. Recovering its exact formula, implementation, input basis and evaluation outputs is a separate task. No newly selected candidate may silently replace it in a retrospective comparison.

## Relationship to AVED and field hypotheses

AVED supplies a detailed conditional model to audit. Its pinned [hypothesis](https://github.com/clickbytes/AVED/blob/d17643a4955079bcaeb43b0497193840912726e8/HYPOTHESIS.md) and [C-0058 derivation](https://github.com/clickbytes/AVED/blob/d17643a4955079bcaeb43b0497193840912726e8/proofs/C-0058.md) distinguish assumed criticality, valley-following conditions, local mathematical consequences and remaining questions. They do not establish that familiar microscopic fields do not exist.

A proposed field replacement must state what changes: representation, effective description, independent degrees of freedom, or fundamental ontology. Models agreeing on a restricted set of observables can remain indistinguishable by those observables. A discriminating prediction is required to prefer one physical account. The same rule applies when an effective field is conjectured to emerge from another description.

SEED-G therefore keeps field-emergence hypotheses as explicit candidate branches. It does not build their truth into the graph schema.

## Deliverable and boundary

The initial deliverable is a reproducible research compendium with a graph format, inspectable known examples, checks for structural integrity, and a protocol for further scientific validation. A valid graph file means its representation passes the implemented checks. It does not mean every equation is true, every claimed derivation is proved, or a common seed has been discovered.

The project becomes scientifically stronger by adding documented proof obligations, independent controls and successful out-of-sample tests. The next steps and their stopping conditions are in [ROADMAP.md](ROADMAP.md).
