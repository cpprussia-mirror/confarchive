import sys, os, re, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, '_work'))
from fetch import fetch

EDS = [('2019', '2019'), ('2019 Piter', '2019%20Piter'), ('2020 Moscow', '2020%20Moscow'),
       ('2020 Piter', '2020%20Piter'), ('2021', '2021'), ('2022', '2022'), ('2023', '2023'),
       ('2024', '2024'), ('2025', '2025'), ('2026', '2026')]

def walk(o, acc):
    if isinstance(o, dict):
        if 'city' in o and 'title' in o and 'address' in o and isinstance(o.get('city'), (str, dict)):
            acc.append(o)
        for v in o.values():
            walk(v, acc)
    elif isinstance(o, list):
        for v in o:
            walk(v, acc)

out = {}
for name, slug in EDS:
    try:
        h = fetch(f'https://cppconf.ru/archive/{slug}/').decode('utf-8', 'replace')
    except Exception as e:
        print(name, 'ERR', e); continue
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', h, re.S)
    items = []
    if m:
        try:
            d = json.loads(m.group(1))
            walk(d, items)
        except Exception:
            pass
    # dedupe
    seen = set(); uniq = []
    for it in items:
        key = json.dumps(it, ensure_ascii=False, sort_keys=True)
        if key in seen: continue
        seen.add(key); uniq.append(it)
    out[name] = uniq
    print(name, len(uniq))
    for it in uniq[:3]:
        print('   ', json.dumps(it, ensure_ascii=False)[:300])

json.dump(out, open('data/venues_raw.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
