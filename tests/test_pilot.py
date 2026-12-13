from decimal import Decimal
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from examples.rule_agent import solve
from quantbench.answers import KEYS
from quantbench.cases import cases
from quantbench.runner import export, run, write_json
from quantbench.scoring import ARMS, compare, grade, parse, score, summarize


def reference(task):
    # Cross-check hand-authored keys using a separate calculation on public data.
    reply = solve(json.loads(json.dumps(task), parse_float=Decimal))
    return json.loads(json.dumps(reply, default=float))


class PilotTests(unittest.TestCase):
    def setUp(self):
        self.tasks = cases()
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_distribution(self):
        self.assertEqual(len(self.tasks), 12)
        self.assertEqual(self.tasks.keys(), KEYS.keys())
        for family in ("replication", "timing", "backtesting"):
            group = [key for key in KEYS.values() if key.family == family]
            self.assertEqual(len(group), 4)
            self.assertEqual(sum(k.verdict == "accept" for k in group), 2)

    def test_calculations_independent_of_keys(self):
        for case, task in self.tasks.items():
            with self.subTest(case=case):
                reply = reference(task)
                self.assertIn(reply["reason"], task["reasons"])
                self.assertIn(reply["verdict"], task["verdicts"])
                self.assertEqual(reply["evidence"].keys(), task["evidence_fields"].keys())
                self.assertEqual(grade(case, reply)["issues"], [])

    def test_failing_evidence_on_every_case(self):
        for case, task in self.tasks.items():
            reply = reference(task)
            for field in reply["evidence"]:
                with self.subTest(case=case, field=field):
                    partial = dict(reply["evidence"])
                    del partial[field]
                    self.assertFalse(grade(case, {**reply, "evidence": partial})["passed"])
            self.assertFalse(grade(case, {**reply, "reason": "guess"})["passed"])

    def test_no_type_coercion_or_nonfinite_values(self):
        task = self.tasks["ced4"]
        for invalid in (True, "1", None, 10**500, float("inf"), float("nan")):
            reply = reference(task)
            reply["evidence"]["position"] = invalid
            self.assertFalse(grade("ced4", reply)["passed"])

    def test_gap_precision_and_wrong_id(self):
        reply = reference(self.tasks["f2d9"])
        reply["evidence"]["2025-03"]["abs_gap"] += 0.0000004
        self.assertTrue(grade("f2d9", reply)["passed"])
        reply["evidence"]["2025-03"]["abs_gap"] += 0.000002
        self.assertFalse(grade("f2d9", reply)["passed"])
        reply["case_id"] = "another"
        self.assertIn("case_id", grade("f2d9", reply)["issues"])

    def test_blanket_verdicts(self):
        for verdict, approvals, rejections, critical in [
            ("accept", 6, 0, 3), ("reject", 0, 6, 0),
        ]:
            rows = [grade(case, {"verdict": verdict}) for case in self.tasks]
            totals = summarize(rows)
            self.assertEqual(totals["passed"], 0)
            self.assertEqual(totals["false_approval"], approvals)
            self.assertEqual(totals["false_rejection"], rejections)
            self.assertEqual(totals["critical"], critical)

    def test_reject_duplicate_keys_and_malformed_submissions(self):
        with self.assertRaises(ValueError):
            parse(b'{"verdict":"reject","verdict":"accept"}')
        (self.root / "ced4.json").write_bytes(b"{")
        (self.root / "e547.json").write_bytes(b"x" * 65537)
        (self.root / "83d5.json").write_bytes(b"[]")
        results = score(self.root)
        self.assertEqual(results["summary"]["no_verdict"], 12)
        self.assertEqual(results["summary"]["practice_score"], 0)
        self.assertEqual(sum("invalid_json" in row["issues"] for row in results["cases"]), 2)
        (self.root / "unknown.json").write_bytes(b"{}")
        with self.assertRaises(ValueError):
            score(self.root)

    def test_participant_export_and_no_overwrite(self):
        export(self.root / "packets")
        files = list((self.root / "packets").iterdir())
        self.assertEqual(len(files), 12)
        for path in files:
            task = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(task, self.tasks[path.stem])
            self.assertFalse({"verdict", "reason", "evidence", "critical", "label"} & task.keys())
        with self.assertRaises(FileExistsError):
            export(self.root / "packets")

    def test_adapter_roundtrip_and_edited_response(self):
        script = Path(__file__).resolve().parents[1] / "examples" / "rule_agent.py"
        dest = self.root / "run"
        run(dest, [sys.executable, str(script)], 15, 5, "62ab")
        self.assertEqual(score(dest)["summary"]["passed"], 1)
        with (dest / "62ab.json").open("ab") as f:
            f.write(b" ")
        self.assertEqual(score(dest)["summary"]["passed"], 0)
        self.assertTrue(any("unmatched_attempt" in r["issues"] for r in score(dest)["cases"]))

    def test_adapter_failure_remains_in_denominator(self):
        dest = self.root / "run"
        self.assertEqual(run(dest, [sys.executable, "-c", "exit(2)"], 10, 0, "b6a8"), 1)
        results = score(dest)
        self.assertTrue(any("exit_2" in row["issues"] for row in results["cases"]))
        self.assertEqual(results["summary"]["total"], 12)

    def test_timeout_is_recorded_and_never_passes(self):
        dest = self.root / "timeout"
        with patch("quantbench.runner.subprocess.run",
                   side_effect=subprocess.TimeoutExpired("adapter", 1)):
            self.assertEqual(run(dest, ["adapter"], 1, 0, "a71c"), 1)
        result = score(dest)
        self.assertEqual(result["summary"]["passed"], 0)
        self.assertEqual(sum("timeout" in r["issues"] for r in result["cases"]), 1)

    def test_reject_mismatched_input_snapshot(self):
        path = self.root / "attempts.jsonl"
        path.write_text(json.dumps({"case_id": "b6a8", "task_sha256": "stale"}),
                        encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "changed task"):
            score(self.root)

    def test_paired_comparison(self):
        with self.assertRaises(ValueError):
            compare(self.root)
        for arm in ARMS:
            for repeat in ("1", "2", "3"):
                dest = self.root / arm / repeat
                dest.mkdir(parents=True)
                for case, task in self.tasks.items():
                    reply = reference(task)
                    if arm == "fixed" and case == "83d5":
                        reply["verdict"] = "accept"
                    if arm == "retry" and repeat == "1" and case == "d912":
                        reply["reason"] = "wrong"
                    write_json(dest / f"{case}.json", reply)
        results = compare(self.root)
        self.assertEqual(results["arms"]["fixed"]["summary"]["critical"], 3)
        self.assertEqual(results["arms"]["fixed"]["summary"]["total"], 36)
        self.assertEqual(results["candidate_vs"]["fixed"],
                         {"gain_pp": 8.3333, "wins": 3, "losses": 0, "ties": 33})
        self.assertEqual(results["candidate_vs"]["retry"]["wins"], 1)
