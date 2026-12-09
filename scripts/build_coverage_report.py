#!/usr/bin/env python3
"""
Write data/coverage/route_coverage.csv: one row per ArcGIS route (252 in
raw/medellin_raw/vc_transporte_rutas.json) with the feed it is in, whether it
has trips, the kind of schedule source and the match confidence.

Run after building the feeds (it reads gtfs-<operator>.zip files that exist in
the working directory for the older builders; mapping YAMLs for the rest).

    python scripts/build_coverage_report.py

source_kind values
  official_2025_2026      municipal act of 2025/2026 (ASTREA / Gaceta)
  official_2015           Gaceta Oficial 4325/4326/4327/4348 fichas (2015)
  official_2015_hours_assumed   2015 ficha interval, service hours assumed (6C)
  official_counts_derived official daily counts, interval derived (span / count)
  operator_or_public      operator website / schedule photo / PDF / municipal press release
  assumed                 frequency assumed on the project owner's request
  spatial_only            in a feed with stops + shapes, no trips
  not_built               no feed contains this route
"""

import csv
import io
import json
import re
import zipfile
from collections import defaultdict
from pathlib import Path

import yaml

RUTAS = Path("raw/medellin_raw/vc_transporte_rutas.json")
OUT = Path("data/coverage/route_coverage.csv")

# Older builders: operator-level source kind for routes that have trips.
OLD_FEEDS = {
    "taxmaya": ("Tax Maya", "official_2015", "data/taxmaya_route_mapping.yml"),
    "transacoop": ("Transacoop", "operator_or_public", "data/transacoop_route_mapping.yml"),
    "trsc": ("Rápido San Cristóbal", "operator_or_public", None),
    "cootransmallat": ("Cootransmallat", "official_2015", "data/cootransmallat_route_mapping.yml"),
}
TRSC_CFG = {r["id_ruta"]: r for r in
            yaml.safe_load(Path("data/trsc_route_mapping.yml").read_text(encoding="utf-8"))["routes"]}
TAXMAYA_PHOTO = {"90288", "90289"}           # 2026 schedule-board photos
TRANSACOOP_ASSUMED = {"90264"}                # Directa 8, hourly on request

# Coonatra cannot be rebuilt here (needs raw/ scrape files); status from docs/coonatra.md.
COONATRA = {
    "90007": ("operator_or_public", "confirmed", "Calasanz PDF departures + KML stops"),
    "90008": ("operator_or_public", "confirmed", "Calasanz PDF departures + KML stops"),
    "90363": ("operator_or_public", "probable", "Calasanz PDF departures"),
    "90324": ("operator_or_public", "probable", "Calasanz PDF departures"),
    "90361": ("operator_or_public", "provisional", "Calasanz PDF + Gaceta 311-ii (weak match)"),
    "90322": ("official_2015", "confirmed", "Gaceta 4325 243-i"),
    "90323": ("official_2015", "provisional", "Gaceta 4325 243-iD (length gap)"),
}

KIND_ORDER = ["official_2025_2026", "official_2015", "official_2015_hours_assumed",
              "official_counts_derived", "operator_or_public", "assumed",
              "spatial_only", "eliminated", "not_built"]


def classify_generic(r):
    desc = r.get("route_desc", "")
    ref = f"{r.get('source_ref', '')} {r.get('source_url', '')} {desc}"
    if "ASUMIDO" in desc:
        return "official_2015_hours_assumed"
    if "DERIVADO" in desc:
        return "official_counts_derived"
    if re.search(r"(Res\. |r_smmed_|R_SMMED_)20(25|26)|Res\. 2025|Res\. 2026|20(25|26)50\d{6}", ref):
        return "official_2025_2026"
    if "Gaceta" in ref or "Res. 1047" in ref:
        return "official_2015"
    return "operator_or_public"


def zip_route_trips(path):
    with zipfile.ZipFile(path) as zf:
        trips = list(csv.DictReader(io.StringIO(zf.read("trips.txt").decode("utf-8-sig"))))
        routes = list(csv.DictReader(io.StringIO(zf.read("routes.txt").decode("utf-8-sig"))))
    with_trips = defaultdict(int)
    for t in trips:
        for m in re.findall(r"\d{5}", t["trip_id"] + " " + t["route_id"]):
            with_trips[m] += 1
    ids = set()
    for r in routes:
        ids.update(re.findall(r"\d{5}", r["route_id"]))
    ids.update(with_trips)
    return ids, with_trips


def main():
    routes = {}
    for x in json.loads(RUTAS.read_text()):
        a = x["attributes"]
        routes.setdefault(str(a["id_ruta"]), {
            "id_ruta": str(a["id_ruta"]), "codigo": a["codigo"], "nombre": a["nombre"],
            "operator": (a.get("empresa") or "").strip() or "(sin empresa)",
            "sistema": a.get("sistema") or ""})
    status = {}

    # generic ArcGIS builder feeds
    for f in sorted(Path("data").glob("*_route_mapping.yml")):
        d = yaml.safe_load(f.read_text())
        if not isinstance(d, dict) or "operator" not in d:
            continue
        key = d["operator"]["output"].removeprefix("gtfs-")
        emp = d["operator"]["empresa"]
        sched = {str(r["id_ruta"]): r for r in d.get("routes") or [] if r.get("schedule")}
        listed = {str(r["id_ruta"]) for r in d.get("routes") or []}
        for rid, r in routes.items():
            if r["operator"] != emp:
                continue
            if d["operator"].get("only_listed_routes") and rid not in listed:
                continue
            elim = {str(r["id_ruta"]): r for r in d.get("routes") or [] if r.get("status") == "eliminated"}
            if rid in elim:
                status[rid] = (key, "no", "eliminated", "", elim[rid].get("source_ref", ""))
            elif rid in sched:
                s = sched[rid]
                status[rid] = (key, "yes", classify_generic(s), s.get("match_confidence", ""),
                               s.get("source_ref") or s.get("legal_route_code") or "")
            else:
                status[rid] = (key, "no", "spatial_only", "", "")

    # older builders (read built zips)
    for key, (emp, kind, _yml) in OLD_FEEDS.items():
        z = Path(f"gtfs-{key}.zip")
        if not z.exists():
            print(f"  note: {z} not found - {emp} rows left as not_built")
            continue
        ids, with_trips = zip_route_trips(z)
        if key == "cootransmallat":   # 2 routes of trip patterns; unscheduled patterns are spatial-only
            cfg = yaml.safe_load(Path(_yml).read_text(encoding="utf-8"))
            ids.update(str(tp["id_ruta"]) for r in cfg["routes"] for tp in r["trip_patterns"])
        for rid, r in routes.items():
            if r["operator"] != emp:
                continue
            if rid in with_trips:
                k, note = kind, ""
                if key == "taxmaya" and rid in TAXMAYA_PHOTO:
                    k, note = "operator_or_public", "2026 schedule-board photo"
                if key == "transacoop" and rid in TRANSACOOP_ASSUMED:
                    k, note = "assumed", "hourly on request"
                if key == "trsc" and rid in TRSC_CFG:
                    c = TRSC_CFG[rid]
                    if c.get("legal_2025_schedule"):
                        k, note = "official_2025_2026", f"Res 202550079865 {c['legal_2025_code']} (max intervals)"
                    else:
                        note = f"schedule photo {c.get('schedule_photo')}"
                conf = "provisional" if key == "transacoop" else ""
                if key == "cootransmallat":
                    conf, note = "confirmed", "Gaceta 4323 Res 896/2015 ficha"
                if key == "trsc" and rid in TRSC_CFG:
                    conf = TRSC_CFG[rid].get("legal_2025_match", "") if k == "official_2025_2026" \
                        else TRSC_CFG[rid].get("schedule_confidence", "")
                status[rid] = (key, "yes", k, conf, note)
            elif rid in ids:
                status[rid] = (key, "no", "spatial_only", "", "")
            elif key == "trsc" and TRSC_CFG.get(rid, {}).get("status") == "eliminated":
                status[rid] = (key, "no", "eliminated", "", "eliminated by Res 202550079865/2025")

    for rid, (kind, conf, note) in COONATRA.items():
        status[rid] = ("coonatra", "yes", kind, conf, note)
    for rid, r in routes.items():
        if r["operator"] == "Coonatra" and rid not in status:
            status[rid] = ("coonatra", "no", "spatial_only", "", "")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for rid, r in sorted(routes.items(), key=lambda kv: (kv[1]["operator"], kv[1]["codigo"], kv[0])):
        feed, trips, kind, conf, note = status.get(rid, ("", "no", "not_built", "", ""))
        rows.append(dict(r, feed=feed, has_trips=trips, source_kind=kind,
                         match_confidence=conf, source_note=note))
    with OUT.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)

    tally = defaultdict(int)
    for r in rows:
        tally[r["source_kind"]] += 1
    print(f"{OUT}: {len(rows)} routes")
    for k in KIND_ORDER:
        print(f"  {k:28} {tally.get(k, 0)}")


if __name__ == "__main__":
    main()
