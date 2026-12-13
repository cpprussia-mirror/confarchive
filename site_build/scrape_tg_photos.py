# -*- coding: utf-8 -*-
import sys, os, re, json, time
from lxml import html as LH
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, os.path.join(ROOT, '_work'))
from fetch import fetch

BASE = 'https://t.me/s/cpprussia_channel'
url = BASE
seen = {}
pages = 0
while url and pages < 45:
    pages += 1
    try:
        h = fetch(url).decode('utf-8', 'replace')
    except Exception:
        break
    doc = LH.fromstring(h)
    msgs = doc.xpath('//div[contains(@class,"tgme_widget_message") and @data-post]')
    new = 0
    for m in msgs:
        post = m.get('data-post')
        mid = int(post.split('/')[-1])
        if mid in seen:
            continue
        new += 1
        txt_el = m.xpath('.//div[contains(@class,"tgme_widget_message_text")]')
        txt = re.sub(r'\s+', ' ', txt_el[0].text_content()).strip() if txt_el else ''
        photos = []
        for a in m.xpath('.//a[contains(@class,"tgme_widget_message_photo_wrap")]'):
            style = a.get('style', '')
            mm = re.search(r"background-image:url\('([^']+)'\)", style)
            if mm:
                photos.append(mm.group(1))
        tm = m.xpath('.//time/@datetime')
        seen[mid] = {'id': mid, 'text': txt, 'photos': photos, 'date': tm[0] if tm else '',
                     'url': 'https://t.me/cpprussia_channel/' + str(mid)}
    nxt = doc.xpath('//a[contains(@class,"tme_messages_more")]/@href')
    if not nxt:
        mm = re.search(r'href="(/s/cpprussia_channel\?before=(\d+))"', h)
        nxt = [mm.group(1)] if mm else []
    url = 'https://t.me' + nxt[0] if nxt else None
    print('page', pages, 'new', new, 'total', len(seen), flush=True)
    if new == 0:
        break
    time.sleep(0.3)

photos = [p for p in seen.values() if p['photos']]
json.dump(photos, open('data/tg_photos.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('posts with photos', len(photos), 'images', sum(len(p['photos']) for p in photos))
