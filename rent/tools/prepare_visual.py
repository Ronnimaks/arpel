"""One-time migration of the backed-up Claude artifact into maintainable assets."""
from pathlib import Path
import base64, re, shutil
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'
ASSETS = SITE / 'assets'
ASSETS.mkdir(exist_ok=True)
source = ROOT / 'BACKUPS/2026-09-13-before-visual/arpel-viktor.html'
soup = BeautifulSoup(source.read_text(encoding='utf-8'), 'html.parser')
soup.html['lang'] = 'ru'
styles = '\n'.join(t.get_text() for t in soup.find_all('style'))
(ASSETS / 'base.css').write_text(styles, encoding='utf-8')
for t in soup.find_all('style'): t.decompose()
for name in ['base.css', 'visual.css']:
    soup.head.append(soup.new_tag('link', rel='stylesheet', href='assets/' + name))
for t in list(soup.body.find_all(['title','link'], recursive=False)):
    soup.head.append(t.extract())
scripts = '\n'.join(t.get_text() for t in soup.find_all('script'))
quiz = scripts[scripts.index('/* ---------- пошаговый подбор'):]
(ASSETS / 'quiz.js').write_text(quiz, encoding='utf-8')
for t in soup.find_all('script'): t.decompose()
for name in ['quiz.js', 'media-manifest.js', 'visual.js']:
    soup.body.append(soup.new_tag('script', src='assets/' + name, defer=True))
seen = {}
for img in soup.find_all('img'):
    src = img.get('src','')
    if src.startswith('data:image/'):
        if src not in seen:
            name = f'image-{len(seen)+1:02d}.jpg'
            (ASSETS / name).write_bytes(base64.b64decode(src.split(',',1)[1]))
            seen[src] = 'assets/' + name
        img['src'] = seen[src]
    img['decoding'] = 'async'
    if not img.find_parent(class_='hero'): img['loading'] = 'lazy'
if soup.select_one('#sparks'): soup.select_one('#sparks').decompose()

# Keep every commercial sentence. Only replace the misleading interaction instruction.
scan = soup.select_one('#stage')
scan['class'] = ['stage', 'inspection']
scan['role'] = 'region'
scan['aria-label'] = 'Внешний вид и оборудование котельной'
for selector in ['.ring', '.hint']:
    scan.select_one(selector).decompose()
scan.select_one('.k2')['hidden'] = True
scan.select_one('.k1')['id'] = 'outside-view'
scan.select_one('.k2')['id'] = 'inside-view'
toolbar = soup.new_tag('div', attrs={'class':'inspection-controls','role':'group','aria-label':'Вид котельной'})
for key, label in [('outside','Снаружи'), ('inside','Внутри')]:
    button = soup.new_tag('button', type='button', attrs={'data-view':key,'aria-pressed':str(key=='outside').lower(),'aria-controls':key+'-view'})
    button.string = label
    toolbar.append(button)
scan.insert_after(toolbar)
sub = soup.select_one('.scan-head .sub')
sub.string = sub.get_text().replace('Проведите пальцем по корпусу — он станет прозрачным.', 'Переключите вид, чтобы рассмотреть оборудование внутри.')

for scene, key in zip(soup.select('.photoband'), ['installation','warehouse','automation']):
    scene['class'] = ['photoband','story-scene']
    scene['data-scene'] = key
    scene['id'] = key
    frame = soup.new_tag('div', attrs={'class':'scene-frame'})
    for child in list(scene.contents): frame.append(child.extract())
    scene.append(frame)
    scene.select_one('img')['class'] = ['scene-image']
    pause = soup.new_tag('button', type='button', attrs={'class':'motion-toggle','aria-pressed':'false','aria-label':'Приостановить анимацию'})
    pause.string = 'Пауза'
    frame.append(pause)
    line = soup.new_tag('span', attrs={'class':'scene-progress','aria-hidden':'true'})
    frame.append(line)
hero = soup.select_one('.hero')
hero['data-scene'] = 'hero'
hero.select_one('img')['fetchpriority'] = 'high'
hero_btn = soup.new_tag('button', type='button', attrs={'class':'motion-toggle','aria-pressed':'false','aria-label':'Приостановить анимацию'})
hero_btn.string = 'Пауза'
hero.select_one('.hero-bg').append(hero_btn)
season = soup.select('.fig .num')[-1]
if 'Окт' in season.get_text():
    season.clear()
    for label in ['Окт','Апр']:
        span=soup.new_tag('span'); span.string=label; season.append(span)
    season['class']=['num','season-range']
win = soup.select_one('.col.win .name')
win.clear()
label = soup.new_tag('span'); label.string='Аренда'; win.append(label)
mark = soup.select_one('.logo .mark')
brand = BeautifulSoup(str(mark),'html.parser').span
brand['class']=['comparison-brand','mark']; brand['role']='img'; brand['aria-label']='АРПЕЛ'
brand.attrs.pop('aria-hidden',None)
win.append(brand)
electric = soup.select('.econ .col')[1]
electric.insert(0,soup.new_tag('img',src='assets/electric-boiler.png',alt='Иллюстрация электрокотельной',attrs={'class':'thumb','loading':'lazy','decoding':'async'}))
for col in soup.select('.econ .col'):
    body=soup.new_tag('div',attrs={'class':'comparison-copy'})
    for child in list(col.contents):
        if getattr(child,'name',None) != 'img': body.append(child.extract())
    col.append(body)
(SITE / 'index.html').write_text(str(soup),encoding='utf-8')
print('Recovered assets:',len(seen),'| Preserved quiz | 3 story scenes + hero')
