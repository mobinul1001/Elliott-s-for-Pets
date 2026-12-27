import itertools
_n=itertools.count()
def E(x,y,rx,ry,f,a=0,o=1): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{f}" opacity="{o}" transform="rotate({a} {x} {y})"/>'
def P(d,f='none',s=None,w=0,o=1): return f'<path d="{d}" fill="{f}" opacity="{o}"'+(f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else '')+'/>'
def eye(x,y,r=8): return E(x,y,r,r,'#14201d')+E(x+r*.3,y-r*.35,r*.32,r*.32,'#fff')
def grad(a,b):
    i=f'a{next(_n)}'; return f'<linearGradient id="{i}" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>',f'url(#{i})'
def art(kind):
    o=[]
    if kind=='fish':
        d1,body=grad('#ffc247','#ff4d2e'); d2,fin=grad('#ff8a5c','#c2185b'); o+=[d1,d2,
         P('M150 160C90 40 20 70 30 110c8 30 30 30 20 55-12 28-45 45-20 80 30 40 90-10 125-60z',fin,o=.85),
         P('M160 120C170 40 260 30 290 115z',fin,o=.8),P('M165 205C160 290 230 300 270 205z',fin,o=.8),
         E(235,162,110,66,body),P('M200 115q35 45 0 94',s='#fff',w=4,o=.4),P('M232 108q35 52 0 108',s='#fff',w=4,o=.3),
         P('M262 170q-30 55-62 48q10-36 62-48z',fin),eye(305,145,12),P('M343 172q-12 8-22 3',s='#7a1020',w=4)]
        o+=[f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#fff" stroke-width="3" opacity=".6"/>' for x,y,r in [(370,110,9),(360,70,6),(382,40,11)]]
    if kind=='gecko':
        d,skin=grad('#ffe08a','#f08a24'); o+=[d,P('M10 262Q180 225 390 250',s='#6b4226',w=30),P('M290 244q40-40 70-60',s='#6b4226',w=14),
         P('M175 190C110 190 90 235 45 232C10 228 20 190 48 200',s=skin,w=26),
         P('M175 180l-45-35m0 0l-22 2m22-2l-4-22M180 200l-35 42m0 0l-22 4m22-4l-2 22M255 178l30-45m0 0l24-4m-24 4l2-24M262 200l34 40m0 0l24 2m-24-2l2 22',s=skin,w=15),
         E(215,188,72,37,skin,-6),E(305,165,50,37,skin,-18),eye(322,150,13),P('M318 184q22 2 36-14',s='#8a4b10',w=4)]
        o+=[E(x,y,r,r*.8,'#5b3211',o=.75) for x,y,r in [(195,175,9),(225,192,7),(245,170,8),(170,195,6),(285,160,6),(215,165,5),(120,222,6),(92,232,5),(60,228,4),(262,195,5)]]
    if kind=='bird':
        d,body=grad('#7ee081','#119a8e'); o+=[d,P('M30 262Q200 240 375 256',s='#6b4226',w=20),P('M178 215q-20 60-62 88M196 220q-4 55-28 92',s='#0d6f9a',w=22),
         E(208,168,68,92,body,22),E(250,92,54,52,'#ffd84d'),P('M188 130q-52 42-44 118q58-18 84-92z','#0f7f8c'),P('M174 160q-14 30-12 62M196 160q-6 36-20 62',s='#bff3e6',w=5,o=.55),
         P('M290 80q44 8 30 52q-6 14-18 8q4-22-18-30z','#ff8a3c'),eye(262,82,11),E(246,116,13,9,'#ff7a6b',o=.7),P('M212 248v18m-9 0h20M246 242v18m-9 0h20',s='#e8a05a',w=7)]
    if kind=='mouse':
        d,fur=grad('#e9a15b','#a8582b'); o+=[d,E(200,272,150,14,'#000',o=.18),E(185,188,128,86,fur),E(150,170,60,62,'#fff5e8'),E(286,165,72,66,fur),E(312,185,44,38,'#fff5e8'),
         E(245,110,24,32,'#8c4520',-28),E(247,113,13,20,'#f4a6a0',-28),E(310,106,22,30,'#8c4520',18),E(309,110,12,18,'#f4a6a0',18),eye(300,148,12),E(354,178,8,6,'#e9807f'),
         P('M354 186q-6 14-18 8M354 186q4 14 16 10',s='#7a3b22',w=3),P('M345 182l48-8M345 188l46 8M330 184l-44 2',s='#fff',w=2,o=.8),
         E(125,262,28,13,'#f4a6a0'),E(252,262,28,13,'#f4a6a0'),P('M330 250l52-34',s='#4f9a4a',w=8),E(385,214,16,9,'#6cbf5a',-30)]
    if kind=='paw':
        d,dog=grad('#e8b06a','#b8692f'); d2,cat=grad('#6d7f8c','#34424d'); o+=[d,d2,E(200,292,170,14,'#000',o=.18),
         P('M70 290c-8-90 20-130 60-130s72 40 62 130z',dog),E(128,120,66,62,dog),E(66,128,24,52,'#8a4a1f',22),E(190,128,24,52,'#8a4a1f',-22),E(128,148,36,28,'#fbe6c8'),eye(104,108,9),eye(152,108,9),E(128,134,13,9,'#2b1a10'),P('M128 143v12m-14 2q14 10 28 0',s='#2b1a10',w=3.5),E(128,172,11,15,'#f27a86'),P('M84 192q44 26 90 0',s='#e2402f',w=13),E(130,210,11,11,'#ffc247'),
         P('M225 290c-10-80 14-112 52-112s66 34 58 112z',cat),P('M224 130l-6-70l48 36zM336 130l6-70l-48 36z',cat),E(280,140,60,54,cat),E(257,132,13,15,'#ffd24a'),E(303,132,13,15,'#ffd24a'),E(257,132,4,12,'#14201d'),E(303,132,4,12,'#14201d'),P('M272 154h16l-8 9z','#f4a6a0'),P('M280 163q-6 12-16 5m16-5q6 12 16 5',s='#f4a6a0',w=3),P('M250 160l-50-8M250 170l-48 8M310 160l50-8M310 170l48 8',s='#fff',w=2,o=.8),P('M330 280q60-5 42-80',s=cat,w=18)]
    if kind=='shop':
        o+=['<rect x="30" y="100" width="340" height="190" rx="6" fill="#fdf6e9"/><path d="M14 112h372l-30-62H44z" fill="#ff6b35"/>','<rect x="55" y="145" width="115" height="100" rx="50" fill="#0f6e6e"/><rect x="230" y="145" width="115" height="100" rx="50" fill="#2f6b3a"/><rect x="180" y="180" width="40" height="110" rx="20" fill="#062a30"/>',
            f'<svg x="62" y="160" width="100" height="80" viewBox="0 0 400 320">{art("fish")}</svg><svg x="238" y="165" width="100" height="80" viewBox="0 0 400 320">{art("gecko")}</svg>','<text x="200" y="89" text-anchor="middle" font-family="Bricolage Grotesque,sans-serif" font-size="25" font-weight="800" fill="#fff">Elliott’s for Pets</text>']
    return ''.join(o)
def creature(kind,label=''): return f'<svg class="creature" viewBox="0 0 400 320" role="img" aria-label="{label}">{art(kind)}</svg>'
def scene(kind,label):
    a,b={'fish':('#13918c','#062a30'),'gecko':('#4f8a45','#12301c'),'bird':('#4a8fd4','#0f2f57'),'mouse':('#f0b257','#c4562c'),'paw':('#ffd27a','#f08a3c'),'shop':('#2b7a73','#062a30')}[kind]
    d,g=grad(a,b)
    return f'<svg class="scene" viewBox="0 0 600 440" preserveAspectRatio="xMidYMid slice" role="img" aria-label="{label}">{d}<rect width="600" height="440" fill="{g}"/><circle cx="300" cy="220" r="190" fill="#fff" opacity=".09"/><circle cx="300" cy="220" r="130" fill="#fff" opacity=".09"/><svg x="60" y="40" width="480" height="384" viewBox="0 0 400 320">{art(kind)}</svg></svg>'

exec(open('feeders.py').read()); feed=feeder_section()
# ---- new home hero + department "worlds"
def build_home(home):
    sea=f'<section class="sea"><canvas class="tank" aria-label="Animated aquarium. Tap to drop food."></canvas><div class="wrap hero-copy"><h1>Riverside’s pet shop, full of life</h1><p>Full line pet supplies for fish, birds, reptiles, small pets, dogs and cats. A neighborhood shop for more than 40 years.</p>{btns}</div><div class="wrap"><div class="dock"><div>{status}<span>6744 Brockton Ave</span></div><div><b>4.7 ★</b><span>2,158 Google reviews</span></div><div><b>40+ years</b><span>in Riverside</span></div></div></div></section>'
    W=[('fish','fish-aquariums.html','Fish and aquariums','Freshwater and saltwater, from your first betta to African cichlids.',['Freshwater','Saltwater','Tanks and filters'],'#0b4f56'),
       ('bird','birds.html','Birds','Pet birds, with the cages, food, perches and toys that keep them busy.',['Pet birds','Cages','Food and toys'],'#155a86'),
       ('gecko','reptiles.html','Reptiles and amphibians','Animals you may not see in chain stores, with the heat, light and homes they need.',['Geckos','Snakes','Frogs'],'#22502c'),
       ('mouse','small-pets.html','Small pets','Guinea pigs, hamsters, rats and mice, ready to meet you.',['Bedding','Hay and food','Homes'],'#a9461f'),
       ('paw','dogs-cats.html','Dogs and cats','Good food, treats and supplies, and time to talk about what suits your pet.',['Fromm','NutriSource','Supplies'],'#8a5a10')]
    worlds='<section id="departments" class="worlds"><div class="wrap"><h2>Five little worlds under one roof</h2>'+''.join(f'<article class="world" style="--bg:{c};--n:{n}"><div><h3><a class="cover" href="{f}">{t}</a></h3><p>{d}</p><ul>'+''.join(f'<li>{x}</li>' for x in tags)+f'</ul><span class="go">Explore {t.lower()}</span></div>{creature(k,t)}</article>' for n,(k,f,t,d,tags,c) in enumerate(W))+'</div></section>'
    S=[('fish','fish-aquariums.html','Fish','#0b4f56',['Freshwater fish','Saltwater fish','South American cichlids','African cichlids','Tanks and filters','Water care and fish food']),
       ('bird','birds.html','Birds','#155a86',['Pet birds','Cages and stands','Seed and pellet food','Perches','Bird toys','Treats and cuttlebone']),
       ('gecko','reptiles.html','Reptiles and amphibians','#22502c',['Geckos','Snakes','Frogs','Enclosures','Heat and light','Substrate and hides']),
       ('mouse','small-pets.html','Small pets','#a9461f',['Guinea pigs','Hamsters','Rats','Mice','Bedding and hay','Cages and chew toys']),
       ('paw','dogs-cats.html','Dog and cat','#8a5a10',['Fromm food','NutriSource food','Treats','Bowls and leashes','Beds and toys','Cat litter']),
       ('fish','live-feeders.html','Live feeders','#4a2f63',['Crickets','Dubia roaches','Mealworms and waxworms','Hornworms','Nightcrawlers and red worms','Feeder rodents'])]
    stock=('<section id="stock" class="stock"><div class="wrap"><h2>What’s in the shop at Elliott’s for Pets</h2><p>Full line pet supplies. Stock changes often. Call <a href="'+TEL+'">(951) 222-2137</a> to check an item before you drive over.</p><div class="aisles">'
      +''.join(f'<article style="--bg:{c}"><h3><a href="{f}">{t}</a></h3><ul>'+''.join(f'<li>{x}</li>' for x in items)+f'</ul><a class="more" href="{f}">See {({"Reptiles and amphibians":"reptiles","Dog and cat":"dogs and cats","Live feeders":"feeders"}).get(t,t.lower())}<span class="sr"> in the shop</span></a></article>' for k,f,t,c,items in S)
      +f'<aside class="ask"><div><h3>Looking for something else?</h3><p>Ask us before you drive over.</p></div><div class="ask-btns"><a class="btn" href="{TEL}">Call (951) 222-2137</a><a class="btn line" href="{DIR}" target="_blank" rel="noopener">Get directions</a></div></aside>'
      +'</div></div></section>')
    a=home.index('<section id="hero"'); b=home.index('<section',home.index('<section id="departments"')+10)
    rest=home[b:]
    h2='<h2>Care guides from the shop floor</h2>'; br='<p class="brands">Food brands on our shelves include Fromm and NutriSource.</p>'
    assert h2 in rest and br in rest
    rest=rest.replace(h2,'<div class="g-head">'+h2+'<p>Short, plain advice before and after you bring a pet home.</p></div>')
    rest=rest.replace(br,'<div class="g-more"><a class="btn" href="care-guides.html">See all care guides</a></div><div class="brandbar"><p>Food brands on our shelves include</p><ul><li>Fromm</li><li>NutriSource</li></ul></div>')
    fq='<div class="faq">'
    assert fq in rest and '</details></div>' in rest
    rest=rest.replace(fq,'<div class="faq"><div class="faq-head"><h2>Common questions about Elliott’s for Pets</h2><p>Still not sure? Ask us on the phone.</p><a class="btn" href="'+TEL+'">Call (951) 222-2137</a></div><div class="faq-list">')
    rest=rest.replace('</details></div>','</details><details><summary>What are your opening hours?</summary><p>Monday to Friday 9 am to 9 pm, Saturday 9 am to 7 pm and Sunday 10 am to 7 pm. Holiday hours can differ, so call first.</p></details><details><summary>Which dog and cat food brands do you carry?</summary><p>Our shelves include Fromm and NutriSource. Call to check a particular recipe or bag size.</p></details></div></div>')
    rest=rest.replace('<div class="faq-list"><details>','<div class="faq-list"><details open>')
    return sea+stock+worlds+rest

CSS2='''
:root{--g:#062a30;--cream:#f1f6f0;--gold:#ff6b35;--teal:#0f6e6e;--ink:#10211f}
h1,h2,h3,.logo b,.big,.time b,.result,.mapbox b{font-family:"Bricolage Grotesque",Inter,sans-serif;font-weight:800;letter-spacing:-.025em}
h1{font-size:clamp(2.6rem,min(6.4vw,11vh),5.6rem);line-height:.98}h2{font-size:clamp(2.1rem,4.8vw,4rem);line-height:1.02;margin-bottom:28px}h3{font-size:1.5rem}
.pad{padding-block:clamp(72px,10vw,130px)}
.btn{border-radius:99px;padding:15px 28px;background:var(--gold);border-color:var(--gold);color:#1a0a03;transition:transform .15s}.btn:hover{transform:translateY(-2px)}
header.hd{position:sticky;top:0;z-index:20}.hd.dark{background:rgba(6,42,48,.94);backdrop-filter:blur(10px)}
.sea{position:relative;min-height:max(600px,calc(100svh - 78px));display:flex;flex-direction:column;justify-content:space-between;gap:30px;padding-block:clamp(32px,6vh,96px) 20px;color:#fff;overflow:hidden;background:linear-gradient(#1fa39a,#0a5a62 38%,#04242b)}
.sea .wrap{position:relative;pointer-events:none}.sea .btns,.dock{pointer-events:auto}.hero-copy h1{max-width:16ch;font-size:clamp(2.4rem,min(5.6vw,10vh),4.8rem);text-wrap:balance;text-shadow:0 6px 40px #04242b99}.hero-copy p{font-size:1.22rem;max-width:44ch;margin-top:22px;text-shadow:0 2px 12px #04242b}
.sea .btn.ghost{background:#ffffff1a;border-color:#ffffff80;backdrop-filter:blur(6px);color:#fff}
.dock{display:grid;grid-template-columns:1.6fr 1fr 1fr;background:#ffffff17;border:1px solid #ffffff33;backdrop-filter:blur(14px);border-radius:26px}.dock>div{padding:18px 24px}.dock>div+div{border-left:1px solid #ffffff2b}.dock span{display:block;font-size:14px;opacity:.85}.dock .status{margin:0;font-size:17px}.dock .status span{opacity:1;font-size:17px}.dock b{font:800 1.7rem "Bricolage Grotesque",sans-serif}
.worlds{padding-block:clamp(80px,10vw,140px)}.worlds h2{max-width:13ch}
.world{position:sticky;top:calc(96px + var(--n)*18px);display:grid;grid-template-columns:1fr 1fr;gap:30px;align-items:center;min-height:460px;margin-bottom:36px;padding:clamp(28px,5vw,64px);border-radius:40px;background:radial-gradient(circle at 78% 50%,#ffffff2e,transparent 52%),var(--bg);color:#fff;box-shadow:0 -18px 40px -20px #00000059}
.world h3{font-size:clamp(2rem,4vw,3.3rem);line-height:1.02;margin-bottom:16px}.world a{text-decoration:none}.world p{font-size:1.15rem;max-width:38ch}.world ul{list-style:none;display:flex;flex-wrap:wrap;gap:8px;margin:24px 0}.world li{border:1px solid #ffffff66;border-radius:99px;padding:6px 16px;font-size:14px}
.go{display:inline-block;background:#fff;color:var(--ink);font-weight:600;border-radius:99px;padding:13px 24px}.creature{width:100%;max-height:380px;transition:transform .35s}.world:hover .creature{transform:scale(1.06) rotate(-2deg)}
.board{background:var(--g);border-radius:48px 48px 0 0;padding-block:clamp(70px,9vw,120px)}.big{font-size:clamp(7rem,16vw,13rem);line-height:.9}
.top{background:radial-gradient(circle at 80% 30%,#ffffff33,transparent 45%),var(--c);border-radius:0 0 48px 48px;padding-block:clamp(60px,8vw,110px)}.big-ico{width:min(460px,100%);opacity:1}
.cards article{border:0;border-radius:28px;padding:34px;box-shadow:0 24px 50px -30px #062a3066}.frame,.care,.dp,iframe{border-radius:28px}.frame.tall{border-radius:999px 999px 28px 28px}
.guides h3 a{text-decoration:none}.guides article{position:relative}footer{border-radius:48px 48px 0 0;padding-block:70px}
.sea.sea{min-height:max(560px,calc(100svh - 230px))}
.stock{padding-block:clamp(48px,6vw,88px) 0}.stock h2{margin-bottom:12px}.stock>.wrap>p{max-width:60ch;margin-bottom:28px}
.aisles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}.aisles article{display:flex;flex-direction:column;background:var(--bg);color:#fff;border-radius:22px;padding:22px 18px}
.aisles h3{font-size:1.25rem;line-height:1.1;min-height:2.2em}.aisles h3 a{color:#fff;text-decoration:none}.aisles h3 a:hover{text-decoration:underline}.aisles ul{list-style:none;padding:0;margin:14px 0 18px}.aisles li{padding:9px 0;border-top:1px solid #ffffff33;font-size:15px}.aisles .more{margin-top:auto;display:block;text-align:center;text-decoration:none;background:#fff;color:#10211f;font-weight:700;font-size:15px;border-radius:99px;padding:13px 12px;transition:background .15s}.aisles .more:hover{background:var(--gold)}.aisles .more:focus-visible{outline:3px solid var(--gold);outline-offset:3px}
.aisles article{position:relative}.aisles .more::after{content:"";position:absolute;inset:0;border-radius:22px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.ask{grid-column:1/-1;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:20px;border-radius:22px;padding:24px;background:#062a30;color:#fff}.ask h3{min-height:0;font-size:1.4rem}.ask p{margin:4px 0 0}.ask-btns{display:flex;flex-wrap:wrap;gap:10px}.ask .btn{margin:0;text-align:center;padding:14px 18px;font-size:15px}.ask .btn.line{background:transparent;border:1px solid #ffffff80;color:#fff}
@media(max-width:1100px){.aisles{grid-template-columns:repeat(3,minmax(0,1fr))}}@media(max-width:700px){.aisles{grid-template-columns:repeat(2,minmax(0,1fr))}.aisles h3{font-size:1.1rem}}@media(max-width:420px){.aisles{grid-template-columns:1fr}.aisles h3{min-height:0}}
.g-head{text-align:center;max-width:760px;margin:0 auto 36px}.g-head h2{margin-bottom:14px}.g-head p{margin:0;font-size:1.15rem}
.guides{display:flex;flex-wrap:wrap;justify-content:center;align-items:stretch;gap:24px}
.guides article{position:relative;display:flex;flex-direction:column;flex:0 1 calc((100% - 48px)/3);background:#fff;color:var(--ink);border-radius:28px;overflow:hidden;box-shadow:0 24px 50px -34px #062a3080}
.guides .frame{border-radius:0}.gtxt{display:flex;flex-direction:column;flex:1;padding:22px 22px 24px}.guides h3{margin:0 0 10px;font-size:1.35rem;line-height:1.15;text-wrap:balance}.gtxt p{margin:0 0 20px}
.guides h3 a::after{content:"";position:absolute;inset:0}.read{margin-top:auto;align-self:flex-start;border:2px solid var(--ink);border-radius:99px;padding:9px 20px;font-weight:700;font-size:15px}.guides article:hover .read{background:var(--ink);color:#fff}.guides article:focus-within{outline:3px solid var(--gold);outline-offset:3px}
.g-more{text-align:center;margin-top:32px}
.brandbar{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:12px 22px;margin-top:44px;padding-top:28px;border-top:1px solid #062a3026}.brandbar p{margin:0;font-weight:600}.brandbar ul{display:flex;gap:10px;list-style:none;padding:0;margin:0}.brandbar li{background:#fff;color:var(--ink);border-radius:99px;padding:8px 20px;font-weight:700}
@media(max-width:900px){.guides article{flex-basis:calc((100% - 24px)/2)}}@media(max-width:620px){.guides article{flex-basis:100%}}
details{background:#fff;color:var(--ink);border:0;border-radius:20px;padding:0;margin-bottom:12px;box-shadow:0 16px 34px -28px #062a3080}
summary{display:flex;justify-content:space-between;align-items:center;gap:18px;list-style:none;padding:20px 24px;font-size:1.1rem;font-weight:700;border-radius:20px}summary::-webkit-details-marker{display:none}
summary::after{content:"+";flex:none;display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#e3efe9;font-size:24px;font-weight:500;line-height:1;transition:transform .2s,background .2s}
details[open] summary::after{content:"−";background:var(--gold);color:#1a0a03}summary:hover::after{transform:scale(1.08)}summary:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
details p{margin:0;padding:0 76px 22px 24px;line-height:1.65}
.faq{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(24px,5vw,64px);align-items:start;margin-top:clamp(56px,8vw,100px);padding-bottom:20px}.faq-head h2{font-size:clamp(2rem,3.4vw,2.8rem);margin-bottom:14px;text-wrap:balance}.faq-head p{margin:0 0 22px}
.narrow h2{text-align:center}
@media(max-width:860px){.faq{grid-template-columns:1fr}summary{padding:16px 18px;font-size:1rem}details p{padding:0 18px 18px}}
@media(max-width:860px){.world{position:relative;top:auto;grid-template-columns:1fr;border-radius:30px}.world .creature{grid-row:1;max-height:230px}.dock{grid-template-columns:1fr 1fr}.dock>div:first-child{grid-column:1/-1;border-bottom:1px solid #ffffff2b}.dock>div:nth-child(2){border:0}.big-ico{display:none}}
'''
AQUA=r'''
const cv=document.querySelector('.tank');if(cv){const cx=cv.getContext('2d'),still=matchMedia('(prefers-reduced-motion:reduce)').matches;let W=0,H=0,food=[];
const R=(a,b)=>a+Math.random()*(b-a),kinds=[['#ffd166','#f4511e'],['#7df9ff','#2563eb'],['#ff8a65','#c2185b'],['#fff3b0','#ff9f1c'],['#b8f2e6','#119da4']];
const make=(n,far)=>Array.from({length:n},(_,i)=>({x:R(0,1),y:R(.08,.86),s:far?R(7,13):R(20,44),v:R(far?.15:.45,far?.4:1)*(Math.random()<.5?-1:1),k:kinds[i%5],p:R(0,7),far}));
const fish=[...make(18,true),...make(9,false)],bub=Array.from({length:36},()=>({x:R(0,1),y:R(0,1),r:R(1.5,6)}));
const size=()=>{const r=cv.getBoundingClientRect();if(!r.width)return;const d=Math.min(devicePixelRatio||1,2);W=r.width;H=r.height;cv.width=W*d;cv.height=H*d;cx.setTransform(d,0,0,d,0,0);if(still)draw(0)};
cv.parentNode.addEventListener('pointerdown',e=>{if(e.target.closest('a,.dock'))return;const r=cv.getBoundingClientRect();for(let i=0;i<6;i++)food.push({x:e.clientX-r.left+R(-20,20),y:e.clientY-r.top+R(-10,10)})});
const tail=(s,w,c)=>{cx.fillStyle=c;cx.beginPath();cx.moveTo(-s*.75,0);cx.bezierCurveTo(-s*1.3,-s*.2,-s*1.5,-s*.95+w,-s*2,-s*.75+w);cx.quadraticCurveTo(-s*1.6,w*.5,-s*2,s*.75+w);cx.bezierCurveTo(-s*1.5,s*.95+w,-s*1.3,s*.2,-s*.75,0);cx.fill()};
function one(f,x,y,t){const s=f.s,w=still?0:Math.sin(t/150+f.p)*s*.22;cx.save();cx.translate(x,y);if(f.v<0)cx.scale(-1,1);cx.globalAlpha=f.far?.35:1;const g=cx.createLinearGradient(-s,-s*.6,s,s*.6);g.addColorStop(0,f.k[1]);g.addColorStop(1,f.k[0]);
 cx.save();cx.globalAlpha*=.75;tail(s,w,f.k[1]);cx.beginPath();cx.moveTo(-s*.3,-s*.4);cx.quadraticCurveTo(-s*.2,-s*1.15,s*.35,-s*.45);cx.fill();cx.beginPath();cx.moveTo(-s*.3,s*.4);cx.quadraticCurveTo(-s*.3,s*1.05,s*.2,s*.45);cx.fill();cx.restore();
 cx.fillStyle=g;cx.beginPath();cx.moveTo(s,0);cx.bezierCurveTo(s*.6,-s*.72,-s*.3,-s*.62,-s*.9,0);cx.bezierCurveTo(-s*.3,s*.62,s*.6,s*.72,s,0);cx.fill();
 if(!f.far){cx.strokeStyle='#ffffff55';cx.lineWidth=2;cx.beginPath();cx.arc(s*.75,0,s*.48,2.3,3.98);cx.stroke();cx.fillStyle='#08181a';cx.beginPath();cx.arc(s*.58,-s*.1,s*.1,0,7);cx.fill();cx.fillStyle='#fff';cx.beginPath();cx.arc(s*.61,-s*.13,s*.035,0,7);cx.fill()}cx.restore()}
function draw(t){cx.clearRect(0,0,W,H);
 for(let i=0;i<6;i++){const x=W*(i/5)+(still?0:Math.sin(t/2600+i*2)*40),g=cx.createLinearGradient(0,0,0,H*.85);g.addColorStop(0,'#ffffff24');g.addColorStop(1,'#ffffff00');cx.fillStyle=g;cx.beginPath();cx.moveTo(x-18,0);cx.lineTo(x+40,0);cx.lineTo(x+200,H*.85);cx.lineTo(x+60,H*.85);cx.fill()}
 fish.filter(f=>f.far).forEach(f=>move(f,t));cx.lineCap='round';
 for(let i=0;i<W/30;i++){const x=i*30+(i*17)%19,h=40+(i*67)%170,sw=still?0:Math.sin(t/1000+i)*18;cx.strokeStyle=['#0d5c46','#14795a','#1f9a6c'][i%3];cx.lineWidth=5+i%3*3;cx.beginPath();cx.moveTo(x,H);cx.quadraticCurveTo(x-sw,H-h/2,x+sw,H-h);cx.stroke()}
 cx.fillStyle='#031a1f';cx.beginPath();cx.moveTo(0,H);for(let x=0;x<=W+40;x+=40)cx.lineTo(x,H-16-Math.sin(x/80)*9);cx.lineTo(W,H);cx.fill();
 cx.strokeStyle='#ffffff55';cx.lineWidth=1.2;bub.forEach(b=>{if(!still){b.y-=.0006*b.r/3;if(b.y<0)b.y=1}cx.beginPath();cx.arc(b.x*W+Math.sin(t/600+b.r)*4,b.y*H,b.r,0,7);cx.stroke()});
 food.forEach(f=>{f.y+=.5;cx.fillStyle='#ffc247';cx.beginPath();cx.arc(f.x,f.y,3,0,7);cx.fill()});food=food.filter(f=>f.y<H-20);
 fish.filter(f=>!f.far).forEach(f=>move(f,t))}
function move(f,t){let x=f.x*W,y=f.y*H;if(!still){let near=null,best=f.far?0:240;food.forEach(o=>{const d=Math.hypot(o.x-x,o.y-y);if(d<best){best=d;near=o}});
 if(near){f.v=Math.abs(f.v)*(near.x>x?1:-1);x+=Math.sign(near.x-x)*1.7;y+=Math.sign(near.y-y)*1.2;if(best<f.s*.8)food.splice(food.indexOf(near),1)}else{x+=f.v;y+=Math.sin(t/800+f.p)*.35}
 if(x<-100)x=W+100;if(x>W+100)x=-100;f.x=x/W;f.y=Math.min(.92,Math.max(.05,y/H))}one(f,x,y,t)}
addEventListener('resize',size);size();if(!still){const loop=t=>{if(cv.offsetParent){if(!W)size();draw(t)}requestAnimationFrame(loop)};requestAnimationFrame(loop)}}
'''
