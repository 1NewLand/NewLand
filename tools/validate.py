#!/usr/bin/env python3
"""Validate data/catalogue.csv against schema/catalogue.schema.json and the project rules.

No dependency beyond the Python standard library, so that anyone (and the continuous-integration job) can run it:

    python tools/validate.py            # validate the catalogue
    python tools/validate.py --strict   # also fail on warnings

Exit code 0 when the catalogue is valid, 1 otherwise. Every problem is printed with its row number and field.
"""
import csv, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEMA = os.path.join(ROOT, 'schema', 'catalogue.schema.json')
DATA = os.path.join(ROOT, 'data', 'catalogue.csv')
REGISTRY = os.path.join(ROOT, 'data', 'id_registry.txt')


def parse(value, ftype):
    if ftype == 'string':
        return value
    if ftype == 'number':
        return float(value)
    if ftype == 'integer':
        f = float(value)
        if f != int(f):
            raise ValueError('not an integer')
        return int(f)
    if ftype == 'boolean':
        v = value.strip().lower()
        if v in ('true', '1'):
            return True
        if v in ('false', '0'):
            return False
        raise ValueError('not a boolean (true/false)')
    raise ValueError('unknown type ' + ftype)


def check_other_csvs(errors):
    """Every other CSV shipped with the data (candidates, first reports, validation tables) keeps one field count per row.

    A French decimal comma left unquoted ("à 2,4 km") silently shifts the following columns.
    """
    for folder in ('data', 'validation'):
        for dirpath, _, files in sorted(os.walk(os.path.join(ROOT, folder))):
            for fn in sorted(files):
                path = os.path.join(dirpath, fn)
                if not fn.endswith('.csv') or os.path.abspath(path) == os.path.abspath(DATA):
                    continue
                with open(path, encoding='utf-8', newline='') as fh:
                    table = list(csv.reader(fh))
                if not table:
                    continue
                n = len(table[0])
                for j, r in enumerate(table[1:], start=2):
                    if r and len(r) != n:
                        errors.append(f'{os.path.relpath(path, ROOT)} row {j}: {len(r)} fields instead of {n} '
                                      '(quote any value that holds a comma)')


CONFIRM = os.path.join(ROOT, 'data', 'confirming_images.csv')
CONFIRM_COLS = ['persistent_id', 'image', 'date', 'sensor', 'state', 'scene_ids', 'ee_assets', 'chip_side_km', 'note']
STATES = {'under_ice', 'in_contact', 'island', 'absent', 'present', 'new_coast', 'nearly_isolated', 'nearly_gone'}


def check_confirming(errors, catalogue):
    """data/confirming_images.csv: the dated images used to confirm an entry (one or two per entry, in date order)."""
    if not os.path.exists(CONFIRM):
        return
    with open(CONFIRM, encoding='utf-8', newline='') as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames != CONFIRM_COLS:
            errors.append(f'confirming_images: columns must be {CONFIRM_COLS}')
            return
        rows = list(reader)
    seen, dates = set(), {}
    for j, r in enumerate(rows, start=2):
        pid, n = r['persistent_id'], r['image']
        if pid not in catalogue:
            errors.append(f'confirming_images row {j}: {pid} is not in the catalogue')
        elif catalogue[pid].get('status') == 'retracted':
            errors.append(f'confirming_images row {j}: {pid} is retracted')
        if n not in ('1', '2') or (pid, n) in seen:
            errors.append(f'confirming_images row {j}: image must be 1 or 2, once per entry')
        seen.add((pid, n))
        if not re.fullmatch(r'(19[7-9]\d|20\d\d)-\d\d-\d\d', r['date']):
            errors.append(f'confirming_images row {j}: date {r["date"]!r} is not YYYY-MM-DD')
        if r['state'] not in STATES:
            errors.append(f'confirming_images row {j}: state {r["state"]!r} not in {sorted(STATES)}')
        if r['ee_assets'] and len(r['ee_assets'].split(';')) != len(r['scene_ids'].split(';')):
            errors.append(f'confirming_images row {j}: one Earth Engine asset per scene identifier')
        try:
            if not 0.5 <= float(r['chip_side_km']) <= 50:
                raise ValueError
        except ValueError:
            errors.append(f'confirming_images row {j}: chip_side_km must be a number between 0.5 and 50')
        dates.setdefault(pid, {})[n] = r['date']
    for pid, d in dates.items():
        if '1' in d and '2' in d and d['1'] >= d['2']:
            errors.append(f'confirming_images: {pid} image 1 must be earlier than image 2')
        if '2' in d and '1' not in d:
            errors.append(f'confirming_images: {pid} has an image 2 but no image 1')


def main():
    strict = '--strict' in sys.argv
    schema = json.load(open(SCHEMA, encoding='utf-8'))
    fields = schema['fields']
    names = [f['name'] for f in fields]
    errors, warnings = [], []
    with open(DATA, encoding='utf-8', newline='') as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames != names:
            missing = [n for n in names if n not in (reader.fieldnames or [])]
            extra = [n for n in (reader.fieldnames or []) if n not in names]
            errors.append(f'header: columns differ from the schema (missing {missing}, unexpected {extra}, or wrong order)')
        rows = list(reader)
    seen = {}
    for i, row in enumerate(rows, start=2):        # row 1 is the header
        if None in row or None in row.values():
            errors.append(f'row {i}: wrong number of fields (quote any value that holds a comma)')
            continue
        rec = {}
        for f in fields:
            name, ftype, cons = f['name'], f.get('type', 'string'), f.get('constraints', {})
            raw = (row.get(name) or '').strip()
            if raw == '':
                if cons.get('required'):
                    errors.append(f'row {i} {name}: required value is empty')
                rec[name] = None
                continue
            try:
                val = parse(raw, ftype)
            except ValueError as e:
                errors.append(f'row {i} {name}: {raw!r} is not a valid {ftype} ({e})')
                rec[name] = None
                continue
            if 'enum' in cons and val not in cons['enum']:
                errors.append(f'row {i} {name}: {raw!r} not in {cons["enum"]}')
            if 'pattern' in cons and not re.match(cons['pattern'], raw):
                errors.append(f'row {i} {name}: {raw!r} does not match {cons["pattern"]}')
            if 'minimum' in cons and val < cons['minimum']:
                errors.append(f'row {i} {name}: {val} < {cons["minimum"]}')
            if 'maximum' in cons and val > cons['maximum']:
                errors.append(f'row {i} {name}: {val} > {cons["maximum"]}')
            rec[name] = val
        pid = rec.get('persistent_id')
        if pid:
            if pid in seen:
                errors.append(f'row {i} persistent_id: {pid} already used on row {seen[pid]}')
            seen[pid] = i
        y0, y1 = rec.get('year_min'), rec.get('year_max')
        if y0 is not None and y1 is not None and y0 > y1:
            errors.append(f'row {i}: year_min {y0} > year_max {y1}')
        s72 = rec.get('since_1972')
        if s72 is not None:
            if y0 is not None and y0 >= 1973 and not s72:
                errors.append(f'row {i}: since_1972 must be true when year_min >= 1973')
            if y1 is not None and y1 <= 1971 and s72:
                errors.append(f'row {i}: since_1972 must be false when year_max <= 1971')
        if y0 is None and y1 is None and rec.get('entity_type') != 'zone':
            warnings.append(f'row {i}: no date at all for {pid}')
        lev = rec.get('evidence_level')
        if lev in ('B', 'C') and not rec.get('source'):
            errors.append(f'row {i}: evidence level {lev} requires a source')
        if lev == 'A' and not rec.get('image_check'):
            errors.append(f'row {i}: evidence level A requires image_check')
        if rec.get('status') == 'retracted' and not rec.get('remarks'):
            errors.append(f'row {i}: a retracted entry must explain why in remarks')
        if lev in ('B', 'C') and not rec.get('url'):
            warnings.append(f'row {i}: no url for {pid}')
        nov, ex = rec.get('novelty'), rec.get('existence')
        if nov and nov != 'known' and not rec.get('prior_mentions_checked'):
            errors.append(f'row {i}: novelty {nov} requires prior_mentions_checked (date and sources searched)')
        if ex == 'published' and nov and nov != 'known':
            errors.append(f'row {i}: a published entry must have novelty = known')
        if ex == 'first_described_here' and nov == 'known':
            errors.append(f'row {i}: an entry first described here cannot have novelty = known')
        if nov in ('first_report', 'first_scientific_report') and lev != 'A':
            errors.append(f'row {i}: a first report must be checked on dated images (evidence level A)')
    # entries are never deleted
    if os.path.exists(REGISTRY):
        reg = [l.strip() for l in open(REGISTRY, encoding='utf-8') if l.strip() and not l.startswith('#')]
        for pid in reg:
            if pid not in seen:
                errors.append(f'id_registry: {pid} was issued but is missing from the catalogue (mark it retracted instead of deleting it)')
        for pid in seen:
            if pid not in reg:
                errors.append(f'id_registry: {pid} is not registered (add it to data/id_registry.txt in the same change)')
    else:
        errors.append('data/id_registry.txt is missing')
    check_other_csvs(errors)
    check_confirming(errors, {r.get('persistent_id'): r for r in rows})
    for w in warnings:
        print('warning:', w)
    for e in errors:
        print('error:', e)
    ok = not errors and not (strict and warnings)
    print(f'{len(rows)} entries, {len(errors)} errors, {len(warnings)} warnings: ' + ('valid' if ok else 'NOT valid'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
