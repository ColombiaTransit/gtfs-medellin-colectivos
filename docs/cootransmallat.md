# Cootransmallat

Builder: `scripts/build_gtfs_cootransmallat.py` · Output: `gtfs-cootransmallat.zip`

**2 GTFS routes (105 and 106)** built from 8 ArcGIS `id_ruta` trip patterns,
with 158 stops and 40 trips. This follows how the operator presents its network
on cootransmallat.com: two routes whose destination changes with the time of day.
**5 patterns have frequency-based trips** from the official 2015 fichas; 3 are
spatial-only (stops and shape, no trips).

## Source

**Gaceta Oficial 4323** (25 September 2015): Res. 896/2015 restructures Sistema 6F
and holds the fichas técnicas for 105 and 106 (pp. 29–39); Res. 897/2015 sets
Cootransmallat's permits. 6F is run by the convenio SITRANSCO (Cootranspinal,
Cootransmallat, Copatra). The DÍA interval is used, the peak (HMD) interval is
not modelled, and Festivo = Sunday. Classified as `official_2015`.

- These are **historical 2015 official values** and **probably out of date**: Sistema 6F was amended later (Res. 201750005329/2017, 202150041167/2021, 202350086596/2023 and others, per the Secretaría's management report; texts not retrieved). The `route_desc` says so.
- The fichas **conflict with the operator website** (04:00–23:30 every day,
  Minorista until 18:00 and Bolivia after that). The official ficha is used and
  the conflict is noted in `route_desc`.
- The **assumed 15-minute headway** used before has been removed.

## Trip patterns

| Route | Pattern (ArcGIS) | Ficha | Weekday | Saturday | Sunday/holiday | DÍA interval wk/Sat/Sun |
|---|---|---|---|---|---|---|
| 105 | Golondrinas → Centro (90247) | 105 Golondrinas, 9.7 km | 04:00–00:00 (Fri 04:00–02:00) | 04:00–02:00 | 04:30–00:00 | 10 / 10 / 13 |
| 105 | El Faro → Centro (90252) | 105 El Faro, 11.8 km | 04:00–00:00 | 04:00–02:00 | 04:30–00:00 | 13 / 13 / 24 |
| 105 | Golondrinas → Minorista (90249) | 105 Golondrinas - Minorista, 13.2 km | 03:30–06:30 and 15:30–17:00 | 03:30–09:00 | 03:30–09:00 | 65 / 42 / 39 |
| 106 | Tres Esquinas → Centro (90254) | 106 Tres Esquinas, 9 km | 04:00–00:00 | 04:00–02:00 | 04:30–00:00 | 4 / 4 / 7 |
| 106 | Tres Esquinas → Minorista (90255) | 106 Tres Esquinas - Minorista, 12.6 km | 03:30–06:30 and 15:30–17:00 | 03:30–09:00 | 03:30–09:00 | 65 / 42 / 39 |

All five matches are **confirmed** (same code and name). Only the 105
Golondrinas ficha gives separate Monday–Thursday and Friday–Saturday hours, so
the feed has four services: `LunJue`, `Viernes`, `Sabado` and `Domingo`.

The Minorista DÍA interval (65 / 42 / 39 min) is used as published, although
the ficha's trip counts (17 / 26 / 26 per day) imply denser service inside its
short windows.

## Spatial-only and not built

- **105 Golondrinas horario nocturno (90251, Bolivia), 105 Golondrinas horario
  especial (90250) and 106 Tres Esquinas - Minorista horario especial (90256):**
  no ficha; stops and shape only.
- **105 Villa Mercedes** (ficha 11.05 km, same values as El Faro): no ArcGIS
  geometry, so not built.

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
