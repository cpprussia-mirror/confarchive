import sys, json
sys.path.insert(0, '_work')
from scrape_cppconf import parse_talk

h = open('data/en_sample.html', encoding='utf-8', errors='replace').read()
t = parse_talk(h, '/en/archive/2025/talks/20006543/')
print(json.dumps({k: t[k] for k in ('title', 'description', 'type', 'topics', 'speakers', 'materials', 'lang')}, ensure_ascii=False)[:1500])
