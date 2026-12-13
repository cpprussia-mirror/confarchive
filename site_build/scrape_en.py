import sys, json, re, time, os
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, '_work')
from scrape_cppconf import parse_talk
from fetch import fetch

D = json.load(open('data/matched.json', encoding='utf-8'))
os.makedirs('data/en', exist_ok=True)

EDITIONS = [y for y in D if y not in ('2018',)]

def talk_id(path):
    m = re.search(r'/talks/(\d+)', path)
    return m.group(1) if m else None

def slug_of(path):
    m = re.match(r'/archive/([^/]+)/talks/', path)
    return m.group(1) if m else None

def get(url):
    for i in range(3):
        try:
            return fetch(url).decode('utf-8', 'replace')
        except Exception:
            time.sleep(1 + i)
    return None

for ed in EDITIONS:
    out = {}
    jobs = []
    for t in D[ed]:
        tid = talk_id(t.get('path', ''))
        slug = slug_of(t.get('path', ''))
        if not tid or not slug:
            continue
        jobs.append((tid, slug, t))
    def work(job):
        tid, slug, t = job
        url = f'https://cppconf.ru/en/archive/{slug}/talks/{tid}/'
        h = get(url)
        if not h:
            return tid, None
        try:
            p = parse_talk(h, url)
        except Exception:
            return tid, None
        txt = re.sub(r'<[^>]+>', ' ', h)
        p['talk_lang'] = 'EN' if 'In English' in txt else ('RU' if 'In Russian' in txt else '')
        return tid, p
    with ThreadPoolExecutor(max_workers=6) as ex:
        for tid, p in ex.map(work, jobs):
            if p:
                out[tid] = p
    json.dump(out, open(f'data/en/{ed.replace(" ", "_")}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(ed, len(out), 'of', len(jobs), flush=True)
