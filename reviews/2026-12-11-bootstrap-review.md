# Bootstrap review — 2026-12-11

## Scope and division of work

This is an engineering and documentation review of the initial scaffold. It is not a review result for the scientific experiment R01, which remains draft, unfrozen and unrun.

The coordinator owned the repository instantiation, research-record identifiers, integration pins, stack, formats, architecture, automation and publication. Three separate agent packets covered:

| Packet | Implementation or writing | Independent review |
| --- | --- | --- |
| Graph instrument | Schema, standard-library validator, CLI, known fixtures, targeted controls, data-model documentation | The workflow reviewer inspected the code, schema, examples and advertised guarantees. |
| Research programme | Problem, protocol, roadmap and worked examples | The coordinator checked source provenance and boundaries; the workflow reviewer checked the instrument's scientific claims. |
| Workflow and handoff | Work cycle, branches, agent instructions and continuation scope | The research-document reviewer cross-checked root documentation, records, experiment manifest and integration declarations. |

The coordinator integrated corrections and ran the checks. The independent reviewers did not change records, run builds or mutate Git state.

## Findings and disposition

| Finding | Disposition |
| --- | --- |
| A relation's output could also occur among its own conditions, despite the advertised immediate self-premise safeguard. | Fixed: outputs are checked against both inputs and conditions; a negative control was added. |
| Cross-context checks considered input/output contexts but omitted condition and relation contexts. | Fixed: all four participate; condition-only and relation-only mismatches have controls. |
| A default-corpus CLI test assumed that the corpus would always contain two documents. | Fixed: the test selects the intended fixtures and checks their identities. |
| A JSON exponent could overflow to infinity without using an explicit non-finite token. | Fixed: finite float parsing rejects positive and negative overflow; targeted controls were added. |
| The current formulation implied that preparing and freezing a pilot alone established instrument readiness. | Fixed: evaluation and interpretation are explicitly required. |
| The format guide mixed frozen pre-run inputs with actual post-run outcomes and a file's own final commit. | Fixed: frozen inputs and the later execution record are distinguished, without requiring self-referential commit contents. |
| A conditional MATTER integration mentioned a historical observation without a pinned citation beside that observation. | Removed the unnecessary historical claim; retained the explicit baseline requirement. |
| The initial planned iteration's branch guidance lacked a command compatible with an unreleased bootstrap. | Added explicit existing-branch and first-branch commands, preserving I-0001 and explaining why the regular version opener does not apply to the first draft. |

The documentation review found the proposed 24-case equation allocation consistent with the broader 20–30-law budget. The claims remain scoped: C-0002 is open, I-0001 is planned, and no new physical result or microscopic-field ontology is asserted.

## Coordinator verification before initial publication

- `python build.py`: 33 records pass 15 framework checks; both graph documents pass structural validation; generated views compare cleanly. The draft-on-main warning is the documented initial-bootstrap exception.
- `python build.py --test`: 44 tests pass, and the release tool's separate self-test passes. The initializer's self-test explicitly skips an already-instantiated project; it is not reported as an executed test.
- `python tools/check_integrations.py`: the manifest, `.gitmodules`, staged gitlinks and initialized direct-submodule revisions agree.
- `uv sync --locked --group symbolic --group numeric --group dev`: the declared optional environment resolves from the committed lock.
- `uv run --locked --group dev python analysis/check_schema.py`: the independent JSON Schema checker accepts the two known fixtures.
- The final documentation review checked 82 local Markdown links in the README, authored guides and manuscript; all resolved. The README quickstart matches the implemented interfaces.

The graph fixtures are known examples with 19 nodes and 6 relations in total. Their metadata and these software controls do not independently replay a proof or confirm a physical law. GitHub runner results are recorded by GitHub Actions on the published commit; this pre-publication report does not claim that those future runs have completed.

## Remaining work

Curate and freeze the proposed corpus, source packets, controls, oracle, tolerances and baselines before a confirmatory run. Recover the historical SEED candidate without assuming that the recalled count of 22 identifies its decoder library. Audit the selected AVED relation and its regularity assumptions. Full unit algebra, proof replay, global proof-dependency checks, symbolic search and empirical validation are not implemented by this bootstrap.
