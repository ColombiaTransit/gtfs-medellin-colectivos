#!/usr/bin/env python3
"""
Build a GTFS feed for Cootransmallat from Medellín's official ArcGIS
transport layers (raw/medellin_raw/) per data/cootransmallat_route_mapping.yml.
See docs/cootransmallat.md.

STRUCTURE: 2 GTFS routes (105, 106), as the operator presents its network;
each ArcGIS id_ruta is a trip PATTERN (stops + shape) within one of them.

FREQUENCIES: official 2015 fichas, Gaceta Oficial 4323 (Res. 896/2015,
Sistema 6F; Cootransmallat permits Res. 897/2015). Each pattern may carry a
`schedule` with day types dia_normal (Mon-Thu, and Fri unless `viernes` is
given), viernes, sabado, domingo; each a single
{horario_inicio, horario_fin, headway_min} or {windows: [...]}. DÍA interval
only (HMD not modelled); Festivo = Sunday via scripts/gtfs_holidays.py.
Patterns without a schedule get stops and shape but no trips (spatial-only).

Usage: python scripts/build_gtfs_cootransmallat.py
Output: gtfs-cootransmallat.zip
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
MAPPING_PATH = Path("data/cootransmallat_route_mapping.yml")

OUT_DIR = Path("gtfs-cootransmallat-out")
ZIP_PATH = Path("gtfs-cootransmallat.zip")

EMPRESA_NAME = "Cootransmallat"
AVERAGE_SPEED_KMH = 18  # same assumed figure used throughout this project
CRS_TRANSFORMER = Transformer.from_crs("EPSG:9377", "EPSG:4326", always_xy=True)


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

    rutas_by_id_dir = {}
    for r in all_rutas:
        a = r["attributes"]
        if is_this_empresa(a):
            rutas_by_id_dir[(a["id_ruta"], a["recorrido"])] = r

    parada_by_id_dir = {}
    for p in all_parada:
        a = p["attributes"]
        if is_this_empresa(a):
            key = (str(a["id_ruta"]), a["recorrido"])
            parada_by_id_dir.setdefault(key, []).append(a)

    return rutas_by_id_dir, parada_by_id_dir


def main():
    for p in (RUTAS_PATH, PARADA_PATH, MAPPING_PATH):
        if not p.exists():
            print(f"{p} not found.", file=sys.stderr)
            sys.exit(1)

    mapping = yaml.safe_load(MAPPING_PATH.read_text())
    arcgis_rutas, arcgis_parada = load_arcgis_data()

    agency_rows = [{
        "agency_id": "cootransmallat", "agency_name": "Cootransmallat",
        "agency_url": "https://www.cootransmallat.com", "agency_timezone": "America/Bogota",
        "agency_lang": "es",
    }]
    def cal(sid, days):
        row = {"service_id": sid, "start_date": "20260101", "end_date": "20271231"}
        for i, d in enumerate(["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]):
            row[d] = 1 if i in days else 0
        return row
    SERVICES = [("LunJue", "dia_normal", (0, 1, 2, 3)), ("Viernes", "viernes", (4,)),
                ("Sabado", "sabado", (5,)), ("Domingo", "domingo", (6,))]
    calendar_rows = [cal(sid, days) for sid, _k, days in SERVICES]

    route_rows, stop_rows, shape_rows, trip_rows, stop_time_rows, frequency_rows = [], [], [], [], [], []

    for route_cfg in mapping["routes"]:
        route_id = route_cfg["route_id"]
        route_rows.append({
            "route_id": route_id, "agency_id": "cootransmallat",
            "route_short_name": route_id, "route_long_name": route_cfg["route_long_name"],
            "route_desc": route_cfg["route_desc"], "route_type": 3,
        })

        for pattern in route_cfg["trip_patterns"]:
            id_ruta = pattern["id_ruta"]
            destino = pattern["destino"]
            origen = pattern["origen_nombre"]
            schedule = pattern.get("schedule") or {}
            pattern_id = f"{route_id}_{id_ruta}_{destino}".replace(" ", "_").replace("-", "")

            n_stops_built, n_trips_built = 0, 0
            for recorrido, dir_suffix in [("Origen-Destino", "OD"), ("Destino-Origen", "DO")]:
                route_rec = arcgis_rutas.get((id_ruta, recorrido))
                dir_stops = arcgis_parada.get((id_ruta, recorrido), [])
                if not route_rec:
                    print(f"  WARNING: no {recorrido} ArcGIS geometry for "
                          f"{route_id!r}/{destino!r} (id_ruta={id_ruta}) - "
                          f"skipping this direction", file=sys.stderr)
                    continue

                raw_path = route_rec["geometry"]["paths"][0]
                line_lonlat = [CRS_TRANSFORMER.transform(x, y) for x, y in raw_path]
                lat0 = sum(lat for _, lat in line_lonlat) / len(line_lonlat)
                line_xy = [to_xy(lon, lat, lat0) for lon, lat in line_lonlat]
                total_len_m = sum(
                    sqrt((line_xy[i + 1][0] - line_xy[i][0]) ** 2 + (line_xy[i + 1][1] - line_xy[i][1]) ** 2)
                    for i in range(len(line_xy) - 1)
                )
                running_time_s = total_len_m / (AVERAGE_SPEED_KMH * 1000 / 3600)

                shape_id = f"{pattern_id}_{dir_suffix}"
                for seq, (lon, lat) in enumerate(line_lonlat):
                    shape_rows.append({
                        "shape_id": shape_id, "shape_pt_lat": lat, "shape_pt_lon": lon,
                        "shape_pt_sequence": seq,
                    })

                ordered_stops = sorted(dir_stops, key=lambda a: a.get("nro_parada", 0))
                stop_entries = []
                for s in ordered_stops:
                    nro_str = str(s["nro_parada"]).replace(".", "_")
                    stop_id = f"{pattern_id}_{dir_suffix}_{nro_str}_{s['objectid']}"
                    px, py = to_xy(s["longitud"], s["latitud"], lat0)
                    dist_along, _snap_dist = project_point_to_line(px, py, line_xy)
                    stop_rows.append({
                        "stop_id": stop_id, "stop_name": s.get("direccion") or stop_id,
                        "stop_lat": s["latitud"], "stop_lon": s["longitud"],
                    })
                    fraction = dist_along / total_len_m if total_len_m > 0 else 0
                    stop_entries.append((stop_id, fraction))
                    n_stops_built += 1
                stop_entries.sort(key=lambda x: x[1])

                if len(stop_entries) < 2:
                    continue  # too few real stops for a usable trip

                for service_id, key, _days in SERVICES:
                    day = schedule.get(key) or (schedule.get("dia_normal") if key == "viernes" else None)
                    if not day:
                        continue
                    trip_id = f"{pattern_id}_{dir_suffix}_{service_id}"
                    trip_rows.append({"route_id": route_id, "service_id": service_id,
                                      "trip_id": trip_id, "shape_id": shape_id})
                    for seq, (stop_id, fraction) in enumerate(stop_entries):
                        t = seconds_to_gtfs_time(running_time_s * fraction)
                        stop_time_rows.append({
                            "trip_id": trip_id, "stop_id": stop_id, "stop_sequence": seq,
                            "arrival_time": t, "departure_time": t,
                        })
                    for w in day.get("windows") or [day]:
                        frequency_rows.append({
                            "trip_id": trip_id, "start_time": w["horario_inicio"],
                            "end_time": w["horario_fin"], "headway_secs": int(w["headway_min"]) * 60,
                        })
                    n_trips_built += 1

            confidence = pattern.get("geometry_confidence", "unspecified")
            print(f"  {route_id} -> {destino} (via {origen}, id_ruta={id_ruta}): "
                  f"{n_stops_built} real stop(s), {n_trips_built} frequency-based "
                  f"trip(s) [{pattern.get('ficha') or 'no ficha: spatial-only'}; geometry "
                  f"confidence: {confidence}]")

    OUT_DIR.mkdir(exist_ok=True)
    write_csv(OUT_DIR / "agency.txt", ["agency_id", "agency_name", "agency_url",
              "agency_timezone", "agency_lang"], agency_rows)
    write_csv(OUT_DIR / "routes.txt", ["route_id", "agency_id", "route_short_name",
              "route_long_name", "route_desc", "route_type"], route_rows)
    write_csv(OUT_DIR / "stops.txt", ["stop_id", "stop_name", "stop_lat", "stop_lon"], stop_rows)
    write_csv(OUT_DIR / "shapes.txt", ["shape_id", "shape_pt_lat", "shape_pt_lon",
              "shape_pt_sequence"], shape_rows)
    write_csv(OUT_DIR / "trips.txt", ["route_id", "service_id", "trip_id", "shape_id"], trip_rows)
    write_csv(OUT_DIR / "stop_times.txt", ["trip_id", "stop_id", "stop_sequence",
              "arrival_time", "departure_time"], stop_time_rows)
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
          f"{len(trip_rows)} trip(s), {len(frequency_rows)} frequency row(s).")


if __name__ == "__main__":
    main()
