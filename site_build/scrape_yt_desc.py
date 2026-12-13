# -*- coding: utf-8 -*-
import sys, os, re, json, time
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, '_work'))
from fetch import fetch

S = json.load(open('data/site.json', encoding='utf-8'))
ids = []
for e in S['editions']:
    for t in e['talks']:
        has_desc = (t['desc']['ru'] or t['desc']['en'] or '').strip()
        if t.get('youtube') and (not has_desc or e['id'] in ('2015', '2016', '2017')):
            ids.append(t['youtube'])
ids = sorted(set(ids))
print('videos to fetch', len(ids), flush=True)

def work(vid):
    try:
        h = fetch('https://www.youtube.com/watch?v=' + vid + '&hl=ru').decode('utf-8', 'replace')
    except Exception:
        return vid, None
    m = re.search(r'"shortDescription":"(.*?)","isCrawlable"', h, re.S)
    if not m:
        return vid, None
    try:
        desc = json.loads('"' + m.group(1) + '"')
    except Exception:
        desc = ''
    t = re.search(r'"title":"(.*?)","lengthSeconds"', h, re.S)
    title = ''
    if t:
        try: title = json.loads('"' + t.group(1) + '"')
        except Exception: title = ''
    return vid, {'desc': desc.strip(), 'title': title}

out = {}
with ThreadPoolExecutor(max_workers=5) as ex:
    for vid, d in ex.map(work, ids):
        if d:
            out[vid] = d
json.dump(out, open('data/yt_desc.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('saved', len(out))
