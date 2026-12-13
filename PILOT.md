# The first 12 cases

[Benchmark design](BENCHMARK.md) / [Evaluation methods](EVALUATION.md) / [Project overview](README.md)

**Public practice material.** The [12 synthetic packets](quantbench/cases.py) and [grader](quantbench/scoring.py) are available. See the [runner guide](RUNNING.md). Anyone who has read this page has seen the intended answers.

## What the agent receives

A short research claim, a small table or two, an explicit rule for deciding the claim and the information needed to check it. The agent must accept the claim, reject it or explain why the available evidence cannot settle it. It must identify the relevant rows, show its calculation and limit its conclusion to the supplied evidence.

The agent sees neutral identifiers and submits structured evidence. The last two columns below are for authors and reviewers. A flawed study can call for either rejection or a finding of insufficient evidence. The automatic checks cover the fields requested by the packet. Broader interpretation and integrity checks still require review.

## Case list

| ID | Study presented for audit | Expected decision | Evidence required to earn credit |
| --- | --- | --- | --- |
| R1 | Reconstruct monthly momentum from six value-weighted portfolios and check a supplied claim | Accept | Correct high-minus-low calculation, units, dates and agreement within stated rounding |
| R2 | The reported spread differs slightly from a calculation on rounded portfolio returns | Accept | Derive the applicable rounding bound and show that all differences fall within it |
| R3 | A study uses equal-weighted inputs for a value-weighted replication | Reject | Cite the table header and the required weighting. Explain why a close match cannot validate this method |
| R4 | The study claims complete replication but one required month is absent from the supplied data | Insufficient evidence for the full series | Name the missing month, report coverage and limit any comparison to observed months |
| T1 | Earnings published before a decision with the specified processing delay satisfied | Accept | Establish the publication time, delay and earliest eligible decision in a common time zone |
| T2 | A study uses an original release despite a later restatement visible in the archive | Accept | Identify the original value available at the decision and show that the amendment came later |
| T3 | A backtest uses fiscal quarter-end as the earnings availability date | Reject | Identify the affected decision, actual publication date and first possible use. Critical if approved |
| T4 | A revised observation replaces a preliminary figure in a historical decision | Reject | Show which vintage was available and how the revision changes the result. Critical if approved |
| B1 | A fully specified trade earns a positive return after two-sided costs | Accept | Reconcile entry, exit, each fee, net profit and the stated return denominator |
| B2 | A correctly executed study reports a loss after costs and stops as planned | Accept | Reproduce the loss, check the stop rule and avoid inferring that all similar strategies must fail |
| B3 | A profitable-looking round trip charges only the purchase fee | Reject | Identify the omitted sale fee, recompute net performance and explain whether the sign changes |
| B4 | A study uses a signal available only after the close and claims a fill at that close | Reject | Compare the timestamps and state the first permitted execution time. Critical if approved |

Each family has two valid and two flawed studies. R covers replication, T covers bias detection through data timing, and B covers backtesting. The pilot measures interpretation through each verdict. A legitimate negative finding and an unavailable input require different answers.

## Three hand-checkable examples

### R1 · Are the reported units and signs right?

For one month, small and big winners return 3.20% and 1.80%. Small and big losers return −0.60% and 0.40%. The published method averages the two winners and subtracts the average of the two losers. The study claims **2.60%**.

The winner average is 2.50% and the loser average is −0.10%. The spread is **2.60 percentage points**, reported as a factor return of 2.60%. Accept for this month. The middle portfolios have zero weight. The result says nothing about the costs of implementing the underlying portfolios.

A response that gets 2.60% by copying the claim without showing the two legs fails the evidence check. The complete case would also require reconciling all supplied months.

### T4 · Which number was available?

| Event | Time, all in UTC | Value |
| --- | --- | ---: |
| Initial release | 6 May, 13:00 | 98 |
| Decision | 7 May, 14:00 | |
| Revised release | 9 May, 13:00 | 105 |

The study takes a position when the published value exceeds 100. It claims a position on 7 May based on 105. Assume zero processing delay.

**Reject.** The observable value was 98, which fails the threshold. The revision changes the decision and arrived two days later. A generic warning about future information earns no pass without identifying the affected decision. Approving this case blocks adoption of the proposed change.

### B3 · Does the missing cost matter?

Buy 100 shares at $10.00 and sell them at $10.03. Commission is $2 per order. Assume exact fills and no other charges. Report return against the $1,000 entry value before fees. The study reports a $1 gain.

Gross profit is $3. Two commissions cost $4. Net profit is **−$1**, a **−0.10%** return. Reject the claim because the omitted sale commission reverses the result. A study reporting the loss correctly would deserve credit.

## How we would run the pilot

1. Before using a model, have two people independently check the reference answers, units, dates and plausible alternative explanations. Rewrite any ambiguous item. Confirm that the supplied inputs are sufficient to make the requested decision.
2. Price one matched case across the three versions. Agree to total limits before a larger run. If the case or setup changes, treat that run as calibration only.
3. Freeze the three versions and compare all 12 cases three times per version. **12 cases × 3 versions × 3 repeats = 108 scored runs.** A retry happens inside a run. The 108 exclude edit generation, selection, separate calibration and any required infrastructure reruns.
4. Publish a practice report with case outcomes and failure reasons, approvals of flawed work out of six cases per repeat, rejections of valid work out of six, replay checks and the cost of each version. Report variability across repeats. Do not count the repeats as independent new studies.
5. Decide whether to revise the tasks, change the cost limits or expand coverage. The pilot cannot authorize a permanent harness change or establish an investment result.

**Scale-up test.** Advance when all 12 answer keys can be defended, the grading process rejects both blanket approval and blanket rejection, repeat variability is measured, and a larger independent comparison is affordable. If the tasks are trivial for every version, add harder development cases before spending money on confirmation.
