# SEED-G

**Generative Genealogy of Physical Laws**

A research project for mapping how physical equations, quantities, constants, contexts and observations depend on one another. The map distinguishes derivation, equivalence, approximation, analogy, shared inputs and dynamic coupling. It exposes the information a prediction needs, including what a proposed SEED leaves inside its decoder.

## The research problem

Similar formulas can have different physical meanings. Derived constants can be counted as independent inputs, and a compact generator can hide an extensive rule library in its decoder. SEED-G studies those dependencies explicitly, then asks whether a smaller shared description survives controlled comparison with separate families.

One common physical root is a candidate outcome. Multiple roots and inconclusive relations are valid outcomes. A structurally accepted graph does not certify the physical truth of its relations.

```mermaid
flowchart TD
    S["Sources and measured inputs"] --> M["Typed equations and contexts"]
    P["SEED predecessor methods"] --> M
    A["AVED case study"] --> M
    M --> V["Validation and relation checks"]
    V --> D["Dependencies and decoder inputs"]
    V --> G["Gaps and counterexamples"]
    D --> R["Bounded generator comparison"]
    G --> R
```

The diagram describes the programme. The roadmap separates the implemented scaffold from planned relation checking and physical research.

## What the project proposes

<!-- statement -->

The formulation and falsifiers are in [HYPOTHESIS.md](HYPOTHESIS.md).

## Quick start

```sh
git clone https://github.com/clickbytes/SEED-G.git
cd SEED-G
python init.py
python build.py --check
python build.py --test
python graph.py validate
python graph.py summary
```

The record and graph core uses only the Python standard library. The [stack](docs/STACK.md) specifies supported interpreters and the locked optional scientific environments.

Read pinned upstream material when the current task needs it:

```sh
git submodule update --init --depth 1 -- related/SEED related/AVED
python tools/check_integrations.py
```

Use the named paths rather than recursive initialization. [Submodule documentation](docs/SUBMODULES.md) explains the direct pins, conditional DESSERT engine and optional MATTER adapter.

## Project guide

| Document | Purpose |
| --- | --- |
| [Problem](docs/PROBLEM.md) | Research question, motivation, boundaries and admissible conclusions. |
| [Architecture](docs/ARCHITECTURE.md) | Objects, views, modules and information flow. |
| [Data model](docs/DATA_MODEL.md) | Versioned graph contract and exactly what the validator checks. |
| [Examples](docs/EXAMPLES.md) | Oscillators, transport, atomic scales, AVED and dynamic coupling. |
| [Research protocol](docs/RESEARCH_PROTOCOL.md) | Controls, baselines, freezes, leakage and description-cost accounting. |
| [Roadmap](docs/ROADMAP.md) | Engineering and scientific milestones with separate gates. |
| [Workflow](docs/WORKFLOW.md) | Daily work, records, branches, review and release discipline. |
| [Stack](docs/STACK.md) | Implemented core, selected scientific tools and conditional future components. |
| [Formats](docs/FORMATS.md) | Markdown records, graph JSON, manifests, inputs and outputs. |
| [Submodules](docs/SUBMODULES.md) | Upstream ownership, pins and selective initialization. |
| [Next-agent handoff](docs/AGENT_HANDOFF.md) | Standalone instructions for continuing the bounded pilot. |
| [First experiment draft](experiments/R01/PLAN.md) | Proposed corpus, controls and work required before a freeze. |

## State

<!-- state -->

## What is happening now

<!-- now -->

## What has been overturned

<!-- overturned -->

## What stands

<!-- standing -->

## What is open, and who has to move it

<!-- open -->

## Recent versions

<!-- versions -->

## Research record

Start or resume with [AGENTS.md](AGENTS.md) and [build/BRIEF.md](build/BRIEF.md). [TODO.md](TODO.md), [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md), the [claim index](claims/README.md) and [draft manuscript](build/paper.md) are generated from records. Change the records and rebuild rather than editing those views.

```sh
python research.py work
python research.py stat
```

See [analysis/README.md](analysis/README.md) for reproduction commands. Known example graphs and software controls are instrument work; they do not establish new physical laws or complete the proposed pilot.

## Citation and licence

[CITATION.cff](CITATION.cff) describes how to cite the project. Cite a commit for an unreleased draft and a tag for a released version. Project-authored material is dedicated under [CC0](LICENSE); [CREDITS.md](CREDITS.md) records upstream attribution and third-party material retains its own licence.
