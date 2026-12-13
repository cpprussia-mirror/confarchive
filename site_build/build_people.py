# -*- coding: utf-8 -*-
import json, re, os, glob, hashlib
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

S = json.load(open('data/site.json', encoding='utf-8'))
EDITIONS = S['editions']

CYR = re.compile(r'[а-яА-Я]')
def norm(s):
    s = (s or '').lower().replace('ё', 'е')
    s = re.sub(r'[^0-9a-zа-я]+', ' ', s)
    return re.sub(r'\s+', ' ', s).strip()
def is_ru(s):
    return bool(CYR.search(s or ''))
def clean(s):
    s = (s or '').replace('\u2002', ' ').replace('\u00a0', ' ')
    s = re.sub(r'[ \t]+', ' ', s)
    return re.sub(r'\n{3,}', '\n\n', s).strip()

parent = {}
def find(x):
    parent.setdefault(x, x)
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x
def union(a, b):
    ra, rb = find(a), find(b)
    if ra != rb:
        parent[rb] = ra

BLACK = {'программный комитет c++ russia', 'c++ russia team', 'команда c++ russia',
         'организаторы', 'c++ russia', 'secret person', 'программный комитет'}

def is_black(name):
    n = norm(name)
    return (n in BLACK or n.startswith('программный комитет') or 'c++ russia team' in n
            or n.startswith('команда c++ russia') or n.startswith('организатор'))

def kr(name):
    n = norm(name)
    return ('ru:' + n) if n else None
def ke(name):
    n = norm(name)
    return ('en:' + n) if n else None

# ---------- seed from talks ----------
talk_names = []  # (edition, talk_id, [keys])
for e in EDITIONS:
    for t in e['talks']:
        ru = [s.get('name', '') for s in t.get('speakers', {}).get('ru', [])]
        en = [s.get('name', '') for s in t.get('speakers', {}).get('en', [])]
        keys = []
        for nm in ru:
            if is_black(nm): continue
            k = kr(nm)
            if k: find(k); keys.append(k)
        for nm in en:
            if is_black(nm): continue
            k = ke(nm)
            if k: find(k); keys.append(k)
        if len(ru) == len(en):
            for a, b in zip(ru, en):
                ka, kb = kr(a), ke(b)
                if ka and kb: union(ka, kb)
        talk_names.append((e['id'], str(t['id']), keys))

# ---------- person records ----------
records = []
for f in sorted(glob.glob('data/people_raw/*.json')):
    data = json.load(open(f, encoding='utf-8'))
    if isinstance(data, list):
        for p in data:
            name = clean(p.get('name') or p.get('name_fallback'))
            if is_black(name):
                continue
            name_ru = clean(p.get('name_ru') or '')
            bio = clean(p.get('bio'))
            ru = name_ru or (name if is_ru(name) else '')
            en = '' if is_ru(name) else name
            records.append({'name_ru': ru, 'name_en': en, 'company_ru': '', 'company_en': '',
                            'bio_ru': bio if is_ru(bio) else '', 'bio_en': '' if is_ru(bio) else bio,
                            'photo': p.get('photo', ''), 'edition': '2018',
                            'url': p.get('talk_url', ''),
                            'talks': [('2018', str(p.get('id')))]})
        continue
    for hsh, p in data.items():
        name = clean(p.get('name'))
        if is_black(name) or is_black(p.get('name_en')):
            continue
        name_en = clean(p.get('name_en'))
        bio = clean(p.get('bio'))
        bio_en = clean(p.get('bio_en'))
        talks = []
        for t in p.get('talks', []):
            slug = (t.get('year_slug') or '').replace('%20', ' ')
            talks.append((slug, str(t.get('talk_id'))))
        records.append({'name_ru': name if is_ru(name) else (name_en or name),
                        'name_en': name_en or ('' if is_ru(name) else name),
                        'company_ru': clean(p.get('company')),
                        'company_en': clean(p.get('company_en')),
                        'bio_ru': bio if is_ru(bio) else '',
                        'bio_en': bio_en or ('' if is_ru(bio) else bio),
                        'photo': p.get('photo', ''), 'edition': p.get('edition', ''),
                        'url': p.get('url', ''),
                        'talks': talks})

for r in records:
    a = kr(r['name_ru']); b = ke(r['name_en'])
    if a: find(a)
    if b: find(b)
    if a and b: union(a, b)

# ---------- clusters ----------
clusters = defaultdict(lambda: {'names_ru': [], 'names_en': [], 'companies_ru': [], 'companies_en': [],
                                'bios_ru': [], 'bios_en': [], 'photos': [], 'urls': [], 'talks': set()})
for r in records:
    root = find(kr(r['name_ru'])) if r['name_ru'] else (find(ke(r['name_en'])) if r['name_en'] else None)
    if not root: continue
    c = clusters[root]
    if r['name_ru']: c['names_ru'].append(r['name_ru'])
    if r['name_en']: c['names_en'].append(r['name_en'])
    if r['company_ru']: c['companies_ru'].append((len(r['bio_ru']), r['company_ru']))
    if r['company_en']: c['companies_en'].append((len(r['bio_en']), r['company_en']))
    if r['bio_ru']: c['bios_ru'].append((len(r['bio_ru']), r['bio_ru']))
    if r['bio_en']: c['bios_en'].append((len(r['bio_en']), r['bio_en']))
    if r['photo']: c['photos'].append((r['edition'], r['photo']))
    if r.get('url'): c['urls'].append((r['edition'], r['url']))
    for talk in r['talks']:
        c['talks'].add(talk)

# talks -> cluster
for ed, tid, keys in talk_names:
    for k in keys:
        c = clusters[find(k)]
        c['talks'].add((ed, tid))
        c.setdefault('keys', set()).add(k)

# ensure clusters exist for keys with no records
for ed, tid, keys in talk_names:
    for k in keys:
        clusters[find(k)]

def capname(x):
    if not x: return x
    return ' '.join((w[:1].upper() + w[1:]) if w else w for w in x.split(' '))

def most_common(lst):
    if not lst: return ''
    counts = {}
    for x in lst: counts[x] = counts.get(x, 0) + 1
    return sorted(counts.items(), key=lambda kv: (-kv[1], -len(kv[0])))[0][0]
def longest(lst):
    if not lst: return ''
    return sorted(lst, key=lambda x: -x[0])[0][1]

talk_index = {e['id']: {str(t['id']) for t in e['talks']} for e in EDITIONS}

people = []
key_to_pid = {}
for root, c in clusters.items():
    name_ru = most_common(c['names_ru'])
    name_en = most_common(c['names_en'])
    if not name_ru and not name_en:
        # derive from keys
        for k in c.get('keys', []):
            nm = k.split(':', 1)[1]
            if k.startswith('ru:') and not name_ru: name_ru = nm
            if k.startswith('en:') and not name_en: name_en = nm
    if not name_ru and not name_en:
        continue
    if not name_ru: name_ru = name_en
    if not name_en: name_en = name_ru
    pid = hashlib.sha1((norm(name_ru) + '|' + norm(name_en)).encode('utf-8')).hexdigest()[:10]
    name_ru = capname(name_ru)
    name_en = capname(name_en)
    valid = []
    for (y, tid) in sorted(c['talks']):
        if y in talk_index and tid in talk_index[y]:
            valid.append({'y': y, 'id': tid})
    years = sorted({v['y'] for v in valid}, key=lambda x: (-int(x[:4]), x))
    photo = sorted(c['photos'], key=lambda x: x[0])[-1][1] if c['photos'] else ''
    src = sorted(c['urls'], key=lambda x: x[0])[-1][1] if c['urls'] else ''
    people.append({'id': pid, 'name': {'ru': name_ru, 'en': name_en},
                   'company': {'ru': longest(c['companies_ru']), 'en': longest(c['companies_en'])},
                   'bio': {'ru': longest(c['bios_ru']), 'en': longest(c['bios_en'])},
                   'photo': photo, 'url': src, 'years': years, 'talks': valid})
    for k in c.get('keys', []):
        key_to_pid[k] = pid
    for nm in c['names_ru']: key_to_pid['ru:' + norm(nm)] = pid
    for nm in c['names_en']: key_to_pid['en:' + norm(nm)] = pid

json.dump(key_to_pid, open('data/people_map.json', 'w', encoding='utf-8'), ensure_ascii=False)
people.sort(key=lambda p: (p['name']['ru'] or p['name']['en']))
out = {'generated': '2026-12-13', 'count': len(people), 'people': people}
js = 'window.CPPRUSSIA_PEOPLE = ' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n'
open('mirror/people.js', 'w', encoding='utf-8').write(js)
print('people', len(people), 'map keys', len(key_to_pid), 'bytes', len(js))
print('with bio ru', sum(1 for p in people if p['bio']['ru']), 'with photo', sum(1 for p in people if p['photo']),
      'with years', sum(1 for p in people if p['years']), 'no years', sum(1 for p in people if not p['years']))
