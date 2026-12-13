# -*- coding: utf-8 -*-
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

D = json.load(open('data/final.json', encoding='utf-8')) if os.path.exists('data/final.json') else None
S = json.load(open('data/site.json', encoding='utf-8'))
editions = {e['id']: e for e in S['editions']}

PLACES = [
    dict(id='izmailovo', city='msk', lat=55.78985, lon=37.74953,
         ru='Гостиница «Измайлово-Альфа»', en='Izmailovo-Alfa Hotel',
         aru='Москва, Измайловское шоссе, 71А', aen='Moscow, Izmailovskoye shosse, 71A',
         editions=['2015'], yandex=''),
    dict(id='pribalt', city='spb', lat=59.93880, lon=30.21450,
         ru='Park Inn by Radisson «Прибалтийская»', en='Park Inn by Radisson Pribaltiyskaya',
         aru='Санкт-Петербург, ул. Кораблестроителей, 14', aen='Saint Petersburg, Korablestroiteley st., 14',
         editions=['2016', '2018'], yandex=''),
    dict(id='borodino', city='msk', lat=55.78395, lon=37.67332,
         ru='Отель «Бородино»', en='Borodino Hotel',
         aru='Москва, ул. Русаковская, 13, стр. 5', aen='Moscow, Rusakovskaya st., 13, bld. 5',
         editions=['2017'], yandex=''),
    dict(id='radisson', city='msk', lat=55.75148, lon=37.56559,
         ru='Конгресс-парк отеля Radisson Royal', en='Congress Park at Radisson Royal Hotel',
         aru='Москва, Кутузовский проспект, 2/1, стр. 1', aen='Moscow, Kutuzovsky prospect, 2/1, bld. 1',
         editions=['2019'], yandex=''),
    dict(id='pulkovo', city='spb', lat=59.84244, lon=30.31887,
         ru='Park Inn by Radisson «Пулковская» / Cosmos Pulkovskaya', en='Park Inn by Radisson Pulkovskaya / Cosmos Pulkovskaya',
         aru='Санкт-Петербург, площадь Победы, 1', aen='Saint Petersburg, Pobedy square, 1',
         editions=['2019 Piter', '2022'], yandex='https://yandex.ru/maps/-/CDeamCLf'),
    dict(id='startHub', city='msk', lat=55.74064, lon=37.60927,
         ru='Кластер «Красный Октябрь» / Start Hub', en='Red October / Start Hub',
         aru='Москва, Берсеневская набережная, 6, стр. 3', aen='Moscow, Bersenevskaya emb., 6, bld. 3',
         editions=['2023'], yandex=''),
    dict(id='lomonosov', city='msk', lat=55.69209, lon=37.51671,
         ru='Кластер «Ломоносов»', en='Lomonosov Cluster',
         aru='Москва, Раменский бульвар, 1', aen='Moscow, Ramensky boulevard, 1',
         editions=['2024'], yandex='https://yandex.com.ge/maps/-/CDFnrR5l'),
    dict(id='monarch', city='msk', lat=55.78350, lon=37.56000,
         ru='MonArch Moscow Hotel', en='MonArch Moscow Hotel',
         aru='Москва, Ленинградский проспект, 31А, стр. 1', aen='Moscow, Leningradsky prospect, 31A, bld. 1',
         editions=['2025'], yandex='https://yandex.ru/maps/org/1077032067'),
    dict(id='holiday', city='msk', lat=55.78745, lon=37.68115,
         ru='Holiday Inn Moscow Sokolniki', en='Holiday Inn Moscow Sokolniki',
         aru='Москва, ул. Русаковская, 24', aen='Moscow, Rusakovskaya st., 24',
         editions=['2026'], yandex='https://yandex.ru/maps/-/CLf-i26m'),
]

places = []
for p in PLACES:
    places.append({
        'id': p['id'], 'city': p['city'], 'lat': p['lat'], 'lon': p['lon'],
        'name': {'ru': p['ru'], 'en': p['en']},
        'address': {'ru': p['aru'], 'en': p['aen']},
        'editions': p['editions'],
        'yandex': p['yandex'],
    })

online = [e for e in ['2020 Moscow', '2020 Piter', '2021'] if e in editions]

out = {'places': places, 'online': online}
js = 'window.CPPRUSSIA_VENUES = ' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n'
open('mirror/venues.js', 'w', encoding='utf-8').write(js)
print('places', len(places), 'online', online, 'bytes', len(js))
