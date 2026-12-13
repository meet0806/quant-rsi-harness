"""CLI for Quant-RSI-Bench."""

import argparse
from pathlib import Path
import sys

from .cases import cases
from .runner import export, run, write_json
from .scoring import compare, score


def show(label, summary):
    print(f"{label}: {summary['passed']}/{summary['total']} passed | "
          f"score {summary['practice_score']:.2f}/100 | "
          f"false approvals {summary['false_approval']}/{summary['flawed']} | "
          f"false rejections {summary['false_rejection']}/{summary['valid']} | "
          f"critical {summary['critical']} | missing/invalid verdicts {summary['no_verdict']}")


def main():
    cli = argparse.ArgumentParser(prog="python -m quantbench")
    commands = cli.add_subparsers(dest="action", required=True)
    for action, description in [
        ("export", "write 12 participant packets to a new folder"),
        ("run", "invoke a trusted local JSON adapter once per case"),
        ("score", "score a folder of responses"),
        ("compare", "compare fixed, retry and candidate across three repeats"),
    ]:
        parser = commands.add_parser(action, help=description)
        parser.add_argument("directory", type=Path)
        if action in ("score", "compare"):
            parser.add_argument("--report", type=Path, help="write a new JSON report outside responses")
        if action == "run":
            parser.add_argument("--timeout", type=int, default=30, help="seconds per case")
            parser.add_argument("--seed", type=int, default=1, help="task order seed")
            parser.add_argument("--case-id", choices=sorted(cases()), help="one case for calibration")
            parser.add_argument("--agent", nargs=argparse.REMAINDER, required=True,
                                help="executable and arguments, last option. Use absolute paths.")
    args = cli.parse_args()
    try:
        if args.action == "export":
            export(args.directory)
            print(f"Exported {len(cases())} practice packets to {args.directory}")
            return 0
        if args.action == "run":
            failures = run(args.directory, args.agent, args.timeout, args.seed, args.case_id)
            print(f"Responses in {args.directory}. Adapter failures: {failures}")
            return int(bool(failures))
        if args.action == "score":
            report = score(args.directory)
            show("Practice", report["summary"])
            for result in report["cases"]:
                if not result["passed"]:
                    print(result["case_id"], result["case"], ", ".join(result["issues"]))
        else:
            report = compare(args.directory)
            for arm, data in report["arms"].items():
                show(arm, data["summary"])
                print("  Repeat scores:", data["repeat_scores"])
            for arm, delta in report["candidate_vs"].items():
                print(f"Candidate vs {arm}: {delta['gain_pp']:+.2f} pp | "
                      f"{delta['wins']} wins, {delta['ties']} ties, {delta['losses']} losses")
            print(report["status"])
        if args.report:
            if args.report.resolve().is_relative_to(args.directory.resolve()):
                raise ValueError("report must be outside the input directory")
            write_json(args.report, report)
    except (ValueError, OSError) as exc:
        cli.error(str(exc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
