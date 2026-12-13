# Research plan

[Project overview](README.md) / [Evaluation protocol](EVALUATION.md) / [Sources](SOURCES.md)

**Status** Proposed for discussion. Nothing here commits the project to a model provider, dataset subscription, language or framework.

The first milestone is the [benchmark design](BENCHMARK.md). The [12-case pilot](PILOT.md) includes a small momentum reconstruction. The longer replication described below is a follow-up study after the pilot.

## The first question

Can an agent improve a reusable research procedure after an error, then apply the improved procedure to a different study at the same cost?

Start with replication and error detection. A reference answer lets us tell when an agent has done the work correctly. Searching for new signals comes later, once we can tell how often the agent accepts a flawed result.

### Proposed first study

Reconstruct the US monthly momentum factor from the six published, value-weighted size and momentum portfolios in the [Kenneth French Data Library](SOURCES.md#data-and-tools-to-evaluate).

- **Question.** Does the reconstructed series match the provider's monthly Mom series to the precision of the published files?
- **Inputs.** Use the same release of each file and a fixed historical range. Proposed development period is January 1990 through December 2019. Freeze the range before comparing values. The evaluator holds the reference series separately.
- **Method.** Take the mean of the small and big high-prior-return portfolios and subtract the mean of the small and big low-prior-return portfolios. Keep the middle portfolios out of the spread. The underlying sort uses months 2 through 12 before the return month. The portfolio file already applies that convention.
- **Evidence.** The agent supplies the source and vintage, coverage table, units, date alignment, missing observations and reconstructed series. The evaluator compares against its private target and records all monthly differences and the worst discrepancy. A reviewer explains any failure after scoring.
- **Limit.** This checks the calculation from published portfolios. It cannot verify how the provider selected securities, establish timing for every underlying observation or demonstrate a tradeable edge.

For a second study, switch to value and size with their own input portfolios. Add an unrelated timing audit using a small synthetic dataset where reporting dates differ from the dates the numbers became public. Public examples are practice material. The evaluator must create distinct, unseen cases for the comparison.

## What the system would do

| Stage | Responsibility | Required output |
| --- | --- | --- |
| Frame the question | Translate a paper or request into a testable claim, identify the economic rationale and state what would contradict it. | Dated study brief with source passages, assumptions and one primary comparison |
| Check the data | Identify who supplied each field, when it became observable, what is missing and which securities were eligible. | Data inventory, snapshot identifier, availability audit and exclusions |
| Run the study | Follow the frozen specification, retain failures and count every variation tried. | Results, comparison to a simple reference and experiment history |
| Review independently | Check the calculation, dates, selection, costs and the strength of the conclusion. | Discrepancy report and decision with supporting evidence |
| Learn from failures | Compare runs, isolate one recurring cause and propose a small reusable change. | Proposed edit, affected tasks, expected benefit and rollback conditions |
| Decide whether to keep it | Compare the candidate with fixed baselines under equal budgets. | Independent scorecard and a recorded human decision |

These are responsibilities. One model can handle the early research stages. Independent calculations, protected tests and a human reviewer provide checks even if only one model is available.

## Two loops with different permissions

**Research loop.** A study may revise a hypothesis or repair a calculation. Each change gets a new attempt linked to its parent. The agent can read development feedback and prior reviewed lessons. Each study ends with a supported, unsupported or inconclusive finding, or an invalid run with a recorded reason.

**Improvement loop.** A separate review examines development failures across studies. It can propose edits to study instructions, checklists, retrieval rules, context selection or the order of permitted tools. A rejected change remains in the history with its failure reason. An accepted version becomes the starting point for the next proposal.

Keep reference answers, protected cases, scoring rules, data permissions, spend limits and adoption decisions outside the editable harness. A proposal to change a protected rule needs separate human review and a new baseline. Never let an experiment silently rewrite its own acceptance criteria.

### Worked example

A study treats fiscal quarter-end as the day earnings became observable. The research reviewer rejects it. The proposed harness edit asks for the earliest usable timestamp for every field before joining datasets.

Test the change on unrelated late releases and on correctly lagged examples. A candidate that flags every join fails the clean cases. A useful lesson states when the check applies, why it matters and what evidence would justify removing it.

### Dream-RSI experiment

After the pilot, test whether the agent can learn **which research check to run next** from previous investigations. This adapts [Dream-RSI](SOURCES.md#dream-rsi-and-the-choice-of-the-next-experiment) to the improvement loop. The first pilot still uses the same 12 cases and scoring rules.

For example, an agent investigating an unusually strong factor could check reporting delays, test turnover costs or refine the factor. If earlier investigations recorded those alternatives from the same starting point, replay can test whether checking publication dates first would have exposed a fatal timing error with fewer attempts.

1. **Record development searches.** Retain each attempt's parent, information visible at that moment, chosen action, result, cost and evaluator version. Include failures. Wait until there are genuine alternatives to compare. A single sequence gives little evidence about other choices.
2. **Replay candidate policies.** Reveal a recorded result only after the policy chooses the corresponding action from a matching state. Count requests for unseen branches as unsupported and report coverage. Never invent their outcomes. Collect missing evidence in fresh development runs.
3. **Check the benefit on fresh tasks.** Freeze the chosen policy and compare it with fixed ordering and the equal-budget retry control. Hold the model, task inputs, grading and available tools constant. Report correct completions, critical misses, attempts to a correct verdict and total cost including policy search. A cheaper result alone cannot qualify a change under the current adoption rules.
4. **Repeat with new evidence.** Add fresh development searches to the history. Compare learning from all compatible searches with learning from the latest round alone. Keep selection, final and transfer records outside the replay pool.

This replays research decisions. Simulating future market returns is outside its scope.

## What to remember

- **Study record.** Source, hypothesis, universe, data release, decision time, method, controls, changes, outcome and limitations.
- **Experiment ledger.** Every attempted variant, parent, budget, model version, harness revision, elapsed time, failure reason and reviewer disposition. Preserve failed and duplicate trials.
- **Lesson library.** A proposed rule with a link to supporting development evidence, scope, counterexample, owner and review date. Retire stale rules.
- **Version history.** Each accepted change, the incumbent it replaced, comparison result, reviewer and rollback target. Keep the original baseline available.
- **Private evaluation records.** Reference answers, hidden fixtures, vendor files and raw traces stay outside the public repository and outside agent retrieval.

## Roadmap and stopping points

| Stage | Deliverable | Advance when |
| --- | --- | --- |
| 0. Design, current | Benchmark specification, pilot briefs, sources and open decisions | A human approves the pilot, cost ceiling and test policy, then explicitly authorizes implementation |
| 1. Fixed reference | Independently checked answers for the 12 pilot cases | Reviewers agree on the calculations and can explain every difference |
| 2. Fixed agent | A reproducible baseline with repeat runs and full cost accounting | Natural variation and common failure types are known |
| 3. First improvement | One versioned change tested against the incumbent and equal-budget retry | The [promotion criteria](EVALUATION.md#when-to-adopt-a-change) are met, or the candidate is rejected with evidence |
| 4. Transfer | A different data source and task family evaluated on fresh cases | Improvement survives a change in task and a later repeat |
| 5. Signal research | A preregistered discovery study with time-aware data, realistic costs and a trial ledger | The study can support a defensible conclusion, including a null result |

Defer multi-agent debate, a vector database, broad parameter searches, training model weights and a dashboard until a measured bottleneck warrants each one. Broker connectivity and live trading would require a separate project decision.

## Decisions before implementation

| Decision | Working proposal | What could change it |
| --- | --- | --- |
| First use case | Replication and bias detection in monthly US equity factors | A priority market, dataset or concrete research question |
| Data | Free published portfolios plus synthetic timing cases | Security-level replication requires appropriate historical coverage, access rights and a point-in-time audit |
| Model and tools | A single fixed model with a small set of research tools and independent numeric checks | A measured limitation of the baseline |
| Review | Human approval for any persistent harness change | Revisit after measuring false approvals and regressions |
| Cost | Start with one paired pilot and cap total spend, time and attempts | Owner must set a numerical ceiling before paid runs |
| Public scope | Publish planning documents only for now | Choose licensing and what can be released before sharing implementation or data |

No paid access, data downloads, experiments or implementation are part of this planning phase.
