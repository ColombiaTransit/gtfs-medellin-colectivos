#!/usr/bin/env python3
"""
Add TRSC legal routes that have no ArcGIS record to gtfs-trsc.zip, using the
operator's Google My Maps lines (data/trsc_kml/) and the legal 2025 intervals
in data/trsc_kml_routes.yml.

- Shape: the KML line (one direction; the maps draw each itinerary as one line).
- Stops: unique ArcGIS paraderos (raw/medellin_raw/vc_transporte_parada.json,
  any operator) within MAX_STOP_DIST_M of the line, ordered along it; of two
  candidates closer than MIN_STOP_GAP_M along the line only the nearer one is
  kept (avoids taking both sides of a street). Stop ids are par_<id_paradero>,
  so merge_gtfs.py links them to the other feeds.
- Times: distance along the line at SPEED_KMH; frequencies from the YAML.

Usage: python scripts/add_trsc_kml_routes.py gtfs-trsc.zip
"""
import csv
import io
import json
import math
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

import yaml

CFG = Path("data/trsc_kml_routes.yml")
MIDS = Path("data/trsc_kml_mids.yml")
KML_DIR = Path("data/trsc_kml")
PARADA = Path("raw/medellin_raw/vc_transporte_parada.json")
K = "{http://www.opengis.net/kml/2.2}"
MAX_STOP_DIST_M = 15
MIN_STOP_GAP_M = 60
SPEED_KMH = 18
SERVICES = {"dia_normal": "DiaHabil", "sabado": "Sabado", "domingo": "Domingo"}
CAL = {"DiaHabil": "1111100", "Sabado": "0000010", "Domingo": "0000001"}


def xy(lon, lat, lat0):
    return lon * 111320 * math.cos(math.radians(lat0)), lat * 110540


def project(p, line):
    """distance along line and distance to line of point p (planar metres)"""
    best, acc = (None, float("inf")), 0.0
    for (ax, ay), (bx, by) in zip(line, line[1:]):
        dx, dy = bx - ax, by - ay
        seg = math.hypot(dx, dy)
        t = 0 if seg == 0 else max(0, min(1, ((p[0] - ax) * dx + (p[1] - ay) * dy) / seg ** 2))
        d = math.hypot(p[0] - ax - t * dx, p[1] - ay - t * dy)
        if d < best[1]:
            best = (acc + t * seg, d)
        acc += seg
    return best


def hms(s):
    s = int(round(s))
    return f"{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}"


def read(zf, name):
    if name not in zf.namelist():
        return None, []
    r = csv.DictReader(io.StringIO(zf.read(name).decode("utf-8-sig")))
    return list(r.fieldnames), list(r)


def main():
    zpath = Path(sys.argv[1] if len(sys.argv) > 1 else "gtfs-trsc.zip")
    cfg = yaml.safe_load(CFG.read_text(encoding="utf-8"))["routes"]
    mids = yaml.safe_load(MIDS.read_text(encoding="utf-8"))["maps"]
    paraderos = {}
    for p in json.loads(PARADA.read_text()):
        a = p["attributes"]
        if a.get("id_paradero") and a.get("latitud") is not None:
            paraderos.setdefault(a["id_paradero"], (float(a["longitud"]), float(a["latitud"]), a.get("direccion") or ""))

    with zipfile.ZipFile(zpath) as zf:
        files = {n[:-4]: read(zf, n) for n in zf.namelist() if n.endswith(".txt")}
    for name, cols in {"routes": ["route_id", "agency_id", "route_short_name", "route_long_name", "route_desc", "route_type"],
                       "stops": ["stop_id", "stop_name", "stop_lat", "stop_lon"],
                       "trips": ["route_id", "service_id", "trip_id", "shape_id"],
                       "stop_times": ["trip_id", "stop_id", "stop_sequence", "arrival_time", "departure_time"],
                       "shapes": ["shape_id", "shape_pt_lat", "shape_pt_lon", "shape_pt_sequence"],
                       "frequencies": ["trip_id", "start_time", "end_time", "headway_secs"],
                       "calendar": ["service_id", "monday", "tuesday", "wednesday", "thursday", "friday",
                                    "saturday", "sunday", "start_date", "end_date"]}.items():
        if files.get(name, (None, None))[0] is None:
            files[name] = (cols, [])
    agency_id = files["agency"][1][0]["agency_id"]
    have_stops = {s["stop_id"] for s in files["stops"][1]}
    have_services = {c["service_id"] for c in files["calendar"][1]}

    for r in cfg:
        root = ET.parse(KML_DIR / f"{mids[r['kml_title']]}.kml").getroot()
        lines = [ls.find(K + "coordinates").text for ls in root.iter(K + "LineString")]
        coords = [tuple(map(float, c.split(",")[:2])) for c in lines[r["line_index"]].split()]
        lat0 = sum(c[1] for c in coords) / len(coords)
        line = [xy(lon, lat, lat0) for lon, lat in coords]
        length = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(line, line[1:]))
        cands = []
        for pid, (lon, lat, addr) in paraderos.items():
            if abs(lat - lat0) > 0.2:
                continue
            along, dist = project(xy(lon, lat, lat0), line)
            if dist <= MAX_STOP_DIST_M:
                cands.append((along, dist, pid, lon, lat, addr))
        cands.sort()
        stops = []
        for c in cands:
            if stops and c[0] - stops[-1][0] < MIN_STOP_GAP_M:
                if c[1] < stops[-1][1]:
                    stops[-1] = c
                continue
            stops.append(c)
        code = r["legal_code"]
        route_id = f"{agency_id}_kml_{code}"
        shape_id = f"{route_id}_shape"
        desc = (f"Res 202550079865/2025 ruta {code} {r['name']} ({str(r['legal_km']).replace('.', ',')} km); sin registro en "
                f"ArcGIS. Trazado: mapa del operador (Google My Maps en trscsas.com/rutas, '{r['kml_title']}', "
                f"{length / 1000:.1f} km). Paraderos: paraderos ArcGIS a menos de {MAX_STOP_DIST_M} m del trazado. "
                f"Frecuencias = intervalos máximos legales, no observados; punta no modelada. {r.get('note', '')}").strip()
        files["routes"][1].append({"route_id": route_id, "agency_id": agency_id, "route_short_name": code,
                                   "route_long_name": r["name"], "route_desc": desc, "route_type": "3"})
        for i, (lon, lat) in enumerate(coords):
            files["shapes"][1].append({"shape_id": shape_id, "shape_pt_lat": f"{lat:.6f}",
                                       "shape_pt_lon": f"{lon:.6f}", "shape_pt_sequence": str(i)})
        for _, _, pid, lon, lat, addr in stops:
            sid = f"par_{pid}"
            if sid not in have_stops:
                have_stops.add(sid)
                files["stops"][1].append({"stop_id": sid, "stop_name": addr or sid,
                                          "stop_lat": f"{lat:.6f}", "stop_lon": f"{lon:.6f}"})
        speed = SPEED_KMH / 3.6
        for key, windows in (r.get("schedule") or {}).items():
            service = SERVICES[key]
            if service not in have_services:
                have_services.add(service)
                files["calendar"][1].append(dict(zip(files["calendar"][0], [service, *CAL[service], "20260101", "20271231"])))
            trip_id = f"{route_id}_{service}"
            files["trips"][1].append({"route_id": route_id, "service_id": service, "trip_id": trip_id,
                                      "shape_id": shape_id})
            prev = -1
            for seq, (along, *_rest) in enumerate(stops):
                t = max(along / speed, prev + 1)
                prev = t
                files["stop_times"][1].append({"trip_id": trip_id, "stop_id": f"par_{_rest[1]}", "stop_sequence": str(seq),
                                               "arrival_time": hms(t), "departure_time": hms(t)})
            for w in windows:
                files["frequencies"][1].append({"trip_id": trip_id, "start_time": w["start"], "end_time": w["end"],
                                                "headway_secs": str(int(w["headway_min"]) * 60)})
        print(f"  {code}: KML {length / 1000:.1f} km (legal {r['legal_km']}), {len(stops)} stops, "
              f"{len(r.get('schedule') or {})} day type(s)")

    tmp = zpath.with_suffix(".tmp.zip")
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zf:
        for name, (cols, rows) in files.items():
            buf = io.StringIO()
            w = csv.DictWriter(buf, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
            zf.writestr(f"{name}.txt", buf.getvalue())
    tmp.replace(zpath)
    print(f"Added {len(cfg)} KML-based TRSC route(s) to {zpath}")


if __name__ == "__main__":
    main()
