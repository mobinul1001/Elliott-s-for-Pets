import os,re,json,shutil
src=open('build.py').read()
src=src.split("ld={")[0]                      # reuse parts, not the old page assembly
exec(src)
def sec(sid,label,opts,cls=''):               # option A only
    return f'<section id="{sid}" class="{cls}">{opts[0][1]}</section>'
exec(src[src.index("# header"):])
exec(open('extra.py').read()); exec(open('v2.py').read())
os.makedirs('site/assets',exist_ok=True)

PAGES=[('dogs-cats.html','Dogs & Cats'),('fish-aquariums.html','Fish'),('birds.html','Birds'),('reptiles.html','Reptiles'),('small-pets.html','Small Pets'),('live-feeders.html','Live Feeders'),('care-guides.html','Care Guides'),('about.html','About'),('visit.html','Visit'),('contact.html','Contact')]
def head_nav(cur):
    def cur_(f): return ' aria-current="page"' if f==cur else ''
    items=''.join(f'<li><a href="{f}"{cur_(f)}><span class="mi" style="--t:{t}">{art_}</span><span><b>{n}</b><small>{d}</small></span></a></li>' for f,n,d,t,art_ in SHOPMENU)
    rest=''.join(f'<a class="top-a" href="{f}"{cur_(f)}>{n}</a>' for f,n in PAGES[6:])
    on=' on' if any(f==cur for f,*_ in SHOPMENU) else ''
    return (f'{NAPBAR}<header class="hd2"><div class="hx"><a class="logo" href="index.html"><img class="logoimg" src="assets/logo-dark.png" alt="Elliott’s for Pets" width="808" height="287"></a>'
      f'<button class="menu" type="button" aria-expanded="false" aria-controls="nav"><i></i><span>Menu</span></button><nav id="nav" aria-label="Main">'
      f'<div class="drop{on}"><button type="button" class="drop-b" aria-expanded="false" aria-controls="shopmenu">Shop by pet</button><ul id="shopmenu">{items}</ul></div>{rest}</nav>'
      f'<a class="hcall" href="{TEL}">Call the shop</a></div></header>')
def fl(items): return ''.join(f'<li><a href="{h}">{t}</a></li>' for h,t in items)
foot=(f'<footer class="ft"><svg class="wave" viewBox="0 0 1440 90" preserveAspectRatio="none" aria-hidden="true"><path d="M0 50C240 100 480 0 720 35s480 65 720 5v50H0z"/></svg><div class="ft-body"><div class="wrap">'
 f'<div class="ft-cta"><div><h2>Come say hello to the animals</h2><p class="status"><i></i><span class="openline"></span></p></div><div class="btns"><a class="btn" href="{TEL}">Call (951) 222-2137</a><a class="btn ghost" href="{DIR}" target="_blank" rel="noopener">Get directions</a></div></div>'
 f'<div class="ft-cols"><div class="ft-brand"><a class="logo" href="index.html">{svg("fish","logofish")}<b>Elliott’s for Pets</b></a><p>An independent Riverside pet shop for fish, reptiles, small pets, dogs and cats.</p><a class="ft-ig" href="https://www.instagram.com/elliottsforpets/" target="_blank" rel="noopener">Follow us on Instagram</a></div>'
 '<nav aria-label="Shop"><h3>Shop</h3><ul>'+fl(PAGES[:5])+'</ul></nav>'
 '<nav aria-label="Learn"><h3>Learn</h3><ul>'+fl([(f'guide-{g[0]}.html',n) for g,n in zip(G,['First fish tank','Summer heat','Feeding insects','New puppy or kitten','Guinea pig care'])]+[('about.html','Our story')])+'</ul></nav>'
 '<div><h3>Visit</h3><address>6744 Brockton Ave<br>Brockton Arcade<br>Riverside, CA 92506</address><dl><div><dt>Mon to Fri</dt><dd>9 am to 9 pm</dd></div><div><dt>Saturday</dt><dd>9 am to 7 pm</dd></div><div><dt>Sunday</dt><dd>10 am to 7 pm</dd></div></dl><a class="ft-ig" href="visit.html">Map and holiday note</a></div></div>'
 '<div class="ft-end"><span>© 2026 Elliott’s for Pets</span><nav class="legal" aria-label="Legal"><a href="privacy-policy.html">Privacy Policy</a><a href="terms.html">Terms and Conditions</a><a href="disclaimer.html">Disclaimer</a><a href="accessibility.html">Accessibility</a></nav><a href="#top">Back to top</a></div></div></div></footer>')
mob=f'<div class="mobbar"><a href="{TEL}">Call</a><a href="{DIR}" target="_blank" rel="noopener">Directions</a><a href="visit.html">Hours</a></div>'
LD={"@context":"https://schema.org","@type":"PetStore","name":"Elliott’s for Pets","alternateName":"Elliotts For Pets","telephone":"+1-951-222-2137","faxNumber":"+1-951-222-2068","slogan":"Full Line Pet Supplies","areaServed":["Riverside, CA","Riverside County, CA","Inland Empire"],"address":{"@type":"PostalAddress","streetAddress":"6744 Brockton Ave","addressLocality":"Riverside","addressRegion":"CA","postalCode":"92506","addressCountry":"US"},"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"09:00","closes":"21:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"09:00","closes":"19:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Sunday","opens":"10:00","closes":"19:00"}]}
exec(open('brand.py').read()); exec(open('meta.py').read()); exec(open('nap.py').read()); exec(open('menu.py').read()); exec(open('copytext.py').read()); META.update(MT)
def page(f,title,desc,body):
    k=f[:-5]
    if k in EXTRA:
        m=body.find('<section class="pad alt"><div class="wrap narrow"><h2>Common questions')
        body=body[:m]+EXTRA[k]+body[m:] if m>=0 else body+EXTRA[k]
    body=re.sub(r'<div class="photo tall"><span>.*?</span></div>','<div class="frame tall">'+scene('shop','Illustration of the shop front')+'</div>',body)
    body=recopy(k,brandify(f,body))
    if B not in desc: desc=desc.rstrip('.')+f'. {B}, (951) 222-2137.'
    if B not in title: title+=f' | {B}'
    foot_html=brandify(f,foot) if False else foot.replace('<address>6744 Brockton Ave<br>Brockton Arcade<br>Riverside, CA 92506</address>',NAPV)
    title,desc=META[k]
    if DOMAIN: LD.update(logo=DOMAIN+'/assets/logo-dark.png'); LD.update(url=DOMAIN+'/',image=DOMAIN+'/assets/share.png')
    open('site/'+f,'w').write(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">{meta_head(k,title,desc)}
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css"><script type="application/ld+json">{json.dumps(LD)}</script></head>
<body id="top">{head_nav(f)}<main>{body}</main>{foot_html}{mob}<script src="assets/app.js"></script></body></html>''')

# ---- home
home=hero+depts+feed+story+revs+care+visit
for (i,t,d,c),f in zip(D,['dogs-cats.html','fish-aquariums.html','reptiles.html','small-pets.html']):
    home=home.replace(f'<h3>{t}</h3><p>{d}</p></article>',f'<h3><a class="cover" href="{f}">{t}</a></h3><p>{d}</p></article>')
for (t,_),a in zip(guides,['tank','summer','insects']):
    home=home.replace(f'<h3>{t}</h3><p>{dict(guides)[t]}</p><small>Guide coming soon</small>',f'<h3><a href="care-guides.html#{a}">{t}</a></h3><p>{dict(guides)[t]}</p>')
home=home.replace('<span>Photo</span>','<span>Photo from the shop</span>')
home=re.sub(r'<div class="photo tall"><span>.*?</span></div>','<div class="frame tall">'+scene('shop','Illustration of the shop front')+'</div>',home)
i=home.index('<div class="guides">'); j=home.index('<p class="brands">',i)
home=home[:i]+guide_cards(G[:3])+home[j:]
home=home.replace('<section id="feeders"',FINDER+'<section id="feeders"')
home=build_home(home)
page('index.html','Elliott’s for Pets | Pet Store in Riverside, CA','Independent Riverside pet store for fish, reptiles, small pets, live feeders and dog and cat food. Call (951) 222-2137.',home)

# ---- inner pages
def top(h1,lead,icon,color,dark=False):
    return f'<section class="top{" ink" if dark else ""}" style="--c:{color}"><div class="wrap"><div><h1>{h1}</h1><p class="lead">{lead}</p>{btns}{status}</div>{creature({'paw':'paw','fish':'fish','gecko':'gecko','mouse':'mouse','bird':'bird'}[icon]).replace('class="creature"','class="creature big-ico"')}</div></section>'
def cards(h2,items): return f'<section class="pad"><div class="wrap"><h2>{h2}</h2><div class="cards">'+''.join(f'<article><h3>{t}</h3><p>{d}</p></article>' for t,d in items)+'</div></div></section>'
def faqs(items): return '<section class="pad alt"><div class="wrap narrow"><h2>Common questions</h2>'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in items)+'</div></section>'
STOCK=('Is it in stock today?','Stock changes often. Call (951) 222-2137 and we will check for you.')

page('dogs-cats.html','Dog and Cat Food in Riverside, CA | Elliott’s for Pets','Dog and cat food, treats and supplies at an independent Riverside pet store, including Fromm and NutriSource.',
 top('Dog and cat food and supplies in Riverside','Food, treats and everyday supplies, with advice from people who will take the time to talk it through.','paw','#f2a93b',True)+
 cards('What to shop for',[('Food','Dry and wet recipes, including Fromm and NutriSource.'),('Treats','For training, rewards and everyday snacking.'),('Supplies','Bowls, leashes, beds, litter, toys and care items.')])+
 faqs([STOCK,('Can you help me choose a food?','Yes. Bring your pet’s age, weight and current food. For health problems, ask your veterinarian first.'),('How do I switch foods?','Mix a little of the new food into the old and increase it over about a week.')]))

page('fish-aquariums.html','Fish Store in Riverside, CA | Freshwater and Saltwater Fish','Freshwater and saltwater fish, cichlids, tanks and aquarium supplies at Elliott’s for Pets in Riverside.',
 top('Fish and aquarium store in Riverside','Freshwater and saltwater fish, plus the tanks and supplies that keep them healthy.','fish','#14767b')+
 cards('In the fish room',[('Freshwater','Community fish, bettas and South American and African cichlids.'),('Saltwater','Marine fish and invertebrates for salt tanks.'),('Tanks and care','Filters, heaters, lights, water treatment and food.')])+
 faqs([STOCK,('Can I set up a tank and add fish the same day?','It is better to wait. A new tank needs time to grow the bacteria that clean the water. See our first tank guide on the Care Guides page.'),('Which fish can live together?','It depends on size, temperament and water needs. Tell us your tank size and what already lives in it.')]))

page('birds.html','Birds','Pet birds and bird supplies.',
 top('Pet birds and bird supplies in Riverside','Birds, cages, food, perches and toys, with people who will help you set up a good home.','bird','#155a86')+
 cards('Bird supplies to shop for',[('Cages and stands','Room to stretch both wings and climb, with bars spaced to suit the size of the bird.'),('Food and treats','Pellets and seed made for the species, plus cuttlebone and treats.'),('Perches and toys','Perches of different widths and toys to chew, so feet and minds stay busy.')])+
 cards('Before you bring a bird home',[('Time and company','Most pet birds are social and need daily attention.'),('Safe air','Keep birds away from smoke, aerosol sprays and fumes from overheated non-stick pans.'),('Foods to avoid','Never offer chocolate, avocado, caffeine or alcohol.')])+
 faqs([('Which birds do you have today?','Birds change often. Call (951) 222-2137 before you visit and we will tell you who is in.'),('What size cage do I need?','It depends on the bird. Get the largest that fits your space and ask us about bar spacing.'),('Do you sell bird food and toys?','Yes, along with cages, perches and treats.')]))

page('reptiles.html','Reptile Store in Riverside, CA | Elliott’s for Pets','Reptiles, amphibians, invertebrates, habitats, heating, lighting and live feeders in Riverside, CA.',
 top('Reptile and amphibian store in Riverside','Reptiles, amphibians and invertebrates, including species you may not see in chain stores.','gecko','#4f7a3a')+
 cards('What we help with',[('Animals','Reptiles, amphibians and invertebrates such as jumping spiders.'),('Habitats','Enclosures, hides, substrate and décor.'),('Heat and light','Lamps, heaters and thermometers matched to the species.')])+
 faqs([STOCK,('What should I set up before bringing a reptile home?','The full enclosure, with heat and light checked by a thermometer for a few days.'),('Do you have live food?','Yes. See the Live Feeders page.')]))

page('small-pets.html','Small Pets in Riverside, CA | Guinea Pigs, Hamsters, Rats','Guinea pigs, hamsters, rats and mice with food, bedding and housing at Elliott’s for Pets, Riverside.',
 top('Small pets and supplies in Riverside','Guinea pigs, hamsters, rats and mice, with what they need to settle in.','mouse','#a8583b')+
 cards('Meet the small pets',[('Guinea pigs','Social animals that need hay every day and a source of vitamin C.'),('Hamsters','Active at night. They like deep bedding and a solid wheel.'),('Rats and mice','Curious climbers. Rats do best with a companion.')])+
 faqs([STOCK,('Which small pet suits a child?','It depends on the child and the adult helping. Come in and talk it over before choosing.'),('What do I need on day one?','A secure home, bedding, food, water, a hiding place and something to chew.')]))

page('live-feeders.html','Live Feeder Insects and Rodents in Riverside, CA','Crickets, dubia roaches, mealworms, hornworms, worms and feeder rodents in Riverside. Call to check stock.',
 feed.replace('<h2>Live feeders</h2>','<h1>Live feeder insects and rodents</h1>')+
 faqs([STOCK,('What size insect should I buy?','A common rule is no longer than the space between your reptile’s eyes.'),('How do I keep crickets until feeding?','In a ventilated container with egg carton to hide in, a little food and a water source they cannot drown in.')]))

page('care-guides.html','Pet Care Guides | Elliott’s for Pets, Riverside','Care guides for fish tanks, reptiles, puppies, kittens, guinea pigs and Riverside summers.',
 '<section class="pad"><div class="wrap"><h1>Care guides</h1><p class="lead">Plain advice for new and experienced keepers.</p>'+guide_cards(G)+'</div></section>')
for g in G: page(f'guide-{g[0]}.html',f'{g[1]} | Elliott’s for Pets',g[2],guide_body(*g))
exec(open('legal.py').read())
page('about.html','About Elliott’s for Pets | Riverside’s Independent Pet Store','The story of Elliott’s for Pets, an independent Riverside pet store open for more than 40 years.',
 top('A Riverside pet shop for more than 40 years','Independent, local and run by people who like talking about animals.','paw','#1f4d3a')+story+
 cards('What you can expect',[('Time for your questions','New keepers and old hands are both welcome.'),('A wide range','From dog food to jumping spiders under one roof.'),('School tours','Local classes can visit. Call to arrange a date.')])+'<section class="pad"><div class="wrap narrow"><h2>How we help you choose</h2><p class="lead">Before an animal goes home, it helps to talk through the space you have, the time you can give and what the animal will cost to keep. Bring your tank size or a photo of your setup and ask us.</p><h2 class="h-sm">Who we serve</h2><p>Families getting a first fish, keepers who have had reptiles for years, teachers planning a visit and neighbors picking up dog food on the way home.</p><p class="ask"><a href="contact.html">Contact Elliott’s for Pets</a></p></div></section>')

page('visit.html','Visit Elliott’s for Pets | Hours and Directions, Riverside','Hours, address, phone and map for Elliott’s for Pets, 6744 Brockton Ave, Riverside, CA 92506.',
 visit.replace('<h2>Visit the shop</h2>','<h1>Visit the shop</h1>'))

css=open('style.css').read()
css+='''
.menu{display:none}.hd.dark .wrap{gap:18px;flex-wrap:nowrap}.hd nav{gap:16px;font-size:15px}.logo{white-space:nowrap}.hd .btn{white-space:nowrap;padding:9px 14px}.hd nav a[aria-current]{color:var(--gold)}
.grid4 article{position:relative}.grid4 h3 a{text-decoration:none}.cover::after{content:"";position:absolute;inset:0}.grid4 article:hover{filter:brightness(1.08)}
.photo{background:linear-gradient(160deg,#2a6450,#14767b);color:#fff}
.top{background:var(--c);color:#fff;padding-block:64px}.top.ink{color:var(--ink)}.top .wrap{display:grid;grid-template-columns:1.5fr 1fr;gap:40px;align-items:center}.big-ico{width:min(260px,100%);justify-self:center;fill:currentColor;opacity:.9}.big-ico .eye{fill:var(--c)}.top .btn:not(.ghost){background:var(--cream);border-color:var(--cream);color:var(--ink)}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.cards article{background:#fff;border-top:6px solid var(--g);border-radius:6px 6px 18px 18px;padding:26px}
.alt{background:#efe9da}.narrow{max-width:780px}.guide{margin-top:44px;scroll-margin-top:20px}.guide ul{padding-left:22px}.guide li{margin-bottom:8px}footer a{text-decoration:none}
h1+.two,h1+.status{margin-top:20px}#visit h1{margin-bottom:20px}.board h1{font-size:clamp(2rem,3.6vw,3rem)}
@media(max-width:1060px){.hd.dark .wrap{flex-wrap:wrap}.menu{display:block;margin-left:auto;background:none;color:var(--cream);border:2px solid var(--cream);border-radius:8px;padding:7px 14px;font:600 15px Inter,sans-serif;cursor:pointer}.hd .btn.call{display:none}.hd.dark nav{display:none;width:100%;flex-direction:column;margin:0}.hd.dark nav.open{display:flex}.hd nav a{padding:6px 0}}
@media(max-width:860px){.cards,.top .wrap{grid-template-columns:1fr}.big-ico{display:none}}
'''
css+='''
.scene{display:block;width:100%;height:100%}.frame{border-radius:18px;overflow:hidden;aspect-ratio:15/11}.frame.tall{border-radius:220px 220px 18px 18px;aspect-ratio:4/5}.frame.wide{aspect-ratio:16/8;margin:28px 0}
.split2{display:grid;grid-template-columns:1.1fr 1fr;gap:44px;align-items:center}.scroll{overflow-x:auto;margin-top:24px}
.care{width:100%;border-collapse:collapse;background:#fff;border-radius:14px;overflow:hidden}.care th,.care td{text-align:left;padding:14px 16px;border-bottom:1px solid #e3dccb;vertical-align:top}.care thead th{background:var(--g);color:#fff}
.check{list-style:none;columns:2;column-gap:28px}.check li{break-inside:avoid;margin-bottom:12px}.check input{width:18px;height:18px;accent-color:var(--g);margin-right:8px;vertical-align:-3px}
.calc,.finder{display:flex;flex-wrap:wrap;gap:14px;margin-top:22px;justify-content:center}.calc{justify-content:flex-start}label{font-weight:600}.calc input,.finder select{display:block;font:16px Inter,sans-serif;padding:11px;border:2px solid var(--g);border-radius:10px;margin-top:6px;background:#fff}.calc input{width:110px}
.result{margin-top:22px;font:700 1.35rem Fraunces,serif;color:var(--g);text-wrap:balance}
.gallery{display:grid;grid-template-columns:1fr 1fr;gap:20px}figcaption{margin-top:8px;font-weight:600}.h-sm{font-size:1.5rem;margin:30px 0 8px}.ask{margin:36px 0 10px;font-weight:600}
@media(max-width:860px){.split2,.gallery{grid-template-columns:1fr}.check{columns:1}}
@media(max-width:640px){.care thead{display:none}.care tr{display:block;border-bottom:8px solid var(--cream)}.care th,.care td{display:block}.care td:before{content:attr(data-l)": ";font-weight:600}}
'''
_late='.sea .hero-copy{margin-block:auto}:root{color-scheme:light}.finder select,.calc input{color:#10211f;background-color:#fff;line-height:1.4;min-height:52px}.finder label{text-align:left;flex:1 1 230px;max-width:280px}.finder select{-webkit-appearance:none;appearance:none;width:100%;padding:12px 42px 12px 14px;cursor:pointer;background-image:url("data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 width=%2714%27 height=%279%27%3E%3Cpath d=%27M1 1l6 6 6-6%27 fill=%27none%27 stroke=%27%2310211f%27 stroke-width=%272%27/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:right 15px center}.finder option{color:#10211f;background:#fff}'+'.lp{margin:10px 0}.lu{padding-left:22px}.lu li{margin-bottom:6px}.ct{margin-top:30px}.legal{display:flex;gap:18px;flex-wrap:wrap}@media(max-width:1200px){.hd.dark .wrap{flex-wrap:wrap}.menu{display:block;margin-left:auto;background:none;color:var(--cream);border:2px solid var(--cream);border-radius:8px;padding:7px 14px;font:600 15px Inter,sans-serif;cursor:pointer}.hd .btn.call{display:none}.hd.dark nav{display:none;width:100%;flex-direction:column;margin:0}.hd.dark nav.open{display:flex}}.nap{font-style:normal;margin:18px 0 0;line-height:1.7}.ft .nap{margin:0 0 16px}.sea h1,.hero-copy h1{max-width:15ch;font-size:clamp(2.5rem,min(5.4vw,10vh),4.8rem)}'
css+=CSS2+"""
footer.ft{background:none;padding:0;border-radius:0;color:#e9f3ee;display:block}.ft .wave{display:block;width:100%;height:clamp(40px,6vw,90px);fill:#04242b;margin-bottom:-1px}.ft-body{background:#04242b;padding:36px 0 28px}
.ft .wrap{display:block}.ft-cta{display:flex;justify-content:space-between;align-items:center;gap:28px;flex-wrap:wrap;padding:clamp(28px,4vw,52px);border-radius:32px;background:radial-gradient(circle at 85% 20%,#1fa39a,transparent 60%),#0b4f56}.ft-cta h2{font-size:clamp(1.8rem,3.4vw,2.8rem);margin:0;max-width:16ch}.ft-cta .btns{margin:0}
.ft-cols{display:grid;grid-template-columns:1.5fr 1fr 1fr 1.3fr;gap:40px;padding-block:56px 44px}.ft h3{font-size:1.15rem;color:#ffc247;margin-bottom:16px}.ft ul{list-style:none}.ft li{margin-bottom:9px}.ft a{text-decoration:none}.ft li a:hover,.ft-end a:hover{text-decoration:underline;color:#ffc247}
.ft-brand p{margin:14px 0 18px;max-width:30ch;opacity:.82}.ft-ig{display:inline-block;border:1px solid #ffffff55;border-radius:99px;padding:8px 18px;font-size:14px}.ft-ig:hover{background:#ffffff14}
.ft address{font-style:normal;margin-bottom:16px}.ft dl{margin-bottom:18px;font-size:15px}.ft dl div{display:flex;justify-content:space-between;gap:12px;padding:6px 0;border-bottom:1px solid #ffffff1f}
.ft-end{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;border-top:1px solid #ffffff26;padding-top:22px;font-size:14px;opacity:.8}
@media(max-width:860px){.ft-cols{grid-template-columns:1fr 1fr;gap:32px 22px}.ft-brand,.ft-cols>div:last-child{grid-column:1/-1}}
"""
open('site/assets/style.css','w').write(css+_late)
js=open('app.js').read()
a,b=js.index('const chosen='),js.index('// open/closed')
js=js[:a].split('const store=')[0]+js[b:]
js=js.replace("size();if(!still)","size();if(!still)") 
i=js.index('// aquarium'); 
js=js[:i]+"const mb=document.querySelector('.menu');mb.onclick=()=>mb.setAttribute('aria-expanded',document.getElementById('nav').classList.toggle('open'));\nif(document.querySelector('.tank')){\n"+js[i:]+"}\n"
js+='''
const calc=document.querySelector('.calc');if(calc){const run=()=>{const v=n=>+calc.elements[n].value||0,g=v('l')*v('w')*v('h')/231;calc.parentNode.querySelector('.result').textContent='About '+g.toFixed(1)+' gallons. The water alone weighs about '+Math.round(g*8.34)+' pounds.'};calc.oninput=run;calc.onsubmit=e=>e.preventDefault();run()}
const fd=document.querySelector('.finder');if(fd){const run=()=>{const {s,t,h}=fd.elements;let r;if(h.value==='no')r=s.value==='s'?'Look at a betta in a heated 5 gallon tank.':'Look at a community fish tank.';else if(t.value==='low')r=s.value==='s'?'A crested gecko needs a tall home but little daily time. Handle it gently and briefly.':'Look at a leopard gecko or corn snake.';else r=s.value==='l'?'A dog, a cat or a pair of guinea pigs could suit you.':s.value==='m'?'Look at a pair of rats or guinea pigs.':'Look at a Syrian hamster, with room for a large cage.';fd.parentNode.querySelector('.result').textContent=r};fd.onchange=run;run()}
'''
js=js[:js.index("if(document.querySelector('.tank')){")]+AQUA+js[js.index("const calc="):]
open('site/assets/app.js','w').write(js)
open('site/assets/style.css','a').write(FCSS+NCSS)
exec(open('mobile.py').read()); open('site/assets/style.css','a').write(HCSS+MCSS)
import glob; phone_map(); open('site/assets/app.js','a').write(HJS)
finish_launch(list(META))
shutil.make_archive('elliotts-for-pets-website','zip','site')
