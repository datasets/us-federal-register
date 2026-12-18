"""Build data/federal-register-yearly.csv and data/federal-register-monthly.csv from the API facets in archive/.

The API's 1994 counts are far below every later year (128 final rules against 4,747 in 1995), so coverage starts in
1995. The latest year and month are still running and are flagged as incomplete.

    python3 scripts/build.py
"""
import csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SERIES = ["final_rules", "significant_final_rules", "proposed_rules", "notices", "presidential_documents", "executive_orders"]
FIRST_YEAR = 1995


def load(name, period):
    data = json.loads((ROOT / "archive" / f"{name}-{period}.json").read_text())
    return {k: v["count"] for k, v in data.items()}


def build(period):
    facets = {s: load(s, period) for s in SERIES}
    keys = sorted(k for k in facets["final_rules"] if int(k[:4]) >= FIRST_YEAR)
    rows = []
    for i, k in enumerate(keys):
        label = k[:4] if period == "yearly" else k[:7]
        row = {"year" if period == "yearly" else "month": int(label) if period == "yearly" else label}
        row.update({s: facets[s].get(k, 0) for s in SERIES})
        row["complete"] = "false" if i == len(keys) - 1 else "true"
        rows.append(row)
    name = f"federal-register-{period}.csv"
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(name, len(rows), rows[-1])
    return rows


def main():
    (ROOT / "data").mkdir(exist_ok=True)
    yearly, monthly = build("yearly"), build("monthly")
    # The yearly and monthly facets must agree.
    for y in yearly:
        for s in SERIES:
            assert y[s] == sum(m[s] for m in monthly if m["month"][:4] == str(y["year"])), (y["year"], s)


if __name__ == "__main__":
    main()
