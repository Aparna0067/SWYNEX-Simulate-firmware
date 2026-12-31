"""Sensor monitor firmware simulator.
Assumptions: value > threshold -> ALERT, otherwise NORMAL.
Missing or non-numeric value/threshold, or repeated sample_id -> FAULT.
Missing values are never filled in. The original CSV is not changed.
Usage: python simulator.py [input.csv] [output.csv]
"""
import csv, math, sys

FIELDS = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]

def read_number(text):
    """Simulated sensor read: a finite number, or None if unusable."""
    try:
        number = float(text)
    except (TypeError, ValueError):
        return None
    return number if math.isfinite(number) else None

def get_state(value, threshold):
    v, t = read_number(value), read_number(threshold)
    if v is None or t is None:
        return "FAULT"
    return "ALERT" if v > t else "NORMAL"

def process(rows):
    seen, results = set(), []
    for row in rows:
        sid = (row.get("sample_id") or "").strip()
        state = get_state(row.get("value"), row.get("threshold"))
        if not sid or sid in seen:
            state = "FAULT"
        seen.add(sid)
        results.append({**row, "computed_state": state})
    return results

def main(src="practice-data.csv", dst="output.csv"):
    with open(src, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = [c for c in FIELDS if c not in (reader.fieldnames or [])]
        if missing:
            sys.exit(f"Missing columns: {missing}")
        results = process(reader)
    if not results:
        sys.exit("No records in input file")
    with open(dst, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, FIELDS + ["computed_state"], extrasaction="ignore")
        writer.writeheader()
        writer.writerows(results)
    for r in results:
        print(r["sample_id"], r["sensor"], r["value"], r["threshold"],
              "supplied:", r["status"], "computed:", r["computed_state"])

if __name__ == "__main__":
    main(*sys.argv[1:3])
