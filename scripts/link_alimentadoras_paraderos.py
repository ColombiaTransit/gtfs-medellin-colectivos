#!/usr/bin/env python3
"""
Link Metro feeder stops (alimentadoras C3/C6) to physical ArcGIS colectivo
stops (VC_Transporte/5 id_paradero), so that a stop served by a feeder and by
colectivos appears once in the merged feed.

The two layers share no id and their coordinates are almost never identical,
so a link needs BOTH proximity and matching street names (addresses such as
"Cra. 24 con Cll. 72" vs "CR 24 x CL 72" are normalised to {CR24, CL72}):

  - distance <= 40 m and >= 2 streets in common, or
  - distance <= 10 m and >= 1 street in common,
  and no conflicting street (same street type with a different number).

Links are one-to-one: each paradero is linked to at most one feeder stop
position (the nearest candidate), so stops on opposite sides of a street are
not collapsed.

Feeder stops are first grouped by exact position (6 decimals): the layer has
one record per route, so a shared stop appears up to 7 times.

Usage: python scripts/link_alimentadoras_paraderos.py
Input:  raw/paradas_alimentadoras.geojson, raw/medellin_raw/vc_transporte_parada.json
Output: data/alimentadoras_paradero_links.csv (one row per feeder stop position)
"""

import collections
import csv
import json
import math
import re
from pathlib import Path

FEEDER = Path("raw/paradas_alimentadoras.geojson")
PARADA = Path("raw/medellin_raw/vc_transporte_parada.json")
OUT = Path("data/alimentadoras_paradero_links.csv")

TYPES = [(r"^(calle|cll|cl|clle)\.?$", "CL"), (r"^(carrera|cra|cr|kr|kra|crr)\.?$", "CR"),
         (r"^(diagonal|dg|diag)\.?$", "DG"), (r"^(transversal|tv|tr|trans)\.?$", "TV"),
         (r"^(circular|cq|cir)\.?$", "CQ"), (r"^(avenida|av)\.?$", "AV")]


def norm_type(w):
    for pat, t in TYPES:
        if re.match(pat, w, re.I):
            return t
    return None


def streets(s):
    """Set of normalised street ids ('CL40', 'CR26') named in an address."""
    s = (s or "").replace("#", " ").replace("No.", " ")
    toks = re.findall(r"[A-Za-zÁÉÍÓÚáéíóúñ]+\.?|\d+[A-Za-z]{0,3}", s)
    out, i = set(), 0
    while i < len(toks):
        t = norm_type(toks[i])
        if t and i + 1 < len(toks) and re.match(r"\d", toks[i + 1]):
            out.add(t + re.match(r"\d+", toks[i + 1]).group())
            i += 2
            continue
        i += 1
    # ArcGIS plate addresses "CL 40 26C-174": the plate's first number is the cross street
    m = re.match(r"^\s*(CL|CR|DG|TV|CQ)\s+(\d+)\w*\s+(\d+)\w*-\d+", s)
    if m:
        out.add(("CR" if m.group(1) in ("CL", "DG") else "CL") + m.group(3))
    return out


def conflict(a, b):
    """True if both addresses name a street of the same type with different numbers
    (e.g. 'Cra. 15 con Cll. 43' vs 'CL 43 x CR 43')."""
    for typ in ("CL", "CR", "DG", "TV", "CQ"):
        na = {s for s in a if s.startswith(typ)}
        nb = {s for s in b if s.startswith(typ)}
        if na and nb and not (na & nb):
            return True
    return False


def dist(a, b, c, d):
    return math.hypot((a - c) * 111320, (b - d) * 111320 * math.cos(math.radians(a)))


def pos_key(lat, lon):
    return f"{lat:.6f},{lon:.6f}"


def main():
    par = {}
    for p in json.loads(PARADA.read_text()):
        a = p["attributes"]
        if a.get("id_paradero") and a.get("latitud") is not None:
            par.setdefault(str(a["id_paradero"]), (float(a["latitud"]), float(a["longitud"]), a.get("direccion") or ""))
    grid = collections.defaultdict(list)
    for k, (la, lo, _n) in par.items():
        grid[(round(la, 3), round(lo, 3))].append((la, lo, k))

    positions = collections.OrderedDict()
    for f in json.loads(FEEDER.read_text())["features"]:
        lon, lat = f["geometry"]["coordinates"][:2]
        key = pos_key(lat, lon)
        e = positions.setdefault(key, {"lat": lat, "lon": lon, "name": f["properties"].get("parada", "").strip(), "rutas": []})
        e["rutas"].append(f["properties"]["ruta"])

    # candidate (distance, feeder_pos, paradero, common streets)
    cands = []
    for key, e in positions.items():
        fs = streets(e["name"])
        for dx in (-0.001, 0, 0.001):
            for dy in (-0.001, 0, 0.001):
                for a, b, k in grid.get((round(e["lat"] + dx, 3), round(e["lon"] + dy, 3)), []):
                    d = dist(e["lat"], e["lon"], a, b)
                    if d > 40:
                        continue
                    ps = streets(par[k][2])
                    common = fs & ps
                    if conflict(fs, ps):
                        continue
                    if len(common) >= 2 or (common and d <= 10):
                        cands.append((d, key, k, common))
    cands.sort(key=lambda c: c[0])
    link, used = {}, set()
    for d, key, k, common in cands:          # nearest first, one-to-one
        if key in link or k in used:
            continue
        link[key] = (k, d, common)
        used.add(k)

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["feeder_position", "feeder_name", "feeder_rutas", "id_paradero", "paradero_direccion",
                    "distance_m", "common_streets"])
        for key, e in positions.items():
            k, d, common = link.get(key, ("", None, set()))
            w.writerow([key, e["name"], " ".join(sorted(set(e["rutas"]))), k, par[k][2] if k else "",
                        f"{d:.1f}" if d is not None else "", " ".join(sorted(common))])
    n_rec = sum(len(e["rutas"]) for e in positions.values())
    n_rec_l = sum(len(positions[k]["rutas"]) for k in link)
    print(f"{OUT}: {len(positions)} feeder stop positions ({n_rec} records); "
          f"{len(link)} positions ({n_rec_l} records) linked to an ArcGIS paradero")


if __name__ == "__main__":
    main()
