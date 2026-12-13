# -*- coding: utf-8 -*-
import sys, os, re, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, '_work'))
from fetch import fetch

EDITIONS = [('2019', '2019'), ('2019 Piter', '2019%20Piter'),
            ('2020 Moscow', '2020%20Moscow'), ('2020 Piter', '2020%20Piter'),
            ('2021', '2021'), ('2022', '2022'), ('2023', '2023'),
            ('2024', '2024'), ('2025', '2025'), ('2026', '2026')]
os.makedirs('data/schedule', exist_ok=True)

def extract(h):
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', h, re.S)
    if not m:
        return None
    try:
        d = json.loads(m.group(1))
    except Exception:
        return None
    return d.get('props', {}).get('pageProps', {}).get('talksByDay')

for name, slug in EDITIONS:
    try:
        h = fetch(f'https://cppconf.ru/archive/{slug}/schedule/days/').decode('utf-8', 'replace')
    except Exception as e:
        print(name, 'ERR', e); continue
    days = extract(h)
    if not days:
        print(name, 'no talksByDay'); continue
    out = []
    for day in days:
        tracks = []
        for t in day.get('tracks', []):
            tracks.append({'n': t.get('trackNumber'), 'ru': (t.get('trackTitle') or {}).get('ru', ''),
                           'en': (t.get('trackTitle') or {}).get('en', '')})
        slots = []
        def walk(node):
            if isinstance(node, dict):
                if 'talkStartTime' in node and 'talkId' in node:
                    slots.append({'id': str(node.get('talkId')),
                                  'start': node.get('talkStartTime', ''),
                                  'end': node.get('talkEndTime', ''),
                                  'track': node.get('trackNumber'),
                                  'title': {'ru': (node.get('name') or {}).get('ru', ''),
                                            'en': (node.get('name') or {}).get('en', '')}})
                else:
                    for v in node.values():
                        walk(v)
            elif isinstance(node, list):
                for v in node:
                    walk(v)
        walk(day.get('talks'))
        seen = set()
        uniq = []
        for s in slots:
            if (s['id'], s['start'], s['track']) in seen:
                continue
            seen.add((s['id'], s['start'], s['track']))
            uniq.append(s)
        out.append({'date': day.get('date', ''), 'format': day.get('format', ''),
                    'tracks': tracks, 'slots': uniq})
    json.dump(out, open(f'data/schedule/{name.replace(" ", "_")}.json', 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print(name, 'days', len(out), 'slots', sum(len(d['slots']) for d in out))
