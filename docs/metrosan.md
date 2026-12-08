# Metrosán

Builder: `scripts/build_gtfs_metrosan.py` · Output: `gtfs-metrosan.zip`

**11 routes**, all of Metrosán's known ArcGIS routes, all `frequencies.txt`-based.
191 real stops, 63 trips.

## Data sources

| Source | What it gives us | Where |
|---|---|---|
| Medellín ArcGIS transport layers (`VC_Transporte`) | Current official route geometry (per-direction) + stops (per-direction) for all 11 known Metrosán `id_ruta`s | `scripts/download_medellin_transporte_layers.py`, `raw/medellin_raw/` |
| Gaceta Oficial N°4325 (Resolución 1042 de 2015) | Real official headway/schedule data for 10 of the 11 routes | `data/metrosan_route_mapping.yml` |
| `metrosan.co/rutas` (live site, shared directly - Cloudflare Turnstile blocks automated access) | Real current (2026) start/end times for 9 routes, plus a Google My Maps `mid=` per route | `data/metrosan_route_mapping.yml`'s `mid_reference` field |
| A community Facebook post (Noticias de la Comuna 13) + Metro de Medellín's own published schedule | Real confirmation and hours for the one route (`229i`) missing from the 2015 Gaceta | `data/metrosan_route_mapping.yml` |

`metrosan.co`'s route list page only renders behind a Cloudflare
Turnstile check — this project's own fetch tooling only ever got a
"Cargando portal..." loading shell from it, unlike Tax Maya's site.
Every route's data on this operator came from the person running this
project pasting real page source directly, not automated scraping.

## The 10 Gaceta-sourced routes

All 10 Ficha Técnica pages confirmed Metrosán directly via their own
"EMPRESA PRESTA SERVICIO" field, and every codigo matched the ArcGIS
codigo exactly (aside from trivial spelling, e.g. Gaceta's "Colina" vs.
ArcGIS's "Colinas") — all rated **confirmed**, the highest confidence
level used in this project.

Real headways cluster into 3 tiers, not one number for everyone:

| Headway (Día/Sábado → Domingo) | Routes |
|---|---|
| 7 / 7 → 13 min | `225i-1`, `226i`, `227i-1`, `227i-A`, `227i-C`, `228i` |
| 11 / 11 → 20 min | `226i-D`, `227i-B`, `227iB-2` |
| 12 / 12 → 22 min | `225i-2` (unique) |

Only the Gaceta's "DÍA" (normal) headway is used, never "HMD" (likely
peak-hour) — same reasoning as every other operator in this project:
no clock-time boundaries are ever stated for when peak hours apply. A
general web claim that peak headway across this whole 8A system runs
"8 to 15 minutes" was checked against these real numbers (Metrosán's
own peak figures run 5-8 minutes, somewhat tighter) — treated as a
loose sanity check, not a source, since it's coarser than what the
Gaceta already gives per route and doesn't solve the peak-hour
clock-time problem either.

## `229i` "Barrio Nuevo" — the one route with a real, marked assumption

Not in the Gaceta at all (confirmed by full-text search across all 336
pages; its `id_ruta`, 90377, is notably higher than the other 10's
90307-90316 range, consistent with having been added to the network
after 2015). A real community Facebook post confirms this directly —
announcing it as *"una nueva ruta integrada al metro"* — and gives
real operational context: weekend/holiday dispatches sync to the
Metro's own first/last train rather than a fixed schedule, rather than
this being an unexplained gap in this project's research.

Built with a **deliberately marked partial assumption**, per the
project owner's explicit request:
- **Hours are real**: weekday/Saturday (04:07 AM–11:15 PM) confirmed
  via `metrosan.co` and the Facebook post; Sunday/holiday (05:00
  AM–10:00 PM) corrected to match Metro Línea B's own real, genuinely
  different Sunday schedule (confirmed directly from
  metrodemedellin.gov.co) rather than reusing weekday's hours, since
  the operator is documented as syncing to Metro's own timing.
- **Headway is assumed**: borrowed from `226i` (Salado), not confirmed
  for this route specifically. This is the only route in this
  project's entire dataset where a headway number isn't route-specific
  real data.
- This caveat is written directly into the GTFS output itself
  (`routes.txt`'s `route_desc` field), not just this doc, so it stays
  visible to anyone consuming the feed. The build script also prints
  an explicit `WARNING` for this route during generation.

One real, separate bug this route exposed: its "Destino-Origen"
direction has only 1 real ArcGIS stop — too few for a usable GTFS
trip. The builder now skips trip generation for any direction with
fewer than 2 stops (stops/shape are still included), rather than
emitting an invalid trip the validator would flag.

## Not cross-validated against the real live-site geometry — yet

Unlike Coonatra's `310`/`311` (where cross-checking KML against ArcGIS
caught a real projection bug), this build uses ArcGIS directly as the
primary geometry source for all 11 routes. Real Google My Maps `mid=`
IDs were collected from `metrosan.co`'s individual route pages for 9
of the 11 routes and are stored in `mid_reference` for future
reference — not fetched or used to build anything yet.

## Known gaps / next steps
- Cross-validate the 9 `mid_reference` KMLs against ArcGIS geometry,
  the same technique that caught a real bug for Coonatra.
- `225i-2` and `227iB-2` ("Colinas"/"Colina" and "Socorro") aren't
  currently published on `metrosan.co`'s 9-route list — worth checking
  periodically whether they're still active.
- `229i`'s assumed headway could be replaced if a real, route-specific
  number ever turns up.
