import re
css=open('site/assets/style.css').read(); js=open('site/assets/app.js').read()
def read(f): return open('site/'+f).read()
idx=read('index.html')
head=idx[idx.index('<div class="napbar">'):idx.index('<main>')]
tail=idx[idx.index('</main>')+7:idx.index('<script src=')]
files=['index','dogs-cats','fish-aquariums','birds','reptiles','small-pets','live-feeders','care-guides','about','visit','contact','privacy-policy','terms','disclaimer','accessibility']+['guide-'+g for g in ['first-tank','summer-heat','feeding-insects','new-puppy','guinea-pig-care']]
views=''; titles={}
MAPBOX='<a class="mapbox" href="https://www.google.com/maps/search/?api=1&query=Elliotts+For+Pets+6744+Brockton+Ave+Riverside+CA+92506" target="_blank" rel="noopener"><b>6744 Brockton Ave</b><span>Open the map in Google Maps</span></a>'
for f in files:
    s=read(f+'.html'); name='home' if f=='index' else f
    titles[name]=re.search('<title>(.*?)</title>',s)[1]
    b=s[s.index('<main>')+6:s.index('</main>')]
    b=re.sub(r'<section id="[a-z]+"','<section',b)
    b=re.sub(r'<iframe.*?</iframe>',MAPBOX,b)
    if name!='home': b=re.sub(r'id="g(\w+)"',lambda m:f'id="g{m[1]}-{name}"',b); b=re.sub(r'url\(#g(\w+)\)',lambda m:f'url(#g{m[1]}-{name})',b)
    views+=f'<div class="view" data-view="{name}"{"" if name=="home" else " hidden"}>{b}</div>'
def links(h):
    h=re.sub(r'href="care-guides\.html#(\w+)"',r'href="#\1"',h)
    h=h.replace('href="index.html"','href="#home"')
    return re.sub(r'href="([a-z-]+)\.html"',r'href="#\1"',h)
head,views,tail=map(links,(head,views,tail))
head=head.replace(' aria-current=page','').replace(' aria-current="page"','').replace('class="drop on"','class="drop"')
tail=tail.replace('<span>© 2026 Elliott’s for Pets</span>','<span>© 2026 Elliott’s for Pets. Design preview, not yet the official website.</span>').replace('href="#top"','href="#top" onclick="scrollTo(0,0);return false"')
router='''
const T=%s;
function route(){let h=location.hash.slice(1)||'home',anchor=null;if(!T[h])h='home';
 document.querySelectorAll('.view').forEach(v=>v.hidden=v.dataset.view!==h);
 const dr=document.querySelector('.drop');dr.classList.toggle('on',['dogs-cats','fish-aquariums','birds','reptiles','small-pets','live-feeders'].includes(h));
 document.querySelectorAll('#nav a').forEach(a=>a.getAttribute('href')==='#'+h?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));
 document.title=T[h];document.getElementById('nav').classList.remove('open');document.querySelector('.menu').setAttribute('aria-expanded','false');
 anchor?document.getElementById(anchor).scrollIntoView():scrollTo({top:0,behavior:'instant'});dispatchEvent(new Event('resize'))}
addEventListener('hashchange',route);route();
''' % __import__('json').dumps(titles)
css+='.mapbox{display:flex;flex-direction:column;justify-content:center;align-items:center;gap:6px;min-height:340px;border-radius:18px;background:linear-gradient(160deg,#2a6450,#14767b);color:#fff;text-decoration:none}.mapbox b{font:700 1.8rem Fraunces,serif}.mapbox span{text-decoration:underline}.note{width:100%;font-size:13px;opacity:.75}'
import base64
_uri='data:image/png;base64,'+base64.b64encode(open('brand/logo-light.png','rb').read()).decode()
_dk='data:image/png;base64,'+base64.b64encode(open('brand/logo-dark.png','rb').read()).decode()
head,views,tail=[x.replace('src="assets/logo-light.png"','src="'+_uri+'"').replace('src="assets/logo-dark.png"','src="'+_dk+'"') for x in (head,views,tail)]
open('preview.html','w').write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Elliott’s for Pets website preview</title>
<meta name="claude:search" content="A website design preview for Elliott’s for Pets, a pet store in Riverside, California. Visitors browse departments, live feeders, care guides, opening hours and directions, with an animated aquarium at the top of the home page.">
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>{css}</style></head><body>{head}<main>{views}</main>{tail}<script>{js}{router}</script></body></html>''')
