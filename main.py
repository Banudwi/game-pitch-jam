#!/usr/bin/env python3
"""Entry program for make.fun bounty
u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.

Writes one original four-line game pitch (Tidekeeper's Last Light) to
/output/entry.txt. Run: python3 main.py [output_path]
(default output: /output/entry.txt).
"""

import os
import sys

ENTRY = """Name: Tidekeeper's Last Light
Hook: You are the last lighthouse keeper on a drowning coast, and every night the sea steals a little more of your island.
Core loop: In the first 30 seconds you crank the lamp to full beam, spot a drifting boat in the dark, and steer its light home before the rocks take it.
Why replay: Each night the tide redraws the coastline, storms shuffle the rocks, and rescued sailors bring new tools, so no two nights — and no two islands — ever play the same."""


def main() -> None:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
