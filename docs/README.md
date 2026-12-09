# Per-operator documentation

One file per operator this project builds a GTFS(-Flex) feed for — real
data sources, what's confirmed vs. provisional, and known gaps. The root
`README.md` gives the repository overview and, below it, the original feeder
pipeline's full decision log (MDO/SAO6);
[`mdo.md`](mdo.md) and [`sao6.md`](sao6.md) here are short pointers into
it rather than duplicates.

| Operator | Feed type | Status |
|---|---|---|
| [MDO](mdo.md) | Regular GTFS | 15/15 routes with real schedule data |
| [SAO6](sao6.md) | Regular GTFS | 32 routes; AMVA Res. MO-249/2017 feeder maximum intervals, service span assumed (Metro hours) |
| [Sotrames](sotrames.md) | GTFS-Flex | 34 routes, real zone-level schedule |
| [Coonatra](coonatra.md) | Regular GTFS | 17 routes, mix of literal-time/frequency-based/spatial-only; built from the committed scrape snapshot `data/coonatra/` (merged feed: 13 routes, without Flex and circulares 300/301/303) |
| [TRSC](trsc.md) | Regular GTFS | 17 ArcGIS routes (10 with trips, 4 eliminated excluded) + 4 legal routes from operator maps (255-2, 255-3, 255-3i, 255-4i) |
| [Tax Maya](taxmaya.md) | Regular GTFS | 11 routes, all frequency-based (195ii corrected to 14/14/26 min, Dec 2026) |
| [Metrosán](metrosan.md) | Regular GTFS | 11 routes, all frequency-based: 8 from 2025 act, 229i from 2026 act, 2 from Gaceta 4325 |
| [Transacoop](transacoop.md) | Regular GTFS | 9 routes, 8 frequency-based (provisional number-order match), 1 spatial-only |
| [Transporte Medellín Castilla](castilla.md) | Regular GTFS | 34 ArcGIS routes, 4 eliminated by the 2025 act; 30 built: 13 frequency-based from Res. 202550076162 (2 provisional 254 integradas), 17 spatial-only |
| [Expreso Campo Valdés](campovaldes.md) | Regular GTFS | 7 routes, 5 frequency-based from Gaceta (2 provisional), 2 spatial-only; hours assumed 03:00–22:00 (marked) |
| [Transporte Aranjuez Santa Cruz](aranjuez.md) | Regular GTFS | 7 routes, Res. 202650052363/2026 (system 6B) maximum intervals (2 provisional) |
| [Autocol](autocol.md) | Regular GTFS | 3 routes, 2 frequency-based (1 probable, 1 provisional), 1 spatial-only; hours assumed 03:00–22:00 |
| [Transconor](transconor.md) | Regular GTFS | 1 route, Res. 202650052363/2026 (system 6B) maximum intervals |
| [Autobuses El Poblado Laureles](pobladolaureles.md) | Regular GTFS | 8 ArcGIS routes, all with official maximum intervals (Res. 202650051889/2026; 302 Res. 202550051387/2025), plus 20 El Poblado routes (130 series) from the operator website, 17 with 2015-ficha frequencies (Res. 2601/2015) |
| [Circular 303](circular303.md) | Regular GTFS | 1 route (joint Santra, Cootrabel, Coonatra, Sotrames), Res. 202550051386/2025 maximum intervals |
| [Coonatra Circulares 300/301](coonatra_circulares.md) | Regular GTFS | 2 routes, 2015 fichas (Gaceta 4317, Res. 539/2015) |
| [Santra](santra.md) | Regular GTFS | 2 routes (315/316), 2015 fichas (Gaceta 4317, Res. 666/2015) |
| [Cootransmallat](cootransmallat.md) | Regular GTFS | 2 routes / 8 trip patterns, 5 frequency-based from 2015 6F fichas (Gaceta 4323, Res. 896/2015), 3 spatial-only |
| [Coopcerquin](coopcerquin.md) | Regular GTFS | 2 routes, 1 frequency-based (Gaceta 4327, 6A), 1 spatial-only |
| [Cootranscataluña](cootranscataluna.md) | Regular GTFS | 3 routes, 2 frequency-based (Gaceta 4327, 6A), 1 spatial-only |
| [Copatra](copatra.md) | Regular GTFS | 12 routes, 5 frequency-based (112 from 6A; 90, 91, 93, 95 from 2015 6F/6H fichas, Gaceta 4323), 7 spatial-only |
| [Flota la Milagrosa](milagrosa.md) | Regular GTFS | 7 routes, 5 frequency-based (2 provisional variants + 1 ambiguous title), 2 spatial-only (register holds) |
| [Flota la V](flotalav.md) | Regular GTFS | 5 routes, 1 frequency-based (097: hours from operator Instagram 2024, interval 2015 ficha), 4 spatial-only |
| [Palenque Robledal](palenque.md) | Regular GTFS | 22 routes, 16 frequency-based from 2025 act (Res. 202550088689; matches probable/provisional), 6 spatial-only |
| [Invetrans](invetrans.md) | Regular GTFS | 2 routes, 2 frequency-based, 0 spatial-only |
| [Coinvetrans](coinvetrans.md) | Regular GTFS | 4 routes, 4 frequency-based, 0 spatial-only |
| [Combuses](combuses.md) | Regular GTFS | 2 routes, 1 frequency-based, 1 spatial-only |
| [Cootransblan](cootransblan.md) | Regular GTFS | 5 routes, 4 frequency-based, 1 spatial-only |
| [Flota Nueva Villa](flotanuevavilla.md) | Regular GTFS | 7 routes, 2 frequency-based, 5 spatial-only |
| [Cootracovi](cootracovi.md) | Regular GTFS | 3 routes, 1 frequency-based, 2 spatial-only |
| [Conducciones América](conduccionesamerica.md) | Regular GTFS | 16 routes, 6 frequency-based (2015 fichas, historical), 10 spatial-only |
| [Cootrabel](cootrabel.md) | Regular GTFS | 2 routes, 1 frequency-based, 1 spatial-only |
| [Coopetransa / Coopeurbanos](coopetransa.md) | Regular GTFS | 3 routes, 2 frequency-based (069, 57; intervals derived from the counts in Res. 202650052364/2026, Gaceta 5871), 1 spatial-only |
| [Cootranspinal](cootranspinal.md) | Regular GTFS | 3 routes, 2 frequency-based (87, 88; 2015 6F fichas, Gaceta 4323), 1 spatial-only |
| [Cootransi](cootransi.md) | Regular GTFS | 4 routes, 1 frequency-based (103 La Sierra; 2015 6H ficha, Gaceta 4323), 3 spatial-only |
| [Cootransvi](cootransvi.md) | Regular GTFS | 6 routes, 1 frequency-based (107 Perlas; 2015 6H ficha, Gaceta 4323), 5 spatial-only |
| [Cootranscol](cootranscol.md) | Regular GTFS | 2 routes, both frequency-based (56, 60; intervals derived from the counts in Res. 202650052364/2026, Gaceta 5871) |

## Holidays (festivos)

Every feed gets Colombian public holidays in `calendar_dates.txt`, through
`scripts/gtfs_holidays.py`, which uses the [`holidays`](https://pypi.org/project/holidays/)
package (`holidays.Colombia`, including the Ley Emiliani "observado" Monday moves).
On a holiday, services that run on Sunday but not on that weekday are **added**,
and services that run on that weekday but not on Sunday are **removed**. Daily
services (`Diario`, e.g. TRSC and Cootransmallat) are left unchanged. So on a
festivo the Sunday/holiday timetable runs, which matches the "DOMINGO Y FESTIVO"
columns of the official fichas.

- `scripts/build_gtfs_arcgis.py` does this automatically.
- The older per-operator builders get it from a workflow step:
  `python scripts/gtfs_holidays.py gtfs-<operator>.zip`.

## Merged feed for all of Medellín

`.github/workflows/build-medellin-merged-gtfs.yml` builds every feed that can be
built from the committed data, merges them with `scripts/merge_gtfs.py` into
`gtfs-medellin-merged.zip`, and validates the result. It runs weekly and can also
be started by hand. In the December 2026 test the merged feed had 26 feeds,
209 routes, 3,228 stops and 1,163 trips, with 0 errors.

- **Shared stops.** The ArcGIS stop layer has one record per route and
  direction, but `id_paradero` identifies the physical stop: 10,498 records
  cover 3,704 stops. `build_gtfs_arcgis.py` uses `stop_id = par_<id_paradero>`,
  so a stop served by several routes appears once. The merge maps stops from
  the older builders to the same `par_<id>` by exact coordinates; every stop of
  Tax Maya, TRSC, Transacoop, Poblado Laureles and Cootransmallat matched.
- **IDs.** `service_id` is always prefixed with the feed key
  (`castilla:DiaHabil`). Other IDs are prefixed only if they collide. All IDs
  are ASCII-folded.
- **Not included:** Coonatra (needs the uncommitted `raw/` scrape files) and
  the GTFS-Flex feed (Sotrames). MDO/SAO6 is included
  when `data/operators.yml` is configured.
- **Feed metadata.** `build_gtfs_arcgis.py` also writes `feed_contact_url`,
  `feed_version` and feed dates, and gives each operator its own `route_color`.

## Coverage

`data/coverage/route_coverage.csv` (generated by `scripts/build_coverage_report.py`)
lists all 252 ArcGIS routes with their feed, whether they have trips, the
source kind and the match confidence. Status in December 2026:

| Source kind | Routes |
|---|---|
| Official act 2025/2026 | 68 |
| Official 2015 ficha | 53 |
| Official 2015 ficha, hours assumed (6C) | 7 |
| Official counts, interval derived | 4 |
| Operator / public source (website, photos, PDF, press release) | 20 |
| Assumed frequency | 1 |
| Stops and shapes only | 88 |
| Eliminated by a later act (excluded) | 8 |
| Not built | 3 |

