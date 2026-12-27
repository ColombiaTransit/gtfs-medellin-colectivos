#!/usr/bin/env python3
"""
Generic GTFS builder for one colectivo operator from Medellín's ArcGIS
transport layers (raw/medellin_raw/) plus a per-operator mapping YAML.

    python scripts/build_gtfs_arcgis.py data/campovaldes_route_mapping.yml

The YAML holds an `operator:` block (empresa as spelled in ArcGIS,
agency_id/name/url, output name) and a `routes:` list. Every ArcGIS route
of the operator is built with real stops + shapes; routes listed in
`routes:` with a `schedule` also get frequency-based trips
(frequencies.txt, relative stop_times at an assumed 18 km/h).
A day type (dia_normal / sabado / domingo) may be omitted (route does not
run that day) or hold `windows:` - a list of {horario_inicio, horario_fin,
headway_min} - for several headway periods in one day.
Optional per-route keys: route_desc (written to routes.txt, use it to
mark provisional/assumed data) and frequency_source. A listed route
without `schedule` stays spatial-only but still gets its route_desc; a listed
route with `status: eliminated` (removed by a later act) is left out.

Operator names are matched after stripping whitespace (the stop layer
has trailing-space variants for some operators).
"""

import csv
import json
import sys
import shutil
import zipfile
from datetime import date
from math import cos, radians, sqrt
from pathlib import Path

import yaml
from gtfs_holidays import add_holiday_calendar_dates
from pyproj import Transformer
from stop_timing import hop_offsets_s

RUTAS_PATH = Path("raw/medellin_raw/vc_transporte_rutas.json")
PARADA_PATH = Path("raw/medellin_raw/vc_transporte_parada.json")
MAPPING_PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else None


EMPRESA_NAME = None  # set from the mapping file in main()
SUSPICIOUS_SNAP_DIST_M = 150
CRS_TRANSFORMER = Transformer.from_crs("EPSG:9377", "EPSG:4326", always_xy=True)

FEED_CONTACT_URL = "https://github.com/ColombiaTransit/gtfs-medellin-colectivos/issues"
# One colour per operator (white text, all >= 4.5:1 contrast); override with
# operator.route_color in the mapping YAML.
PALETTE = ["1F5FAD", "A2362E", "2E7D32", "6A3D9A", "B35900", "00695C", "8E244D",
           "37474F", "5D4037", "1565C0", "AD1457", "33691E", "4527A0", "BF360C"]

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
        return (attrs.get("empresa") or "").strip() == EMPRESA_NAME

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
    global EMPRESA_NAME
    if MAPPING_PATH is None:
        print("usage: build_gtfs_arcgis.py data/<operator>_route_mapping.yml", file=sys.stderr)
        sys.exit(2)
    for p in (RUTAS_PATH, PARADA_PATH, MAPPING_PATH):
        if not p.exists():
            print(f"{p} not found.", file=sys.stderr)
            sys.exit(1)

    mapping = yaml.safe_load(MAPPING_PATH.read_text())
    op = mapping["operator"]
    EMPRESA_NAME = op["empresa"]
    agency_id = op["agency_id"]
    out_name = op["output"]
    OUT_DIR = Path(f"{out_name}-out")
    ZIP_PATH = Path(f"{out_name}.zip")
    scheduled_routes = {str(r["id_ruta"]): r for r in (mapping.get("routes") or [])
                        if r.get("schedule")}
    # routes a later act eliminated: listed with status: eliminated, left out of the feed
    eliminated = {str(r["id_ruta"]) for r in (mapping.get("routes") or [])
                  if r.get("status") == "eliminated"}
    # route_desc also for listed routes without a schedule (spatial-only notes)
    listed_desc = {str(r["id_ruta"]): r.get("route_desc", "") for r in (mapping.get("routes") or [])
                   if r.get("id_ruta") is not None}
    rutas_by_id, arcgis_rutas, arcgis_parada = load_arcgis_data()
    rutas_by_id = {k: v for k, v in rutas_by_id.items() if str(k) not in eliminated}
    if eliminated:
        print(f"Excluded {len(eliminated)} route(s) eliminated by a later act: {', '.join(sorted(eliminated))}")
    if op.get("only_listed_routes"):
        # Joint-operation feeds (e.g. a circular run under a convenio) take
        # only the listed id_ruta of the empresa, not all its ArcGIS routes.
        listed = {str(r["id_ruta"]) for r in (mapping.get("routes") or [])}
        rutas_by_id = {k: v for k, v in rutas_by_id.items() if str(k) in listed}
    print(f"Found {len(rutas_by_id)} real ArcGIS route(s) for {EMPRESA_NAME!r}; "
          f"{len(scheduled_routes)} have frequency data.")

    agency_rows = [{
        "agency_id": agency_id, "agency_name": op["agency_name"],
        "agency_url": op["agency_url"], "agency_timezone": "America/Bogota",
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
    seen_stop_ids = set()
    route_color = op.get("route_color") or PALETTE[sum(map(ord, agency_id)) % len(PALETTE)]

    for id_ruta, info in sorted(rutas_by_id.items()):
        route_id = f"{agency_id}_{id_ruta}"
        route_cfg = scheduled_routes.get(str(id_ruta))
        route_rows.append({
            "route_id": route_id, "agency_id": agency_id,
            "route_short_name": info["codigo"],
            "route_long_name": info["nombre"], "route_type": 3,
            "route_desc": route_cfg.get("route_desc", "") if route_cfg else listed_desc.get(str(id_ruta), ""),
            "route_color": route_color, "route_text_color": "FFFFFF",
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
                # Physical stop id from ArcGIS (id_paradero is shared by every
                # route using that stop and has one fixed coordinate) -> stops
                # are shared across routes/operators. Fallback: per-route id.
                if s.get("id_paradero") not in (None, "", 0):
                    stop_id = f"par_{s['id_paradero']}"
                else:
                    stop_id = f"{route_id}_{dir_suffix}_{nro_str}_{s['objectid']}"
                ordered_stops.append({"stop_id": stop_id, "name": (s.get("direccion") or "").strip() or (s.get("nombre") or "").strip() or f"Parada {s.get('nro_parada')}",
                                       "lat": s["latitud"], "lon": s["longitud"], "dist_along": dist_along})
            ordered_stops.sort(key=lambda x: x["dist_along"])
            # ArcGIS sometimes lists one paradero twice in a direction; after
            # sorting the copies are adjacent (a zero-distance hop in OTP).
            ordered_stops = [s for i, s in enumerate(ordered_stops)
                             if i == 0 or s["stop_id"] != ordered_stops[i - 1]["stop_id"]]

            if not ordered_stops:
                print(f"  WARNING: no {recorrido} stops for {info['codigo']!r} "
                      f"(id_ruta={id_ruta}) - shape only, no stop_times/trips for this "
                      f"direction", file=sys.stderr)
                continue

            for s in ordered_stops:
                if s["stop_id"] in seen_stop_ids:
                    continue
                seen_stop_ids.add(s["stop_id"])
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
            stop_offsets_s = hop_offsets_s(ordered_stops, AVERAGE_SPEED_KMH)  # see stop_timing.py

            for day_key, service_id in DAY_SERVICE_MAP:
                day_schedule = route_cfg["schedule"].get(day_key)
                if not day_schedule:
                    continue  # route does not operate on this day type
                # Either one window ({horario_inicio, horario_fin, headway_min})
                # or several: {windows: [{horario_inicio, horario_fin, headway_min}, ...]}
                windows = day_schedule.get("windows") or [day_schedule]
                trip_id = f"{route_id}_{dir_suffix}_{service_id}"
                trip_rows.append({"route_id": route_id, "service_id": service_id,
                                   "trip_id": trip_id, "shape_id": shape_id})
                for seq, (s, offset_s) in enumerate(zip(ordered_stops, stop_offsets_s)):
                    t = seconds_to_gtfs_time(offset_s)
                    stop_time_rows.append({
                        "trip_id": trip_id, "stop_id": s["stop_id"], "stop_sequence": seq,
                        "arrival_time": t, "departure_time": t,
                    })
                for w in windows:
                    frequency_rows.append({
                        "trip_id": trip_id,
                        "start_time": w["horario_inicio"],
                        "end_time": w["horario_fin"],
                        "headway_secs": w["headway_min"] * 60,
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

    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)  # no stale files from an earlier run
    OUT_DIR.mkdir()
    write_csv(OUT_DIR / "agency.txt", ["agency_id", "agency_name", "agency_url",
              "agency_timezone", "agency_lang"], agency_rows)
    write_csv(OUT_DIR / "routes.txt", ["route_id", "agency_id", "route_short_name",
              "route_long_name", "route_desc", "route_type", "route_color",
              "route_text_color"], route_rows)
    write_csv(OUT_DIR / "stops.txt", ["stop_id", "stop_name", "stop_lat", "stop_lon"], stop_rows)
    write_csv(OUT_DIR / "trips.txt", ["route_id", "service_id", "trip_id", "shape_id"], trip_rows)
    write_csv(OUT_DIR / "stop_times.txt", ["trip_id", "stop_id", "stop_sequence",
              "arrival_time", "departure_time"], stop_time_rows)
    write_csv(OUT_DIR / "shapes.txt", ["shape_id", "shape_pt_lat", "shape_pt_lon",
              "shape_pt_sequence"], shape_rows)
    write_csv(OUT_DIR / "frequencies.txt", ["trip_id", "start_time", "end_time",
              "headway_secs"], frequency_rows)
    if not trip_rows:
        calendar_rows = []  # spatial-only feed: header-only calendar, no unused services
    write_csv(OUT_DIR / "calendar.txt", ["service_id", "monday", "tuesday", "wednesday",
              "thursday", "friday", "saturday", "sunday", "start_date", "end_date"], calendar_rows)

    write_csv(OUT_DIR / "feed_info.txt", ["feed_publisher_name", "feed_publisher_url",
              "feed_lang", "feed_start_date", "feed_end_date", "feed_version",
              "feed_contact_url"], [{
        "feed_publisher_name": "ColombiaTransit",
        "feed_publisher_url": "https://github.com/ColombiaTransit",
        "feed_lang": "es", "feed_start_date": "20260101", "feed_end_date": "20271231",
        "feed_version": date.today().isoformat(),
        "feed_contact_url": FEED_CONTACT_URL,
    }])

    # Colombian holidays: Sunday service runs, weekday/Saturday services don't.
    n_hol = add_holiday_calendar_dates(OUT_DIR)
    if n_hol:
        print(f"Added {n_hol} holiday calendar_dates row(s) (holidays.Colombia).")

    with zipfile.ZipFile(ZIP_PATH, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in OUT_DIR.glob("*.txt"):
            zf.write(f, f.name)

    print(f"\nBuilt {ZIP_PATH}: {len(route_rows)} route(s), {len(stop_rows)} stop(s), "
          f"{len(trip_rows)} trip(s), {len(stop_time_rows)} stop_time row(s), "
          f"{len(frequency_rows)} frequency row(s).")


if __name__ == "__main__":
    main()
