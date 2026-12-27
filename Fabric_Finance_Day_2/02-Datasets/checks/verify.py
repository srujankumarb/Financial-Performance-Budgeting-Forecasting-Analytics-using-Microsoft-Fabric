"""Reconcile the synthetic CSVs locally. No external packages or network access."""
from collections import defaultdict
from csv import DictReader
from datetime import date
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def rows(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as source:
        return list(DictReader(source))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def keyed(data, key, count):
    result = {r[key]: r for r in data}
    require(len(result) == len(data) == count and "" not in result, key)
    return result


def verify():
    accounts = keyed(rows("input/accounts.csv"), "AccountCode", 9)
    centres = keyed(rows("input/cost_centres.csv"), "CentreCode", 16)
    months = keyed(rows("input/months.csv"), "MonthStart", 36)
    actual = keyed(rows("input/actuals.csv"), "PostingID", 15616)
    extra = keyed(rows("refresh_only/december_2026.csv"), "PostingID", 488)
    require(actual.keys().isdisjoint(extra), "Duplicate December posting ID")
    budget = rows("input/budget.csv")
    groups = defaultdict(lambda: defaultdict(Decimal))
    keys = set()
    for scenario, data in [("Actual", actual.values()), ("Budget", budget),
                           ("Refresh only", extra.values())]:
        for row in data:
            dt = date.fromisoformat(row.get("PostingDate") or row["MonthStart"])
            month = dt.replace(day=1).isoformat()
            centre, code = row["CentreCode"], row["AccountCode"]
            require(month in months and centre in centres and code in accounts, row)
            amount = Decimal(row["AmountINR"])
            require(amount.is_finite() and amount >= 0 and amount % Decimal(".01") == 0, row)
            if scenario == "Budget":
                require(dt.day == 1, "Budget date must begin a month")
                keys.add((month, centre, code))
            group = accounts[code]["PLGroup"]
            periods = [month]
            if "2026-04-01" <= month <= "2026-11-01":
                periods.append("Apr-Nov 2026")
            for period in periods:
                values = groups[period, scenario]
                values["Rows"] += 1
                values[group] += amount
    require(len(keys) == len(budget) == 432, "Monthly budget grain")
    controls = rows("checks/control_totals.csv")
    require(len(controls) == len(groups) == 47, "Expected 47 control rows")
    fields = ["Rows", "Revenue", "COGS", "GrossProfit", "OpEx", "EBITDA",
              "Depreciation", "OperatingProfit"]
    for ref in controls:
        key = ref["Period"], ref["Scenario"]
        values = groups.pop(key)
        values["GrossProfit"] = values["Revenue"] - values["COGS"]
        values["EBITDA"] = values["GrossProfit"] - values["OpEx"]
        values["Depreciation"] = values["DA"]
        values["OperatingProfit"] = values["EBITDA"] - values["DA"]
        for name in fields:
            require(values[name] == Decimal(ref[name]), (key, name, values[name], ref[name]))
        if key[0] == "Apr-Nov 2026":
            print(key, "operating profit in INR", values["OperatingProfit"])
    # A local illustration of matching by posting ID for a repeat delivery.
    merged = actual.copy()
    for run in (1, 2):
        merged.update(extra)
        require(len(merged) == 16104, "Posting count after December replay")
        print("December load", run, "distinct postings", len(merged))
    print("PASS. All 47 source controls reconcile.")


if __name__ == "__main__":
    verify()
