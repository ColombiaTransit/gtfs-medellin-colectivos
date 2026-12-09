# SAO6

Builder: `scripts/build_gtfs.py` (shared with MDO) · Output:
`gtfs-medellin-colectivos.zip`

**32/32 routes with real geometry. Frequencies are the official AMVA
maximum intervals for feeder services, not a per-route timetable.**
No per-route schedule is published anywhere: under the SITVA parameters
the Metro builds its own Programa de Servicios de Operación (PSO) and only
sends it to the AMVA "para su conocimiento".

## Frequencies: AMVA Res. MO-249/2017

Res. Metropolitana MO-249/2017 (Gaceta Oficial 4432, pp. 42-71) replaces the
"Condiciones operativas" of Res. 918/2011, 348/2012, 1892/2013, 772/2015 and
909/2016. Maximum interval for an "Alimentador" (p. 52), minutes:

| Day type | Morning (until 06:00) | Peak 06-08 | Valley 08-16 | Peak 16-20 | Night (from 20:00) |
|---|---|---|---|---|---|
| Weekday | 30 | 6 | 10 | 6 | 30 |
| Saturday | 30 | 6 | 12 | 6 | 30 |
| Sunday/holiday | 30 | – | 12 (06-20) | – | 30 |

Period clock times come from the same act's indicator notes (p. 70). The
feed uses these maxima as headways in `frequencies.txt` (explicit
`windows` per day type in `data/operators.yml`). They are an upper bound,
not observed service.

**Service span (assumed):** the act sets no first/last departure. The Metro
states that the feeders run on Metro hours, so Mon-Sat 04:30-23:00 and
Sun/holiday 05:00-22:00. Exception: C6-010 Mon-Sat 04:00-23:30 (Alcaldía de
Medellín, Nov 2024). Marked in every `route_desc`.

Older acts: Res. 918/2011 and 348/2012 had min/max bands (feeder max 30 /
6 / 15 / 30 / 30) and a fleet estimate for cuenca 6 (79 M + 89 MP), but no
per-route data. 348/2012 Annex 1 lists the 2012 feeder codes (NO-5xx,
C000x, 0xxi), predating the C6-xxx numbering.

Per-route timetables would need a derecho de petición to Metro de Medellín
for the PSO.

This operator's full decision history lives in the **root `README.md`**,
item 8 — this file is a short pointer, not a duplicate.

## Summary

- Route/stop geometry: real, from the same `Rutas Alimentadoras` /
  `Paradas Alimentadoras` ArcGIS layers used for MDO.
- **SAO6 is a JavaScript single-page app** — its route/timetable pages
  don't return usable HTML to a plain HTTP fetch, unlike Sotrames or
  MDO's plain WordPress site. No browser-automation scrape has been
  built for it.
- Checked an individual route page directly
  (`sao6.com.co/rutas/santa-rita-estacion-acevedo`) — it only has a
  "Mapa del Recorrido" tab (Google MyMaps embed) and a "Video del
  Trayecto" tab, plus a one-sentence description. **No headway/timetable
  data exists on the site at all**, confirmed by checking, not assumed.
- Route codes (resolved Dec 2026 from the ArcGIS `linea` field): C6-014A
  Villa Hermosa – Prado (added to ArcGIS later, now in the feed), C6-015A
  Villa de Guadalupe – Estación Hospital, C6-016A Granizal – Estación
  Hospital. SAO6's site and the Metro's list number some of these
  differently; the feed follows ArcGIS, the join key for geometry.

## Known gaps / next steps
- Per-route schedules: request the Metro's PSO (derecho de petición);
  SAO6's website has no timetables.
- Service span per route is assumed (Metro hours) except C6-010.
