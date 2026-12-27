#!/usr/bin/env python3
"""
Merge the per-operator GTFS feeds into one Medellín colectivos feed.

    python scripts/merge_gtfs.py gtfs-medellin-merged.zip gtfs-*.zip

What it does
- Stops: every stop is mapped to the physical ArcGIS stop when possible, so a
  stop served by several routes or operators appears ONCE. A stop whose
  stop_id is already `par_<id_paradero>` (build_gtfs_arcgis.py) is kept; a stop
  from an older builder whose coordinates equal an ArcGIS paradero
  (raw/medellin_raw/vc_transporte_parada.json, 6 decimals) is renamed to that
  `par_<id_paradero>`. Other stops keep their id (prefixed only on collision).
- IDs are ASCII-folded (accents removed). service_id is always prefixed with the feed key ("castilla:DiaHabil"),
  because every feed uses DiaHabil/Sabado/Domingo with its own calendar.
  agency_id, route_id, trip_id and shape_id are prefixed only if they collide
  with an id already taken by another feed.
- Files merged: agency, routes, stops, trips, stop_times, shapes, frequencies,
  calendar, calendar_dates, fare_attributes, fare_rules (fare_id prefixed on
  collision, route and agency ids remapped). feed_info is replaced by one row for the merged
  feed. Any other file is reported and skipped.
- Holidays are (re)applied with gtfs_holidays, so feeds built without
  calendar_dates still get them; existing rows are never duplicated.
"""

import csv
import io
import json
import sys
import unicodedata
import zipfile
from datetime import date
from pathlib import Path

from gtfs_holidays import holiday_rows

PARADA_PATH = Path("raw/medellin_raw/vc_transporte_parada.json")
MERGED_FILES = ["agency", "routes", "stops", "trips", "stop_times", "shapes",
                "frequencies", "calendar", "calendar_dates", "fare_attributes", "fare_rules"]
FEED_CONTACT_URL = "https://github.com/ColombiaTransit/gtfs-medellin-colectivos/issues"


def ascii_id(v):
    """IDs without accents (validator: non_ascii_or_non_printable_char)."""
    return unicodedata.normalize("NFKD", v).encode("ascii", "ignore").decode()


def read_zip(path):
    out = {}
    with zipfile.ZipFile(path) as zf:
        for name in zf.namelist():
            if name.endswith(".txt"):
                text = zf.read(name).decode("utf-8-sig")
                out[name[:-4]] = list(csv.DictReader(io.StringIO(text)))
    return out


def paradero_index():
    if not PARADA_PATH.exists():
        print(f"  note: {PARADA_PATH} not found - no coordinate stop matching", file=sys.stderr)
        return {}
    idx = {}
    for p in json.loads(PARADA_PATH.read_text()):
        a = p["attributes"]
        if a.get("id_paradero") and a.get("latitud") is not None:
            idx[(round(float(a["latitud"]), 6), round(float(a["longitud"]), 6))] = f"par_{a['id_paradero']}"
    return idx


def main():
    if len(sys.argv) < 3:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    out_zip = Path(sys.argv[1])
    inputs = [Path(p) for p in sys.argv[2:] if Path(p).resolve() != out_zip.resolve()]
    pidx = paradero_index()

    merged = {f: [] for f in MERGED_FILES}
    cols = {f: [] for f in MERGED_FILES}
    taken = {k: set() for k in ("agency", "route", "trip", "shape", "stop", "fare")}
    stop_seen = set()
    report = []

    def add_cols(f, row):
        for c in row:
            if c not in cols[f]:
                cols[f].append(c)

    for path in inputs:
        key = path.stem.removeprefix("gtfs-")
        feed = read_zip(path)
        skipped = [f for f in feed if f not in MERGED_FILES and f != "feed_info"]
        maps = {k: {} for k in ("agency", "route", "trip", "shape", "stop", "service", "fare")}

        def remap(kind, old):
            if old in (None, ""):
                return old
            if old in maps[kind]:
                return maps[kind][old]
            base = ascii_id(old)
            new = base if base not in taken[kind] else f"{key}:{base}"
            maps[kind][old] = new
            return new

        # stops first (dedupe by physical stop)
        n_par = n_pre = 0
        for r in feed.get("stops", []):
            sid = r["stop_id"]
            if sid.startswith("par_"):
                new = sid
                n_pre += 1
            else:
                try:
                    k = (round(float(r["stop_lat"]), 6), round(float(r["stop_lon"]), 6))
                except (ValueError, KeyError):
                    k = None
                new = pidx.get(k) if k else None
                if new:
                    n_par += 1
                else:
                    new = ascii_id(sid) if ascii_id(sid) not in taken["stop"] else f"{key}:{ascii_id(sid)}"
            maps["stop"][sid] = new
            if new in stop_seen:
                continue
            stop_seen.add(new)
            taken["stop"].add(new)
            row = dict(r, stop_id=new)
            if row.get("parent_station"):
                row["parent_station"] = maps["stop"].get(row["parent_station"], row["parent_station"])
            add_cols("stops", row)
            merged["stops"].append(row)

        for r in feed.get("agency", []):
            new = remap("agency", r.get("agency_id") or key)
            taken["agency"].add(new)
            row = dict(r, agency_id=new); add_cols("agency", row); merged["agency"].append(row)
        default_agency = next(iter(maps["agency"].values()), key)

        for r in feed.get("routes", []):
            new = remap("route", r["route_id"]); taken["route"].add(new)
            row = dict(r, route_id=new,
                       agency_id=maps["agency"].get(r.get("agency_id"), default_agency))
            add_cols("routes", row); merged["routes"].append(row)

        for f in ("calendar", "calendar_dates"):
            for r in feed.get(f, []):
                sid = maps["service"].setdefault(r["service_id"], f"{key}:{ascii_id(r['service_id'])}")
                row = dict(r, service_id=sid); add_cols(f, row); merged[f].append(row)

        for r in feed.get("shapes", []):
            new = remap("shape", r["shape_id"])
            row = dict(r, shape_id=new); add_cols("shapes", row); merged["shapes"].append(row)
        taken["shape"].update(maps["shape"].values())

        for r in feed.get("trips", []):
            new = remap("trip", r["trip_id"]); taken["trip"].add(new)
            row = dict(r, trip_id=new, route_id=maps["route"][r["route_id"]],
                       service_id=maps["service"].setdefault(r["service_id"], f"{key}:{ascii_id(r['service_id'])}"))
            if row.get("shape_id"):
                row["shape_id"] = maps["shape"].get(r["shape_id"], r["shape_id"])
            add_cols("trips", row); merged["trips"].append(row)

        # Two records of one ArcGIS paradero in a direction become the same stop
        # here; a trip then calls at it twice in a row (a zero-distance hop in
        # OTP). The repeated call is dropped; stop_sequence may keep a gap.
        last_stop, repeated = {}, 0
        for r in sorted(feed.get("stop_times", []), key=lambda r: (r["trip_id"], int(r["stop_sequence"]))):
            row = dict(r, trip_id=maps["trip"][r["trip_id"]], stop_id=maps["stop"][r["stop_id"]])
            if last_stop.get(row["trip_id"]) == row["stop_id"]:
                repeated += 1
                continue
            last_stop[row["trip_id"]] = row["stop_id"]
            add_cols("stop_times", row); merged["stop_times"].append(row)
        if repeated:
            print(f"  {key}: {repeated} repeated call(s) at the same stop dropped")
        for r in feed.get("frequencies", []):
            row = dict(r, trip_id=maps["trip"][r["trip_id"]])
            add_cols("frequencies", row); merged["frequencies"].append(row)

        for r in feed.get("fare_attributes", []):
            new = remap("fare", r["fare_id"]); taken["fare"].add(new)
            row = dict(r, fare_id=new)
            if row.get("agency_id"):
                row["agency_id"] = maps["agency"].get(r["agency_id"], default_agency)
            add_cols("fare_attributes", row); merged["fare_attributes"].append(row)
        for r in feed.get("fare_rules", []):
            row = dict(r, fare_id=maps["fare"].get(r["fare_id"], r["fare_id"]))
            if row.get("route_id"):
                row["route_id"] = maps["route"][r["route_id"]]
            add_cols("fare_rules", row); merged["fare_rules"].append(row)

        report.append(f"  {key}: {len(feed.get('routes', []))} routes, {len(feed.get('trips', []))} trips, "
                      f"{len(feed.get('stops', []))} stops ({n_pre} already ArcGIS paradero ids, "
                      f"{n_par} matched by coordinates, "
                      f"{len(feed.get('stops', [])) - n_pre - n_par} not linked)"
                      + (f"; skipped files: {', '.join(skipped)}" if skipped else ""))

    # holidays for any feed that had none
    existing = merged["calendar_dates"]
    new_cd = holiday_rows(merged["calendar"], existing)
    for r in new_cd:
        add_cols("calendar_dates", r)
    merged["calendar_dates"] = existing + new_cd

    starts = [r["start_date"] for r in merged["calendar"]] or ["20260101"]
    ends = [r["end_date"] for r in merged["calendar"]] or ["20271231"]
    feed_info = [{"feed_publisher_name": "ColombiaTransit",
                  "feed_publisher_url": "https://github.com/ColombiaTransit",
                  "feed_lang": "es", "feed_start_date": min(starts), "feed_end_date": max(ends),
                  "feed_version": date.today().isoformat(), "feed_contact_url": FEED_CONTACT_URL}]

    with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in MERGED_FILES:
            if not cols[f] and not merged[f]:
                continue
            buf = io.StringIO()
            w = csv.DictWriter(buf, fieldnames=cols[f], extrasaction="ignore", lineterminator="\n")
            w.writeheader(); w.writerows(merged[f])
            zf.writestr(f"{f}.txt", buf.getvalue())
        buf = io.StringIO()
        w = csv.DictWriter(buf, fieldnames=list(feed_info[0]), lineterminator="\n")
        w.writeheader(); w.writerows(feed_info)
        zf.writestr("feed_info.txt", buf.getvalue())

    print(f"Merged {len(inputs)} feed(s) -> {out_zip}")
    print("\n".join(report))
    print(f"Total: {len(merged['agency'])} agencies, {len(merged['routes'])} routes, "
          f"{len(merged['stops'])} stops, {len(merged['trips'])} trips, "
          f"{len(new_cd)} holiday rows added at merge")


if __name__ == "__main__":
    main()
