# Cootransmallat

Builder: `scripts/build_gtfs_cootransmallat.py` · Output: `gtfs-cootransmallat.zip`

**2 GTFS routes (105 and 106)** built from 7 ArcGIS `id_ruta` trip patterns,
with 142 stops and 14 trips. This follows how the operator itself describes its
network on cootransmallat.com: two routes whose destination changes with the
time of day.

## Data sources

| Source | What it gives us |
|---|---|
| Medellín ArcGIS `VC_Transporte/6` + `/5` (sistema 6F) | Geometry and stops for each pattern |
| cootransmallat.com | Destinations, service hours (04:00–23:30) and the destination change at 18:00 (Minorista → Bolivia) |
| — | **No frequency anywhere.** The operator is not in Gaceta 4325 (it is system 6F, not 8A). |

## Trip patterns

| Route | Pattern | id_ruta | Time window | Geometry |
|---|---|---|---|---|
| 105 | Centro – Maturín (via Golondrinas) | 90247 | all day | confirmed (shared endpoint CR 43B 44-27) |
| 105 | Centro – Maturín (via El Faro) | 90252 | all day | confirmed |
| 105 | Minorista (via Golondrinas) | 90249 | daytime, until 18:00 | confirmed (shared endpoint CR 56C 55-76) |
| 105 | Bolivia (night) | 90251 | from 18:00 | moderate ("horario nocturno") |
| 105 | Horario Especial | 90250 | special | real geometry, destination not confirmed |
| 106 | Centro – Maturín (via Tres Esquinas) | 90254 | all day | confirmed |
| 106 | Minorista (via Tres Esquinas) | 90255 | daytime | confirmed |

Route 106 has **no** Bolivia/night variant. The operator's map shows one only
for 105, and ArcGIS has no such `id_ruta` either.

## ⚠️ Assumed frequency

Every pattern runs **every 15 minutes**. That interval is an **assumption**
made at the project owner's request, not a sourced value. The builder logs it
and the docs and YAML mark it. Replace it as soon as a real dispatch interval
is found.

## Validation

gtfs-validator v8.0.1: **0 errors** (rebuilt on `raw/medellin_raw` from 2026-12-06).
