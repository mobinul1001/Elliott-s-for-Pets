import json
ICON={
'paw':'<circle cx="14" cy="22" r="6"/><circle cx="26" cy="13" r="6"/><circle cx="40" cy="13" r="6"/><circle cx="50" cy="23" r="6"/><path d="M32 27c-9 0-17 12-15 19 2 8 10 4 15 4s13 4 15-4c2-7-6-19-15-19z"/>',
'fish':'<path d="M6 32c9-17 30-20 42-4l12-11v30L48 36C36 52 15 49 6 32z"/><circle cx="19" cy="28" r="3.5" class="eye"/>',
'gecko':'<path d="M32 4c6 0 9 5 8 10l-2 5 9-4 6-6 3 3-6 8-12 6v9l10 4 5 9-4 2-5-7-8-3c0 8-3 15-10 17-7 3-14 0-14-6 0-5 7-7 9-3l-4 1c0 4 5 4 8 2 3-3 2-8 1-11l-8 3-5 7-4-2 5-9 10-4v-9l-12-6-6-8 3-3 6 6 9 4-2-5c-1-5 2-10 8-10z"/>',
'mouse':'<path d="M10 44c0-14 12-23 26-20 3-8 14-8 14 2 6 4 10 10 10 14 0 4-8 8-14 8H20c-8 0-8 10 4 10h14v3H23C9 61 8 50 16 48c-4 0-6-1-6-4z"/><circle cx="49" cy="35" r="2.5" class="eye"/>',
}
def svg(n,c='ico'): return f'<svg class="{c}" viewBox="0 0 64 64" aria-hidden="true">{ICON[n]}</svg>'
TEL='tel:+19512222137'
MAP='https://www.google.com/maps/search/?api=1&query=Elliotts+For+Pets+6744+Brockton+Ave+Riverside+CA+92506'
DIR='https://www.google.com/maps/dir/?api=1&destination=6744+Brockton+Ave,+Riverside,+CA+92506'
btns=f'<div class="btns"><a class="btn" href="{TEL}">Call (951) 222-2137</a><a class="btn ghost" href="{DIR}" target="_blank" rel="noopener">Get directions</a></div>'

def sec(sid,label,opts,cls=''):
    tabs=''.join(f'<button type="button" data-o="{i}" aria-pressed="{str(i==0).lower()}">{chr(65+i)}. {n}</button>' for i,(n,_) in enumerate(opts))
    body=''.join(f'<div class="opt" data-o="{i}"{"" if i==0 else " hidden"}>{h}</div>' for i,(_,h) in enumerate(opts))
    return f'<section id="{sid}" data-label="{label}" class="{cls}"><div class="picker" role="group" aria-label="{label} design options"><span>{label} design</span>{tabs}</div>{body}</section>'

# header
nav='<nav><a href="#departments">Departments</a><a href="#feeders">Live feeders</a><a href="#story">Our story</a><a href="#visit">Visit us</a></nav>'
logo='<a class="logo" href="#top">'+svg('fish','logofish')+'<b>Elliott’s for Pets</b></a>'
header=sec('header','Header',[
 ('Green bar',f'<div class="hd dark"><div class="wrap">{logo}{nav}<a class="btn" href="{TEL}">Call the shop</a></div></div>'),
 ('Light, centred',f'<div class="hd light"><div class="info"><span class="openline"></span><a href="{TEL}">(951) 222-2137</a></div><div class="wrap col">{logo}{nav}</div></div>')])

# hero
status='<p class="status"><i></i><span class="openline"></span></p>'
copy=f'<h1>Riverside’s neighborhood pet shop for more than 40 years</h1><p class="lead">Fish, reptiles, small pets, live feeders and quality dog and cat food, with people who know how to care for them.</p>{btns}{status}'
hero=sec('hero','Hero',[
 ('Live aquarium',f'<div class="tankhero"><canvas class="tank" aria-label="Animated aquarium. Tap to drop food."></canvas><div class="wrap"><div class="panel">{copy}</div></div><p class="hint">Tap the water to feed the fish</p></div>'),
 ('Split with shop photo',f'<div class="wrap split">  <div>{copy}</div><div class="photo tall"><span>Photo: storefront at Brockton Arcade</span></div></div>'),
 ('Pick your pet',f'<div class="pickhero"><div class="wrap"><h1>Who are you shopping for?</h1><p class="lead">Riverside’s neighborhood pet shop for more than 40 years.</p><div class="who">'+''.join(f'<a href="#departments">{svg(i)}<span>{t}</span></a>' for i,t in [('paw','Dog or cat'),('fish','Fish'),('gecko','Reptile'),('mouse','Small pet')])+f'</div>{btns}{status}</div></div>')])

# departments
D=[('paw','Dogs and cats','Food, treats and supplies, including Fromm and NutriSource recipes.','#f2a93b'),
('fish','Fish and aquariums','Freshwater and saltwater fish, South American and African cichlids, tanks and care supplies.','#14767b'),
('gecko','Reptiles and amphibians','Including species you may not see in chain stores, plus habitats, heat and light.','#4f7a3a'),
('mouse','Small pets','Guinea pigs, hamsters, rats and mice, with bedding, food and homes.','#a8583b')]
grid='<div class="grid4">'+''.join(f'<article style="--c:{c}">{svg(i)}<h3>{t}</h3><p>{d}</p></article>' for i,t,d,c in D)+'</div>'
rows='<div class="rows">'+''.join(f'<article style="--c:{c}"><div class="swatch">{svg(i)}</div><div><h3>{t}</h3><p>{d}</p></div><a href="{TEL}">Ask what’s in stock</a></article>' for i,t,d,c in D)+'</div>'
tabs='<div class="dtabs"><div class="tl">'+''.join(f'<button type="button" data-d="{n}" aria-pressed="{str(n==0).lower()}">{t}</button>' for n,(i,t,d,c) in enumerate(D))+'</div>'+''.join(f'<div class="dp" data-d="{n}" style="--c:{c}"{"" if n==0 else " hidden"}><div><h3>{t}</h3><p>{d}</p><a class="btn" href="{TEL}">Ask what’s in stock</a></div><div class="art">{svg(i)}</div></div>' for n,(i,t,d,c) in enumerate(D))+'</div>'
h2='<h2>Everything for the animals at home</h2>'
depts=sec('departments','Departments',[(n,f'<div class="wrap">{h2}{h}</div>') for n,h in [('Four colour blocks',grid),('Wide rows',rows),('Tabs',tabs)]],'pad')

# feeders
F=['Crickets','Dubia roaches','Mealworms','Waxworms','Hornworms','Nightcrawlers','Red worms','Feeder rodents']
note='<p class="lead">Availability changes during the week. Call before you drive over and we’ll check today’s stock.</p>'
feed=sec('feeders','Live feeders',[
 ('Dark stock board',f'<div class="board"><div class="wrap two"><div><h2>Live feeders</h2>{note}<a class="btn" href="{TEL}">Check today’s stock</a></div><ul>'+''.join(f'<li>{f}<span>Call to check</span></li>' for f in F)+'</ul></div></div>'),
 ('Simple chips',f'<div class="wrap pad center"><h2>Live feeders for your reptiles and fish</h2>{note}<ul class="chips">'+''.join(f'<li>{f}</li>' for f in F)+f'</ul><a class="btn" href="{TEL}">Check today’s stock</a></div>')])

# story
s1='Patrick and Donna Elliot opened the shop in Riverside more than 40 years ago.'
s2='Mark Gray joined soon after and took over when the Elliots retired.'
s3='When a railroad underpass project came through, the shop moved to its current home on Brockton Avenue.'
s4='Today it still serves local families and welcomes school tours.'
story=sec('story','Our story',[
 ('Photo and text',f'<div class="wrap split pad"><div class="photo tall"><span>Photo: owner and team inside the shop</span></div><div><h2>Independent, local and still here</h2><p>{s1} {s2}</p><p>{s3} {s4}</p><a class="btn ghost" href="{TEL}">Ask about a school tour</a></div></div>'),
 ('Timeline',f'<div class="wrap pad"><h2>Forty years in Riverside</h2><ol class="time"><li><b>The beginning</b>{s1}</li><li><b>A new owner</b>{s2}</li><li><b>The move</b>{s3}</li><li><b>Today</b>{s4}</li></ol></div>')])

# reviews
G='<a class="btn ghost" href="'+MAP+'" target="_blank" rel="noopener">Read the reviews on Google</a>'
themes=[('424','helpful staff'),('109','dog food'),('31','local pet store'),('27','rats')]
revs=sec('reviews','Reviews',[
 ('Big rating',f'<div class="wrap pad two"><div><p class="big">4.7</p><p class="stars" aria-label="4.7 out of 5">★★★★★</p><p>from 2,158 Google reviews</p>{G}</div><div><h2>What neighbors mention most</h2>'+''.join(f'<p class="bar"><span>{t}</span><i style="width:{max(8,int(int(n)/424*100))}%"></i><em>{n} mentions</em></p>' for n,t in themes)+'</div></div>'),
 ('Rating breakdown',f'<div class="wrap pad center"><h2>Rated 4.7 by 2,158 people on Google</h2><div class="dist">'+''.join(f'<p><span>{s} star</span><b><i style="width:{n/1784*100:.1f}%"></i></b><em>{n:,}</em></p>' for s,n in [(5,1784),(4,235),(3,71),(2,22),(1,46)])+f'</div>{G}</div>')])

# brands & guides
guides=[('Setting up your first freshwater tank','Why the water needs time before the fish arrive.'),('Keeping pets cool in a Riverside summer','Shade, water and tank temperature checks.'),('Feeding insects to reptiles','Size, variety and how to store them.')]
g1='<div class="guides">'+''.join(f'<article><div class="photo"><span>Photo</span></div><h3>{t}</h3><p>{d}</p><small>Guide coming soon</small></article>' for t,d in guides)+'</div>'
g2='<ul class="glist">'+''.join(f'<li><h3>{t}</h3><p>{d}</p><small>Guide coming soon</small></li>' for t,d in guides)+'</ul>'
care=sec('guides','Care guides',[
 ('Photo cards',f'<div class="wrap pad"><h2>Care guides from the shop floor</h2>{g1}<p class="brands">Food brands on our shelves include Fromm and NutriSource.</p></div>'),
 ('Clean list',f'<div class="wrap pad two"><div><h2>Care guides</h2><p>Plain advice for new and experienced keepers.</p><p class="brands">Food brands on our shelves include Fromm and NutriSource.</p></div>{g2}</div>')])

# visit
hrs='<table class="hours">'+''.join(f'<tr data-d="{d}"><th>{n}</th><td>{h}</td></tr>' for d,n,h in [(1,'Monday','9 am to 9 pm'),(2,'Tuesday','9 am to 9 pm'),(3,'Wednesday','9 am to 9 pm'),(4,'Thursday','9 am to 9 pm'),(5,'Friday','9 am to 9 pm'),(6,'Saturday','9 am to 7 pm'),(0,'Sunday','10 am to 7 pm')])+'</table><p class="small">Holiday hours may differ.</p>'
addr=f'<p class="addr">6744 Brockton Ave, Riverside, CA 92506<br>Brockton Arcade</p>{btns}'
mapf='<iframe title="Map to the shop" loading="lazy" src="https://maps.google.com/maps?q=Elliotts+For+Pets,+6744+Brockton+Ave,+Riverside,+CA&z=15&output=embed"></iframe>'
faq=''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in [('Can I check if something is in stock?','Yes. Call (951) 222-2137 and we will look for you.'),('Where is the shop?','At 6744 Brockton Ave in the Brockton Arcade, Riverside.'),('Do you sell live food for reptiles?','Yes, including crickets, dubia roaches, worms and feeder rodents. Call to check today’s stock.')])
visit=sec('visit','Visit',[
 ('Hours beside map',f'<div class="wrap pad"><h2>Visit the shop</h2><div class="two"><div>{status}{hrs}{addr}</div>{mapf}</div><div class="faq">{faq}</div></div>'),
 ('Full-width map',f'{mapf}<div class="wrap overlap"><div class="two"><div><h2>Visit the shop</h2>{status}{addr}</div><div>{hrs}</div></div></div><div class="wrap faq">{faq}</div>')])

ld={"@context":"https://schema.org","@type":"PetStore","name":"Elliotts For Pets","telephone":"+1-951-222-2137","address":{"@type":"PostalAddress","streetAddress":"6744 Brockton Ave","addressLocality":"Riverside","addressRegion":"CA","postalCode":"92506","addressCountry":"US"},"geo":{"@type":"GeoCoordinates","latitude":33.9508579,"longitude":-117.3965482},"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"09:00","closes":"21:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"09:00","closes":"19:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Sunday","opens":"10:00","closes":"19:00"}]}
css=open('style.css').read(); js=open('app.js').read()
foot=f'<footer><div class="wrap"><p><b>Elliott’s for Pets</b><br>6744 Brockton Ave, Riverside, CA 92506<br><a href="{TEL}">(951) 222-2137</a></p><div class="picks"><b>Design preview: your choices</b><p id="picks"></p><button type="button" id="copy">Copy choices</button></div></div></footer>'
mob=f'<div class="mobbar"><a href="{TEL}">Call</a><a href="{DIR}" target="_blank" rel="noopener">Directions</a><a href="#visit">Hours</a></div>'
html=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Pet Store in Riverside, CA | Elliott’s for Pets</title>
<meta name="description" content="Independent Riverside pet store for fish, reptiles, small pets, live feeders and dog and cat food. 6744 Brockton Ave. Call (951) 222-2137.">
<meta name="robots" content="noindex">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>{css}</style><script type="application/ld+json">{json.dumps(ld)}</script></head>
<body id="top">{header}<main>{hero}{depts}{feed}{story}{revs}{care}{visit}</main>{foot}{mob}<script>{js}</script></body></html>'''
open('index.html','w').write(html)
