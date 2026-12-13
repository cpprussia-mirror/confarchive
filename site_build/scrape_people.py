# -*- coding: utf-8 -*-
import sys, os, re, json, time
from concurrent.futures import ThreadPoolExecutor
from lxml import html as LH
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '_work'))
from fetch import fetch

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
os.makedirs('data/people_raw', exist_ok=True)

EDITIONS = [
    ('2019', '2019'), ('2019 Piter', '2019%20Piter'),
    ('2020 Moscow', '2020%20Moscow'), ('2020 Piter', '2020%20Piter'),
    ('2021', '2021'), ('2022', '2022'), ('2023', '2023'),
    ('2024', '2024'), ('2025', '2025'), ('2026', '2026'),
]

def get(url, tries=3):
    for i in range(tries):
        try:
            return fetch(url).decode('utf-8', 'replace')
        except Exception:
            time.sleep(1 + i * 2)
    return None

def txt(el):
    return re.sub(r'\s+', ' ', el.text_content()).strip() if el is not None else ''

def parse_person(h, base):
    doc = LH.fromstring(h)
    h1 = doc.xpath('//*[contains(@class,"personContent__heading")]')
    name = txt(h1[0]) if h1 else ''
    comp = doc.xpath('//*[contains(@class,"personContent__company")]')
    company = txt(comp[0]) if comp else ''
    bio_ps = doc.xpath('//*[contains(@class,"personContent__text")]//p')
    bio = '\n\n'.join(txt(p) for p in bio_ps if txt(p))
    img = doc.xpath('//*[contains(@class,"personContent__avatar")]//img')
    photo = ''
    if img:
        photo = img[0].get('src') or img[0].get('data-src') or ''
    talks = []
    for a in doc.xpath('//a[@href]'):
        href = a.get('href', '')
        m = re.search(r'/archive/([^/]+)/talks/(\d+)', href)
        if m:
            talks.append({'year_slug': m.group(1), 'talk_id': m.group(2)})
    seen = set()
    uniq = []
    for t in talks:
        k = (t['year_slug'], t['talk_id'])
        if k in seen:
            continue
        seen.add(k)
        uniq.append(t)
    return {'name': name, 'company': company, 'bio': bio, 'photo': photo, 'talks': uniq}

def work(job):
    ed, slug, hsh = job
    ru_url = f'https://cppconf.ru/archive/{slug}/persons/{hsh}/'
    en_url = f'https://cppconf.ru/en/archive/{slug}/persons/{hsh}/'
    ru = get(ru_url)
    if not ru:
        return hsh, None
    try:
        p = parse_person(ru, ru_url)
    except Exception:
        return hsh, None
    p['hash'] = hsh
    p['url'] = ru_url
    p['edition'] = ed
    en = get(en_url)
    if en:
        try:
            e = parse_person(en, en_url)
            p['name_en'] = e['name']
            p['company_en'] = e['company']
            p['bio_en'] = e['bio']
        except Exception:
            pass
    return hsh, p

only = sys.argv[1:] or None
for ed, slug in EDITIONS:
    if only and ed not in only:
        continue
    h = get(f'https://cppconf.ru/archive/{slug}/')
    if not h:
        print(ed, 'NO ARCHIVE')
        continue
    hashes = sorted(set(re.findall(r'/persons/([a-z0-9]{8,40})/', h)))
    print(ed, 'persons found', len(hashes), flush=True)
    out = {}
    jobs = [(ed, slug, x) for x in hashes]
    with ThreadPoolExecutor(max_workers=5) as ex:
        for hsh, p in ex.map(work, jobs):
            if p:
                out[hsh] = p
    json.dump(out, open(f'data/people_raw/{ed.replace(" ", "_")}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(ed, 'saved', len(out), flush=True)
