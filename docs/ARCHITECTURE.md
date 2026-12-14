# Architecture and information flow

> Planned extension: maintain research scheduling metadata separately from physical dependency graphs; candidate and experiment sidecars are described in [CANDIDATE_INTERCHANGE.md](CANDIDATE_INTERCHANGE.md). This does not change the implemented graph contract.

SEED-G represents how models use information and how relations between models are justified. It does not impose a universal physical root. The minimal object vocabulary is **law**, **quantity**, **condition**, and **observation**; source records and named contexts give these objects their meaning.

```mermaid
flowchart TD
    A["Primary sources and measurements"] --> D["Typed graph and provenance"]
    B["SEED methods and decoder history"] --> D
    C["AVED case and assumptions"] --> D
    D --> E["Structural validation"]
    E --> F["Documented relation checks"]
    F --> G["Dependency and parameter views"]
    F --> H["Failures and unresolved premises"]
    G --> I["Bounded generator comparison"]
    H --> I
    I --> J["Research records and next question"]
```

The diagram is a proposed workflow. The bootstrap implements graph structure checks and export; general relation checking and generator comparison remain planned. See [ROADMAP.md](ROADMAP.md) for milestones and [DATA_MODEL.md](DATA_MODEL.md) for implemented fields.

## Independent views of the same graph

1. **Physical domains:** mechanics, electromagnetism, gravity, atomic/nuclear physics, statistical physics and other tags.
2. **Mathematical families:** oscillation, transport, eigenproblems, equilibrium, field equations, limits and local critical behavior. Tags overlap and are not a list of independent laws of nature.
3. **Derivations:** jointly necessary premises, operations, conditions, and outputs. A tree is a projection for inspection, not the canonical storage model.
4. **Parameter accounting:** independent model inputs, derived quantities, external calibration, context, and solver/decoder imports.
5. **Dynamic coupling:** models that must be solved together. Cycles here are permitted and kept apart from proof dependencies.
6. **Measurement and uncertainty:** prediction-to-data comparisons and shared data lineage; statistical dependence has a declared population or distribution.

## Internal module boundaries

The initial `src/seed_g/` package owns the graph instrument. Future modules should have narrow contracts:

| Proposed responsibility | Input | Output | Admission condition |
| --- | --- | --- | --- |
| Corpus importer | A pinned source and extraction recipe | Candidate typed records with locators | Source reading and parser error audit |
| Symbolic adapter | Trusted typed expressions, assumptions, operation | Result, proof obligations, inconclusive/failure state | Positive and negative controls for that operation |
| Numerical adapter | Model, parameter context, solver settings | Values, errors, sensitivities and run manifest | Independent reference and convergence checks |
| Equivalence view | Justified, domain-compatible equivalences | Classes with recoverable transformations | No analogy/approximation promotion |
| Dependency accounting | Target observations and approved relations | Required inputs and unresolved premises | AND/OR semantics and context preservation |
| Generator evaluator | A frozen candidate, decoder and target set | Fit, independent predictions, total description cost | Preregistered coding grammar and baselines |
| Explorer | A validated graph export | Filtered views with source/evidence panels | The view never mutates scientific status |

These are responsibilities, not mandatory new services or repositories. Implement a module when the next registered experiment needs it.

## What SEED-G will count

Count supplied physical parameters, auxiliary decoder rules, model choices, initial/boundary data and approximation costs explicitly. Keep the reusable rule library and arbitrary fitted constants visible. A one-number encoding of a large table does not reduce the information required if the decoder or number precision carries that table.

Compare several-root descriptions with any one-root candidate under the same grammar, target population and search budget. Topological connectivity, many outgoing edges, shared syntax, or a low-rank local sensitivity matrix alone is not evidence that a single physical origin has been found.
