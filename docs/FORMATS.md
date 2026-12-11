# Authoritative formats and repository layout

## Human explanation and machine data have different jobs

English Markdown with LaTeX is the human explanation. Versioned JSON is the machine-readable graph and experiment manifest. A Mermaid diagram is a generated or explicitly illustrative view. A diagram does not replace the complete premises, contexts and provenance of a relation.

| Material | Authoritative format | Location |
| --- | --- | --- |
| Current research formulation | Markdown | `HYPOTHESIS.md` |
| Problem, architecture, methods and scope | Markdown with source links and equations | `docs/` |
| Claims, questions, decisions, tasks, sources, iterations | Markdown with the boilerplate's restricted frontmatter | `claims/`, `questions/`, `decisions/`, `tasks/`, `sources/`, `iterations/` |
| Permanent research identifiers | Append-only plain-text ledger | `IDS.txt` |
| Bibliography and software citation | BibTeX; Citation File Format | `references.bib`, `CITATION.cff` |
| Graph corpus | JSON matching `seed-g.graph/1` | `data/graphs/`; schema in `schemas/` |
| Reference dependency pins | JSON plus actual Git gitlinks | `integrations/manifest.json`, `.gitmodules` |
| Experiment protocol | Markdown fixed before the confirmatory run | `experiments/<experiment>/PLAN.md` |
| Experiment inputs and run provenance | JSON | `experiments/<experiment>/manifest.json`, run-specific manifests |
| Small tabular outputs | UTF-8 CSV with a companion units/columns description | An experiment's results directory |
| Generated public summaries | Markdown produced by `python build.py` | `README.md`, `TODO.md`, `OPEN_QUESTIONS.md`, `VERSIONS.md`, `claims/README.md`, `build/` |

The detailed graph contract and validator limitations are in [DATA_MODEL.md](DATA_MODEL.md). Do not add a competing YAML graph representation. The frontmatter used by the research framework is a small documented subset (`key: value`, lists as `[a, b]`), not a full YAML parser; [tools/records.py](../tools/records.py) defines it.

## Directory responsibilities

- `src/seed_g/`: reusable graph parsing, validation, summaries and export. Physics-specific assumptions stay in records and corpus entries rather than hidden in a generic parser.
- `graph.py`: graph CLI entry point. `research.py`: research-record CLI. `build.py`: repository validation and generated views.
- `tests/`: software behavior, deliberate failure cases and deterministic fixture checks. A passing test is evidence only for the statement it checks.
- `analysis/`: reproducible scientific scripts. A script that imports scientific packages must name the locked dependency group and be cited by an experiment or claim.
- `experiments/`: protocols, manifests, reviewer notes and retained results. Exploration and confirmation are labelled separately.
- `related/`: read-only upstream inputs at recorded gitlinks. Their source histories remain upstream.
- `templates/`: research-record templates and the experiment protocol template.

## Equation record requirements

A displayed formula alone is insufficient. Preserve its symbol meanings, units/dimensions, independent variable, physical regime, parameter roles, source location, and assumptions. Distinguish an algebraic identity from a dynamical law, a constitutive relation, a definition and a measurement equation. Record scale and convention for running couplings and masses.

Some requirements are represented in structured fields and others in explicit context/prose in the bootstrap. The validator checks only the implemented contract described in DATA_MODEL; it does not infer a complete dimensional analysis or audit omitted physics from prose.

## Relation record requirements

A derivation carries a set of jointly required inputs and conditions. Two alternative derivations are separate relations, not one relation with ambiguous AND/OR semantics. Equivalence needs a specified domain and inverse conditions. Approximation needs its limiting regime and error information or an explicit statement that no bound has been established. A dynamic coupling can form a cycle; it is not a circular proof. A statistical correlation needs a dataset or distribution and its provenance.

Keep the proposed relation type separate from its verification status. A known formula can be manually documented without a local machine proof. A numerical spot check never silently changes an analogy into an exact equivalence.

## Experiment manifest

Before a confirmatory run, a frozen input manifest must identify:

1. The question, protocol path, candidate/code revision, corpus files and checksums. The later execution record identifies the freeze commit; the frozen file need not contain its own final commit identifier.
2. Dependency lock checksum, upstream gitlink SHAs, Python/platform, command and numerical precision.
3. Exact inclusion/exclusion rules, family/source grouping, training/validation/holdout split and leakage audit.
4. Random seed when randomness is used; otherwise an explicit deterministic designation.
5. Baselines, controls, metrics, tolerances, search budget, stopping rule and handling of failed or inconclusive runs.
6. Expected output paths and the required execution/review record format.

After execution, a separate run record references the frozen manifest's commit and checksum, gives the actual command, exit status, output hashes, resource measurements when relevant, and the review/decision record. Preserve the frozen input manifest unchanged.

At bootstrap, [the first protocol](../experiments/R01/PLAN.md) and its manifest are **drafts**. Null hashes and absent results mean unfinished work. They must not be described as a completed preregistration. The current example graphs are deliberately known instrument fixtures and cannot serve as blind discovery evidence.

Do not include a file's own hash inside that same file. Freeze a manifest by commit and, if useful, record its checksum in a separate run record. Do not move an output into the holdout after seeing it, and do not edit an unsuccessful frozen result to fit a new criterion.

## Data and output policy

Keep small reviewable inputs, fixtures and records in Git. For large external datasets or binary outputs, keep versioned source URLs, licences, checksums and a documented retrieval command; use an appropriate external artifact store or release attachment when one is actually needed. Never commit credentials, private user data, package environments, recursive upstream checkouts, or caches.

Prefer CSV for small numeric tables and JSON for metadata. Introduce Parquet only when table size or query cost justifies it. Every reported number carries its unit, denominator, uncertainty where applicable, and source/run identity. A computed constant, an imported measured value, and an exact unit definition must remain distinguishable.

## Review and evidence levels

The inherited claim statuses describe research records. Graph relation verification statuses describe an individual relation. Neither is automatically upgraded by the other. The chain from a claim to a graph relation to an executable check must be explicit.

Report separately: implemented software, controls observed to pass or fail, known physical relations reproduced, empirical model comparisons, untested hypotheses, and new predictions not used during construction. No single percentage describes completion of physics.
