# Per-operator documentation

One file per operator this project builds a GTFS(-Flex) feed for — real
data sources, what's confirmed vs. provisional, and known gaps. The root
`README.md` still has the original pipeline's full decision log (MDO/SAO6);
[`mdo.md`](mdo.md) and [`sao6.md`](sao6.md) here are short pointers into
it rather than duplicates.

| Operator | Feed type | Status |
|---|---|---|
| [MDO](mdo.md) | Regular GTFS | 15/15 routes with real schedule data |
| [SAO6](sao6.md) | Regular GTFS | Real geometry; **no real schedule data found anywhere** |
| [Sotrames](sotrames.md) | GTFS-Flex | 34 routes, real zone-level schedule |
| [Autobuses El Poblado](elpoblado.md) | GTFS-Flex | 11 routes, 4 with real hours |
| [Coonatra](coonatra.md) | Regular GTFS | 17 routes, mix of literal-time/frequency-based/spatial-only |
| [TRSC](trsc.md) | Regular GTFS | 21 routes, 554 trips |
| [Tax Maya](taxmaya.md) | Regular GTFS | 11 routes, all frequency-based |
| [Metrosán](metrosan.md) | Regular GTFS | 11 routes, all frequency-based (1 with a marked partial assumption) |
| [Transacoop](transacoop.md) | Regular GTFS | 9 routes, 8 frequency-based (provisional number-order match), 1 spatial-only |
| [Transporte Medellín Castilla](castilla.md) | Regular GTFS | 34 routes, 1,251 stops, **spatial-only** (no frequency source; not in Gaceta 4325) |
| [Expreso Campo Valdés](campovaldes.md) | Regular GTFS | 7 routes, 5 frequency-based from Gaceta (2 provisional), 2 spatial-only; hours assumed 03:00–22:00 (marked) |
| [Transporte Aranjuez Santa Cruz](aranjuez.md) | Regular GTFS | 7 routes, all frequency-based from Gaceta with real hours (3 provisional variants) |
| [Autocol](autocol.md) | Regular GTFS | 3 routes, 2 frequency-based (1 probable, 1 provisional), 1 spatial-only; hours assumed 03:00–22:00 |
| [Transconor](transconor.md) | Regular GTFS | 1 route, frequency-based from Gaceta with real hours |
| [Autobuses Poblado Laureles](pobladolaureles.md) | Regular GTFS | 8 routes, 6 frequency-based from Gaceta (2 provisional), 2 spatial-only |
| [Cootransmallat](cootransmallat.md) | Regular GTFS | 2 routes / 7 trip patterns; real hours, **assumed 15-min headway** |
