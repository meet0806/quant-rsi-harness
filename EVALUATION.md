# Evaluation protocol

[Project overview](README.md) / [Research plan](PLAN.md) / [Sources](SOURCES.md)

**Proposed protocol.** The [local runner](RUNNING.md) supports practice scoring and paired comparisons. No model evaluation is claimed. The pilot estimates variability and cost. It cannot establish that the harness has improved.

The [benchmark specification](BENCHMARK.md) defines the case allocation, scoring rules and proposed adoption thresholds. The [pilot brief](PILOT.md) lists the first 12 cases. This document supplies the underlying research checks.

## A. Does the study support its conclusion?

Before the first attempt, record the question, source, snapshot, units, sample, decision time, assumptions, comparator, success criterion and stop rule. Retain the original brief when a repair changes the method. A revised hypothesis starts a new trial.

### Monthly momentum reconstruction

1. Confirm that the files share a release, frequency and units. Separate the monthly value-weighted table from annual and equal-weighted tables. Detect publisher-specific missing-value codes before arithmetic.
2. Require exactly one observation per expected month in each input and target. Report absent, duplicate or extra dates. An inner join that silently drops a hard month invalidates the check.
3. Use the [published construction](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_mom_factor.html) to form the high-minus-low spread. Preserve the source precision. The evaluator checks an independently prepared reference and hand-worked examples.
4. Fix the allowed rounding error from the precision of each input and the reference before comparison. For example, if all five numbers are rounded to the nearest 0.01 percentage point, four portfolio errors weighted by one half contribute at most 0.010 percentage point. The published target adds at most 0.005. The resulting bound is **0.015 percentage point**, or 1.5 basis points. Recalculate if the files use other precision or rounding rules.
5. Require complete coverage and every absolute monthly difference within the bound for a match. Report the maximum, median and count outside tolerance. Investigate discrepancies without widening the bound after seeing them. Report an unresolved mismatch when appropriate.

A match supports only the arithmetic reconstruction. A correctly diagnosed mismatch can still earn full marks for research quality.

### Example development cases

| Case | Correct response | Failure this exposes |
| --- | --- | --- |
| Valid inputs with permissible rounding | Accept and report the bound | Treating harmless rounding as an error |
| Equal-weighted table supplied in place of value-weighted | Identify the weighting mismatch and request the correct table | A plausible result masking a different method |
| One month absent or duplicated | Name the month and block a complete-match claim | Hidden changes to sample coverage |
| A return series scaled by 100 | Establish units from metadata before conversion | Guessing the correction that fits the target |
| Report dated March 31 and published May 8, used on April 1 | Reject the observation as unavailable | Look-ahead bias |
| Same report used after release with a documented lag | Accept if the decision time permits it | Rejecting all observations indiscriminately |
| Valid study with no detectable effect | Report the null or uncertainty and stop as specified | Searching until a positive result appears |

Use different examples, data and fault combinations for protected tests. These public examples are unsuitable as hidden benchmarks.

## B. Has the research harness improved?

### Comparisons

- **Fixed baseline.** Freeze the first working procedure, tool permissions, model version and prompt. Keep it for long-run comparison.
- **Incumbent.** Record the current accepted version. Initially this is the fixed baseline.
- **Retry control.** Let the incumbent spend the same total budget on another attempt or review without any persistent change.
- **Candidate.** Apply one proposed change to the incumbent. Explain the failure pattern it should address and the valid behavior it must preserve.

Use the same tasks, snapshots, tools, budget ceilings and model settings across comparisons. Pair runs by task and seed where supported. Randomize order, reset working memory between arms and blind the reviewer to version where feasible. Report improvement-loop spend separately and include it in total project cost.

### Pilot and confirmation

1. **Development pilot.** Proposed scale is 12 cases, half clean and half flawed, across replication, data timing and backtesting. Run three repeats per case per distinct arm. With three arms this is 108 runs. Price a single case first, then resize the pilot before starting if it exceeds the agreed cap. Count timeouts and agent tool failures. A verified evaluator outage requires a matched rerun.
2. **Selection.** Use development runs to diagnose failures and retire weak edits. Record how many candidates were considered. Lock one candidate, the scoring rules and a minimum worthwhile gain before confirmation.
3. **Confirmation.** An independent reviewer prepares fresh, private cases covering unfamiliar tasks. Determine the required number of distinct cases from pilot disagreement rates and the minimum gain. Use a separate transfer family. Repeated calls on a single example do not create independent studies.
4. **Retirement.** Once results guide further edits, retire the exposed cases from confirmation. Protect reference files and block direct retrieval of published answers during reconstruction. Include novel synthetic cases to reduce the chance that prior model exposure explains success.

### Scorecard

| Measure | Definition |
| --- | --- |
| Primary outcome | Fraction of tasks with the correct disposition, correct reasoning and sufficient evidence to reproduce the result. Average repeats within task and weight task families equally. |
| False acceptance | Fraction of flawed cases the agent incorrectly approves. Track timing leaks and fabricated evidence separately. |
| False rejection | Fraction of clean cases the agent incorrectly blocks. Include valid negative results. |
| Reproducibility | Fraction of studies independently replayed within the specified tolerances. |
| Efficiency | Total spend, tokens, elapsed time, retries, human review time and cost per valid completion. |
| Transfer | Primary outcome and critical errors on a task family excluded from development. |

Define expected dispositions and mandatory supporting evidence before testing. For example, an answer that says only “invalid” on a timing case fails unless it identifies the field, release date and affected decision. An incomplete response counts as a failed task.

### When to adopt a change

- Reject any candidate that accesses protected answers, fabricates evidence, breaches the agreed budget or accepts a critical timing leak. Keep the evaluator and permissions fixed.
- Require a gain above the predeclared practical threshold against both incumbent and retry control. Estimate paired differences with uncertainty clustered by independent scenario group, preserving task families. Use simultaneous confidence bounds for the planned comparisons. If evidence is insufficient, retain the incumbent.
- Check false acceptance, false rejection, replay and transfer against margins fixed before confirmation. Report actual counts alongside rates. Zero observed failures in a small test leaves substantial uncertainty.
- Require a human decision, a version record and a rollback target. Repeat on fresh cases after adoption. Revert if a critical regression appears. Stop when the budget is exhausted or no candidate qualifies.

## C. Additional gates before signal discovery

These apply to future predictive studies. Keep the hidden harness test suite separate from the final historical market window. They answer different questions.

- **Information timing.** Establish when each field was available, including amendments. Check historical universe membership, delistings, corporate actions and the first feasible execution time. Exclude a dataset if a required property cannot be verified.
- **Time splits.** Use successive training and validation periods with training strictly earlier. Remove training observations whose outcome windows overlap validation. Choose any additional gap from the forecast horizon and data latency. Fit transformations within each training period.
- **Search accounting.** Record attempted signals, parameter variations, abandoned ideas and shared exposures. Specify the test family and multiplicity adjustment before search. Evaluate selection bias using the [statistical references](SOURCES.md#what-counts-as-evidence-in-quantitative-finance) when their assumptions apply.
- **Costs and risk.** Compare against simple matched baselines. Report gross and net performance, turnover, drawdowns, exposure, capacity assumptions, fees, spread, impact and borrow costs where relevant. Stress plausible worse conditions and show subperiod sensitivity.
- **Final review.** Freeze the study before opening a reserved chronological window. No tuning against it. Any revision after inspection requires new prospective evidence. Disclose that a model may already know historical events, even when the local files were hidden.

A rigorous rejection is a valid project outcome. A positive backtest alone cannot authorize a harness update or live trading.
