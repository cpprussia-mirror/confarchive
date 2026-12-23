/* C++ Russia archive — SPA (hash routing, RU/EN, light/dark) */
(function () {
  'use strict';

  var DATA = window.CPPRUSSIA;
  if (!DATA) return;

  var VENUES = window.CPPRUSSIA_VENUES || { places: [], online: [] };
  var PHOTOS = window.CPPRUSSIA_PHOTOS || { editions: {}, vk: '' };
  var PLACE_BY_EDITION = {};
  VENUES.places.forEach(function (p) { p.editions.forEach(function (id) { PLACE_BY_EDITION[id] = p; }); });
  var ONLINE = {};
  VENUES.online.forEach(function (id) { ONLINE[id] = 1; });

  var PEOPLE_DATA = window.CPPRUSSIA_PEOPLE || { people: [] };
  var PEOPLE = PEOPLE_DATA.people || [];
  var PERSON_BY_ID = {};
  PEOPLE.forEach(function (p) { PERSON_BY_ID[p.id] = p; });

  var byId = {};
  DATA.editions.forEach(function (e) { byId[e.id] = e; });

  var I18N = {
    ru: {
      skip: 'К содержанию',
      brandSub: 'архив 2015–2026',
      heroTitle: 'Архив конференции <em>C++ Russia</em>',
      heroLead: 'Все сезоны 2015–2026: доклады, описания, презентации и видеозаписи. Собрано из открытых источников и сведено в один каталог.',
      statEditions: 'конференций',
      statTalks: 'докладов',
      statVideos: 'видеозаписей',
      statPdfs: 'презентаций',
      searchPlaceholder: 'Найти доклад или спикера…',
      searchHint: 'Например: корутины, LLVM, Полухин',
      yearsTitle: 'Сезоны',
      yearsSub: 'выберите год',
      talks: 'доклады',
      videos: 'видео',
      pdfs: 'PDF',
      recordings: 'записи за логином',
      archive: 'Архив',
      openArchive: 'Открыть архив',
      playlists: 'Плейлисты',
      vk: 'VK',
      filterPlaceholder: 'Фильтр по названию или спикеру…',
      onlyVideo: 'Только с видео',
      found: 'Найдено',
      noResults: 'Ничего не найдено',
      noResultsHint: 'Попробуйте другой запрос или снимите фильтр.',
      back: 'Назад',
      talk: 'Доклад',
      talkPage: 'Страница доклада',
      video: 'Видео',
      presentation: 'Презентация',
      watchYt: 'Смотреть на YouTube',
      playHere: 'Смотреть здесь',
      playerHint: 'Плеер YouTube загрузится после нажатия',
      playerFileNote: 'Встроенный плеер YouTube требует http(s). Сайт открыт с диска (file://), поэтому видео откроется на YouTube в новой вкладке. Чтобы смотреть прямо на странице, запустите serve.cmd и откройте http://localhost:8000/.',
      copyLink: 'Скопировать ссылку',
      share: 'Поделиться',
      copied: 'Ссылка скопирована',
      copyYt: 'Ссылка на YouTube',
      ytCopied: 'Ссылка на YouTube скопирована',
      prev: 'Предыдущий',
      next: 'Следующий',
      allTalks: 'Все доклады года',
      home: 'Главная',
      speakers: 'Спикеры',
      duration: 'Длительность',
      noDescription: 'Описание не сохранилось.',
      translationMissing: 'Перевод недоступен — показан оригинал',
      speakers: 'Спикеры',
      allSpeakers: 'Все спикеры',
      topTitle: 'Топ видео',
      topLead: 'Самые популярные видео канала за всю историю: просмотры, лайки и комментарии.',
      galaxyTitle: 'Галактика C++Russia',
      galaxyLead: 'Связи между конференциями и митапами через общих спикеров. В центре — C++ Russia. Нажмите на планету, пучок дуг или найдите спикера.',
      galaxyLabel: 'Галактика C++Russia',
      showAllConferences: 'Показать все конференции',
      speakerScopeAll: 'Все доклады',
      speakerScopeRussia: 'Только C++Russia',
      speakerScopeHint: 'Выберите, какие доклады показать:',
      speakerCommunityEmpty: 'Докладов в выбранном срезе нет.',
      speakerOpenGalaxy: 'Открыть в галактике',
      speakerAliases: 'Также известен как:',
      topAllVideos: 'Все видео',
      topArchive: 'Только C++ Russia',
      topViews: 'Просмотры',
      topLikes: 'Лайки',
      topComments: 'Комментарии',
      topVideo: 'Видео',
      topSeason: 'Сезон',
      topSnapshot: 'Снимок статистики',
      topNote: function (total, archive) {
        return 'Всего ' + total + ' видео: ' + archive + ' докладов C++ Russia и ' + (total - archive) + ' других материалов канала (C++ Siberia, интервью, дискуссии).';
      },
      scheduleView: 'Расписание',
      listView: 'Список докладов',
      moscowTime: 'время московское',
      day: 'День',
      seasonSpeakers: 'Спикеры сезона',
      until: 'до',
      person: 'Спикер',
      biography: 'Биография',
      noBio: 'Биография не сохранилась.',
      noTalks: 'Докладов в архиве нет.',
      talksByYears: 'Выступления',
      searchSpeakers: 'Найти спикера…',
      allYears: 'Все годы',
      speakersCount: function (n) { return plural(n, 'спикер', 'спикера', 'спикеров'); },
      talksCountShort: function (n) { return plural(n, 'доклад', 'доклада', 'докладов'); },
      backToSpeakers: 'К списку спикеров',
      companyUnknown: '',
      originalProfile: 'Профиль на cppconf.ru',
      map: 'Карта',
      mapTitle: 'Карта конференций',
      mapLead: 'Все офлайн-площадки C++ Russia с 2015 по 2026 год: Москва и Санкт-Петербург. Нажмите на точку или карточку, чтобы увидеть годы и адрес.',
      allCities: 'Все города',
      moscow: 'Москва',
      spb: 'Санкт-Петербург',
      allYears: 'Все годы',
      venue: 'Место проведения',
      onlineVenue: 'онлайн',
      mapFallback: 'Карта не загрузилась (нужен интернет для тайлов OpenStreetMap). Ниже — список площадок.',
      openInYandex: 'Открыть в Яндекс.Картах',
      photos: 'Фотографии',
      photosVk: 'Фотоальбомы во VK',
      photosTg: 'Фото в Telegram',
      yearsAtVenue: 'годы',
      onMap: 'На карте',
      fmtOnline: 'Полностью онлайн',
      fmtOffline: 'Офлайн',
      fmtHybrid: function (od, fd) {
        return 'Гибрид: ' + od + ' ' + plural(od, 'онлайн-день', 'онлайн-дня', 'онлайн-дней') + ' + ' +
          fd + ' ' + plural(fd, 'офлайн-день', 'офлайн-дня', 'офлайн-дней');
      },
      online: 'онлайн',
      offline: 'офлайн',
      hybrid: 'гибрид',
      onlineDay: 'онлайн-день',
      offlineDay: 'офлайн-день',
      hybridDay: 'офлайн + онлайн',
      ytDescription: 'Описание с YouTube',
      pageRu: 'Страница (RU)',
      pageEn: 'Страница (EN)',
      topics: 'Темы',
      about: 'О проекте',
      aboutText: 'Зеркало архива C++ Russia: 14 сезонов, все доклады, описания и ссылки на записи. Источники: cppconf.ru, YouTube-канал @CppRussiaConf, VK и Telegram-канал конференции.',
      searchTitle: 'Поиск',
      resultsFor: 'Результаты по запросу',
      searchEmpty: 'Введите запрос — поиск идёт по названиям, спикерам и описаниям.',
      footerAbout: 'Неофициальное зеркало архива конференции C++ Russia. Собрано из публичных источников: cppconf.ru, YouTube-канала @CppRussiaConf и VK.',
      theme: 'Тема',
      search: 'Поиск',
      close: 'Закрыть',
      notFound: 'Страница не найдена',
      notFoundHint: 'Возможно, ссылка устарела. Вернитесь к списку сезонов.',
      talksCount: function (n) { return plural(n, 'доклад', 'доклада', 'докладов'); },
      videosCount: function (n) { return plural(n, 'видео', 'видео', 'видео'); },
      recordingsShort: 'запись на сайте',
      noVideo: 'без видео',
      year: 'Год',
      source: 'Источник',
      original: 'оригинал',
      langBadgeRu: 'RU',
      langBadgeEn: 'EN',
      fromPlaylist: 'из плейлиста'
    },
    en: {
      skip: 'Skip to content',
      brandSub: 'archive 2015–2026',
      heroTitle: 'The <em>C++ Russia</em> conference archive',
      heroLead: 'All seasons 2015–2026: talks, abstracts, slides and recordings. Collected from public sources and merged into a single catalog.',
      statEditions: 'conferences',
      statTalks: 'talks',
      statVideos: 'recordings',
      statPdfs: 'slide decks',
      searchPlaceholder: 'Find a talk or a speaker…',
      searchHint: 'Try: coroutines, LLVM, Polukhin',
      yearsTitle: 'Seasons',
      yearsSub: 'pick a year',
      talks: 'talks',
      videos: 'videos',
      pdfs: 'PDF',
      recordings: 'recordings behind login',
      archive: 'Archive',
      openArchive: 'Open archive',
      playlists: 'Playlists',
      vk: 'VK',
      filterPlaceholder: 'Filter by title or speaker…',
      onlyVideo: 'Only with video',
      found: 'Found',
      noResults: 'Nothing found',
      noResultsHint: 'Try another query or clear the filter.',
      back: 'Back',
      talk: 'Talk',
      talkPage: 'Talk page',
      video: 'Video',
      presentation: 'Slides',
      watchYt: 'Watch on YouTube',
      playHere: 'Play here',
      playerHint: 'The YouTube player loads after you click',
      playerFileNote: 'The embedded YouTube player requires http(s). The site is opened from disk (file://), so the video will open on YouTube in a new tab. To watch inline, run serve.cmd and open http://localhost:8000/.',
      copyLink: 'Copy link',
      share: 'Share',
      copied: 'Link copied',
      copyYt: 'YouTube link',
      ytCopied: 'YouTube link copied',
      prev: 'Previous',
      next: 'Next',
      allTalks: 'All talks of the year',
      home: 'Home',
      speakers: 'Speakers',
      duration: 'Duration',
      noDescription: 'No abstract available.',
      translationMissing: 'Translation unavailable — showing the original',
      speakers: 'Speakers',
      allSpeakers: 'All speakers',
      topTitle: 'Top videos',
      topLead: 'The most popular videos on the channel: views, likes and comments.',
      galaxyTitle: 'C++ Russia Galaxy',
      galaxyLead: 'Connections between conferences and meetups through shared speakers. C++ Russia is at the centre. Click a planet, an arc bundle, or find a speaker.',
      galaxyLabel: 'C++ Russia Galaxy',
      showAllConferences: 'Show all conferences',
      speakerScopeAll: 'All talks',
      speakerScopeRussia: 'C++ Russia only',
      speakerScopeHint: 'Choose which talks to show:',
      speakerCommunityEmpty: 'No talks in this selection.',
      speakerOpenGalaxy: 'Open in galaxy',
      speakerAliases: 'Also known as:',
      topAllVideos: 'All videos',
      topArchive: 'C++ Russia only',
      topViews: 'Views',
      topLikes: 'Likes',
      topComments: 'Comments',
      topVideo: 'Video',
      topSeason: 'Season',
      topSnapshot: 'Statistics snapshot',
      topNote: function (total, archive) {
        return total + ' videos in total: ' + archive + ' C++ Russia talks and ' + (total - archive) + ' other channel videos (C++ Siberia, interviews, discussions).';
      },
      scheduleView: 'Schedule',
      listView: 'Talk list',
      moscowTime: 'Moscow time',
      day: 'Day',
      seasonSpeakers: 'Season speakers',
      until: 'until',
      person: 'Speaker',
      biography: 'Biography',
      noBio: 'No biography available.',
      noTalks: 'No talks in the archive.',
      talksByYears: 'Talks',
      searchSpeakers: 'Find a speaker…',
      allYears: 'All years',
      speakersCount: function (n) { return n === 1 ? 'speaker' : 'speakers'; },
      talksCountShort: function (n) { return n === 1 ? 'talk' : 'talks'; },
      backToSpeakers: 'Back to speakers',
      companyUnknown: '',
      originalProfile: 'Profile on cppconf.ru',
      map: 'Map',
      mapTitle: 'Conference map',
      mapLead: 'Every offline C++ Russia venue from 2015 to 2026 in Moscow and Saint Petersburg. Click a pin or a card to see the years and address.',
      allCities: 'All cities',
      moscow: 'Moscow',
      spb: 'Saint Petersburg',
      allYears: 'All years',
      venue: 'Venue',
      onlineVenue: 'online',
      mapFallback: 'The map could not load (internet is required for OpenStreetMap tiles). The venue list is below.',
      openInYandex: 'Open in Yandex Maps',
      photos: 'Photos',
      photosVk: 'VK photo albums',
      photosTg: 'Photos on Telegram',
      yearsAtVenue: 'years',
      onMap: 'On the map',
      fmtOnline: 'Fully online',
      fmtOffline: 'Offline',
      fmtHybrid: function (od, fd) {
        return 'Hybrid: ' + od + ' online day' + (od === 1 ? '' : 's') + ' + ' + fd + ' offline day' + (fd === 1 ? '' : 's');
      },
      online: 'online',
      offline: 'offline',
      hybrid: 'hybrid',
      onlineDay: 'online day',
      offlineDay: 'offline day',
      hybridDay: 'offline + online',
      ytDescription: 'Description from YouTube',
      pageRu: 'Page (RU)',
      pageEn: 'Page (EN)',
      topics: 'Topics',
      about: 'About',
      aboutText: 'A mirror of the C++ Russia archive: 14 seasons, every talk, abstract and recording link. Sources: cppconf.ru, the @CppRussiaConf YouTube channel, VK and the conference Telegram channel.',
      searchTitle: 'Search',
      resultsFor: 'Results for',
      searchEmpty: 'Type a query — search covers titles, speakers and abstracts.',
      footerAbout: 'An unofficial mirror of the C++ Russia conference archive. Collected from public sources: cppconf.ru, the @CppRussiaConf YouTube channel and VK.',
      theme: 'Theme',
      search: 'Search',
      close: 'Close',
      notFound: 'Page not found',
      notFoundHint: 'The link may be outdated. Go back to the list of seasons.',
      talksCount: function (n) { return n === 1 ? 'talk' : 'talks'; },
      videosCount: function (n) { return n === 1 ? 'video' : 'videos'; },
      recordingsShort: 'recording on site',
      noVideo: 'no video',
      year: 'Year',
      source: 'Source',
      original: 'original',
      langBadgeRu: 'RU',
      langBadgeEn: 'EN',
      fromPlaylist: 'from playlist'
    }
  };

  function plural(n, one, few, many) {
    var m10 = n % 10, m100 = n % 100;
    if (m10 === 1 && m100 !== 11) return one;
    if (m10 >= 2 && m10 <= 4 && (m100 < 10 || m100 >= 20)) return few;
    return many;
  }

  var t = function (key) { return I18N[state.lang][key]; };
  var T = function (key) { var v = I18N[state.lang][key]; return typeof v === 'function' ? v.apply(null, [].slice.call(arguments, 1)) : v; };

  var state = {
    lang: 'ru',
    theme: 'light',
    route: null,
    searchOpen: false,
    yearFilter: '',
    onlyVideo: false
  };

  var app = document.getElementById('app');
  var yearNav = document.getElementById('yearNav');
  var toastEl = document.getElementById('toast');
  var searchbar = document.getElementById('searchbar');
  var searchInput = document.getElementById('searchInput');

  /* ---------------- utils ---------------- */
  function esc(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  }
  function pick(obj, lang) {
    if (!obj) return '';
    return obj[lang] || obj.ru || obj.en || '';
  }
  function otherLang(lang) { return lang === 'ru' ? 'en' : 'ru'; }

  function initials(name) {
    var parts = String(name || '').trim().split(/\s+/).filter(Boolean);
    if (!parts.length) return '?';
    return ((parts[0][0] || '') + (parts[1] ? parts[1][0] : '')).toUpperCase();
  }

  function avatarHTML(p, cls) {
    var nm = p ? pick(p.name, state.lang) : '';
    var img = p && p.photo ? '<img src="' + esc(p.photo) + '" alt="" loading="lazy" onerror="this.remove()">' : '';
    return '<span class="avatar ' + (cls || '') + '"><span class="avatar__ini">' + esc(initials(nm)) + '</span>' + img + '</span>';
  }

  function speakersHTML(list, lang) {
    if (!list || !list.length) return '';
    return list.map(function (s) {
      var inner = '<b>' + esc(s.name) + '</b>' + (s.company ? '<span>' + esc(s.company) + '</span>' : '');
      if (s.personId && PERSON_BY_ID[s.personId]) {
        return '<a class="spk" href="#/' + lang + '/person/' + encodeURIComponent(s.personId) + '">' +
          avatarHTML(PERSON_BY_ID[s.personId], 'avatar--sm') + '<span class="spk__txt">' + inner + '</span></a>';
      }
      return '<span class="spk"><span class="spk__txt">' + inner + '</span></span>';
    }).join('');
  }
  function speakersText(list) {
    if (!list || !list.length) return '';
    return list.map(function (s) { return s.name + (s.company ? ' (' + s.company + ')' : ''); }).join(', ');
  }

  function fmtDate(iso, lang) {
    if (!iso) return '';
    var d = new Date(iso);
    if (isNaN(d.getTime())) return '';
    try {
      return d.toLocaleDateString(lang === 'ru' ? 'ru-RU' : 'en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
    } catch (e) { return iso.slice(0, 10); }
  }

  function ytUrl(id, tsec) {
    return 'https://www.youtube.com/watch?v=' + id + (tsec ? '&t=' + tsec + 's' : '');
  }
  function ytShort(id, tsec) {
    return 'https://youtu.be/' + id + (tsec ? '?t=' + tsec : '');
  }
  function fmtTime(sec) {
    sec = parseInt(sec, 10) || 0;
    var h = Math.floor(sec / 3600), m = Math.floor((sec % 3600) / 60), s = sec % 60;
    return (h ? h + ':' + String(m).padStart(2, '0') : String(m)) + ':' + String(s).padStart(2, '0');
  }

  function toast(msg) {
    toastEl.textContent = msg;
    toastEl.classList.add('show');
    clearTimeout(toast._t);
    toast._t = setTimeout(function () { toastEl.classList.remove('show'); }, 2200);
  }

  function copy(text, okMsg) {
    function done() { toast(okMsg); }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () { fallback(); });
    } else { fallback(); }
    function fallback() {
      var ta = document.createElement('textarea');
      ta.value = text; ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select();
      try { document.execCommand('copy'); done(); } catch (e) {}
      document.body.removeChild(ta);
    }
  }

  function deepLink(edition, talk, lang, tsec) {
    var base = location.href.split('#')[0];
    var url = base + '#/' + lang + '/' + edition.id + '/' + encodeURIComponent(talk.id);
    if (tsec) url += '?t=' + tsec;
    return url;
  }

  function syncGalaxyFrame() {
    var f = document.getElementById('galaxyFrame');
    if (!f || !f.contentWindow) return;
    f.contentWindow.postMessage({ type: 'cppgraph:theme', theme: state.theme }, '*');
    f.contentWindow.postMessage({ type: 'cppgraph:lang', lang: state.lang }, '*');
  }

  /* ---------------- theme / lang ---------------- */
  function applyTheme(theme) {
    state.theme = theme;
    document.documentElement.setAttribute('data-theme', theme);
    try { localStorage.setItem('cpprussia.theme', theme); } catch (e) {}
    if (window.__setTiles) window.__setTiles();
    syncGalaxyFrame();
  }
  function initTheme() {
    var saved = null;
    try { saved = localStorage.getItem('cpprussia.theme'); } catch (e) {}
    var mql = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)');
    applyTheme(saved || (mql && mql.matches ? 'dark' : 'light'));
  }
  function applyLang(lang) {
    state.lang = lang;
    document.documentElement.setAttribute('lang', lang);
    document.getElementById('langBtn').textContent = lang === 'ru' ? 'EN' : 'RU';
    document.getElementById('langBtn').setAttribute('aria-label', lang === 'ru' ? 'Switch to English' : 'Переключить на русский');
    document.getElementById('searchInput').placeholder = t('searchPlaceholder');
    document.getElementById('brand').setAttribute('href', '#/' + lang);
    var mb = document.getElementById('mapBtn');
    if (mb) mb.setAttribute('href', '#/' + lang + '/map');
    var gb = document.getElementById('galaxyBtn');
    if (gb) {
      gb.setAttribute('href', '#/' + lang + '/galaxy');
      gb.setAttribute('aria-label', I18N[lang].galaxyLabel);
      gb.setAttribute('title', I18N[lang].galaxyLabel);
    }
    translateStatic();
    syncGalaxyFrame();
    try { localStorage.setItem('cpprussia.lang', lang); } catch (e) {}
  }
  function translateStatic() {
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      var k = el.getAttribute('data-i18n');
      if (I18N[state.lang][k]) el.textContent = I18N[state.lang][k];
    });
  }

  /* ---------------- router ---------------- */
  function parseHash() {
    var raw = location.hash.replace(/^#/, '');
    var qi = raw.indexOf('?');
    var query = '';
    if (qi >= 0) { query = raw.slice(qi + 1); raw = raw.slice(0, qi); }
    var parts = raw.split('/').filter(Boolean);
    var lang = (parts[0] === 'ru' || parts[0] === 'en') ? parts[0] : null;
    if (!lang) {
      var saved = null;
      try { saved = localStorage.getItem('cpprussia.lang'); } catch (e) {}
      lang = saved === 'en' ? 'en' : 'ru';
      parts.unshift(lang);
    }
    var route = { lang: lang, year: null, talkId: null, q: null, t: 0, path: parts, view: 'home', personId: null, speaker: null, speakerName: null, scope: null };
    if (parts[1] === 'search') {
      route.view = 'search';
      route.q = decodeURIComponent(parts[2] || '');
    } else if (parts[1] === 'speakers') {
      route.view = 'speakers';
    } else if (parts[1] === 'map') {
      route.view = 'map';
    } else if (parts[1] === 'top') {
      route.view = 'top';
    } else if (parts[1] === 'galaxy') {
      route.view = 'galaxy';
    } else if (parts[1] === 'speaker') {
      route.view = 'communitySpeaker';
      route.speakerName = decodeURIComponent(parts[2] || '');
    } else if (parts[1] === 'person') {
      route.view = 'person';
      route.personId = decodeURIComponent(parts[2] || '');
    } else if (parts[1]) {
      route.year = decodeURIComponent(parts[1]);
      if (parts[2] === 'speakers') route.view = 'yearSpeakers';
      else if (parts[2]) route.talkId = decodeURIComponent(parts[2]);
    }
    var m = /(?:^|&)t=(\d+)/.exec(query);
    if (m) route.t = parseInt(m[1], 10);
    var th = /(?:^|&)theme=(dark|light)/.exec(query);
    if (th) route.theme = th[1];
    var vw = /(?:^|&)view=(list|grid)/.exec(query);
    if (vw) route.sview = vw[1];
    var sp = /(?:^|&)speaker=([^&]*)/.exec(query);
    if (sp) {
      try { route.speaker = decodeURIComponent(sp[1].replace(/\+/g, ' ')); } catch (e) { route.speaker = sp[1]; }
    }
    var sc = /(?:^|&)scope=(all|cpprussia)/.exec(query);
    if (sc) route.scope = sc[1];
    return route;
  }

  function setHash(route, replace) {
    var parts = [route.lang];
    if (route.q != null) parts.push('search', encodeURIComponent(route.q));
    else if (route.view === 'speakers') parts.push('speakers');
    else if (route.view === 'map') parts.push('map');
    else if (route.view === 'top') parts.push('top');
    else if (route.view === 'galaxy') parts.push('galaxy');
    else if (route.view === 'communitySpeaker') parts.push('speaker', encodeURIComponent(route.speakerName || ''));
    else if (route.view === 'person') parts.push('person', encodeURIComponent(route.personId || ''));
    else if (route.year) {
      parts.push(encodeURIComponent(route.year));
      if (route.view === 'yearSpeakers') parts.push('speakers');
      else if (route.talkId) parts.push(encodeURIComponent(route.talkId));
    }
    var hash = '#/' + parts.join('/');
    var qs = [];
    if (route.t) qs.push('t=' + route.t);
    if (route.sview) qs.push('view=' + route.sview);
    if (route.speaker) qs.push('speaker=' + encodeURIComponent(route.speaker));
    if (route.scope) qs.push('scope=' + route.scope);
    if (qs.length) hash += '?' + qs.join('&');
    if (replace) history.replaceState(null, '', hash);
    else location.hash = hash;
    if (replace) { state.route = parseHash(); render(); }
  }

  function navigate(path, replace) {
    if (replace) history.replaceState(null, '', path);
    else location.hash = path;
    if (replace) { state.route = parseHash(); render(); }
  }

  function render() {
    var r = state.route = parseHash();
    if (r.theme) applyTheme(r.theme);
    applyLang(r.lang);
    renderYearNav(r);
    app.classList.toggle('main--wide', r.view === 'galaxy');
    if (r.view === 'search') renderSearch(r);
    else if (r.view === 'map') renderMap(r);
    else if (r.view === 'top') renderTop(r);
    else if (r.view === 'galaxy') renderGalaxy(r);
    else if (r.view === 'communitySpeaker') renderCommunitySpeaker(r);
    else if (r.view === 'speakers') renderSpeakers(r);
    else if (r.view === 'yearSpeakers') renderSpeakers(r, r.year);
    else if (r.view === 'person') renderPerson(r);
    else if (r.talkId && r.year) renderTalk(r);
    else if (r.year) renderYear(r);
    else renderHome(r);
    window.scrollTo({ top: 0, behavior: 'instant' in window ? 'instant' : 'auto' });
    document.title = pageTitle(r);
  }

  function pageTitle(r) {
    var base = 'C++ Russia';
    if (r.talkId && r.year) {
      var ed = byId[r.year];
      if (ed) {
        var talk = findTalk(ed, r.talkId);
        if (talk) return pick(talk.title, r.lang) + ' — ' + base + ' ' + ed.year;
      }
    }
    if (r.year) return base + ' ' + r.year + ' — ' + (r.lang === 'ru' ? 'архив' : 'archive');
    if (r.q) return (r.lang === 'ru' ? 'Поиск' : 'Search') + ': ' + r.q + ' — ' + base;
    if (r.view === 'map') return (r.lang === 'ru' ? 'Карта конференций' : 'Conference map') + ' — ' + base;
    if (r.view === 'top') return (r.lang === 'ru' ? 'Топ видео' : 'Top videos') + ' — ' + base;
    if (r.view === 'galaxy') return (r.lang === 'ru' ? 'Галактика C++Russia' : 'C++ Russia Galaxy') + ' — ' + base;
    if (r.view === 'communitySpeaker') return (r.lang === 'ru' ? 'Спикер' : 'Speaker') + ': ' + r.speakerName + ' — ' + base;
    if (r.view === 'speakers') return (r.lang === 'ru' ? 'Спикеры' : 'Speakers') + ' — ' + base;
    if (r.view === 'yearSpeakers') return (r.lang === 'ru' ? 'Спикеры' : 'Speakers') + ' ' + r.year + ' — ' + base;
    if (r.view === 'person') {
      var pp = PERSON_BY_ID[r.personId];
      if (pp) return pick(pp.name, r.lang) + ' — ' + base;
    }
    return base + ' — ' + (r.lang === 'ru' ? 'архив конференций 2015–2026' : 'conference archive 2015–2026');
  }

  function renderYearNav(r) {
    var html = DATA.editions.map(function (e) {
      var active = r.year === e.id ? ' class="active"' : '';
      var tag = editionTag(e);
      var lab = e.year + (tag ? ' ' + tag.charAt(0).toUpperCase() : '');
      return '<a href="#/' + r.lang + '/' + e.id + '"' + active + ' title="' + esc('C++ Russia ' + e.id) + '">' + lab + '</a>';
    }).join('');
    yearNav.innerHTML = html;
    var act = yearNav.querySelector('a.active');
    if (act && act.scrollIntoView) act.scrollIntoView({ block: 'nearest', inline: 'nearest' });
  }

  function fmtText(e, lang) {
    var f = e.format || { kind: 'offline', onlineDays: 0, offlineDays: 0 };
    if (f.kind === 'online') return t('fmtOnline');
    if (f.kind === 'hybrid') return T('fmtHybrid', f.onlineDays, f.offlineDays);
    return t('fmtOffline');
  }

  function fmtShort(kind) {
    if (kind === 'online') return t('online');
    if (kind === 'hybrid') return t('hybrid');
    return t('offline');
  }

  function editionTag(e) {
    var parts = String(e.id).split(' ');
    return parts.length > 1 ? parts.slice(1).join(' ') : '';
  }

  function findTalk(ed, id) {
    for (var i = 0; i < ed.talks.length; i++) if (String(ed.talks[i].id) === String(id)) return ed.talks[i];
    return null;
  }

  /* ---------------- views ---------------- */
  function renderHome(r) {
    var tot = DATA.totals;
    var html = '';
    html += '<section class="hero">';
    html += '<h1>' + t('heroTitle') + '</h1>';
    html += '<p>' + esc(t('heroLead')) + '</p>';
    html += '</section>';

    html += '<div class="stats">';
    html += stat(DATA.editions.length, t('statEditions'));
    html += stat(tot.talks, t('statTalks'));
    html += stat(tot.videos, t('statVideos'));
    html += stat(tot.pdfs, t('statPdfs'));
    html += '</div>';

    html += '<div class="home-search"><input id="homeSearch" type="search" placeholder="' + esc(t('searchPlaceholder')) + '" aria-label="' + esc(t('search')) + '"></div>';
    html += '<div class="links-row" style="margin:12px 0 4px"><a class="btn btn--primary" href="#/' + r.lang + '/speakers">' + esc(t('allSpeakers')) + ' · ' + PEOPLE.length + '</a>';
    html += '<a class="btn" href="#/' + r.lang + '/map">' + esc(t('mapTitle')) + '</a>';
    html += '<a class="btn" href="#/' + r.lang + '/top">' + esc(t('topTitle')) + '</a>';
    html += '<a class="btn" href="#/' + r.lang + '/galaxy">' + esc(t('galaxyTitle')) + '</a></div>';

    html += '<div class="section-title"><h2>' + esc(t('yearsTitle')) + '</h2><span>' + esc(t('yearsSub')) + '</span></div>';
    html += '<div class="yeargrid">';
    DATA.editions.forEach(function (e) {
      var pct = e.stats.talks ? Math.round(100 * e.stats.videos / e.stats.talks) : 0;
      var isVideoYear = e.talks.length && e.talks[0].kind === 'video';
      html += '<a class="yearcard" href="#/' + r.lang + '/' + e.id + '">';
      var tag = editionTag(e);
      html += '<div class="yearcard__top"><span class="yearcard__year">' + e.year + (tag ? '<span class="yearcard__tag">' + esc(tag) + '</span>' : '') + '</span><span class="yearcard__city">' + esc(pick(e.city, r.lang)) + '</span></div>';
      html += '<div class="yearcard__dates">' + esc(pick(e.dates, r.lang)) + '</div>';
      html += '<div class="yearcard__bar"><i style="width:' + pct + '%"></i></div>';
      var _fk = (e.format || {}).kind || 'offline';
      html += '<div class="yearcard__meta"><span class="fmt-tag fmt-tag--' + _fk + '">' + esc(fmtShort(_fk)) + '</span>';
      html += '<span><b>' + e.stats.talks + '</b> ' + esc(T(isVideoYear ? 'videosCount' : 'talksCount', e.stats.talks)) + '</span>';
      if (!isVideoYear) html += '<span><b>' + e.stats.videos + '</b> ' + esc(t('videos')) + '</span>';
      if (e.stats.pdfs) html += '<span><b>' + e.stats.pdfs + '</b> ' + esc(t('pdfs')) + '</span>';
      html += '</div></a>';
    });
    html += '</div>';

    html += '<div class="section-title"><h2>' + esc(t('about')) + '</h2></div>';
    html += '<p style="color:var(--muted);max-width:820px;margin:0">' + esc(t('aboutText')) + '</p>';

    app.innerHTML = html;
    var hs = document.getElementById('homeSearch');
    if (hs) hs.addEventListener('keydown', function (ev) {
      if (ev.key === 'Enter' && hs.value.trim()) navigate('#/' + state.lang + '/search/' + encodeURIComponent(hs.value.trim()));
    });
  }

  function stat(n, label) {
    return '<div class="stat"><b>' + n + '</b><span>' + esc(label) + '</span></div>';
  }

  function timeMsk(iso, lang) {
    var d = new Date(iso);
    if (isNaN(d.getTime())) return '';
    try {
      return d.toLocaleTimeString(lang === 'ru' ? 'ru-RU' : 'en-GB', { hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Moscow' });
    } catch (e) { return iso.slice(11, 16); }
  }

  function dayMsk(iso, lang) {
    var d = new Date(iso);
    if (isNaN(d.getTime())) return '';
    try {
      return d.toLocaleDateString(lang === 'ru' ? 'ru-RU' : 'en-GB', { weekday: 'short', day: 'numeric', month: 'long', timeZone: 'Europe/Moscow' });
    } catch (e) { return iso.slice(0, 10); }
  }

  function miniAvatars(talk, lang) {
    var list = (talk.speakers[lang] && talk.speakers[lang].length) ? talk.speakers[lang] : (talk.speakers.ru || talk.speakers.en || []);
    var seen = {}, out = '', cnt = 0;
    list.forEach(function (s) {
      var p = s.personId ? PERSON_BY_ID[s.personId] : null;
      if (!p || seen[p.id] || cnt >= 3) return;
      seen[p.id] = 1;
      cnt++;
      out += avatarHTML(p, 'avatar--xs');
    });
    return out ? '<span class="scard__people">' + out + '</span>' : '';
  }

  function schedCard(e, talk, lang, slot) {
    var end = slot && slot.end ? timeMsk(slot.end, lang) : '';
    return '<a class="scard" href="#/' + lang + '/' + e.id + '/' + encodeURIComponent(talk.id) + '">' +
      miniAvatars(talk, lang) +
      '<span class="scard__title">' + esc(pick(talk.title, lang)) + '</span>' +
      (end ? '<span class="scard__meta">' + esc(t('until')) + ' ' + esc(end) + '</span>' : '') +
      '</a>';
  }

  function scheduleHTML(e, lang) {
    var out = '<div class="sched">';
    e.schedule.forEach(function (day) {
      var slots = day.slots.filter(function (s) { return findTalk(e, s.id); });
      if (!slots.length) return;
      var tracks = (day.tracks && day.tracks.length) ? day.tracks.slice() : [];
      if (!tracks.length) {
        var nums = {};
        slots.forEach(function (s) { nums[s.track] = 1; });
        tracks = Object.keys(nums).sort(function (a, b) { return a - b; }).map(function (n) {
          return { n: Number(n), ru: 'Трек ' + n, en: 'Track ' + n };
        });
      }
      var times = [], seen = {};
      slots.forEach(function (s) {
        if (s.start && !seen[s.start]) { seen[s.start] = 1; times.push(s.start); }
      });
      times.sort(function (a, b) { return new Date(a) - new Date(b); });
      var _fkind = day.format === 'online' ? 'online' : (day.format === 'offline' ? 'offline' : 'hybrid');
      out += '<section class="sched-day sched-day--' + _fkind + '">';
      out += '<div class="sched-day__head"><h3>' + esc(dayMsk(day.date, lang)) + '</h3>';
      if (day.format) {
        var fl = day.format === 'online' ? t('onlineDay') : (day.format === 'offline' ? t('offlineDay') : t('hybridDay'));
        out += '<span class="badge badge--' + _fkind + '">' + esc(fl) + '</span>';
      }
      out += '</div>';
      out += '<div class="sched-scroll"><div class="sched-grid" style="grid-template-columns:64px repeat(' + tracks.length + ',minmax(170px,1fr))">';
      out += '<div></div>';
      var nameCounts = {};
      tracks.forEach(function (tr) {
        var nm = (lang === 'en' && tr.en) ? tr.en : (tr.ru || tr.en || ('Track ' + tr.n));
        nameCounts[nm] = (nameCounts[nm] || 0) + 1;
      });
      tracks.forEach(function (tr) {
        var name = (lang === 'en' && tr.en) ? tr.en : (tr.ru || tr.en || ('Track ' + tr.n));
        if (nameCounts[name] > 1) name += ' · ' + tr.n;
        out += '<div class="sched-track">' + esc(name) + '</div>';
      });
      times.forEach(function (tm) {
        out += '<div class="sched-time">' + esc(timeMsk(tm, lang)) + '</div>';
        tracks.forEach(function (tr) {
          var cell = slots.filter(function (s) { return s.start === tm && Number(s.track) === Number(tr.n); });
          out += '<div class="sched-cell' + (cell.length ? '' : ' sched-cell--empty') + '">';
          cell.forEach(function (s) {
            var talk = findTalk(e, s.id);
            if (talk) out += schedCard(e, talk, lang, s);
          });
          out += '</div>';
        });
      });
      out += '</div></div></section>';
    });
    out += '</div>';
    return out;
  }

  function renderYear(r) {
    var e = byId[r.year];
    if (!e) return renderNotFound(r);
    var talks = filterTalks(e, state.yearFilter, state.onlyVideo);
    var html = '';
    html += '<div class="crumbs"><a href="#/' + r.lang + '">' + esc(t('home')) + '</a><span>›</span><span>' + esc(e.id) + '</span></div>';
    html += '<div class="pagehead"><div>';
    html += '<h1>C++ Russia ' + esc(e.id) + '</h1>';
    html += '<div class="sub">' + esc(pick(e.dates, r.lang)) + '</div>';
    var _place = PLACE_BY_EDITION[e.id];
    if (_place) html += '<div class="sub venue-line"><b>' + esc(t('venue')) + ':</b> <a href="#/' + r.lang + '/map">' + esc(pick(_place.name, r.lang)) + ' — ' + esc(pick(_place.address, r.lang)) + '</a></div>';
    else if (ONLINE[e.id]) html += '<div class="sub venue-line"><b>' + esc(t('venue')) + ':</b> ' + esc(t('onlineVenue')) + '</div>';
    html += '<div class="badges">';
    html += '<span class="badge badge--fmt badge--' + ((e.format || {}).kind || 'offline') + '">' + esc(fmtText(e, r.lang)) + '</span>';
    var isVideoYear = e.talks.length && e.talks[0].kind === 'video';
    html += '<span class="badge badge--accent">' + e.stats.talks + ' ' + esc(T(isVideoYear ? 'videosCount' : 'talksCount', e.stats.talks)) + '</span>';
    if (!isVideoYear) html += '<span class="badge badge--ok">' + e.stats.videos + ' ' + esc(t('videos')) + '</span>';
    if (e.stats.pdfs) html += '<span class="badge">' + e.stats.pdfs + ' ' + esc(t('pdfs')) + '</span>';
    if (e.stats.rec) html += '<span class="badge badge--warn">' + e.stats.rec + ' ' + esc(t('recordings')) + '</span>';
    html += '</div></div>';
    html += '<div class="links-row"><a class="btn" href="' + esc(e.archive) + '" target="_blank" rel="noopener">' + esc(t('openArchive')) + '</a>';
    if (e.vk) html += '<a class="btn" href="' + esc(e.vk) + '" target="_blank" rel="noopener">' + esc(t('vk')) + '</a>';
    var ysp = PEOPLE.filter(function (p) { return p.years.indexOf(e.id) >= 0; }).length;
    if (ysp) html += '<a class="btn" href="#/' + r.lang + '/' + e.id + '/speakers">' + esc(t('seasonSpeakers')) + ' · ' + ysp + '</a>';
    html += '</div></div>';

    html += '<p style="color:var(--muted);font-size:14px;margin:10px 0 0;max-width:860px">' + esc(pick(e.kind, r.lang)) + '</p>';
    var about = e.about ? pick(e.about, r.lang) : '';
    if (about) html += '<div class="edition-about">' + about.split(/\n\n+/).map(function (x) { return '<p>' + esc(x) + '</p>'; }).join('') + '</div>';

    var _photos = (PHOTOS.editions && PHOTOS.editions[e.id]) || [];
    if (_photos.length) {
      html += '<div class="section-title"><h2>' + esc(t('photos')) + '</h2><span>' + _photos.length + '</span></div>';
      html += '<div class="gallery">' + _photos.slice(0, 12).map(function (ph) {
        return '<a class="shot" href="' + esc(ph.post) + '" target="_blank" rel="noopener" title="' + esc(ph.text) + '"><img loading="lazy" src="' + esc(ph.src) + '" alt=""></a>';
      }).join('') + '</div>';
      html += '<div class="links-row">';
      if (PHOTOS.vk) html += '<a class="btn" href="' + esc(PHOTOS.vk) + '" target="_blank" rel="noopener">' + esc(t('photosVk')) + '</a>';
      html += '<a class="btn" href="https://t.me/cpprussia_channel" target="_blank" rel="noopener">' + esc(t('photosTg')) + '</a>';
      html += '</div>';
    }
    if (pick(e.note, r.lang)) html += '<div class="note">' + esc(pick(e.note, r.lang)) + '</div>';

    if (e.playlists && e.playlists.length) {
      html += '<div class="links-row">';
      e.playlists.forEach(function (p) {
        if (!p.url) {
          html += '<span class="badge">' + esc(p.title) + ' — ' + (r.lang === 'ru' ? 'плейлист ещё не опубликован' : 'playlist not published yet') + '</span>';
        } else {
          var platform = p.platform === 'vk' ? (r.lang === 'en' ? 'VK Video' : 'VK Видео') : 'YouTube';
          html += '<a class="btn" href="' + esc(p.url) + '" target="_blank" rel="noopener">▶ ' + esc(platform) + ' · ' + esc(r.lang === 'en' ? p.titleEn : p.title) + (p.count ? ' · ' + p.count : '') + '</a>';
        }
      });
      html += '</div>';
    }

    var hasSched = !!(e.schedule && e.schedule.length);
    var sview = hasSched ? (r.sview === 'list' ? 'list' : 'grid') : 'list';
    if (hasSched) {
      var baseUrl = '#/' + r.lang + '/' + e.id;
      html += '<div class="viewtabs">';
      html += '<a class="tab' + (sview === 'grid' ? ' tab--active' : '') + '" href="' + baseUrl + '">' + esc(t('scheduleView')) + '</a>';
      html += '<a class="tab' + (sview === 'list' ? ' tab--active' : '') + '" href="' + baseUrl + '?view=list">' + esc(t('listView')) + '</a>';
      if (sview === 'grid') html += '<span class="viewtabs__hint">' + esc(t('moscowTime')) + '</span>';
      html += '</div>';
    }

    if (hasSched && sview === 'grid') {
      html += scheduleHTML(e, r.lang);
      app.innerHTML = html;
      return;
    }

    html += '<div class="toolbar"><input id="yearFilter" type="search" placeholder="' + esc(t('filterPlaceholder')) + '" value="' + esc(state.yearFilter) + '">';
    html += '<label class="check"><input type="checkbox" id="onlyVideo"' + (state.onlyVideo ? ' checked' : '') + '> ' + esc(t('onlyVideo')) + '</label>';
    html += '<span class="count" id="talkCount">' + talks.length + ' / ' + e.stats.talks + '</span></div>';

    html += '<div class="talklist" id="talkList">' + talks.map(function (talk, i) { return talkItem(e, talk, i, r); }).join('') + '</div>';
    if (!talks.length) html += '<div class="empty">' + esc(t('noResults')) + '<div style="margin-top:6px;font-size:13px">' + esc(t('noResultsHint')) + '</div></div>';

    app.innerHTML = html;

    var fi = document.getElementById('yearFilter');
    fi.addEventListener('input', function () {
      state.yearFilter = fi.value;
      var list = filterTalks(e, state.yearFilter, state.onlyVideo);
      document.getElementById('talkList').innerHTML = list.map(function (talk, i) { return talkItem(e, talk, i, r); }).join('');
      document.getElementById('talkCount').textContent = list.length + ' / ' + e.stats.talks;
    });
    var cb = document.getElementById('onlyVideo');
    cb.addEventListener('change', function () {
      state.onlyVideo = cb.checked;
      var list = filterTalks(e, state.yearFilter, state.onlyVideo);
      document.getElementById('talkList').innerHTML = list.map(function (talk, i) { return talkItem(e, talk, i, r); }).join('');
      document.getElementById('talkCount').textContent = list.length + ' / ' + e.stats.talks;
    });
  }

  function filterTalks(e, q, onlyVideo) {
    q = (q || '').toLowerCase().trim();
    return e.talks.filter(function (x) {
      if (onlyVideo && !x.youtube) return false;
      if (!q) return true;
      var hay = (pick(x.title, state.lang) + ' ' + speakersText(x.speakers[state.lang] || x.speakers.ru || x.speakers.en) + ' ' + pick(x.desc, state.lang)).toLowerCase();
      return hay.indexOf(q) >= 0;
    });
  }

  function talkItem(e, talk, i, r) {
    var title = pick(talk.title, r.lang);
    var desc = pick(talk.desc, r.lang);
    var spk = speakersText(talk.speakers[r.lang] && talk.speakers[r.lang].length ? talk.speakers[r.lang] : (talk.speakers.ru || talk.speakers.en));
    var badges = '';
    if (talk.youtube) badges += '<span class="badge badge--ok">▶</span>';
    if (talk.pdf) badges += '<span class="badge">PDF</span>';
    if (talk.lang) badges += '<span class="badge">' + esc(talk.lang) + '</span>';
    if (talk.fmt) badges += '<span class="badge badge--' + talk.fmt + '">' + esc(t(talk.fmt)) + '</span>';
    if (talk.rec && !talk.youtube) badges += '<span class="badge badge--warn">' + esc(t('recordingsShort')) + '</span>';
    var num = talk.kind === 'video' ? '▶' : (i + 1);
    return '<a class="talkitem" href="#/' + r.lang + '/' + e.id + '/' + encodeURIComponent(talk.id) + '">' +
      '<span class="talkitem__num">' + num + '</span>' +
      '<span><span class="talkitem__title">' + esc(title) + '</span>' +
      (spk ? '<span class="talkitem__spk">' + esc(spk) + '</span>' : '') +
      (desc ? '<span class="talkitem__desc">' + esc(desc) + '</span>' : '') +
      '</span>' +
      '<span class="talkitem__side"><span class="talkitem__badges">' + badges + '</span>' +
      (talk.duration ? '<span class="talkitem__dur">' + esc(talk.duration) + '</span>' : '') +
      '</span></a>';
  }

  function playerHTML(talk, sec) {
    var label = t('playHere') + (sec ? ' · ' + fmtTime(sec) : '');
    var poster = 'https://i.ytimg.com/vi/' + talk.youtube + '/maxresdefault.jpg';
    var fallback = 'https://i.ytimg.com/vi/' + talk.youtube + '/hqdefault.jpg';
    return '<div class="player" id="player">' +
      '<button class="player__facade" id="playerFacade" type="button" aria-label="' + esc(t('playHere')) + '">' +
      '<img src="' + poster + '" alt="" loading="lazy" onerror="this.onerror=null;this.src=\'' + fallback + '\'">' +
      '<span class="player__play"><svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg></span>' +
      '<span class="player__bar"><span>' + esc(label) + '</span><span>' + esc(talk.duration || '') + '</span></span>' +
      '</button></div>' +
      '<p class="player__note">' + esc(t('playerHint')) + '</p>';
  }

  function mountPlayer(id, sec) {
    var p = document.getElementById('player');
    if (!p) return;
    var note = document.querySelector('.player__note');
    if (location.protocol === 'file:') {
      var direct = 'https://www.youtube.com/watch?v=' + id + (sec ? '&t=' + sec + 's' : '');
      p.innerHTML = '<div class="player__blocked"><div><b>' + esc(t('watchYt')) + '</b><p>' + esc(t('playerFileNote')) + '</p>' +
        '<a class="btn btn--primary" href="' + esc(direct) + '" target="_blank" rel="noopener">▶ ' + esc(t('watchYt')) + '</a></div></div>';
      if (note) note.remove();
      try { window.open(direct, '_blank', 'noopener'); } catch (e) {}
      return;
    }
    var origin = location.origin ? '&origin=' + encodeURIComponent(location.origin) : '';
    var src = 'https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&rel=0&modestbranding=1&playsinline=1' + origin + (sec ? '&start=' + sec : '');
    p.innerHTML = '<iframe src="' + src + '" title="YouTube" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>';
    if (note) note.remove();
  }

  function personName(p) { return pick(p.name, state.lang); }

  function filteredPeople(list, q) {
    q = (q || '').toLowerCase().trim();
    if (!q) return list;
    return list.filter(function (p) {
      var hay = (p.name.ru + ' ' + p.name.en + ' ' + p.company.ru + ' ' + p.company.en).toLowerCase();
      return hay.indexOf(q) >= 0;
    });
  }

  function personCard(p, lang, yearId) {
    var name = pick(p.name, lang);
    var comp = pick(p.company, lang);
    var cnt = yearId ? p.talks.filter(function (t) { return t.y === yearId; }).length : p.talks.length;
    var meta;
    if (yearId) meta = cnt + ' ' + T('talksCountShort', cnt);
    else meta = p.years.slice(0, 3).join(' · ') + (p.years.length > 3 ? ' …' : '') + (cnt ? ' · ' + cnt + ' ' + T('talksCountShort', cnt) : '');
    return '<a class="pcard" href="#/' + lang + '/person/' + encodeURIComponent(p.id) + '">' +
      avatarHTML(p, '') +
      '<span class="pcard__body">' +
      '<span class="pcard__name">' + esc(name) + '</span>' +
      (comp ? '<span class="pcard__company">' + esc(comp) + '</span>' : '') +
      '<span class="pcard__meta">' + esc(meta) + '</span>' +
      '</span></a>';
  }

  function peopleGridHTML(list, lang, yearId) {
    if (!list.length) {
      return '<div class="empty">' + esc(t('noResults')) + '<div style="margin-top:6px;font-size:13px">' + esc(t('noResultsHint')) + '</div></div>';
    }
    return '<div class="people-grid">' + list.map(function (p) { return personCard(p, lang, yearId); }).join('') + '</div>';
  }

  function mapPopup(p, lang) {
    var years = p.editions.map(function (id) {
      return '<a href="#/' + lang + '/' + encodeURIComponent(id) + '">' + esc(id) + '</a>';
    }).join(' · ');
    var ya = p.yandex ? '<a href="' + esc(p.yandex) + '" target="_blank" rel="noopener">' + esc(t('openInYandex')) + '</a>' : '';
    return '<div class="mappop"><b>' + esc(pick(p.name, lang)) + '</b><div>' + esc(pick(p.address, lang)) + '</div><div class="mappop__years">' + years + '</div>' + (ya ? '<div>' + ya + '</div>' : '') + '</div>';
  }

  function venueCard(p, lang) {
    var years = p.editions.map(function (id) {
      return '<a class="chip" href="#/' + lang + '/' + encodeURIComponent(id) + '">' + esc(id) + '</a>';
    }).join('');
    return '<div class="vcard" data-id="' + esc(p.id) + '">' +
      '<div class="vcard__name">' + esc(pick(p.name, lang)) + '</div>' +
      '<div class="vcard__addr">' + esc(pick(p.address, lang)) + '</div>' +
      '<div class="vcard__years">' + years + '</div></div>';
  }

  function tileUrl() {
    return state.theme === 'dark'
      ? 'https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Base/MapServer/tile/{z}/{y}/{x}'
      : 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}';
  }

  function initMap(places, lang) {
    var el = document.getElementById('map');
    if (!el) return;
    if (!window.ol) {
      el.innerHTML = '<div class="map-fallback">' + esc(t('mapFallback')) + '</div>';
      return;
    }
    if (window.__map) { try { window.__map.setTarget(null); } catch (e) {} }
    var byId = {};
    places.forEach(function (p) { byId[p.id] = p; });

    var tileLayer = new ol.layer.Tile({
      source: new ol.source.XYZ({
        url: tileUrl(),
        attributions: 'Tiles &copy; Esri',
        crossOrigin: 'anonymous'
      })
    });
    var refLayer = new ol.layer.Tile({
      source: new ol.source.XYZ({
        url: 'https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Reference/MapServer/tile/{z}/{y}/{x}',
        crossOrigin: 'anonymous'
      }),
      visible: state.theme === 'dark'
    });

    var features = places.map(function (p) {
      var f = new ol.Feature({ geometry: new ol.geom.Point(ol.proj.fromLonLat([p.lon, p.lat])) });
      f.set('venueId', p.id);
      return f;
    });
    var vector = new ol.source.Vector({ features: features });
    var cluster = new ol.source.Cluster({ distance: 46, source: vector });
    var venueLayer = new ol.layer.Vector({
      source: cluster,
      style: function (feature) {
        var fs = feature.get('features') || [];
        var n = fs.length;
        var radius = n > 1 ? Math.min(17 + n * 2, 30) : 9;
        return new ol.style.Style({
          image: new ol.style.Circle({
            radius: radius,
            fill: new ol.style.Fill({ color: '#85d553' }),
            stroke: new ol.style.Stroke({ color: '#ffffff', width: 3 })
          }),
          text: n > 1 ? new ol.style.Text({
            text: String(n),
            font: '700 13px -apple-system, Segoe UI, Arial, sans-serif',
            fill: new ol.style.Fill({ color: '#07130a' })
          }) : undefined
        });
      }
    });

    var map = new ol.Map({
      target: el,
      layers: [tileLayer, refLayer, venueLayer],
      view: new ol.View({ center: ol.proj.fromLonLat([37.61, 55.75]), zoom: 7 })
    });
    window.__map = map;

    var popupEl = document.createElement('div');
    popupEl.className = 'ol-popup';
    var overlay = new ol.Overlay({ element: popupEl, positioning: 'bottom-center', stopEvent: false, offset: [0, -12] });
    map.addOverlay(overlay);

    function showPopup(id, lonlat) {
      var p = byId[id];
      if (!p) return;
      popupEl.innerHTML = mapPopup(p, lang);
      overlay.setPosition(ol.proj.fromLonLat(lonlat));
    }

    map.on('click', function (ev) {
      var hit = false;
      map.forEachFeatureAtPixel(ev.pixel, function (feature) {
        var fs = feature.get('features') || [];
        hit = true;
        if (fs.length > 1) {
          var ext = ol.extent.createEmpty();
          fs.forEach(function (f) { ol.extent.extend(ext, f.getGeometry().getExtent()); });
          map.getView().fit(ext, { padding: [70, 70, 70, 70], maxZoom: 14, duration: 350 });
        } else if (fs.length === 1) {
          var coords = ol.proj.toLonLat(fs[0].getGeometry().getCoordinates());
          showPopup(fs[0].get('venueId'), coords);
        }
        return true;
      }, { hitTolerance: 5 });
      if (!hit) overlay.setPosition(undefined);
    });

    if (places.length) {
      var lons = places.map(function (p) { return p.lon; });
      var lats = places.map(function (p) { return p.lat; });
      var ext = ol.proj.transformExtent(
        [Math.min.apply(null, lons), Math.min.apply(null, lats), Math.max.apply(null, lons), Math.max.apply(null, lats)],
        'EPSG:4326', 'EPSG:3857');
      map.getView().fit(ext, { padding: [50, 50, 50, 50], maxZoom: 12 });
    }

    window.__setTiles = function () {
      tileLayer.setSource(new ol.source.XYZ({
        url: tileUrl(), attributions: 'Tiles &copy; Esri', crossOrigin: 'anonymous'
      }));
      refLayer.setVisible(state.theme === 'dark');
    };

    document.querySelectorAll('.vcard').forEach(function (card) {
      card.addEventListener('click', function (ev) {
        if (ev.target.tagName === 'A') return;
        var p = byId[card.getAttribute('data-id')];
        if (!p) return;
        map.getView().animate({ center: ol.proj.fromLonLat([p.lon, p.lat]), zoom: 14, duration: 500 });
        showPopup(p.id, [p.lon, p.lat]);
      });
    });
  }

  function renderMap(r) {
    var lang = r.lang;
    state.mapCity = state.mapCity || 'all';
    state.mapYear = state.mapYear || '';
    var places = VENUES.places.filter(function (p) {
      if (state.mapCity !== 'all' && p.city !== state.mapCity) return false;
      if (state.mapYear && p.editions.indexOf(state.mapYear) < 0) return false;
      return true;
    });
    var html = '<div class="crumbs"><a href="#/' + lang + '">' + esc(t('home')) + '</a><span>›</span><span>' + esc(t('mapTitle')) + '</span></div>';
    html += '<div class="pagehead"><div><h1>' + esc(t('mapTitle')) + '</h1><div class="sub">' + esc(t('mapLead')) + '</div></div></div>';

    html += '<div class="yearrow">';
    html += '<button class="chip' + (state.mapCity === 'all' ? ' chip--active' : '') + '" data-city="all">' + esc(t('allCities')) + '</button>';
    html += '<button class="chip' + (state.mapCity === 'msk' ? ' chip--active' : '') + '" data-city="msk">' + esc(t('moscow')) + '</button>';
    html += '<button class="chip' + (state.mapCity === 'spb' ? ' chip--active' : '') + '" data-city="spb">' + esc(t('spb')) + '</button>';
    html += '</div>';

    var years = DATA.editions.filter(function (e) { return PLACE_BY_EDITION[e.id]; });
    html += '<div class="yearrow" style="margin-top:8px">';
    html += '<button class="chip' + (!state.mapYear ? ' chip--active' : '') + '" data-year="">' + esc(t('allYears')) + '</button>';
    years.forEach(function (e) {
      html += '<button class="chip' + (state.mapYear === e.id ? ' chip--active' : '') + '" data-year="' + esc(e.id) + '">' + esc(e.id) + '</button>';
    });
    html += '</div>';

    html += '<div class="map-layout"><div id="map"></div><aside class="venue-list" id="venueList">';
    html += places.map(function (p) { return venueCard(p, lang); }).join('');
    html += '</aside></div>';

    if (VENUES.online.length) {
      html += '<div class="section-title"><h2>' + esc(t('fmtOnline')) + '</h2><span>' + VENUES.online.length + '</span></div><div class="yearrow">';
      VENUES.online.forEach(function (id) {
        var e = byId[id];
        if (e) html += '<a class="chip" href="#/' + lang + '/' + encodeURIComponent(id) + '">' + esc(id) + '</a>';
      });
      html += '</div>';
    }

    app.innerHTML = html;

    app.querySelectorAll('[data-city]').forEach(function (b) {
      b.addEventListener('click', function () { state.mapCity = b.getAttribute('data-city'); render(); });
    });
    app.querySelectorAll('[data-year]').forEach(function (b) {
      b.addEventListener('click', function () { state.mapYear = b.getAttribute('data-year'); render(); });
    });

    initMap(places, lang);
  }

  function fmtNum(n) {
    return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
  }

  function renderTop(r) {
    var TOP = window.CPPRUSSIA_TOP || { all: {}, archiveTop: {}, total: 0, archive: 0, generated: '' };
    state.topScope = state.topScope || 'all';
    state.topMetric = state.topMetric || 'views';
    var lang = r.lang, scope = state.topScope, metric = state.topMetric;
    var pack = scope === 'archive' ? (TOP.archiveTop || {}) : (TOP.all || {});
    var items = pack[metric] || [];

    var html = '<div class="crumbs"><a href="#/' + lang + '">' + esc(t('home')) + '</a><span>›</span><span>' + esc(t('topTitle')) + '</span></div>';
    html += '<div class="pagehead"><div><h1>' + esc(t('topTitle')) + '</h1><div class="sub">' + esc(t('topLead')) + '</div>';
    html += '<div class="sub">' + esc(T('topNote', TOP.total, TOP.archive)) + ' ' + esc(t('topSnapshot')) + ': ' + esc(TOP.generated) + '.</div></div></div>';

    html += '<div class="yearrow">';
    html += '<button class="chip' + (scope === 'all' ? ' chip--active' : '') + '" data-scope="all">' + esc(t('topAllVideos')) + ' · ' + TOP.total + '</button>';
    html += '<button class="chip' + (scope === 'archive' ? ' chip--active' : '') + '" data-scope="archive">' + esc(t('topArchive')) + ' · ' + TOP.archive + '</button>';
    html += '</div><div class="yearrow" style="margin-top:8px">';
    ['views', 'likes', 'comments'].forEach(function (m) {
      html += '<button class="chip' + (metric === m ? ' chip--active' : '') + '" data-metric="' + m + '">' + esc(t(m === 'views' ? 'topViews' : m === 'likes' ? 'topLikes' : 'topComments')) + '</button>';
    });
    html += '</div>';

    html += '<div class="table-wrap"><table class="top-table"><thead><tr>';
    html += '<th>#</th><th>' + esc(t('topVideo')) + '</th><th>' + esc(t('topSeason')) + '</th>';
    html += '<th class="num">' + esc(t('topViews')) + '</th><th class="num">' + esc(t('topLikes')) + '</th><th class="num">' + esc(t('topComments')) + '</th>';
    html += '</tr></thead><tbody>';
    items.forEach(function (v, i) {
      var internal = v.archive && v.talk && v.edition;
      var href = internal
        ? '#/' + lang + '/' + encodeURIComponent(v.edition) + '/' + encodeURIComponent(v.talk)
        : 'https://www.youtube.com/watch?v=' + v.id;
      var attrs = internal ? '' : ' target="_blank" rel="noopener"';
      html += '<tr>';
      html += '<td class="rank">' + (i + 1) + '</td>';
      html += '<td><a href="' + esc(href) + '"' + attrs + '>' + esc(v.title) + '</a>' + (internal ? '' : ' <span class="ext">↗</span>') + '</td>';
      html += '<td class="season">' + esc(v.edition || '—') + '</td>';
      html += '<td class="num">' + fmtNum(v.views) + '</td><td class="num">' + fmtNum(v.likes) + '</td><td class="num">' + fmtNum(v.comments) + '</td>';
      html += '</tr>';
    });
    html += '</tbody></table></div>';

    app.innerHTML = html;

    app.querySelectorAll('[data-scope]').forEach(function (b) {
      b.addEventListener('click', function () { state.topScope = b.getAttribute('data-scope'); render(); });
    });
    app.querySelectorAll('[data-metric]').forEach(function (b) {
      b.addEventListener('click', function () { state.topMetric = b.getAttribute('data-metric'); render(); });
    });
  }

  function renderGalaxy(r) {
    var lang = r.lang;
    var src = 'galaxy/index.html?embed=1&lang=' + lang + '&theme=' + encodeURIComponent(state.theme);
    if (r.speaker) src += '&speaker=' + encodeURIComponent(r.speaker);
    var html = '<div class="crumbs"><a href="#/' + lang + '">' + esc(t('home')) + '</a><span>›</span><span>' + esc(t('galaxyTitle')) + '</span></div>';
    html += '<div class="pagehead"><div><h1>' + esc(t('galaxyTitle')) + '</h1><div class="sub">' + esc(t('galaxyLead')) + '</div></div></div>';
    html += '<div class="galaxy-shell"><iframe id="galaxyFrame" class="galaxy-frame" title="' + esc(t('galaxyTitle')) + '" src="' + esc(src) + '"></iframe></div>';
    app.innerHTML = html;
    var f = document.getElementById('galaxyFrame');
    if (f) f.addEventListener('load', syncGalaxyFrame);
    setTimeout(syncGalaxyFrame, 80);
  }

  function communityTalkHref(talk, lang) {
    if (talk.family === 'cpprussia' && talk.edition && talk.talkId) {
      return '#/' + lang + '/' + encodeURIComponent(talk.edition) + '/' + encodeURIComponent(talk.talkId);
    }
    if (talk.uid && talk.family !== 'cpprussia') {
      return 'communities/' + talk.family + '/#/' + lang + '/' + encodeURIComponent(talk.year) + '?talk=' + encodeURIComponent(talk.uid);
    }
    if (talk.url && /^https?:\/\//.test(talk.url)) return talk.url;
    return '';
  }

  function renderCommunitySpeaker(r) {
    var data = window.CPP_COMMUNITY_GRAPH || { families: [], speakers: [] };
    var speakers = data.speakers || [];
    var found = null;
    for (var i = 0; i < speakers.length; i++) {
      if (speakers[i].name === r.speakerName) { found = speakers[i]; break; }
    }
    if (!found) return renderNotFound(r);
    var lang = r.lang, scope = r.scope || 'all';
    var famById = {};
    (data.families || []).forEach(function (f) { famById[f.id] = f; });
    var all = found.talks || [];
    var cpp = all.filter(function (t) { return t.family === 'cpprussia'; });
    var talks = scope === 'cpprussia' ? cpp : all.slice();
    talks.sort(function (a, b) {
      return String(b.year).localeCompare(String(a.year)) || a.title.localeCompare(b.title, 'ru');
    });

    var person = found.personId ? PERSON_BY_ID[found.personId] : null;
    var company = person ? (pick(person.company, lang) || pick(person.company, lang === 'ru' ? 'en' : 'ru')) : '';
    var html = '<div class="crumbs"><a href="#/' + lang + '">' + esc(t('home')) + '</a><span>›</span><span>' + esc(found.name) + '</span></div>';
    html += '<article class="personpage">';
    html += '<div class="person-head">';
    if (person) html += avatarHTML(person, 'avatar--lg');
    else if (found.photo) html += '<span class="avatar avatar--lg"><img src="' + esc(found.photo) + '" alt="" loading="lazy" onerror="this.remove()"></span>';
    html += '<div class="person-head__info"><h1>' + esc(found.name) + '</h1>';
    if (company) html += '<div class="person-head__company">' + esc(company) + '</div>';
    var aliases = (found.aliases || []).filter(function (a) { return a !== found.name; });
    if (aliases.length) html += '<div class="person-head__company">' + esc(t('speakerAliases')) + ' ' + esc(aliases.join(' · ')) + '</div>';
    html += '</div></div>';
    html += '<div class="yearrow" style="margin:18px 0 4px">';
    html += '<button class="chip' + (scope === 'all' ? ' chip--active' : '') + '" data-community-scope="all" type="button">' + esc(t('speakerScopeAll')) + ' · ' + all.length + '</button>';
    html += '<button class="chip' + (scope === 'cpprussia' ? ' chip--active' : '') + '" data-community-scope="cpprussia" type="button">' + esc(t('speakerScopeRussia')) + ' · ' + cpp.length + '</button>';
    html += '</div><p style="color:var(--muted);font-size:13px;margin:8px 0 0">' + esc(t('speakerScopeHint')) + '</p>';
    html += '<h2 class="person-sub">' + esc(t('talksByYears')) + '</h2>';
    if (!talks.length) {
      html += '<p style="color:var(--muted)">' + esc(t('speakerCommunityEmpty')) + '</p>';
    } else {
      html += '<div class="talklist">';
      talks.forEach(function (tk) {
        var href = communityTalkHref(tk, lang);
        var fam = famById[tk.family] || { short: tk.family };
        var sub = [fam.short, tk.year, tk.event].filter(Boolean).map(esc).join(' · ');
        var inner = '<span class="talkitem__num">▶</span><span><span class="talkitem__title">' + esc(tk.title) + '</span><span class="talkitem__spk">' + sub + '</span></span><span class="talkitem__side"></span>';
        if (href) {
          var ext = /^https?:\/\//.test(href);
          html += '<a class="talkitem talkitem--slim" href="' + esc(href) + '"' + (ext ? ' target="_blank" rel="noopener"' : '') + '>' + inner + '</a>';
        } else {
          html += '<div class="talkitem talkitem--slim">' + inner + '</div>';
        }
      });
      html += '</div>';
    }
    html += '<div class="links-row" style="margin-top:26px">';
    html += '<a class="btn btn--primary" href="#/' + lang + '/galaxy?speaker=' + encodeURIComponent(found.name) + '">' + esc(t('speakerOpenGalaxy')) + '</a>';
    html += '<a class="btn" href="#/' + lang + '/speakers">← ' + esc(t('speakers')) + '</a>';
    html += '</div></article>';
    app.innerHTML = html;
    app.querySelectorAll('[data-community-scope]').forEach(function (b) {
      b.addEventListener('click', function () {
        var nr = parseHash();
        nr.scope = b.getAttribute('data-community-scope');
        nr.view = 'communitySpeaker';
        setHash(nr, true);
      });
    });
  }

  function renderSpeakers(r, yearId) {
    var lang = r.lang;
    var base = yearId ? PEOPLE.filter(function (p) { return p.years.indexOf(yearId) >= 0; }) : PEOPLE.slice();
    base.sort(function (a, b) {
      function key(p) {
        var n = pick(p.name, lang) || '';
        var cyr = /[А-Яа-яЁё]/.test(n.charAt(0));
        return (lang === 'ru' ? (cyr ? '0' : '1') : (cyr ? '1' : '0')) + n.toLowerCase();
      }
      return key(a).localeCompare(key(b), 'ru');
    });
    var html = '<div class="crumbs"><a href="#/' + lang + '">' + esc(t('home')) + '</a><span>›</span>';
    if (yearId) html += '<a href="#/' + lang + '/' + yearId + '">C++ Russia ' + esc(yearId) + '</a><span>›</span>';
    html += '<span>' + esc(t('speakers')) + '</span></div>';

    html += '<div class="pagehead"><div><h1>' + (yearId ? esc(t('seasonSpeakers')) + ' · C++ Russia ' + esc(yearId) : esc(t('allSpeakers'))) + '</h1>';
    html += '<div class="sub">' + base.length + ' ' + esc(T('speakersCount', base.length)) + '</div></div>';
    html += '<div class="links-row">';
    if (yearId) html += '<a class="btn" href="#/' + lang + '/' + yearId + '">← ' + esc(t('allTalks')) + '</a>';
    if (yearId) html += '<a class="btn" href="#/' + lang + '/speakers">' + esc(t('allSpeakers')) + '</a>';
    html += '</div></div>';

    html += '<div class="toolbar"><input id="speakerFilter" type="search" placeholder="' + esc(t('searchSpeakers')) + '" value="' + esc(state.speakerQuery || '') + '">';
    html += '<span class="count" id="peopleCount">' + base.length + '</span></div>';

    if (!yearId) {
      html += '<div class="yearrow">';
      html += '<a class="chip' + (!state.speakerYear ? ' chip--active' : '') + '" href="#/' + lang + '/speakers">' + esc(t('allYears')) + '</a>';
      DATA.editions.forEach(function (e) {
        html += '<a class="chip' + (state.speakerYear === e.id ? ' chip--active' : '') + '" href="#/' + lang + '/' + e.id + '/speakers">' + esc(e.id) + '</a>';
      });
      html += '</div>';
    }

    var list = filteredPeople(base, state.speakerQuery);
    html += '<div id="peopleGrid">' + peopleGridHTML(list, lang, yearId) + '</div>';
    app.innerHTML = html;

    var input = document.getElementById('speakerFilter');
    if (input) {
      input.addEventListener('input', function () {
        state.speakerQuery = input.value;
        var l = filteredPeople(base, state.speakerQuery);
        document.getElementById('peopleGrid').innerHTML = peopleGridHTML(l, lang, yearId);
        document.getElementById('peopleCount').textContent = l.length;
      });
      if (state.focusSpeakers) { input.focus(); state.focusSpeakers = false; }
    }
  }

  function personTalkRow(y, talk, lang) {
    var spk = (talk.speakers[lang] && talk.speakers[lang].length) ? talk.speakers[lang] : (talk.speakers.ru || talk.speakers.en);
    return '<a class="talkitem talkitem--slim" href="#/' + lang + '/' + y + '/' + encodeURIComponent(talk.id) + '">' +
      '<span class="talkitem__num">' + (talk.youtube ? '▶' : '·') + '</span>' +
      '<span><span class="talkitem__title">' + esc(pick(talk.title, lang)) + '</span>' +
      '<span class="talkitem__spk">' + esc(speakersText(spk)) + '</span></span>' +
      '<span class="talkitem__side">' + (talk.duration ? '<span class="talkitem__dur">' + esc(talk.duration) + '</span>' : '') + '</span></a>';
  }

  function renderPerson(r) {
    var p = PERSON_BY_ID[r.personId];
    if (!p) return renderNotFound(r);
    var lang = r.lang;
    var name = pick(p.name, lang);
    var comp = pick(p.company, lang) || pick(p.company, lang === 'ru' ? 'en' : 'ru');
    var bio = p.bio[lang] || '';
    var bioOther = p.bio[lang === 'ru' ? 'en' : 'ru'] || '';

    var html = '<div class="crumbs"><a href="#/' + lang + '">' + esc(t('home')) + '</a><span>›</span><a href="#/' + lang + '/speakers">' + esc(t('speakers')) + '</a><span>›</span><span>' + esc(name) + '</span></div>';
    html += '<article class="personpage">';
    html += '<div class="person-head">' + avatarHTML(p, 'avatar--lg') + '<div class="person-head__info">';
    html += '<h1>' + esc(name) + '</h1>';
    if (comp) html += '<div class="person-head__company">' + esc(comp) + '</div>';
    html += '<div class="yearrow">';
    p.years.forEach(function (y) {
      html += '<a class="chip" href="#/' + lang + '/' + y + '/speakers">' + esc(y) + '</a>';
    });
    html += '</div></div></div>';

    html += '<h2 class="person-sub">' + esc(t('biography')) + '</h2>';
    if (bio) {
      html += '<div class="person-bio">' + bio.split(/\n\n+/).map(function (x) { return '<p>' + esc(x) + '</p>'; }).join('') + '</div>';
    } else if (bioOther) {
      html += '<div class="note">' + esc(t('translationMissing')) + '</div>';
      html += '<div class="person-bio">' + bioOther.split(/\n\n+/).map(function (x) { return '<p>' + esc(x) + '</p>'; }).join('') + '</div>';
    } else {
      html += '<p style="color:var(--muted)">' + esc(t('noBio')) + '</p>';
    }

    html += '<h2 class="person-sub">' + esc(t('talksByYears')) + '</h2>';
    if (!p.talks.length) {
      html += '<p style="color:var(--muted)">' + esc(t('noTalks')) + '</p>';
    } else {
      p.years.forEach(function (y) {
        var ed = byId[y];
        if (!ed) return;
        var rows = p.talks.filter(function (x) { return x.y === y; }).map(function (x) {
          var talk = null;
          for (var i = 0; i < ed.talks.length; i++) if (String(ed.talks[i].id) === String(x.id)) { talk = ed.talks[i]; break; }
          return talk ? personTalkRow(y, talk, lang) : '';
        }).join('');
        if (rows) {
          html += '<div class="person-year"><h3>' + esc(y) + '</h3><div class="talklist">' + rows + '</div></div>';
        }
      });
    }
    html += '<div class="links-row" style="margin-top:26px">';
    html += '<a class="btn" href="#/' + lang + '/speakers">← ' + esc(t('backToSpeakers')) + '</a>';
    html += '<a class="btn" href="#/' + lang + '/galaxy?speaker=' + encodeURIComponent(name) + '">' + esc(t('showAllConferences')) + '</a>';
    html += '<a class="btn" href="#/' + lang + '/speaker/' + encodeURIComponent(name) + '?scope=all">' + esc(t('speakerScopeAll')) + '</a>';
    if (p.url) html += '<a class="btn" href="' + esc(p.url) + '" target="_blank" rel="noopener">' + esc(t('originalProfile')) + '</a>';
    html += '</div>';
    html += '</article>';
    app.innerHTML = html;
  }

  function renderTalk(r) {
    var e = byId[r.year];
    if (!e) return renderNotFound(r);
    var talk = findTalk(e, r.talkId);
    if (!talk) return renderNotFound(r);
    var idx = e.talks.indexOf(talk);
    var lang = r.lang;
    var title = pick(talk.title, lang);
    var desc = talk.desc[lang] || '';
    var descOther = '';
    var ytOnly = false;
    if (!desc) {
      descOther = talk.desc[lang === 'ru' ? 'en' : 'ru'] || '';
    }
    if (!desc && !descOther && talk.ytDesc) { desc = talk.ytDesc; ytOnly = true; }
    var spkList = (talk.speakers[lang] && talk.speakers[lang].length) ? talk.speakers[lang] : (talk.speakers.ru && talk.speakers.ru.length ? talk.speakers.ru : talk.speakers.en);
    var sec = r.t || 0;

    var html = '';
    html += '<div class="crumbs"><a href="#/' + lang + '">' + esc(t('home')) + '</a><span>›</span><a href="#/' + lang + '/' + e.id + '">C++ Russia ' + esc(e.id) + '</a><span>›</span><span>' + esc(talk.kind === 'video' ? t('video') : t('talk')) + '</span></div>';
    html += '<article class="talkpage">';
    html += '<div class="badges">';
    if (talk.type) html += '<span class="badge badge--accent">' + esc(talk.kind === 'video' ? t('video') : pick(talk.type, lang) || t('talk')) + '</span>';
    if (talk.lang) html += '<span class="badge">' + esc(talk.lang) + '</span>';
    if (talk.fmt) html += '<span class="badge badge--' + talk.fmt + '">' + esc(t(talk.fmt)) + '</span>';
    if (talk.date) html += '<span class="badge">' + esc(fmtDate(talk.date, lang)) + '</span>';
    else if (talk.dateText) html += '<span class="badge">' + esc(talk.dateText) + '</span>';
    if (talk.duration) html += '<span class="badge">' + esc(talk.duration) + '</span>';
    if (talk.youtube) html += '<span class="badge badge--ok">YouTube</span>';
    if (talk.rec) html += '<span class="badge badge--warn">' + esc(t('recordingsShort')) + '</span>';
    html += '</div>';
    html += '<h1>' + esc(title) + '</h1>';
    if (spkList && spkList.length) html += '<div class="talkpage__spk">' + speakersHTML(spkList, lang) + '</div>';

    var topics = (talk.topics && ((talk.topics[lang] && talk.topics[lang].length) ? talk.topics[lang] : ((talk.topics.ru && talk.topics.ru.length) ? talk.topics.ru : talk.topics.en))) || [];
    var tags = (talk.tags && ((talk.tags[lang] && talk.tags[lang].length) ? talk.tags[lang] : ((talk.tags.ru && talk.tags.ru.length) ? talk.tags.ru : talk.tags.en))) || [];
    if (topics.length) {
      html += '<div class="yearrow">' + topics.map(function (x) {
        return '<a class="chip" href="#/' + lang + '/search/' + encodeURIComponent(x) + '">' + esc(x) + '</a>';
      }).join('') + '</div>';
    }
    if (tags.length) {
      html += '<div class="tagrow">' + tags.map(function (x) { return '<span class="tag">' + esc(x) + '</span>'; }).join('') + '</div>';
    }

    if (talk.youtube) html += playerHTML(talk, sec);

    if (ytOnly) html += '<div class="note">' + esc(t('ytDescription')) + '</div>';
    if (desc) {
      html += '<div class="talkpage__desc">' + desc.split(/\n\n+/).map(function (p) { return '<p>' + esc(p) + '</p>'; }).join('') + '</div>';
    } else if (descOther) {
      html += '<div class="note">' + esc(t('translationMissing')) + '</div>';
      html += '<div class="talkpage__desc">' + descOther.split(/\n\n+/).map(function (p) { return '<p>' + esc(p) + '</p>'; }).join('') + '</div>';
    } else if (talk.kind !== 'video') {
      html += '<p style="color:var(--muted)">' + esc(t('noDescription')) + '</p>';
    }

    html += '<div class="talkpage__actions">';
    if (talk.youtube) {
      html += '<a class="btn btn--primary" href="' + esc(ytUrl(talk.youtube, sec)) + '" target="_blank" rel="noopener">▶ ' + esc(sec ? t('watchYt') + ' · ' + fmtTime(sec) : t('watchYt')) + '</a>';
    }
    var mats = (talk.materials && ((talk.materials[lang] && talk.materials[lang].length) ? talk.materials[lang] : (talk.materials.ru || talk.materials.en || []))) || [];
    var seenM = {};
    var matBtns = '';
    mats.forEach(function (m) {
      if (!m || !m.href || seenM[m.href]) return;
      seenM[m.href] = 1;
      matBtns += '<a class="btn" href="' + esc(m.href) + '" target="_blank" rel="noopener">' + esc(m.text || t('presentation')) + '</a>';
    });
    if (!matBtns && talk.pdf) matBtns = '<a class="btn" href="' + esc(talk.pdf) + '" target="_blank" rel="noopener">' + esc(t('presentation')) + ' (PDF)</a>';
    html += matBtns;
    if (talk.sourceRu) html += '<a class="btn" href="' + esc(talk.sourceRu) + '" target="_blank" rel="noopener">' + esc(t('pageRu')) + '</a>';
    if (talk.sourceEn) html += '<a class="btn" href="' + esc(talk.sourceEn) + '" target="_blank" rel="noopener">' + esc(t('pageEn')) + '</a>';
    if (!talk.sourceRu && talk.url) html += '<a class="btn" href="' + esc(talk.url) + '" target="_blank" rel="noopener">' + esc(t('talkPage')) + '</a>';
    if (talk.vk) html += '<a class="btn" href="' + esc(talk.vk) + '" target="_blank" rel="noopener">' + esc(t('vk')) + '</a>';
    html += '<button class="btn" type="button" id="copyDeep">' + esc(t('copyLink')) + '</button>';
    if (navigator.share) html += '<button class="btn" type="button" id="shareBtn">' + esc(t('share')) + '</button>';
    if (talk.youtube) html += '<button class="btn" type="button" id="copyYt">' + esc(t('copyYt')) + '</button>';
    html += '</div>';

    var prev = idx > 0 ? e.talks[idx - 1] : null;
    var next = idx >= 0 && idx < e.talks.length - 1 ? e.talks[idx + 1] : null;
    if (prev || next) {
      html += '<div class="talkpage__nav">';
      html += prev ? '<a href="#/' + lang + '/' + e.id + '/' + encodeURIComponent(prev.id) + '">←&nbsp;' + esc(t('prev')) + ': ' + esc(pick(prev.title, lang)) + '</a>' : '<span></span>';
      html += next ? '<a href="#/' + lang + '/' + e.id + '/' + encodeURIComponent(next.id) + '">' + esc(t('next')) + ': ' + esc(pick(next.title, lang)) + '&nbsp;→</a>' : '<span></span>';
      html += '</div>';
    }
    html += '<div style="margin-top:26px"><a class="btn" href="#/' + lang + '/' + e.id + '">← ' + esc(t('allTalks')) + '</a></div>';
    html += '</article>';

    app.innerHTML = html;
    var cd = document.getElementById('copyDeep');
    if (cd) cd.addEventListener('click', function () { copy(deepLink(e, talk, lang, sec), t('copied')); });
    var facade = document.getElementById('playerFacade');
    if (facade) facade.addEventListener('click', function () { mountPlayer(talk.youtube, sec); });
    var sh = document.getElementById('shareBtn');
    if (sh) sh.addEventListener('click', function () {
      navigator.share({ title: title, text: title + ' — C++ Russia ' + e.id, url: deepLink(e, talk, lang, sec) }).catch(function () {});
    });
    var cy = document.getElementById('copyYt');
    if (cy) cy.addEventListener('click', function () { copy(ytShort(talk.youtube, sec), t('ytCopied')); });
  }

  function renderSearch(r) {
    var q = (r.q || '').trim();
    var res = [];
    if (q) {
      var toks = q.toLowerCase().split(/\s+/).filter(Boolean);
      DATA.editions.forEach(function (e) {
        e.talks.forEach(function (x) {
          var extra = ((x.topics && (x.topics.ru || []).concat(x.topics.en || [])) || []).join(' ') + ' ' +
            ((x.tags && (x.tags.ru || []).concat(x.tags.en || [])) || []).join(' ') + ' ' +
            (x.type ? pick(x.type, r.lang) : '');
          var hay = (x.title.ru + ' ' + x.title.en + ' ' + (x.desc.ru || '') + ' ' + (x.desc.en || '') + ' ' + extra + ' ' +
            speakersText(x.speakers.ru) + ' ' + speakersText(x.speakers.en)).toLowerCase();
          if (toks.every(function (tk) { return hay.indexOf(tk) >= 0; })) res.push({ e: e, x: x });
        });
      });
    }
    var html = '<div class="crumbs"><a href="#/' + r.lang + '">' + esc(t('home')) + '</a><span>›</span><span>' + esc(t('searchTitle')) + '</span></div>';
    html += '<div class="pagehead"><h1>' + esc(t('searchTitle')) + '</h1>';
    if (q) html += '<div class="sub">' + esc(t('resultsFor')) + ' «' + esc(q) + '» — ' + res.length + '</div>';
    html += '</div>';
    html += '<div class="home-search"><input id="pageSearch" type="search" value="' + esc(q) + '" placeholder="' + esc(t('searchPlaceholder')) + '"></div>';

    if (!q) {
      html += '<div class="empty">' + esc(t('searchEmpty')) + '</div>';
    } else if (!res.length) {
      html += '<div class="empty">' + esc(t('noResults')) + '<div style="margin-top:6px;font-size:13px">' + esc(t('noResultsHint')) + '</div></div>';
    } else {
      html += '<div class="results">';
      var by = {};
      res.forEach(function (it) { (by[it.e.id] = by[it.e.id] || []).push(it.x); });
      Object.keys(by).forEach(function (y) {
        html += '<div class="resultgroup"><h3>C++ Russia ' + y + ' · ' + by[y].length + '</h3><div class="talklist">';
        by[y].slice(0, 40).forEach(function (x) {
          html += '<a class="talkitem" href="#/' + r.lang + '/' + y + '/' + encodeURIComponent(x.id) + '">' +
            '<span class="talkitem__num">' + (x.youtube ? '▶' : '·') + '</span>' +
            '<span><span class="talkitem__title">' + highlight(pick(x.title, r.lang), q) + '</span>' +
            '<span class="talkitem__spk">' + highlight(speakersText(x.speakers[r.lang] || x.speakers.ru || x.speakers.en), q) + '</span>' +
            (pick(x.desc, r.lang) ? '<span class="talkitem__desc">' + highlight(pick(x.desc, r.lang), q) + '</span>' : '') +
            '</span><span class="talkitem__side">' + (x.duration ? '<span class="talkitem__dur">' + esc(x.duration) + '</span>' : '') + '</span></a>';
        });
        html += '</div></div>';
      });
      html += '</div>';
    }
    app.innerHTML = html;
    var ps = document.getElementById('pageSearch');
    if (ps) {
      ps.addEventListener('keydown', function (ev) {
        if (ev.key === 'Enter') navigate('#/' + r.lang + '/search/' + encodeURIComponent(ps.value.trim()), true);
      });
      if (!q) ps.focus();
    }
  }

  function highlight(text, q) {
    var safe = esc(text);
    var toks = q.toLowerCase().split(/\s+/).filter(function (x) { return x.length > 1; });
    if (!toks.length) return safe;
    var re = new RegExp('(' + toks.map(function (x) { return x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }).join('|') + ')', 'gi');
    return safe.replace(re, '<mark>$1</mark>');
  }

  function renderNotFound(r) {
    app.innerHTML = '<div class="crumbs"><a href="#/' + r.lang + '">' + esc(t('home')) + '</a></div>' +
      '<div class="empty"><h1 style="font-size:24px;margin:0 0 8px">' + esc(t('notFound')) + '</h1>' +
      '<p>' + esc(t('notFoundHint')) + '</p><p><a class="btn" href="#/' + r.lang + '">' + esc(t('yearsTitle')) + '</a></p></div>';
  }

  /* ---------------- events ---------------- */
  document.getElementById('themeBtn').addEventListener('click', function () {
    applyTheme(state.theme === 'dark' ? 'light' : 'dark');
  });
  document.getElementById('langBtn').addEventListener('click', function () {
    var r = parseHash();
    r.lang = r.lang === 'ru' ? 'en' : 'ru';
    setHash(r, true);
  });
  document.getElementById('searchBtn').addEventListener('click', function () {
    state.searchOpen = !state.searchOpen;
    searchbar.hidden = !state.searchOpen;
    if (state.searchOpen) searchInput.focus();
  });
  document.getElementById('searchClose').addEventListener('click', function () {
    state.searchOpen = false; searchbar.hidden = true; searchInput.value = '';
  });
  searchInput.addEventListener('keydown', function (ev) {
    if (ev.key === 'Enter') {
      var q = searchInput.value.trim();
      if (q) navigate('#/' + state.lang + '/search/' + encodeURIComponent(q));
    }
    if (ev.key === 'Escape') { searchbar.hidden = true; state.searchOpen = false; }
  });
  document.addEventListener('keydown', function (ev) {
    if (ev.key === '/' && !/input|textarea/i.test(document.activeElement.tagName)) {
      ev.preventDefault();
      state.searchOpen = true; searchbar.hidden = false; searchInput.focus();
    }
    if (ev.key === 'Escape') {
      if (state.searchOpen) { searchbar.hidden = true; state.searchOpen = false; }
      else if (state.route && state.route.talkId && state.route.year) navigate('#/' + state.route.lang + '/' + state.route.year);
    }
  });
  window.addEventListener('hashchange', render);
  window.addEventListener('message', function (ev) {
    var d = ev.data;
    if (!d || typeof d !== 'object') return;
    if (d.type === 'cppgraph:height') {
      var f = document.getElementById('galaxyFrame');
      if (!f) return;
      var h = parseInt(d.height, 10);
      if (!isNaN(h)) f.style.height = Math.max(620, Math.min(5000, h)) + 'px';
    } else if (d.type === 'cppgraph:ready') {
      syncGalaxyFrame();
    }
  });

  /* ---------------- boot ---------------- */
  initTheme();
  var r0 = parseHash();
  var rest = location.hash.replace(/^#\/?/, '');
  if (!/^(ru|en)(\/|\?|$)/.test(rest)) {
    history.replaceState(null, '', '#/' + r0.lang + (rest ? '/' + rest : ''));
  }
  applyLang(r0.lang);
  var bi = document.getElementById('buildInfo');
  if (bi) bi.textContent = '· ' + DATA.totals.talks + ' / ' + DATA.totals.videos;
  render();
})();
