# -*- coding: utf-8 -*-
import sys, os, re, json
from concurrent.futures import ThreadPoolExecutor
from lxml import html as LH
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, '_work'))
from fetch2 import fetch_raw

D = json.load(open('data/talks/2018.json', encoding='utf-8'))
RU = json.load(open('data/talks2018ru.json', encoding='utf-8'))

def txt(el):
    return re.sub(r'\s+', ' ', el.text_content()).strip() if el is not None else ''

def parse(h, base):
    doc = LH.fromstring(h)
    blocks = doc.xpath('//div[contains(@class,"cpp-b_block-text")]')
    blocks = [b for b in blocks if b.xpath('.//div[contains(@class,"speaker-name")]')]
    if not blocks:
        return None
    b = blocks[0]
    nm = b.xpath('.//div[contains(@class,"speaker-name")]')
    name = txt(nm[0]) if nm else ''
    bio = []
    for el in b.iter():
        if el.tag == 'hr':
            break
        if el.tag == 'p':
            t = txt(el)
            if t:
                bio.append(t)
    img = doc.xpath('//div[contains(@class,"sidetext-left")]//img')
    photo = ''
    if img:
        src = img[0].get('src', '')
        if src.startswith('..'):
            src = src[2:].lstrip('/')
        if src:
            photo = src if src.startswith('http') else 'https://2018.cppconf-piter.ru/' + src.lstrip('/')
    return {'name': name, 'bio': '\n\n'.join(bio), 'photo': photo}

def work(t):
    u = t['url']
    try:
        h, st, f = fetch_raw(u)
    except Exception:
        return None
    p = parse(h, u)
    if not p:
        return None
    p['id'] = u.rsplit('/', 1)[-1].replace('.html', '')
    p['talk_url'] = u
    p['name_fallback'] = t.get('speaker', '')
    ru = RU.get(u)
    if ru and ru.get('description'):
        p['name_ru'] = ru.get('speaker') or p['name']
    return p

out = []
with ThreadPoolExecutor(max_workers=6) as ex:
    for p in ex.map(work, D['talks']):
        if p:
            out.append(p)
json.dump(out, open('data/people_raw/2018.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('2018 people', len(out))
