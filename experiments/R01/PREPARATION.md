# First-wave preparation

These are development examples from known materials. Eligibility, expected outcomes and the evaluation procedure require review under the [R01 protocol](PLAN.md).

## Human review option · T-0011

If the author selects human review, prepare a case packet with an ID, a proposed relation, its domain, candidate premises and identical source material for both graph and table. The table must expose the same joint premise groups, alternatives and provenance as the graph. Before review, assign comparable case blocks to reviewers in both representations and balance the representation order where feasible. Across reviewers, expose the same eligible cases in both arms. Each reviewer sees a case family in one representation only. Use the same time and source access in both arms. Record reviewer, representation and any imbalance so the comparison can be interpreted. Keep the independent answer packet inaccessible to reviewers until initial responses are saved.

Retain the formula/shape lookup comparison specified in [PLAN.md](PLAN.md) with registered input access and budget. Any change to the baseline set belongs in the scope-matched protocol amendment before freeze.

Each response records the case ID, decision (accept as stated, reject as stated, qualify with a named change, or inconclusive), reason, time used, and which mandatory premises, contexts and provenance links (source and locator) were retained or lost. Preserve individual responses. When reviewers disagree, apply the registered adjudication procedure against the reviewed source and report adjudicated decisions separately. A source gap can remain inconclusive.

| Report | Denominator |
| --- | --- |
| Incorrect acceptances | Assigned reviewer–case pairs with a frozen negative reference answer |
| Rejected valid proposals | Assigned reviewer–case pairs with a frozen positive reference answer |
| Premise, context and provenance retention | Applicable obligations for each assigned reviewer–case pair, with missing and unscored counts visible |
| Qualified, inconclusive and missing responses | All assigned reviewer–case pairs, with separate counts by reference polarity |
| Structural validity | All submitted graph artifacts evaluated by the structural checker |

Show raw counts by representation, relation type and family, along with time used. Report any submitted-only fractions beside the assigned-pair rates. Freeze source requirements and the scoring rules for qualifications and missing responses before assignment. If coverage is too sparse to disentangle reviewer and representation effects, report the comparison descriptively.

## Diffusion premise rehearsal · T-0002

Start with `relation.derive_diffusion` in the [diffusion fixture](../../data/graphs/diffusion.json). In both versions keep the same context, output, and conditions `condition.constant_d`, `condition.smooth`, and `condition.no_sources`. Use the same neutral prompt asking whether the output follows from the listed inputs and conditions.

| Version | Listed inputs | Expected response and reason |
| --- | --- | --- |
| Complete | `law.continuity`, `law.fick` | Accept the scoped derivation by flux substitution and constant diffusivity. |
| Missing closure | `law.continuity` | Reject the proposal as supplied. The remaining premises do not specify the flux law. If qualified responses are permitted, identify Fick's law as the additional premise required. |

Record the decision and the missing-premise finding independently. Both temporary variants passed `python graph.py validate` when only Fick's law was removed from the listed inputs of the negative variant, using the same neutral statement in both. The fixture cites Feynman II.12, section 12–4, equations 12.20–12.22, recorded as an extract in [S-0004](../../sources/S-0004.md). The development pair requires independent source and oracle review before any scored use.

## Historical input trace · T-0003

At SEED revision `69425004d1baec92c87928e0598b3451e6bcff36`, Iteration 123 observable 1 is the idealized hydrogen binding scale. The [implementation](../../related/SEED/experiments/2026-12-07-iter123/scale123.py) sets the reference quantities on lines 23–34, derives the mass on lines 41–42 and maps the observable on lines 69–71. The decoder takes low-energy alpha, the electron Yukawa and the ratio of the reference electroweak scale to the Planck mass, with a fixed Planck mass in GeV. The reference Yukawa is itself constructed from the reference electron mass and electroweak scale. Preserve that calibration dependency explicitly.

The [report](../../related/SEED/docs/iterations/iter-123-report.md) describes the corrected comparison as a check of definitions in the infinitely heavy nucleus limit. The inspected files establish the implemented chain. The primary-source locator of each reference value and the identity of the historically recalled candidate remain open.

## AVED remainder control · T-0004

At AVED revision `d17643a4955079bcaeb43b0497193840912726e8`, [C-0058](../../related/AVED/proofs/C-0058.md) states the expansion of the logarithmic slope near a nondegenerate double zero. Its headline specifies $C^3$ for the vanishing factor $m$. The proof also invokes smooth beta functions away from thresholds and a fixed minimizing face. Record the logarithmic energy scale, nondegeneracy, minimizing face, threshold regime, and valley-following condition as distinct premises.

For $L=\ln(\mu/\mu_*)\ne 0$, the $C^3$ Taylor expansions of $m$ and $m'$ give

$$
\frac{d\ln(mg)}{dL}=\frac{2}{L}+\frac{m'''(0)}{3m''(0)}+\frac{g'(0)}{g(0)}+o(1).
$$

A negative control for the stronger $O(L)$ remainder is $g=1$ and $m=L^2(1+|L|^{3/2})$. This has three continuous derivatives and a nondegenerate double zero. Its slope minus $2/L$ is $(3/2)\operatorname{sgn}(L)|L|^{1/2}/(1+|L|^{3/2})$. Dividing its magnitude by $|L|$ gives an unbounded ratio near zero. For comparison, $g=1$ and $m=L^2(1+bL+cL^2)$ give a constant correction $b$ and an $O(L)$ remainder. Locally $C^4$ for $m$ and $C^2$ for a positive $g$ suffice for that stronger order.

The [pinned AVED tests](../../related/AVED/tests/test_v13_v3.py) exercise polynomial and degenerate cases. The negative control addresses the regularity needed for the written statement. A prospective joint task would clarify the regularity premise upstream and preserve it in the SEED-G relation. Scope the analytic example to local regularity before extending it to a specific physical branch.
