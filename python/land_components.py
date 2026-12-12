#!/usr/bin/env python3
"""List land components (islands or not) of a reading frame: centre case, quarter, area, whether the component touches
the window edge, and the share of its pixels that are land/water/bright in each TM frame. Helper for the reader only.
Usage: land_components.py <frames.tif> [min_km2=0.04] [s2 frame index=2]"""
import sys
import numpy as np, rasterio
from scipy import ndimage as ndi
f = sys.argv[1]; mn = float(sys.argv[2]) if len(sys.argv) > 2 else 0.04; k = int(sys.argv[3]) if len(sys.argv) > 3 else 2
a = rasterio.open(f).read().astype(int)
PX = 800 / 12000
r, g, b = a[3 * k:3 * k + 3]
land = (r > 70) & (r < 190) & (g < 180) & (b < 175) & ~((r < 95) & (b > r + 25))
land = ndi.binary_opening(land, iterations=1)
land = ndi.binary_fill_holes(land)
lab, n = ndi.label(land)
objs = ndi.find_objects(lab)
for i in range(1, n + 1):
    sl = objs[i - 1]
    yy, xx = np.nonzero(lab[sl] == i); yy += sl[0].start; xx += sl[1].start
    area = len(yy) * 225 / 1e6
    if area < mn:
        continue
    cx = (xx.mean() / PX - 1000) / 1000; cy = (yy.mean() / PX - 1000) / 1000
    inside = 0 <= cx < 10 and 0 <= cy < 10
    edge = yy.min() == 0 or xx.min() == 0 or yy.max() == 799 or xx.max() == 799
    q = ('N' if (cy % 1) < 0.5 else 'S') + ('O' if (cx % 1) < 0.5 else 'E')
    if 0.3 <= cx % 1 <= 0.7 and 0.3 <= cy % 1 <= 0.7:
        q = 'C'
    tm = []
    for t in (0, 1):
        R = a[3 * t, yy, xx]; G = a[3 * t + 1, yy, xx]; B = a[3 * t + 2, yy, xx]
        valid = (R + G + B) > 0
        if valid.mean() < 0.5:
            tm.append('n/a'); continue
        wat = ((R < 60) & valid).sum() / valid.sum(); bri = ((np.minimum(G, B) > 190) & valid).sum() / valid.sum()
        tm.append('eau %.0f%% blanc %.0f%%' % (100 * wat, 100 * bri))
    print('%s centre %s%d %s (%.2f, %.2f km) aire %.2f km2 bord-fenetre %s | TM0 %s | TM1 %s' % (
        'DANS' if inside else 'hors', 'ABCDEFGHIJ'[min(9, max(0, int(cx)))], min(10, max(1, int(cy) + 1)), q, cx, cy, area, edge, tm[0], tm[1]))
