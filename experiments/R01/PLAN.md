# R01 — Typed genealogy instrument pilot

**State: draft protocol; not frozen, not run.** Question: [Q-0002](../../questions/Q-0002.md). Iteration: [I-0001](../../iterations/I-0001.md).

## Purpose

Determine whether the map preserves selected valid physical relations and rejects designated misleading links while exposing premises and imported inputs. This is a finite instrument experiment, not evidence that all physics has a common root.

## Proposed corpus

The engineering budget is 24 equations: 6 oscillator/linear-response, 6 transport/balance, 8 atomic-scale/parameter-accounting, and 4 scoped AVED/local-expansion equations. This is a proposal, not a completed corpus or a statistically powered estimate of all physics. Change the budget before freezing if source quality requires it.

Each equation needs its source locator, meanings, units, independent variable, physical regime, parameter roles and conditions. Establish the reference interpretation independently of the candidate implementation. Existing files in `data/graphs/` are known bootstrap fixtures and cannot be advertised as blind test data.

## Controls to specify before freezing

Propose 12 positive and 12 negative relation cases distributed across the four families. The final manifest must enumerate every case and its oracle. Examples include missing Fick closure, dropping constant-diffusivity assumptions, confusing oscillator variable roles, treating derived atomic scales as independent inputs, and confusing AVED's log-energy variable with time. Include deliberately inconclusive cases separately if required; do not score them as confirmed relations.

## Baselines and outcomes

Compare a simple formula/shape lookup with the typed representation under declared budgets. Include a straightforward typed-table/manual workflow when claiming an implementation advantage. Report relation precision/recall on the finite cases, all incorrect acceptances, unresolved cases, premise retention and total authoring/checking cost. Runtime and memory are reported only if measured.

Proposed instrument gate: retain all designated required valid relations, reject every designated false physical identity, and retain every mandatory premise in the oracle. These are engineering correctness criteria on curated cases, not a population-wide significance test. Any superiority claim needs an actual matched baseline comparison, not just passing the instrument gate.

## Freeze checklist

- Complete source/corpus inventory and independent context review.
- Freeze case lists, labels, splits, comparison grammar, tolerances, budgets and stopping rule.
- Record full candidate and dependency revisions and SHA-256 of every input.
- Commit this final plan and manifest before running the candidate on the confirmatory set.
- Record what the authors/agents already knew. Family-held-out or evaluator-withheld is not automatically blind to a pretrained LLM.

## Run and report

The research runner is not implemented yet; select it after the operation list and oracle are fixed. Current commands `python graph.py validate` and `python build.py --test` check the scaffold only. A later run produces a manifest with exact command, interpreter, lock hash, inputs, exit status, outputs and review. Preserve failures and use a new version for amendments.

## Decision

No result. After the run, decide C-0002 within this scope. A failure leads to a recorded correction and new protocol revision; a pass permits, but does not establish, the later transfer/generator study.
