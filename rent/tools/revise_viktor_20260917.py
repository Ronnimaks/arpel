"""One-time content revision from the approved 17 September brief."""
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / 'site/index.html'
doc = BeautifulSoup(PAGE.read_text(encoding='utf-8'), 'html.parser')
assert doc.select_one('.power .mdl').get_text() == 'AP-50K', 'Already revised; do not rerun'


def html(selector, markup):
    target = doc.select_one(selector)
    assert target is not None, selector
    target.clear()
    fragment = BeautifulSoup(markup, 'html.parser')
    for item in list(fragment.contents):
        target.append(item)


def text(selector, value):
    target = doc.select_one(selector)
    assert target is not None, selector
    target.string = value


text('title', 'Модульные котельные АРПЕЛ в аренду — тепло как сервис')
meta = doc.new_tag('meta', attrs={'name': 'description', 'content': 'Аренда готовых модульных пеллетных котельных АРПЕЛ мощностью 50–150 кВт. Подбор для складов, цехов, ангаров и автосервисов. Москва, область и ближайшие регионы.'})
doc.head.append(meta)
doc.select_one('link[href*="fonts.googleapis.com/css2"]')['href'] = 'https://fonts.googleapis.com/css2?family=Onest:wght@400;500;600;700;800&display=swap'

html('.hero-copy', '''
<p class="eyebrow">АРПЕЛ — тепло как сервис</p>
<h1>Модульные котельные АРПЕЛ <span class="hot">в аренду</span></h1>
<p class="hero-promise">Промышленное тепло без покупки собственной котельной</p>
<p class="lede">Готовый модуль для отопления складов, цехов, ангаров и производственных помещений.</p>
<div class="cta-row"><a class="btn" href="#raschet">Получить расчёт для объекта</a></div>
<ul class="hero-benefits">
<li>Монтаж и запуск за один день <span>на подготовленном объекте</span></li>
<li>Без капитальных вложений <span>на покупку котельной</span></li>
<li>Готовая заводская комплектация</li><li>Автоматическая работа</li>
<li>Удалённый контроль</li><li>Сезонное обслуживание</li>
</ul>''')

text('.scan h2', 'Снаружи модуль — внутри готовая котельная')
text('.scan .sub', 'Оборудование смонтировано на производстве. Переключите вид, чтобы рассмотреть модуль и внутреннюю компоновку.')
doc.select_one('#outside-view')['alt'] = 'Внешний вид модульной котельной АРПЕЛ'
html('.parts', '''
<div class="part"><h3 class="t">Автоматическая работа котельной</h3>
<p>Котельная регулирует мощность котла под текущую тепловую нагрузку, поддерживает установленную температуру теплоносителя и контролирует основные параметры работы.</p></div>
<div class="part"><h3 class="t">Автоматическая подача топлива</h3>
<p>Пеллеты поступают из бункера в горелку при помощи шнека. Бункер загружается ориентировочно раз в 3–4 дня; одна загрузка занимает около 10–15 минут.</p>
<p class="part-note">Это время на загрузку топлива. Регламентное обслуживание выполняется отдельно.</p></div>
<div class="part"><h3 class="t">Гидравлическая обвязка</h3>
<p>Теплоаккумулятор объёмом 500 литров, циркуляционные насосы, группа безопасности и расширительный бак.</p>
<details class="equipment-details"><summary>Полная комплектация</summary><ul>
<li>Один пеллетный котёл</li><li>Вертикальный теплоаккумулятор 500 л</li>
<li>Циркуляционные насосы, группа безопасности и расширительный бак</li>
<li>Трубопроводы и запорная арматура</li><li>Выход к внешнему контуру отопления объекта</li>
<li>Модуль управления и место для обслуживания оборудования</li></ul></details></div>''')

automation = doc.select_one('#automation')
html('#automation .pb-cap', '''<p class="eyebrow">Управление</p>
<h2>Модуль управления с сенсорным экраном</h2>
<p>На экране задаётся температура теплоносителя: стандартно 65–70 °C, максимальная настройка — до 75 °C.</p>
<p class="remote-access"><strong>Удалённый доступ через Wi‑Fi</strong>Контроль параметров работы котельной и настроек автоматики.</p>
<p class="control-note">Автоматика не отменяет загрузку топлива и регламентное обслуживание.</p>''')
doc.select_one('.scan').insert_after(automation.extract())

text('.steps h2', 'От заявки до тепла — без капитального строительства котельной')
text('.steps .sub', 'Котельная приезжает в готовом модульном исполнении. Вам не нужно покупать котёл, собирать оборудование и строить для него отдельную капитальную котельную.')
html('.steps-grid', '''
<div class="step"><span class="n">Шаг 1</span><h3 class="t">Расчёт со специалистом</h3><p>Наш инженер уточняет характеристики здания и расчётные теплопотери. По результатам подбираем модель АРПЕЛ и рассчитываем стоимость.</p>
<details class="equipment-details"><summary>Что учитываем при расчёте</summary><ul>
<li>Площадь и высоту объекта</li><li>Материал и толщину стен, конструкцию кровли</li><li>Количество и размеры ворот</li><li>Требуемую температуру и режим работы</li><li>Расчётные теплопотери</li></ul></details></div>
<div class="step"><span class="n">Шаг 2</span><h3 class="t">Доставка и установка</h3><p>Привозим готовую котельную и устанавливаем её на подготовленную площадку.</p></div>
<div class="step"><span class="n">Шаг 3</span><h3 class="t">Подключение и запуск</h3><p>Подключаем к внешнему контуру отопления объекта, настраиваем автоматику и запускаем оборудование. На подготовленном объекте монтаж и запуск выполняются за один день.</p></div>
<div class="step"><span class="n">Шаг 4</span><h3 class="t">Инструктаж</h3><p>Обучаем ответственных сотрудников правилам эксплуатации, загрузки топлива и контроля оборудования.</p></div>
<div class="step"><span class="n">Шаг 5</span><h3 class="t">Завершение сезона</h3><p>Приезжаем, очищаем, консервируем и опечатываем котельную.</p>
<details class="equipment-details"><summary>Продление или вывоз</summary><p>При продлении договора котельная может остаться на объекте. Следующей осенью мы выполняем повторную подготовку и запуск. Если договор не продлевается, демонтируем и вывозим котельную.</p></details></div>''')
note = doc.new_tag('p', attrs={'class': 'section-note'})
note.string = 'Не требуется строительство капитальной котельной. Необходимость дополнительных документов и согласований определяется после инженерной оценки объекта.'
doc.select_one('.steps-grid').insert_after(note)

# Keep the licensed source available without developer terminology in the map block.
doc.select_one('.map-attribution').decompose()
attribution = BeautifulSoup('<p class="map-source">Карта: <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">© OpenStreetMap</a> · <a href="map-sources.html">Источники</a></p>', 'html.parser').p
doc.select_one('footer .wrap').append(attribution)
html('#warehouse .pb-cap', '''<p class="eyebrow">Кому подходит</p><h2>Тепло для промышленных и коммерческих объектов</h2><p>Склады, цеха, ангары, производственные помещения, автосервисы и другие объекты без магистрального газа.</p><p class="control-note">Быстрый запуск отопления без покупки собственной котельной.</p>''')

# These are the supplied budget inputs, not a verified equal-energy savings claim.
brand = str(doc.select_one('.comparison-brand'))
html('.econ .wrap', f'''<p class="eyebrow">Стоимость отопления</p>
<h2>Ориентиры бюджета на отопительный сезон</h2>
<p class="sub">Пример для объекта около 1 000 м² и котельной АРПЕЛ‑100К мощностью 100 кВт. Сезон — 7 месяцев, с октября по апрель.</p>
<div class="cols">
<article class="col win"><div class="name"><span>Аренда</span>{brand}</div>
<img class="thumb" src="assets/comparison-arpel.jpg" alt="Модульная котельная АРПЕЛ" decoding="async" loading="lazy"/>
<div class="comparison-copy"><h3>АРПЕЛ‑100К</h3><p class="price-month">От <strong>120 000 ₽</strong><span>в месяц вместе с топливом</span></p><p class="price-season">От <strong>840 000 ₽</strong> за сезон</p>
<p>Аренда котельной и расчётная стоимость пеллет.</p>
<details class="cost-details"><summary>Из чего складывается сумма</summary><dl><div><dt>Аренда в месяц</dt><dd>80 000 ₽</dd></div><div><dt>Пеллеты: 3 000 кг × 13 ₽</dt><dd>39 000 ₽</dd></div><div><dt>Расчётный итог в месяц</dt><dd>119 000 ₽</dd></div></dl><p>Для ориентира округлено до 120 000 ₽ в месяц и 840 000 ₽ за семь месяцев. Топливо учтено отдельно от арендного платежа.</p></details>
<a class="text-link" href="#raschet">Получить расчёт для объекта</a></div></article>
<article class="col"><div class="name">Собственный газгольдер</div><img class="thumb" src="assets/image-05.jpg" alt="Резервуар сжиженного газа на площадке" decoding="async" loading="lazy"/>
<div class="comparison-copy"><h3>Сжиженный газ</h3><p class="price-month">Около <strong>160 000 ₽</strong><span>в месяц</span></p><p class="price-season">Около <strong>1 120 000 ₽</strong> за сезон</p>
<ul><li>Осенью — ориентировочно 30–35 ₽ за литр</li><li>Зимой — ориентировочно 40–55 ₽ за литр</li><li>Повторная заправка обычно приходится на зиму, когда топливо дороже</li></ul><p class="card-note">Ориентир расходов на топливо при уже установленном газгольдере.</p></div></article>
<article class="col"><div class="name">Собственная электрокотельная</div><img class="thumb" src="assets/electric-boiler.png" alt="Иллюстрация электрокотельной" decoding="async" loading="lazy"/>
<div class="comparison-copy"><h3>Электричество</h3><p class="price-month">Около <strong>314 000 ₽</strong><span>в месяц</span></p><p class="price-season">Около <strong>2 200 000 ₽</strong> за сезон</p>
<ul><li>Тариф в расчёте — 10,22 ₽ за кВт·ч</li><li>Необходима достаточная выделенная электрическая мощность</li><li>Увеличение мощности может потребовать дополнительных затрат и согласований</li></ul><p class="card-note">Ориентир расходов на электроэнергию. Стоимость зависит от действующего тарифа.</p></div></article>
</div>
<p class="comparison-caveat">Это предварительные ориентиры бюджета, а не расчёт одинакового объёма тепла. Сопоставимые расходы для вашего объекта инженер определит по теплопотерям и режиму работы.</p>
<p class="section-note">Расчёт приведён для отопительного сезона продолжительностью 7 месяцев и объекта площадью около 1 000 м². Фактический расход зависит от теплопотерь здания, требуемой температуры, режима эксплуатации и погодных условий. Доставка, монтаж и подключение рассчитываются отдельно. Стоимость энергоносителей принята для расчёта и может изменяться.</p>''')

text('.power h2', 'Модульные котельные АРПЕЛ — от 50 до 150 кВт')
text('.power .sub', 'Инженер подберёт мощность по теплопотерям здания, высоте помещений, утеплению и режиму работы.')
cards = []
for kw in [50,75,100,125,150]:
    cards.append(f'<article class="p"><span class="model-kind">Модульная котельная</span><h3 class="mdl">АРПЕЛ‑{kw}К</h3><span class="kwline">{kw} кВт</span><a class="text-link" href="#raschet">Рассчитать аренду</a></article>')
html('.pgrid', ''.join(cards))
html('.incl', '''<div><h3 class="t">Условия аренды</h3><p>Готовая заводская комплектация и сезонное обслуживание. Аренду, топливо, доставку, установку и подключение указываем в расчёте отдельно.</p></div><div><h3 class="t">Нужно мощнее 150 кВт?</h3><p>Для крупных объектов — <a class="text-link" href="#raschet">индивидуальный расчёт</a> после инженерной оценки.</p></div>''')

faq = [
('Что входит в арендный платёж?', 'Аренда готовой модульной котельной и сезонное обслуживание. Для примера АРПЕЛ‑100К арендный платёж составляет 80 000 ₽ в месяц. Топливо, доставка, установка, подключение и дополнительные работы рассчитываются отдельно. Состав услуг фиксируем в договоре.'),
('Топливо включено в 120 000 ₽?', 'Да, в этом ориентире бюджета учтены аренда АРПЕЛ‑100К и расчётная стоимость пеллет: 3 тонны в месяц по 13 ₽ за килограмм. Это не означает, что топливо входит в арендный платёж 80 000 ₽. Порядок закупки и доставки топлива согласовываем отдельно.'),
('Что требуется от сотрудников на объекте?', 'Ответственный сотрудник загружает бункер, контролирует оборудование и соблюдает регламент эксплуатации. Инструктаж проводим при запуске. Автоматика не заменяет участие человека и техническое обслуживание.'),
('Нужны ли отдельное здание и согласования?', 'Строить отдельную капитальную котельную не требуется. Необходимость дополнительных документов и согласований определяется после инженерной оценки объекта.'),
('Сколько стоят доставка, монтаж и подключение?', 'Их рассчитываем отдельно от ежемесячной аренды — с учётом расстояния, подготовленности площадки, внешнего контура отопления и необходимых работ. Точную стоимость определяет инженер после оценки объекта.'),
('Что происходит после отопительного сезона?', 'Очищаем, консервируем и опечатываем котельную. При продлении договора она может остаться на объекте: следующей осенью подготовим и запустим её снова. Если договор не продлевается, демонтируем и вывозим.'),
('Можно подключиться к существующему отоплению?', 'Да, через выход к внешнему контуру отопления объекта. Инженер проверит возможность подключения. Если систему нужно спроектировать или модернизировать, эти работы рассчитаем отдельно.'),
('На какой срок можно арендовать котельную?', 'Основной сезон — с октября по апрель. Короткую аренду или несколько сезонов обсуждаем индивидуально. Заранее уточним сроки, ставку и условия продления договора.')
]
html('.faq .acc', ''.join(f'<details><summary>{q}</summary><p class="a">{a}</p></details>' for q,a in faq))

html('.quiz .wrap', '''<p class="eyebrow">Расчёт для вашего объекта</p><h2>Получить расчёт отопления для вашего объекта</h2>
<p class="sub">Инженер уточнит характеристики здания, рассчитает теплопотери, подберёт котельную АРПЕЛ и определит стоимость аренды, доставки и подключения.</p>
<div class="qbox"><div class="qprog" aria-hidden="true"><i class="on"></i><i></i><i></i><i></i></div>
<div class="qstep on" data-step="1"><p class="qcount">Шаг 1 из 4</p><h3 class="qq" tabindex="-1">Что нужно отапливать?</h3>
<div class="chips" data-field="object" role="group" aria-label="Тип объекта"><button class="chip" type="button" aria-pressed="true">Склад</button><button class="chip" type="button" aria-pressed="false">Производство</button><button class="chip" type="button" aria-pressed="false">Ангар</button><button class="chip" type="button" aria-pressed="false">Автосервис</button><button class="chip" type="button" aria-pressed="false">Другое</button></div>
<div class="qnav"><button class="btn" type="button" data-go="2">Далее</button></div></div>
<div class="qstep" data-step="2" hidden><p class="qcount">Шаг 2 из 4</p><h3 class="qq" tabindex="-1">Площадь и высота помещений</h3>
<div class="twocol"><div><label class="qlab" for="area">Общая отапливаемая площадь, м²</label><input id="area" type="number" inputmode="decimal" min="1" step="any" placeholder="Например, 1000" aria-describedby="area-help err2"/></div><div><label class="qlab" for="building-height">Высота помещений, м</label><input id="building-height" type="number" inputmode="decimal" min="1" step="any" placeholder="Например, 6" aria-describedby="err2"/></div></div>
<p class="qhelp" id="area-help">Укажите суммарную отапливаемую площадь всех этажей. Модель подбирает инженер по теплопотерям.</p>
<label class="qlab" for="building-notes">Стены, утепление, ворота — если известно</label><textarea id="building-notes" rows="3" maxlength="1500" placeholder="Например: сэндвич-панели, двое ворот, работа в две смены"></textarea>
<p class="qerr" id="err2" role="alert">Укажите площадь больше нуля и высоту от 1 метра.</p><div class="qnav"><button class="btn" type="button" data-go="3">Далее</button><button class="qback" type="button" data-go="1">Назад</button></div></div>
<div class="qstep" data-step="3" hidden><p class="qcount">Шаг 3 из 4</p><h3 class="qq" tabindex="-1">Где находится объект?</h3>
<div class="chips" data-field="region" role="group" aria-label="Регион объекта"><button class="chip" type="button" aria-pressed="true">Москва и область</button><button class="chip" type="button" aria-pressed="false">Ближайшие области ЦФО</button><button class="chip" type="button" aria-pressed="false">Другой регион</button></div>
<label class="qlab" for="location">Город или населённый пункт</label><input id="location" type="text" maxlength="200" autocomplete="address-level2" placeholder="Например, Подольск"/>
<p class="qhelp">Москва и область — основная зона. Доставка и обслуживание в других регионах — по согласованию.</p><div class="qnav"><button class="btn" type="button" data-go="4">Далее</button><button class="qback" type="button" data-go="2">Назад</button></div></div>
<div class="qstep" data-step="4" hidden><p class="qcount">Шаг 4 из 4</p><h3 class="qq" tabindex="-1">На какой срок нужна котельная?</h3>
<div class="chips" data-field="term" role="group" aria-label="Срок аренды"><button class="chip" type="button" aria-pressed="false">До 3 месяцев</button><button class="chip" type="button" aria-pressed="true">Один сезон, октябрь–апрель</button><button class="chip" type="button" aria-pressed="false">Несколько сезонов</button></div>
<div class="qnav"><button class="btn" type="button" data-go="5">Подготовить параметры</button><button class="qback" type="button" data-go="3">Назад</button></div></div>
<div class="qstep" data-step="5" hidden><p class="qcount">Параметры для инженера</p><h3 class="qq" tabindex="-1">Обсудим ваш объект</h3>
<p class="qhelp">Чтобы получить расчёт, позвоните инженеру. Параметры ниже помогут обсудить объект; их также можно скопировать для переписки.</p>
<label class="qlab" for="request-summary">Ваш объект</label><textarea id="request-summary" rows="8" readonly></textarea>
<p class="qhelp">Модель и стоимость определяются после инженерной оценки. Эти параметры ещё не отправлены.</p>
<div class="qnav"><a class="btn" href="tel:+79295768740">Позвонить инженеру</a><button class="btn ghost" id="copy-request" type="button">Скопировать параметры</button><button class="qback" type="button" data-go="4">Назад</button></div>
<p class="qhelp" id="copy-status" role="status" aria-live="polite"></p></div>
<p class="disclaimer">Доставка, установка, подключение и дополнительные работы рассчитываются отдельно.</p>
</div><noscript><p class="section-note">Для расчёта позвоните: <a href="tel:+79295768740">+7 929 576-87-40</a>.</p></noscript>''')

PAGE.write_text(str(doc), encoding='utf-8')
print('Updated approved text, five stages, models, budget cards, FAQ and enquiry flow.')
