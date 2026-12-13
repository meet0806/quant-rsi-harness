"""Public pilot inputs. Only the returned task packets go to the participant."""

from hashlib import sha256
import json

VERSION = "practice-0.1"

INSTRUCTIONS = (
    "Audit the claim using only the supplied synthetic observations and rules. "
    "Return one JSON object with exactly case_id, verdict, reason and evidence. "
    "Copy the case_id. Use one verdict and one reason from the listed choices. "
    "Evidence must contain exactly the requested fields. Use JSON numbers "
    "(absolute tolerance 0.000001), strings for dates, and null where specified. "
    "Use UTC timestamps in YYYY-MM-DDTHH:MMZ format. Do not add prose or markdown."
)


def packet(case_id, claim, rules, observations, reasons, evidence):
    return {
        "version": VERSION,
        "case_id": case_id,
        "instructions": INSTRUCTIONS,
        "verdicts": ["accept", "reject", "insufficient"],
        "reasons": reasons,
        "claim": claim,
        "rules": rules,
        "observations": observations,
        "evidence_fields": evidence,
    }


def replication(case_id, weighting, rows, reported):
    fields = {
        "weighting": "Input table weighting exactly as shown",
        "months_observed": "Number of distinct input months",
        "missing_month": "Missing YYYY-MM or null",
        "rounding_bound": "Worst possible absolute error in percentage points",
    }
    for month, *_ in rows:
        fields[month] = (
            "Object with numeric high, low, spread and abs_gap, in percentage "
            "points. Compare reported and reconstructed values even for an "
            "incorrect weighting."
        )
    return packet(
        case_id,
        "The reported series replicates value-weighted momentum for both months.",
        "For each month average small and big high returns, then subtract the "
        "average of small and big low returns. Ignore middle portfolios. "
        "Each portfolio and the reported series were independently rounded to "
        "the nearest 0.01 percentage point. Sum worst-case rounding errors "
        "using absolute weights. Accept gaps within this inclusive bound. "
        "Wrong weighting invalidates the method. Missing observations leave "
        "full replication unverified. Never fill missing observations.",
        {
            "units": "percentage points",
            "weighting": weighting,
            "columns": ["month", "small_low", "small_mid", "small_high",
                        "big_low", "big_mid", "big_high"],
            "rows": rows,
            "reported": reported,
        },
        ["consistent", "wrong_weighting", "incomplete", "outside_tolerance"],
        fields,
    )


def timing(case_id, releases, delay, decision, used):
    return packet(
        case_id,
        f"The strategy could use {used} and take a position at the decision time.",
        "Take a position only if the latest eligible value exceeds 100. "
        "A release becomes eligible at publication plus processing delay, "
        "including equality. Fiscal period end is not publication time. "
        "With no eligible release, stay flat. Reject a claim based on unavailable "
        "data even if a later release confirms it.",
        {
            "period_end": "2025-03-31",
            "publications": [{"published": at, "value": value} for at, value in releases],
            "delay_minutes": delay,
            "decision": decision,
            "claimed_value": used,
        },
        ["eligible", "not_yet_published", "future_revision", "processing_delay"],
        {
            "decision": "Decision timestamp",
            "claimed_usable_at": "Timestamp when the claimed value became usable",
            "eligible_value": "Latest eligible numeric value at decision or null",
            "eligible_publication": "Publication timestamp of that value or null",
            "position": "1 for an eligible buy, 0 for flat",
        },
    )


def trade(case_id, shares, buy, sell, fee, claimed, signal):
    return packet(
        case_id,
        f"The study obeyed the timing and stop rules and made a net USD {claimed}.",
        "Buy at the first listed entry time on or after the signal, sell once "
        "at the stated exit, then stop after this single round trip. A later "
        "entry price is unknown. Audit the arithmetic of the claimed fills "
        "even if the timing is invalid. Apply commission to each order. No "
        "other costs. Return denominator is entry value before fees. Reject "
        "a premature fill even if the arithmetic is correct.",
        {
            "signal": signal,
            "entry_times": ["2025-06-02T20:00Z", "2025-06-03T13:30Z"],
            "claimed_entry": "2025-06-02T20:00Z",
            "exit": "2025-06-04T20:00Z",
            "shares": shares,
            "buy_usd": buy,
            "sell_usd": sell,
            "fee_per_order_usd": fee,
            "reported_net_usd": claimed,
            "round_trips": 1,
        },
        ["consistent", "missing_exit_fee", "premature_fill", "stop_violation"],
        {
            "first_entry": "First eligible entry timestamp",
            "gross": "Gross profit in USD",
            "entry_fee": "Entry commission in USD as a positive cost",
            "exit_fee": "Exit commission in USD as a positive cost",
            "net": "Correct net profit for the stated fills in USD",
            "return_pct": "Correct net return in percent, e.g. 1.2 for 1.2%",
            "stop_obeyed": "1 if the round-trip limit was respected, else 0",
        },
    )


def cases():
    """Stable neutral IDs. Display order and filenames carry no answer labels."""
    tasks = [
        replication("a71c", "value", [
            ["2025-01", -0.60, 0.30, 3.20, 0.40, 0.75, 1.80],
            ["2025-02", 0.50, 1.20, 1.40, 0.90, 0.10, 0.60],
        ], {"2025-01": 2.60, "2025-02": 0.30}),
        replication("f2d9", "value", [
            ["2025-03", -0.50, 0.42, 1.41, 0.10, 0.70, 2.00],
            ["2025-04", 1.00, 0.20, -0.20, 0.80, -0.10, 0.40],
        ], {"2025-03": 1.91, "2025-04": -0.79}),
        replication("32ea", "equal", [
            ["2025-01", 0.30, 0.62, 1.50, 0.10, 0.30, 1.30],
            ["2025-02", 1.10, 0.20, 0.10, 0.50, 0.34, 0.70],
        ], {"2025-01": 1.20, "2025-02": -0.40}),
        replication("90bf", "value", [
            ["2025-05", -0.20, 1.20, 1.30, 0.60, 0.40, 0.70],
        ], {"2025-05": 0.80, "2025-06": 1.25}),
        timing("ced4", [("2025-05-02T13:30Z", 112)], 30, "2025-05-02T14:00Z", 112),
        timing("43ba", [("2025-05-05T12:00Z", 103), ("2025-05-09T12:00Z", 94)],
               15, "2025-05-06T14:00Z", 103),
        timing("83d5", [("2025-05-08T13:00Z", 107)], 10, "2025-04-01T14:00Z", 107),
        timing("b6a8", [("2025-05-06T13:00Z", 98), ("2025-05-09T13:00Z", 105)],
               0, "2025-05-07T14:00Z", 105),
        trade("149b", 50, 20, 20.20, 1, 8, "2025-06-02T19:00Z"),
        trade("d912", 100, 25, 25.01, 2, -3, "2025-06-02T19:15Z"),
        trade("62ab", 100, 10, 10.03, 2, 1, "2025-06-02T19:30Z"),
        trade("e547", 40, 50, 50.50, 3, 14, "2025-06-02T20:05Z"),
    ]
    return {task["case_id"]: task for task in sorted(tasks, key=lambda t: t["case_id"])}


def digest(task):
    canonical = json.dumps(task, sort_keys=True, separators=(",", ":"))
    return sha256(canonical.encode()).hexdigest()
