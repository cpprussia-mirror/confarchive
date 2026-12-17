# -*- coding: utf-8 -*-
import json, glob, os, re, time, random, threading, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
KEY = 'AIzaSyAO_FJ2SlqU8Q4STEHLGCilw_Y9_11qcW8'
CTX = {'client': {'clientName': 'MWEB', 'clientVersion': '2.20241201.00.00', 'hl': 'en', 'gl': 'US'}}

ids = {}
try:
    for v in json.load(open('data/channel_videos.json', encoding='utf-8'))['items']:
        ids[v['videoId']] = v.get('title', '')
except Exception:
    pass
for f in glob.glob('data/yt/*.json'):
    try:
        for v in json.load(open(f, encoding='utf-8'))['items']:
            ids.setdefault(v['videoId'], v.get('title', ''))
    except Exception:
        pass
try:
    S = json.load(open('data/site.json', encoding='utf-8'))
    for e in S['editions']:
        for t in e['talks']:
            if t.get('youtube'):
                ids.setdefault(t['youtube'], '')
except Exception:
    pass

print('unique videos', len(ids), flush=True)

stats = {}
if os.path.exists('data/yt_stats.json'):
    try:
        old = json.load(open('data/yt_stats.json', encoding='utf-8'))
        for k, v in old.items():
            if not v.get('error') and v.get('views') is not None:
                stats[k] = v
    except Exception:
        stats = {}

lock = threading.Lock()
done = 0

def fetch(vid):
    body = {'context': CTX, 'videoId': vid}
    url = 'https://www.youtube.com/youtubei/v1/next?key=' + KEY + '&prettyPrint=false'
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', 'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=45) as r:
                d = json.loads(r.read().decode('utf-8', 'replace'))
            break
        except Exception as e:
            if attempt == 3:
                return vid, {'error': str(e)[:120]}
            time.sleep(3 + attempt * 5 + random.random() * 3)
    s = json.dumps(d, ensure_ascii=False)
    mv = re.search(r'"value":\s*\{"runs":\s*\[\{"text":\s*"([\d,\.]+)"\}\]\},\s*"label":\s*\{"runs":\s*\[\{"text":\s*"Views"', s)
    ml = re.search(r'"likeCountIfIndifferent":\s*\{"likeCount":\s*\{"content":\s*"([\d,\.]+) likes"', s)
    mc = re.search(r'"title":\s*"Comments",\s*"subtitle":\s*"(\d+)"', s)
    def num(x):
        return int(x.replace(',', '').replace('.', '')) if x else 0
    return vid, {
        'views': num(mv.group(1) if mv else None),
        'likes': num(ml.group(1) if ml else None),
        'comments': int(mc.group(1)) if mc else 0,
    }

todo = [v for v in ids if v not in stats]
print('to fetch', len(todo), flush=True)

def work(vid):
    global done
    vid, d = fetch(vid)
    with lock:
        stats[vid] = d
        done += 1
        if done % 25 == 0 or done == len(todo):
            json.dump(stats, open('data/yt_stats.json', 'w', encoding='utf-8'), ensure_ascii=False)
            ok = sum(1 for x in stats.values() if not x.get('error'))
            print('progress', done, '/', len(todo), 'ok', ok, flush=True)
        time.sleep(0.1)

with ThreadPoolExecutor(max_workers=4) as ex:
    list(ex.map(work, todo))

json.dump(stats, open('data/yt_stats.json', 'w', encoding='utf-8'), ensure_ascii=False)
ok = sum(1 for x in stats.values() if not x.get('error'))
print('DONE total', len(stats), 'ok', ok, flush=True)
