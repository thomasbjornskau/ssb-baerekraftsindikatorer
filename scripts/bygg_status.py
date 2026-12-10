"""Bygger status/index.html fra scripts/status_mal.html og data/indikatorer.json.

Bruk (fra rotmappen i repoet): python3 scripts/bygg_status.py
"""
import json, pathlib
rot = pathlib.Path(__file__).resolve().parent.parent
data = json.loads((rot / 'data' / 'indikatorer.json').read_text(encoding='utf-8'))
mal = (rot / 'scripts' / 'status_mal.html').read_text(encoding='utf-8')
innhold = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
side = mal.replace('__DATA__', innhold).replace('__DATO__', data['meta'].get('dato', ''))
(rot / 'status' / 'index.html').write_text(side, encoding='utf-8')
print(f"status/index.html bygd med {len(data['indikatorer'])} indikatorer (data per {data['meta'].get('dato', '?')})")
