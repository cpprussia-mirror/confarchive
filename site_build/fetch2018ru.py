import sys, json, re
sys.path.insert(0, '_work')
from fetch2 import fetch_raw

D = json.load(open('data/talks/2018.json', encoding='utf-8'))
out = {}
for t in D['talks']:
    u = t['url']
    if not u.endswith('.html'):
        continue
    ru = u[:-5] + '-lang=ru.html'
    try:
        h, st, f = fetch_raw(ru)
    except Exception:
        h = None
    if not h:
        continue
    from lxml import html as LH
    doc = LH.fromstring(h)
    h1 = doc.xpath('//h1')
    title = re.sub(r'\s+', ' ', h1[0].text_content()).strip() if h1 else ''
    blocks = doc.xpath('//div[contains(@class,"cpp-b_block-text")]')
    blocks = [b for b in blocks if b.xpath('.//div[contains(@class,"speaker-name")]')]
    desc = ''
    spk = ''
    if blocks:
        b = blocks[0]
        nm = b.xpath('.//div[contains(@class,"speaker-name")]')
        spk = re.sub(r'\s+', ' ', nm[0].text_content()).strip() if nm else ''
        parts = []
        after = False
        for el in b.iter():
            if el.tag == 'hr':
                after = True
                continue
            if after and el.tag == 'p':
                parts.append(re.sub(r'\s+', ' ', el.text_content()).strip())
        desc = '\n\n'.join([p for p in parts if p])
    out[u] = {'title': title, 'description': desc, 'speaker': spk}
    print('.', end='', flush=True)
json.dump(out, open('data/talks2018ru.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('\n', len(out))
