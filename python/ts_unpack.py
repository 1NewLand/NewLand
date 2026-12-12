#!/usr/bin/env python3
"""Decode a time-series strip saved by the browser (result file of javascript_tool) into validation/series/<key>.png
and append its labels to validation/series/labels.json. Usage: ts_unpack.py <result.txt>"""
import base64, io, json, os, sys
from PIL import Image
raw = open(sys.argv[1], encoding='utf-8').read()
t = json.loads(raw)[0]['text']
t = t[:t.rfind('\n\n(captured')] if '(captured' in t else t
obj = json.loads(t); obj = json.loads(obj) if isinstance(obj, str) else obj
L = json.load(open('validation/series/labels.json')) if os.path.exists('validation/series/labels.json') else {}
for f in obj['files']:
    data = base64.b64decode(f['b64']); assert len(data) == f['n']
    key = f['name'].split('.')[0]
    Image.open(io.BytesIO(data)).convert('RGB').save(f'validation/series/{key}.png')
    L[key] = f['labels']; print(key, f['labels'])
json.dump(L, open('validation/series/labels.json', 'w'), indent=1, ensure_ascii=False)
