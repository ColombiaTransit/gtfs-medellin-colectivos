"""Stop times along a route line, shared by the builders.

The builders snap every stop onto the route line and give it the time
``distance along the line / AVERAGE_SPEED_KMH``. A stop beside the line can
snap onto another pass of it (a loop, the other carriageway, the start of the
line), which gave 0-second hops over kilometres and hops of 300+ km/h.
``hop_offsets_s`` keeps the time at the first stop and the time along the
line, but never lets a hop be faster than its straight-line distance at the
same speed.
"""
from math import cos, radians, sqrt


def straight_m(a, b):
    lat0 = radians((a["lat"] + b["lat"]) / 2)
    return sqrt(((b["lon"] - a["lon"]) * 111320 * cos(lat0)) ** 2 + ((b["lat"] - a["lat"]) * 110540) ** 2)


def hop_offsets_s(stops, speed_kmh):
    """Seconds from the start of the line to each stop (stops in trip order,
    each with lat, lon and dist_along in metres)."""
    speed = speed_kmh * 1000 / 3600
    offsets = []
    for i, s in enumerate(stops):
        if i == 0:
            offset = max(s["dist_along"], 0) / speed
        else:
            p = stops[i - 1]
            offset += max(s["dist_along"] - p["dist_along"], straight_m(p, s)) / speed
        offsets.append(offset)
    return offsets
