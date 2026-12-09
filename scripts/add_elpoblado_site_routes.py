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
empresa"). Where an official 2015 ficha matches the route (Res. 2601/2015,
data/elpoblado_2015_fichas.yml), a frequency-based loop trip is added per day
type (05:00-22:00, DÍA interval, services DiaHabil/Sabado/Domingo of the feed);
stop times follow the site's stop order (straight-line hops x 1.3) at 18 km/h.
Other routes are SPATIAL-ONLY: route + stops + shape, no trips. Routes the
ArcGIS feed already has (Laureles codes) are skipped.
Stops at the same position (5 decimals, ~1 m) share one stop_id.

Fare: every added route gets the fare in data/fares/amva_2026.yml
(applied.pobladolaureles_web) as fare_attributes/fare_rules. No AMVA act names
the 130 series, so that fare is an ASSUMPTION (Envigado - Medellín, Acuerdo
Metropolitano 1/2026) and route_desc says so.

Usage: python scripts/add_elpoblado_site_routes.py gtfs-pobladolaureles.zip [raw/elpoblado_routes.json]
The zip is rewritten in place. If the JSON is missing, nothing is changed.
"""

import csv
import io
import json
import math
import re
import sys
import zipfile
from pathlib import Path

import yaml

FICHAS_PATH = Path("data/elpoblado_2015_fichas.yml")
FARES_PATH = Path("data/fares/amva_2026.yml")
SPEED_KMH = 18
DETOUR = 1.3  # road distance / straight line between consecutive stops
SERVICES = [("DiaHabil", 0), ("Sabado", 1), ("Domingo", 2)]


def hms(sec):
    sec = int(round(sec))
    return f"{sec // 3600:02d}:{sec % 3600 // 60:02d}:{sec % 60:02d}"


def dist_m(a, b):
    (lon1, lat1), (lon2, lat2) = a, b
    k = math.cos(math.radians((lat1 + lat2) / 2))
    return math.hypot((lon2 - lon1) * 111320 * k, (lat2 - lat1) * 110540)


def along(stops):
    """Cumulative travel distance per stop, in the site's stop order (which follows
    the route). Straight-line hops x DETOUR, so times always increase; snapping to
    the sparse loop geometry was unreliable where a loop uses a street twice."""
    out, acc = [0.0], 0.0
    for a, b in zip(stops, stops[1:]):
        acc += max(dist_m((float(a["lon"]), float(a["lat"])), (float(b["lon"]), float(b["lat"]))) * DETOUR, 30)
        out.append(acc)
    return out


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
    fichas = {}
    if FICHAS_PATH.exists():
        for fcode, f in (yaml.safe_load(FICHAS_PATH.read_text(encoding="utf-8"))["fichas"] or {}).items():
            if f.get("site"):
                fichas[f["site"]] = dict(f, code=fcode)
    t_fields, trips = files.get("trips.txt", (["route_id", "service_id", "trip_id", "shape_id"], []))
    st_fields, stop_times = files.get("stop_times.txt", (["trip_id", "stop_id", "stop_sequence", "arrival_time", "departure_time"], []))
    fq_fields, freqs = files.get("frequencies.txt", (["trip_id", "start_time", "end_time", "headway_secs"], []))
    fare = None
    if FARES_PATH.exists():
        fare = (yaml.safe_load(FARES_PATH.read_text(encoding="utf-8")).get("applied") or {}).get("pobladolaureles_web")
    fare_note = ""
    if fare:
        fare_note = (f" Tarifa ASUMIDA: {fare['price']:,} {fare['currency']}".replace(",", ".") +
                     " (Acuerdo Metropolitano 1/2026, relación Envigado - Medellín, bus); ningún acto del AMVA "
                     "encontrado nombra la serie 130.")
    fa_fields, fare_attrs = files.get("fare_attributes.txt", (["fare_id", "price", "currency_type", "payment_method",
                                                                 "transfers", "agency_id"], []))
    fr_fields, fare_rules = files.get("fare_rules.txt", (["fare_id", "route_id"], []))
    if fare and not any(a["fare_id"] == fare["fare_id"] for a in fare_attrs):
        fare_attrs.append({"fare_id": fare["fare_id"], "price": f"{fare['price']:.2f}",
                           "currency_type": fare["currency"], "payment_method": "0", "transfers": "0",
                           "agency_id": agency_id})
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
        f = fichas.get(code)
        if f:
            desc = ((r["description"].strip() + ". ") if r.get("description") else "") + (
                f"Recorrido y paraderos del sitio web del operador (autopobla.com.co); la ruta no está en las capas "
                f"ArcGIS de Medellín. Frecuencia: Res. 2601/2015 (Gaceta 4344), ficha técnica {f['code']} {f['name']} "
                f"({str(f['km']).replace('.', ',')} km): 05:00-22:00, intervalo de despacho DÍA {f['interval'][0]}/"
                f"{f['interval'][1]}/{f['interval'][2]} min (L-V/sábado/domingo-festivo); punta (HMD) no modelada. "
                f"Ficha de 2015; reestructurada por la Res. 220/2017 y hoy de competencia del Área Metropolitana: "
                f"vigencia actual no confirmada." + (" PROVISIONAL: código igual, nombre y longitud distintos." if f["match"] == "provisional" else ""))
        desc += fare_note
        if fare:
            fare_rules.append({"fare_id": fare["fare_id"], "route_id": route_id})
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
        route_stop_ids = []
        for s in r.get("stops") or []:
            pos = (round(float(s["lat"]), 5), round(float(s["lon"]), 5))
            if pos in stop_by_pos:
                route_stop_ids.append(stop_by_pos[pos])
                continue
            sid = f"{agency_id}_web_{code}_{len(stop_by_pos) + 1}"
            stop_by_pos[pos] = sid
            srow = {k: "" for k in s_fields}
            srow.update({"stop_id": sid, "stop_name": (s.get("name") or sid).strip(),
                         "stop_lat": f"{float(s['lat']):.6f}", "stop_lon": f"{float(s['lon']):.6f}"})
            stops.append(srow)
            route_stop_ids.append(sid)
            n_new += 1
        n_trips = 0
        if f and geom and len(route_stop_ids) >= 2:
            dists = along(r["stops"])
            secs = [d / (SPEED_KMH / 3.6) for d in dists]
            for service_id, k in SERVICES:
                trip_id = f"{route_id}_{service_id}"
                trips.append({"route_id": route_id, "service_id": service_id, "trip_id": trip_id,
                              "shape_id": f"{route_id}_shape"})
                prev = -1
                for seq, (sid, sec) in enumerate(zip(route_stop_ids, secs)):
                    sec = max(sec, prev + 1)  # strictly increasing
                    prev = sec
                    stop_times.append({"trip_id": trip_id, "stop_id": sid, "stop_sequence": str(seq),
                                       "arrival_time": hms(sec), "departure_time": hms(sec)})
                freqs.append({"trip_id": trip_id, "start_time": "05:00:00", "end_time": "22:00:00",
                              "headway_secs": str(int(f["interval"][k]) * 60)})
                n_trips += 1
        added.append((code, len(r.get("stops") or []), n_new, len(geom), f["code"] + " " + f["match"] if f else "-", n_trips))

    files["routes.txt"] = (r_fields, routes)
    files["stops.txt"] = (s_fields, stops)
    if shapes:
        files["shapes.txt"] = (sh_fields, shapes)
    files["trips.txt"] = (t_fields, trips)
    files["stop_times.txt"] = (st_fields, stop_times)
    files["frequencies.txt"] = (fq_fields, freqs)
    if fare:
        files["fare_attributes.txt"] = (fa_fields, fare_attrs)
        files["fare_rules.txt"] = (fr_fields, fare_rules)

    tmp = zpath.with_suffix(".tmp.zip")
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zf:
        for name, (fields, rows) in files.items():
            buf = io.StringIO()
            w = csv.DictWriter(buf, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
            zf.writestr(name, buf.getvalue())
    tmp.replace(zpath)
    print(f"Added {len(added)} El Poblado site route(s) to {zpath} "
          f"({sum(1 for a in added if a[5])} with 2015-ficha trips"
          f"{'; fare ' + fare['fare_id'] if fare else ''}); "
          f"skipped ArcGIS codes: {', '.join(skipped) or '-'}")
    for code, n_stops, n_new, n_pts, ficha, n_trips in added:
        print(f"  {code}: {n_stops} stops ({n_new} new positions), {n_pts} shape points; ficha {ficha}; {n_trips} trip(s)")


if __name__ == "__main__":
    main()
