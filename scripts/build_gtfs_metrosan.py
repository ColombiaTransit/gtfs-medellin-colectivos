#!/usr/bin/env python3
"""
Build a GTFS feed for Metrosán from Medellín's official ArcGIS
transport layers (raw/medellin_raw/, current) plus real frequency data
from Gaceta Oficial N°4325 for the 10 routes it covers
(data/metrosan_route_mapping.yml). See docs/metrosan.md for the full
source breakdown.

ALL 11 real ArcGIS routes for this operator are built - 10 the Gaceta
covers get real frequency-based trips (frequencies.txt) from real,
route-specific data. The 11th ("229i" Barrio Nuevo - not in the 2015
Gaceta at all, confirmed by text search, consistent with its much
newer id_ruta) has real, confirmed HOURS (from metrosan.co and a real
Facebook announcement) but an ASSUMED headway borrowed from "226i",
not confirmed for this route specifically - built in per the project
owner's explicit request, with that caveat written directly into
routes.txt's route_desc field so it stays visible to anyone consuming
the GTFS feed, not just documented in data/metrosan_route_mapping.yml.
Any route with a `frequency_source` key in the mapping file gets this
treatment automatically - which routes get real vs. assumed data is
driven directly by the mapping file's content, not a hardcoded flag.

A real, current (2026) secondary geometry source also exists -
metrosan.co publishes a Google My Maps per route, collected directly
from the live site into data/metrosan_route_mapping.yml's
mid_reference field for 9 of the 11 routes. Per the project owner's
explicit direction, this build uses ArcGIS directly as the primary
geometry source (unlike Coonatra's 310/311, this is NOT cross-
validated against those KMLs here) - the mid values are kept for
future reference only.

Usage: python scripts/build_gtfs_metrosan.py
Requires: raw/medellin_raw/vc_transporte_rutas.json and
          vc_transporte_parada.json (run
          scripts/download_medellin_transporte_layers.py first)
          data/metrosan_route_mapping.yml
Output: gtfs-metrosan.zip
"""

import csv
import json
import sys
import zipfile
from math import cos, radians, sqrt
from pathlib import Path

import yaml
from pyproj import Transformer

RUTAS_PATH = Path("raw/medellin_raw/vc_transporte_rutas.json")
PARADA_PATH = Path("raw/medellin_raw/vc_transporte_parada.json")
MAPPING_PATH = Path("data/metrosan_route_mapping.yml")

OUT_DIR = Path("gtfs-metrosan-out")
ZIP_PATH = Path("gtfs-metrosan.zip")

EMPRESA_NAME = "Metrosan"
SUSPICIOUS_SNAP_DIST_M = 150
CRS_TRANSFORMER = Transformer.from_crs("EPSG:9377", "EPSG:4326", always_xy=True)

DAY_SERVICE_MAP = [("dia_normal", "DiaHabil"), ("sabado", "Sabado"), ("domingo", "Domingo")]


def to_xy(lon, lat, lat0):
    m_per_deg_lat = 111_320.0
    m_per_deg_lon = 111_320.0 * cos(radians(lat0))
    return lon * m_per_deg_lon, lat * m_per_deg_lat


def project_point_to_line(px, py, line_xy):
    best_dist_along, best_snap_dist, cum = 0.0, float("inf"), 0.0
    for i in range(len(line_xy) - 1):
        x1, y1 = line_xy[i]
        x2, y2 = line_xy[i + 1]
        seg_len = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
        if seg_len == 0:
            continue
        t = max(0, min(1, ((px - x1) * (x2 - x1) + (py - y1) * (y2 - y1)) / (seg_len ** 2)))
        cx, cy = x1 + t * (x2 - x1), y1 + t * (y2 - y1)
        snap_dist = sqrt((px - cx) ** 2 + (py - cy) ** 2)
        if snap_dist < best_snap_dist:
            best_snap_dist, best_dist_along = snap_dist, cum + t * seg_len
        cum += seg_len
    return best_dist_along, best_snap_dist


def seconds_to_gtfs_time(total_seconds: float) -> str:
    total_seconds = round(total_seconds)
    h, rem = divmod(total_seconds, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


def write_csv(path: Path, fieldnames, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def load_arcgis_data():
    all_rutas = json.loads(RUTAS_PATH.read_text())
    all_parada = json.loads(PARADA_PATH.read_text())

    def is_this_empresa(attrs):
        return attrs.get("empresa") == EMPRESA_NAME

    rutas_by_id = {}
    rutas_by_id_dir = {}
    for r in all_rutas:
        a = r["attributes"]
        if is_this_empresa(a):
            rutas_by_id_dir[(a["id_ruta"], a["recorrido"])] = r
            rutas_by_id.setdefault(a["id_ruta"], {"codigo": a["codigo"],
                                                    "nombre": a["nombre"], "sistema": a.get("sistema")})

    parada_by_id_dir = {}
    for p in all_parada:
        a = p["attributes"]
        if is_this_empresa(a):
            key = (str(a["id_ruta"]), a["recorrido"])
            parada_by_id_dir.setdefault(key, []).append(a)

    return rutas_by_id, rutas_by_id_dir, parada_by_id_dir


def main():
    for p in (RUTAS_PATH, PARADA_PATH, MAPPING_PATH):
        if not p.exists():
            print(f"{p} not found.", file=sys.stderr)
            sys.exit(1)

    scheduled_routes = {r["id_ruta"]: r for r in yaml.safe_load(MAPPING_PATH.read_text())["routes"]}
    rutas_by_id, arcgis_rutas, arcgis_parada = load_arcgis_data()
    print(f"Found {len(rutas_by_id)} real ArcGIS route(s) for {EMPRESA_NAME!r}; "
          f"{len(scheduled_routes)} have Gaceta-sourced frequency data.")

    agency_rows = [{
        "agency_id": "metrosan", "agency_name": "Metrosán",
        "agency_url": "https://www.metrosan.co", "agency_timezone": "America/Bogota",
        "agency_lang": "es",
    }]
    calendar_rows = [
        {"service_id": "DiaHabil", "monday": 1, "tuesday": 1, "wednesday": 1,
         "thursday": 1, "friday": 1, "saturday": 0, "sunday": 0,
         "start_date": "20260101", "end_date": "20271231"},
        {"service_id": "Sabado", "monday": 0, "tuesday": 0, "wednesday": 0,
         "thursday": 0, "friday": 0, "saturday": 1, "sunday": 0,
         "start_date": "20260101", "end_date": "20271231"},
        {"service_id": "Domingo", "monday": 0, "tuesday": 0, "wednesday": 0,
         "thursday": 0, "friday": 0, "saturday": 0, "sunday": 1,
         "start_date": "20260101", "end_date": "20271231"},
    ]

    route_rows, stop_rows, trip_rows, shape_rows, frequency_rows, stop_time_rows = [], [], [], [], [], []
    suspicious_stops = []

    for id_ruta, info in sorted(rutas_by_id.items()):
        route_id = f"metrosan_{id_ruta}"
        route_cfg = scheduled_routes.get(id_ruta)
        route_rows.append({
            "route_id": route_id, "agency_id": "metrosan",
            "route_short_name": info["codigo"],
            "route_long_name": info["nombre"], "route_type": 3,
            "route_desc": route_cfg.get("route_desc", "") if route_cfg else "",
        })

        n_trips_built = 0
        for recorrido, dir_suffix in [("Origen-Destino", "OD"), ("Destino-Origen", "DO")]:
            route_rec = arcgis_rutas.get((id_ruta, recorrido))
            dir_stops = arcgis_parada.get((id_ruta, recorrido), [])
            if not route_rec:
                print(f"  WARNING: no {recorrido} ArcGIS geometry for "
                      f"{info['codigo']!r} (id_ruta={id_ruta}) - "
                      f"skipping this direction", file=sys.stderr)
                continue

            raw_path = route_rec["geometry"]["paths"][0]
            line_lonlat = [CRS_TRANSFORMER.transform(x, y) for x, y in raw_path]
            lat0 = sum(lat for _, lat in line_lonlat) / len(line_lonlat)
            line_xy = [to_xy(lon, lat, lat0) for lon, lat in line_lonlat]

            shape_id = f"{route_id}_{dir_suffix}"
            for seq, (lon, lat) in enumerate(line_lonlat):
                shape_rows.append({
                    "shape_id": shape_id, "shape_pt_lat": lat, "shape_pt_lon": lon,
                    "shape_pt_sequence": seq,
                })

            ordered_stops = []
            for s in sorted(dir_stops, key=lambda a: a.get("nro_parada", 0)):
                px, py = to_xy(s["longitud"], s["latitud"], lat0)
                dist_along, snap_dist = project_point_to_line(px, py, line_xy)
                if snap_dist > SUSPICIOUS_SNAP_DIST_M:
                    suspicious_stops.append((f"{route_id}_{dir_suffix}", s.get("direccion"), round(snap_dist)))
                nro_str = str(s["nro_parada"]).replace(".", "_")
                stop_id = f"{route_id}_{dir_suffix}_{nro_str}_{s['objectid']}"
                ordered_stops.append({"stop_id": stop_id, "name": s.get("direccion") or stop_id,
                                       "lat": s["latitud"], "lon": s["longitud"], "dist_along": dist_along})
            ordered_stops.sort(key=lambda x: x["dist_along"])

            if not ordered_stops:
                print(f"  WARNING: no {recorrido} stops for {info['codigo']!r} "
                      f"(id_ruta={id_ruta}) - shape only, no stop_times/trips for this "
                      f"direction", file=sys.stderr)
                continue

            for s in ordered_stops:
                stop_rows.append({"stop_id": s["stop_id"], "stop_name": s["name"],
                                   "stop_lat": s["lat"], "stop_lon": s["lon"]})

            if len(ordered_stops) < 2:
                print(f"  WARNING: only {len(ordered_stops)} real stop(s) for {recorrido} "
                      f"on {info['codigo']!r} (id_ruta={id_ruta}) - too few for a usable "
                      f"trip, stops still included but no trips built for this direction",
                      file=sys.stderr)
                continue

            if not route_cfg:
                continue  # spatial-only: real stops/shape above, no trips below

            total_len_m = sum(
                sqrt((line_xy[i + 1][0] - line_xy[i][0]) ** 2 + (line_xy[i + 1][1] - line_xy[i][1]) ** 2)
                for i in range(len(line_xy) - 1)
            )
            AVERAGE_SPEED_KMH = 18
            running_time_s = total_len_m / (AVERAGE_SPEED_KMH * 1000 / 3600)

            for day_key, service_id in DAY_SERVICE_MAP:
                day_schedule = route_cfg["schedule"][day_key]
                trip_id = f"{route_id}_{dir_suffix}_{service_id}"
                trip_rows.append({"route_id": route_id, "service_id": service_id,
                                   "trip_id": trip_id, "shape_id": shape_id})
                for seq, s in enumerate(ordered_stops):
                    fraction = s["dist_along"] / total_len_m if total_len_m > 0 else 0
                    t = seconds_to_gtfs_time(running_time_s * fraction)
                    stop_time_rows.append({
                        "trip_id": trip_id, "stop_id": s["stop_id"], "stop_sequence": seq,
                        "arrival_time": t, "departure_time": t,
                    })
                frequency_rows.append({
                    "trip_id": trip_id,
                    "start_time": day_schedule["horario_inicio"],
                    "end_time": day_schedule["horario_fin"],
                    "headway_secs": day_schedule["headway_min"] * 60,
                })
                n_trips_built += 1

        kind = "frequency-based" if route_cfg else "spatial-only, no schedule source"
        if route_cfg and route_cfg.get("frequency_source"):
            kind += f" - WARNING: {route_cfg['frequency_source']}"
        print(f"  {info['codigo']} ({info['nombre']}): {n_trips_built} trip(s) built [{kind}]")

    if suspicious_stops:
        print(f"\n{len(suspicious_stops)} stop(s) more than {SUSPICIOUS_SNAP_DIST_M}m "
              f"from their route's line (flagged only):", file=sys.stderr)
        for route_id, name, dist in suspicious_stops[:20]:
            print(f"  {route_id}: {name!r} - {dist}m", file=sys.stderr)

    OUT_DIR.mkdir(exist_ok=True)
    write_csv(OUT_DIR / "agency.txt", ["agency_id", "agency_name", "agency_url",
              "agency_timezone", "agency_lang"], agency_rows)
    write_csv(OUT_DIR / "routes.txt", ["route_id", "agency_id", "route_short_name",
              "route_long_name", "route_desc", "route_type"], route_rows)
    write_csv(OUT_DIR / "stops.txt", ["stop_id", "stop_name", "stop_lat", "stop_lon"], stop_rows)
    write_csv(OUT_DIR / "trips.txt", ["route_id", "service_id", "trip_id", "shape_id"], trip_rows)
    write_csv(OUT_DIR / "stop_times.txt", ["trip_id", "stop_id", "stop_sequence",
              "arrival_time", "departure_time"], stop_time_rows)
    write_csv(OUT_DIR / "shapes.txt", ["shape_id", "shape_pt_lat", "shape_pt_lon",
              "shape_pt_sequence"], shape_rows)
    write_csv(OUT_DIR / "frequencies.txt", ["trip_id", "start_time", "end_time",
              "headway_secs"], frequency_rows)
    write_csv(OUT_DIR / "calendar.txt", ["service_id", "monday", "tuesday", "wednesday",
              "thursday", "friday", "saturday", "sunday", "start_date", "end_date"], calendar_rows)

    with (OUT_DIR / "feed_info.txt").open("w", newline="") as fh:
        fh.write("feed_publisher_name,feed_publisher_url,feed_lang\n")
        fh.write("ColombiaTransit,https://github.com/ColombiaTransit,es\n")

    with zipfile.ZipFile(ZIP_PATH, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in OUT_DIR.glob("*.txt"):
            zf.write(f, f.name)

    print(f"\nBuilt {ZIP_PATH}: {len(route_rows)} route(s), {len(stop_rows)} stop(s), "
          f"{len(trip_rows)} trip(s), {len(stop_time_rows)} stop_time row(s), "
          f"{len(frequency_rows)} frequency row(s).")


if __name__ == "__main__":
    main()
