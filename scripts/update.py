#!/usr/bin/env python3
"""Fetch today's pay tables from humanswanted.io and file them.

Writes:
  data/latest.csv              the newest count
  data/daily/<yyyy-mm-dd>.csv  one file per count date
  data/monthly/<yyyy-mm>.csv   the last count of each month (overwritten until the month ends)
  data/history.csv             every daily count in one long table

Exits non-zero, writing nothing, when the download does not look like the pay tables,
so a bad response never replaces good data.
"""
import csv
import io
import os
import re
import sys
import urllib.request

SOURCE = "https://humanswanted.io/pay/data.csv"
HEADER = [
    "date",
    "group",
    "name",
    "open_listings",
    "priced_listings",
    "p25_start_usd_per_hour",
    "median_start_usd_per_hour",
    "p75_start_usd_per_hour",
]
GROUPS = {"all", "expertise", "field", "language", "platform"}
MIN_ROWS = 15
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def fetch() -> str:
    req = urllib.request.Request(SOURCE, headers={"User-Agent": "ai-training-pay-data updater (+https://humanswanted.io/pay)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        if r.status != 200:
            raise SystemExit(f"source answered {r.status}")
        return r.read().decode("utf-8")


def check(text: str) -> list[list[str]]:
    rows = list(csv.reader(io.StringIO(text)))
    if not rows or rows[0] != HEADER:
        raise SystemExit("unexpected header")
    body = [r for r in rows[1:] if r]
    if len(body) < MIN_ROWS:
        raise SystemExit(f"only {len(body)} rows")
    dates = {r[0] for r in body}
    if len(dates) != 1 or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", next(iter(dates))):
        raise SystemExit("rows do not share one valid date")
    for r in body:
        if len(r) != len(HEADER) or r[1] not in GROUPS:
            raise SystemExit(f"bad row: {r}")
        nums = [float(x) for x in r[3:]]
        open_, priced, p25, med, p75 = nums
        if not (0 < priced <= open_ and 0 < p25 <= med <= p75 < 1000):
            raise SystemExit(f"implausible row: {r}")
    if not any(r[1] == "all" for r in body):
        raise SystemExit("no overall row")
    return body


def write(path: str, rows: list[list[str]]) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(HEADER)
        w.writerows(rows)


def main() -> None:
    body = check(fetch())
    date = body[0][0]
    data = os.path.join(ROOT, "data")
    write(os.path.join(data, "latest.csv"), body)
    write(os.path.join(data, "daily", f"{date}.csv"), body)
    write(os.path.join(data, "monthly", f"{date[:7]}.csv"), body)

    history_path = os.path.join(data, "history.csv")
    history: list[list[str]] = []
    if os.path.exists(history_path):
        with open(history_path, newline="", encoding="utf-8") as f:
            history = [r for r in list(csv.reader(f))[1:] if r and r[0] != date]
    history.extend(body)
    history.sort(key=lambda r: (r[0], r[1], r[2]))
    write(history_path, history)
    print(f"{date}: {len(body)} rows; history {len(history)} rows")


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as e:  # network errors and the like
        print(f"update failed: {e}", file=sys.stderr)
        sys.exit(1)
