# -*- coding: utf-8 -*-
import json, os, re
from datetime import datetime, timezone
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

posts = json.load(open('data/tg_photos.json', encoding='utf-8'))

# edition -> (start, end) event window (photos may appear during/just after)
WINDOWS = {
    '2015': ('2015-02-27', '2015-03-01'),
    '2016': ('2016-02-26', '2016-02-28'),
    '2017': ('2017-02-23', '2017-02-26'),
    '2018': ('2018-04-19', '2018-04-23'),
    '2019': ('2019-04-19', '2019-04-22'),
    '2019 Piter': ('2019-10-31', '2019-11-03'),
    '2020 Moscow': ('2020-06-29', '2020-07-04'),
    '2020 Piter': ('2020-11-11', '2020-11-16'),
    '2021': ('2021-11-15', '2021-11-20'),
    '2022': ('2022-06-06', '2022-06-28'),
    '2023': ('2023-05-11', '2023-05-26'),
    '2024': ('2024-05-24', '2024-06-05'),
    '2025': ('2025-03-13', '2025-03-23'),
    '2026': ('2026-05-07', '2026-05-19'),
}
def pd(s):
    try:
        return datetime.fromisoformat(s.replace('Z', '+00:00')).date()
    except Exception:
        return None
WIN = {k: (datetime.fromisoformat(a).date(), datetime.fromisoformat(b).date()) for k, (a, b) in WINDOWS.items()}

def explicit_year(text):
    t = text.lower()
    m = re.search(r'c\+\+\s*russia\s*(20(?:1[5-9]|2[0-6]))', t) or re.search(r'#cpprussia\s*(20(?:1[5-9]|2[0-6]))', t) or re.search(r'cpprussia(20(?:1[5-9]|2[0-6]))', t)
    return m.group(1) if m else None

ANNOUNCE = re.compile(r'программ|расписан|регистрац|билет|прямой эфир|начало в|смотрите|подключайтесь', re.I)
PHOTOISH = re.compile(r'фот|как это было|спасибо|итоги|делимся|атмосфер|кадр', re.I)

by = {}
for p in posts:
    if not p['photos']:
        continue
    text = p.get('text', '')
    d = pd(p.get('date', ''))
    ed = explicit_year(text)
    if ed == '2020' and d:
        ed = '2020 Piter' if abs((d - WIN['2020 Piter'][0]).days) < abs((d - WIN['2020 Moscow'][0]).days) else '2020 Moscow'
    if not ed and d:
        for k, (a, b) in WIN.items():
            if a <= d <= b:
                ed = k
                break
    if not ed:
        continue
    if ANNOUNCE.search(text) and not PHOTOISH.search(text):
        continue
    if not (len(p['photos']) >= 2 or PHOTOISH.search(text)):
        continue
    by.setdefault(ed, [])
    seen = set()
    for src in p['photos']:
        if src in seen:
            continue
        seen.add(src)
        by[ed].append({'src': src, 'post': p['url'], 'text': text[:160], 'date': p.get('date', '')[:10]})

for k in by:
    by[k].sort(key=lambda x: x['date'], reverse=True)
    by[k] = by[k][:24]

out = {'generated': '2026-12-13', 'vk': 'https://vk.com/albums-77278886', 'editions': by}
js = 'window.CPPRUSSIA_PHOTOS = ' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n'
open('mirror/photos.js', 'w', encoding='utf-8').write(js)
print('editions', len(by), 'images', sum(len(v) for v in by.values()), 'bytes', len(js))
for k in sorted(by, key=lambda x: (x[:4], x)):
    print(' ', k, len(by[k]))
