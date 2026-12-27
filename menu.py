def _m(k): return f'<svg viewBox="0 0 400 320" aria-hidden="true">{art(k)}</svg>'
SHOPMENU=[('dogs-cats.html','Dogs & Cats','Food, treats and supplies','#ffe3a6',_m('paw')),
('fish-aquariums.html','Fish','Freshwater, saltwater and tanks','#bfe9e6',_m('fish')),
('birds.html','Birds','Birds, cages, food and toys','#cfe3fb',_m('bird')),
('reptiles.html','Reptiles','Reptiles and amphibians','#d5f2c8',_m('gecko')),
('small-pets.html','Small Pets','Guinea pigs, hamsters and more','#f6cdb0',_m('mouse')),
('live-feeders.html','Live Feeders','Insects, worms and rodents','#e2d8f6',f'<svg viewBox="0 0 120 90" aria-hidden="true">{ART["cricket"]}</svg>')]
HCSS='''
header.hd2{position:sticky;top:0;z-index:30;background:#fff;color:var(--ink);box-shadow:0 8px 24px -18px #062a3099}
.hx{display:flex;align-items:center;gap:24px;width:min(1180px,100% - 32px);margin:auto;padding:10px 0}
.hd2 .logoimg{height:56px}.hd2 #nav{display:flex;align-items:center;gap:6px;margin:0 auto}
.hd2 .top-a,.drop-b{font:600 15.500px Inter,sans-serif;color:var(--ink);text-decoration:none;padding:11px 16px;border-radius:99px;border:0;background:none;cursor:pointer;white-space:nowrap}
.hd2 .top-a:hover,.drop-b:hover,.drop.open .drop-b{background:#eaf4ee}.hd2 .top-a[aria-current],.drop.on .drop-b{background:var(--g);color:#fff}
.drop{position:relative}.drop-b::after{content:"";display:inline-block;width:7px;height:7px;margin-left:9px;border:solid currentColor;border-width:0 2px 2px 0;transform:translateY(-3px) rotate(45deg);transition:transform .2s}.drop.open .drop-b::after{transform:translateY(1px) rotate(225deg)}
.drop ul{position:absolute;top:100%;left:0;display:none;grid-template-columns:repeat(2,270px);gap:4px;margin:0;padding:12px;list-style:none;background:#fff;border-radius:22px;box-shadow:0 30px 60px -20px #062a3066,0 0 0 1px #062a3014}
.drop ul::before{content:"";position:absolute;bottom:100%;left:0;right:0;height:12px}.drop.open ul{display:grid}
.drop li{margin:0}.drop li a{display:flex;align-items:center;gap:14px;padding:10px;border-radius:16px;text-decoration:none;color:var(--ink)}.drop li a:hover,.drop li a[aria-current]{background:#eaf4ee}
.mi{flex:none;display:grid;place-items:center;width:58px;height:50px;border-radius:14px;background:var(--t);padding:5px}.mi svg{width:100%;height:100%}
.drop b{display:block;font-size:15.500px}.drop small{display:block;font-size:13px;color:#4f625e;line-height:1.35}
.hcall{flex:none;background:var(--gold);color:#1a0a03;font-weight:700;font-size:15px;text-decoration:none;border-radius:99px;padding:13px 22px;white-space:nowrap}.hcall:hover{filter:brightness(1.07)}
.hd2 :focus-visible{outline:3px solid var(--gold);outline-offset:2px}.hd2 .menu{display:none}
@media(max-width:980px){.hd2 .logoimg{height:46px}.hx{flex-wrap:wrap;gap:10px}.hcall{margin-left:auto;padding:11px 16px}
.hd2 .menu{display:flex;align-items:center;gap:8px;order:2;border:1px solid #062a3033;background:#fff;color:var(--ink);border-radius:99px;padding:10px 14px;font-weight:600;cursor:pointer}
.menu i,.menu i::before,.menu i::after{content:"";display:block;width:16px;height:2px;background:currentColor}.menu i{position:relative}.menu i::before{position:absolute;top:-5px}.menu i::after{position:absolute;top:5px}
.hd2 #nav{display:none;order:3;width:100%;flex-direction:column;align-items:stretch;gap:2px;max-height:calc(100svh - 90px);overflow:auto;padding-bottom:70px}.hd2 #nav.open{display:flex}
.drop-b{display:none}.drop ul{position:static;display:grid;grid-template-columns:1fr 1fr;box-shadow:none;padding:0 0 10px;border-bottom:1px solid #062a301f;border-radius:0}.drop ul::before{display:none}.hd2 .top-a{text-align:left}}
@media(max-width:560px){.drop ul{grid-template-columns:1fr}.hd2 .logoimg{height:40px}.hcall{font-size:14px;padding:10px 12px}.hd2 .menu span{display:none}.hd2 .menu{padding:12px}}
'''
HJS='''
(()=>{const d=document.querySelector('.drop');if(!d)return;const b=d.querySelector('.drop-b'),hover=matchMedia('(hover:hover) and (min-width:981px)');
const set=o=>{d.classList.toggle('open',o);b.setAttribute('aria-expanded',o)};
b.addEventListener('click',e=>set(hover.matches&&e.detail>0?true:!d.classList.contains('open')));
d.addEventListener('mouseenter',()=>hover.matches&&set(true));d.addEventListener('mouseleave',()=>hover.matches&&set(false));
d.addEventListener('focusout',e=>{if(!d.contains(e.relatedTarget))set(false)});
document.addEventListener('click',e=>{if(!d.contains(e.target)||e.target.closest('a'))set(false)});
addEventListener('keydown',e=>{if(e.key==='Escape'&&d.classList.contains('open')){set(false);b.focus()}})})();
'''
