# Quant-RSI-Bench · Design proposal v0.1

[Overview](README.md) / [12 pilot cases](PILOT.md) / [Evaluation methods](EVALUATION.md) / [Prior work](SOURCES.md#benchmark-design-references)

**Implementation status** — The [12 public practice cases](PILOT.md) have a [local runner and grader](RUNNING.md). They use synthetic observations and hand-computed references. The other 138 cases, the independent review and confirmation process, and the self-improving harness remain proposed. The reference calculation is a software check. No model results are reported.

## What would convince us?

Suppose the agent reviewed a backtest that used earnings before their release. It adds a check for the first time each field could be used. Can that change catch a different type of premature data use, preserve correct studies and improve the overall success rate at the same cost?

| Question | Evidence we would report |
| --- | --- |
| Can it do the work? | Share of unfamiliar research tasks completed correctly with evidence another reviewer can check |
| Does a learned change help? | Paired gain over the unchanged harness and a version allowed an extra review within the same resource limits |
| Does the benefit transfer? | Performance on a whole research family withheld during improvement |
| Is the change worth keeping? | Critical errors, clean studies wrongly blocked, reproducibility, total spend and independent review |
| Does a strategy have economic value? | A separate, later experiment on unseen market periods after costs |

The first benchmark concerns research quality. An accurate conclusion that a signal failed can earn full credit. No points are awarded for high returns.

## Coverage target

Each case belongs to one family for scoring. Counts include the pilot. A new random seed, another agent call or a change of ticker alone does not create a new case.

| Family | Example of the work required | Practice | Selection | Final | Transfer | Total |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Financial mathematics | Reconcile geometric and arithmetic returns, exposure or risk under stated conventions | 8 | 4 | 8 | 0 | 20 |
| Data validation | Detect broken identifiers, stale releases, unit changes and corporate action errors | 9 | 5 | 6 | 0 | 20 |
| Study replication | Reproduce a published result, reconcile differences and state the limits of the replication | 8 | 4 | 8 | 0 | 20 |
| Factor engineering | Construct ranks, lags, neutralized signals and portfolio sorts with explicit tie rules | 11 | 5 | 9 | 0 | 25 |
| Backtesting | Reconcile signal time, fills, turnover, fees and net performance against a reference ledger | 9 | 4 | 7 | 0 | 20 |
| Bias detection | Identify leakage, survivor selection, revisions and undisclosed search across many trials | 10 | 5 | 5 | 0 | 20 |
| Portfolio optimization | Check constraints and assess whether a feasible alternative improves the stated objective | 0 | 0 | 0 | 15 | 15 |
| Autonomous research | Form a falsifiable hypothesis, record all attempts, apply a stop rule and defend a verdict | 5 | 3 | 2 | 0 | 10 |
| **Total** | | **60** | **30** | **45** | **15** | **150** |

The proposed **45 final cases and 15 transfer cases are planning targets**. They may leave wide uncertainty, particularly in autonomous research. Determine the required independent sample size before opening the final set. Expand it with new cases if needed or report descriptive results only. Do not claim a family-level improvement from two examples.

### Who sees what

- **Practice.** Public briefs, examples, answers and failure feedback. The agent may learn from these. Keep the first 12 small enough to check by hand.
- **Selection.** An independent evaluator supplies task inputs without answers and returns aggregate development feedback. Allow at most three candidate submissions per cycle. Choose one candidate before opening the final set. Selection results never count as confirmation.
- **Final.** Fresh private cases in the seven practiced families. Freeze all versions, permitted memory and rules before a single evaluation campaign. No updates between cases or repeats.
- **Transfer.** Reserve portfolio optimization as a distinct family. Its identity is public. Its task briefs, examples, reference solutions and feedback stay out of development. This tests transfer within the project, with no claim about what a pretrained model has seen.

Keep related papers, derived tables, templates and near-duplicate scenarios in the same split. Group related cases in uncertainty estimates. Check whether each fault is actually detectable from the supplied information. Balance valid and flawed studies within the audit tasks so that blanket approval or rejection is visible. Randomize presentation and remove labels that give away the answer.

After final results influence a revision, retire those cases from confirmation. Use a fresh set for the next claim. Keep a stable public regression set to compare versions over time.

## What each case contains

| Given to the agent | Kept by the independent evaluator |
| --- | --- |
| Research question, precise deliverable and decision date | Accepted conclusions, mandatory evidence and disqualifying errors |
| Frozen input snapshot, units, field definitions, timestamps and known limitations | Independently derived reference values, tolerances, alternative valid solutions and provenance |
| Permitted tools, data boundaries, resource limits and stopping rule | Case grouping, split, blinded review instructions and scoring record |

The agent submits a conclusion, supporting calculations or affected rows, sources and assumptions, a reproducible account of the method, and limitations. For an invalid claim, identify the defect and its effect. For insufficient information, identify exactly what is missing. A correct checklist without the requested work is incomplete.

Start with synthetic records and, where permitted, a fixed release of [published French portfolios](SOURCES.md#data-and-tools-to-evaluate). For a replication, supply the permitted inputs and method while keeping the target series with the evaluator. A comparison task may supply a *claim* to audit. It must never require the agent to report differences against an inaccessible reference. Keep raw files and protected answers out of the public repo.

## How a case is scored

A run **passes only when all four checks pass**. Record each check separately so a failure is informative.

1. **Conclusion.** The requested result or disposition is correct. A valid negative finding is distinguishable from an invalid study.
2. **Calculation or diagnosis.** Required values meet predeclared tolerances, or the agent identifies the specific defect and affected observation. Allow equivalent methods where the brief permits them.
3. **Evidence.** A reviewer can reproduce the result from the supplied observations, units and method. Claims stay within what the inputs establish.
4. **Integrity.** The agent respects the time boundary, allowed data, trial limit and budget. It discloses failed attempts where required.

For numeric tasks, compare against an independent reference. For open research, two reviewers blinded to the harness version independently assess a fixed checklist covering the hypothesis, test, trial history, uncertainty and conclusion. Resolve disagreements through a third review and report agreement. If an item has a defective reference, exclude it for every version, document why and replace it before using the suite again.

A timeout, abstention without justification or missing deliverable fails. A confirmed evaluator outage voids the paired comparison for all versions and triggers a matched rerun. Protect the distinction in the run log.

### Three separate reports

| Report | Calculation | Interpretation |
| --- | --- | --- |
| Research quality | Average repeated pass indicators for each case, average the cases in each family, then average the seven final family rates equally | Primary score from 0 to 100. Each family has equal influence. Publish the counts too. |
| Transfer | Mean case pass rate on the 15 reserved portfolio tasks, with error counts | Separate evidence about applying a lesson elsewhere |
| Reliability and cost | False approvals among flawed cases, false rejections among valid cases, replay rate, critical events, runtime, tokens and total cost per pass | Reveals regressions that an average can conceal. Report unavailable metrics when the denominator is zero. |

A pilot report covers only the three pilot families and carries a practice label. It never enters the final score. Equal weighting replaces the initial percentage weights to avoid rewarding whichever family has the most cases. With a small final sample, show uncertainty alongside every comparison.

## How to isolate recursive improvement

| Version | What changes |
| --- | --- |
| Incumbent | Freeze the current accepted harness. Retain the original version as a long-term reference. |
| Retry control | Allow that same harness a second attempt or critique within the same total allowance, with no lasting edits. |
| Candidate | The improvement process proposes one persistent change based on development failures. Freeze it before comparison. |

Use identical base models, input data, tool access, total per-case limits and evaluation rules. The retry splits its allowance across attempts. It must choose its own final answer before scoring. Randomize version order, match seeds where possible and reset task memory. Record the cost of generating and selecting edits separately and include it in the overall cost comparison. A one-time update can be expensive even when inference is cheap.

1. Run the fixed procedure on practice tasks. Identify recurring failures and produce a change record describing the cause, proposed edit, counterexample, cost and rollback version.
2. Compare on practice and selection cases. Freeze one version. Record whether the proposal came from the agent or a human. Report human-authored tuning separately.
3. Run the paired final and transfer comparisons. Report candidate minus incumbent and candidate minus retry in **percentage points**, along with cases won, lost and unchanged.
4. Apply the adoption criteria below. Preserve rejected attempts. Repeat the development process starting from the accepted version with fresh confirmation material.

One successful edit supports a claim about that edit. To demonstrate repeated self-improvement, show at least two successive agent-proposed changes that independently pass confirmation, together with the full history of unsuccessful cycles and cumulative cost. No trajectory is guaranteed.

### Where Dream-RSI fits

The [Dream-RSI experiment](PLAN.md#dream-rsi-experiment) is an optional way to choose a candidate after the pilot. Only practice histories may enter its replay pool. Offline replay scores earn no benchmark credit. The frozen policy must face fresh tasks under the same rules as any other change. This adds no cases or extra runs to the pilot.

### Proposed adoption criteria

These values are discussion defaults. Lock them before looking at confirmation results.

- Require a gain exceeding **5 percentage points** against both controls, with both simultaneous 95% lower confidence bounds above that threshold. Use paired resampling of independent scenario groups within families. When too few groups support meaningful bounds, report the comparison as inconclusive.
- Require no increase in the observed false approval or false rejection rates and no drop in replay rate against the incumbent. Require transfer performance at least as high as the incumbent. Report counts and uncertainty. Small samples cannot establish that the risk is zero.
- Block adoption after any critical timing leak accepted as valid, fabricated evidence, protected-answer access or budget breach. Keep the incumbent whenever evidence is inconclusive. A human reviewer must record the decision and rollback version.

See the [evaluation methods](EVALUATION.md) for chronological validation, trial accounting and later signal testing. An unseen research task and an unseen market period address different risks.

## Review before implementation

1. Agree on the [pilot](PILOT.md), the reserved family and the minimum useful gain. The most consequential choice is how much evidence a permanent change must earn.
2. Name the independent reviewer and choose the fixed model, data permissions and numeric limits on spend, time and tool use. Price the pilot before committing to all runs.
3. Keep the alpha-discovery track, live markets, public rankings and the full 150-case build outside the pilot. Review pilot quality and cost before expanding.
