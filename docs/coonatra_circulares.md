# Coonatra – Circulares 300 / 301

Builder: `scripts/build_gtfs_arcgis.py data/coonatra_circulares_route_mapping.yml` · Output: `gtfs-coonatra-circulares.zip`

## Source

**Gaceta Oficial 4317** (19 August 2015), Res. 539/2015 (Coonatra system 300-301-310-311): fichas técnicas with hours,
trips per day and dispatch intervals. The feed uses the DÍA interval; the
peak (HMD) interval is not modelled. Festivo = Sunday.

| Route | ArcGIS | km | Hours | DÍA interval wk / Sat / Sun (min) | Trips wk / Sat / Sun | 2017 weekday dispatches |
|---|---|---|---|---|---|---|
| 300 Circular | 90005 | 27.7 | 04:15–23:35 | 3 / 3 / 6 | 323 / 323 / 162 | 236 |
| 301 Circular | 90006 | 27.1 | 04:15–23:25 | 3 / 3 / 6 | 326 / 326 / 163 | 354 |

## Caveats

- These 2015 fichas were superseded by the 2017 restructuring (Res. 172/2017),
  whose text has not been found in the Gaceta portal yet. The last column
  comes from the diagnostic table in the Sept 2025 act on the Laureles
  one-way changes (Gaceta 5667). It is quoted as a cross-check only and is
  not used to derive frequencies.
- Res. 202150181337/2021 (Gaceta 4911) changed only Article 2 of Res. 172/2017
  to allow Metro pass-through integration at Santa Lucía, Floresta, Estadio and
  Suramericana; hours and frequencies are not touched.
- 301's route was changed in Sept 2025 (Res. 202550076174, Laureles one-way
  changes). The ArcGIS geometry predates it.
- ArcGIS files these routes under Coonatra. The main Coonatra feed is not
  buildable from committed data, so 300/301 have their own feed;
  `only_listed_routes` keeps the other Coonatra routes out. The DIR-80
  variants (90367, 90369) are not in the 2015 act.
- 310/311 are in the same 2015 act but already have operator data in the
  Coonatra feed.
