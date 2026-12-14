p="README.md"
s=open(p,encoding="utf-8").read()
if "presentation/" not in s:
    s=s.replace("**Сайт:** https://cpprussia-mirror.github.io/confarchive/","**Сайт:** https://cpprussia-mirror.github.io/confarchive/\n\n**Презентация «Судьба конференции и живость сообщества»:** https://cpprussia-mirror.github.io/confarchive/presentation/")
    s=s.replace("mirror/                 готовый статический сайт (его и отдаёт GitHub Pages)","mirror/                 готовый статический сайт (его и отдаёт GitHub Pages)\n└── presentation/       HTML-презентация о сообществе (отдельная страница)")
open(p,"w",encoding="utf-8").write(s)
print("readme ok")
