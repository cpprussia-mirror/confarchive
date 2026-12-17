[![Build and deploy](https://github.com/cpprussia-mirror/confarchive/actions/workflows/pages.yml/badge.svg)](https://github.com/cpprussia-mirror/confarchive/actions/workflows/pages.yml)

# C++ Russia — архив конференции (зеркало)

Статическое зеркало архива C++ Russia 2015–2026: все сезоны, доклады, описания,
презентации, видеозаписи, спикеры, расписание и карта площадок.

**Сайт:** https://cpprussia-mirror.github.io/confarchive/

**Презентация «Судьба конференции и живость сообщества»:** https://cpprussia-mirror.github.io/confarchive/presentation/

Презентация — самодостаточный `mirror/presentation/index.html`: скрипты `countries.js` и
`logos.js` встроены в файл, поэтому он открывается в браузере напрямую, без сервера и
соседних файлов.

## Что внутри

```
mirror/                 готовый статический сайт (его и отдаёт GitHub Pages)
└── presentation/       HTML-презентация о сообществе (отдельная страница)
├── index.html          оболочка SPA
├── data.js             доклады, описания, темы, материалы
├── people.js           профили спикеров
├── venues.js           площадки и координаты
├── photos.js           фотоподборки по сезонам
└── assets/             стили и логика

site_build/             скрипты сборки данных
data/                   исходные JSON/HTML, из которых собирается сайт
_work/                  общие HTTP-хелперы для скраперов
```

## PowerPoint

- `pptx/CppRussia_community_2026_light.pptx` — светлая версия;
- `pptx/CppRussia_community_2026_dark.pptx` — тёмная версия в палитре HTML.

25 слайдов: 10 основных, хаб по годам, 14 годовых слайдов и 4 финальных.
Внутри 42 перехода между слайдами и 14 URL-ссылок; текст, таблица и диаграмма —
нативные, логотипы и фон карты — векторные EMF. Растровых изображений нет.

Пересборка:

```
python site_build/build_native_pptx.py
python site_build/build_native_pptx_dark.py
```

Для пересборки нужны LibreOffice (конвертация SVG → EMF) и каталоги
`pptx_render/vector` и `pptx_render/geo.json`.

## Локальный запуск

Открыть `mirror/index.html` можно напрямую, но встроенный YouTube-плеер на
`file://` не работает (ошибка 153 — YouTube не принимает origin `null`).
Чтобы плеер работал, поднимите локальный сервер:

```
cd mirror
serve.cmd            # Windows: http://localhost:8000/
# или
python -m http.server 8000
```

## Сборка данных

```
pip install lxml
python site_build/build_site_data.py
python site_build/build_people.py
python site_build/build_site_data.py
python site_build/build_venues.py
python site_build/build_photos.py
```

`build_site_data.py` запускается дважды: первый проход создаёт `data/site.json`,
второй — проставляет `personId` из свежего `data/people_map.json`.

## GitHub Pages

Workflow `.github/workflows/pages.yml` на каждый пуш в `main`:

1. ставит Python и `lxml`;
2. пересобирает `data.js`, `people.js`, `venues.js`, `photos.js`;
3. публикует содержимое `mirror/` на GitHub Pages.

Пуш в `main` → автоматическая пересборка и деплой. Ручной запуск —
вкладка **Actions → Build and deploy C++ Russia mirror → Run workflow**.


## Старый логотип C++ Russia с хохломой

Векторная реконструкция логотипа 2015 года с хохломской росписью —
`data/logos/old_cpprussia/` (SVG и EMF, посмотреть все варианты: `preview.html`).
Внутри полный и брендовый локапы, эмблема, орнамент, светлые варианты и тёмная плашка.


## Топ видео

Страница `#/ru/top` (или `#/en/top`) — самые популярные видео канала за всю
историю: топ-20 по просмотрам, лайкам и комментариям, с переключателем
«все видео / только C++ Russia». Данные лежат в `data/yt_stats.json` (снимок
YouTube от 17.12.2026), страница собирается скриптом `site_build/build_yt_top.py`
в `mirror/top.js`.

Полный отчёт: [`CppRussia_YouTube_top20.md`](CppRussia_YouTube_top20.md).

## Источники

- архив конференции: https://cppconf.ru/archive/
- YouTube-канал: https://www.youtube.com/@CppRussiaConf
- VK: https://vk.ru/cpp_russia
- Telegram-канал: https://t.me/cpprussia_channel

Сайт не копирует PDF, видео и фотографии: ссылки и изображения ведут на
первоисточники. Карта — OpenLayers + тайлы Esri (нужен интернет).

