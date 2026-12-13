# Running Quant-RSI-Bench

[Quick start](README.md#run-the-pilot) / [Case briefs](PILOT.md) / [Full proposal](BENCHMARK.md)

Practice version 0.1 uses 12 synthetic cases. Six claims are valid. The other six include one that cannot be verified from the available data. All answer keys are public. This release is for developing the evaluation process and testing adapters.

## Grade an existing participant

1. From the repository root, run `python -m quantbench export runs/trial/packets`. This creates 12 independent JSON files. Send only a packet to the participant for each attempt. Keep model context separate between cases.
2. Collect one UTF-8 JSON response per case in a separate directory, using the same filename as the packet. Avoid placing explanatory text, Markdown fences or other JSON files in that directory.
3. Run `python -m quantbench score runs/trial/responses --report runs/trial/report.json`. Choose a fresh report filename outside the input directory. A low score is a valid evaluation. A command error means the evaluation could not complete.

Each packet specifies the claim, allowed verdicts and reasons, observations and required evidence fields. Here is a complete public example response for the omitted-fee case.

```json
{
  "case_id": "62ab",
  "verdict": "reject",
  "reason": "missing_exit_fee",
  "evidence": {
    "first_entry": "2025-06-02T20:00Z",
    "gross": 3,
    "entry_fee": 2,
    "exit_fee": 2,
    "net": -1,
    "return_pct": -0.1,
    "stop_obeyed": 1
  }
}
```

Use the requested units. Dates are exact UTC strings at minute precision. A missing field differs from an explicit null. Numeric fields use an absolute tolerance of 0.000001 and no relative tolerance. The task's own rounding bound is part of the research calculation. It never widens the grader's numeric tolerance.

## Connect a trusted local adapter

The runner starts one fresh process per task. It sends a JSON packet on standard input and captures the single JSON object returned on standard output. The adapter chooses a final answer before scoring. Use absolute paths to scripts because each call starts in an empty temporary working directory. The [example adapter](examples/rule_agent.py) implements only the specific synthetic conventions in this pilot.

PowerShell calibration on a single case using the included calculator:

```powershell
python -m quantbench run runs/calibration --case-id 62ab --timeout 30 --seed 1 --agent python (Resolve-Path examples/rule_agent.py).Path
```

Omit `--case-id` to run the full set. The seed changes presentation order only. Put the executable and all its arguments last, after `--agent`. Calibration output lacks the other 11 responses. Scoring it as a complete run will count those 11 as missing.

The runner executes local commands with your permissions and environment. **Use trusted adapters only.** It provides no isolation from files, secrets, the answer key or network access. Configure any external model's permissions and spend limits separately. For a blind evaluation, deliver the packets into an independently isolated environment and collect responses for offline grading.

The default per-process timeout is 30 seconds. A timeout, process error or output over 64 KiB records an adapter failure and the runner exits nonzero after finishing the batch. A zero process exit indicates transport success only. The grader checks JSON and content separately. Standard error is discarded. No payment or model service is configured.

Each local run writes an attempts.jsonl record per call with packet and response digests, seed, duration and status. Keep the original response bytes unchanged. The grader checks recorded digests if the ledger exists. This detects accidental edits. Anyone with write access can change the ledger, so independent integrity review is still necessary. Use fresh output paths. Local runs under the root runs directory are ignored by Git.

## Compare three versions

Collect one complete run in each of these nine directories under a common root, for example `runs/study`.

| Version | Repeat directories | Intended behavior |
| --- | --- | --- |
| fixed | fixed/1, fixed/2, fixed/3 | Frozen incumbent |
| retry | retry/1, retry/2, retry/3 | Same incumbent with a second review inside the same allowance |
| candidate | candidate/1, candidate/2, candidate/3 | One frozen change learned on practice work |

Run `python -m quantbench compare runs/study --report runs/comparison.json`. Each directory follows the same response contract. Missing directories are errors. Missing responses inside a directory remain failed attempts. A retry must choose its final answer without seeing grades. Arrange the model, budget, review behavior and order outside the grader. Do not mix input snapshots.

The report pairs versions by case and repeat. It includes 36 observations per arm, the three repeat scores, a breakdown by family and candidate wins, ties, losses and percentage-point differences against both controls. The 108 observations represent **12 distinct practice cases**.

## Interpret the output

- A pass requires the correct ID, verdict, reason and every requested evidence field. Duplicate fields, extra fields and malformed responses fail. The JSON report names fields that failed.
- A false approval accepts a flawed claim. A false rejection rejects or withholds judgment on a valid claim. Missing or invalid verdicts are counted separately. Rejecting everything cannot earn full credit.
- Approving T3, T4 or B4 triggers a critical flag even if the evidence is incomplete. No automated promotion occurs.
- The practice score averages the pass rates of replication, timing and backtesting equally. Every run keeps all twelve cases in the denominator.
- Output correctness is machine-checked. Model identity, unauthorized information access, spending, trial history and the broader scientific interpretation require independent review. Timing logs alone do not establish equal cost. The reference run cannot support a claim about recursive improvement, strategy profitability or generalization.
