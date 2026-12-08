# Transporte Aranjuez Santa Cruz

Builder: `scripts/build_gtfs_arcgis.py data/aranjuez_route_mapping.yml` · Output: `gtfs-aranjuez.zip`

**7 routes** (all of this operator's routes in ArcGIS, sistema 6B), all with
frequency-based trips: 4 confirmed and 3 provisional. The feed has 454 stops and 42 trips.

## Data sources

| Source | What it gives us |
|---|---|
| Medellín ArcGIS `VC_Transporte/6` + `/5` | Current per-direction geometry and stops (`id_ruta` 90203–90211) |
| Gaceta Oficial N°4325, **Resolución 1160 de 2015** (permits of Transportes Aranjuez Santa Cruz S.A.), fichas técnicas on pp. 58–70 | Service hours **per day type**, trips per day and dispatch interval |

Sistema 6B is run by the union temporal **SISTEMA 6B UT** (Aranjuez Santa
Cruz, Combuses and Transconor). The same fichas are repeated under Res. 1161
(Combuses) and Res. 1162 (Transconor). Unlike system 6C, the 6B fichas give
**real hours** for weekdays, Saturdays and Sundays/holidays, so nothing is assumed.

## Matching

| ArcGIS | id_ruta | Ficha | Length Gaceta / ArcGIS (km) | Weekday hours | Sunday hours | Interval day/Sat/Sun (min) | Match |
|---|---|---|---|---|---|---|---|
| 22 Santa Cruz – Terminal | 90203 | 022 | 22.3 / 19.6 | 03:25–21:04 | 04:20–20:30 | 5 / 5 / 9 | confirmed |
| 23 Popular N° 1 | 90205 | 023 | 18.5 / 21.9 | 04:20–22:00 | 05:26–20:30 | 4 / 4 / 8 | confirmed |
| 24 Playón de los Comuneros | 90206 | 024 | 19.3 / 23.5 | 03:50–21:00 | 05:00–20:04 | 4 / 4 / 8 | confirmed |
| 24 Playón de los Comuneros – Oriental | 90207 | 024 | 19.3 / 22.7 | same | same | 4 / 4 / 8 | **provisional** |
| 041D Aranjuez anillo derecha | 90209 | 041A | 16.4 / 15.9 | 03:55–22:04 (Sat 04:00–22:00) | 04:40–21:40 | 6 / 6 / 11 | **provisional** |
| 041I Aranjuez anillo izquierda | 90210 | 041A | 16.4 / 15.3 | same | same | 6 / 6 / 11 | **provisional** |
| 42 Aranjuez intermedia | 90211 | 042 | 19.9 / 22.6 | 04:30–21:50 | 05:00–21:00 | 6 / 5 / 10 | confirmed |

- **"Confirmed"** means the same code and name, with a length difference of at
  most about 20%. The ArcGIS geometry is trusted, per project policy.
- **Variants:** in 2015 there was one ficha for 024 and one for the 041A ring.
  ArcGIS now has two variants of each. The ficha is applied to **each** variant,
  the same approach as Tax Maya C23i Izquierda/Derecha. This may overstate the
  service, which `route_desc` says (PROVISIONAL).
- Not used: ficha 002 Santa Rita – Zamora (no ArcGIS route for this operator)
  and 006 La Francia (Transconor in ArcGIS, see [transconor.md](transconor.md)).
- Only the "DÍA" interval is used, not HMD (peak). Festivo equals Domingo.
- The stop layer also spells this operator with a trailing space. The builder strips whitespace.

## Validation

gtfs-validator v8.0.1: **0 errors**. One warning, `stop_too_far_from_shape`:
on route 22, Origen-Destino, `CL 45 x CR 53` lies 303 m from the line. The
stop is kept in the feed.
