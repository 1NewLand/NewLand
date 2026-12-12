#!/usr/bin/env python3
"""Render the images used to confirm each entry (docs/chips/<id>_<n>.jpg) from Google Earth Engine.

The table data/confirming_images.csv lists, for each entry checked on dated images, the image before the
emergence (image 1) and the image after it (image 2): date, sensor and state seen. This script:
  1. finds, for a row without Earth Engine assets, the scene(s) of that date and sensor covering the entry
     (the overpass that covers the frame best, then the least cloudy one) and writes their identifiers
     (scene_ids, ee_assets, sensor) back into the table;
  2. renders a square image centred on the catalogue position, chip_side_km wide, 480 pixels, in
     Web Mercator, with the same bands and stretch as the website and the Earth Engine viewer;
  3. saves it as docs/chips/<persistent_id>_<image>.jpg.
Then run `python tools/build.py`, which writes docs/chips/index.json for the website and the viewer.

Requirements: `pip install earthengine-api`, then `earthengine authenticate` once with the Google account that
has access to the Earth Engine project.

    python tools/make_chips.py                 # rows whose image file is missing
    python tools/make_chips.py --id TN-0124    # one entry (renders it again)
    python tools/make_chips.py --all           # every row (renders everything again)
    python tools/make_chips.py --project my-cloud-project

The 88 images of version 0.12.1 were rendered on 12 December 2026 with the same settings by a browser script
in the Earth Engine Code Editor (see docs/README_MAP.md); this script reproduces them for new or changed rows.
"""
import argparse, csv, math, os, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOGUE = os.path.join(ROOT, 'data', 'catalogue.csv')
CONFIRM = os.path.join(ROOT, 'data', 'confirming_images.csv')
CHIPS = os.path.join(ROOT, 'docs', 'chips')
PIXELS = 480

# Collections searched for each sensor named in the table (Collection 2, tiers 1 and 2; top-of-atmosphere
# reflectance for TM, ETM+ and OLI, raw numbers for MSS; Sentinel-2 level 1C).
SOURCES = {
    'MSS13': {'ids': ['LANDSAT/LM01/C02/T1', 'LANDSAT/LM01/C02/T2', 'LANDSAT/LM02/C02/T1', 'LANDSAT/LM02/C02/T2', 'LANDSAT/LM03/C02/T1', 'LANDSAT/LM03/C02/T2'],
              'cloud': 'CLOUD_COVER', 'group': 'WRS_PATH', 'product': 'LANDSAT_PRODUCT_ID'},
    'MSS45': {'ids': ['LANDSAT/LM04/C02/T1', 'LANDSAT/LM04/C02/T2', 'LANDSAT/LM05/C02/T1', 'LANDSAT/LM05/C02/T2'],
              'cloud': 'CLOUD_COVER', 'group': 'WRS_PATH', 'product': 'LANDSAT_PRODUCT_ID'},
    'TM': {'ids': ['LANDSAT/LT05/C02/T1_TOA', 'LANDSAT/LT05/C02/T2_TOA', 'LANDSAT/LT04/C02/T1_TOA', 'LANDSAT/LT04/C02/T2_TOA'],
           'cloud': 'CLOUD_COVER', 'group': 'WRS_PATH', 'product': 'LANDSAT_PRODUCT_ID'},
    'ETM': {'ids': ['LANDSAT/LE07/C02/T1_TOA', 'LANDSAT/LE07/C02/T2_TOA'], 'cloud': 'CLOUD_COVER', 'group': 'WRS_PATH', 'product': 'LANDSAT_PRODUCT_ID'},
    'OLI': {'ids': ['LANDSAT/LC08/C02/T1_TOA', 'LANDSAT/LC08/C02/T2_TOA', 'LANDSAT/LC09/C02/T1_TOA', 'LANDSAT/LC09/C02/T2_TOA'],
            'cloud': 'CLOUD_COVER', 'group': 'WRS_PATH', 'product': 'LANDSAT_PRODUCT_ID'},
    'S2': {'ids': ['COPERNICUS/S2_HARMONIZED'], 'cloud': 'CLOUDY_PIXEL_PERCENTAGE', 'group': 'DATATAKE_IDENTIFIER', 'product': 'PRODUCT_ID'},
}
# Which collections to search, in order, for the sensor written in the table.
ORDER = {'MSS': ['MSS13', 'MSS45'], 'TM': ['TM'], 'ETM+': ['ETM'], 'OLI': ['OLI'], 'S2': ['S2'],
         'Landsat': ['OLI', 'TM', 'ETM', 'MSS13', 'MSS45'], '': ['OLI', 'TM', 'ETM', 'S2', 'MSS13', 'MSS45']}
SENSOR_NAMES = {'LM01': 'Landsat 1 MSS', 'LM02': 'Landsat 2 MSS', 'LM03': 'Landsat 3 MSS', 'LM04': 'Landsat 4 MSS', 'LM05': 'Landsat 5 MSS',
                'LT04': 'Landsat 4 TM', 'LT05': 'Landsat 5 TM', 'LE07': 'Landsat 7 ETM+', 'LC08': 'Landsat 8 OLI', 'LC09': 'Landsat 9 OLI-2'}


def hint_of(sensor):
    """Sensor family to search from the 'sensor' column (written by hand, or filled in by this script)."""
    s = (sensor or '').strip()
    if s in ORDER:
        return s
    if 'Sentinel' in s or s == 'S2':
        return 'S2'
    for key, fam in (('MSS', 'MSS'), ('ETM', 'ETM+'), ('OLI', 'OLI'), ('TM', 'TM'), ('Landsat', 'Landsat')):
        if key in s:
            return fam
    return ''


def display(asset):
    """Bands, scale and stretch: identical to docs/ee/viewer_template.js (checkVisual)."""
    if 'S2_HARMONIZED' in asset:
        return ['B4', 'B3', 'B2'], 0.0001, 0.32
    if any(f'LM0{k}' in asset for k in '123'):
        return ['B6', 'B5', 'B4'], 1, 140
    if any(f'LM0{k}' in asset for k in '45'):
        return ['B3', 'B2', 'B1'], 1, 140
    if 'LC08' in asset or 'LC09' in asset:
        return ['B4', 'B3', 'B2'], 1, 0.32
    return ['B3', 'B2', 'B1'], 1, 0.32


def frame(lat, lon, side_km):
    dlat = side_km / 2 / 111.32
    dlon = side_km / 2 / (111.32 * math.cos(math.radians(lat)))
    return [lon - dlon, lat - dlat, lon + dlon, lat + dlat]


def find_scenes(ee, row, lat, lon):
    """The scene(s) of that date and sensor covering the entry: best covering overpass, then least cloudy."""
    side = float(row['chip_side_km'])
    region = ee.Geometry.Rectangle(frame(lat, lon, side), 'EPSG:4326', False)
    point = ee.Geometry.Point([lon, lat])
    d0 = ee.Date(row['date'])
    d1 = d0.advance(1, 'day')
    names = ORDER[hint_of(row['sensor'])]
    fcs = []
    for name in names:
        src = SOURCES[name]
        for cid in src['ids']:
            band = display(cid)[0][0]

            def describe(im, cid=cid, src=src, name=name, band=band):
                cov = im.select(band).mask().gt(0).unmask(0).reduceRegion(
                    reducer=ee.Reducer.mean(), geometry=region, scale=side * 1000 / 32, maxPixels=1e8, bestEffort=True).values().get(0)
                return ee.Feature(None, {'src': name, 'cid': cid, 'idx': im.get('system:index'), 'cloud': im.get(src['cloud']),
                                         'grp': ee.String(im.get(src['group'])), 'prod': im.get(src['product']),
                                         'sc': im.get('SPACECRAFT_NAME'), 'cov': cov})
            fcs.append(ee.ImageCollection(cid).filterBounds(point).filterDate(d0, d1).map(describe))
    cands = ee.FeatureCollection(fcs).flatten().toList(200).map(lambda f: ee.Feature(f).toDictionary()).getInfo()
    if not cands:
        return None
    src = next(n for n in names if any(c['src'] == n for c in cands))
    cands = [c for c in cands if c['src'] == src]
    groups = {}
    for c in cands:
        groups.setdefault(str(c.get('grp') or c['idx']), []).append(c)
    ranked = sorted(({'items': v, 'cov': min(1, sum(c.get('cov') or 0 for c in v)),
                      'cloud': sum(c.get('cloud') or 0 for c in v) / len(v)} for v in groups.values()),
                    key=lambda g: (-g['cov'], g['cloud']))
    use = [ranked[0]] if ranked[0]['cov'] >= 0.97 or len(ranked) == 1 else list(reversed(ranked))   # best overpass on top
    items = [c for g in use for c in g['items']]
    first = ranked[0]['items'][0]
    prefix = first['cid'].split('/')[1]
    sensor = SENSOR_NAMES.get(prefix) or f"{first.get('sc') or 'Sentinel-2'} MSI"
    return {'sensor': sensor, 'scene_ids': ';'.join(c.get('prod') or c['idx'] for c in items),
            'ee_assets': ';'.join(f"{c['cid']}/{c['idx']}" for c in items)}


def render(ee, assets, lat, lon, side_km, path):
    bands, scale, top = display(assets[0])
    region = ee.Geometry.Rectangle(frame(lat, lon, side_km), 'EPSG:4326', False)
    img = (ee.ImageCollection([ee.Image(a).resample('bilinear') for a in assets]).mosaic()
           .select(bands).multiply(scale).visualize(min=0, max=top, gamma=1.15))
    url = img.getThumbURL({'region': region, 'dimensions': PIXELS, 'format': 'jpg', 'crs': 'EPSG:3857'})
    with urllib.request.urlopen(url, timeout=300) as resp:
        data = resp.read()
    if data[:2] != b'\xff\xd8':
        raise RuntimeError('Earth Engine did not return a JPEG image')
    with open(path, 'wb') as fh:
        fh.write(data)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--project', default='cellular-arbor-456819-f9', help='Google Cloud project registered for Earth Engine')
    ap.add_argument('--id', action='append', help='render these entries again (repeatable)')
    ap.add_argument('--all', action='store_true', help='render every row again')
    args = ap.parse_args()
    try:
        import ee
    except ImportError:
        sys.exit('earthengine-api is not installed: pip install earthengine-api, then earthengine authenticate')
    ee.Initialize(project=args.project)

    pos = {}
    with open(CATALOGUE, encoding='utf-8', newline='') as fh:
        for r in csv.DictReader(fh):
            pos[r['persistent_id']] = (float(r['lat']), float(r['lon']))
    with open(CONFIRM, encoding='utf-8', newline='') as fh:
        reader = csv.DictReader(fh)
        cols, rows = reader.fieldnames, list(reader)
    os.makedirs(CHIPS, exist_ok=True)
    done = failed = 0
    for r in rows:
        name = f"{r['persistent_id']}_{r['image']}.jpg"
        path = os.path.join(CHIPS, name)
        wanted = args.all or (args.id and r['persistent_id'] in args.id) or (not args.id and not os.path.exists(path))
        if not wanted:
            continue
        lat, lon = pos[r['persistent_id']]
        try:
            if not r['ee_assets']:
                found = find_scenes(ee, r, lat, lon)
                if not found:
                    print(f'{name}: no {r["sensor"] or "Landsat or Sentinel-2"} scene covers the entry on {r["date"]}')
                    failed += 1
                    continue
                r.update(found)
            render(ee, r['ee_assets'].split(';'), lat, lon, float(r['chip_side_km']), path)
            print(f'{name}: {r["sensor"]}, {r["date"]} ({r["scene_ids"]})')
            done += 1
        except Exception as e:   # keep going with the other rows
            print(f'{name}: failed ({e})')
            failed += 1
    with open(CONFIRM, 'w', encoding='utf-8', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    print(f'{done} images written, {failed} failed. Next: python tools/validate.py && python tools/build.py')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
