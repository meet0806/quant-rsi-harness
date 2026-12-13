# Annotated sources

[Project overview](README.md) / [Research plan](PLAN.md) / [Evaluation protocol](EVALUATION.md)

Reading notes prepared 13 December 2026. These are primary papers, author resources and project documentation. The proposed decisions below are ours. We have not run these systems or reproduced their results. Treat preprint findings as provisional.

## Start with these three

| Read | What it contributes | Decision for this project |
| --- | --- | --- |
| [NovaHarness](https://arxiv.org/abs/2612.07186) and [authors' repository](https://github.com/NashnovaResearch/NovaHarness) | Compares stronger and weaker runs on the same finance task to find where evidence was lost. The authors also study testing several edits together. | Repeat tasks to estimate natural variation. Begin with one change at a time. Financial analysis benchmark scores say little about tradable returns. |
| [EvoQuantLab](https://arxiv.org/abs/2610.17130) | Separates a search for candidate factors from a second process that reviews the research protocol. | Give each loop its own budget, records and success criteria. Test the benefit of the review process before adding a large search engine. |
| [QuantHarness and FinRelBench](https://arxiv.org/abs/2610.26101) | Examines whether a strategy matches its specification and what information the agent used along the way. | Keep the original specification, every revision and the evidence supporting the final decision. A run can finish successfully with the wrong strategy. |

## How to improve the research process

### Dream-RSI and the choice of the next experiment

Tong Zheng, Xidong Wu, Zheng Zhang and colleagues, [*Dream-RSI: Recursive Self-Improvement through Evolving Worlds*](https://arxiv.org/abs/2609.14858), [paper v2, sections 2 and 3](https://arxiv.org/html/2609.14858v2#S3) and [Google Research repository](https://github.com/google-research/dream-rsi).

The authors keep the discovery agent and evaluator fixed and change the policy that allocates attempts. Each completed search leaves a tree of experiments. During replay, a candidate policy sees only the part of the tree it has reached. It can try a different order, pursue a branch further, group attempts or stop earlier. The system tests the selected policy on fresh work, which adds another tree to the pool.

The paper reports nine tasks across four domains. Its results motivate an experiment on research efficiency. They do not establish a benefit for quantitative finance. Replay can reveal a recorded outcome, but it cannot tell us the result of an experiment nobody ran. See the [proposed quant adaptation](PLAN.md#dream-rsi-experiment).

### Related methods

- [RRSI](https://arxiv.org/abs/2609.24972) examines how harness edits can specialize to the benchmark. Require a small proposed change, a reason it should transfer, a test on another task family and a way to revert it. Compare against the original baseline as well as the last accepted version.
- [Harness²](https://arxiv.org/abs/2610.14224) distinguishes adapting to the task at hand from improving how the agent adapts in future. Keep local repairs separate from persistent changes. Prefer an independent numeric reference whenever one exists.
- [R&D-Agent-Quant](https://arxiv.org/abs/2505.15155) and [Microsoft RD-Agent](https://github.com/microsoft/RD-Agent) connect hypotheses, experiments and subsequent proposals. Borrow the handoff between stages. Defer joint model and factor optimization because simultaneous changes obscure which intervention helped.
- [AutoScientist-Quant](https://arxiv.org/abs/2608.28632) discusses budget allocation, look-ahead failures and separating feedback from final testing. Record every attempt and decide in advance when to stop. A window used to guide the search is development data.
- [Auto-Alpha](https://arxiv.org/abs/2611.25732) separates candidate generation, semantic review and human admission to a factor library. Keep the lessons from rejected ideas alongside the evidence for accepted ones. Retrospective portfolio performance alone cannot isolate the value of this workflow.

## What counts as evidence in quantitative finance

- Harvey, Liu and Zhu, [*… and the Cross-Section of Expected Returns*](https://www.nber.org/papers/w20592). Searching many factors changes what constitutes convincing statistical evidence. Define the family of tests before examining outcomes. Avoid a universal significance cutoff.
- Bailey and López de Prado, [*The Deflated Sharpe Ratio*](https://davidhbailey.com/dhbpapers/deflated-sharpe.pdf). A possible diagnostic for selected risk-adjusted performance under multiple trials and non-normal returns. Document how the effective number of trials was estimated and show sensitivity to that assumption. Irrelevant to checking an accounting identity.
- Bailey, Borwein, López de Prado and Zhu, [*The Probability of Backtest Overfitting*](https://escholarship.org/uc/item/4w1110bb). Studies how a selection procedure can pick an in-sample winner that ranks poorly elsewhere. Consider this when a comparable panel of candidate returns exists. Preserve a separate chronological test for future performance.

## Data and tools to evaluate

| Resource | Proposed use | Important limitation |
| --- | --- | --- |
| [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html), [six size and momentum portfolios](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_6_port_form_sz_pr_12_2.html), [monthly momentum definition](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/det_mom_factor.html) | Reconstruct a published monthly factor from six portfolio returns. Save release identifiers and file digests. | Both inputs and target come from the same publisher. CRSP format and dividend treatment changed starting with the January 2025 release. Avoid mixing vintages. |
| [Fama/French three-factor definitions](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/f-f_factors.html) | Repeat with value and size using the correct size and book-to-market portfolios. | These tasks share a provider and structure. They offer limited evidence of transfer to other types of research. |
| [Open Source Asset Pricing](https://www.openassetpricing.com/) and [release notes](https://www.openassetpricing.com/data/) | Explore a second source of published signals and test portfolio returns. Compare definitions and coverage before comparing results. | Replications can share underlying data. Verify individual signal coverage, release dates and usage terms before choosing a study. |
| [Microsoft Qlib](https://github.com/microsoft/qlib) | Candidate for later experiment management, point-in-time storage and backtesting. | Framework features cannot certify the quality or availability dates of the source data. Evaluate against a transparent reference calculation before adoption. |

## Benchmark design references

These resources informed the [benchmark proposal](BENCHMARK.md). The task counts, pilot examples and adoption thresholds are original proposals. No external datasets, tasks or software have been imported.

| Reference | Design choice | Boundary |
| --- | --- | --- |
| [QF-Bench](https://github.com/QF-Bench/QuantitativeFinance-Bench) and [task directory](https://github.com/QF-Bench/QuantitativeFinance-Bench/tree/main/tasks) | Give the agent a quantitative deliverable with independently verifiable outputs. | The repository identifies a CC BY-NC 4.0 license. Design original cases and review terms before any reuse. |
| [Flex-RSI](https://github.com/flex-rsi/rsi-bench) | Keep splits, grading and budget control outside the agent's editable workflow. | Add our own comparison on unfamiliar quant tasks after freezing the learned procedure. |
| [AlphaBench](https://github.com/Yeashu/AlphaBench) | Log all trials and reserve data for a separate strategy assessment. | Hidden market performance is a later research question. It contributes no points to this pilot. |
| [Quant-Arena](https://arxiv.org/abs/2610.30113) | Freeze a strategy before exposing a later period and account for trading costs. | Evidence from one market and one period has limited scope. |

## Questions the literature leaves open

1. Can a change learned on an equity factor reconstruction catch a timing error in an unfamiliar dataset?
2. Does a persistent change outperform simply giving the fixed agent another attempt at the same cost?
3. Can the system reject invalid research while still accepting clean studies that find no economic effect?

The [evaluation protocol](EVALUATION.md) turns these questions into comparisons. No external return figure is a project target.
