#!/usr/bin/env python3
"""Refresh the NHS bed figures from NHS England's quarterly KH03 bed statistics.

Reads the "Beds Timeseries 2010-11 onwards" workbook linked from NHS England's
Bed Availability and Occupancy (KH03) page and writes the latest quarter for
England, the same quarter a year earlier and the first quarter in the series to
_data/landmark_beds.json, for the Capacity section of "The NHS in numbers".
NHS England publishes a new quarter roughly every three months (February, May,
August and November).

Runs in the "Refresh landmark numbers" GitHub Action. Run locally with:
    python scripts/landmark_numbers/update_beds.py
"""
import datetime as dt
import io
import json
import re
import sys
from pathlib import Path

import pandas as pd
import requests

API = "https://www.england.nhs.uk/statistics/wp-json/wp/v2/pages"
PAGE = "https://www.england.nhs.uk/statistics/statistical-work-areas/bed-availability-and-occupancy/bed-availability-and-occupancy-kh03/"
OUT = Path(__file__).resolve().parents[2] / "_data" / "landmark_beds.json"
SESSION = requests.Session()
SESSION.headers["User-Agent"] = "Mozilla/5.0 (Discerning Learning landmark numbers)"

# The 1987-88 average comes from the older KH03 series (Beds Time Series, 1987-88 to
# 2009-10, on the same page). That file no longer changes, so the figure is fixed here.
HISTORY = {"year": "1987/88", "overnight_total": 297364,
           "source": "Department of Health, KH03 beds time series 1987-88 to 2009-10"}

SECTORS = {"Total": "total", "General & Acute": "general_acute", "Mental Illness": "mental_illness",
           "Maternity": "maternity", "Learning Disabilities": "learning_disabilities"}
QUARTER_MONTHS = {"Q1": ("April", "June", 0), "Q2": ("July", "September", 0),
                  "Q3": ("October", "December", 0), "Q4": ("January", "March", 1)}


def timeseries_url():
    """The current time series workbook, from the KH03 page (the HTML page itself sits behind a bot check)."""
    r = SESSION.get(API, params={"slug": "bed-availability-and-occupancy-kh03"}, timeout=60)
    r.raise_for_status()
    pages = r.json()
    if not pages:
        sys.exit("KH03 page not found in NHS England's statistics API")
    links = re.findall(r'href="([^"]+Beds-Timeseries-2010-11-onwards[^"]*\.xlsx)"', pages[0]["content"]["rendered"])
    if not links:
        sys.exit("No Beds-Timeseries-2010-11-onwards .xlsx link on the KH03 page")
    return links[0], pages[0]["modified"][:10]


def read_sheet(book, sheet):
    """England rows of one sheet, keyed by (year, quarter), with available, occupied and % occupied by sector."""
    df = pd.read_excel(book, sheet_name=sheet, header=None)
    head = next((i for i in range(len(df)) if str(df.iat[i, 1]).strip() == "Year"), None)
    if head is None:
        sys.exit(f"{sheet}: header row with 'Year' not found")
    group, cols = None, {}
    for c in range(df.shape[1]):
        g = df.iat[head - 1, c]
        if isinstance(g, str) and g.strip():
            group = {"Available": "available", "Occupied": "occupied", "% Occupied": "occupancy"}.get(g.strip())
        name = df.iat[head, c]
        if group and isinstance(name, str) and name.strip() in SECTORS:
            cols[(group, SECTORS[name.strip()])] = c
    if len(cols) != 15:
        sys.exit(f"{sheet}: expected 15 bed columns, found {len(cols)}")
    rows = {}
    for i in range(head + 1, len(df)):
        year, q, org = df.iat[i, 1], df.iat[i, 2], df.iat[i, 3]
        if not (isinstance(year, str) and re.fullmatch(r"\d{4}/\d{2}", year) and org == "England"):
            continue
        num = lambda c: None if pd.isna(df.iat[i, c]) or df.iat[i, c] == "-" else float(df.iat[i, c])
        rows[(year, q)] = {g: {s: num(c) for (gg, s), c in cols.items() if gg == g}
                           for g in ("available", "occupied", "occupancy")}
    if not rows:
        sys.exit(f"{sheet}: no England rows")
    return rows


def quarter_text(year, q):
    first, last, later = QUARTER_MONTHS[q]
    y = int(year[:4]) + later
    return f"{first} to {last} {y}"


def summary(row):
    beds = lambda d: {k: (None if v is None else round(v)) for k, v in d.items()}
    pct = lambda d: {k: (None if v is None else round(v * 100, 1)) for k, v in d.items()}
    return {"available": beds(row["available"]), "occupied": beds(row["occupied"]),
            "occupancy_pct": pct(row["occupancy"])}


def main():
    url, page_modified = timeseries_url()
    r = SESSION.get(url, timeout=120)
    r.raise_for_status()
    book = pd.ExcelFile(io.BytesIO(r.content))
    overnight = read_sheet(book, "Open Overnight")
    day_only = read_sheet(book, "Open Day Only")

    year, q = max(overnight, key=lambda k: (k[0], k[1]))
    prev_year = f"{int(year[:4]) - 1}/{str(int(year[:4]))[-2:]}"
    first = min(overnight, key=lambda k: (k[0], k[1]))
    latest = summary(overnight[(year, q)])
    total = latest["available"]["total"]
    if not 80000 < total < 200000:
        sys.exit(f"Implausible overnight bed total {total} for {q} {year}")
    if (year, q) not in day_only:
        sys.exit(f"No day-only figures for {q} {year}")

    data = {
        "quarter": f"{q} {year}",
        "period": quarter_text(year, q),
        "overnight": latest,
        "day_only": summary(day_only[(year, q)]),
        "year_earlier": None,
        "first": {"quarter": f"{first[1]} {first[0]}",
                  "overnight_total": round(overnight[first]["available"]["total"])},
        "history": HISTORY,
        "source": "NHS England, Bed Availability and Occupancy (KH03)",
        "source_page": PAGE,
        "file_url": url,
        "page_updated": page_modified,
    }
    if (prev_year, q) in overnight:
        data["year_earlier"] = {"quarter": f"{q} {prev_year}", "period": quarter_text(prev_year, q),
                                **summary(overnight[(prev_year, q)])}

    today = dt.date.today().isoformat()
    old = json.loads(OUT.read_text()) if OUT.exists() else {}
    figures = lambda x: {k: v for k, v in x.items() if k not in ("last_checked", "last_updated")}
    changed = figures(old) != data
    data["last_updated"] = today if changed or "last_updated" not in old else old["last_updated"]
    data["last_checked"] = today
    OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    o = latest
    print(f"{q} {year}: {o['available']['total']:,} overnight beds, {o['available']['general_acute']:,} general and acute "
          f"({o['occupancy_pct']['general_acute']}% occupied); {data['day_only']['available']['total']:,} day-only beds")
    print("BEDS", "CHANGED" if changed else "UNCHANGED", "- latest", data["quarter"])


if __name__ == "__main__":
    main()
