from playwright.sync_api import sync_playwright
from pathlib import Path
import mimetypes,json,re,base64
root=Path(__file__).resolve().parents[1]/'dist'
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 def page_for(w,h):
  context=browser.new_context(viewport={'width':w,'height':h},reduced_motion='reduce')
  page=context.new_page(); errors=[]; missing=[];page.on('pageerror',lambda err:errors.append(str(err)))
  def uri(name): return 'data:image/webp;base64,'+base64.b64encode((root/'public/images'/name).read_bytes()).decode()
  html=(root/'index.html').read_text();css=(root/'src/styles.css').read_text();data=(root/'src/data.js').read_text().replace('export ','');js=(root/'src/main.js').read_text();js=re.sub(r'^import .*?;\n','',js,count=1)
  assets={f.name:uri(f.name) for f in (root/'public/images').glob('*.webp')}
  for name,url in assets.items():
   css=css.replace('../public/images/'+name,url);html=html.replace('./public/images/'+name,url);js=js.replace('./public/images/'+name,url)
  data+='\nconst embeddedAssets='+json.dumps(assets)+';photos.forEach(p=>p.src=embeddedAssets[p.id+".webp"]);\n'
  js=js.replace("`url('./public/images/${s.ambient}-ambient.webp')`","`url('${embeddedAssets[s.ambient+'-ambient.webp']}')`")
  mock="const qaStorage={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>qaStorage[k]??null,setItem:(k,v)=>qaStorage[k]=String(v),removeItem:k=>delete qaStorage[k]}});"
  html=html.replace('<link rel="stylesheet" href="./src/styles.css">','<style>'+css+'</style>').replace('<script type="module" src="./src/main.js"></script>','').replace('</body>','<script>'+mock+data+js+'</script></body>')
  page.set_content(html,wait_until='load');page.locator('.session-card').first.wait_for();return page,context,errors,missing
 page,ctx,errors,missing=page_for(1440,900)
 page.screenshot(path=str(root.parent/'docs/desktop.png'),full_page=True,animations='disabled')
 page.screenshot(path=str(root.parent/'docs/portada.png'),animations='disabled')
 page.locator('#next-slide').click();assert page.locator('#current-slide').inner_text()=='02';page.locator('#prev-slide').click();assert page.locator('#current-slide').inner_text()=='01'
 page.locator('[data-session="Noche"]').click();assert page.locator('.gallery-item').count()==2
 page.locator('[data-filter="Exterior"]').click();assert page.locator('.gallery-item').count()==3
 page.locator('[data-filter="Todas"]').click();assert page.locator('.gallery-item').count()==6
 page.locator('[data-photo="rouge"]').click();assert page.locator('#viewer').evaluate('(el)=>el.open');assert page.locator('#viewer-counter').inner_text()=='1 / 6'
 page.keyboard.press('ArrowRight');assert page.locator('#viewer-title').inner_text()=='Silencio';page.locator('#zoom').click();assert page.locator('#viewer-frame').evaluate('(el)=>el.classList.contains("zoomed")');page.locator('#viewer-fav').click();page.keyboard.press('Escape');assert page.locator('#fav-count').inner_text()=='1'
 assert page.evaluate('JSON.parse(localStorage.getItem("noir-v2-favs"))').count('studio')==1;page.locator('[data-filter="Favoritas"]').click();assert page.locator('.gallery-item').count()==1
 page.locator('#open-favs').click();assert page.locator('[data-open-fav="studio"]').count()==1;page.locator('[data-remove-fav="studio"]').click();assert page.locator('#fav-count').inner_text()=='0';page.keyboard.press('Escape');page.locator('#read-issue').click();assert 'El arte de estar presente' in page.locator('#panel-body').inner_text();page.keyboard.press('Escape');page.locator('#join').click();page.locator('[data-plan="Society"]').click();assert page.evaluate('localStorage.getItem("noir-v2-membership")')=='Society'
 assert not errors,errors;assert not missing,missing;print('Desktop: carousel, session navigation, filters, viewer, keyboard, zoom, storage writes (mock), favorites modal, article, membership OK')
 ctx.close()
 for w,h in [(360,800),(390,844),(768,1024),(1024,768),(1920,1080)]:
  page,ctx,errors,missing=page_for(w,h);assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),f'overflow {w}';assert not errors,errors;assert not missing,missing
  if w==390:
   page.screenshot(path=str(root.parent/'docs/mobile.png'),full_page=True,animations='disabled');page.screenshot(path=str(root.parent/'docs/portada-movil.png'),animations='disabled');page.locator('#menu').click();assert page.locator('#nav').is_visible();page.locator('#nav a[href="#galeria"]').click();assert page.locator('#menu').get_attribute('aria-expanded')=='false'
  print(f'{w}x{h}: no overflow, no missing resources, no JS errors');ctx.close()
 browser.close()
