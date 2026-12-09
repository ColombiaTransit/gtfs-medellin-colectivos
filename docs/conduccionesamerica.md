# Conducciones América

Builder: `scripts/build_gtfs_arcgis.py data/conduccionesamerica_route_mapping.yml` · Output: `gtfs-conduccionesamerica.zip`

**16 routes** in ArcGIS: **0 with frequency-based trips**, 16 spatial-only.

## Sources and decisions

```
Conducciones América - all 16 ArcGIS routes spatial-only
Build: python scripts/build_gtfs_arcgis.py data/conduccionesamerica_route_mapping.yml
The register (medellin_252_schedule_consolidated_2026-11-19.csv) marks every 2015
Gaceta 4325 (8A) match for this operator - 201, 201i, 202i, 221A, 221i, 222 - as
LATER_OPERATING_ACT_REVIEW_REQUIRED, and the other routes only have Moovit data
(not used) or nothing. 240 AL1 Floresta Calasanz (Gaceta 4326) is not linked to an
ArcGIS route. So: stops + shapes only, until the later acts are checked.
```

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

The 16 routes stay spatial-only. The next step is a derecho de petición, or the
2015 fichas (Gaceta 4325) if their use as historical values is wanted.

## Routes

| ArcGIS | Source | Hours and interval values (raw) | Match |
|---|---|---|---|
| 200 Barrio Cristóbal-Oriental (90291) | – | – | spatial-only |
| 201 Éxito Corazón (90292) | – | – | spatial-only |
| 201 Éxito Corazón (90293) | – | – | spatial-only |
| 201B Corazón-Plaza Minorista (90294) | – | – | spatial-only |
| 201i Los Tanques-El Volcán-El Corazón-San Javier (90296) | – | – | spatial-only |
| 202 Santa Mónica-Oriental (90297) | – | – | spatial-only |
| 202i El Morro-Travesías-Corazón-Santa Lucía (90298) | – | – | spatial-only |
| 203 Belencito Belencito-Corazón-Oriental (90299) | – | – | spatial-only |
| 203 Corazón Corazón-Oriental (90300) | – | – | spatial-only |
| 220 San Javier-Eduardo Santos-Oriental (90301) | – | – | spatial-only |
| 221A San Javier Derecho-La Caseta-Oriental (90302) | – | – | spatial-only |
| 221B San Javier Derecho-Cuatro Esquinas-Oriental (90303) | – | – | spatial-only |
| 221i Villa Laura-San Javier (90304) | – | – | spatial-only |
| 222 San Javier Niza - Oriental (90305) | – | – | spatial-only |
| 223 San Javier La Loma-Minorista (90306) | – | – | spatial-only |
| 240 Floresta Estadio-Oriental (90317) | – | – | spatial-only |

Match levels: **confirmed** means the same code and name. **probable** means a
renumbered code with a matching title. **provisional** means a variant, a name or
family match only, or a non-resolution source. `route_desc` in `routes.txt`
carries the same caveat. The 2025 period model and the "DÍA" rule for 2015 are
described in [castilla.md](castilla.md) and [campovaldes.md](campovaldes.md).

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
