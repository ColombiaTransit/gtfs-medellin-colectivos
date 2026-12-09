#!/usr/bin/env python3
"""
Add the El Poblado routes (130 series) of Autobuses El Poblado Laureles S.A.
to its GTFS feed, from the operator's own website.

Autobuses El Poblado Laureles (autopobla.com.co, NIT 890927437-3) runs two
route families: Laureles (190-193ii, 287, 302), which Medellín's ArcGIS layers
contain and build_gtfs_arcgis.py builds, and El Poblado (130-136 and their
integrated "i" variants), which are in NO ArcGIS layer of the city (checked
live on 2026-12-09: VC_Transporte/6, VM_Movilidad/1). For those, the operator
site is the only source: a route line and a named stop list per route,
scraped by scripts/scrape_elpoblado.py into raw/elpoblado_routes.json.

The site gives no frequencies (24 of 27 routes say "Consulta horarios con la
empresa"), so these routes are added SPATIAL-ONLY: route + stops + shape, no
trips. Routes the ArcGIS feed already has (Laureles codes) are skipped.
Stops at the same position (5 decimals, ~1 m) share one stop_id.

Usage: python scripts/add_elpoblado_site_routes.py gtfs-pobladolaureles.zip [raw/elpoblado_routes.json]
The zip is rewritten in place. If the JSON is missing, nothing is changed.
"""

import csv
import io
import json
import re
import sys
import zipfile
from pathlib import Path

# codes built from ArcGIS (data/pobladolaureles_route_mapping.yml)
ARCGIS_CODES = {"190", "191", "192", "193", "193i", "193ii", "287", "302"}
SUFFIX_WORDS = {"poblado", "laureles", "ruta", "tesoro", "la"}


def norm_code(code):
    """'Ruta 135' -> 135, '136 A ruta' -> 136A, '134-C' -> 134C, '134i tesoro' -> 134i."""
    s = re.sub(r"^\s*ruta\s*", "", code or "", flags=re.I).strip()
    m = re.match(r"^(\d+)\s*(?:-\s*)?([A-Za-z]*)\b\s*([A-Za-z])?(?:\s|$)", s)
    if not m:
        return s
    suf = m.group(2) or ""
    if suf.lower() in SUFFIX_WORDS:
        suf = ""
    if not suf and m.group(3) and len(m.group(3)) == 1:
        suf = m.group(3)
    # integrated variants stay lowercase (130i, 133iia); letter variants upper (136A, 133D, 134C)
    suf = suf.lower() if suf.lower().startswith("i") else suf.upper()
    return m.group(1) + suf


def read(zf, name):
    if name not in zf.namelist():
        return [], []
    text = zf.read(name).decode("utf-8-sig")
    r = csv.DictReader(io.StringIO(text))
    return list(r.fieldnames or []), list(r)


def main():
    if len(sys.argv) < 2:
        print(__doc__, file=sys.stderr)
        sys.exit(2)
    zpath = Path(sys.argv[1])
    jpath = Path(sys.argv[2] if len(sys.argv) > 2 else "raw/elpoblado_routes.json")
    if not jpath.exists():
        print(f"{jpath} not found - El Poblado site routes not added", file=sys.stderr)
        return
    site = json.loads(jpath.read_text(encoding="utf-8"))

    with zipfile.ZipFile(zpath) as zf:
        files = {n: read(zf, n) for n in zf.namelist() if n.endswith(".txt")}
    agency_id = files["agency.txt"][1][0]["agency_id"]

    r_fields, routes = files["routes.txt"]
    s_fields, stops = files["stops.txt"]
    sh_fields, shapes = files.get("shapes.txt", (["shape_id", "shape_pt_lat", "shape_pt_lon", "shape_pt_sequence"], []))
    if not sh_fields:
        sh_fields = ["shape_id", "shape_pt_lat", "shape_pt_lon", "shape_pt_sequence"]
    stop_by_pos, added, skipped = {}, [], []
    seen_codes = set()
    for r in site:
        code = norm_code(r.get("code"))
        if code in ARCGIS_CODES:
            skipped.append(code)
            continue
        if code in seen_codes:
            print(f"  WARNING: duplicate site code {code!r} ({r.get('code')!r}) - skipped", file=sys.stderr)
            continue
        seen_codes.add(code)
        route_id = f"{agency_id}_web_{code}"
        desc = ("Recorrido y paraderos del sitio web del operador (autopobla.com.co); esta ruta no está en las "
                "capas ArcGIS de Medellín. Sin frecuencias publicadas (\"Consulta horarios con la empresa\"): "
                "solo geometría, sin viajes.")
        if r.get("description"):
            desc = r["description"].strip() + ". " + desc
        if r.get("schedule"):
            desc += f" Horario publicado: {r['schedule'].strip()}."
        row = {k: "" for k in r_fields}
        for k in ("route_color", "route_text_color"):
            if k in row and routes:
                row[k] = routes[0].get(k, "")
        row.update({"route_id": route_id, "agency_id": agency_id, "route_short_name": code,
                    "route_long_name": (r.get("name") or "").strip(), "route_desc": desc, "route_type": "3"})
        routes.append(row)
        geom = r.get("geometry") or []
        for seq, (lon, lat) in enumerate(geom):
            shapes.append({"shape_id": f"{route_id}_shape", "shape_pt_lat": f"{lat:.6f}",
                           "shape_pt_lon": f"{lon:.6f}", "shape_pt_sequence": str(seq)})
        n_new = 0
        for s in r.get("stops") or []:
            pos = (round(float(s["lat"]), 5), round(float(s["lon"]), 5))
            if pos in stop_by_pos:
                continue
            sid = f"{agency_id}_web_{code}_{len(stop_by_pos) + 1}"
            stop_by_pos[pos] = sid
            srow = {k: "" for k in s_fields}
            srow.update({"stop_id": sid, "stop_name": (s.get("name") or sid).strip(),
                         "stop_lat": f"{float(s['lat']):.6f}", "stop_lon": f"{float(s['lon']):.6f}"})
            stops.append(srow)
            n_new += 1
        added.append((code, len(r.get("stops") or []), n_new, len(geom)))

    files["routes.txt"] = (r_fields, routes)
    files["stops.txt"] = (s_fields, stops)
    if shapes:
        files["shapes.txt"] = (sh_fields, shapes)

    tmp = zpath.with_suffix(".tmp.zip")
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zf:
        for name, (fields, rows) in files.items():
            buf = io.StringIO()
            w = csv.DictWriter(buf, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
            zf.writestr(name, buf.getvalue())
    tmp.replace(zpath)
    print(f"Added {len(added)} El Poblado site route(s) to {zpath} (spatial-only); "
          f"skipped ArcGIS codes: {', '.join(skipped) or '-'}")
    for code, n_stops, n_new, n_pts in added:
        print(f"  {code}: {n_stops} stops ({n_new} new positions), {n_pts} shape points")


if __name__ == "__main__":
    main()
