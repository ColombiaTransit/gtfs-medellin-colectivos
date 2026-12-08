# Autocol

Builder: `scripts/build_gtfs_arcgis.py data/autocol_route_mapping.yml` · Output: `gtfs-autocol.zip`

**3 routes** (all codigo `37 - 39`, sistema 6C): 2 have frequency-based trips
and 1 is spatial-only. The feed has 126 stops and 12 trips.

## Data sources

| Source | What it gives us |
|---|---|
| Medellín ArcGIS `VC_Transporte/6` + `/5` | Geometry and stops for 90217 Hueco, 90218 Ferrocarril Minorista and 90219 Villanueva. All three start at the same terminal (around Calle 118, Rompoy/La Torre). |
| Gaceta Oficial N°4325, Sistema de Rutas 6C (convenio ATCEX C6), fichas 6C4–6C6 "ROMPOY – …", pp. 33–37 (Res. 1043/2015; also under Res. 1042/2015) | Trips per day and dispatch interval |

The Gaceta has no resolution specific to Autocol. Autocol is one of the four
members of the 6C convenio.

## Matching

The names in ArcGIS and the Gaceta differ, so the match uses both name and length.

| ArcGIS | Ficha | Length Gaceta / ArcGIS (km) | Interval day/Sat/Sun (min) | Match |
|---|---|---|---|---|
| Hueco (90217) | 6C5 Rompoy-Centro | 19.5 / 19.4 | 9 / 9 / 17 | **probable** (El Hueco is in the Centro; length matches) |
| Ferrocarril Minorista (90218) | 6C6 Rompoy-Ferrocarril | 18.4 / 22.7 | 9 / 9 / 17 | **provisional** (name matches, ~4 km longer now) |
| Villanueva (90219) | none | – / 19.3 | – | spatial-only. 6C4 Rompoy-Oriental (11.3 km) is too short to be a credible match. |

## Service hours: assumed 03:00–22:00

The 6C fichas say "3:00 to 2:00", which contradicts their own trip counts. Per
the project owner's decision, the feed uses **03:00–22:00**, marked
`HORARIO ASUMIDO` in `route_desc`. See [campovaldes.md](campovaldes.md) for the reasoning.

## Validation

gtfs-validator v8.0.1: **0 errors**.
