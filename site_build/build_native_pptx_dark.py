# -*- coding: utf-8 -*-
"""Build an editable, vector-first PPTX of the C++ Russia community talk."""
import json
import math
import os

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMF = os.path.join(ROOT, "pptx_render", "vector", "emf")
GEO = json.load(open(os.path.join(ROOT, "pptx_render", "geo.json"), encoding="utf-8"))
OUT = os.path.join(ROOT, "pptx", "CppRussia_community_2026_dark.pptx")

BG = RGBColor(0x05, 0x0B, 0x0E)
PANEL = RGBColor(0x12, 0x18, 0x15)
PANEL2 = RGBColor(0x1A, 0x21, 0x1C)
TEXT = RGBColor(0xF1, 0xF7, 0xEF)
MUTED = RGBColor(0x9F, 0xB1, 0xA1)
ACCENT = RGBColor(0x85, 0xD5, 0x53)
ACCENT_CONTRAST = RGBColor(0x07, 0x13, 0x0A)
SOFT = RGBColor(0x1D, 0x2B, 0x21)
LINE = RGBColor(0x25, 0x30, 0x28)
AMBER = RGBColor(0xF0, 0xB4, 0x29)
AMBER_BG = RGBColor(0x3B, 0x2F, 0x16)
BLUE = RGBColor(0x6C, 0xB8, 0xFF)
BLUE_BG = RGBColor(0x22, 0x3A, 0x55)
TEAL_BG = RGBColor(0x21, 0x44, 0x3A)
GREEN_BG = RGBColor(0x29, 0x47, 0x2A)
MEET_BG = RGBColor(0x1A, 0x33, 0x22)
CELL_LINE = RGBColor(0x3C, 0x5F, 0x3D)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
ACTIVE_STROKE = RGBColor(0xDF, 0xF5, 0xCF)
FONT = "Segoe UI"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def bg(slide):
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = BG


def topbar(slide):
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.08))
    shp.fill.solid()
    shp.fill.fore_color.rgb = ACCENT
    shp.line.fill.background()
    shp.shadow.inherit = False


def add_text(slide, x, y, w, h, text, size, color=TEXT, bold=False, align=PP_ALIGN.LEFT,
             anchor=MSO_ANCHOR.TOP, italic=False, font=FONT, line_spacing=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.alignment = align
    if line_spacing:
        p.line_spacing = line_spacing
    r = p.add_run()
    r.text = text
    r.font.name = font
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = color
    return tb


def add_rich(slide, x, y, w, h, runs, size=10, color=TEXT, align=PP_ALIGN.LEFT,
             anchor=MSO_ANCHOR.TOP, line_spacing=None, font=FONT):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    p = tf.paragraphs[0]
    p.alignment = align
    if line_spacing:
        p.line_spacing = line_spacing
    for item in runs:
        if isinstance(item, str):
            txt, bold, col = item, False, color
        elif len(item) == 2:
            txt, bold = item
            col = color
        else:
            txt, bold, col = item
        r = p.add_run()
        r.text = txt
        r.font.name = font
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.color.rgb = col
    return tb


def add_card(slide, x, y, w, h, fill=PANEL, line=LINE, radius=True, line_width=0.75, radius_in=0.10):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if radius:
        shp.adjustments[0] = min(0.5, radius_in / max(0.01, min(w, h)))
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line
        shp.line.width = Pt(line_width)
    shp.shadow.inherit = False
    return shp


def add_badge(slide, name, x, y, height=0.26, width=None):
    path = os.path.join(EMF, name + ".emf")
    if not os.path.exists(path):
        raise FileNotFoundError(path)
    if width is None:
        return slide.shapes.add_picture(path, Inches(x), Inches(y), height=Inches(height))
    return slide.shapes.add_picture(path, Inches(x), Inches(y), height=Inches(height), width=Inches(width))


def add_button(slide, x, y, w, h, text, primary=False, size=12):
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.adjustments[0] = min(0.5, 0.12 / max(0.01, min(w, h)))
    shp.fill.solid()
    shp.fill.fore_color.rgb = ACCENT if primary else SOFT
    shp.line.color.rgb = ACCENT
    shp.line.width = Pt(1.25)
    shp.shadow.inherit = False
    tf = shp.text_frame
    tf.word_wrap = False
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = 0
    tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    r.font.name = FONT
    r.font.size = Pt(size)
    r.font.bold = True
    r.font.color.rgb = ACCENT_CONTRAST if primary else TEXT
    return shp


def heading(slide, kicker, title, title_size=28):
    topbar(slide)
    add_text(slide, 0.78, 0.45, 10.0, 0.3, kicker, 12, ACCENT, True)
    add_text(slide, 0.76, 0.75, 11.8, 0.85, title, title_size, TEXT, True)


def footnote(slide, text, y=6.95, size=8.5):
    add_text(slide, 0.78, y, 11.8, 0.25, text, size, MUTED)


def stat_cards(slide, items, x0, y, w, h, gap=0.16):
    for i, (num, label) in enumerate(items):
        x = x0 + i * (w + gap)
        add_card(slide, x, y, w, h)
        add_text(slide, x + 0.14, y + 0.10, w - 0.25, 0.42, num, 24, ACCENT, True)
        add_text(slide, x + 0.14, y + 0.52, w - 0.22, 0.30, label, 8.5, MUTED)


def pill(slide, x, y, w, text, size=10.5):
    add_card(slide, x, y, w, 0.34, fill=PANEL)
    add_text(slide, x + 0.12, y + 0.055, w - 0.20, 0.25, text, size, TEXT)


# ---------------- cities / logos / event helpers ----------------
CITIES = {
    "spb": dict(name="Санкт-Петербург", x=259.8, y=144.8, lx=10, ly=4),
    "msk": dict(name="Москва", x=322.4, y=212.4, lx=10, ly=4),
    "nnov": dict(name="Нижний Новгород", x=377.1, y=203.5, lx=0, ly=-13, anchor="middle"),
    "kzn": dict(name="Казань", x=420.8, y=211.8, lx=10, ly=-10),
    "inn": dict(name="Иннополис", x=417.8, y=211.8, lx=10, ly=18),
    "ekb": dict(name="Екатеринбург", x=519.4, y=195.5, lx=10, ly=4),
    "nsk": dict(name="Новосибирск", x=710.8, y=223.2, lx=10, ly=4),
    "tomsk": dict(name="Томск", x=728.2, y=201.0, lx=10, ly=-4),
    "sar": dict(name="Саратов", x=394.5, y=273.5, lx=10, ly=4),
    "evn": dict(name="Ереван", x=381.5, y=413.9, lx=10, ly=4),
    "bgr": dict(name="Белград", x=175.3, y=359.9, lx=10, ly=4),
    "mins": dict(name="Минск", x=236.2, y=239.9, lx=10, ly=4),
}


def event_badge(title):
    t = title or ""
    if "C++ Russia" in t:
        return "em-cpprussia-badge"
    if "CoreHard" in t:
        return "em-corehard-badge"
    if "Hydra" in t:
        return "em-hydra-badge"
    if "C++ Siberia" in t:
        return "em-cppsiberia-badge"
    if "C++ Party" in t:
        return "em-yandex-badge"
    if "Zero Cost" in t:
        return "em-zerocost-badge"
    if "Back to Back" in t:
        return "em-b2b-badge"
    if "YADRO" in t or "Yadro" in t:
        return "em-yadro-badge"
    if "sysConf" in t:
        return "em-sysconf-badge"
    if "C++ Armenia" in t:
        return "em-cpparmenia-badge"
    if "C++ Serbia" in t:
        return "em-cppserbia-badge"
    if "C++ User Group" in t:
        return "em-cppusergroup-badge"
    if "JUG Ru" in t:
        return "em-jugru-badge"
    return "em-cpprussia-badge"


def event_place(e):
    c = e.get("c")
    if isinstance(c, list):
        return " · ".join("online" if x == "online" else CITIES[x]["name"] for x in c)
    if c == "online":
        return "online"
    return CITIES.get(c, {}).get("name", c)


def apply_dark_chart(chart, fill_hex="050B0E"):
    """Give the native chart a dark chart/plot area and light axes."""
    cs = chart._chartSpace
    sp_xml = (f'<c:spPr {nsdecls("c", "a")}>'
              f'<a:solidFill><a:srgbClr val="{fill_hex}"/></a:solidFill>'
              '<a:ln><a:noFill/></a:ln></c:spPr>')
    # chart area: insert before txPr if present
    old = cs.find(qn("c:spPr"))
    if old is not None:
        cs.remove(old)
    sp = parse_xml(sp_xml)
    tx = cs.find(qn("c:txPr"))
    if tx is not None:
        tx.addprevious(sp)
    else:
        cs.append(sp)
    # plot area
    pa = cs.chart.plotArea
    old = pa.find(qn("c:spPr"))
    if old is not None:
        pa.remove(old)
    pa.append(parse_xml(sp_xml))


def style_table_dark(table):
    """No grid style + subtle dark row rules, matching the HTML table."""
    tblPr = table._tbl.tblPr
    sid = tblPr.find(qn("a:tableStyleId"))
    if sid is not None:
        sid.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"
    border = (f'<a:lnB {nsdecls("a")} w="9525" cap="flat" cmpd="sng" algn="ctr">'
              f'<a:solidFill><a:srgbClr val="253028"/></a:solidFill>'
              f'<a:prstDash val="solid"/></a:lnB>')
    for row in table.rows:
        for cell in row.cells:
            tcPr = cell._tc.get_or_add_tcPr()
            tcPr.insert(0, parse_xml(border))


def add_count_label(slide, x, y, w, h, text, size=7.4, color=TEXT):
    raw = str(text)
    parts = raw.split("+")
    if len(parts) > 10:
        third = math.ceil(len(parts) / 3)
        lines = ["+".join(parts[:third]), "+".join(parts[third:third * 2]), "+".join(parts[third * 2:])]
        size = min(size, 5.8)
    elif len(parts) > 4:
        half = math.ceil(len(parts) / 2)
        lines = ["+".join(parts[:half]), "+".join(parts[half:])]
        size = min(size, 6.0)
    else:
        lines = [raw]
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for idx, line in enumerate(lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.CENTER
        p.space_before = Pt(0)
        p.space_after = Pt(0)
        r = p.add_run()
        r.text = line
        r.font.name = FONT
        r.font.size = Pt(size)
        r.font.bold = False
        r.font.color.rgb = color
    return tb


# ---------------- slide 1: title ----------------
s = prs.slides.add_slide(BLANK)
bg(s)
topbar(s)
add_text(s, 2.86, 0.36, 9.5, 0.3, "ИССЛЕДОВАНИЕ · 2013–2026", 13, ACCENT, True)
add_text(s, 2.82, 0.70, 9.7, 1.0, "C++ Russia: судьба конференции\nи живость сообщества", 32, TEXT, True, line_spacing=1.0)
add_text(s, 0.82, 2.20, 10.8, 0.9,
         "14 сезонов, 537 докладов и 396 спикеров — и локальные сообщества от Москвы и Минска до Новосибирска, Еревана и Белграда.",
         17, MUTED)
add_badge(s, "cpprussia_2015_brand", 0.78, 0.48, height=0.95)
stat_cards(s, [
    ("14", "сезонов C++ Russia"), ("537", "докладов и записей"), ("396", "спикеров в каталоге"),
    ("9", "площадок в карте"), ("6", "лет гибрида (2021–2026)")
], 0.82, 3.30, 1.92, 0.86, gap=0.14)
pill(s, 0.82, 4.42, 1.95, "JUG Ru Group с 2019")
pill(s, 2.93, 4.42, 3.10, "600+ участников C++ Russia 2019")
pill(s, 6.20, 4.42, 2.30, "2026 — последний сезон")
pill(s, 8.68, 4.42, 2.65, "Back to Back 2026 — 3 города")
add_text(s, 0.82, 5.02, 11.2, 0.3, "Конференции, митапы и каналы", 12, MUTED)
badges = ["em-cpprussia-badge", "em-corehard-badge", "em-hydra-badge", "em-sysconf-badge",
          "em-zerocost-badge", "em-b2b-badge", "em-yadro-badge", "em-cppsiberia-badge",
          "em-cpparmenia-badge", "em-cppserbia-badge", "em-cppusergroup-badge",
          "em-jugru-badge", "em-yandex-badge"]
for i, b in enumerate(badges):
    add_badge(s, b, 0.82 + i * 0.44, 5.40, height=0.34)
add_text(s, 0.82, 6.08, 11.5, 0.28,
         "Исследование русскоязычного C++-сообщества: конференции, митапы, города и аудитория.",
         10, MUTED)

# ---------------- slide 2: thesis ----------------
s = prs.slides.add_slide(BLANK); bg(s)
heading(s, "ТЕЗИС", "Локальные сообщества — фундамент, общая конференция — крыша", 27)
add_card(s, 0.78, 1.72, 0.06, 1.05, fill=ACCENT, line=None, radius=False)
add_text(s, 1.00, 1.65, 11.2, 1.0,
         "Если в городах есть живые C++-сообщества, им нужна общая площадка, где они встречаются и обмениваются опытом.",
         19, TEXT, True)
card_data = [
    ("01 · 2013–2014", "Спрос появился снизу",
     "Первый митап C++ User Group в Санкт-Петербурге (декабрь 2013) — 20 человек. Через два месяца в Москве — уже 80. Дальше — Нижний Новгород, Иннополис (Казань/Татарстан), Екатеринбург, Новосибирск, Саратов, Великий Новгород; в Минске с 2015 года — своя конференция CoreHard.",
     "em-cppusergroup-badge"),
    ("02 · 2015–2018", "Появилась конференция",
     "C++ Russia: Москва и Санкт-Петербург. 14 докладов в 2015 → 34 в 2018. Конференция выросла из сети митапов, а не наоборот.",
     "em-cpprussia-badge"),
    ("03 · 2019–2026", "Институция и её финал",
     "В 2019 организацию берёт JUG Ru Group. 2019 Москва — 600+ участников. 2020–2021 — онлайн, 2022–2026 — гибрид. 2026 — последний сезон, конференция закрыта.",
     "em-jugru-badge"),
]
for i, (num, head, body, logo) in enumerate(card_data):
    x = 0.78 + i * 3.82
    add_card(s, x, 2.95, 3.64, 2.35)
    add_badge(s, logo, x + 0.18, 3.10, height=0.30)
    add_text(s, x + 0.18, 3.48, 3.25, 0.22, num, 9, ACCENT, True)
    add_text(s, x + 0.18, 3.73, 3.25, 0.32, head, 13, TEXT, True)
    add_text(s, x + 0.18, 4.12, 3.25, 1.0, body, 9.2, MUTED)
add_text(s, 0.80, 5.52, 11.5, 0.6,
         "Вопрос: сохранилась ли локальная база после пандемии, релокаций и закрытия C++ Russia? Ответ ниже — по датам, докладам, каналам и городам.",
         13, TEXT)
footnote(s, "Источники: Habr / JUG Ru Group, «C++ Russia: прошлое, настоящее и будущее» (2019); cppconf.ru; подсчёты по каталогу зеркала.", y=7.0, size=8.5)

# ---------------- slide 3: timeline ----------------
s = prs.slides.add_slide(BLANK); bg(s)
heading(s, "ХРОНОЛОГИЯ", "Конференции и митапы, 2013–2026", 28)
GANTT = [
    ("C++ User Group", "СПб · Москва · регионы · online", "em-cppusergroup-badge", list(range(2013, 2025)),
     {2013: "3", 2014: "5+4+3+4+5", 2015: "3+3", 2016: "2+1+2", 2017: "1+1+1+1+1+1+1+1+3+2+1", 2018: "2+1+2+1+1+2+1+1+1+1+1+1+1+1+1+1+2+1", 2019: "2+1+1+1+2+1+1+2+1+1+2+2+1+3+3+3+2", 2020: "1+2+3+1+2+3", 2021: "0", 2022: "1", 2023: "2", 2024: "2"}, "est"),
    ("CoreHard (Минск)", "Минск · Беларусь", "em-corehard-badge", [2015, 2016, 2017, 2018, 2019, 2020],
     {2015: "4", 2016: "9+8+12", 2017: "10+11+13", 2018: "19+21", 2019: "24+21", 2020: "отмена"}, {"2020": "cancel"}),
    ("C++ Siberia", "Новосибирск · Томск · online", "em-cppsiberia-badge", [2015, 2016, 2017, 2018, 2019, 2020, 2021],
     {2015: "13", 2016: "11", 2017: "8", 2018: "?", 2019: "12", 2020: "10", 2021: "10"}, {"2021": "online"}),
    ("C++ Russia", "Москва · СПб · online", "em-cpprussia-badge", list(range(2015, 2027)),
     {2015: "14", 2016: "25", 2017: "26", 2018: "34", 2019: "28+30", 2020: "36+28", 2021: "50",
      2022: "54", 2023: "64", 2024: "51", 2025: "47", 2026: "50"},
     {"2015": "offline", "2016": "offline", "2017": "offline", "2018": "offline", "2019": "offline",
      "2020": "online", "2021": "online", "2022": "hybrid", "2023": "hybrid", "2024": "hybrid",
      "2025": "hybrid", "2026": "hybrid"}),
    ("HydraConf", "СПб · online", "em-hydra-badge", [2019, 2020, 2021, 2022],
     {2019: "19", 2020: "25", 2021: "26", 2022: "44"}, {"2020": "online", "2021": "online", "2022": "hybrid"}),
    ("Яндекс: C++ Party", "Минск · Москва · СПб · Новосибирск", "em-yandex-badge", [2014, 2015, 2016, 2017, 2018, 2019, 2020],
     {2014: "2+2+1+2+2+2+3", 2015: "2+2+2", 2016: "1+2+3+2", 2017: "3+2+3", 2018: "2+2+2", 2019: "2+2+2", 2020: "2"}, "est"),
    ("Яндекс: Zero Cost → Back to Back", "online · Москва · Белград · Ереван · СПб", "em-yandex-badge", [2021, 2022, 2023, 2024, 2025, 2026],
     {2021: "6+6", 2022: "7", 2023: "6+6", 2024: "7+6", 2025: "6+6+3", 2026: "7+6+6+5"},
     {"2021": "online", "2022": "online", "2023": "hybrid", "2024": "hybrid", "2025": "hybrid", "2026": "hybrid"}),
    ("YADRO C++ / System Level", "Москва · СПб · online", "em-yadro-badge", [2023, 2024, 2025, 2026],
     {2023: "2", 2024: "2+2+5", 2025: "10+12", 2026: "2+3"}, "est"),
    ("sysConf", "Москва", "em-sysconf-badge", [2025], {2025: "22"}, {}),
    ("C++ Armenia", "Ереван", "em-cpparmenia-badge", [2020, 2021, 2022, 2023, 2024],
     {2020: "1", 2021: "2", 2022: "1+2+3+2+2", 2023: "2+3", 2024: "2"}, "est"),
    ("C++ Serbia", "Белград · Нови-Сад", "em-cppserbia-badge", [2016, 2017, 2018, 2019, 2022, 2023, 2024, 2025, 2026],
     {2016: "0", 2017: "0", 2018: "1", 2019: "1", 2022: "1+1+1+1+1+1+1+1+9", 2023: "1+1+1+1+1+1+1+1+1+1+1+7", 2024: "1+1+1+1+1+1+1+1+5", 2025: "1+1+1+1+1+1+1", 2026: "1+1+1+1+1+3+1"}, "est"),
    ("Zürich C++ Meetup", "Цюрих · Швейцария · offline", "em-cppusergroup-badge", [2015, 2016, 2017, 2018, 2019, 2022, 2023, 2024, 2025, 2026],
     {2015: "1", 2016: "1+0+1+1+1+1+1+1+1+1+0", 2017: "1+1+3+1+1+1+1", 2018: "1+1+1+1", 2019: "1+1", 2022: "3", 2023: "1+3+2+3", 2024: "1+2+1+2+1", 2025: "2+1+2", 2026: "1"}, "est"),
]
start_x = 0.78
label_w = 2.40
gap_x = 0.03
cell_w = (11.85 - label_w - 14 * gap_x) / 14
head_y = 1.55
row_y0 = 1.80
row_h = 0.34
row_gap = 0.02
for i, year in enumerate(range(2013, 2027)):
    add_text(s, start_x + label_w + i * (cell_w + gap_x), head_y, cell_w, 0.22, str(year), 8, MUTED, align=PP_ALIGN.CENTER)
jugru_since = {"C++ Russia": 2019, "HydraConf": 2019, "sysConf": 2025}
for r, (name, city, logo, years, counts, formats) in enumerate(GANTT):
    y = row_y0 + r * (row_h + row_gap)
    add_badge(s, logo, start_x, y + 0.01, height=0.19)
    add_text(s, start_x + 0.27, y - 0.02, label_w - 0.27, 0.20, name, 7.4, TEXT, True)
    add_text(s, start_x + 0.27, y + 0.15, label_w - 0.27, 0.13, city, 6.1, MUTED)
    for i, year in enumerate(range(2013, 2027)):
        if year not in years:
            continue
        x = start_x + label_w + i * (cell_w + gap_x)
        key = str(year)
        if isinstance(formats, str):
            fill = MEET_BG if formats == "est" else GREEN_BG
            line_col = CELL_LINE
        else:
            fmt = formats.get(key, "offline")
            fill = {"online": BLUE_BG, "hybrid": TEAL_BG, "offline": GREEN_BG}.get(fmt, GREEN_BG)
            is_jugru = name in jugru_since and year >= jugru_since[name]
            line_col = AMBER if is_jugru else CELL_LINE
        count_val = counts.get(year, counts.get(key))
        if count_val == "отмена":
            fill = AMBER_BG
        line_width = 1.5 if (name in jugru_since and year >= jugru_since[name]) else 0.75
        cell = add_card(s, x, y + 0.04, cell_w, 0.30, fill=fill, line=line_col, radius=False, line_width=line_width)
        if count_val is not None:
            add_count_label(s, x, y + 0.04, cell_w, 0.30, count_val, 7.4, TEXT)
# legend
leg = [("конференция", GREEN_BG), ("митапы", MEET_BG), ("онлайн", BLUE_BG), ("гибрид", TEAL_BG),
       ("JUG Ru Group (рамка)", AMBER_BG)]
lx = 0.80
for i, (label, col) in enumerate(leg):
    is_jug = label.startswith("JUG Ru")
    add_card(s, lx, 6.15, 0.12, 0.12, fill=BG if is_jug else col, line=AMBER if is_jug else CELL_LINE, radius=False, line_width=1.5 if is_jug else 0.5)
    add_text(s, lx + 0.18, 6.11, 2.2, 0.20, label, 8, MUTED)
    lx += 2.32 if i < 4 else 0
footnote(s, "C++ Russia — 14 сезонов (2015–2026). CoreHard — 2015–2019, Spring 2020 отменена; 152 доклада в 11 сезонах (177 записей в архиве). HydraConf — 2019–2022. sysConf — 2025. Яндекс: C++ Party — 2014–2020; C++ Zero Cost Conf — 2021–2025; Back to Back — 2026. YADRO C++ / System Level — 2023–2026. C++ Siberia — 2015–2021 (2018 — нет данных). C++ Armenia — 10 митапов, 2020–2024. C++ Serbia — 2016–2026 (пауза 2020–2021). C++ User Group — 2013–2024 (2023–2024 — C++ Moscow). Zürich C++ Meetup — 39 встреч, 50 докладов (2015–2019, 2022–2026; пауза 2020–2021); Сергей Платонов — хост с декабря 2023.", y=6.95, size=7.6)

# ---------------- slide 4: C++ Russia chart ----------------
s = prs.slides.add_slide(BLANK); bg(s)
heading(s, "C++ RUSSIA В ЦИФРАХ", "Число докладов по годам", 28)
add_badge(s, "em-cpprussia-badge", 0.78, 1.23, height=0.36)
chart_cats = ["2015", "2016", "2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025", "2026"]
chart_vals = [14, 25, 26, 34, 58, 64, 50, 54, 64, 51, 47, 50]
chart_fmt = ["offline", "offline", "offline", "offline", "offline", "online", "online", "hybrid", "hybrid", "hybrid", "hybrid", "hybrid"]
chart_parts = [None, None, None, None, [28, 30], [36, 28], None, None, None, None, None, None]
chart_colors = {"offline": ACCENT, "online": BLUE, "hybrid": RGBColor(0x52, 0xC7, 0xA9)}
chart_top = {"offline": RGBColor(0xB3, 0xE8, 0x98), "online": RGBColor(0xA9, 0xD6, 0xFF)}
chart_seg_text = RGBColor(0x07, 0x13, 0x0A)
cx0 = 0.80; cw = 11.75; base_y = 4.55; plot_h = 2.90; max_v = 70; bar_w = 0.68
cell = cw / len(chart_cats)
add_card(s, cx0, base_y, cw, 0.01, fill=LINE, line=None, radius=False)
for i, year in enumerate(chart_cats):
    total = chart_vals[i]
    parts = chart_parts[i]
    x = cx0 + (i + 0.5) * cell - bar_w / 2
    color = chart_colors[chart_fmt[i]]
    if parts:
        bottom, top_part = parts
        hb = bottom / max_v * plot_h
        ht = top_part / max_v * plot_h
        add_card(s, x, base_y - hb, bar_w, hb, fill=color, line=None, radius=False)
        add_card(s, x, base_y - hb - ht, bar_w, ht, fill=chart_top[chart_fmt[i]], line=None, radius=False)
        add_text(s, x, base_y - hb + hb / 2 - 0.09, bar_w, 0.18, str(bottom), 7.5, chart_seg_text, True, align=PP_ALIGN.CENTER)
        add_text(s, x, base_y - hb - ht + ht / 2 - 0.09, bar_w, 0.18, str(top_part), 7.5, chart_seg_text, True, align=PP_ALIGN.CENTER)
    else:
        h = total / max_v * plot_h
        add_card(s, x, base_y - h, bar_w, h, fill=color, line=None, radius=False)
    top_y = base_y - total / max_v * plot_h
    add_text(s, x - 0.15, top_y - 0.22, bar_w + 0.30, 0.18, str(total), 8, TEXT, True, align=PP_ALIGN.CENTER)
    add_text(s, x - 0.20, base_y + 0.06, bar_w + 0.40, 0.18, year, 8, MUTED, align=PP_ALIGN.CENTER)
add_text(s, 0.80, 4.82, 11.5, 0.22,
         "офлайн: 2015–2019 · онлайн: 2020–2021 · гибрид: 2022–2026 · 2019 и 2020 — по две конференции: 28+30 и 36+28",
         8.5, MUTED)
stat_cards(s, [
    ("537", "докладов/видео"), ("472", "в каталоге"), ("396", "спикеров"),
    ("270", "PDF-презентаций"), ("9", "площадок")
], 0.80, 5.18, 1.92, 0.82, gap=0.14)
footnote(s, "Подсчёт по данным зеркала: mirror/data.js, mirror/people.js. Пик — 2020 и 2023 (по 64 доклада), финальный сезон 2026 — 50.", y=6.95, size=8.5)

# ---------------- slide 5: conference table ----------------
s = prs.slides.add_slide(BLANK); bg(s)
heading(s, "СОСЕДНИЕ КОНФЕРЕНЦИИ", "Та же метрика: даты, города, доклады", 28)
TABLE = [
    ("HydraConf", "JUG Ru Group", "2019–2022", "СПб · онлайн", "19 → 25 → 26 → 44", "400–500 (2020, оценка)", "em-hydra-badge"),
    ("sysConf", "JUG Ru Group", "2025", "Москва", "22", "—", "em-sysconf-badge"),
    ("C++ Zero Cost Conf", "Яндекс", "2021–2025", "онлайн (2021–2022) · Москва, Белград, Ереван, СПб", "15 (2025)", "бесплатно", "em-zerocost-badge"),
    ("Back to Back", "Яндекс", "2026", "Москва · Белград · Ереван", "24 доклада · 4 трека", "бесплатно, гибрид", "em-b2b-badge"),
    ("CoreHard", "Минск", "2015–2019", "Минск", "4 → 24 за сезон · 152 доклада (177 записей в архиве)", "~400 (2019)", "em-corehard-badge"),
    ("C++ Siberia", "локальная", "2015–2021", "Новосибирск · Томск · online", "8–13 за сезон · 2018 — нет данных", "—", "em-cppsiberia-badge"),
    ("C++ Armenia", "локальная", "2020–2024", "Ереван", "10 митапов · 20 докладов", "—", "em-cpparmenia-badge"),
    ("C++ Serbia", "локальная", "2016–2026 (без 2020–2021)", "Белград · Нови-Сад", "66+ докладов (2024 — 13, 2025 — 7, 2026 — 9+)", "—", "em-cppserbia-badge"),
    ("YADRO C++ / System Level", "YADRO", "2023–2026", "Москва · СПб · онлайн", "38 докладов · 8 митапов · 2 System Level (C++ + Linux kernel)", "бесплатно", "em-yadro-badge"),
]
tbl_shape = s.shapes.add_table(len(TABLE) + 1, 6, Inches(0.78), Inches(1.55), Inches(11.85), Inches(4.5))
table = tbl_shape.table
widths = [0.55, 2.25, 1.35, 2.55, 2.85, 2.30]
for i, w in enumerate(widths):
    table.columns[i].width = Inches(w)
table.rows[0].height = Inches(0.42)
for r in range(1, len(TABLE) + 1):
    table.rows[r].height = Inches(0.45)
headers = ["", "Конференция", "Годы", "Города", "Доклады", "Участники"]
for c, htxt in enumerate(headers):
    cell = table.cell(0, c)
    cell.fill.solid(); cell.fill.fore_color.rgb = SOFT
    cell.text_frame.text = htxt
    p = cell.text_frame.paragraphs[0]
    p.font.size = Pt(8.5); p.font.bold = True; p.font.color.rgb = MUTED
    p.font.name = FONT
for ri, row in enumerate(TABLE, start=1):
    name, org, years, cities, talks, att, badge = row
    for ci in range(6):
        cell = table.cell(ri, ci)
        cell.fill.solid(); cell.fill.fore_color.rgb = PANEL if ri % 2 else PANEL2
        cell.text_frame.clear()
    cell = table.cell(ri, 1)
    p = cell.text_frame.paragraphs[0]
    r = p.add_run(); r.text = name; r.font.size = Pt(9.2); r.font.bold = True; r.font.name = FONT; r.font.color.rgb = TEXT
    p2 = cell.text_frame.add_paragraph()
    r2 = p2.add_run(); r2.text = org; r2.font.size = Pt(7.5); r2.font.name = FONT; r2.font.color.rgb = MUTED
    for ci, val in [(2, years), (3, cities), (4, talks), (5, att)]:
        cell = table.cell(ri, ci)
        p = cell.text_frame.paragraphs[0]
        r = p.add_run(); r.text = val; r.font.size = Pt(8.6); r.font.name = FONT; r.font.color.rgb = TEXT
    y = 1.55 + 0.42 + (ri - 1) * 0.45 + 0.11
    add_badge(s, badge, 0.78 + 0.06, y, height=0.24)
style_table_dark(table)
footnote(s, "HydraConf: hydraconf.com/archive. sysConf: sysconf.pro (22 марта 2025, Москва). Zero Cost: 31.07.2021 — 12; 30.07.2022 — 7; 29.07.2023 — 12; 27.07.2024 — 13; 02.08.2025 — 15. B2B 2026 — 24 доклада, 4 трека. C++ Siberia 2019 — 14–16 февраля, «Новосибирск Экспоцентр»; 2018 — нет данных. C++ Armenia — 10 митапов, 2020–2024. CoreHard: corehard.io, 152 доклада (177 записей в архиве). C++ Serbia — с 2016; 2024–2026: 13/7/9+ докладов. YADRO: meetups.yadro.com, 8 встреч, 38 докладов.", y=6.55, size=7.2)

# ---------------- slide 6: communities ----------------
s = prs.slides.add_slide(BLANK); bg(s)
heading(s, "ЛЮДИ И КАНАЛЫ", "Локальные сообщества не исчезли", 28)
comm = [
    ("C++ User Group · Москва и СПб", "2013–2022: не менее 75 встреч и 113 докладов; 2023–2024 — C++ Moscow. Сеть: СПб, Москва, регионы. Telegram: канал 354, чат 435.", "em-cppusergroup-badge"),
    ("CoreHard · Минск", "2015–2019: 152 доклада в 11 сезонах (177 записей в архиве), до 24 за сезон, ~400 участников (2019). Spring 2020 отменена. Чат 386, канал 65.", "em-corehard-badge"),
    ("C++ Siberia · Новосибирск / Томск / online", "2015–2021, 8–13 докладов за сезон; 2017 — Томск, 2021 — онлайн; 2018 — нет данных. Чат — 108 участников. Независимая от Москвы площадка.", "em-cppsiberia-badge"),
    ("C++ Armenia · Ереван", "10 митапов (#1–#10), декабрь 2020 — октябрь 2024; 20 докладов. 10-й — 25 октября 2024, American University of Armenia (AUA). После 2024 данных о встречах нет.", "em-cpparmenia-badge"),
    ("C++ Serbia · Белград", "С 2016 года; 2020–2021 — пауза. 2024 — 13 докладов, 2025 — 7, 2026 — 9+; Assembly 25 марта, Picnic 14 августа. Локальная половина Back to Back 2026.", "em-cppserbia-badge"),
]
for i, (head, body, logo) in enumerate(comm):
    y = 1.45 + i * 1.0
    add_card(s, 0.78, y, 6.75, 0.88)
    add_badge(s, logo, 0.95, y + 0.18, height=0.30)
    add_text(s, 1.35, y + 0.10, 5.9, 0.26, head, 10.8, TEXT, True)
    add_text(s, 1.35, y + 0.36, 5.95, 0.46, body, 8.0, MUTED)
# Telegram panel
add_card(s, 7.78, 1.45, 4.80, 3.40)
add_text(s, 7.96, 1.58, 4.4, 0.25, "Telegram: подписчики и участники", 11.5, TEXT, True)
SUBS = [
    ("Yandex for Developers", 28600, "28,6 тыс.", "em-yandex-badge"),
    ("YADRO «Истовый инженер»", 12700, "12,7 тыс.", "em-yadro-badge"),
    ("C++ Russia", 1400, "1,4 тыс.", "em-cpprussia-badge"),
    ("C++ Moscow (канал)", 354, "354", "em-cppusergroup-badge"),
    ("C++ Moscow (чат)", 435, "435", "em-cppusergroup-badge"),
    ("CoreHard (чат)", 386, "386", "em-corehard-badge"),
    ("Hydra (чат)", 309, "309", "em-hydra-badge"),
    ("C++ Siberia (чат)", 108, "108", "em-cppsiberia-badge"),
    ("CoreHard (канал)", 65, "65", "em-corehard-badge"),
]
maxv = max(v for _, v, _, _ in SUBS)
for i, (name, val, label, logo) in enumerate(SUBS):
    y = 1.92 + i * 0.27
    add_badge(s, logo, 7.94, y + 0.01, height=0.19)
    add_text(s, 8.18, y, 1.45, 0.24, name, 7.4, TEXT)
    add_card(s, 9.62, y + 0.06, 2.15 * max(0.03, val / maxv), 0.11, fill=ACCENT, line=None, radius=False)
    add_text(s, 10.95, y - 0.005, 1.4, 0.20, label, 7.4, MUTED, align=PP_ALIGN.RIGHT)
add_text(s, 7.96, 4.49, 4.4, 0.34, "Данные t.me на декабрь 2026. «Yandex for Developers» — общий канал Яндекса, не только C++.", 7.5, MUTED)
add_card(s, 7.78, 4.95, 4.80, 1.45)
add_badge(s, "em-yadro-badge", 7.95, 5.13, height=0.32)
add_text(s, 8.35, 5.05, 3.9, 0.25, "YADRO C++ / System Level", 10.8, TEXT, True)
add_text(s, 7.96, 5.40, 4.35, 1.0,
         "С 2023 года — серия больших митапов: 8 встреч, 38 докладов в Москве, Санкт-Петербурге и онлайн. Два System Level (2025) — 24 мая СПб и 22 ноября Москва, параллельные треки C++ и Linux kernel. 10.09.2026 — YADRO × C++ Russia. Канал «Истовый инженер» — 12,7 тыс. подписчиков.",
         8.0, MUTED)
footnote(s, "Числа подписчиков — публичные счётчики Telegram (t.me) на 17.12.2026. Первые митапы — из рассказа Сергея Платонова (Habr, 2019).", y=6.95, size=8.0)

# ---------------- slide 7: year hub ----------------
hub = prs.slides.add_slide(BLANK); bg(hub); topbar(hub)
add_text(hub, 0.88, 0.46, 9.0, 0.30, "ГЕОГРАФИЯ", 13, ACCENT, True)
add_badge(hub, "cpprussia_dark", 11.10, 0.32, height=0.46)
add_text(hub, 0.86, 0.78, 11.6, 0.80, "Где сообщество живо: год за годом", 36, TEXT, True)
add_text(hub, 0.88, 1.62, 11.4, 0.60,
         "Выберите год — откроется слайд с картой активности и списком событий. Внутри каждого года есть кнопка возврата.",
         15.5, MUTED)
add_text(hub, 0.88, 2.22, 11.0, 0.30, "Нажмите на год", 13, ACCENT, True)
year_grid = {}
start_x, start_y, bw, bh, gx, gy = 0.88, 2.68, 1.50, 1.00, 0.18, 0.24
for i, year in enumerate(range(2013, 2027)):
    col = i % 7
    row = i // 7
    shp = add_button(hub, start_x + col * (bw + gx), start_y + row * (bh + gy), bw, bh, str(year), primary=False, size=26)
    year_grid[year] = shp
add_text(hub, 0.88, 5.28, 11.4, 0.33, "14 лет · 11 городов · 10 конференций и сообществ", 14, MUTED)
add_text(hub, 0.88, 5.68, 11.2, 0.42,
         "2013–2026 · каждая карта собрана из логотипов конференций и городов, где они проходили. Подписи событий — в правой колонке.",
         12.5, MUTED)
skip_btn = add_button(hub, 10.55, 6.58, 1.95, 0.52, "Далее: аудитория →", primary=True, size=12)
web_ref = add_text(hub, 0.88, 6.72, 8.5, 0.28,
                   "Веб-версия с анимацией: cpprussia-mirror.github.io/confarchive/presentation/", 10, ACCENT)
try:
    web_ref.text_frame.paragraphs[0].runs[0].hyperlink.address = "https://cpprussia-mirror.github.io/confarchive/presentation/"
    web_ref.text_frame.paragraphs[0].runs[0].font.underline = True
except Exception:
    pass

# ---------------- year slides ----------------
year_slides = {}
map_left, map_top, map_w, map_h = 0.60, 1.22, 7.50, 4.17
for year in range(2013, 2027):
    slide = prs.slides.add_slide(BLANK); bg(slide); topbar(slide)
    add_text(slide, 0.78, 0.42, 9.0, 0.28, "ГЕОГРАФИЯ · " + str(year), 11.5, ACCENT, True)
    add_text(slide, 0.76, 0.70, 8.0, 0.52, "Где сообщество живо: год за годом", 25, TEXT, True)
    # map card and vector map background
    add_card(slide, 0.50, 1.15, 7.72, 4.34)
    add_badge(slide, "map_bg_dark", map_left, map_top, height=map_h)
    events = GEO.get(str(year), [])
    # cities and badges on map
    active = set()
    by_city = {}
    for e in events:
        if e.get("cancelled"):
            continue
        cs = e.get("c")
        if not isinstance(cs, list):
            cs = [] if cs == "online" else [cs]
        for c in cs:
            if c == "online":
                continue
            active.add(c)
            by_city.setdefault(c, [])
            b = event_badge(e.get("t"))
            if b not in by_city[c]:
                by_city[c].append(b)
    for cid, c in CITIES.items():
        cx = map_left + c["x"] / 900 * map_w
        cy = map_top + c["y"] / 500 * map_h
        is_on = cid in active
        dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - (0.055 if is_on else 0.035)), Inches(cy - (0.055 if is_on else 0.035)),
                                     Inches(0.11 if is_on else 0.07), Inches(0.11 if is_on else 0.07))
        dot.fill.solid(); dot.fill.fore_color.rgb = ACCENT if is_on else RGBColor(0x2A, 0x3A, 0x2F)
        dot.line.color.rgb = ACTIVE_STROKE if is_on else RGBColor(0x3A, 0x4D, 0x3F)
        dot.line.width = Pt(1.2 if is_on else 0.6)
        dot.shadow.inherit = False
        dx = c.get("lx", 10) / 900 * map_w
        dy = c.get("ly", 4) / 500 * map_h
        if c.get("anchor") == "middle":
            add_text(slide, cx + dx - 0.55, cy + dy - 0.09, 1.1, 0.18, c["name"], 7.4, TEXT if is_on else MUTED,
                     is_on, align=PP_ALIGN.CENTER)
        else:
            add_text(slide, cx + dx, cy + dy - 0.09, 1.15, 0.18, c["name"], 7.4, TEXT if is_on else MUTED, is_on)
        if is_on:
            logos = by_city.get(cid, [])[:3]
            n = len(logos)
            for j, b in enumerate(logos):
                add_badge(slide, b, cx - 0.26, cy - (n * 0.18) / 2 + j * 0.18, height=0.15)
    # event list panel
    add_card(slide, 8.42, 1.15, 4.40, 4.42)
    add_text(slide, 8.62, 1.26, 2.0, 0.40, str(year), 24, TEXT, True)
    y0 = 1.72
    row_h = 0.45
    for i, e in enumerate(events):
        y = y0 + i * row_h
        if y + row_h > 5.45:
            break
        b = event_badge(e.get("t"))
        add_badge(slide, b, 8.60, y + 0.02, height=0.20)
        add_text(slide, 8.86, y - 0.01, 3.75, 0.20, e.get("t", ""), 8.8, TEXT, True)
        detail = event_place(e) + " · " + e.get("d", "")
        add_text(slide, 8.86, y + 0.18, 3.75, 0.32, detail, 7.4, MUTED)
    footnote(slide, "Проекция Меркатора; очертания стран — Natural Earth (110m). Города — по координатам; онлайн-события помечены отдельно. Однодневные события Яндекса в нескольких городах показаны одной строкой; C++ Party — серия митапов, на карте показаны отдельные встречи. Полная хронология — на таймлайне. Отменённые события не подсвечивают город.", y=6.95, size=8.0)
    # buttons will be added after all slides are created
    year_slides[year] = slide

# ---------------- slide 8: audience ----------------
s = prs.slides.add_slide(BLANK); bg(s)
heading(s, "ОЦЕНКА АУДИТОРИИ", "Сколько людей в русскоязычном C++", 28)
FUNNEL = [
    ("IT-специалисты в России", "2024, Минцифры / «Ведомости»", "1 млн", 100),
    ("Разработчики C++ в России (8–12%)", "оценка по доле C++", "80–120 тыс.", 62),
    ("Русскоязычные C++ за рубежом", "Беларусь, Армения, Сербия, др.", "+20–40 тыс.", 48),
    ("TAM: весь русскоязычный C++", "оценка", "100–160 тыс.", 70),
    ("Активное ядро (каналы, митапы)", "Telegram + офлайн", "30–35 тыс.", 22),
    ("Офлайн-ядро конференции", "C++ Russia 2019: 600+", "0,5–1 тыс.", 6),
]
for i, (label, note, val, pct) in enumerate(FUNNEL):
    y = 1.60 + i * 0.52
    add_text(s, 0.82, y, 2.85, 0.34, label, 9.5, TEXT, True)
    add_text(s, 0.82, y + 0.22, 2.85, 0.20, note, 7.2, MUTED)
    add_card(s, 3.75, y + 0.04, 6.05, 0.34, fill=PANEL2, line=None, radius=False)
    add_card(s, 3.75, y + 0.04, 6.05 * pct / 100, 0.34, fill=ACCENT, line=None, radius=False)
    add_text(s, 10.0, y, 1.8, 0.34, val, 14, ACCENT, True, align=PP_ALIGN.RIGHT)
add_card(s, 0.78, 4.92, 5.85, 1.35)
add_text(s, 0.98, 5.05, 5.4, 0.25, "Как считали", 12, TEXT, True)
add_text(s, 0.98, 5.37, 5.35, 0.82,
         "1 млн IT-специалистов в России (2024). Доля C++ — диапазон 8–12% (TIOBE: 10,29% в 2024). Плюс Беларусь (Минск, CoreHard) и русскоязычные инженеры в Армении, Сербии и других странах релокации — оценка +20–40 тыс.",
         8.0, MUTED)
add_card(s, 6.78, 4.92, 5.80, 1.35)
add_text(s, 6.98, 5.05, 5.3, 0.25, "Что это значит", 12, TEXT, True)
add_text(s, 6.98, 5.37, 5.3, 0.82,
         "TAM — 100–160 тыс. разработчиков. Активное ядро (Telegram, митапы, конференции) — 30–35 тыс. Офлайн-ядро одной конференции — 0,5–1 тыс. человек. Этого достаточно для ежегодной конференции и региональной сети.",
         8.0, MUTED)
footnote(s, "Оценка, не перепись. Источники: Минцифры/«Ведомости» — 1 млн IT-специалистов (2024); TIOBE January 2024; публичные счётчики Telegram; 600+ участников C++ Russia 2019 и 400–500 Hydra 2020.", y=6.95, size=8.0)

# ---------------- slide 9: institutions ----------------
s = prs.slides.add_slide(BLANK); bg(s)
heading(s, "ИНСТИТУЦИИ", "Кто и когда владел конференцией", 28)
INST = [
    ("2013–2014", "C++ User Group: Сергей Платонов. Первый митап в СПб — 3 доклада и 20 человек, в Москве — 5 докладов и 80.", ["em-cppusergroup-badge"]),
    ("2015", "C++ Russia в Москве (14 докладов) и C++ CoreHard в Минске (4 доклада). Две независимые конференции.", ["em-cpprussia-badge", "em-corehard-badge"]),
    ("2019", "Организацию берёт JUG Ru Group. C++ Russia 2019 Москва — 600+ участников; появляется отдельный сезон в Санкт-Петербурге.", ["em-jugru-badge", "em-cpprussia-badge"]),
    ("2020–2021", "Пандемия: оба сезона 2020 и 2021 — полностью онлайн (36 и 28 докладов в 2020, 50 — в 2021).", ["em-cpprussia-badge"]),
    ("2022–2026", "Гибрид: онлайн-дни + офлайн в СПб (2022) и Москве (2023–2026).", ["em-cpprussia-badge"]),
    ("2019–2020", "CoreHard в Минске — 11 сезонов, до 24 докладов и ~400 участников за сезон; Spring 2020 отменена из-за пандемии.", ["em-corehard-badge"]),
    ("2022", "HydraConf проводит последний сезон (44 доклада); C++ Siberia не проводилась после 2021.", ["em-hydra-badge", "em-cppsiberia-badge"]),
    ("2014–2023", "Яндекс: серия C++ Party в Минске, Москве, Петербурге и Новосибирске (2014–2020, 24 встречи, 50 докладов); с 2021 — C++ Zero Cost Conf (онлайн), с 2023 — офлайн в Москве и Белграде. YADRO — серия C++ Meetup (с 2023, 8 встреч, 38 докладов).", ["em-yandex-badge", "em-zerocost-badge", "em-yadro-badge"]),
    ("2025", "YADRO проводит System Level Meetup с параллельными треками C++ и Linux kernel (24 мая СПб, 22 ноября Москва).", ["em-yadro-badge"]),
    ("2025", "JUG Ru Group запускает sysConf (22 доклада, Москва).", ["em-sysconf-badge", "em-jugru-badge"]),
    ("2026", "C++ Russia — последний сезон (50 докладов); Яндекс превращает Zero Cost в Back to Back (Москва, Белград, Ереван; 4 трека, 24 доклада); YADRO и C++ Russia проводят совместную встречу (10 сентября), YADRO C++ Meetup — 3 декабря.", ["em-cpprussia-badge", "em-b2b-badge", "em-yadro-badge"]),
    ("2015–2026", "Zürich C++ Meetup: 39 встреч, 50 докладов; пауза 2020–2021, перезапуск в 2022; Сергей Платонов — хост с декабря 2023.", ["em-cppusergroup-badge"]),
]
y = 1.55
for year, body, badges in INST:
    full = year + ". " + body
    lines = max(1, math.ceil(len(full) / 145))
    h = 0.19 * lines + 0.09
    # bullet
    dot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.80), Inches(y + 0.08), Inches(0.06), Inches(0.06))
    dot.fill.solid(); dot.fill.fore_color.rgb = ACCENT; dot.line.fill.background(); dot.shadow.inherit = False
    bx = 0.96
    for j, b in enumerate(badges):
        add_badge(s, b, bx + j * 0.18, y + 0.01, height=0.17)
    tx = bx + len(badges) * 0.18 + 0.08
    add_rich(s, tx, y, 11.85 - (tx - 0.78), h,
             [(year + ". ", True, TEXT), (body, False, TEXT)], size=9.2, line_spacing=1.0)
    y += h
footnote(s, "JUG Ru Group: «C++ Russia: прошлое, настоящее и будущее» (Habr, 17.12.2019). C++ Russia 2019 Москва — 600+ (pcnews). Hydra 2022 — последний сезон (hydraconf.com).", y=6.95, size=8.0)

# ---------------- slide 10: conclusion ----------------
s = prs.slides.add_slide(BLANK); bg(s)
add_text(s, 0.78, 0.45, 9.0, 0.30, "ВЫВОД", 12, ACCENT, True)
add_text(s, 0.76, 0.82, 11.9, 0.50, "Сообщество живо.", 30, TEXT, True)
add_text(s, 0.76, 1.25, 11.9, 0.50, "Вендоры уже создают притяжение.", 30, TEXT, True)
add_rich(s, 0.76, 1.68, 11.9, 0.50,
         [("Мы не строим свою планету — ", True, TEXT),
          ("используем их гравитацию для манёвра", True, ACCENT), (".", True, TEXT)],
         size=21, line_spacing=1.0)
add_text(s, 0.78, 2.16, 11.85, 0.55,
         "Не важно, платная конференция или бесплатный митап. Важно, что место встречи уже есть. Наш манёвр — не заменить вендоров, а пройти рядом и унести дальше то, чего у сообщества нет: общую карту, календарь и память.",
         12.5, MUTED)
card_data = [
    ("Гравитация есть",
     "Яндекс ведёт C++-события с 2014 года: C++ Party → Zero Cost Conf → Back to Back. YADRO и локальные группы добавляют бюджет, города и бесплатный вход.",
     ["em-yandex-badge", "em-yadro-badge", "em-cppusergroup-badge"]),
    ("Наш аппарат",
     "Зеркало архива, карта площадок, будущий календарь событий. Независимо, без мандата и без правил для вендоров.",
     ["em-cpprussia-badge"]),
    ("Манёвр",
     "Не новая конференция, не фонд, не общий CFP. Использовать публичные события вендоров как точки входа для карты и памяти. Если они сами захотят участвовать — это их решение.",
     ["em-cppusergroup-badge", "em-corehard-badge", "em-cppsiberia-badge", "em-cpparmenia-badge", "em-cppserbia-badge"]),
]
for i, (head, body, badges) in enumerate(card_data):
    x = 0.78 + i * 3.82
    add_card(s, x, 2.84, 3.64, 2.05)
    for j, b in enumerate(badges):
        add_badge(s, b, x + 0.16 + j * 0.30, 2.99, height=0.24)
    add_text(s, x + 0.16, 3.36, 3.3, 0.28, head, 11.2, TEXT, True)
    add_text(s, x + 0.16, 3.69, 3.3, 1.05, body, 8.7, MUTED, line_spacing=1.0)
add_text(s, 0.80, 5.08, 11.85, 0.65,
         "Первый шаг: страница «Календарь сообщества» на зеркале. Собирать публичные анонсы вендоров и локальных групп, вести на первоисточники, обновлять по мере новостей. Одна страница, без новой организации.",
         12, TEXT)
footnote(s, "Фонд, общий CFP и единая программа — отдельный сценарий, не наш план. Мы не говорим от имени вендоров и не диктуем им правила.", y=6.95, size=8.0)

# ---------------- slide 11: sources ----------------
s = prs.slides.add_slide(BLANK); bg(s)
heading(s, "ИСТОЧНИКИ", "Данные и ссылки", 28)
SRC_LEFT = [
    ("C++ Russia / JUG Ru Group.", "«C++ Russia: прошлое, настоящее и будущее», Habr, 17.12.2019", "https://habr.com/ru/companies/jugru/articles/480584/", "habr.com/ru/companies/jugru/articles/480584"),
    ("C++ Russia 2019: 600+ участников.", "Отчёт с конференции", "https://pcnews.ru/blogs/c_russia_2019_nebolsoj_otcet_s_mesta_sobytij_i_anons_sleduusej_konferencii_v_sankt_peterburge-894850.html", "pcnews.ru"),
    ("Архив C++ Russia 2015–2026.", "cppconf.ru/archive; данные зеркала: data.js, people.js, venues.js, photos.js.", None, None),
    ("HydraConf.", "Архив 2019–2022", "https://hydraconf.com/archive/", "hydraconf.com/archive"),
    ("sysConf 2025.", "22 марта, Москва", "https://sysconf.pro/", "sysconf.pro"),
    ("Yandex C++ Party.", "2014–2020, 24 встречи, 50 докладов", "https://events.yandex.ru/events/cpp-party/18-dec-2014", "events.yandex.ru"),
    ("C++ Zero Cost Conf.", "2021 — 12; 2022 — 7; 2023 — 12; 2024 — 13; 2025 — 15 докладов", "https://habr.com/ru/companies/yandex/articles/929520/", "Habr/Яндекс"),
    ("Back to Back 2026.", "1 августа, Москва, Белград, Ереван; 4 трека, 24 доклада", "https://habr.com/ru/companies/yandex/news/1053936/", "Habr/Яндекс"),
]
SRC_RIGHT = [
    ("CoreHard (Минск).", "152 доклада (177 записей); 400 участников (2019)", "https://corehard.io/conferences", "corehard.io/conferences"),
    ("YADRO C++ / System Level.", "8 встреч, 38 докладов; YADRO × C++ Russia 10.09.2026", "https://meetups.yadro.com/", "meetups.yadro.com"),
    ("C++ Siberia.", "2015–2021; 2018 — нет данных; 2019 — 14–16 февраля", "https://www.novosibexpo.ru/news/13.html?y=2019", "novosibexpo.ru"),
    ("C++ Armenia.", "10 митапов, 2020–2024; 10-й — 25.10.2024", "https://github.com/cpp-armenia/meetings", "GitHub"),
    ("C++ Serbia.", "С 2016; 2024–2026: 13 / 7 / 9+ докладов", "https://cppserbia.org/en", "cppserbia.org"),
    ("C++ User Group.", "2013–2024; Habr 212793, 480584; Meetup/Wayback", "https://habr.com/ru/articles/212793/", "Habr"),
    ("Zürich C++ Meetup.", "2015–2019, 2022–2026; 39 встреч, 50 докладов; Сергей Платонов — хост с декабря 2023", "https://www.meetup.com/zurich-c-meetup/events/", "Meetup"),
    ("Telegram-каналы.", "cpprussia_channel, cppmoscow_channel, cppmoscow, CppSiberia, Yandex4Developers — публичные счётчики t.me.", None, None),
    ("Рынок.", "1 млн IT-специалистов в России (2024) — «Ведомости»/Минцифры; TIOBE Index, январь 2024.", None, None),
]
def add_sources(col, srcs, x, y, w):
    for label, desc, url, link in srcs:
        runs = [(label + " ", True, TEXT), (desc, False, MUTED)]
        if url and link:
            runs += [(" — ", False, MUTED), (link, True, ACCENT)]
        tb = add_rich(s, x, y, w, 0.32, runs, size=8.2, line_spacing=0.95)
        if url and link:
            p = tb.text_frame.paragraphs[0]
            for r in p.runs:
                if r.text == link:
                    r.hyperlink.address = url
        # estimate lines and advance
        lines = max(1, math.ceil((len(label) + len(desc) + (len(link) if link else 0) + 3) / 92))
        y += 0.15 * lines + 0.085
    return y
add_sources("left", SRC_LEFT, 0.80, 1.55, 5.65)
add_sources("right", SRC_RIGHT, 6.80, 1.55, 5.75)
# archive box
add_card(s, 0.78, 5.55, 11.85, 1.20, fill=PANEL, line=ACCENT, line_width=1.0)
add_badge(s, "cpprussia_dark", 1.00, 5.72, height=0.62)
add_text(s, 2.85, 5.63, 8.0, 0.24, "СОХРАНЯЕМ НАСЛЕДИЕ", 10.5, ACCENT, True)
add_text(s, 2.84, 5.85, 8.2, 0.36, "Зеркало архива C++ Russia", 22, TEXT, True)
add_text(s, 2.85, 6.18, 9.4, 0.22,
         "14 сезонов, 537 докладов, 396 спикеров, расписание, карта площадок и это исследование — на одном сайте:",
         9.6, MUTED)
archive_link = add_text(s, 2.85, 6.40, 9.4, 0.24,
                        "https://cpprussia-mirror.github.io/confarchive/", 10.2, ACCENT, True)
try:
    archive_link.text_frame.paragraphs[0].runs[0].hyperlink.address = "https://cpprussia-mirror.github.io/confarchive/"
    archive_link.text_frame.paragraphs[0].runs[0].font.underline = True
except Exception:
    pass
footnote(s, "Данные актуальны на 20.12.2026. Числа докладов — по программам конференций, архивам и YouTube; где данных нет, стоит «?».", y=6.95, size=8.0)

# ---------------- year navigation buttons and hub links ----------------
after_geo_first = None
for slide in prs.slides:
    pass
# find first slide after year slides: it's the slide after 2026 slide
# We know the slide order: 1..6, hub, 14 year slides, 4 final slides => final first index 22 (1-based)
final_first = prs.slides[21]  # 0-based index 21 = slide 22
for year, shp in year_grid.items():
    shp.click_action.target_slide = year_slides[year]
skip_btn.click_action.target_slide = final_first
for year, slide in year_slides.items():
    back = add_button(slide, 0.72, 5.55, 1.50, 0.46, "← К выбору года", primary=False, size=12)
    back.click_action.target_slide = hub
    if year < 2026:
        nxt = add_button(slide, 2.32, 5.55, 1.75, 0.46, "Следующий год →", primary=True, size=12)
        nxt.click_action.target_slide = year_slides[year + 1]
    add_text(slide, 4.22, 5.45, 1.45, 0.55, str(year), 28, ACCENT, True)

def normalize_emf_package(path):
    """python-pptx stores EMF bytes under .wmf with image/x-wmf; rewrite to proper .emf."""
    import zipfile
    import shutil
    tmp = path + ".tmp"
    with zipfile.ZipFile(path, "r") as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            name = item.filename
            if name.startswith("ppt/media/") and name.lower().endswith(".wmf"):
                name = name[:-4] + ".emf"
            if name.endswith(".rels"):
                data = data.replace(b".wmf", b".emf")
            if name == "[Content_Types].xml":
                data = data.replace(b'Extension="wmf" ContentType="image/x-wmf"',
                                    b'Extension="emf" ContentType="image/x-emf"')
            if name.startswith("ppt/theme/") and name.endswith(".xml"):
                import re
                data = re.sub(rb"<a:hlink>.*?</a:hlink>",
                              b'<a:hlink><a:srgbClr val="85D553"/></a:hlink>', data, flags=re.S)
                data = re.sub(rb"<a:folHlink>.*?</a:folHlink>",
                              b'<a:folHlink><a:srgbClr val="3FAE4A"/></a:folHlink>', data, flags=re.S)
            zout.writestr(name, data)
    shutil.move(tmp, path)


prs.core_properties.title = "C++ Russia: судьба конференции и живость сообщества"
prs.core_properties.subject = "C++ сообщество 2013–2026: конференции, митапы, география, аудитория"
prs.core_properties.author = "C++ Russia archive research"
os.makedirs(os.path.dirname(OUT), exist_ok=True)
prs.save(OUT)
normalize_emf_package(OUT)
print("saved", OUT, "slides", len(prs.slides))
