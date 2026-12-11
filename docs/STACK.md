# Toolset and implementation stack

## Decision

SEED-G starts as a local, inspectable research compendium. Python is the reference implementation; Markdown and versioned JSON are the authoritative human and machine formats. The graph instrument must work without installing scientific packages. Symbolic and numerical environments are optional and locked separately from this small core.

This is an implementation decision, not a claim that Python, a graph, or a particular representation is fundamental physics. See [the problem](PROBLEM.md), [data model](DATA_MODEL.md), [formats](FORMATS.md), and [dependency ownership](SUBMODULES.md).

## What belongs in each layer

| Layer | Selected tools | Bootstrap state and reason |
| --- | --- | --- |
| Research records and generated views | Python standard library; inherited `research.py`, `build.py`, `tools/` | Implemented by the upstream boilerplate. Permanent IDs, evidence checks, generated README, brief, tasks, and manuscript. |
| Graph representation | UTF-8 JSON, JSON Schema Draft 2020-12, a focused standard-library validator | The bootstrap instrument stores typed nodes, contexts, provenance, and multi-premise relations. Structural checks are not a physics proof. |
| Graph inspection | `graph.py`, deterministic text summaries and Mermaid export | Local CLI. The export is a view; it is not the authoritative graph and must not erase assumptions. |
| Scientific algebra | SymPy in the optional `symbolic` dependency group | Selected environment; a general symbolic relation verifier is future work. Construct expressions from a restricted, typed representation; never evaluate arbitrary source strings. |
| Sensitivity and numerical checks | NumPy and SciPy in the optional `numeric` group | Selected environment for future experiments. Keep scales, conventions, error estimates, seeds, and covariance explicit. |
| Schema conformance | `jsonschema` in the optional `dev` group | Independent comparison with the published schema. Core validation remains usable without it. |
| Tests | `unittest`; separate negative controls in research protocols | Core and framework tests are executable offline. Software tests do not establish new physical laws. |
| Environment management | `uv`, `pyproject.toml`, `uv.lock`, `.python-version` | Reproducible optional environments. The lock is committed; analysis commands use `--locked`. |
| Source control and automation | Git, pinned git submodules, GitHub Actions | CI validates the scaffold and records. External computation is never invoked by merely importing a submodule. |
| Future interactive explorer | TypeScript, Vite, Cytoscape.js, KaTeX | Proposed after the graph contract and corpus controls are stable. No frontend or live site is claimed at bootstrap. |
| Future equivalence engine | `egg` or another equality-saturation implementation, evaluated against a simple baseline | Conditional experiment. Only justified equivalences may enter an equivalence class; analogies and approximations stay separate. |

Do not introduce a graph database, distributed scheduler, an LLM training pipeline, or a custom language before a measured need. JSON is the source of truth; an SQLite index can be a disposable query view if the corpus becomes large. A notebook may explore an idea, but a result must have a script and manifest that run without notebook state.

## Environments and commands

The recommended interpreter is Python 3.12. The declared minimum and CI versions are authoritative in `pyproject.toml` and `.github/workflows/ci.yml`.

Core, with no package installation:

```sh
python init.py
python build.py --check
python build.py --test
python graph.py validate
python graph.py summary
python graph.py export --format mermaid --output /tmp/seed-g-map.mmd
```

On Windows, choose a normal writable output path instead of `/tmp/seed-g-map.mmd`. `init.py` is run without naming arguments in an existing SEED-G clone; those arguments are for instantiating the upstream template only.

Optional scientific environment:

```sh
uv sync --locked --group symbolic --group numeric --group dev
uv run --locked --group symbolic --group numeric --group dev python -m unittest discover -s tests -t .
```

The optional packages are an environment provision, not evidence that the planned numerical studies have run. Update pins deliberately with a recorded dependency change; do not silently relock during a frozen experiment. `uv --locked` refuses an out-of-date lock rather than changing it ([official documentation](https://docs.astral.sh/uv/concepts/projects/sync/)).

## Numerical and symbolic discipline

- Use explicit physical quantity identities, dimensions, tensor roles, independent variables, and model contexts. A symbol named `L` in two models is not automatically the same quantity.
- Carry positive/nonzero/domain restrictions through transformations. For example, `sqrt(x**2)` is not generally `x`; differentiation loses additive constants and integration requires additional information.
- A CAS returning an unchanged expression is inconclusive; successful finite sampling is not a proof of equality over a continuous domain. Keep verification method and result separate from the relation's proposed type.
- Preserve units in scientific outputs even if a calculation uses natural units. Record which dimensionless combinations are the physical targets.
- Use float64 as the ordinary numerical baseline; justify higher precision, tolerances, solver choice, and convergence for the actual experiment. Exact algebraic fixtures can use integers and rationals.
- Statistical correlation requires a dataset or probability model. A local Jacobian is a sensitivity calculation, not causal identification or a census of fundamental parameters.

Relevant primary tool documentation: [SymPy assumptions and equality pitfalls](https://docs.sympy.org/latest/tutorials/intro-tutorial/gotchas.html), [JSON Schema specification](https://json-schema.org/draft/2020-12), [Git submodules](https://git-scm.com/docs/git-submodule). These tools assist a method; they do not supply missing physical assumptions.

## Hardware and performance policy

The user's reference workstation has 16 CPU cores, 128 GB RAM, and an NVIDIA RTX 3070 Ti. The initial corpus and graph validation should run on an ordinary laptop. Record CPU time and peak memory when performance becomes part of a research claim.

Parallelize independent corpus cases only after a deterministic serial reference exists. Prefer improving the representation, pruning invalid transformations, caching, and measuring bottlenecks before GPU work. CUDA, C/C++, Numba, or Rust can be introduced for a demonstrated bottleneck, with a CPU reference and explicit precision checks. DESSERT's GPU path, if later needed, belongs to its own pinned numerical environment; it is not a dependency of core SEED-G.

## LLM and connector roles

Agents can retrieve sources, propose relations, prepare typed records, implement a declared transformation, and review proofs. They must label proposals as unverified until the required evidence exists. Use the connected GitHub tools or ordinary Git for repository work; a browser is unnecessary for normal repository reads. Prefer primary publications and official data providers for physics and measurements.

No particular LLM vendor or model name is required. Assign work by capability and keep one file owner per parallel packet. A second agent reviews scientific assumptions and overclaims. The next agent receives [the handoff](AGENT_HANDOFF.md), current records, and exact source revisions rather than the whole conversation.
