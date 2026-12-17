# -*- coding: utf-8 -*-
import json, glob, os, html as H

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

SNAP = '2026-12-17'

stats = json.load(open('data/yt_stats.json', encoding='utf-8'))
titles = {}
try:
    for v in json.load(open('data/channel_videos.json', encoding='utf-8'))['items']:
        titles[v['videoId']] = v.get('title', '')
except Exception:
    pass
for f in glob.glob('data/yt/*.json'):
    try:
        for v in json.load(open(f, encoding='utf-8'))['items']:
            titles.setdefault(v['videoId'], v.get('title', ''))
    except Exception:
        pass

site = json.load(open('data/site.json', encoding='utf-8'))
meta = {}
for e in site['editions']:
    for t in e['talks']:
        yt = t.get('youtube')
        if yt:
            meta[yt] = {'edition': e['id'], 'talk': t['id']}

videos = []
for vid, s in stats.items():
    if s.get('error'):
        continue
    m = meta.get(vid)
    videos.append({
        'id': vid,
        'title': titles.get(vid) or s.get('title') or vid,
        'views': int(s.get('views') or 0),
        'likes': int(s.get('likes') or 0),
        'comments': int(s.get('comments') or 0),
        'edition': m['edition'] if m else '',
        'talk': m['talk'] if m else '',
        'archive': bool(m),
    })

def top(items, field, n=20):
    return sorted(items, key=lambda v: (v[field], v['views']), reverse=True)[:n]

all_v = videos
arch_v = [v for v in videos if v['archive']]

payload = {
    'generated': SNAP,
    'total': len(videos),
    'archive': len(arch_v),
    'totals': {
        'views': sum(v['views'] for v in videos),
        'likes': sum(v['likes'] for v in videos),
        'comments': sum(v['comments'] for v in videos),
    },
    'all': {k: top(all_v, k) for k in ('views', 'likes', 'comments')},
    'archiveTop': {k: top(arch_v, k) for k in ('views', 'likes', 'comments')},
}
json.dump(payload, open('data/yt_top.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
open('mirror/top.js', 'w', encoding='utf-8').write(
    'window.CPPRUSSIA_TOP = ' + json.dumps(payload, ensure_ascii=False, separators=(',', ':')) + ';\n')

def fmt(n):
    return f'{n:,}'.replace(',', ' ')

def md_table(items, field):
    lines = ['| # | Видео | Сезон | Просмотры | Лайки | Комментарии |', '|---:|---|---|---:|---:|---:|']
    for i, v in enumerate(items, 1):
        title = v['title'].replace('|', '\\|')
        link = f'[{title}](https://www.youtube.com/watch?v={v["id"]})'
        year = v['edition'] or '—'
        lines.append(f'| {i} | {link} | {year} | {fmt(v["views"])} | {fmt(v["likes"])} | {fmt(v["comments"])} |')
    return '\n'.join(lines)

def section(name, items_map):
    out = []
    out.append(f'### Больше всего просмотров\n\n{md_table(items_map["views"], "views")}\n')
    out.append(f'### Больше всего лайков\n\n{md_table(items_map["likes"], "likes")}\n')
    out.append(f'### Больше всего комментариев\n\n{md_table(items_map["comments"], "comments")}\n')
    return '\n'.join(out)

tv = payload['totals']
md = f'''# C++ Russia на YouTube: самые популярные видео

Снимок статистики: {SNAP}. Источник: канал [@CppRussiaConf](https://www.youtube.com/@CppRussiaConf)
и плейлисты конференции.

Всего видео: **{len(videos)}**, из них **{len(arch_v)}** — доклады C++ Russia,
остальные — C++ Siberia, интервью, дискуссии и прочие материалы канала.
Суммарно: **{fmt(tv["views"])}** просмотров, **{fmt(tv["likes"])}** лайков,
**{fmt(tv["comments"])}** комментариев.

Лайки для видео с 1000+ лайков взяты точными (из accessibility-подписи YouTube);
комментарии — как их показывает YouTube.

## Все видео канала ({len(videos)})

{section("all", payload["all"])}

## Только доклады C++ Russia ({len(arch_v)})

{section("archive", payload["archiveTop"])}
'''
open('CppRussia_YouTube_top20.md', 'w', encoding='utf-8').write(md)

print('videos', len(videos), 'archive', len(arch_v), 'views', tv['views'], 'likes', tv['likes'], 'comments', tv['comments'])
print('top view', payload['all']['views'][0]['title'], payload['all']['views'][0]['views'])
print('top like', payload['all']['likes'][0]['title'], payload['all']['likes'][0]['likes'])
print('top comment', payload['all']['comments'][0]['title'], payload['all']['comments'][0]['comments'])
