#!/usr/bin/env python3
"""
Add Colombian public holidays to a GTFS feed as calendar_dates.txt.

On a holiday ("festivo") Medellín buses run their Sunday/holiday service
(every official ficha has a "DOMINGO Y FESTIVO" or "FESTIVO" column, and
in practice the Sunday values). Holidays come from the `holidays` Python
package (holidays.Colombia), which includes the Ley Emiliani "observado"
Monday moves.

Rule, applied per service in calendar.txt for every holiday between the
earliest start_date and latest end_date:
  - service runs on Sunday but NOT on that weekday  -> added   (exception_type 1)
  - service runs on that weekday but NOT on Sunday  -> removed (exception_type 2)
  - service runs on both (daily services)           -> unchanged
A holiday that falls on a Sunday therefore changes nothing. Existing
calendar_dates.txt rows are kept; generated rows never duplicate them.

Usage:
  python scripts/gtfs_holidays.py gtfs-x.zip [more.zip ...]   # rewrite zip(s) in place
  from gtfs_holidays import add_holiday_calendar_dates        # on a feed directory
"""

import csv
import io
import sys
import zipfile
from datetime import date, datetime
from pathlib import Path

import holidays

DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
FIELDS = ["service_id", "date", "exception_type"]


def _parse(d: str) -> date:
    return datetime.strptime(d, "%Y%m%d").date()


def holiday_rows(calendar_rows, existing_rows=()):
    """Return the calendar_dates rows to add for Colombian holidays."""
    if not calendar_rows:
        return []
    start = min(_parse(r["start_date"]) for r in calendar_rows)
    end = max(_parse(r["end_date"]) for r in calendar_rows)
    co = holidays.Colombia(years=range(start.year, end.year + 1))
    seen = {(r["service_id"], r["date"]) for r in existing_rows}
    out = []
    for day in sorted(co):
        if not (start <= day <= end):
            continue
        dow = DAYS[day.weekday()]
        ds = day.strftime("%Y%m%d")
        for r in calendar_rows:
            if not (_parse(r["start_date"]) <= day <= _parse(r["end_date"])):
                continue
            on_day = str(r[dow]).strip() == "1"
            on_sun = str(r["sunday"]).strip() == "1"
            if on_sun and not on_day:
                etype = 1
            elif on_day and not on_sun:
                etype = 2
            else:
                continue
            if (r["service_id"], ds) in seen:
                continue
            out.append({"service_id": r["service_id"], "date": ds, "exception_type": etype})
    return out


def _read_csv_text(text):
    return list(csv.DictReader(io.StringIO(text)))


def _rows_to_text(rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=FIELDS, lineterminator="\n")
    w.writeheader()
    for r in rows:
        w.writerow({k: r[k] for k in FIELDS})
    return buf.getvalue()


def add_holiday_calendar_dates(feed_dir) -> int:
    """Add holiday rows to calendar_dates.txt in an unzipped feed directory."""
    feed_dir = Path(feed_dir)
    cal = feed_dir / "calendar.txt"
    if not cal.exists():
        return 0
    calendar_rows = _read_csv_text(cal.read_text(encoding="utf-8-sig"))
    cd = feed_dir / "calendar_dates.txt"
    existing = _read_csv_text(cd.read_text(encoding="utf-8-sig")) if cd.exists() else []
    new = holiday_rows(calendar_rows, existing)
    if new or existing:
        cd.write_text(_rows_to_text(existing + new), encoding="utf-8")
    return len(new)


def add_to_zip(zip_path) -> int:
    """Rewrite a GTFS zip in place with holiday calendar_dates.txt rows."""
    zip_path = Path(zip_path)
    with zipfile.ZipFile(zip_path) as zf:
        files = {n: zf.read(n) for n in zf.namelist()}
    if "calendar.txt" not in files:
        return 0
    calendar_rows = _read_csv_text(files["calendar.txt"].decode("utf-8-sig"))
    existing = (_read_csv_text(files["calendar_dates.txt"].decode("utf-8-sig"))
                if "calendar_dates.txt" in files else [])
    new = holiday_rows(calendar_rows, existing)
    if not new:
        return 0
    files["calendar_dates.txt"] = _rows_to_text(existing + new).encode("utf-8")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for name, data in files.items():
            zf.writestr(name, data)
    return len(new)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    for p in sys.argv[1:]:
        if not Path(p).exists():
            print(f"{p}: not found - skipped", file=sys.stderr)
            continue
        n = add_to_zip(p)
        print(f"{p}: {n} holiday calendar_dates row(s) added")
