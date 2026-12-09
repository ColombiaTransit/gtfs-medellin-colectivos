# Copatra

Builder: `scripts/build_gtfs_arcgis.py data/copatra_route_mapping.yml` · Output: `gtfs-copatra.zip`

## Source

Sistema de Rutas **6A** is run jointly by SICO UT (Flota La V, Copatra, Flota La
Milagrosa, Cootranscataluña and Coopcerquin). Frequencies and hours come from
**Gaceta Oficial N°4327 (2015), Resolución 1047/2015**. The same 6A fichas also
appear in Res. 1046, 1048, 1049 and 1151. The values are taken from the
repository's visually verified register
[`data/resolutions/gaceta_4327_res_1047_visual_verified.csv`](../data/resolutions/gaceta_4327_res_1047_visual_verified.csv).

- These are **historical 2015 official values**. Whether they are still in force
  in 2026 has **not** been confirmed, and every `route_desc` says so.
- Only the "DÍA" interval is used, not HMD (peak). Festivo equals Domingo.
- Fichas that the register has put on hold (`hold_*`) are **not** used: 097,
  110 and 113M.
- Geometry and stops come from Medellín ArcGIS `VC_Transporte/6` + `/5`.

## Routes

| ArcGIS | Ficha | Weekday / Sat | Sun+hol | Interval day/Sat/Sun | Match |
|---|---|---|---|---|---|
| 112 Las Palmas (90195) | 112 | 05:30–21:00 | 09:00–19:30 | 10 / 10 / 19 | confirmed |


## Sistemas 6F and 6H (update December 2026)

Copatra also runs routes in **Sistema 6F** (convenio SITRANSCO with Cootranspinal
and Cootransmallat) and **Sistema 6H** (convenio Transporte Centro Oriental with
Cootransi and Cootransvi). **Gaceta Oficial 4323** (25 September 2015) holds
their fichas: Res. 896 + 1001/2015 (6F) and Res. 1003 + 1006/2015 (6H). Same
model as above: DÍA interval, HMD not modelled, Festivo = Sunday; historical
2015 values. For **6F** (90, 91) later acts exist (2017, 2018, 2021, 2023; see
[cootranspinal.md](cootranspinal.md)), so the values are probably out of date.
For **6H** (93, 95) later acts exist for Cootransi and Cootransvi (2017–2023), but
none was identified for Copatra's routes: current validity not confirmed.

| ArcGIS | Ficha | Weekday | Saturday | Sunday/holiday | DÍA interval wk/Sat/Sun (min) | Match |
|---|---|---|---|---|---|---|
| 90 (90242) | 90 Pinal Ladera | 03:45–22:00 | 04:00–21:30 | 05:00–21:00 | 8 / 12 / 21 | probable |
| 91 (90244) | 91 Llanadas | 03:35–22:00 | 03:55–20:00 | 04:10–21:30 | 14 / 13 / 25 | confirmed |
| 93 (90266) | 093 Caicedo La Toma | 03:45–22:00 | 04:00–22:00 | 05:00–21:00 | 30 / 30 / 64 | confirmed |
| 95 (90272) | 095 Villatina - Perlas | 03:58–21:50 | 04:30–21:50 | 05:00–21:00 | 8 / 10 / 19 | provisional |

Spatial-only: **91 Alcázares de Sucre (90243)**, no matching ficha (17 km in
ArcGIS against 6.8–12.2 km for the 91 fichas); **94 Santa Lucía**, kept unchanged
in 2015 and to be eliminated once the Ayacucho tram and its cables operate
(Res. 1003/2015); and the other 93/95 destination variants (Minorista,
95 Perlas), because a ficha is applied to one variant only.

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
