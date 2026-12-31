"""Validation cases. All inputs are SYNTHETIC."""
from simulator import process

def row(sid, value, threshold="50"):
    return {"sample_id": sid, "value": value, "threshold": threshold}

CASES = [
    ("Normal reading", [row("S1", "40")], ["NORMAL"]),
    ("Above threshold", [row("S1", "60")], ["ALERT"]),
    ("Equal to threshold", [row("S1", "50")], ["NORMAL"]),
    ("Missing value", [row("S1", "")], ["FAULT"]),
    ("Non-numeric value", [row("S1", "abc")], ["FAULT"]),
    ("Duplicate sample_id", [row("S1", "40"), row("S1", "40")], ["NORMAL", "FAULT"]),
    ("Empty input", [], []),
]

failed = 0
for name, rows, expected in CASES:
    observed = [r["computed_state"] for r in process(rows)]
    ok = observed == expected
    failed += not ok
    print(f"{'PASS' if ok else 'FAIL'} | {name} | expected {expected} | observed {observed}")
print(f"{len(CASES) - failed}/{len(CASES)} passed")
raise SystemExit(bool(failed))
