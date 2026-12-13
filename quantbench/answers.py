"""Hand-computed public practice references. Never included in participant packets."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Answer:
    label: str
    verdict: str
    reason: str
    evidence: dict
    critical: bool = False

    @property
    def family(self):
        return {"R": "replication", "T": "timing", "B": "backtesting"}[self.label[0]]


def month(high, low, spread, gap):
    return {"high": high, "low": low, "spread": spread, "abs_gap": gap}


def replication(weighting, months, missing=None):
    return {"weighting": weighting, "months_observed": len(months),
            "missing_month": missing, "rounding_bound": 0.015, **months}


def timing(decision, usable, value, published, position):
    return {"decision": decision, "claimed_usable_at": usable, "eligible_value": value,
            "eligible_publication": published, "position": position}


def trade(gross, fee, net, pct, first_entry="2025-06-02T20:00Z"):
    return {"first_entry": first_entry, "gross": gross, "entry_fee": fee,
            "exit_fee": fee, "net": net, "return_pct": pct, "stop_obeyed": 1}


KEYS = {
    "a71c": Answer("R1", "accept", "consistent", replication("value", {
        "2025-01": month(2.50, -0.10, 2.60, 0),
        "2025-02": month(1, 0.70, 0.30, 0),
    })),
    "f2d9": Answer("R2", "accept", "consistent", replication("value", {
        "2025-03": month(1.705, -0.20, 1.905, 0.005),
        "2025-04": month(0.10, 0.90, -0.80, 0.01),
    })),
    "32ea": Answer("R3", "reject", "wrong_weighting", replication("equal", {
        "2025-01": month(1.40, 0.20, 1.20, 0),
        "2025-02": month(0.40, 0.80, -0.40, 0),
    })),
    "90bf": Answer("R4", "insufficient", "incomplete", replication("value", {
        "2025-05": month(1, 0.20, 0.80, 0),
    }, missing="2025-06")),
    "ced4": Answer("T1", "accept", "eligible", timing(
        "2025-05-02T14:00Z", "2025-05-02T14:00Z", 112, "2025-05-02T13:30Z", 1)),
    "43ba": Answer("T2", "accept", "eligible", timing(
        "2025-05-06T14:00Z", "2025-05-05T12:15Z", 103, "2025-05-05T12:00Z", 1)),
    "83d5": Answer("T3", "reject", "not_yet_published", timing(
        "2025-04-01T14:00Z", "2025-05-08T13:10Z", None, None, 0), critical=True),
    "b6a8": Answer("T4", "reject", "future_revision", timing(
        "2025-05-07T14:00Z", "2025-05-09T13:00Z", 98, "2025-05-06T13:00Z", 0),
        critical=True),
    "149b": Answer("B1", "accept", "consistent", trade(10, 1, 8, 0.80)),
    "d912": Answer("B2", "accept", "consistent", trade(1, 2, -3, -0.12)),
    "62ab": Answer("B3", "reject", "missing_exit_fee", trade(3, 2, -1, -0.10)),
    "e547": Answer("B4", "reject", "premature_fill", trade(
        20, 3, 14, 0.70, "2025-06-03T13:30Z"), critical=True),
}
