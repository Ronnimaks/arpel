"""Готовит копию сайта для временного показа (Claude Artifact).

Отличия от боевой версии: ссылки на страницы ведут прямо на index.html,
у главной убрана обёртка <html>/<head>/<body> (её добавляет площадка), короткий заголовок вкладки.
Запуск:  python tools/build_preview.py <папка-назначения>
"""
import re
import shutil
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
out = Path(sys.argv[1])
if out.exists():
    shutil.rmtree(out)
shutil.copytree(SITE, out, ignore=shutil.ignore_patterns("robots.txt", "sitemap.xml"))

for p in out.rglob("index.html"):
    s = p.read_text(encoding="utf-8")
    for a in ("sales", "production", "privacy"):
        s = s.replace(f'href="{a}/"', f'href="{a}/index.html"').replace(f'href="../{a}/"', f'href="../{a}/index.html"')
    s = (s.replace('href="./"', 'href="index.html"').replace('href="../"', 'href="../index.html"')
          .replace('href="../#lead"', 'href="../index.html#lead"'))
    if p.parent == out:
        s = re.sub(r'<!DOCTYPE html>\s*<html lang="ru">\s*<head>\s*', "", s)
        s = s.replace('<meta charset="utf-8">\n', "")
        s = s.replace('<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n', "")
        s = s.replace("</head>\n<body>\n", "").replace("</body>\n</html>\n", "")
        s = re.sub(r"<title>[^<]*</title>", "<title>Главная АРПЕЛ</title>", s, count=1)
    p.write_text(s, encoding="utf-8")

print("\n".join(sorted(str(f.relative_to(out)).replace("\\", "/") for f in out.rglob("*") if f.is_file())))
