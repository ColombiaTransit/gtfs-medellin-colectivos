#!/usr/bin/env python3
"""Fetch the Google My Maps KML of every map listed in data/trsc_kml_mids.yml
into data/trsc_kml/<mid>.kml. Only google.com is contacted. A map that fails
keeps its previous file. Usage: python scripts/fetch_trsc_kml.py"""
import sys
import time
from pathlib import Path

import requests
import yaml

KML_URL = "https://www.google.com/maps/d/kml?mid={mid}&forcekml=1"
OUT = Path("data/trsc_kml")


def main():
    maps = yaml.safe_load(Path("data/trsc_kml_mids.yml").read_text(encoding="utf-8"))["maps"]
    OUT.mkdir(parents=True, exist_ok=True)
    ok = 0
    for title, mid in maps.items():
        try:
            r = requests.get(KML_URL.format(mid=mid), timeout=60, headers={"User-Agent": "Mozilla/5.0"})
            r.raise_for_status()
            if b"<kml" not in r.content[:500]:
                raise ValueError("not KML")
            (OUT / f"{mid}.kml").write_bytes(r.content)
            ok += 1
            print(f"ok   {len(r.content):>8} B  {title}")
        except Exception as e:  # keep the old file
            print(f"FAIL {title}: {e}", file=sys.stderr)
        time.sleep(1)
    print(f"{ok}/{len(maps)} KML fetched")


if __name__ == "__main__":
    main()
