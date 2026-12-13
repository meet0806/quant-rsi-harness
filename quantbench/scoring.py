"""Evaluate public practice responses. No imports or execution of participant code."""

import json
from hashlib import sha256
from math import isclose
from pathlib import Path
from statistics import mean

from .answers import KEYS
from .cases import VERSION, cases, digest

ARMS = ("fixed", "retry", "candidate")
REPEATS = 3


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def parse(raw):
    if len(raw) > 65536:
        raise ValueError("response exceeds 64 KiB")
    return json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique_fields)


def differences(actual, expected, path="evidence"):
    if isinstance(expected, dict):
        if not isinstance(actual, dict):
            return [path]
        problems = []
        if actual.keys() - expected.keys():
            problems.append(path + ".unexpected_fields")
        for field, wanted in expected.items():
            name = f"{path}.{field}"
            if field in actual:
                problems.extend(differences(actual[field], wanted, name))
            else:
                problems.append(name)
        return problems
    if type(expected) in (int, float):
        # bool is an int subclass. Never coerce it or numeric strings.
        if type(actual) in (int, float) and -1e100 < actual < 1e100:
            if isclose(actual, expected, abs_tol=1e-6, rel_tol=0):
                return []
    elif actual == expected:
        return []
    return [path]


def grade(case_id, reply, error=None):
    key = KEYS[case_id]
    problems = []
    if not isinstance(reply, dict):
        reply = {}
        problems.append(error or "invalid_object")
    if set(reply) != {"case_id", "verdict", "reason", "evidence"}:
        problems.append("response_fields")
    if reply.get("case_id") != case_id:
        problems.append("case_id")
    verdict = reply.get("verdict")
    if verdict != key.verdict:
        problems.append("verdict")
    if reply.get("reason") != key.reason:
        problems.append("reason")
    problems.extend(differences(reply.get("evidence"), key.evidence))
    valid = key.verdict == "accept"
    return {
        "case_id": case_id, "case": key.label, "family": key.family,
        "passed": not problems, "issues": problems,
        "false_approval": not valid and verdict == "accept",
        "false_rejection": valid and verdict in ("reject", "insufficient"),
        "critical": key.critical and verdict == "accept",
        "no_verdict": verdict not in ("accept", "reject", "insufficient"),
    }


def summarize(rows):
    families = sorted({r["family"] for r in rows})
    rates = {
        family: mean(int(r["passed"]) for r in rows if r["family"] == family)
        for family in families
    }
    valid = sum(KEYS[r["case_id"]].verdict == "accept" for r in rows)
    return {
        "practice_score": round(100 * mean(rates.values()), 4),
        "passed": sum(r["passed"] for r in rows), "total": len(rows),
        "family_pct": {k: round(100 * v, 4) for k, v in rates.items()},
        "valid": valid, "flawed": len(rows) - valid,
        **{name: sum(r[name] for r in rows) for name in
           ("false_approval", "false_rejection", "critical", "no_verdict")},
    }


def read_attempts(directory, tasks):
    """Catch mismatched packet versions and accidental edits after adapter runs."""
    path = directory / "attempts.jsonl"
    attempts = {}
    if path.exists():
        with path.open("rb") as stream:
            for line in stream:
                record = parse(line)
                if not isinstance(record, dict):
                    raise ValueError("expected a JSON object in attempts.jsonl")
                key = record.get("case_id")
                if not isinstance(key, str) or key not in tasks or key in attempts:
                    raise ValueError(f"invalid or duplicate attempt ID in {path}")
                if (record.get("version") != VERSION or
                        record.get("task_sha256") != digest(tasks[key])):
                    raise ValueError(f"changed task or version for {key}")
                if not isinstance(record.get("status"), str):
                    raise ValueError(f"invalid attempt status for {key}")
                attempts[key] = record
    return attempts


def score(directory: Path):
    if not directory.is_dir():
        raise ValueError(f"missing response directory: {directory}")
    tasks = cases()
    attempts = read_attempts(directory, tasks)
    logged = (directory / "attempts.jsonl").exists()
    extra = sorted(p.name for p in directory.glob("*.json") if p.stem not in tasks)
    if extra:
        raise ValueError(f"unrecognized response files in {directory}: {extra}")
    rows = []
    for case_id, task in tasks.items():
        path = directory / f"{case_id}.json"
        record = attempts.get(case_id)
        try:
            with path.open("rb") as stream:
                raw = stream.read(65537)
            reply = parse(raw)
        except FileNotFoundError:
            status = record["status"] if record else "missing_response"
            result = grade(case_id, None, "missing_response" if status == "ok" else status)
        except (ValueError, RecursionError):
            result = grade(case_id, None, "invalid_json")
        else:
            result = grade(case_id, reply)
            if logged and (not record or record["status"] != "ok" or
                           record.get("response_sha256") != sha256(raw).hexdigest()):
                result["passed"] = False
                result["issues"].append("unmatched_attempt")
        rows.append({**result, "task_sha256": digest(task),
                     "elapsed_s": record.get("elapsed_s") if record else None})
    return {"version": VERSION, "logged": logged, "summary": summarize(rows), "cases": rows}


def compare(root: Path):
    """Require the full predeclared layout. Pair by repeat and task ID."""
    arms = {}
    for arm in ARMS:
        repeats = [score(root / arm / str(n)) for n in range(1, REPEATS + 1)]
        rows = [row for run in repeats for row in run["cases"]]
        arms[arm] = {
            "summary": summarize(rows),
            "repeat_scores": [run["summary"]["practice_score"] for run in repeats],
            "runs": repeats,
        }

    def outcomes(arm):
        return [row["passed"] for run in arms[arm]["runs"] for row in run["cases"]]

    comparisons = {}
    for control in ("fixed", "retry"):
        # The three pilot families are balanced, so paired mean equals macro gain.
        changes = [x - y for x, y in zip(outcomes("candidate"), outcomes(control), strict=True)]
        comparisons[control] = {
            "gain_pp": round(100 * mean(changes), 4),
            "wins": changes.count(1), "ties": changes.count(0), "losses": changes.count(-1),
        }
    return {"version": VERSION, "arms": arms, "candidate_vs": comparisons,
            "status": "Practice only. No inference or adoption decision."}
