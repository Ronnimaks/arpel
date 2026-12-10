"""Собирает arpel.ru в папку deploy/: боевую версию для Timeweb или превью для GitHub Pages.

Что внутри:
  /            главная, /sales/, /production/, /privacy/ — из site/
  /rent/       сайт аренды — из rent/site (исходник аренды не меняется,
               правки для общего домена делаются здесь, при сборке)
  /404.html    страница «нет такой страницы» в стиле АРПЕЛ
  /.htaccess   переадресации, сжатие, кэш

Запуск:  python tools/build_deploy.py          — без переадресации на https (до выпуска сертификата)
         python tools/build_deploy.py --https  — после выпуска сертификата
         python tools/build_deploy.py --preview — превью для GitHub Pages: без Метрики, закрыто от поисковиков
"""
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
RENT_SRC = ROOT / "rent" / "site"
OUT = ROOT / "deploy"
HTTPS = "--https" in sys.argv
PREVIEW = "--preview" in sys.argv
DOMAIN = "https://arpel.ru"

if OUT.exists():
    shutil.rmtree(OUT)
shutil.copytree(SITE, OUT)

# ---------- Аренда в /rent/ ----------
# прежние ролики, которые страница больше не показывает, не загружаем
shutil.copytree(RENT_SRC, OUT / "rent",
                ignore=shutil.ignore_patterns(".git", ".openai", "hero-smoke.mp4", "installation.mp4"))
rent = OUT / "rent" / "index.html"
s = rent.read_text(encoding="utf-8")
desc = re.search(r'<meta content="([^"]*)" name="description"/>', s).group(1)
title = re.search(r"<title>([^<]*)</title>", s).group(1)
head_add = (
    f'<link rel="canonical" href="{DOMAIN}/rent/"/>'
    '<meta name="theme-color" content="#101315"/>'
    '<link rel="icon" href="/favicon.ico" sizes="48x48"/><link rel="icon" href="../assets/icons/icon-120.png" type="image/png" sizes="120x120"/><link rel="icon" href="../assets/icons/icon-192.png" type="image/png" sizes="192x192"/><link rel="apple-touch-icon" href="../assets/icons/apple-touch-icon.png"/>'
    '<meta property="og:type" content="website"/><meta property="og:site_name" content="АРПЕЛ"/>'
    f'<meta property="og:title" content="{title}"/><meta property="og:description" content="{desc}"/>'
    f'<meta property="og:url" content="{DOMAIN}/rent/"/>'
    f'<meta property="og:image" content="{DOMAIN}/rent/assets/hero-arpel-autumn.jpg"/>'
    '<meta property="og:locale" content="ru_RU"/>'
)
assert s.count("</head>") == 1
s = s.replace("</head>", head_add + "</head>", 1)
# логотип аренды ведёт на главную arpel.ru
s, n = re.subn(r'(<a aria-label="[^"]*" class="logo" )href="#top"', r'\1href="../"', s, count=1)
assert n == 1, "логотип аренды не найден"

# последний шаг расчёта: форма отправки инженеру (скрипт tools/rent/rent-lead.js)
def swap(old, new):
    global s
    assert s.count(old) == 1, "не найдено в аренде: " + old[:60]
    s = s.replace(old, new)

swap('<p class="qhelp">Чтобы получить расчёт, позвоните инженеру. Параметры ниже помогут обсудить объект; их также можно скопировать для переписки.</p>',
     '<p class="qhelp">Оставьте телефон - инженер перезвонит с расчётом. Или позвоните сами.</p>')
swap('<p class="qhelp">Модель и стоимость определяются после инженерной оценки. Эти параметры ещё не отправлены.</p>',
     '<p class="qhelp">Модель и стоимость определяются после инженерной оценки.</p>'
     '<div class="rl-form"><label class="qlab" for="rl-name">Как к вам обращаться</label>'
     '<input id="rl-name" autocomplete="name" maxlength="100" placeholder="Имя"/>'
     '<label class="qlab" for="rl-phone">Телефон</label>'
     '<input id="rl-phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="+7 900 000-00-00"/>'
     '<input class="rl-hp" id="rl-website" tabindex="-1" autocomplete="off" aria-hidden="true"/>'
     '<label class="rl-consent"><input type="checkbox" id="rl-consent"/><span>Согласен на '
     '<a href="../consent/">обработку персональных данных</a>, с <a href="../privacy/">политикой конфиденциальности</a> ознакомлен</span></label></div>')
swap('<div class="qnav"><a class="btn" href="tel:+79295768740">Позвонить инженеру</a><button class="btn ghost" id="copy-request" type="button">Скопировать параметры</button>',
     '<div class="qnav"><button class="btn" id="rl-send" type="button">Отправить инженеру</button>'
     '<a class="btn ghost" href="tel:+79295768740">Позвонить инженеру</a><button class="btn ghost" id="copy-request" type="button">Скопировать параметры</button>')
swap('<p aria-live="polite" class="qhelp" id="copy-status" role="status"></p>',
     '<p aria-live="polite" class="qhelp" id="copy-status" role="status"></p><p aria-live="polite" class="qhelp" id="rl-status" role="status"></p>')
swap("</head>", "<style>.rl-form{display:grid;gap:8px;margin:12px 0}"
     ".quiz .rl-consent input{width:20px;height:20px;padding:0;flex:none;margin-top:2px;accent-color:#FF8A00}"
     ".rl-consent{display:flex;gap:12px;align-items:flex-start;font-size:13px;line-height:1.45;margin-top:6px}"
     ".rl-consent a{color:inherit}.quiz .rl-hp{position:absolute;left:-9999px;width:1px;height:1px;opacity:0}</style></head>")
swap("</body>", '<script src="assets/rent-lead.js" defer></script><script src="../assets/analytics.js" defer></script></body>')

# шрифт с нашего сервера вместо Google Fonts
swap('<link href="https://fonts.googleapis.com" rel="preconnect"/><link crossorigin="" href="https://fonts.gstatic.com" rel="preconnect"/>'
     '<link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;600;700;800&amp;display=swap" rel="stylesheet"/>',
     '<link rel="preload" href="../assets/fonts/onest-cyrillic.woff2" as="font" type="font/woff2" crossorigin=""/>'
     '<link href="../assets/fonts.css" rel="stylesheet"/>')
# подвал: соседние направления, реквизиты, политика
swap('<span>© 2026 АРПЕЛ</span>',
     '<span>Другие направления АРПЕЛ: <a href="../sales/">продажа котельных</a> · <a href="../production/">модули под котельные</a> · <a href="../heating/">монтаж отопления</a> · <a href="../">главная</a></span>'
     '<span>ООО «ШАДВН КОМПАНИ» · ИНН 5040176909 · <a href="../privacy/">Политика конфиденциальности</a></span>'
     '<span>© 2026 АРПЕЛ</span>')
# описание услуги для поисковиков
swap("</head>", '<script type="application/ld+json">{"@context":"https://schema.org","@type":"Service",'
     '"name":"Аренда модульных пеллетных котельных АРПЕЛ","serviceType":"Аренда котельной",'
     f'"url":"{DOMAIN}/rent/","description":{json.dumps(desc, ensure_ascii=False)},'
     f'"provider":{{"@type":"Organization","name":"АРПЕЛ","url":"{DOMAIN}/","telephone":"+79295768740"}}}}</script></head>')
shutil.copy(ROOT / "tools" / "rent" / "rent-lead.js", OUT / "rent" / "assets" / "rent-lead.js")
rent.write_text(s, encoding="utf-8")

# ---------- 404 из шаблона политики: те же шапка и подвал ----------
p = (OUT / "privacy" / "index.html").read_text(encoding="utf-8")
p = p.replace('href="../', 'href="/').replace('src="../', 'src="/')
p = re.sub(r"<title>[^<]*</title>", "<title>Страница не найдена — АРПЕЛ</title>", p, count=1)
p = re.sub(r'<link rel="canonical"[^>]*>\n', "", p)
p = re.sub(r'<meta (name|property)="(description|og:[a-z_]+)"[^>]*>\n', "", p)
p = re.sub(r"<main.*?</main>",
           '<main class="wrap prose">\n<h1>Такой страницы нет</h1>\n'
           "<p>Возможно, ссылка устарела. Всё о котельных и модулях АРПЕЛ - на главной.</p>\n"
           '<p><a class="btn" href="/">На главную</a></p>\n</main>', p, count=1, flags=re.S)
(OUT / "404.html").write_text(p, encoding="utf-8")

# ---------- .htaccess ----------
redirect_to = "https://arpel.ru" if HTTPS else "http://arpel.ru"
https_rule = """
# всегда защищённое соединение
RewriteCond %{HTTPS} off
RewriteCond %{HTTP:X-Forwarded-Proto} !=https
RewriteRule ^ https://arpel.ru%{REQUEST_URI} [L,R=301]
""" if HTTPS else ""
(OUT / ".htaccess").write_text(f"""AddDefaultCharset utf-8
DirectoryIndex index.html
ErrorDocument 404 /404.html
Options -Indexes

RewriteEngine On
# проверочные файлы сертификата не трогаем
RewriteRule ^\\.well-known/ - [L]
# www.arpel.ru и технические адреса -> arpel.ru
RewriteCond %{{HTTP_HOST}} !^arpel\\.ru$ [NC]
RewriteRule ^ {redirect_to}%{{REQUEST_URI}} [L,R=301]
{https_rule}
<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css application/javascript text/javascript application/json image/svg+xml text/xml application/xml
</IfModule>

<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType text/html "access plus 0 seconds"
  ExpiresByType text/css "access plus 7 days"
  ExpiresByType application/javascript "access plus 7 days"
  ExpiresByType image/webp "access plus 30 days"
  ExpiresByType image/jpeg "access plus 30 days"
  ExpiresByType image/png "access plus 30 days"
  ExpiresByType image/svg+xml "access plus 30 days"
  ExpiresByType video/mp4 "access plus 30 days"
</IfModule>
""", encoding="utf-8", newline="\n")

# ---------- превью для GitHub Pages ----------
if PREVIEW:
    # счётчик Метрики не трогаем статистику живого сайта; поисковикам превью не показываем
    a = OUT / "assets" / "analytics.js"
    a.write_text("/* превью: Метрика отключена */\n", encoding="utf-8")
    for f in OUT.rglob("*.html"):
        h = f.read_text(encoding="utf-8")
        if 'name="robots"' not in h:
            h = h.replace("</head>", '<meta name="robots" content="noindex,nofollow"></head>', 1)
        else:
            h = re.sub(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex,nofollow">', h)
        f.write_text(h, encoding="utf-8")
    (OUT / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    (OUT / ".htaccess").unlink()
    (OUT / ".nojekyll").write_text("", encoding="utf-8")

# ---------- метка версии у стилей, скриптов и картинок ----------
# Timeweb разрешает браузеру хранить их год: без метки посетитель видит новую страницу со старым оформлением.
# Метка - отпечаток содержимого: файл изменился - адрес другой - браузер скачивает заново.
def stamp(page):
    def add(m):
        url = m.group(2)
        target = (OUT / url.lstrip("/")) if url.startswith("/") else (page.parent / url)
        if not target.is_file():
            return m.group(0)
        return f'{m.group(1)}{url}?v={hashlib.md5(target.read_bytes()).hexdigest()[:8]}"'
    h = page.read_text(encoding="utf-8")
    page.write_text(re.sub(r'(\b(?:href|src|srcset|poster)=")([^":?#\s,]+\.(?:css|js|webp|jpg|jpeg|png|svg))(?:\?v=[\w-]*)?"', add, h), encoding="utf-8")

for f in OUT.rglob("*.html"):
    stamp(f)

files = [f for f in OUT.rglob("*") if f.is_file()]
print(f"deploy/: {len(files)} файлов, {sum(f.stat().st_size for f in files) / 1e6:.1f} МБ, https={'да' if HTTPS else 'нет'}")
