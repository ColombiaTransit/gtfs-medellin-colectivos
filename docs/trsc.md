# TRSC (Transportes Rápido San Cristóbal)

Builder: `scripts/build_gtfs_trsc.py` · Output: `gtfs-trsc.zip`

**17 routes, 818 stops, 386 trips** (10 routes with trips) (4 ArcGIS routes eliminated by Res 202550079865/2025 are excluded), zero validator errors, built entirely
from Medellín's official ArcGIS transport layers plus transcribed schedule
photos — no usable KML/My Maps source exists for this operator.

## Data sources

| Source | What it gives us | Where |
|---|---|---|
| Medellín ArcGIS transport layers (`VC_Transporte`) | Current official route geometry (per-direction) + stops (per-direction) for all 21 real routes | `scripts/download_medellin_transporte_layers.py`, `raw/medellin_raw/` |
| `trscsas.com/rutas/`, `/horarios/` (read in a browser) | Route names, map ids, schedule images | `data/trsc_kml_mids.yml`, `data/trsc_schedule_photos.json`; KML via `scripts/fetch_trsc_kml.py` (google.com only). The old scrapers of trscsas.com (`robots.txt` disallows automated access) were removed on 9 Dec 2026 (in git history) |
| Route mapping decisions | Which website route matches which real ArcGIS `id_ruta`, confidence per match | `data/trsc_route_mapping.yml` |
| Transcribed schedule photos | Real departure times, manually transcribed from horarios-page images where feasible | `data/trsc_schedule_photos.json` |

## Key structural facts (confirmed against real data, not assumed)

- Each real route has exactly 2 directional records (`Origen-Destino` /
  `Destino-Origen`), each with genuinely different geometry — not a
  reversed copy.
- Stops are also split by direction, and `nro_parada` restarts at 1 per
  direction, not counted once per route.
- Geometry coordinates are in EPSG:9377 (meters), transformed to
  EPSG:4326 via `pyproj`. Validated independently: the transformed route
  start for `id_ruta=90093` landed within ~5m of that route's own real
  stop #1 — cross-confirmed against a different layer, not just "ran
  without error."
- The Paradas layer used (`vc_transporte_parada`, layer 5) matched
  42/42 TRSC routes, vs. 34/42 for the older `VM_Movilidad` layer —
  confirmed the richer of the two. Its `nombre` field is ~0.03%
  populated citywide (unusable) — real street `direccion` is used as
  `stop_name` instead.
- The two "Rutas de transporte publico" ArcGIS layers
  (`VC_Transporte/6` and `VM_Movilidad/2`) are confirmed
  byte-for-byte identical — only one is used.

## What's provisional

Several routes' identity and/or schedule-photo assignment rest on
shared-name assumptions, geographic plausibility, or visual map
comparison, not independent confirmation — full detail per route in
`data/trsc_route_mapping.yml`. The build writes
`PROVISIONAL_DATA_WARNING.txt` alongside the feed listing exactly which
routes carry that caveat, rather than embedding it silently in the GTFS
files themselves.

Notable individual resolutions:
- `90086` "Palmitas-Centro" — not on the website at all; its
  "255 PALMITAS" photo is no longer used (255P was replaced in 2025).
- `90372`/`90373` "Metrocable La Aurora Estación Estadio" — also not on
  the website, resolved via ArcGIS + an "A.E. AURORA ESTADIO" photo
  column.
- `90092`/`90093` — both share one real Google My Maps ("Ruta 255 A
  Moravia"), confirmed by visual map comparison, not text matching alone.

## Res 202550079865/2025 (Gaceta 5671, 26 Sept 2025)

The Secretaría de Movilidad restructured **all** TRSC services ex officio:
new routes, hours per day type, maximum dispatch intervals instead of
fixed frequencies, 87-103 vehicles, and new codes (GTPC 23701-23728,
user codes 255-1 ... 255-9, 255-1i ... 255-6i, 255-1v ... 255-8v,
256-1 ... 256-10, 256-1v). Article 10 repeals Res 173/2017 and later
acts; the text also states that Res 1165/2015 (system 2A) and 1167/2015
(TRSC) had already been repealed by Res 173/2017, so 2015 fichas are no
fallback for TRSC.

- **Eliminated** (considerando 2): 255V4 Las Playas (`90347`), 255V3
  Izquierda Boquerón (`90091`), 255V3 Horario Especial-Centro (`90353`),
  255i El Llano (`90351`). Excluded from the feed.
- **Palmitas**: 255P and the old veredales are replaced by 256-1 ... 256-8
  (fixed departures in Art. 3). 256-9, 256-10 and 256-1v were authorised
  as a 6-month pilot (parágrafo transitorio); considerando 1.6 calls the
  whole Palmitas redesign a pilot. What applies after the pilot is not in
  this act.
- **Geometry**: routes follow the "planos anexos" and the district GIS.
  The ArcGIS layer (fecha_actualizacion 2025-08-14) predates the act and
  still uses the old codes, so the link is by name, terminus and length.

Crosswalk with GTPC, legal code, ArcGIS `id_ruta`, operator photo, match
confidence and photo-vs-2025 QA:
`data/resolutions/trsc_2025_legal_to_arcgis_crosswalk.csv`.

### What the feed uses now

| ArcGIS | Legal code | Match | Trips |
|---|---|---|---|
| 90083 255 Doña María | 255-1 | probable | legal max intervals: Mon-Fri 08:00-19:40 every 12, Sat 16, no Sunday |
| 90092 255A El Tirol | 255-5 | strong (34.6 km = 34.6 km) | Mon-Fri 05:00-19:40 every 60, Sat 25, no Sunday |
| 90372 255iD Estadio | 255-6i | strong | 04:20-19:45 every 25 (Sun 30) |
| 90087 255V1 El Llano | 255-1v | strong | 05:45-19:20 every 25 (Sun 30) |
| 90088 255V1D El Llano-Centro | 255-5v | strong | photo `255_LLANO`, Mon-Sat only: 10 departures from 04:20 = legal 10 services from 04:20 |
| 90093 255A Moravia | 255-7 or 255-8 | weak | photo `255_A_MORAVIA` unchanged (consistent with the 2025 maxima) |
| 90082 255D | 255-9 | medium | photo `255_D_DIRECTO` unchanged, **flagged**: peak gaps 9-12 min exceed the legal 6, and its first 26 departures equal `255_ROBLEMAR` |
| 90373 255i Estadio | 255-5i | medium | 04:15-20:00 every 30 (Sat 25, Sun 30); operator column V.E. VIADUCTO ESTADIO names the same connection |
| 90085 255iD La Aurora | 255-2i | medium | 08:00-15:00 every 30 (Sat 25, Sun 30); operator column PARQUE METRO PAJARITO (07:56-14:28) fits this window |
| 90084 255i Aurora-Cárcel | 255-1i | strong | photo `CARCEL_COLUMN`, Mon-Fri only: 29 departures 05:40-20:30 (the act has no daytime interval) |

Frequencies are the legal *maximum* intervals (PVE before 04:30 and after
20:30, PVM in between; peak not modelled), not observed headways.
Legal veredal counts without times (255-6v, 255-7v, 255-8v, 255-2v-4v)
get no trips. 255-1i has a legal PVM of 0, so no daytime interval; it uses
the operator's Cárcel column instead (see below). Where a route has both a
legal schedule and a photo, only the legal schedule is built.

### Photo QA against the act

- `255_COMBINADO` (19:12-22:00, max gap 20) matches **255-3** Combinado
  (19:00-23:00, PVE 20), not the Palmitas veredas it was attached to.
- `HUECO_PAJARITO` (03:45-19:00) matches **255-4** Nuevo Occidente /
  Pajarito exactly, not `90085` (likely 255-2i, 08:00-15:00).
- `255_ROBLEMAR` (03:45-08:00) matches **255-2** San Cristóbal / Roblemar
  (03:30-08:45).
- `255_LLANO` moved from 90087/90351 to 90088 (see table).
- `255_PALMITAS` and `PARTIDAS` match none of the 256 departure lists:
  pre-2025.

255-2, 255-3 and 255-4 have photos but no ArcGIS record of their own. 255-2
and 255-3 are now built from the operator's maps (next section); 255-4 is not.

## Legal routes without ArcGIS record: operator maps (9 Dec 2026)

`/rutas/` embeds 25 Google My Maps. Their ids are in `data/trsc_kml_mids.yml`,
and `scripts/fetch_trsc_kml.py` (workflow `fetch-trsc-kml.yml`, google.com only)
stores the KML in `data/trsc_kml/`. **The act's route lengths equal the KML line
lengths** (to 0.1 km), so several legal routes can be matched one to one:

| Legal route | Operator map | KML / legal km | Built (`trsc_kml_<code>`) |
|---|---|---|---|
| 255-2 San Cristóbal / Roblemar | Itinerario 255 Doña Maria (Roblemar) | 24.9 / 24.9 | Mon–Fri 03:30–08:45 every 15, Sat every 20, no Sunday |
| 255-3 Doña María Combinado | Itinerario 255 Doña Maria (Combinado), 2nd line | 30.7 / 30.7 | Mon–Fri 19:00–23:00 every 20 (only PVE given), Sat 25, Sun 04:00–22:30 every 30 |
| 255-3i Regina / La Aurora | Itinerario 255iD … La Aurora – Regina | 8.3 / 8.34 | 08:00–23:15 every 15/20/25 (only PVM given) |
| 255-4i Regina / Roblemar / La Aurora | Itinerario 255iD … La Aurora – Roblemar | 9.2 / 9.16 | 04:00–08:30 every 25/25/30 |

The same check confirms 255-2i: the map "Ruta 255iD Metrocable La Aurora –
Pajarito" is 15.6 km against 15.67 legal (ArcGIS 90085: 19.5 km).

- `scripts/add_trsc_kml_routes.py` adds these routes to `gtfs-trsc.zip`
  (config `data/trsc_kml_routes.yml`). They are not in
  `data/coverage/route_coverage.csv`, which lists ArcGIS routes only.
- **Shape**: the KML line, one trip pattern per route (the maps draw each
  itinerary as one line, out and back).
- **Stops**: the maps have no stops. ArcGIS paraderos (any operator) within 15 m
  of the line are used, ordered along it, at least 60 m apart. Their ids are
  `par_<id_paradero>`, so the merged feed shares them. Neither the paradero
  `orientacion` field nor the side of the line tells which side of the street a
  stop serves, so where the route uses a street in both directions a stop may be
  on the wrong side.
- **Times**: 18 km/h along the line. Frequencies are the legal maximum
  intervals, as for the other TRSC routes.
- **Not built**: 255-4 Nuevo Occidente / Pajarito (33.4 km): no map has that
  length. 255-2v/3v/4v: the act gives only service counts, no intervals (255-3v
  Naranjal would match "Itinerario 255V1 (Llano Naranjal)", 8.1 / 8.08 km).

### Combined spreadsheet read on 9 Dec 2026

The five-column spreadsheet on `/horarios/` (WhatsApp image of 5 Apr 2024) was
read directly from the original file:

- **A.E. AURORA ESTADIO** (27 departures, 04:30–07:15 and 15:00–19:20) and
  **V.E. VIADUCTO ESTADIO** (25 departures, 04:20–07:20 and 14:40–19:40): peak
  hours only. They support 90372 (255-6i) and 90373 (255-5i). The 2025 act,
  which is newer, gives the frequencies.
- **CÁRCEL**: 29 windows of 8–15 min ("5:40 - 5:48" … "20:30 - 20:45"). The
  start of each window is used as the departure time for 90084, Monday–Friday.
- **PARQUE METRO PAJARITO**: 8 windows from 07:56 to 14:28. These fit legal
  255-2i (08:00–15:00), which is why 90085 now gets 255-2i.
- **REGINA**: continuous 8–15 min slots from 04:00 to 23:00. There is no ArcGIS
  route for it, so it is not transcribed.
- `COLORED_GRID_CARCEL` (the image captioned "Cárcel") is not a departure list:
  6×18 times without am/pm, out of order within columns, with unexplained red
  cells. It looks like a vehicle rotation and is not used.

## Trips are only built where a schedule was actually transcribed

`trips.txt`/`stop_times.txt` exist only for routes whose assigned
schedule photo has `"transcribed": true` in
`data/trsc_schedule_photos.json`. Several routes have a photo assigned
that was deliberately left untranscribed — `COLORED_GRID_CARCEL` and
`VEH_GRID` — complex multi-column images where
reconstructing exact values from memory carried real error risk. Those
routes, and any with no schedule photo at all, get real
`stops.txt`/`shapes.txt` geometry but no trips — spatial data only, the
same "don't fabricate a schedule" policy used throughout this project
(e.g. Coonatra's Floresta-San Juan).

**Direction-symmetry assumption**: transcribed photos give one departure-
time list each, not one per direction — applied to both directions
equally, a simplification not independently confirmed per direction.

## Known gaps / next steps
- New legal routes without ArcGIS geometry still missing: 255-4, 255-8,
  255-2v-4v, most 256-x (255-2, 255-3, 255-3i and 255-4i now come from the
  operator maps). Needs the planos anexos or a
  newer ArcGIS export.
- Weak/medium links (90081, 90082, 90085, 90093, 90373, Palmitas) need
  map comparison against the planos anexos.
- `VEH_GRID` is still untranscribed. The older transcriptions (255_ROBLEMAR,
  HUECO_PAJARITO and others) were never checked against the original images.
- The operator maps could also be compared with the ArcGIS routes whose legal
  match is weak or medium (e.g. 255A 90093 → 255-7 26.2 km or 255-8 33.8 km;
  the map "Ruta 255 A Moravia" is 30.1 km).
- Status of the Palmitas routes after the 6-month pilot is unknown.
