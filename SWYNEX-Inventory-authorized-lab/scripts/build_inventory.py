#!/usr/bin/env python3
"""Build an asset inventory from alert records. Usage: build_inventory.py IN.csv OUT_DIR"""
import csv, re, sys, os
from datetime import datetime

FIELDS = ["alert_id", "timestamp", "asset", "event", "severity", "source"]
SEV_ORDER = {"low": 1, "medium": 2, "high": 3}   # documented constraint
ID_RE = re.compile(r"^ALERT-\d{4}$")
OWNERS = {}
with open(os.path.join(os.path.dirname(__file__), "..", "docs", "asset_owners.csv")) as f:
    for r in csv.DictReader(f):
        OWNERS[r["asset"]] = r["owner"]

def check(row, seen):
    """Return list of problems; never silently fix values."""
    p = []
    for k in FIELDS:
        if not (row.get(k) or "").strip():
            p.append(f"missing {k}")
    if row.get("alert_id") and not ID_RE.match(row["alert_id"]):
        p.append("alert_id format invalid")
    if row.get("alert_id") in seen:
        p.append("duplicate alert_id")
    if row.get("severity") and row["severity"] not in SEV_ORDER:
        p.append(f"severity '{row['severity']}' not in low/medium/high")
    if row.get("timestamp"):
        try:
            datetime.strptime(row["timestamp"], "%Y-%m-%dT%H:%M:%SZ")
        except ValueError:
            p.append("timestamp not ISO 8601 UTC")
    return p

def main(inp, out):
    os.makedirs(out, exist_ok=True)
    with open(inp, newline="") as f:
        rd = csv.DictReader(f)
        if rd.fieldnames != FIELDS:
            print(f"ERROR: unexpected header {rd.fieldnames}"); sys.exit(2)
        rows = list(rd)
    print(f"Read {len(rows)} record(s) from {inp}")
    valid, rejects, seen = [], [], set()
    for i, r in enumerate(rows, start=2):  # line 1 is header
        probs = check(r, seen)
        if probs:
            rejects.append({"line": i, **r, "problems": "; ".join(probs)})
        else:
            valid.append(r); seen.add(r["alert_id"])
    inv = {}
    for r in valid:
        a = inv.setdefault(r["asset"], {"n": 0, "sev": {"low": 0, "medium": 0, "high": 0},
                           "events": set(), "sources": set(), "ts": []})
        a["n"] += 1; a["sev"][r["severity"]] += 1
        a["events"].add(r["event"]); a["sources"].add(r["source"]); a["ts"].append(r["timestamp"])
    cols = ["asset", "owner_synthetic", "alert_count", "low", "medium", "high",
            "highest_severity", "events", "sources", "first_seen", "last_seen"]
    with open(os.path.join(out, "asset_inventory.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(cols)
        for asset in sorted(inv):
            a = inv[asset]
            hi = max((s for s in a["sev"] if a["sev"][s]), key=SEV_ORDER.get)
            w.writerow([asset, OWNERS.get(asset, "UNASSIGNED (no owner documented)"), a["n"],
                        a["sev"]["low"], a["sev"]["medium"], a["sev"]["high"], hi,
                        "|".join(sorted(a["events"])), "|".join(sorted(a["sources"])),
                        min(a["ts"]), max(a["ts"])])
    with open(os.path.join(out, "rejected_records.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["line"] + FIELDS + ["problems"])
        w.writeheader(); w.writerows(rejects)
    print(f"Accepted: {len(valid)} | Rejected: {len(rejects)} | Assets in inventory: {len(inv)}")
    for r in rejects:
        print(f"  REJECTED line {r['line']} ({r['alert_id'] or 'no id'}): {r['problems']}")
    if not rows:
        print("NOTE: input had no records; empty inventory written (header only).")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
