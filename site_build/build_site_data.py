# -*- coding: utf-8 -*-
import json, re, os, glob
from lxml import html as LH

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

D = json.load(open('data/matched.json', encoding='utf-8'))
RU2018 = json.load(open('data/talks2018ru.json', encoding='utf-8'))
EN = {}
for f in glob.glob('data/en/*.json'):
    key = os.path.basename(f)[:-5]
    EN[key] = json.load(open(f, encoding='utf-8'))

PLINFO = {}
for f in glob.glob('data/yt/*.json'):
    j = json.load(open(f, encoding='utf-8'))
    PLINFO[j['playlistId']] = j

PL_EN = {
    'C++ Russia 2022: Community Day & активности из главной студии': 'C++ Russia 2022: Community Day & main studio activities',
    'C++ Russia 2021: Community Day & активности из главной студии': 'C++ Russia 2021: Community Day & main studio activities',
    'C++ Russia 2020 Moscow: открытый плейлист': 'C++ Russia 2020 Moscow: open playlist',
    'C++ Russia 2019 Piter: открытый плейлист': 'C++ Russia 2019 Piter: open playlist',
    'C++ Russia 2019: лучшее': 'C++ Russia 2019: best of',
    'C++ Russia 2020 Piter: партнерские доклады': 'C++ Russia 2020 Piter: partner talks',
    'C++ Russia 2022: партнерские доклады': 'C++ Russia 2022: partner talks',
    'C++ Russia 2024: партнерские доклады': 'C++ Russia 2024: partner talks',
    'C++ Russia: доклады Антона Полухина': 'C++ Russia: Anton Polukhin talks',
    'Константин Владимиров на C++ Russia': 'Konstantin Vladimirov at C++ Russia',
    'Избранное с C++ Russia': 'Best of C++ Russia',
}

# Official VK Video playlists. The count is the number of unique videos
# currently returned by the album (not the raw number of entries: some
# playlists contain the same video twice).
VK_PLAYLISTS = {
    '2026': ('C++ Russia 2026', '35', 44),
    '2025': ('C++ Russia 2025', '34', 43),
    '2024': ('C++ Russia 2024', '32', 49),
    '2020 Moscow': ('C++ Russia 2020 Moscow: открытый плейлист', '14', 32),
    '2019 Piter': ('C++ Russia 2019 Piter: открытый плейлист', '15', 28),
    '2019': ('C++ Russia 2019: лучшее', '18', 24),
    '2018': ('C++ Russia 2018', '16', 34),
    '2017': ('C++ Russia 2017', '5', 26),
    '2016': ('C++ Russia 2016', '25', 25),
    '2015': ('C++ Russia 2015', '28', 14),
    '2023': ('C++ Russia 2023', '31', 16),
}

D2018DT = {}
try:
    _doc = LH.fromstring(open('data/site2018.html', encoding='utf-8', errors='replace').read())
    for _blk in _doc.xpath('//div[contains(@class,"cpp-b_talk")]'):
        _link = _blk.xpath('.//a[contains(@class,"talk-link")]/@href')
        if not _link:
            continue
        _slug = _link[0].rsplit('/', 1)[-1].replace('.html', '').replace('-lang=ru', '')
        _d = _blk.xpath('.//div[contains(concat(" ", normalize-space(@class), " "), " date ")]')
        _tr = _blk.xpath('.//div[contains(concat(" ", normalize-space(@class), " "), " track ")]')
        if _d and _tr:
            _dt = re.sub(r'\s+', ' ', _d[0].text_content()).strip() + ' · ' + re.sub(r'\s+', ' ', _tr[0].text_content()).strip()
            D2018DT[_slug] = _dt
except Exception:
    D2018DT = {}

META = {
    '2026': dict(
        dates_ru='7 мая 2026 · online; 16–17 мая 2026 · Москва', dates_en='May 7, 2026 · online; May 16–17, 2026 · Moscow',
        city_ru='Москва + online', city_en='Moscow + online',
        kind_ru='Страницы докладов на cppconf.ru: описание, тема, спикеры, PDF; видео — в официальном плейлисте и личном кабинете',
        kind_en='Talk pages on cppconf.ru: abstract, topic, speakers, PDF; video is in the official playlist and behind login',
        note_ru='Официальные плейлисты 2026 года: 44 уникальных видео на YouTube и VK. Пять воркшопов и мастер-классов не записывались: «Ускоряем LLM…» (части 1 и 2), live-разработка Linux-драйвера LCD1602 и «userver» (части 1 и 2). Lightning Talks не предполагалось публиковать.',
        note_en='The official 2026 playlists contain 44 unique videos on YouTube and VK. Five workshops/masterclasses were not recorded: “Accelerating LLM…” (parts 1 and 2), the live Linux LCD1602 driver session, and “userver” (parts 1 and 2). Lightning Talks was not intended for publication.',
        yt=[('C++ Russia 2026', 'PLZN9ZGiWZoZoT9Gm7xOTFlbfSQaFKNu3H')], vk='https://vk.ru/cpp_russia'),
    '2025': dict(
        dates_ru='13 марта 2025 · online; 20–21 марта 2025 · Москва', dates_en='March 13, 2025 · online; March 20–21, 2025 · Moscow',
        city_ru='Москва + online', city_en='Moscow + online',
        kind_ru='Страницы докладов на cppconf.ru: описание, тема, спикеры, PDF; видео — в личном кабинете',
        kind_en='Talk pages on cppconf.ru: abstract, topic, speakers, PDF; video is behind login',
        note_ru='', note_en='',
        yt=[('C++ Russia 2025', 'PLZN9ZGiWZoZo5mN-LsyGRfkTdHMEXDVEV')], vk='https://vk.ru/cpp_russia'),
    '2024': dict(
        dates_ru='24 мая 2024 · online; 2–3 июня 2024 · Москва', dates_en='May 24, 2024 · online; June 2–3, 2024 · Moscow',
        city_ru='Москва + online', city_en='Moscow + online',
        kind_ru='Страницы докладов на cppconf.ru: описание, тема, спикеры, PDF; видео — в личном кабинете',
        kind_en='Talk pages on cppconf.ru: abstract, topic, speakers, PDF; video is behind login',
        note_ru='Плейлист 2024 года скрыт из общего списка плейлистов канала, но доступен по прямой ссылке.',
        note_en='The 2024 playlist is hidden from the channel’s playlist list but is available via a direct link.',
        yt=[('C++ Russia 2024', 'PLZN9ZGiWZoZrKa4De7I9BrBbrfIG0grp2'),
            ('C++ Russia 2024: партнерские доклады', 'PLZN9ZGiWZoZo1iUGxmDNckOc2NZuvzlPL')], vk='https://vk.ru/cpp_russia'),
    '2023': dict(
        dates_ru='11–12 мая 2023 · online; 23–24 мая 2023 · Москва', dates_en='May 11–12, 2023 · online; May 23–24, 2023 · Moscow',
        city_ru='Москва + online', city_en='Moscow + online',
        kind_ru='Страницы докладов на cppconf.ru: описание, тема, спикеры, PDF; видео — в личном кабинете',
        kind_en='Talk pages on cppconf.ru: abstract, topic, speakers, PDF; video is behind login',
        note_ru='', note_en='',
        yt=[('C++ Russia 2023', 'PLZN9ZGiWZoZqrKqBSlz-qGb4AxduDe34-')], vk='https://vk.ru/cpp_russia'),
    '2022': dict(
        dates_ru='6–8 июня 2022 · online; 26 июня 2022 · Санкт-Петербург', dates_en='June 6–8, 2022 · online; June 26, 2022 · Saint Petersburg',
        city_ru='Санкт-Петербург + online', city_en='Saint Petersburg + online',
        kind_ru='Страницы докладов на cppconf.ru: описание, тема, спикеры, PDF; видео — в личном кабинете',
        kind_en='Talk pages on cppconf.ru: abstract, topic, speakers, PDF; video is behind login',
        note_ru='', note_en='',
        yt=[('C++ Russia 2022', 'PLZN9ZGiWZoZoNBjREyWqo3Etfc4JGnkMe'),
            ('Community Day 2022', 'PLZN9ZGiWZoZo4MvdepGdU-6HmGVCf46Eh'),
            ('Партнёрские доклады 2022', 'PLZN9ZGiWZoZqGpW06BGvOgson-ojSm1lT')], vk='https://vk.ru/cpp_russia'),
    '2021': dict(
        dates_ru='15–18 ноября 2021 · online', dates_en='November 15–18, 2021 · online',
        city_ru='online', city_en='online',
        kind_ru='Страницы докладов на cppconf.ru: описание, тема, спикеры, PDF; видео — в личном кабинете',
        kind_en='Talk pages on cppconf.ru: abstract, topic, speakers, PDF; video is behind login',
        note_ru='', note_en='',
        yt=[('C++ Russia 2021', 'PLZN9ZGiWZoZqIsJqUgmMznD68NSsyaAhy'),
            ('Community Day 2021', 'PLZN9ZGiWZoZq6RXvLRlA8kQpU45RxSVtX')], vk='https://vk.ru/cpp_russia'),
    '2020 Piter': dict(
        dates_ru='11–14 ноября 2020 · online', dates_en='November 11–14, 2020 · online',
        city_ru='online', city_en='online',
        kind_ru='Страницы докладов на cppconf.ru: описание, тема, спикеры, PDF; видео — в личном кабинете',
        kind_en='Talk pages on cppconf.ru: abstract, topic, speakers, PDF; video is behind login',
        note_ru='', note_en='',
        yt=[('C++ Russia 2020 Piter', 'PLZN9ZGiWZoZpzXS_y_1tZJW0OaL-HrU1F'),
            ('Партнёрские доклады 2020 Piter', 'PLZN9ZGiWZoZqni8MZeRQPvzL44lVhaEpO')], vk='https://vk.ru/cpp_russia'),
    '2020 Moscow': dict(
        dates_ru='29 июня — 2 июля 2020 · online', dates_en='June 29 – July 2, 2020 · online',
        city_ru='online', city_en='online',
        kind_ru='Страницы докладов на cppconf.ru: описание, тема, спикеры, PDF; видео — в личном кабинете',
        kind_en='Talk pages on cppconf.ru: abstract, topic, speakers, PDF; video is behind login',
        note_ru='', note_en='',
        yt=[('C++ Russia 2020 Moscow: открытый плейлист', 'PLZN9ZGiWZoZruMY-MlkAd-nHzdP9TfLRC')], vk='https://vk.ru/cpp_russia'),
    '2019 Piter': dict(
        dates_ru='31 октября — 1 ноября 2019 · Санкт-Петербург', dates_en='October 31 – November 1, 2019 · Saint Petersburg',
        city_ru='Санкт-Петербург', city_en='Saint Petersburg',
        kind_ru='Страницы докладов на cppconf.ru: описание, тема, спикеры, PDF',
        kind_en='Talk pages on cppconf.ru: abstract, topic, speakers, PDF',
        note_ru='На страницах докладов стоит пометка «Активность не записывалась», однако видео всё же опубликованы на YouTube — архив сайта просто не связан с плейлистом.',
        note_en='Talk pages say “no recording”, yet the videos are published on YouTube — the site archive is simply not linked to the playlist.',
        yt=[('C++ Russia 2019 Piter: открытый плейлист', 'PLZN9ZGiWZoZp8_XKK1WMcAt2Dr9-QkfU6')], vk='https://vk.ru/cpp_russia'),
    '2019': dict(
        dates_ru='19–20 апреля 2019 · Москва', dates_en='April 19–20, 2019 · Moscow',
        city_ru='Москва', city_en='Moscow',
        kind_ru='Страницы докладов на cppconf.ru: описание, тема, спикеры, PDF',
        kind_en='Talk pages on cppconf.ru: abstract, topic, speakers, PDF',
        note_ru='Полного плейлиста нет: на канале опубликована подборка «лучшее» из 24 видео. На страницах докладов стоит пометка «Активность не записывалась», хотя видео на YouTube есть.',
        note_en='There is no full playlist: the channel has a “best of” selection of 24 videos. Talk pages say “no recording”, although the videos exist on YouTube.',
        yt=[('C++ Russia 2019: лучшее', 'PLZN9ZGiWZoZo3hYXXOn6NZAi3YzUETzy2')], vk='https://vk.ru/cpp_russia'),
    '2018': dict(
        dates_ru='19–21 апреля 2018 · Санкт-Петербург', dates_en='April 19–21, 2018 · Saint Petersburg',
        city_ru='Санкт-Петербург', city_en='Saint Petersburg',
        kind_ru='Зеркало старого сайта 2018.cppconf-piter.ru: описания докладов и часть презентаций в PDF',
        kind_en='Mirror of the old site 2018.cppconf-piter.ru: talk abstracts and some PDFs',
        note_ru='На зеркале сайта ссылок на видео нет — только описания и PDF; видео нашлось в плейлисте канала.',
        note_en='The site mirror has no video links — only abstracts and PDFs; the videos were found in the channel playlist.',
        yt=[('C++ Russia 2018', 'PLZN9ZGiWZoZoFa2q0NqD6metQxavT2JYP')], vk='https://vk.ru/cpp_russia'),
    '2017': dict(
        dates_ru='23–25 февраля 2017 · Москва', dates_en='February 23–25, 2017 · Moscow',
        city_ru='Москва', city_en='Moscow',
        kind_ru='Только YouTube-плейлист (страниц докладов на cppconf.ru нет)',
        kind_en='YouTube playlist only (no talk pages on cppconf.ru)',
        note_ru='', note_en='',
        yt=[('C++ Russia 2017', 'PLZN9ZGiWZoZojYik8EdApUgPwa0YM3Yuz')], vk='https://vk.ru/cpp_russia'),
    '2016': dict(
        dates_ru='26–27 февраля 2016 · Санкт-Петербург', dates_en='February 26–27, 2016 · Saint Petersburg',
        city_ru='Санкт-Петербург', city_en='Saint Petersburg',
        kind_ru='Только YouTube-плейлист (страниц докладов на cppconf.ru нет)',
        kind_en='YouTube playlist only (no talk pages on cppconf.ru)',
        note_ru='', note_en='',
        yt=[('C++ Russia 2016', 'PLZN9ZGiWZoZp2olvWw-OysBHqIv2ufL3d')], vk='https://vk.ru/cpp_russia'),
    '2015': dict(
        dates_ru='27–28 февраля 2015 · Москва', dates_en='February 27–28, 2015 · Moscow',
        city_ru='Москва', city_en='Moscow',
        kind_ru='Только YouTube-плейлист (страниц докладов на cppconf.ru нет)',
        kind_en='YouTube playlist only (no talk pages on cppconf.ru)',
        note_ru='', note_en='',
        yt=[('C++ Russia 2015', 'PLZN9ZGiWZoZq3nObp2P8BJvsCc639tYSd')], vk='https://vk.ru/cpp_russia'),
}

CYR = re.compile(r'[а-яА-Я]')
def is_ru(s):
    return bool(CYR.search(s or ''))

SLIDE_RE = re.compile(r'^(slides? in (pdf|pptx?|ppt)|презентация\s*(pdf)?|slides?)$', re.I)
def clean_desc(s):
    s = (s or '').replace('\u2002', ' ').replace('\u00a0', ' ').strip()
    parts = [re.sub(r'\s+', ' ', p).strip() for p in re.split(r'\n\s*\n', s)]
    parts = [p for p in parts if p and not SLIDE_RE.match(p)]
    return '\n\n'.join(parts)

def has_site_video(t):
    st = (t.get('video_state') or '').lower()
    return ('авторизуйтесь' in st) or ('есть билет' in st)

def pdf_of(t):
    for m in t.get('materials', []):
        h = m.get('href', '')
        if h.lower().endswith('.pdf') or 'pdf' in m.get('text', '').lower():
            return h.replace('https://2018.cppconf-piter.ru/day-', 'https://2018.cppconf-piter.ru/talks/day-')
    return ''

def norm_spk(lst, key='name'):
    out = []
    for s in lst or []:
        n = (s.get(key) or '').strip()
        c = (s.get('company') or '').strip()
        if n:
            out.append({'name': n, 'company': c})
    return out

def parse_video_title(title):
    t = re.sub(r'^C\+\+\s*Russia\s*20\d\d\s*:\s*', '', title, flags=re.I)
    if ' | ' in t:
        spk, topic = t.split(' | ', 1)
    elif ', ' in t:
        spk, topic = t.split(', ', 1)
    else:
        spk, topic = '', t
    return spk.strip(), topic.strip()

editions = []
for y in META:
    m = META[y]
    talks = []
    if y in ('2015', '2016', '2017'):
        pid = m['yt'][0][1]
        items = PLINFO.get(pid, {}).get('items', [])
        for i, v in enumerate(items, 1):
            spk, topic = parse_video_title(v['title'])
            talks.append({
                'id': v['videoId'], 'kind': 'video',
                'title': {'ru': topic, 'en': topic},
                'desc': {'ru': '', 'en': ''},
                'speakers': {'ru': [{'name': spk, 'company': ''}] if spk else [],
                             'en': [{'name': spk, 'company': ''}] if spk else []},
                'date': '', 'duration': v.get('duration', ''),
                'youtube': v['videoId'], 'pdf': '', 'url': '', 'vk': '',
                'rec': None, 'lang': '', 'topics': {'ru': [], 'en': []},
                'type': {'ru': 'Видеозапись', 'en': 'Video'},
                'tags': {'ru': [], 'en': []}, 'materials': {'ru': [], 'en': []},
                'dateText': '', 'videoState': '', 'sourceRu': '', 'sourceEn': '',
                'ytDesc': '', 'ytDescLang': '',
            })
    elif y == '2018':
        for t in D['2018']:
            u = t.get('url', '')
            slug = u.rsplit('/', 1)[-1].replace('.html', '')
            base_title = t['title']
            base_desc = t.get('description', '')
            base_spk = t.get('speaker', '')
            ru_var = RU2018.get(u)
            base_is_ru = is_ru(base_title + ' ' + base_desc)
            tr = {'ru': '', 'en': ''}
            dr = {'ru': '', 'en': ''}
            sr = {'ru': [], 'en': []}
            if base_is_ru:
                tr['ru'] = (ru_var or {}).get('title') or base_title
                dr['ru'] = (ru_var or {}).get('description') or base_desc
                sp = (ru_var or {}).get('speaker') or base_spk
                sr['ru'] = [{'name': sp, 'company': ''}] if sp else []
            else:
                tr['en'], dr['en'] = base_title, base_desc
                sr['en'] = [{'name': base_spk, 'company': ''}] if base_spk else []
                if ru_var:
                    tr['ru'] = ru_var.get('title') or ''
                    dr['ru'] = ru_var.get('description') or ''
                    s2 = ru_var.get('speaker') or base_spk
                    sr['ru'] = [{'name': s2, 'company': ''}] if s2 else []
            dr['ru'] = clean_desc(dr['ru'])
            dr['en'] = clean_desc(dr['en'])
            talks.append({
                'id': slug, 'kind': 'talk',
                'title': tr, 'desc': dr, 'speakers': sr,
                'date': '', 'duration': t.get('match', {}).get('yt_duration', ''),
                'youtube': t.get('match', {}).get('yt', '') or '',
                'pdf': pdf_of(t), 'url': u, 'vk': '',
                'rec': None, 'lang': '', 'topics': {'ru': [], 'en': []},
                'type': {'ru': 'Доклад', 'en': 'Talk'},
                'tags': {'ru': [], 'en': []},
                'materials': {'ru': [{'href': m.get('href', ''), 'text': ('Презентация PDF' if (m.get('text', '').lower() == 'pdf') else m.get('text', ''))} for m in t.get('materials', [])],
                              'en': [{'href': m.get('href', ''), 'text': ('Slides (PDF)' if (m.get('text', '').lower() == 'pdf') else m.get('text', ''))} for m in t.get('materials', [])]},
                'dateText': D2018DT.get(slug, ''),
                'videoState': '',
                'sourceRu': (u[:-5] + '-lang=ru.html') if ru_var else (u if base_is_ru else ''),
                'sourceEn': u if not base_is_ru else '',
                'ytDesc': '', 'ytDescLang': '',
            })
    else:
        en_map = EN.get(y.replace(' ', '_'), {})
        for t in D[y]:
            tid = re.search(r'/talks/(\d+)', t.get('path', ''))
            tid = tid.group(1) if tid else t.get('path', '')
            e = en_map.get(tid, {})
            talks.append({
                'id': tid, 'kind': 'talk',
                'title': {'ru': t['title'], 'en': e.get('title') or t['title']},
                'desc': {'ru': t.get('description', ''), 'en': e.get('description', '')},
                'speakers': {'ru': norm_spk(t.get('speakers')), 'en': norm_spk(e.get('speakers')) or norm_spk(t.get('speakers'))},
                'date': t.get('datetime', ''),
                'duration': t.get('match', {}).get('yt_duration', ''),
                'youtube': t.get('match', {}).get('yt', '') or '',
                'pdf': pdf_of(t), 'url': t.get('url', ''), 'vk': t.get('vk', ''),
                'rec': has_site_video(t),
                'lang': e.get('talk_lang') or ('RU' if t.get('lang') == 'RU' else 'EN'),
                'topics': {'ru': t.get('topics', []), 'en': e.get('topics', [])},
                'type': {'ru': t.get('type', ''), 'en': e.get('type', '') or t.get('type', '')},
                'tags': {'ru': t.get('tags', []), 'en': e.get('tags', []) or t.get('tags', [])},
                'materials': {'ru': t.get('materials', []), 'en': e.get('materials', []) or t.get('materials', [])},
                'dateText': t.get('date_text', ''),
                'videoState': t.get('video_state', ''),
                'sourceRu': t.get('url', ''),
                'sourceEn': ('https://cppconf.ru/en/archive/' + y.replace(' ', '%20') + '/talks/' + tid + '/') if tid else '',
                'ytDesc': '', 'ytDescLang': '',
            })
    for x in talks:
        for k in ('ru', 'en'):
            x['desc'][k] = clean_desc(x['desc'][k])
        # language sanity: an "English" abstract full of Cyrillic is not a translation
        ru_d, en_d = x['desc']['ru'], x['desc']['en']
        cyr = lambda z: len(re.findall(r'[а-яА-Я]', z or ''))
        if en_d and cyr(en_d) > 20:
            x['desc']['en'] = ''
        if ru_d and len(ru_d) > 40 and cyr(ru_d) < 10:
            x['desc']['ru'] = ''
    ONLINE_YEARS = {'2020 Moscow', '2020 Piter', '2021'}
    for _t in talks:
        _t['fmt'] = 'online' if y in ONLINE_YEARS else 'offline'
    try:
        YTDESC = json.load(open('data/yt_desc.json', encoding='utf-8'))
    except Exception:
        YTDESC = {}
    for x in talks:
        if not x['youtube']:
            continue
        if (x['desc']['ru'] or x['desc']['en'] or '').strip():
            continue
        d = YTDESC.get(x['youtube'], {}).get('desc', '')
        if d:
            x['ytDesc'] = d
            x['ytDescLang'] = 'ru' if re.search(r'[а-яА-Я]', d) else 'en'
    # sort talks
    if y not in ('2015', '2016', '2017'):
        talks.sort(key=lambda x: (x['date'] or '', x['title']['ru']))
    stats = {
        'talks': len(talks),
        'videos': sum(1 for x in talks if x['youtube']),
        'pdfs': sum(1 for x in talks if x['pdf']),
        'rec': sum(1 for x in talks if x['rec']),
    }
    playlists = []
    for name, pid in m['yt']:
        if pid:
            info = PLINFO.get(pid, {})
            playlists.append({'title': name, 'titleEn': PL_EN.get(name, name), 'id': pid,
                              'count': info.get('count', 0),
                              'url': 'https://www.youtube.com/playlist?list=' + pid,
                              'platform': 'youtube'})
        else:
            playlists.append({'title': name, 'titleEn': name, 'id': '', 'count': 0, 'url': '', 'platform': 'youtube'})
    if y in VK_PLAYLISTS:
        vk_name, vk_album, vk_count = VK_PLAYLISTS[y]
        playlists.append({'title': vk_name, 'titleEn': PL_EN.get(vk_name, vk_name),
                          'id': '-77278886_' + vk_album, 'count': vk_count,
                          'url': 'https://vkvideo.ru/playlist/-77278886_' + vk_album,
                          'platform': 'vk'})
    about_ru = ''
    if y == '2018':
        try:
            _d = LH.fromstring(open('data/site2018.html', encoding='utf-8', errors='replace').read())
            _secs = _d.xpath('//section[contains(@class,"cpp-b_section")]')
            if _secs:
                _ps = [re.sub(r'\s+', ' ', p.text_content()).strip() for p in _secs[0].xpath('.//p')]
                about_ru = '\n\n'.join([p for p in _ps if len(p) > 40])
        except Exception:
            about_ru = ''
    _sched = None
    try:
        _sched = json.load(open('data/schedule/' + y.replace(' ', '_') + '.json', encoding='utf-8'))
    except Exception:
        _sched = None
    if _sched:
        _ids = {str(t['id']) for t in talks}
        _days = []
        for d in _sched:
            d['slots'] = [sl for sl in d.get('slots', []) if str(sl.get('id')) in _ids]
            if d['slots']:
                _days.append(d)
        _sched = _days or None
    _format = {'kind': 'online' if y in ONLINE_YEARS else 'offline', 'onlineDays': 0, 'offlineDays': 0}
    if _sched:
        _od = sum(1 for d in _sched if d.get('format') == 'online')
        _fd = len(_sched) - _od
        _format = {'kind': 'hybrid' if (_od and _fd) else ('online' if _od else 'offline'),
                   'onlineDays': _od, 'offlineDays': _fd}
        _byid = {str(t['id']): t for t in talks}
        for _d in _sched:
            _f = 'online' if _d.get('format') == 'online' else 'offline'
            for _sl in _d.get('slots', []):
                _t = _byid.get(str(_sl.get('id')))
                if _t is not None:
                    _t['fmt'] = _f
    editions.append({
        'id': y, 'year': int(y[:4]),
        'about': {'ru': about_ru, 'en': ''},
        'schedule': _sched,
        'format': _format,
        'dates': {'ru': m['dates_ru'], 'en': m['dates_en']},
        'city': {'ru': m['city_ru'], 'en': m['city_en']},
        'kind': {'ru': m['kind_ru'], 'en': m['kind_en']},
        'note': {'ru': m['note_ru'], 'en': m['note_en']},
        'archive': 'https://cppconf.ru/archive/' + y.replace(' ', '%20') + '/' if y not in ('2015', '2016', '2017', '2018') else (
            'https://2018.cppconf-piter.ru/' if y == '2018' else 'https://www.youtube.com/playlist?list=' + m['yt'][0][1]),
        'playlists': playlists,
        'vk': m['vk'],
        'stats': stats,
        'talks': talks,
    })

tot = sum(e['stats']['talks'] for e in editions)
vid = sum(e['stats']['videos'] for e in editions)
pdf = sum(e['stats']['pdfs'] for e in editions)
data = {
    'generated': '2026-12-13',
    'source': 'https://cppconf.ru/archive/',
    'totals': {'editions': len(editions), 'talks': tot, 'videos': vid, 'pdfs': pdf},
    'editions': editions,
}

# attach person ids if the people index is available
try:
    PMAP = json.load(open('data/people_map.json', encoding='utf-8'))
except Exception:
    PMAP = {}
def _pnorm(x):
    x = (x or '').lower().replace('ё', 'е')
    x = re.sub(r'[^0-9a-zа-я]+', ' ', x)
    return re.sub(r'\s+', ' ', x).strip()
for e in editions:
    for t in e['talks']:
        for lang in ('ru', 'en'):
            for sp in t['speakers'].get(lang, []):
                pid = PMAP.get(lang + ':' + _pnorm(sp.get('name', '')))
                if pid:
                    sp['personId'] = pid

json.dump(data, open('data/site.json', 'w', encoding='utf-8'), ensure_ascii=False)

os.makedirs('mirror', exist_ok=True)
js = 'window.CPPRUSSIA = ' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n'
open('mirror/data.js', 'w', encoding='utf-8').write(js)
print('editions', len(editions), 'talks', tot, 'videos', vid, 'pdfs', pdf, 'bytes', len(js))
for e in editions:
    print(e['id'], e['stats'])
