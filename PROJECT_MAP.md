# АРПЕЛ — главный сайт arpel.ru (карта)

Главная страница бренда АРПЕЛ: короткая, кинематографичная, три входа — Аренда, Продажа котельных, Производство модулей.
**04.12.2026: всё в одном месте.** Аренда перенесена сюда (`rent/site` - страница, `rent/tools`, `rent/docs`), папка `../АРПЕЛ` - архив. Один репозиторий `Ronnimaks/arpel` (открытый), ветка `main`; превью https://ronnimaks.github.io/arpel/ собирается само (`.github/workflows/pages.yml`, `build_deploy.py --preview`). Правила для агентов - `AGENTS.md` / `GEMINI.md`. Личное - в папках из `.gitignore`.

27.09.2026: `/production/` посвящена только подготовленным модулям под котельные без котла. Исходник — блок «ПРОИЗВОДСТВО» в `tools/build_pages.py`; стили `.prod-*` в `site/assets/site.css`. Новые изображения `site/assets/img/production-*.webp` описаны в `docs/PRODUCTION_VISUALS.md` и являются концептуальными визуализациями. Главная карточка направления обновлена в `site/index.html`.
01.12.2026: добавлена страница `/heating/` (четвёртое направление - монтаж систем отопления под ключ). Исходник - блок «МОНТАЖ ОТОПЛЕНИЯ» в `tools/build_pages.py`; стили `.addon-service` и `.heat-*` в `site/assets/site.css`; блок перехода добавлен на главную `site/index.html`. Изображения `site/assets/img/heating-*.webp` описаны в `docs/HEATING_VISUALS.md`.

| Что | Где |
| --- | --- |
| Портрет клиента по трём направлениям | `docs/ПОРТРЕТ_КЛИЕНТА.md` |
| План главной и страниц | `docs/ПЛАН_ГЛАВНОЙ.md` |
| Кадры производства (генерация Максима) | `МАТЕРИАЛЫ/` |
| Журнал решений | `WORK_LOG.md` |
| Контрольные точки | `BACKUPS/` |
| Доступы (Beget, домены, ключ выкладки) — вне git, не на хостинг | `ДОСТУПЫ/ДОСТУПЫ_АРПЕЛ.md` |
| Главная (правится вручную) | `site/index.html` |
| Продажа, производство, монтаж отопления, политика | генерируются `tools/build_pages.py` → `site/sales/`, `site/production/`, `site/heating/`, `site/privacy/` - править скрипт, не HTML |
| Стили и поведение всех страниц | `site/assets/site.css`, `site/assets/site.js` |
| Картинки (webp) | `site/assets/img/` |
| Для поисковиков | `site/sitemap.xml`, `site/robots.txt` |
| Локальный запуск | `python -m http.server 8770 --directory site` → http://127.0.0.1:8770 |
| Сборка временной версии | `python tools/build_preview.py <папка>` |
| Временная ссылка для показа | https://claude.ai/artifact/YGHLkaFhDePejuKH1TNYjm |
| Актуальный публичный предпросмотр `/production/` | https://ronnimaks.github.io/arpel-production-preview/production/ (без входа) |
| Актуальный публичный предпросмотр `/heating/` | https://ronnimaks.github.io/arpel-heating-preview/heating/ (без входа) |
| Репозиторий опубликованного дизайна | https://github.com/Ronnimaks/arpel-production-preview — только статические файлы сайта |
| Копия для обновления GitHub Pages | `BACKUPS/github-pages-20260929/`, ветка `main`, корень репозитория |

Адреса: arpel.ru/rent, /sales, /production, /heating. Хостинг Timeweb (с 15.11.2026, до этого Beget). Выкладка: `bash tools/deploy.sh` (Timeweb + копия на GitHub Ronnimaks/arpel-site). Заявки: CRM на сервере + общий Телеграм-чат.
