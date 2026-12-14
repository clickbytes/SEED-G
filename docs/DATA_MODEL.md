# Graph data model and executable contract

> The current schema remains unchanged. Candidate, parameter-ledger, calibration and experiment metadata are proposed as separate versioned sidecars in [CANDIDATE_INTERCHANGE.md](CANDIDATE_INTERCHANGE.md).

The graph instrument records equations, quantities, contexts and observations with
typed relations. It validates **document structure and declared safeguards**. It
does not prove an equation, certify its provenance, discover a generator or
validate a physical theory.

The bootstrap examples are known textbook controls. They are not a preregistered
blind corpus, new physical results, or independent replications of SEED or AVED.

## Files and commands

The exchange format is UTF-8 JSON, version `seed-g.graph/1`. The structural
contract is [graph.schema.json](../schemas/graph.schema.json). The focused
standard-library validator reads this schema and adds the reference and policy
checks described below. It is not a general JSON Schema engine.

```sh
python graph.py validate
python graph.py summary
python graph.py validate data/graphs/diffusion.json
python graph.py export data/graphs/diffusion.json --format mermaid --output build/diffusion.mmd
python graph.py export --format mermaid --output build/graph-instrument.md
python -m unittest tests.test_graph
```

With no file arguments, commands select `data/graphs/*.json`. All selected files
must validate before an export is written. Export accepts a separate `.mmd` or
`.md` path; a Markdown export wraps the diagram in a Mermaid fence. Graph IDs must
be unique across the selected files. For a readable inspection, export one small
family at a time; the complete graph export is an instrument view, not a finished
publication layout.

`graph.py` returns zero for structurally valid inputs and one for rejected inputs.
This process exit code is not a verdict about the physical claims. The summary
lists authored verification labels explicitly as metadata.

## Document structure

| Field | Meaning |
| --- | --- |
| `schema_version` | Exact exchange-format identifier. |
| `id`, `title`, `description` | Identity and scope of this graph document. |
| `purpose` | `known_instrument_fixture`, `research_case`, or `negative_control`. |
| `sources` | Source IDs, titles, URIs, reading levels and locators. |
| `contexts` | Named model contexts with descriptions of their scope. |
| `nodes` | Typed physical/mathematical objects. |
| `relations` | Explicitly typed links, including joint-premise links. |

Identifiers start with a lowercase ASCII letter and contain lowercase letters,
digits, periods, underscores or hyphens. Within a document, identifiers are unique
across sources, contexts, nodes and relations. JSON object keys may not be
duplicated. Non-finite numeric values, including exponent overflow when parsed
as a floating-point number, are rejected. Unknown properties are rejected so a misspelled field does not vanish
silently. Strings required as text must be non-blank; the local validator is
stricter than JSON Schema's character-count `minLength` for whitespace-only text.

## Nodes: four kinds, with roles kept in context

Every node has `id`, `kind`, `label`, `context`, `meaning`, `domains`, `families`,
`expression` and `provenance`.

| Kind | What it represents |
| --- | --- |
| `law` | Equation, definition, constitutive law, or mathematical rule. Its description states which. |
| `quantity` | A physical quantity in a named model context, including a constant, parameter, state or observable. |
| `condition` | Assumption, domain restriction, regime, or initial/boundary condition. |
| `observation` | Measurement or other observed result. A future empirical adapter must add a separate dataset manifest; text alone is not data validation. |

`domains` and `families` are overlapping tags, not assertions about fundamental
physical ancestry. `expression` is inert text and may be empty for non-equation
objects. The tool never calls `eval`, `exec`, a symbolic parser, or network APIs
on expressions.

A quantity requires `quantity.role` and `quantity.unit`. Roles are `state`,
`input`, `derived`, `observable` and `unit_convention`. These roles apply in that
node's named context. When the same physical quantity has a different role in a
different model, use a separate contextual node and an explicit relation. A
shared symbol alone does not establish identity. Units are recorded as text;
dimensional consistency is not yet mechanically checked.

Every node and relation has at least one provenance object containing a resolving
`source` ID and a non-blank `locator`. Source reading levels are `fulltext`,
`abstract`, `extract`, `secondary` and `not_read`. Graph-local source keys are
distinct from the research framework's source records. The fixture keys can be
cross-referenced from source records without changing the research ID ledger.

## Relations and AND semantics

Each relation contains `id`, `kind`, `label`, `context`, non-empty `inputs` and
`outputs`, `conditions`, `statement`, `scope`, `verification` and `provenance`.
Inputs and conditions are a **joint set of prerequisites**. Alternative ways to
derive one output are separate relation objects. They are not alternative members
of one `inputs` array.

| Kind | Interpretation and required extra information |
| --- | --- |
| `derivation` | Output follows from the joint premises in the stated conditions. Requires explicit condition nodes. |
| `equivalence` | Proposed or checked reversible representation under stated domains. Requires conditions and an explicit `mapping`; a numerical or empirical check alone cannot certify this relation. |
| `approximation` | Conditional approximate relation; requires conditions and a `validity` statement addressing regime/error. |
| `limit` | Limiting relation; requires conditions and a `validity` statement specifying the path/domain. |
| `analogy` | Structural correspondence; requires explicit mappings while preserving different physical meanings. |
| `uses` | Variable/parameter incidence. It does not derive the law in which the quantity appears. |
| `coupling` | Relations used together in a physical model; cycles are representable. |
| `correlation` | Statistical association; requires a `data_basis` identifying the dataset or distribution. It does not imply causation. |
| `hypothesis` | Untested proposed relation. Its verification status remains `unverified`; a tested reformulation receives a new relation/record. |

A mapping contains `from`, `to` node IDs and a `rule` describing the map and its
domain. Cross-context derivations, equivalences, approximations and limits require
such a mapping. The contexts of all inputs, outputs, conditions and the relation
itself are included in this check. The tool checks mapping presence and references; it does not prove
bijectivity or compatibility of physical interpretations. No equivalence classes
are collapsed in the bootstrap instrument.

### Diffusion example

The relation `relation.derive_diffusion` in
[diffusion.json](../data/graphs/diffusion.json) takes both the source-free
continuity equation and the Fick flux law as inputs. Constant positive diffusivity,
smooth fields and absence of sources are explicit conditions. The resulting
diffusion equation still needs initial and boundary data for a particular solution.
Conservation alone does not supply the flux law. The source is Feynman II.12,
sections 12-4 and equations 12.20–12.22, specialized to zero sources and constant
diffusivity.

### Oscillator example

[oscillators.json](../data/graphs/oscillators.json) preserves the contexts of a
mechanical spring and an LC circuit. Its correspondence maps displacement to
charge, mass to inductance and stiffness to **inverse** capacitance. It is tagged
`analogy` to preserve the distinction between exact equation-form correspondence
within ideal models and identity of physical systems. The input parameter values
and initial conditions have not been derived. The source is Feynman I.23,
section 23-3 and table 23-1.

## Verification metadata

The allowed statuses are `unverified`, `manual_checked`, `symbolic_checked`,
`numerical_checked` and `empirical`. Every status has a `method`; checked statuses
also require non-empty `evidence` locators.

These are author-supplied labels. Their presence does not mean the CLI has run a
symbolic proof or read an experimental dataset. In the initial fixtures,
`manual_checked` records inspection against the named textbook extracts. Future
symbolic and numerical jobs must generate their own reproducible reports before
those labels are used.

## What is enforced now

- Schema version, types, enum values, required properties and non-blank text.
- Unique identifiers and array items; resolving source, context and node IDs.
- Quantity role/unit metadata and typed condition references.
- Non-empty premises and explicit conditions for derivations and exact/limiting
  relations; an output may not be its own immediate input or condition in these relations.
- Explicit mappings for analogies/equivalences and cross-context reasoning.
- Evidence locators for checked labels, a data basis for correlations, and
  validity statements for approximations/limits.
- Rejection of exact-equivalence claims based only on numerical or empirical
  checking.
- Deterministic export with joint relation nodes and escaped labels.

## What remains unimplemented

There is no unit algebra, symbolic verification, theorem prover, global proof-cycle
analysis, automatic evidence replay, source-download verification, uncertainty
propagation, statistical test, autonomous relation search or generator scoring.
A declaration can be structurally complete and physically wrong. In particular,
the instrument cannot infer that an author omitted an unstated premise.

Add these capabilities through preregistered instrument and research iterations.
Do not silently expand the meaning of `validate`. An incompatible exchange-format
change requires a new schema version and an explicit migration. Retain the old
documents and the provenance of migrated ones.
