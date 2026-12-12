#!/usr/bin/env python3
"""One-time migration of the v0.5 catalogue (release_v05/csv/catalogue.csv) to the repository schema.
Controlled fields become English codes; free text stays as written (French)."""
import csv, re, sys

src, dst, reg = sys.argv[1], sys.argv[2], sys.argv[3]
FIELDS = ['persistent_id', 'source_id', 'name', 'region', 'lat', 'lon', 'coord_precision', 'coord_uncertainty_km', 'genesis', 'entity_type',
          'year_min', 'year_max', 'since_1972', 'status', 'status_note', 'last_seen_year', 'area_km2', 'evidence_level', 'image_check', 'source',
          'url', 'existence', 'contribution_this_work', 'detected_by', 'osm_status', 'remarks', 'added_in', 'changed_in']

def yr(v):
    return '' if v in ('', 'nan') else str(int(float(v)))

out = []
for r in csv.DictReader(open(src, encoding='utf-8')):
    cp = r['coord_precision']
    unc = ''
    if cp.startswith('publiée'):
        code = 'source_centroid'
    elif cp.startswith('approchée'):
        code = 'approximate'
        m = re.search(r'±\s*([0-9.,]+)\s*km', cp)
        unc = m.group(1).replace(',', '.') if m else ''
    elif cp.startswith('zone'):
        code = 'zone'
    elif cp.startswith('exacte'):
        code = 'exact'
    else:
        sys.exit('unknown coord_precision: ' + cp)
    st = r['status_text']
    if st.startswith('présente'):
        status = 'present'
    elif st.startswith('disparue'):
        status = 'disappeared'
    elif st.startswith('détruite'):
        status = 'destroyed'
    elif st.startswith('en cours'):
        status = 'ongoing'
    else:
        status = 'unknown'
    m = re.search(r'(19|20)[0-9]{2}', st)
    last = m.group(0) if m else ''
    ex = 'first_described_here' if r['existence'].startswith('non décrite') else 'published'
    url = r['url'].strip()
    if url and not re.match(r'^(https?://|doi:)', url):
        url = 'https://doi.org/' + url if url.startswith('10.') else ''
    out.append({'persistent_id': r['persistent_id'], 'source_id': r['source_id'], 'name': r['name'], 'region': r['region'],
                'lat': r['lat'], 'lon': r['lon'], 'coord_precision': code, 'coord_uncertainty_km': unc, 'genesis': r['genesis'],
                'entity_type': r['entity_type'], 'year_min': yr(r['year_min']), 'year_max': yr(r['year_max']),
                'since_1972': 'true' if r['since_1972'].strip().lower() == 'true' else 'false', 'status': status, 'status_note': st,
                'last_seen_year': last, 'area_km2': '' if r['area_km2'] in ('', 'nan') else r['area_km2'], 'evidence_level': r['evidence_level'],
                'image_check': r['image_check'], 'source': r['source'], 'url': url, 'existence': ex,
                'contribution_this_work': r['contribution_this_work'], 'detected_by': r['detected_by'], 'osm_status': r['osm_status'],
                'remarks': r['remarks'], 'added_in': '0.5', 'changed_in': '0.5'})
with open(dst, 'w', encoding='utf-8', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator='\n'); w.writeheader(); w.writerows(out)
with open(reg, 'w', encoding='utf-8') as fh:
    fh.write('# Every persistent identifier ever issued, one per line. Append only: never remove a line.\n')
    for r in out:
        fh.write(r['persistent_id'] + '\n')
print(len(out), 'entries migrated')
