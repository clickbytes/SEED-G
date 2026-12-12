# SEED-G programme work graph

The programme has three concurrent streams: catalogue prior work, prepare and evaluate the instrument, and develop selected upstream projects alongside SEED-G. The [roadmap](ROADMAP.md) defines milestone gates. The [R01 plan](../experiments/R01/PLAN.md) defines the pilot.

```mermaid
flowchart TD
    Start[SEED-G programme] --> Catalogue[R00 source catalogue]
    Start --> Pilot[R01 draft corpus and controls]
    Start --> Joint[Joint SEED and AVED work]
    Catalogue -.->|evidence for selected cases| Pilot
    Joint -.->|optional pinned artifacts| Pilot
    Start --> Choice[T-0011 author chooses evaluator and scope]
    Pilot --> Amend[Amend protocol using chosen scope and drafts]
    Choice --> Amend
    Amend --> Review[Independent corpus, oracle and protocol review]
    Review -->|corrections needed| Amend
    Review -->|review passed| Freeze[Record freeze in a prior commit]
    Freeze --> Run[R01 confirmatory run]
    Run --> Decide[Report outcomes and decide C-0002 within scope]
    Decide -->|criteria missed| Revise[Record errors and draft a new protocol revision]
    Revise --> Pilot
    Decide -->|scoped instrument gate permits transfer| Inputs[R02 account for independent inputs]
    Inputs --> Transfer[R03 register and test held-out transfer]
    Transfer -->|recorded result informs exploration| Quantum[R04 quantum invariants]
    Transfer -->|recorded result informs exploration| Scaling[R05 scaling, RG and fractal candidates]
    Transfer -->|recorded result informs exploration| Geometry[R06 matter and geometry]
    Quantum -->|eligible candidate| Search[R07 compare eligible candidates]
    Scaling -->|eligible candidate| Search
    Geometry -->|eligible candidate| Search
    Search -->|candidate meets search criteria| Reduce[R08 assess parameter reduction]
    Reduce -->|candidate meets input accounting criteria| Predict[R09 register independent predictions]
    Predict -->|independent evidence available| Test[R10 empirical discrimination]
    Predict -->|evidence or discriminant missing| Gap[Record what evidence is missing]
```

## First wave

The [preparation notes](../experiments/R01/PREPARATION.md) contain the draft human workflow, the diffusion rehearsal, the SEED decoder trace and the AVED remainder control.

| Stream | Existing record | Evidence of readiness |
| --- | --- | --- |
| Source catalogue | [T-0003](../tasks/T-0003.md), [T-0004](../tasks/T-0004.md) | Each selected artifact has an immutable revision, locator, reading level, assumptions, domain and verification status. The pilot depends on its selected evidence only. |
| Pilot | [T-0002](../tasks/T-0002.md), [T-0011](../tasks/T-0011.md) | Draft case descriptions, expected decisions and source locators. The author selects an operational evaluator. Review the amended protocol independently and freeze the candidate, cases and comparison before running. |
| SEED | [T-0003](../tasks/T-0003.md) | A trace from the historical candidate definition and decoder inputs to one recorded output, with identity ambiguities retained. |
| AVED | [T-0004](../tasks/T-0004.md) | One reviewed local expansion with its joint premises and a control that removes one premise. Preserve the meaning of the scale variable and the local scope. |

While T-0011 is open, collect locators, meanings, units, regimes and input roles. Draft source-based controls, flag unresolved cases, group duplicates by family and source, and disclose prior exposure. After the choice, specify who or what returns each decision and its reason. A structural-only selection requires an author-approved reformulation before the amended pilot proceeds. Freeze the enumerated corpus and controls, independently reviewed answer key, splits, grammar, tolerances, matched budgets, stopping rule, candidate and dependency revisions, and SHA-256 inputs. Preserve the frozen record when drafting a revision. Report structural errors, semantic errors, premise losses and inconclusive cases with their own denominators. A passing pilot makes a transfer study eligible. Comparative advantage requires evidence from a matched comparison.

Joint development follows [D-0004](../decisions/D-0004.md). Open an upstream work item when the audit identifies a concrete upstream deliverable and pair it with the SEED-G consumer and checks. Develop on separate branches. Land the change under the upstream repository's rules and verify its commit is available before updating and publishing the parent gitlink and manifest together. Keep the original revisions for frozen experiments. GERG is permanently frozen and may be cited only as a read-only source at a fixed revision. It is excluded from all submodule and update workflows.

Keep the current parent pin while an upstream check is failing or its commit is unavailable. If the manifest and gitlink disagree, align them and run the integration checker and affected fixture checks. DESSERT uses AVED's nested pin for a registered numerical task. MATTER remains conditional on a specific provenance query compared with direct JSON or SQL.

### R00 intake beyond the first wave

The project names below are proposed leads from the programme brief. Confirm the repository identity and a usable artifact before assigning a source record or a revision.

| Candidate sources | First question for the intake |
| --- | --- |
| Objectivity, Time Matters, Time Will Tell | Which named rule, observable or limiting relation could enter R04 or R06 with a defined domain? |
| FRACTALS, PRISM | Which scaling claim or mathematical structure has an explicit input, measurable output and comparison in R03 or R05? |
| BABE, NICEIL, Mass Confusion | Which bounded matter or field model exposes its independent inputs and a discriminating observable for R06? |
| ASAP, Quasars, TRUTH | Which observation or dataset has documented units, selection, uncertainty and provenance suitable for R09–R10? |

First register a source and the SEED-G task that uses it. Keep a citation when that artifact is sufficient. When a registered task requires a working checkout and a concrete joint deliverable, evaluate a direct pin and use the coordinated development checks above. Apply the existing conditional rules for DESSERT and MATTER. GERG has no activation step.

## After the pilot

| Programme stage | Roadmap milestone | Where to record progress |
| --- | --- | --- |
| R00 | Evidence preparation across milestones | Pinned source records and the task that uses each source |
| R01 | M1 pilot corpus and M2 instrument evaluation | [I-0001](../iterations/I-0001.md) and its experiment manifest |
| R02 and R08 | M4 decoder and parameter audit | The input ledger for each audited model or candidate |
| R03 | M3 cross-family transfer | [Q-0004](../questions/Q-0004.md) and the transfer protocol |
| R04–R07 | M5 candidate generators | The exploratory candidate record and [T-0008](../tasks/T-0008.md) for registered evaluation design |
| R09–R10 | M6 independent physical tests | The registered prediction and its empirical comparison, with [Q-0005](../questions/Q-0005.md) for discriminating microscopic models |

R02 starts the accounting needed for R03. Each R07 entry requires a reviewed decoder and input ledger meeting the relevant M4 checks, with unresolved input directions visible. The historical SEED baseline retains its unresolved status until T-0003 identifies it.

**R02–R03 · Inputs and transfer.** Record which rules, parameters, measurements and contexts each output requires. Group related formulations and sources before splitting the corpus. Freeze the grammar and compare on an additional family or source with simpler baselines. Record a tie or failure with its scope. A candidate entering R07 must have a testable domain, an identified output and a complete account of its inputs.

**R04–R08 · Candidate comparison.** R04–R06 explore independently. Register each candidate's starting revision, allowed transformations, search order, total evaluation cap, stopping rule and random seed if applicable. Under the proposed D6 convention the initial candidate is depth zero and each permitted transformation adds one step, up to six on any path. The depth limit and total evaluation cap apply separately. Use the same input access, scoring convention and comparable search budget for the shared-generator and independent-family baselines. Include generator precision, rule library, decoder, parameters, contexts and residuals in the declared description cost. Record rejected and unresolved branches as well as successful ones. In R08, compare the input ledger before and after each reduction and flag information transferred into the decoder.

**R09–R10 · Independent predictions.** For a surviving candidate, register observable, regime, uncertainty and rejection threshold before comparing with observations independent of calibration or selection. Report the resulting discrimination or unresolved equivalence in the tested regime. If a candidate ties the baselines, exhausts its budget or requires undeclared inputs, record the outcome and stop that branch at the corresponding stage. A revised candidate can enter a later comparison under a newly frozen protocol.

Count attempted search proposals, including rejected and duplicate proposals, against the registered cap. Record actual resource usage for each method. If an equivalent expression or shared calibration leaked into the holdout, retain the affected result as exploratory, regroup the material and reserve a fresh evaluation. If a decoder table embeds fitted values, include their cost and close the reduction claim if the gain disappears. When independent data or a distinguishing observable are missing, record the specific gap before empirical scoring.
