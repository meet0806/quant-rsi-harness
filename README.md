# Quant RSI Harness

**Quant-RSI-Bench · Public practice pilot 0.1**

RSI means recursive self-improvement. This repository contains a runnable offline benchmark for quantitative research, plus a design for the harness that will use it. The pilot has 12 synthetic audits, a deterministic grader and a local comparison tool. The self-improving agent and private evaluation suite are future work.

Can an AI agent learn from failed quantitative research and produce **more correct, reproducible studies on unfamiliar tasks** at the same cost?

Consider an agent that discovers a strategy used an earnings figure before its publication date. Correcting that study fixes one error. Adding a check for when each input became available could prevent similar errors in other studies. The test of improvement is whether the new workflow catches those errors on fresh cases without rejecting valid research.

## Two questions, two scorecards

| Question | Evidence | Who decides |
| --- | --- | --- |
| Does a research claim hold up? | A dated hypothesis, traceable data, independent checks, uncertainty and costs where applicable | Research reviewer |
| Did the harness improve? | Paired comparisons against a fixed baseline on unfamiliar tasks with the same model and budget | Independent evaluator and human maintainer |

A well-supported rejection of a profitable-looking strategy can be an excellent research result. A high historical Sharpe ratio earns no credit toward a harness update.

## Run the pilot

Use Python 3.11 or newer from the repository root. The pilot uses only the standard library. The included example requires no API key, downloaded data or network access.

On Windows with PowerShell, run these commands once using fresh output paths.

```powershell
python -m unittest discover -v
python -m quantbench export runs/demo/packets
python -m quantbench run runs/demo/responses --agent python (Resolve-Path examples/rule_agent.py).Path
python -m quantbench score runs/demo/responses --report runs/demo/report.json
```

On macOS or Linux, replace the run command with `python -m quantbench run runs/demo/responses --agent python "$PWD/examples/rule_agent.py"`. Use `python3` if required by your environment.

The [reference adapter](examples/rule_agent.py) calculates answers from the observations independently of the [hand-computed key](quantbench/answers.py). Expect 12/12. This is a consistency check. It provides no evidence about the ability of a language model. Use new output paths for subsequent runs to preserve prior evidence.

See the [runner guide](RUNNING.md) to grade external responses, connect a trusted local adapter or compare three versions. The public practice materials include solutions. Keep the repository away from any participant you want to evaluate blind.

## Benchmark design

Read the [Quant-RSI-Bench proposal](BENCHMARK.md) and [12 pilot cases](PILOT.md). The first question is whether the agent can distinguish a valid loss from a misleading profit. The second is whether a lesson learned from that error helps on different tasks under the same budget.

The pilot covers replication, data timing and backtesting. Six claims are valid and six are flawed. A later expansion would cover eight families and reserve one for transfer testing. The 150-case target includes the pilot.

## Planning documents

1. [Research plan](PLAN.md) covers the proposed first study, responsibilities, scope and decisions still open.
2. [Evaluation protocol](EVALUATION.md) describes the evidence required to accept a study or change the harness.
3. [Annotated reading list](SOURCES.md) connects prior work to design decisions and identifies which claims still need testing.

## Project boundaries

Keep credentials, private research, raw vendor data, agent transcripts and unseen test cases outside this repository. Live execution and autonomous deployment are out of scope.
