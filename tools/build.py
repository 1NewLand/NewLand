#!/usr/bin/env python3
"""Build the derived files from data/catalogue.csv (standard library only).

    python tools/build.py           # write data/catalogue.geojson, docs/catalogue.geojson, docs/chips/index.json,
                                    # docs/ee/newland_viewer.js, update datapackage.json
    python tools/build.py --check   # fail if the derived files are out of date (used by continuous integration)
"""
import csv, hashlib, json, math, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(ROOT, 'data', 'catalogue.csv')
SCHEMA = os.path.join(ROOT, 'schema', 'catalogue.schema.json')
OUTS = [os.path.join(ROOT, 'data', 'catalogue.geojson'), os.path.join(ROOT, 'docs', 'catalogue.geojson')]
PKG = os.path.join(ROOT, 'datapackage.json')
VIEWER_TPL = os.path.join(ROOT, 'docs', 'ee', 'viewer_template.js')
VIEWER = os.path.join(ROOT, 'docs', 'ee', 'newland_viewer.js')
SITE_CFG = os.path.join(ROOT, 'docs', 'site_config.json')
CONFIRM = os.path.join(ROOT, 'data', 'confirming_images.csv')   # images used to confirm each entry (date, sensor, scenes)
CHIPS_DIR = os.path.join(ROOT, 'docs', 'chips')                 # their renderings, written by tools/make_chips.py
CHIPS_INDEX = os.path.join(CHIPS_DIR, 'index.json')


def typed(v, t):
    if v == '':
        return None
    if t == 'number':
        return float(v)
    if t == 'integer':
        return int(float(v))
    if t == 'boolean':
        return v.strip().lower() in ('true', '1')
    return v


def geojson():
    schema = json.load(open(SCHEMA, encoding='utf-8'))
    types = {f['name']: f.get('type', 'string') for f in schema['fields']}
    feats = []
    with open(CSV, encoding='utf-8', newline='') as fh:
        for row in csv.DictReader(fh):
            props = {k: typed((v or '').strip(), types.get(k, 'string')) for k, v in row.items()}
            lon, lat = props.pop('lon'), props.pop('lat')
            feats.append({'type': 'Feature', 'id': props['persistent_id'],
                          'geometry': {'type': 'Point', 'coordinates': [round(lon, 6), round(lat, 6)]}, 'properties': props})
    return json.dumps({'type': 'FeatureCollection', 'name': 'newland_catalogue', 'features': feats}, ensure_ascii=False, indent=1) + '\n'


def viewer():
    """Earth Engine viewer script: the template with the catalogue embedded (one compact row per entry)."""
    cfg = json.load(open(SITE_CFG, encoding='utf-8'))
    rows, conf = [], confirming()
    with open(CSV, encoding='utf-8', newline='') as fh:
        for r in csv.DictReader(fh):
            yr = lambda v: int(float(v)) if (v or '').strip() else None
            rows.append([r['persistent_id'], r['name'] or '', round(float(r['lat']), 5), round(float(r['lon']), 5), r['genesis'],
                         r['entity_type'], yr(r['year_min']), yr(r['year_max']), r['status'], r['evidence_level'],
                         float(r['area_km2']) if (r['area_km2'] or '').strip() else None,
                         r['status'] != 'retracted' and r['novelty'] in ('first_report', 'first_scientific_report'),
                         [[i['date'], i['sensor'], i['state'], i['assets']] for i in conf.get(r['persistent_id'], []) if i['assets'] and i['file']]])
    data = '[\n' + ',\n'.join(json.dumps(x, ensure_ascii=False) for x in rows) + '\n]'
    tpl = open(VIEWER_TPL, encoding='utf-8').read()
    return (tpl.replace('__VERSION__', json.dumps(cfg.get('version', ''), ensure_ascii=False))
               .replace('__MAP_URL__', json.dumps(cfg.get('map_url', ''), ensure_ascii=False))
               .replace('__DATA__', data))


def confirming():
    """Rows of data/confirming_images.csv grouped by entry, in image order, with the frame of each rendering."""
    if not os.path.exists(CONFIRM):
        return {}
    pos = {}
    with open(CSV, encoding='utf-8', newline='') as fh:
        for r in csv.DictReader(fh):
            pos[r['persistent_id']] = (float(r['lat']), float(r['lon']))
    out = {}
    with open(CONFIRM, encoding='utf-8', newline='') as fh:
        for r in csv.DictReader(fh):
            lat, lon = pos[r['persistent_id']]
            side = float(r['chip_side_km'])
            dlat = side / 2 / 111.32
            dlon = side / 2 / (111.32 * math.cos(math.radians(lat)))
            name = f"{r['persistent_id']}_{r['image']}.jpg"
            out.setdefault(r['persistent_id'], []).append({
                'n': int(r['image']), 'date': r['date'], 'sensor': r['sensor'], 'state': r['state'],
                'scenes': [s for s in r['scene_ids'].split(';') if s], 'assets': [a for a in r['ee_assets'].split(';') if a],
                'side_km': side, 'bbox': [round(lon - dlon, 6), round(lat - dlat, 6), round(lon + dlon, 6), round(lat + dlat, 6)],
                'file': name if os.path.exists(os.path.join(CHIPS_DIR, name)) else None, 'note': r['note']})
    for v in out.values():
        v.sort(key=lambda x: x['n'])
    return out


def chips_index():
    """docs/chips/index.json: for each entry, the renderings of its confirming images that exist."""
    idx = {k: [i for i in v if i['file']] for k, v in confirming().items()}
    return json.dumps({k: v for k, v in sorted(idx.items()) if v}, ensure_ascii=False, separators=(',', ':')) + '\n'


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        h.update(fh.read())
    return h.hexdigest()


def main():
    check = '--check' in sys.argv
    text = geojson()
    stale = []
    for out in OUTS:
        cur = open(out, encoding='utf-8').read() if os.path.exists(out) else None
        if cur != text:
            stale.append(os.path.relpath(out, ROOT))
            if not check:
                os.makedirs(os.path.dirname(out), exist_ok=True)
                open(out, 'w', encoding='utf-8').write(text)
    ctext = chips_index()
    ccur = open(CHIPS_INDEX, encoding='utf-8').read() if os.path.exists(CHIPS_INDEX) else None
    if ccur != ctext:
        stale.append(os.path.relpath(CHIPS_INDEX, ROOT))
        if not check:
            os.makedirs(CHIPS_DIR, exist_ok=True)
            open(CHIPS_INDEX, 'w', encoding='utf-8').write(ctext)
    vtext = viewer()
    vcur = open(VIEWER, encoding='utf-8').read() if os.path.exists(VIEWER) else None
    if vcur != vtext:
        stale.append(os.path.relpath(VIEWER, ROOT))
        if not check:
            open(VIEWER, 'w', encoding='utf-8').write(vtext)
    pkg = json.load(open(PKG, encoding='utf-8'))
    with open(CSV, encoding='utf-8', newline='') as fh:
        nrows = sum(1 for _ in csv.DictReader(fh))
    for res in pkg['resources']:
        if res['name'] == 'catalogue':
            want = {'hash': 'sha256:' + sha256(CSV), 'rows': nrows}
            if any(res.get(k) != v for k, v in want.items()):
                stale.append('datapackage.json')
                res.update(want)
    if not check:
        json.dump(pkg, open(PKG, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        open(PKG, 'a', encoding='utf-8').write('\n')
        print('built:', ', '.join(stale) if stale else 'nothing to update')
        return 0
    if stale:
        print('out of date (run python tools/build.py):', ', '.join(stale))
        return 1
    print('derived files are up to date')
    return 0


if __name__ == '__main__':
    sys.exit(main())
