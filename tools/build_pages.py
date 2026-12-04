"""Собирает внутренние страницы (продажа, производство, политика) из общей шапки и подвала.

Главная site/index.html правится вручную. Внутренние страницы редактировать здесь,
затем запустить:  python tools/build_pages.py
"""
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
PHONE, PHONE_TEXT = "+79295768740", "+7 929 576-87-40"
# До переезда на arpel.ru аренда живёт на временном адресе; при выкладке заменить на ../rent/
RENT = "../rent/"

GLYPHS = """<svg viewBox="0 0 118 100"><path d="M0 100 L47 0 L71 0 L118 100 L93 100 L59 28 L25 100 Z" fill="currentColor"/><path d="M44 100 L59 66 L74 100 Z" fill="#FF8A00"/></svg>
        <svg viewBox="0 0 118 100"><path d="M0 0 H85 A33 33 0 0 1 85 66 H25 V100 H0 Z M25 25 H85 A8 8 0 0 1 85 41 H25 Z" fill="currentColor" fill-rule="evenodd"/></svg>
        <svg viewBox="0 0 118 100"><path d="M0 0 H118 V100 H93 V25 H25 V100 H0 Z" fill="currentColor"/></svg>
        <svg viewBox="0 0 118 100"><rect fill="#FF8A00" height="25" width="118" y="0"/><rect fill="#FF8A00" height="25" width="118" y="37.5"/><rect fill="#FF8A00" height="25" width="118" y="75"/></svg>
        <svg viewBox="0 0 118 100"><path d="M0 100 L47 0 L71 0 L118 100 L93 100 L59 28 L25 100 Z" fill="currentColor"/></svg>"""

PHONE_SVG = """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5.2 3.5h3.1l1.6 4.1-2 1.3a11 11 0 0 0 5.2 5.2l1.3-2 4.1 1.6v3.1a1.9 1.9 0 0 1-2.1 1.9A16.3 16.3 0 0 1 3.3 5.6 1.9 1.9 0 0 1 5.2 3.5z"/></svg>"""
ARROW = """<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>"""

LINKS = [
    ("rent", "Аренда", RENT),
    ("sales", "Продажа", "../sales/"),
    ("production", "Производство", "../production/"),
    ("heating", "Монтаж отопления", "../heating/"),
]


def logo():
    return f"""<a class="logo" href="../" aria-label="АРПЕЛ — на главную">
      <span class="mark" aria-hidden="true">
        {GLYPHS}
      </span>
      <span class="slogan">Модульные решения</span>
    </a>"""


def head(title, desc, slug, image):
    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://arpel.ru/{slug}/">
<meta name="theme-color" content="#101315">
<meta property="og:type" content="website">
<meta property="og:site_name" content="АРПЕЛ">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://arpel.ru/{slug}/">
<meta property="og:image" content="https://arpel.ru/assets/img/{image}">
<meta property="og:locale" content="ru_RU">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="../assets/icons/icon-120.png" type="image/png" sizes="120x120">
<link rel="icon" href="../assets/icons/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="../assets/icons/apple-touch-icon.png">
<link rel="preload" href="../assets/fonts/onest-cyrillic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/fonts.css">
<link rel="stylesheet" href="../assets/site.css">
"""


def nav(current):
    items = "\n".join(
        f'      <li><a href="{href}"{" aria-current=\"page\"" if key == current else ""}>{label}</a></li>'
        for key, label, href in LINKS)
    return f"""<nav class="nav" aria-label="Главное меню">
  <div class="wrap">
    {logo()}
    <ul class="nav-links">
{items}
    </ul>
    <a class="phone" href="tel:{PHONE}" aria-label="Позвонить: {PHONE_TEXT}">
      {PHONE_SVG}
      <span class="tip">{PHONE_TEXT}</span>
    </a>
  </div>
</nav>
"""


def lead_form(title, sub, interest):
    chips = [("Аренда котельной", "Аренда"), ("Покупка котельной", "Покупка"),
             ("Модуль под котельную", "Модуль"), ("Монтаж отопления", "Монтаж отопления"),
             ("Не знаю", "Пока не знаю")]
    radios = "\n".join(
        f'        <label><input type="radio" name="interest" value="{v}"{" checked" if v == interest else ""}><span>{t}</span></label>'
        for v, t in chips)
    return f"""<section class="section lead" id="lead" aria-labelledby="lead-title">
  <div class="wrap lead-grid">
    <div class="reveal">
      <p class="eyebrow">Заявка</p>
      <h2 id="lead-title">{title}</h2>
      <p class="sub">{sub}</p>
      <a class="call" href="tel:{PHONE}">
        <span class="phone" aria-hidden="true">{PHONE_SVG}</span>
        <span><strong>{PHONE_TEXT}</strong><small>или позвоните сразу</small></span>
      </a>
    </div>
    <form class="reveal d1" data-lead novalidate>
      <div class="field"><label for="f-name">Как к вам обращаться</label><input id="f-name" name="name" autocomplete="name" placeholder="Имя"></div>
      <div class="field"><label for="f-phone">Телефон</label><input id="f-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="+7 900 000-00-00" required></div>
      <fieldset class="chips">
        <legend>Что интересует</legend>
{radios}
      </fieldset>
      <label class="consent"><input type="checkbox" name="consent" required><span>Согласен на <a href="../consent/">обработку персональных данных</a>, с <a href="../privacy/">политикой конфиденциальности</a> ознакомлен</span></label>
      <input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
      <button class="btn" type="submit">Оставить заявку</button>
      <p class="form-note" role="status" hidden></p>
    </form>
  </div>
</section>
"""


OTHER = {
    "rent": (RENT, "rent-thumb", "card-rent.webp", "Тепло в аренду", "Котельная на сезон, помесячная оплата"),
    "sales": ("../sales/", "", "card-sales.webp", "Котельная в собственность", "Пять моделей для 400-1&nbsp;800&nbsp;м²"),
    "production": ("../production/", "", "production-hero.webp", "Модули под котельные", "Готовое помещение под ваше оборудование"),
    "heating": ("../heating/", "", "heating-hero.webp", "Монтаж отопления под ключ", "Разводка, приборы и запуск в здании"),
}


def others(current):
    cards = "\n".join(
        f"""      <a class="other" href="{href}"><img src="../assets/img/{img}" alt="" loading="lazy" decoding="async"><span><b>{t}</b><span>{s}</span></span></a>"""
        for key, (href, _, img, t, s) in OTHER.items() if key != current)
    return f"""<section class="section" style="padding-top:0" aria-labelledby="oth-title">
  <div class="wrap">
    <div class="section-head reveal"><p class="eyebrow">АРПЕЛ</p><h2 id="oth-title">Другие направления</h2></div>
    <div class="others reveal">
{cards}
    </div>
  </div>
</section>
"""


def footer():
    return f"""<footer class="foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        {logo()}
        <p style="margin-top:18px;max-width:34ch">Собственное производство модульных котельных и модулей из морских контейнеров. Доставка по России.</p>
      </div>
      <div>
        <h4>Направления</h4>
        <ul>
          <li><a href="{RENT}">Аренда котельных</a></li>
          <li><a href="../sales/">Продажа котельных</a></li>
          <li><a href="../production/">Производство модулей</a></li>
          <li><a href="../heating/">Монтаж отопления</a></li>
        </ul>
      </div>
      <div>
        <h4>Контакты</h4>
        <ul>
          <li><a href="tel:{PHONE}">{PHONE_TEXT}</a></li>
          <li><a href="../#lead">Оставить заявку</a></li>
        </ul>
      </div>
    </div>
    <div class="legal">
      <span>© 2026 АРПЕЛ</span>
      <span>ООО «ШАДВН КОМПАНИ» · ИНН 5040176909</span>
      <a href="../privacy/">Политика конфиденциальности</a>
    </div>
  </div>
</footer>

<script src="../assets/site.js" defer></script>
<script src="../assets/analytics.js" defer></script>
</body>
</html>
"""


def hero(eyebrow, h1, lede, mobile_img, desktop_img, alt, cta):
    return f"""<header class="page-hero">
  <picture>
    <source media="(max-width:759px)" srcset="../assets/img/{mobile_img}">
    <img class="bg" src="../assets/img/{desktop_img}" alt="{alt}" fetchpriority="high">
  </picture>
  <div class="wrap">
    <p class="eyebrow rise">{eyebrow}</p>
    <h1 class="rise">{h1}</h1>
    <p class="lede rise">{lede}</p>
    <div class="hero-actions rise">
      <a class="btn" href="#lead">{cta}</a>
      <a class="btn ghost" href="tel:{PHONE}">Позвонить</a>
    </div>
  </div>
</header>
"""


def points(items):
    return "\n".join(
        f'      <div class="point reveal{" d1" if i % 2 else ""}"><b>{t}</b><span>{s}</span></div>'
        for i, (t, s) in enumerate(items))


def ld(name, desc, slug):
    return f"""<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Service","name":"{name}","description":"{desc}",
"url":"https://arpel.ru/{slug}/","areaServed":"RU",
"provider":{{"@type":"Organization","name":"АРПЕЛ","url":"https://arpel.ru/","telephone":"+7-929-576-87-40"}}}}
</script>
</head>
<body>
"""


# ---------------- ПРОДАЖА ----------------
MODELS = [("50", "400–600"), ("75", "600–900"), ("100", "900–1&nbsp;200"), ("125", "1&nbsp;200–1&nbsp;500"), ("150", "1&nbsp;500–1&nbsp;800")]

sales_desc = "Модульные пеллетные котельные АРПЕЛ 50–150 кВт в собственность. Собственное производство, доставка и запуск. Для складов, цехов и ангаров без газа."
sales = (head("Купить модульную пеллетную котельную — АРПЕЛ", sales_desc, "sales", "boiler-warm.webp")
    + ld("Продажа модульных пеллетных котельных АРПЕЛ", sales_desc, "sales") + nav("sales") + "<main>\n"
    + hero("Продажа котельных", 'Модульная котельная <span class="hot">в собственность</span>',
           "Готовая пеллетная котельная с нашего производства. Привозим, ставим, запускаем — для складов, цехов и ангаров без газа.",
           "boiler-v.webp", "boiler-warm.webp", "Модульная пеллетная котельная АРПЕЛ у склада", "Получить расчёт")
    + f"""<section class="section" aria-labelledby="s-what">
  <div class="wrap">
    <div class="section-head reveal"><p class="eyebrow">Что вы получаете</p><h2 id="s-what">Тепло для зданий, где нет газа</h2></div>
    <div class="points">
{points([
    ("Готова с завода", "Котёл, теплоаккумулятор 500 л, обвязка и шнековая подача собраны на производстве."),
    ("Работает сама", "Автоматика держит температуру, контроль по Wi‑Fi. Пеллеты — примерно раз в 3–4 дня."),
    ("Монтаж за один день", "На подготовленном объекте: модуль ставится рядом со зданием и подключается к отоплению."),
    ("Остаётся вашим активом", "Котельную можно перевезти на другой объект вместе с бизнесом."),
])}
    </div>
  </div>
</section>

<section class="section" style="padding-top:0" aria-labelledby="s-models">
  <div class="wrap">
    <div class="section-head reveal"><p class="eyebrow">Линейка</p><h2 id="s-models">Пять моделей</h2></div>
    <div class="models reveal">
{chr(10).join(f'      <div class="model"><b>АРПЕЛ‑<i>{k}К</i></b><span>для {a}&nbsp;м²<small>{k} кВт</small></span></div>' for k, a in MODELS)}
    </div>
    <p class="note reveal">Площадь — ориентир. Точную мощность инженер подбирает по теплопотерям здания. Нужно больше 150 кВт — сделаем индивидуальный расчёт.</p>
  </div>
</section>

<section class="section" style="padding-top:0">
  <div class="wrap">
    <div class="banner reveal">
      <div><h3>Сначала попробуйте в аренду</h3><p>Поставим котельную на сезон. Понравится — выкупите.</p></div>
      <a class="btn ghost" href="{RENT}">Смотреть аренду {ARROW}</a>
    </div>
  </div>
</section>
"""
    + lead_form("Посчитаем котельную для вашего объекта", "Расскажите о здании — инженер подберёт модель и пришлёт расчёт.", "Покупка котельной")
    + others("sales") + "</main>\n" + footer())

# ---------------- ПРОИЗВОДСТВО ----------------
prod_desc = "Готовые утеплённые модули АРПЕЛ под котельное оборудование: двери, пол, внутренняя отделка и освещение. Стандартные модули в наличии, под заказ — 1,5–2 недели."
production = (head("Готовые модули под котельные — АРПЕЛ", prod_desc, "production", "production-hero.webp")
    + ld("Производство модулей под котельные АРПЕЛ", prod_desc, "production") + nav("production") + "<main>\n"
    + f"""<header class="prod-hero">
  <picture class="prod-hero-media">
    <source media="(max-width:699px)" srcset="../assets/img/production-hero-mobile.webp">
    <img src="../assets/img/production-hero.webp" alt="Визуализация готового модуля под котельную: графитовый корпус с двумя дверями" fetchpriority="high">
  </picture>
  <div class="wrap prod-hero-content">
    <p class="eyebrow rise">АРПЕЛ / собственное производство</p>
    <h1 class="rise">Готовый модуль <span class="hot">под вашу котельную</span></h1>
    <p class="prod-lede rise">Утеплённое помещение на базе морского контейнера. Пол, отделка, двери и освещение уже готовы. Вы размещаете своё котельное оборудование.</p>
    <div class="prod-hero-facts rise"><span><i></i>Стандартные модули в наличии</span><span><i></i>Под заказ — 1,5–2 недели</span></div>
    <div class="hero-actions rise"><a class="btn" href="#lead">Получить расчёт</a><a class="btn ghost" href="tel:{PHONE}">Позвонить</a></div>
    <p class="prod-visual-note rise">Визуализация. Фактический вид зависит от согласованной комплектации.</p>
  </div>
</header>

<section class="section prod-intro" aria-labelledby="prod-intro-title">
  <div class="wrap prod-intro-grid">
    <p class="eyebrow reveal">01 / идея продукта</p>
    <div class="reveal"><h2 id="prod-intro-title">Вам нужна котельная.<br><span class="hot">Мы готовим для неё место.</span></h2>
      <p>АРПЕЛ превращает морской контейнер в готовый модуль под размещение котельного оборудования. Вместо отдельной подготовки корпуса, пола, дверей и внутреннего пространства вы получаете собранное изделие, которое можно доставить на подготовленную площадку.</p></div>
  </div>
</section>

<section class="section prod-build" id="composition" aria-labelledby="prod-build-title">
  <div class="wrap">
    <div class="section-head reveal"><p class="eyebrow">02 / готовность модуля</p><h2 id="prod-build-title">Посмотрите, что уже сделано</h2><p>Основа готова до установки вашего котла. Точный состав фиксируем при согласовании заказа.</p></div>
    <figure class="prod-cutaway reveal"><img src="../assets/img/production-cutaway.webp" alt="Иллюстрация модуля в разрезе: утеплённый корпус, готовый пол, внутренняя отделка, двери и свет" loading="lazy" decoding="async"><figcaption>Концептуальная визуализация конструкции. Материалы и размеры уточняются в спецификации.</figcaption></figure>
    <div class="prod-components">
      <article class="prod-component reveal"><span>01</span><h3>Основа из контейнера</h3><p>Металлический корпус, подготовленный под размещение котельной.</p></article>
      <article class="prod-component reveal"><span>02</span><h3>Утепление</h3><p>Модуль передаётся утеплённым; конструкцию уточняем под задачу.</p></article>
      <article class="prod-component reveal"><span>03</span><h3>Готовый пол</h3><p>Внутри уже есть законченная поверхность пола.</p></article>
      <article class="prod-component reveal"><span>04</span><h3>Внутренняя отделка</h3><p>Помещение подготовлено для следующего этапа оснащения.</p></article>
      <article class="prod-component reveal"><span>05</span><h3>Двери</h3><p>В том числе рассматриваем исполнение с двумя дверями.</p></article>
      <article class="prod-component reveal"><span>06</span><h3>Освещение</h3><p>Свет предусмотрен в готовом модуле; детали электрики согласуются отдельно.</p></article>
    </div>
  </div>
</section>

<section class="section prod-interior" aria-labelledby="prod-interior-title">
  <div class="wrap prod-interior-grid">
    <figure class="reveal"><img src="../assets/img/production-interior.webp" alt="Визуализация пустого внутреннего пространства модуля под монтаж оборудования" loading="lazy" decoding="async"><figcaption>Визуализация внутреннего пространства</figcaption></figure>
    <div class="prod-interior-copy reveal"><p class="eyebrow">03 / ваша инженерная часть</p><h2 id="prod-interior-title">Внутри — место для вашего решения</h2><p>Модуль поставляется без котла и отопительного оборудования. Вы выбираете оснащение и устанавливаете его под свой проект.</p><div class="prod-boundary"><b>АРПЕЛ</b><span>готовит модуль и его согласованную комплектацию</span><b>ВЫ</b><span>размещаете котельное оборудование</span></div><a class="prod-text-link" href="#lead">Обсудить ваш проект <span aria-hidden="true">↗</span></a></div>
  </div>
</section>

<section class="section prod-options" aria-labelledby="prod-options-title">
  <div class="wrap">
    <div class="section-head reveal"><p class="eyebrow">04 / под вашу схему</p><h2 id="prod-options-title">Подготовим конфигурацию вместе</h2><p>Расскажите, какое оборудование будет внутри. При обсуждении заказа уточним расположение дверей и возможность подготовки под электрику, вентиляцию и бункер.</p></div>
    <div class="prod-option-grid">
      <div class="prod-option reveal"><span>А</span><h3>Стандартный модуль</h3><p>Готовый вариант из наличия для тех, кому важно получить корпус без ожидания изготовления.</p><a href="#lead">Проверить наличие <span aria-hidden="true">→</span></a></div>
      <div class="prod-option reveal"><span>Б</span><h3>Модуль под заказ</h3><p>Согласуем состав и изготовим под вашу задачу. Ориентир по сроку — 1,5–2 недели.</p><a href="#lead">Запросить расчёт <span aria-hidden="true">→</span></a></div>
    </div>
    <p class="prod-options-note reveal">Электрощит, разводка, вентиляция, внутренний и наружный бункер — направления дальнейшей комплектации. Их наличие и состав подтверждаем для конкретного заказа.</p>
  </div>
</section>

<section class="section prod-process" aria-labelledby="prod-process-title"><div class="wrap">
  <div class="section-head reveal"><p class="eyebrow">05 / следующий шаг</p><h2 id="prod-process-title">От задачи до готового модуля</h2></div>
  <div class="prod-steps"><div class="reveal"><span>01</span><h3>Расскажите о задаче</h3><p>Какое оборудование планируете разместить и какие исходные размеры уже известны.</p></div><div class="reveal"><span>02</span><h3>Согласуем состав</h3><p>Уточним модуль, двери и подготовку пространства; зафиксируем комплектацию и цену.</p></div><div class="reveal"><span>03</span><h3>Получите модуль</h3><p>Выберите вариант в наличии или изготовление под заказ с ориентиром 1,5–2 недели.</p></div></div>
</div></section>

<section class="section prod-faq" aria-labelledby="prod-faq-title"><div class="wrap prod-faq-grid">
  <div class="reveal"><p class="eyebrow">06 / коротко о главном</p><h2 id="prod-faq-title">Что важно знать до заказа</h2></div>
  <div class="prod-faq-list reveal">
    <details><summary>Котёл входит в модуль?</summary><p>Нет. Мы говорим о подготовленном помещении под котельную. Котёл и остальное отопительное оборудование вы выбираете и устанавливаете под свой проект.</p></details>
    <details><summary>Что уже готово внутри?</summary><p>Утепление, пол, внутренняя отделка, двери и освещение. Конкретные материалы, исполнение и дополнительные работы фиксируем в согласованной комплектации.</p></details>
    <details><summary>Можно ли изменить расположение дверей?</summary><p>Обсудим при заказе. Виктор также рассматривает вариант модуля с двумя дверями; точную конфигурацию согласуем под ваше оборудование.</p></details>
    <details><summary>Сколько ждать модуль?</summary><p>Стандартные модули можно выбрать из наличия. Ориентир для изготовления под заказ — 1,5–2 недели. Наличие и срок для вашей комплектации уточним перед оформлением.</p></details>
    <details><summary>Как узнать стоимость?</summary><p>Расскажите, какое оборудование планируете разместить, и пришлите габариты или схему, если они есть. Мы уточним состав модуля и подготовим расчёт.</p></details>
  </div>
</div></section>

<section class="section prod-final" aria-labelledby="prod-final-title"><div class="wrap prod-final-grid">
  <div class="reveal"><p class="eyebrow">АРПЕЛ / модули под котельные</p><h2 id="prod-final-title">Сначала покажем, что вы получите. Потом посчитаем.</h2><p>Обсудим оборудование и предложим подходящую комплектацию модуля — без навязывания чужого котла.</p><div class="hero-actions"><a class="btn" href="#lead">Получить комплектацию и стоимость</a><a class="btn ghost" href="tel:{PHONE}">Позвонить Виктору</a></div></div>
  <figure class="reveal"><img src="../assets/img/production-hero.webp" alt="Визуализация готового модуля под котельную" loading="lazy" decoding="async"><figcaption>Концептуальная визуализация</figcaption></figure>
</div></section>
"""
    + lead_form("Расскажите, какой модуль вам нужен", "Оставьте телефон — обсудим оборудование, проверим наличие и подготовим расчёт.", "Модуль под котельную")
    + others("production") + "</main>\n" + footer())

# ---------------- МОНТАЖ ОТОПЛЕНИЯ ----------------
heat_desc = "Монтаж систем отопления под ключ для складов, цехов и ангаров от АРПЕЛ. Выезд инженера, расчёт, разводка магистралей, тепловентиляторы и запуск - вместе с котельной или отдельно."
heating = (head("Монтаж систем отопления под ключ - АРПЕЛ", heat_desc, "heating", "heating-hero.webp")
    + ld("Монтаж систем отопления под ключ АРПЕЛ", heat_desc, "heating") + nav("heating") + "<main>\n"
    + f"""<header class="prod-hero">
  <picture class="prod-hero-media">
    <source media="(max-width:699px)" srcset="../assets/img/heating-hero-mobile.webp">
    <img src="../assets/img/heating-hero.webp" alt="Визуализация системы отопления склада: магистральные трубы и водяные тепловентиляторы" fetchpriority="high">
  </picture>
  <div class="wrap prod-hero-content">
    <p class="eyebrow rise">АРПЕЛ / сопутствующая услуга</p>
    <h1 class="rise">Монтаж отопления <span class="hot">под ключ</span></h1>
    <p class="prod-lede rise">Проектируем и собираем внутреннее отопление для складов, цехов и ангаров. Работаем в связке с арендой или покупкой котельной АРПЕЛ - один подрядчик от тепла до каждого контура.</p>
    <div class="prod-hero-facts rise"><span><i></i>Выезд инженера и расчёт</span><span><i></i>Склады, цеха и ангары от 400&nbsp;м²</span><span><i></i>Вместе с котельной или отдельно</span></div>
    <div class="hero-actions rise"><a class="btn" href="#lead">Вызвать инженера</a><a class="btn ghost" href="tel:{PHONE}">Позвонить</a></div>
    <p class="prod-visual-note rise">Визуализация. Реальные фото и видео с объектов дополняются.</p>
  </div>
</header>

<section class="section prod-intro" aria-labelledby="heat-intro-title">
  <div class="wrap prod-intro-grid">
    <p class="eyebrow reveal">01 / зачем это вам</p>
    <div class="reveal"><h2 id="heat-intro-title">Котельная даёт тепло.<br><span class="hot">Мы доводим его до каждого метра.</span></h2>
      <p>Основные направления АРПЕЛ - производство, продажа и аренда модульных котельных. Но на объекте часто нет готовой разводки внутри здания или старая система не справляется. Наша бригада параллельно с поставкой котельной соберёт внутреннюю систему отопления: от ввода теплотрассы и гидроузла до магистралей, тепловентиляторов и автоматики.</p></div>
  </div>
</section>

<section class="section prod-build" id="scope" aria-labelledby="heat-build-title">
  <div class="wrap">
    <div class="section-head reveal"><p class="eyebrow">02 / что входит в монтаж</p><h2 id="heat-build-title">Полный контур внутри здания</h2><p>Берём на себя инженерный расчёт, комплектацию и сборку. Точный состав оборудования и работ фиксируем в спецификации после замеров.</p></div>
    <figure class="prod-cutaway reveal"><img src="../assets/img/heating-scheme.webp" alt="Концептуальная схема отопления склада: модульная котельная, теплотрасса, гидроузел, магистрали и тепловентиляторы" loading="lazy" decoding="async"><figcaption>Концептуальная схема системы отопления склада. Трассировка, диаметры и приборы подбираются под геометрию конкретного здания.</figcaption></figure>
    <div class="prod-components">
      <article class="prod-component reveal"><span>01</span><h3>Выезд инженера и схема</h3><p>Замеряем здание, учитываем высоту потолков, ворота, колонны и теплопотери. Готовим схему трасс и расстановки приборов.</p></article>
      <article class="prod-component reveal"><span>02</span><h3>Ввод теплотрассы</h3><p>Монтируем утеплённый трубопровод подачи и обратки между модульной котельной и зданием с аккуратным проходом стен.</p></article>
      <article class="prod-component reveal"><span>03</span><h3>Гидроузел и насосы</h3><p>Собираем котловой и вторичные контуры, насосные группы, систему фильтрации воды и балансировочные узлы.</p></article>
      <article class="prod-component reveal"><span>04</span><h3>Магистральная разводка</h3><p>Прокладываем трубы по расчётным диаметрам с гидрокомпенсаторами, опорами, креплениями и запорной арматурой.</p></article>
      <article class="prod-component reveal"><span>05</span><h3>Приборы обогрева</h3><p>Устанавливаем водяные тепловентиляторы (в том числе Volcano), регистры или радиаторы - под высоту и задачи помещения.</p></article>
      <article class="prod-component reveal"><span>06</span><h3>Автоматика и запуск</h3><p>Подключаем терморегуляторы, проводим опрессовку, балансировку контуров, пусконаладку и инструктаж персонала.</p></article>
    </div>
  </div>
</section>

<section class="section prod-interior" aria-labelledby="heat-sync-title">
  <div class="wrap prod-interior-grid">
    <figure class="reveal"><img src="../assets/img/heating-manifold.webp" alt="Визуализация промышленного гидроузла, насосных групп и трубопроводов отопления" loading="lazy" decoding="async"><figcaption>Визуализация узла обвязки и насосных групп</figcaption></figure>
    <div class="prod-interior-copy reveal"><p class="eyebrow">03 / в одних руках</p><h2 id="heat-sync-title">Один подрядчик - один результат</h2><p>Когда котельную ставит одна компания, а трубы тянет другая, при первых морозах стороны перекладывают ответственность друг на друга. Если АРПЕЛ делает и источник тепла, и систему внутри здания, гидравлика и мощности согласованы заранее.</p><div class="prod-boundary"><b>АРЕНДА + МОНТАЖ</b><span>привозим котельную на сезон и собираем отопление внутри склада</span><b>ПОКУПКА + МОНТАЖ</b><span>модуль в собственность и полная разводка под ключ</span><b>ОТДЕЛЬНО</b><span>монтаж системы отопления под ваш действующий или новый котёл</span></div><a class="prod-text-link" href="#lead">Заказать выезд инженера <span aria-hidden="true">↗</span></a></div>
  </div>
</section>

<section class="section heat-cases" id="cases" aria-labelledby="heat-cases-title">
  <div class="wrap">
    <div class="section-head reveal"><p class="eyebrow">04 / кейсы и решения</p><h2 id="heat-cases-title">Примеры систем отопления</h2><p>Склады, производственные цеха и ангары. Раздел пополняется реальными фотографиями и видеообзорами с наших объектов.</p></div>
    <div class="heat-case-grid">
      <article class="heat-case reveal">
        <div class="heat-case-media">
          <img src="../assets/img/heating-case-warehouse.webp" alt="Визуализация системы отопления склада 1200 квадратных метров с тепловентиляторами" loading="lazy" decoding="async">
          <span class="heat-case-tag accent">КСО 100 кВт · под ключ</span>
        </div>
        <div class="heat-case-body">
          <h3>Склад 1&nbsp;200&nbsp;м², Московская область</h3>
          <p class="heat-case-sub">Модульная котельная и внутренняя система воздушного отопления с разводкой по периметру.</p>
          <dl class="heat-specs">
            <div><dt>Габариты</dt><dd>60 × 20&nbsp;м, двое ворот</dd></div>
            <div><dt>Источник тепла</dt><dd>Котельная 100&nbsp;кВт в модуле</dd></div>
            <div><dt>Приборы</dt><dd>5 тепловентиляторов Volcano</dd></div>
            <div><dt>Узлы</dt><dd>Гидроузел, 4 контура, компенсаторы</dd></div>
          </dl>
          <div class="heat-case-foot"><i></i>По реальному инженерному расчёту</div>
        </div>
      </article>
      <article class="heat-case reveal d1">
        <div class="heat-case-media">
          <img src="../assets/img/heating-case-workshop.webp" alt="Визуализация отопления производственного цеха с магистральными трубами и тепловентиляторами" loading="lazy" decoding="async">
          <span class="heat-case-tag">Цех · типовой проект</span>
        </div>
        <div class="heat-case-body">
          <h3>Производственный цех 500-900&nbsp;м²</h3>
          <p class="heat-case-sub">Зональный прогрев рабочей площадки и бытовых помещений с управлением температурой.</p>
          <dl class="heat-specs">
            <div><dt>Объект</dt><dd>Цех + зона офиса / раздевалки</dd></div>
            <div><dt>Источник тепла</dt><dd>Котельная 50-75&nbsp;кВт</dd></div>
            <div><dt>Приборы</dt><dd>Тепловентиляторы + радиаторы</dd></div>
            <div><dt>Управление</dt><dd>Терморегуляторы по зонам</dd></div>
          </dl>
          <div class="heat-case-foot"><i></i>Фото и видео с объекта дополняются</div>
        </div>
      </article>
      <article class="heat-case reveal d2">
        <div class="heat-case-media">
          <img src="../assets/img/card-sales.webp" alt="Модульная котельная АРПЕЛ с вводом теплотрассы в складское здание" loading="lazy" decoding="async">
          <span class="heat-case-tag">Аренда + монтаж</span>
        </div>
        <div class="heat-case-body">
          <h3>Запуск тепла на базе аренды котельной</h3>
          <p class="heat-case-sub">Когда склад нужно запустить к сезону быстро: ставим арендный модуль и сразу делаем разводку.</p>
          <dl class="heat-specs">
            <div><dt>Формат</dt><dd>Аренда модуля + монтаж внутри</dd></div>
            <div><dt>Ввод</dt><dd>Теплотрасса в здание и обвязка</dd></div>
            <div><dt>Приборы</dt><dd>Подбор по высоте и теплопотерям</dd></div>
            <div><dt>Старт</dt><dd>Выезд инженера и точная смета</dd></div>
          </dl>
          <div class="heat-case-foot"><i></i>Видеообзор с объекта готовится</div>
        </div>
      </article>
    </div>
    <p class="heat-cases-note reveal">Изображения на карточках - концептуальные визуализации. Живые фотографии и видеоролики смонтированных систем отопления добавляются по мере съёмок на объектах.</p>
  </div>
</section>

<section class="section prod-options" aria-labelledby="heat-options-title">
  <div class="wrap">
    <div class="section-head reveal"><p class="eyebrow">05 / форматы работы</p><h2 id="heat-options-title">Выберите удобный сценарий</h2><p>Подключаемся на любом этапе: когда вы только планируете аренду котельной или когда источник тепла уже есть на объекте.</p></div>
    <div class="prod-option-grid">
      <div class="prod-option reveal"><span>А</span><h3>Вместе с котельной АРПЕЛ</h3><p>При аренде или покупке нашей модульной котельной параллельно монтируем внутреннюю систему отопления. Оборудование и контуры согласованы с первого дня.</p><a href="#lead">Обсудить комплекс <span aria-hidden="true">→</span></a></div>
      <div class="prod-option reveal"><span>Б</span><h3>Отдельный монтаж отопления</h3><p>У вас уже есть котёл или вы строите новый склад. Организуем выезд инженера, сделаем расчёт теплопотерь, схему, спецификацию и смонтируем систему под ключ.</p><a href="#lead">Вызвать инженера <span aria-hidden="true">→</span></a></div>
    </div>
    <p class="prod-options-note reveal">Точный состав материалов, диаметры магистралей, количество тепловентиляторов и стоимость фиксируются в подробной смете после замеров или изучения плана здания.</p>
  </div>
</section>

<section class="section prod-process" aria-labelledby="heat-process-title"><div class="wrap">
  <div class="section-head reveal"><p class="eyebrow">06 / следующий шаг</p><h2 id="heat-process-title">От выезда инженера до тепла в здании</h2></div>
  <div class="prod-steps"><div class="reveal"><span>01</span><h3>Выезд инженера и замеры</h3><p>Приезжаем на объект, осматриваем здание, ворота, утепление и место ввода. Либо делаем первичный расчёт по вашему плану.</p></div><div class="reveal"><span>02</span><h3>Схема и подробная смета</h3><p>Рисуем схему расстановки приборов и трасс, считаем трубы, арматуру и монтаж. Вы видите понятный расчёт до начала работ.</p></div><div class="reveal"><span>03</span><h3>Монтаж и пусконаладка</h3><p>Завозим материалы, собираем гидроузел, магистрали и приборы обогрева, опрессовываем систему и запускаем тепло.</p></div></div>
</div></section>

<section class="section prod-faq" aria-labelledby="heat-faq-title"><div class="wrap prod-faq-grid">
  <div class="reveal"><p class="eyebrow">07 / коротко о главном</p><h2 id="heat-faq-title">Частые вопросы по монтажу</h2></div>
  <div class="prod-faq-list reveal">
    <details><summary>Можно ли заказать монтаж отопления вместе с арендой котельной?</summary><p>Да. Это один из самых удобных вариантов: вы берёте модульную котельную АРПЕЛ в аренду, а наши специалисты параллельно монтируют внутреннюю систему отопления в здании. Все узлы сразу стыкуются между собой.</p></details>
    <details><summary>Вы монтируете отопление только со своими котельными?</summary><p>Нет, мы выполняем монтаж и отдельно - под ваш действующий или планируемый источник тепла. Инженер оценит параметры котла и подберёт подходящую схему разводки.</p></details>
    <details><summary>Для каких зданий подходит эта услуга?</summary><p>Основной профиль - промышленные и коммерческие объекты: склады, ангары, производственные цеха, автосервисы и базы площадью от 400&nbsp;м² и выше.</p></details>
    <details><summary>Как организовать выезд инженера и расчёт?</summary><p>Оставьте телефон в форме ниже или позвоните нам. Инженер уточнит адрес и базовые параметры здания, согласует время выезда, снимет замеры и подготовит схему со сметой.</p></details>
    <details><summary>Как формируется стоимость монтажа?</summary><p>Цена зависит от площади, высоты потолков, утепления, длины магистралей и типа приборов обогрева. После осмотра объекта или изучения чертежей готовим подробную спецификацию без скрытых доплат.</p></details>
  </div>
</div></section>

<section class="section prod-final" aria-labelledby="heat-final-title"><div class="wrap prod-final-grid">
  <div class="reveal"><p class="eyebrow">АРПЕЛ / монтаж отопления под ключ</p><h2 id="heat-final-title">Приедем на объект и просчитаем систему отопления</h2><p>Оценим здание, предложим понятную схему разводки и подготовим спецификацию - отдельно или вместе с котельной АРПЕЛ.</p><div class="hero-actions"><a class="btn" href="#lead">Заказать выезд инженера</a><a class="btn ghost" href="tel:{PHONE}">Позвонить</a></div></div>
  <figure class="reveal"><img src="../assets/img/heating-final.webp" alt="Инженер осматривает коллекторный узел и ряд тепловентиляторов Volcano в цехе" loading="lazy" decoding="async"><figcaption>Концептуальная визуализация</figcaption></figure>
</div></section>
"""
    + lead_form("Организуем выезд инженера на объект", "Оставьте телефон - уточним параметры здания, согласуем выезд и просчитаем систему отопления.", "Монтаж отопления")
    + others("heating") + "</main>\n" + footer())

# ---------------- ПОЛИТИКА ----------------
privacy = (head("Политика конфиденциальности — АРПЕЛ", "Политика обработки персональных данных на сайте АРПЕЛ.", "privacy", "og.jpg")
    + '<meta name="robots" content="noindex,follow">\n</head>\n<body>\n' + nav("") + f"""<main class="wrap prose">
<h1>Политика обработки персональных данных</h1>
<h2>1. Кто обрабатывает данные</h2>
<p>Оператор: ООО «ШАДВН КОМПАНИ», ИНН 5040176909, ОГРН 1225000005955, адрес: 140108, Московская область, г.&nbsp;Раменское, ул.&nbsp;Красноармейская, 133 (Литер&nbsp;5Б), e-mail для обращений: <a href="mailto:shadvnpack@gmail.com">shadvnpack@gmail.com</a>.</p>
<h2>2. Какие данные мы получаем</h2>
<p>Имя и номер телефона, которые вы указываете в форме заявки, а также выбранное направление и параметры здания, если вы заполняли расчёт на странице аренды. Технические данные: страница, с которой отправлена заявка, и рекламная метка перехода.</p>
<h2>3. Зачем</h2>
<p>Чтобы связаться с вами по заявке, подобрать решение и подготовить расчёт стоимости.</p>
<h2>4. Основание</h2>
<p>Ваше согласие, которое вы даёте, отмечая галочку в форме (Федеральный закон № 152-ФЗ «О персональных данных»). Полный текст согласия - на отдельной странице: <a href="../consent/">Согласие на обработку персональных данных</a>.</p>
<h2>5. Где и сколько хранятся</h2>
<p>Данные хранятся на серверах в Российской Федерации. Для быстрого ответа заявка направляется на рабочую электронную почту Оператора (почтовый сервис с серверами в Российской Федерации). За пределы Российской Федерации персональные данные не передаются. Данные обрабатываются до достижения цели или до отзыва согласия. Другим третьим лицам данные передаются только в случаях, предусмотренных законом.</p>
<h2>6. Cookie и Яндекс Метрика</h2>
<p>Сайт использует cookie - небольшие файлы, которые браузер хранит на вашем устройстве, - и сервис веб-аналитики Яндекс Метрика (ООО «Яндекс»). Они нужны, чтобы понимать, как посетители пользуются сайтом, и делать его удобнее.</p>
<p>Метрика получает: IP-адрес, сведения о браузере, устройстве и операционной системе, cookie-идентификатор, адреса просмотренных страниц и источник перехода, время на сайте, действия на странице (прокрутка, нажатия, в том числе в виде записи посещения - «Вебвизор»). Эти данные обрабатываются в обобщённом виде для статистики и хранятся на серверах Яндекса в Российской Федерации.</p>
<p>При первом посещении сайт показывает уведомление об использовании cookie. Продолжая пользоваться сайтом, вы соглашаетесь с их использованием. Отключить или удалить cookie можно в настройках браузера; отказаться от учёта в Метрике - по <a href="https://yandex.ru/support/metrica/general/opt-out.html" rel="noopener">инструкции Яндекса</a>. Сайт при этом продолжит работать.</p>
<h2>7. Ваши права</h2>
<p>Вы можете узнать, какие данные у нас есть, потребовать их уточнить или удалить, отозвать согласие — написав на <a href="mailto:shadvnpack@gmail.com">shadvnpack@gmail.com</a>.</p>
<p style="margin-top:28px"><a href="../">← На главную</a></p>
</main>
""" + footer())

# ---------------- СОГЛАСИЕ НА ОБРАБОТКУ ПДн (отдельный документ, 152-ФЗ ст. 9) ----------------
consent = (head("Согласие на обработку персональных данных — АРПЕЛ", "Согласие на обработку персональных данных при отправке заявки на сайте АРПЕЛ.", "consent", "og.jpg")
    + '<meta name="robots" content="noindex,follow">\n</head>\n<body>\n' + nav("") + f"""<main class="wrap prose">
<h1>Согласие на обработку персональных данных</h1>
<p>Отмечая галочку в форме заявки на сайте arpel.ru и отправляя заявку, я свободно, своей волей и в своём интересе даю конкретное, предметное, информированное, сознательное и однозначное согласие ООО «ШАДВН КОМПАНИ» (ИНН 5040176909, ОГРН 1225000005955, адрес: 140108, Московская область, г.&nbsp;Раменское, ул.&nbsp;Красноармейская, 133 (Литер&nbsp;5Б)), далее - Оператор, на обработку моих персональных данных на следующих условиях.</p>
<h2>1. Какие данные</h2>
<p>Имя; номер телефона; выбранное направление и параметры здания, если я указал их в форме; страница, с которой отправлена заявка, и рекламная метка перехода.</p>
<h2>2. Цель обработки</h2>
<p>Связаться со мной по заявке, подобрать решение и подготовить расчёт стоимости.</p>
<h2>3. Какие действия с данными</h2>
<p>Сбор, запись, систематизация, накопление, хранение, уточнение (обновление, изменение), извлечение, использование, передача (предоставление, доступ) сотрудникам Оператора, в том числе по электронной почте для быстрого ответа, блокирование, удаление, уничтожение. Обработка ведётся с использованием средств автоматизации и без них.</p>
<h2>4. Срок действия и отзыв согласия</h2>
<p>Согласие действует до достижения цели обработки или до его отзыва. Отозвать согласие можно в любой момент, написав Оператору на <a href="mailto:shadvnpack@gmail.com">shadvnpack@gmail.com</a>. После отзыва Оператор прекращает обработку и удаляет данные в течение 10 рабочих дней, если иное не предусмотрено законом.</p>
<h2>5. Политика</h2>
<p>Я ознакомлен с <a href="../privacy/">Политикой обработки персональных данных</a> Оператора.</p>
<p style="margin-top:28px"><a href="../">← На главную</a></p>
</main>
""" + footer())

for slug, html in (("sales", sales), ("production", production), ("heating", heating), ("privacy", privacy), ("consent", consent)):
    out = SITE / slug / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("ok", out.relative_to(SITE))
