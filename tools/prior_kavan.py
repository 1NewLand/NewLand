#!/usr/bin/env python3
"""Distance from points to the 'new coastline 2000-2020' lines of Kavan et al. (2025, Zenodo 10.5281/zenodo.14538245).
Usage: prior_kavan.py <shapefile 'Fig 1_New coastline 2000_2020.shp'> lat,lon[,id] ...  -> id, distance (m), attributes"""
import sys
import geopandas as gpd
from shapely.geometry import Point
g = gpd.read_file(sys.argv[1]).to_crs('EPSG:3413')
sidx = g.sindex
for a in sys.argv[2:]:
    parts = a.split(','); la, lo = float(parts[0]), float(parts[1]); pid = parts[2] if len(parts) > 2 else ''
    p = gpd.GeoSeries([Point(lo, la)], crs='EPSG:4326').to_crs('EPSG:3413').iloc[0]
    near = list(sidx.nearest(p, return_all=False))
    i = near[1][0] if len(near) == 2 else near[0]
    d = g.geometry.iloc[i].distance(p)
    attrs = {k: v for k, v in g.iloc[i].items() if k != 'geometry'}
    print(f'{pid}\t{d:.0f}\t{attrs}')
