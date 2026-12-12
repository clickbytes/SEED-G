# Submodules, upstream provenance, and integration boundaries

## Active direct submodules

The authoritative pin list is [integrations/manifest.json](../integrations/manifest.json). Gitlinks in the repository tree and `.gitmodules` must agree with it. The repositories are source and evidence inputs; importing their documentation does not reproduce their results.

| Local path | Repository | Role in SEED-G | Integration boundary |
| --- | --- | --- | --- |
| `related/SEED` | [clickbytes/SEED](https://github.com/clickbytes/SEED) | Predecessor methods, formula corpora, parameter/observable ledger, shared-fragment and limit-relation studies, decoder history. | Read pinned sources first. Adapt a module only with attribution, a stated interface, and controls. Do not copy upstream claims into SEED-G as independent findings. |
| `related/AVED` | [clickbytes/AVED](https://github.com/clickbytes/AVED) | A conditional physics case: criticality assumptions, local double-zero reasoning, model reductions, predictions and limitations. | Encode its assumptions and scale variable explicitly. Do not generalize a local result to all fields or all scales. Numerical reproduction is a later protocol, not a side effect of cloning. |

The bootstrap pins SEED at `69425004d1baec92c87928e0598b3451e6bcff36` and AVED at `d17643a4955079bcaeb43b0497193840912726e8`. Pins identify the materials inspected for this bootstrap; they are not assertions that these versions are independently validated.

## Conditional integrations

| Candidate | Why it may be useful | Activation condition |
| --- | --- | --- |
| [DESSERT](https://github.com/clickbytes/dessert) | Matching, running couplings, and numerical checks used by AVED. | A registered AVED reproduction task requires its engine. Initialize only the `related/dessert` gitlink inside pinned AVED. Use that commit, not DESSERT's current branch. |
| [MATTER](https://github.com/clickbytes/MATTER) | Contextual relational bookkeeping, provenance, and reductions that declare preserved observables. | A specific adapter/query is compared with a direct JSON or SQL implementation. No performance or scientific superiority is assumed. |
| Other clickbytes physics projects | Additional independent use cases, if their assumptions and data are relevant. | A task names the concrete input, output contract, provenance and test. Merely belonging to the same organization is insufficient. |

MATTER is a reference candidate, not an installed runtime dependency. No circular graph of optional projects is initialized automatically. SEED-G can build, validate its records, and run its graph fixtures with all submodule working directories absent.

## Coordinated development

Selected submodules can evolve alongside SEED-G under [D-0004](../decisions/D-0004.md). For each joint change, record the upstream deliverable, the SEED-G integration point, and the check in each repository. Develop on separate branches under each repository's rules. Before publishing a SEED-G pin, verify that the upstream commit is available to contributors and CI, then update the gitlink and manifest together and run the integration checks. Frozen experiments retain their original revisions.

GERG is permanently frozen. Cite it only as a read-only source at a fixed revision. Exclude it from the submodule list and from all development and update workflows, including automatic updates.

## Why research-boilerplate is not another runtime submodule

This repository was instantiated from [research-boilerplate](https://github.com/clickbytes/research-boilerplate) at `6a4b5c47813bae2562486289996d2f348b4a77fe`, using its `init.py` naming and example-removal procedure. The record framework is local project infrastructure. Keeping a second runtime copy as a submodule would obscure which validators and templates govern this project.

Preserve [CREDITS.md](../CREDITS.md), the licence, and the upstream pin. Future framework updates are reviewed patches with regression tests; never overwrite project records with a fresh template. D-0001 is an inherited framework decision, not a claim that SEED-G existed on the date of the original template decision.

## Clone only what is needed

```sh
git clone https://github.com/clickbytes/SEED-G.git
cd SEED-G
python init.py
git submodule update --init --depth 1 -- related/SEED related/AVED
python tools/check_integrations.py
```

If an old pin cannot be fetched shallowly, retry the same named paths without `--depth 1`. Do not replace the pin with a branch tip to make the command succeed.

Only when an AVED task requires the engine:

```sh
git -C related/AVED submodule update --init -- related/dessert
```

Avoid broad `--recursive` initialization. AVED also references a theory-of-objectivity repository, and related repositories can refer back into the same project family. The graph instrument needs neither the entire family nor their nested compute stacks. Git's documented `update --init` uses the recorded submodule commit ([reference](https://git-scm.com/docs/git-submodule)).

## Suggested reading packets

For SEED: `findings/F005-laws-are-compressible-by-shared-pieces.md`, `findings/F006-limit-relations-between-laws.md`, `docs/iterations/iter-123-report.md`, `docs/iterations/iter-112-report.md`, and the relevant implementation under `src/seed/`. Search the pinned tree before assuming a historical path exists. The recalled earlier successful seed has not been identified uniquely; iteration 123 is one audit target, not a confirmed match to that memory.

For AVED: `HYPOTHESIS.md`, `proofs/C-0058.md`, and the claims/questions that the chosen relation actually cites. The local parameter is `L = ln(mu/mu_star)`, not physical time. The use of a two-parameter approximation does not prove that microscopic fields are absent.

For DESSERT or MATTER: read their own `AGENTS.md` before proposing edits there. This bootstrap makes no changes to upstream repositories.

## Updating a pin

1. Read the upstream difference from the current commit and identify changed assumptions, notation, APIs, datasets and licences.
2. Record why the new revision is needed and which experiments it can affect.
3. Update the gitlink and manifest together on the active research/version branch.
4. Run `python tools/check_integrations.py` and the affected adapter/fixture checks.
5. Preserve old run manifests. A newer pin is a new input version, not a correction of a frozen result in place.

An imported result keeps its upstream project, commit, file, reading level, assumptions and status. Repeating the same calculation through several repositories is not independent replication.
