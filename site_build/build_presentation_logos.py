# -*- coding: utf-8 -*-
"""Build presentation/logos.js (SVG sprite) from data/logos sources."""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)


def read(f):
    return open("data/logos/" + f, encoding="utf-8").read()


def inner(svg):
    i = svg.find("<svg")
    i = svg.find(">", i) + 1
    j = svg.rfind("</svg>")
    return svg[i:j]


def recolor(s):
    s = s.replace('fill="#ffffff"', 'fill="currentColor"').replace('fill="#fff"', 'fill="currentColor"')
    s = s.replace('fill="white"', 'fill="currentColor"')
    s = s.replace('stroke="#ffffff"', 'stroke="currentColor"').replace('stroke="#fff"', 'stroke="currentColor"')
    s = s.replace('stroke="white"', 'stroke="currentColor"')
    return s


def vb(svg, default="0 0 100 100"):
    m = re.search(r'viewBox="([^"]+)"', svg)
    return m.group(1) if m else default


FONT = "YS Text, Yandex Sans Text, Manrope, Inter, Arial, Helvetica, sans-serif"


def text(x, y, size, txt, fill="currentColor", weight="800", anchor="start"):
    return ('<text x="%s" y="%s" font-family="%s" font-size="%s" font-weight="%s" '
            'fill="%s" text-anchor="%s">%s</text>' % (x, y, FONT, size, weight, fill, anchor, txt))


syms = []

# --- C++ Russia ---
s = recolor(read("cpprussia.svg"))
syms.append(("wm-cpprussia", vb(s, "0 0 362 138"), inner(s)))

t = read("cpprussia.svg")
ip = re.findall(r'<path[^>]*>', t)[-1]
grad = re.search(r'<linearGradient.*?</linearGradient>', t, re.S).group(0)
grad = grad.replace('id="paint0_linear_3015_1581"', 'id="cppgrad"').replace('url(#paint0_linear_3015_1581)', 'url(#cppgrad)')
ip = ip.replace('paint0_linear_3015_1581', 'cppgrad')
syms.append(("em-cpprussia", "0 0 138 118", grad + ip))
icon_plain = re.sub(r'fill="[^"]*"', 'fill="#85d553"', ip).replace('fill="none"', '')

# --- Hydra ---
s = recolor(read("hydra.svg"))
syms.append(("wm-hydra", vb(s, "0 0 75 48"), inner(s)))
wave = "".join(recolor(p) for p in re.findall(r'<path[^>]*>', read("hydra.svg"))[1:3])
syms.append(("em-hydra", "0 0 75 27", wave))

# --- JUG Ru, YADRO, sysConf, CoreHard, C++ Serbia ---
s = recolor(read("jugru.svg"))
syms.append(("wm-jugru", vb(s, "0 0 114 41"), inner(s)))

s = recolor(read("yadro.svg"))
syms.append(("wm-yadro", vb(s, "0 0 66 48"), inner(s)))

s = read("sysconf.svg").replace("#ADADAD", "currentColor").replace("#adadad", "currentColor")
syms.append(("wm-sysconf", vb(s, "0 0 267 160"), inner(s)))

# CoreHard: channel mark, cropped from the square avatar; CD follows text colour
channel = read("corehard_channel.svg")
channel_paths = re.findall(r'<path[^>]*>', channel)
channel_mark = ''.join(p for p in channel_paths if 'fill="#fff"' not in p)
channel_mark = channel_mark.replace('fill="#231f1e"', 'fill="currentColor"').replace('fill="#575759"', 'fill="#8c8c8c"')
syms.append(("wm-corehard", "20 220 880 430", channel_mark))

s = read("cppserbia.svg")
syms.append(("wm-cppserbia", vb(s, "0 0 460 512"), inner(s)))

# --- custom wordmarks ---
s = '<circle cx="24" cy="24" r="22" fill="#27c7e8"/>' + text(24, 31, 20, "C++", "#08202a", "800", "middle") + text(54, 33, 24, "SIBERIA")
syms.append(("wm-cppsiberia", "0 0 220 48", s))

s = ('<rect x="0" y="8" width="12" height="32" fill="#d90012"/>'
     '<rect x="12" y="8" width="12" height="32" fill="#002f9e"/>'
     '<rect x="24" y="8" width="12" height="32" fill="#f2a800"/>'
     + text(44, 34, 24, "C++ ARMENIA"))
syms.append(("wm-cpparmenia", "0 0 230 48", s))

s = ('<circle cx="24" cy="24" r="22" fill="currentColor"/>'
     + text(24, 31, 18, "C++", "var(--panel)", "800", "middle")
     + text(54, 33, 22, "USER GROUP"))
syms.append(("wm-cppusergroup", "0 0 250 48", s))

# Yandex events: text wordmarks. Zero Cost — white label, Back to Back — green label.
s = ('<rect x="0" y="4" width="300" height="40" rx="12" fill="#ffffff" stroke="#d8e2d4" stroke-width="1.5"/>'
     + text(14, 32, 23, "C++ Zero Cost Conf", "#0c1710", "800"))
syms.append(("wm-zerocost", "0 0 300 48", s))

s = ('<rect x="0" y="4" width="240" height="40" rx="12" fill="#85d553"/>'
     + text(14, 32, 25, "Back to Back", "#07130a", "800"))
syms.append(("wm-b2b", "0 0 240 48", s))

s = text(0, 34, 30, "Яндекс")
syms.append(("wm-yandex", "0 0 150 48", s))

# --- compact badges (48x48) ---
tile = '<rect width="48" height="48" rx="12" fill="#0c1a10" stroke="#2f4a37" stroke-width="1.5"/>'

syms.append(("em-cpprussia-badge", "0 0 48 48",
             tile + '<g transform="translate(9,11) scale(0.22)">' + icon_plain + '</g>'))
syms.append(("em-hydra-badge", "0 0 48 48",
             tile + '<g transform="translate(7,17) scale(0.45)">' + wave.replace('currentColor', '#f1f7ef') + '</g>'))
syms.append(("em-sysconf-badge", "0 0 48 48", tile + text(24, 30, 18, "sys", "#8f9bff", "800", "middle")))

# CoreHard badge: channel avatar style — white tile with the CD mark
channel_badge = ''.join(p for p in channel_paths if 'fill="#fff"' not in p)
syms.append(("em-corehard-badge", "0 0 48 48",
             '<rect width="48" height="48" rx="12" fill="#ffffff" stroke="#d8e2d4" stroke-width="1.5"/>'
             + '<g transform="translate(4,14) scale(0.046)">' + channel_badge + '</g>'))

syms.append(("em-cppsiberia-badge", "0 0 48 48",
             '<rect width="48" height="48" rx="12" fill="#27c7e8"/>' + text(24, 31, 19, "C++", "#08202a", "800", "middle")))
syms.append(("em-cpparmenia-badge", "0 0 48 48",
             '<rect x="0" y="0" width="16" height="48" fill="#d90012"/>'
             '<rect x="16" y="0" width="16" height="48" fill="#002f9e"/>'
             '<rect x="32" y="0" width="16" height="48" fill="#f2a800"/>'
             + text(24, 31, 17, "C++", "#ffffff", "800", "middle")))
syms.append(("em-cppserbia-badge", "0 0 48 48",
             tile + '<g transform="translate(5,4) scale(0.083)">' + inner(read("cppserbia.svg")) + '</g>'))
syms.append(("em-cppusergroup-badge", "0 0 48 48",
             tile + text(24, 31, 17, "C++", "#85d553", "800", "middle")))
syms.append(("em-yadro-badge", "0 0 48 48",
             tile + '<g transform="translate(6,6) scale(0.55)">'
             + recolor(inner(read("yadro.svg"))).replace('currentColor', '#f1f7ef') + '</g>'))
syms.append(("em-jugru-badge", "0 0 48 48", tile + text(24, 31, 18, "JUG", "#f1f7ef", "800", "middle")))

# Zero Cost / Back to Back compact badges: text, not invented pictograms
s = ('<rect width="48" height="48" rx="12" fill="#ffffff" stroke="#c8d6c4" stroke-width="1.5"/>'
     + text(24, 15, 9, "C++", "#0c1710", "800", "middle")
     + text(24, 29, 12, "Zero", "#0c1710", "800", "middle")
     + text(24, 42, 12, "Cost", "#0c1710", "800", "middle"))
syms.append(("em-zerocost-badge", "0 0 48 48", s))

s = ('<rect width="48" height="48" rx="12" fill="#85d553"/>'
     + text(24, 23, 11, "Back to", "#07130a", "800", "middle")
     + text(24, 38, 12, "Back", "#07130a", "800", "middle"))
syms.append(("em-b2b-badge", "0 0 48 48", s))

syms.append(("em-yandex-badge", "0 0 48 48",
             '<rect width="48" height="48" rx="12" fill="#ffffff" stroke="#d8e2d4" stroke-width="1.5"/>'
             + text(24, 34, 28, "Я", "#fc3f1d", "800", "middle")))

body = "".join('<symbol id="%s" viewBox="%s">%s</symbol>' % (i, v, c) for i, v, c in syms)
sprite = ('<svg xmlns="http://www.w3.org/2000/svg" style="position:absolute;width:0;height:0;overflow:hidden" '
          'aria-hidden="true"><defs>' + body + '</defs></svg>')
open("presentation/logos.js", "w", encoding="utf-8").write("window.LOGO_SPRITE = " + json.dumps(sprite, ensure_ascii=False) + ";\n")
print("symbols", len(syms), "bytes", len(sprite))
