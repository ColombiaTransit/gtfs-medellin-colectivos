#!/usr/bin/env python3
"""
Build a GTFS feed for Cootransmallat from Medellín's official ArcGIS
transport layers (raw/medellin_raw/, current) plus real destination
structure from the operator's own website (cootransmallat.com), per
data/cootransmallat_route_mapping.yml. See docs/cootransmallat.md for
the full source breakdown.

STRUCTURE: unlike every other operator in this project, this builds
only 2 GTFS routes (105, 106), not one per ArcGIS id_ruta - the
operator's own website explicitly frames its network as 2 real routes
with real destination variants (Centro-Maturín / Minorista / Bolivia),
not independent routes. Each ArcGIS id_ruta becomes a labeled trip
PATTERN (real stops + shape) within one of the 2 routes - see the
mapping file's docstring for exactly which id_ruta maps to which
destination, and the confidence level of each mapping (2 are confirmed
via a real shared endpoint address across multiple routes, 1 is a
moderate-confidence inference, and 1 is real-but-unlabeled).

FREQUENCY IS ASSUMED, NOT REAL: no real headway/frequency number
exists anywhere for this operator (not the website, not any government
document found so far - this operator's sistema is "6F", not "8A", so
the Gaceta Oficial N°4325 used for every other operator in this
project doesn't cover it; a freight/household O-D survey was checked
and ruled out as irrelevant). Per the project owner's explicit request,
a flat 15-minute headway (data/cootransmallat_route_mapping.yml's
assumed_headway_min) is used to build real frequencies.txt-based trips
anyway, over the REAL known time windows (4:00 AM-11:30 PM overall,
6:00 PM Minorista->Bolivia switch) - this is clearly marked as assumed
in the GTFS output itself (routes.txt's route_desc), not just in this
file, and should be replaced the moment a real source turns up.

Usage: python scripts/build_gtfs_cootransmallat.py
Requires: raw/medellin_raw/vc_transporte_rutas.json and
          vc_transporte_parada.json (run
          scripts/download_medellin_transporte_layers.py first)
          data/cootransmallat_route_mapping.yml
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

    hours = mapping["hours"]
    windows = mapping["windows"]
    assumed_headway_min = mapping["assumed_headway_min"]
    hours_note = (
        f"Horario real: todos los dias {hours['inicio'][:5]} - {hours['fin'][:5]}. "
        f"Cambio de destino Minorista->Bolivia a las {hours['cambio_nocturno'][:5]} "
        f"(fuente: cootransmallat.com). FRECUENCIA ASUMIDA: cada {assumed_headway_min} "
        f"minutos - NO es un dato real/confirmado para este operador (sistema 6F, no "
        f"cubierto por la Gaceta Oficial N4325 usada para otros operadores de este "
        f"proyecto) - valor de referencia solicitado explicitamente, reemplazar en "
        f"cuanto exista una fuente real."
    )

    agency_rows = [{
        "agency_id": "cootransmallat", "agency_name": "Cootransmallat",
        "agency_url": "https://www.cootransmallat.com", "agency_timezone": "America/Bogota",
        "agency_lang": "es",
    }]
    calendar_rows = [{
        "service_id": "Diario", "monday": 1, "tuesday": 1, "wednesday": 1,
        "thursday": 1, "friday": 1, "saturday": 1, "sunday": 1,
        "start_date": "20260101", "end_date": "20271231",
    }]

    route_rows, stop_rows, shape_rows, trip_rows, stop_time_rows, frequency_rows = [], [], [], [], [], []

    for route_cfg in mapping["routes"]:
        route_id = route_cfg["route_id"]
        route_rows.append({
            "route_id": route_id, "agency_id": "cootransmallat",
            "route_short_name": route_id, "route_long_name": route_cfg["route_long_name"],
            "route_desc": hours_note, "route_type": 3,
        })

        for pattern in route_cfg["trip_patterns"]:
            id_ruta = pattern["id_ruta"]
            destino = pattern["destino"]
            origen = pattern["origen_nombre"]
            window = windows[pattern["window"]]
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

                trip_id = f"{pattern_id}_{dir_suffix}"
                trip_rows.append({"route_id": route_id, "service_id": "Diario",
                                   "trip_id": trip_id, "shape_id": shape_id})
                for seq, (stop_id, fraction) in enumerate(stop_entries):
                    t = seconds_to_gtfs_time(running_time_s * fraction)
                    stop_time_rows.append({
                        "trip_id": trip_id, "stop_id": stop_id, "stop_sequence": seq,
                        "arrival_time": t, "departure_time": t,
                    })
                frequency_rows.append({
                    "trip_id": trip_id,
                    "start_time": window["horario_inicio"],
                    "end_time": window["horario_fin"],
                    "headway_secs": assumed_headway_min * 60,
                })
                n_trips_built += 1

            confidence = pattern.get("geometry_confidence", "unspecified")
            print(f"  {route_id} -> {destino} (via {origen}, id_ruta={id_ruta}): "
                  f"{n_stops_built} real stop(s), {n_trips_built} frequency-based "
                  f"trip(s) [ASSUMED {assumed_headway_min}min headway; geometry "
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
          f"{len(trip_rows)} trip(s) (ASSUMED {assumed_headway_min}min headway, "
          f"not a real sourced frequency).")


if __name__ == "__main__":
    main()
