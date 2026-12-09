# Santra – Circulares 315 / 316

Builder: `scripts/build_gtfs_arcgis.py data/santra_route_mapping.yml` · Output: `gtfs-santra.zip`

## Source

**Gaceta Oficial 4317** (19 August 2015), Res. 666/2015 (Santra system 315-316): fichas técnicas with hours,
trips per day and dispatch intervals. The feed uses the DÍA interval; the
peak (HMD) interval is not modelled. Festivo = Sunday.

| Route | ArcGIS | km | Hours | DÍA interval wk / Sat / Sun (min) | Trips wk / Sat / Sun | 2017 weekday dispatches |
|---|---|---|---|---|---|---|
| 315 Circular | 90015 | 15.8 | 04:00–23:00 | 3 / 3 / 6 | 319 / 319 / 160 | 283 |
| 316 Circular | 90016 | 16.5 | 04:00–23:00 | 3 / 3 / 6 | 319 / 319 / 160 | 271 |

## Caveats

- These 2015 fichas were superseded by the 2017 restructuring (Res. 188/2017),
  whose text has not been found in the Gaceta portal yet. The last column
  comes from the diagnostic table in the Sept 2025 act on the Laureles
  one-way changes (Gaceta 5667). It is quoted as a cross-check only and is
  not used to derive frequencies.
- 315's route was changed in Sept 2025 (Res. 202550076174). A 2019 route
  change was repealed in 2020 (Res. 202050035489). The ArcGIS geometry predates
  the 2025 change.
- Santra also co-operates 303; see [circular303.md](circular303.md).
