# Working on SEED-G

SEED-G develops a research instrument for tracing equations, quantities, conditions and observations through physical models. The working unit is a question with a recorded decision. A graph, a successful software check and an empirical result carry different kinds of evidence.

The repository rules are in [AGENTS.md](../AGENTS.md). The inherited record framework is explained in [FRAMEWORK.md](FRAMEWORK.md); the scientific protocol is in [RESEARCH_PROTOCOL.md](RESEARCH_PROTOCOL.md). This guide connects those rules to the daily work of a person or agent.

## Start or resume

Read `AGENTS.md`, then the generated [brief](../build/BRIEF.md). Inspect the current branch and uncommitted changes before editing. Preserve work by other contributors. Use the record CLI to find an actionable question:

```sh
python research.py work
python research.py stat
```

For a selected record, replace `ID` with its real identifier:

```sh
python research.py context ID
python research.py show ID
```

Read [PROBLEM.md](PROBLEM.md) for the scope, [DATA_MODEL.md](DATA_MODEL.md) for the graph contract, and only the source packet relevant to that question. A return to work should not require rereading every upstream repository.

On a new clone, `python init.py` installs the local commit gate and checks the instantiated project. The naming options of `init.py` are for creating a new project from the pristine template; do not rename SEED-G on each clone. The framework and bootstrap graph checks use Python's standard library. Additional analysis environments are described in [STACK.md](STACK.md).

## Separate the records from the graph

| Location | Responsibility |
| --- | --- |
| `claims/`, `questions/`, `decisions/`, `tasks/`, `sources/`, `iterations/` | What the project states, why, with what status, and what remains open. |
| `data/graphs/` and `schemas/` | Structured scientific objects and their relations, with local provenance and context. |
| `analysis/` | Reproducible calculations and the inputs needed to rerun them. |
| `proofs/` | Explicit arguments for claims that require a written proof. |
| `tools/readme-template.md`, `manuscript/` | Sources of the generated presentation. |
| `README.md`, `TODO.md`, `OPEN_QUESTIONS.md`, `VERSIONS.md`, `claims/README.md`, `build/` | Generated views; change their sources and regenerate them. |

A graph edge's verification label does not automatically grant a research claim a stronger status. A record must name the actual evidence, its limitations and its assumptions. Conversely, a cited claim does not make an arbitrary new graph edge correct.

Identifiers are permanent. Reserve record identifiers centrally before parallel work. A withdrawn statement stays in its record; a corrected statement receives a new record linked to the earlier one. A source's reading level describes what was actually read. Copying an upstream result into another repository is reuse of evidence, not independent replication.

## Work through one question

### Prepare

Choose a bounded question from the queue and state the intended output. Identify the applicable corpus, parameter basis, physical regime and transformation rules. Check prior SEED and AVED work before repeating an experiment. Record missing inputs as tasks or questions before changing direction.

For a new confirmatory test, commit its prediction and protocol before running it. Specify inclusion criteria, exclusions, controls, comparison methods, thresholds, resource budget and the interpretation of each possible result. Fix the data and code revisions. A protocol written after inspecting an outcome must be labelled exploratory or retrospective.

Known bootstrap examples remain instrument fixtures. Their correctness is already available to the implementer; they cannot supply a blind discovery score. A collection of roughly twenty to thirty laws is an initial engineering budget, not evidence that the experiment has statistical power to establish a universal generator.

### Execute

Keep the command, environment, input hashes, model assumptions and any random seed with the run. Preserve failed attempts and invalid controls. Mathematical expressions imported from a graph are data: do not execute them as arbitrary Python or shell code.

Every proposed connection needs a type. Record an approximation's domain and error information; a derivation's jointly required premises; an equivalence's domain and inverse conditions; an analogy's variable mapping. Dynamic coupling may contain feedback cycles. A proof dependency must not use its conclusion as an unacknowledged premise.

Separate the following reports:

- **Structural validation:** the file obeys the declared contract and its references resolve.
- **Mathematical checking:** a specified argument, symbolic calculation or numerical test supports a relation under stated conditions.
- **Empirical assessment:** predictions have been compared with appropriately independent data and uncertainty.
- **Novelty assessment:** a documented literature search establishes what was and was not found; it is not a priority guarantee.

### Review and decide

A reviewer who did not write the change checks the evidence and the claimed scope. The reviewer first reports defects; the responsible writer corrects them in a subsequent pass. Record which changes cut for, against or neutrally with respect to the question.

Close an iteration only after its question has a defensible decision. Fill its result, decision and follow-up sections; update affected records; recommend one next question. An underpowered or inconclusive result remains an honest outcome. Do not repair a falsifier after the result without a dated decision and a new test.

## Commands and gates

Run the bootstrap graph checks independently of any physical claim:

```sh
python graph.py validate
python graph.py summary
python graph.py export --format mermaid --output build/graph.mmd
```

The exporter produces a view of the supplied graph. It does not discover a physical genealogy. The validator's implemented checks and limitations are listed in [DATA_MODEL.md](DATA_MODEL.md).

Regenerate the record views after changing their sources:

```sh
python build.py
python build.py --check
```

Before a version is closed, run every required suite:

```sh
python build.py --test
```

To rerun the executable evidence named by a particular claim, replace `ID` below with its claim identifier:

```sh
python research.py check ID
```

That command runs the referenced evidence; it does not determine the truth of every sentence in the claim. Check the exit status of each required command directly. A skipped suite is not a pass. Report unavailable dependencies or environments explicitly. Routine edits need the relevant verification and required repository gates, not repeated unrelated benchmarking.

## Branches, bootstrap and releases

The normal path is `research/<topic>` into the active `version/0.Y` branch, then a reviewed merge commit into `main`. One iteration owns one minor version, and parallel research branches do not assign their own version numbers. The orchestrator reserves records on the version branch before allocating work.

For a new iteration after the current one is released, use the framework's opener with the next version and an existing question:

```sh
python tools/release.py --open 0.Y --question Q-NNNN
```

Here `0.Y` and `Q-NNNN` are placeholders. If the bootstrap already contains a planned initial iteration, resume that iteration on its corresponding version branch instead of allocating it again. Before release, use `python tools/release.py --close` on that branch once its closure conditions are met. Generated-file conflicts are resolved in their sources and regenerated.

For the initial planned `I-0001`, switch to `version/0.1` if that branch already exists locally or on the fetched remote:

```sh
git fetch origin
git switch version/0.1
```

If the initial version branch has not yet been created, create it from the published bootstrap instead:

```sh
git switch -c version/0.1 origin/main
```

Keep the existing `I-0001`. Do not run `--open 0.1` to resume it: the normal opener requires the preceding version to have been released, while this first scaffold is deliberately an unreleased draft.

The initial publication of this scaffold is authorized by the owner's request to initialize this repository. The upstream release tooling explicitly permits an initial draft bootstrap on `main` before any release tag exists. It is not a completed scientific iteration or an empirical result. Later releases follow the recorded authorization and review process in `AGENTS.md`; initialization is not a general delegation of all future scope changes. The pipeline creates version tags. Verify the remote commit and any required CI result before reporting publication or release.

## Parallel agents

Use the available session models and tools; no particular provider or named model is required. Assign work by task complexity and keep the roles explicit:

| Role | Owns | Boundary |
| --- | --- | --- |
| Coordinator | Question, identifier reservations, file packets, integration and reporting. | Preserves the owner's scope and applicable authorization. |
| Source reader | Verified excerpts, locators, reading levels and provenance. | Does not turn an unread citation into evidence. |
| Implementer or analyst | One named set of files or one frozen calculation. | Does not change the acceptance criteria after observing the result. |
| Reviewer | Independent inspection and severity-ranked defects. | Does not silently correct another writer's work during review. |

Each packet states its input facts, owned files, expected output and forbidden edits. One file has one writer per wave. Record a split that will outlive the session so the next coordinator can resume it. Tests written by the implementer are valuable, but the result still receives independent review.

## Upstream references and handoff

Follow [SUBMODULES.md](SUBMODULES.md). Initialize only the direct repositories needed for the question, at the commits recorded by the parent gitlinks. Avoid blanket recursive initialization: upstream projects may contain additional or circular relationships. Updating an upstream pin is a reviewed change with a reason and a recorded comparison.

End the session with the decision or current uncertainty, files and records changed, exact commands and observed outcomes, unresolved obligations, and the next executable step. Keep engineering progress separate from physical evidence. The reusable next-agent brief is [AGENT_HANDOFF.md](AGENT_HANDOFF.md).
