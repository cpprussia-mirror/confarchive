import sys, os, json, time, urllib.parse, urllib.request

QUERIES = [
    ('izmailovo', 'гостиница Измайлово Альфа, Измайловское шоссе, Москва'),
    ('pribaltiyskaya', 'Park Inn by Radisson Прибалтийская, улица Кораблестроителей 14, Санкт-Петербург'),
    ('borodino', 'отель Бородино, Русаковская улица 13, Москва'),
    ('radisson_royal', 'Radisson Royal Hotel, Кутузовский проспект 2/1, Москва'),
    ('pulkovskaya', 'Cosmos Pulkovskaya, площадь Победы 1, Санкт-Петербург'),
    ('red_october', 'Берсеневская набережная 6, Москва'),
    ('lomonosov', 'Раменский бульвар 1, Москва'),
    ('monarch', 'Ленинградский проспект 31А, Москва'),
    ('holiday_inn_sokolniki', 'Русаковская улица 24, Москва'),
]

UA = 'cpprussia-archive-mirror/1.0 (contact: archive@example.org)'
out = {}
for key, q in QUERIES:
    url = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode({'q': q, 'format': 'jsonv2', 'limit': 1, 'addressdetails': 1})
    req = urllib.request.Request(url, headers={'User-Agent': UA, 'Accept-Language': 'ru'})
    try:
        data = json.loads(urllib.request.urlopen(req, timeout=30).read().decode('utf-8'))
    except Exception as e:
        print(key, 'ERR', e); time.sleep(1.2); continue
    if data:
        d = data[0]
        out[key] = {'lat': float(d['lat']), 'lon': float(d['lon']), 'display': d.get('display_name', '')}
        print(key, out[key]['lat'], out[key]['lon'], out[key]['display'][:90])
    else:
        print(key, 'NOT FOUND')
    time.sleep(1.2)
json.dump(out, open('data/geocode.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
