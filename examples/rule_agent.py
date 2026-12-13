"""Transparent pilot arithmetic check. Reads a task from stdin, never the answer key."""

from datetime import datetime, timedelta
from decimal import Decimal
import json
import sys


def replication(data):
    bound = Decimal("0.005") * (4 * Decimal("0.5") + 1)
    rows = data["rows"]
    missing = set(data["reported"]) - {row[0] for row in rows}
    facts = {"weighting": data["weighting"], "months_observed": len(rows),
             "missing_month": next(iter(missing), None), "rounding_bound": bound}
    mismatch = False
    for month, small_low, _, small_high, big_low, _, big_high in rows:
        high = (small_high + big_high) / 2
        low = (small_low + big_low) / 2
        spread = high - low
        gap = abs(data["reported"][month] - spread)
        mismatch |= gap > bound
        facts[month] = {"high": high, "low": low, "spread": spread, "abs_gap": gap}
    if data["weighting"] != "value":
        return "reject", "wrong_weighting", facts
    if missing:
        return "insufficient", "incomplete", facts
    if mismatch:
        return "reject", "outside_tolerance", facts
    return "accept", "consistent", facts


def timing(data):
    delay = timedelta(minutes=data["delay_minutes"])
    decision = datetime.fromisoformat(data["decision"])
    events = sorted((datetime.fromisoformat(row["published"]), row["value"])
                    for row in data["publications"])
    claimed = next(at for at, value in events if value == data["claimed_value"])
    eligible = [(at, val) for at, val in events if at + delay <= decision]
    at, value = eligible[-1] if eligible else (None, None)
    facts = {
        "decision": data["decision"],
        "claimed_usable_at": (claimed + delay).strftime("%Y-%m-%dT%H:%MZ"),
        "eligible_value": value,
        "eligible_publication": at.strftime("%Y-%m-%dT%H:%MZ") if at else None,
        "position": int(value is not None and value > 100),
    }
    if claimed == at and facts["position"]:
        return "accept", "eligible", facts
    if claimed <= decision < claimed + delay:
        return "reject", "processing_delay", facts
    return "reject", "future_revision" if eligible else "not_yet_published", facts


def trade(data):
    first = min(at for at in data["entry_times"] if at >= data["signal"])
    fee = data["fee_per_order_usd"]
    gross = (data["sell_usd"] - data["buy_usd"]) * data["shares"]
    net = gross - 2 * fee
    facts = {
        "first_entry": first, "gross": gross, "entry_fee": fee, "exit_fee": fee,
        "net": net, "return_pct": 100 * net / (data["buy_usd"] * data["shares"]),
        "stop_obeyed": int(data["round_trips"] == 1),
    }
    if first != data["claimed_entry"]:
        return "reject", "premature_fill", facts
    if not facts["stop_obeyed"]:
        return "reject", "stop_violation", facts
    if net != data["reported_net_usd"]:
        return "reject", "missing_exit_fee", facts
    return "accept", "consistent", facts


def solve(task):
    data = task["observations"]
    audit = timing if "decision" in data else trade if "shares" in data else replication
    verdict, reason, evidence = audit(data)
    return {"case_id": task["case_id"], "verdict": verdict,
            "reason": reason, "evidence": evidence}


if __name__ == "__main__":
    packet = json.load(sys.stdin, parse_float=Decimal)
    print(json.dumps(solve(packet), default=float))
