# Conducciones América

Builder: `scripts/build_gtfs_arcgis.py data/conduccionesamerica_route_mapping.yml` · Output: `gtfs-conduccionesamerica.zip`

**16 routes** in ArcGIS: **6 with frequency-based trips** from the 2015 fichas
(historical values), 10 spatial-only. The feed has 36 trips and 36 frequency
windows.

## Sources and decisions

- **Source: Gaceta 4325 (2015), Res. 1154/2015, sistema 8A.** Each ficha gives one
  service window for every day type and a DÍA dispatch interval for weekday,
  Saturday and Sunday/holiday. The peak (HMD) is not modelled, and holidays count
  as Sunday. Values come from `data/resolutions/gaceta_4325_visual_verified.csv`.
- **Historical values, applied on explicit request (9 Dec 2026).**
  Res. 201850015842/2018 set this operator's operating conditions again for all
  its routes, and Res. 201950052919/2019 changed 202, 220, 223 and 240. Neither
  text is online (see below). Res. 202150006316/2021 (route changes to 201i,
  221i and 223) and Res. 202350001335/2023 (stops on 202i) do not change
  headways. Every `route_desc` says the 2015 values are probably out of date.
- **201** has two ArcGIS records (90292 and 90293). The ficha is applied to 90292
  only, because applying it to both would double the legal frequency.
- **221A and 222 are provisional.** Their 2015 fichas are feeder routes
  (alimentadoras 221 AL2 and 222 AL3); in ArcGIS both run to the centre.
  **202** (2015: feeder 202 AL1) is not applied.

### Later acts checked (9 December 2026)

Conducciones América appears in only two current acts, both for **joint routes
already built in other feeds**:

| Act | Route | Built in |
|---|---|---|
| Res. 202550051387/2025 (Gaceta 5627) | 302 Circular Izquierda (with Poblado Laureles and La Mayoritaria) | `gtfs-pobladolaureles` |
| Res. 202650039611/2026 (Gaceta 5830) | 229i Barrio Nuevo (with Tax Maya and Metrosán) | `gtfs-metrosan` |

No act was found for the operator's **own 16 routes**:

- The Gaceta historic archive (to 28 Aug 2026) was searched for "Conducciones",
  "8A", "San Javier", "Floresta", "Corazón" and "reestructuran oficiosamente".
  The only 8A restructuring is Res. 202650051889/2026, which is for Poblado
  Laureles only.
- The new Gaceta portal (`/gacetas/consulta-publica`, Gacetas 5915–6002, from 28
  Aug 2026) was scanned act by act. It has no route restructuring.

The 2015 fichas were therefore applied as historical values (above). The 2018 and
2019 acts belong in a derecho de petición.

## Routes

| ArcGIS | Source | Hours and interval values (raw) | Match |
|---|---|---|---|
| 200 Barrio Cristóbal-Oriental (90291) | – | – | spatial-only |
| 201 Éxito Corazón (90292) | Gaceta 4325 p.180, 201 Éxito Corazón | 05:00–22:00, DÍA 8/8/15 | probable |
| 201 Éxito Corazón (90293) | – (second 201 record) | – | spatial-only |
| 201B Corazón-Plaza Minorista (90294) | – | – | spatial-only |
| 201i Los Tanques-El Volcán-El Corazón-San Javier (90296) | Gaceta 4325 p.182, 201-i | 04:00–23:00, DÍA 3/3/5 | confirmed |
| 202 Santa Mónica-Oriental (90297) | – | – | spatial-only |
| 202i El Morro-Travesías-Corazón-Santa Lucía (90298) | Gaceta 4325 p.184, 202-i | 04:00–23:00, DÍA 8/8/15 | confirmed |
| 203 Belencito Belencito-Corazón-Oriental (90299) | – | – | spatial-only |
| 203 Corazón Corazón-Oriental (90300) | – | – | spatial-only |
| 220 San Javier-Eduardo Santos-Oriental (90301) | – | – | spatial-only |
| 221A San Javier Derecho-La Caseta-Oriental (90302) | Gaceta 4325 p.158, 221 AL2 (feeder) | 03:30–23:00, DÍA 8/8/15 | provisional |
| 221B San Javier Derecho-Cuatro Esquinas-Oriental (90303) | – | – | spatial-only |
| 221i Villa Laura-San Javier (90304) | Gaceta 4325 p.186, 221-i | 04:00–23:00, DÍA 8/8/15 | confirmed |
| 222 San Javier Niza - Oriental (90305) | Gaceta 4325 p.160, 222 AL3 (feeder) | 03:30–23:00, DÍA 8/8/15 | provisional |
| 223 San Javier La Loma-Minorista (90306) | – | – | spatial-only |
| 240 Floresta Estadio-Oriental (90317) | – | – | spatial-only |

Match levels: **confirmed** means the same code and name. **probable** means a
renumbered code with a matching title. **provisional** means a variant, a name or
family match only, or a non-resolution source. `route_desc` in `routes.txt`
carries the same caveat. The 2025 period model and the "DÍA" rule for 2015 are
described in [castilla.md](castilla.md) and [campovaldes.md](campovaldes.md).

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
