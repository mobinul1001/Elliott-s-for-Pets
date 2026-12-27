import math
def _worm(path,body,ring,w):
    return f'<path d="{path}" fill="none" stroke="{body}" stroke-width="{w}" stroke-linecap="round"/><path d="{path}" fill="none" stroke="{ring}" stroke-width="{w}" stroke-dasharray="1.5 6" opacity=".7"/>'
def _legs(d,c,w=2.6): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
ART={
'cricket':_legs('M45 55l-8 16M62 57l-3 15M76 55l8 15M50 52L28 30 18 70M84 38q10-24 30-28M80 36q-4-22-24-30','#5b3a14')+'<ellipse cx="55" cy="50" rx="30" ry="13" fill="#a9712a"/><path d="M28 46q24-18 52-4-26 0-52 4z" fill="#7a4d18"/><circle cx="85" cy="45" r="11" fill="#8a5a1f"/><circle cx="89" cy="42" r="2.6" fill="#140d04"/>',
'roach':_legs('M40 30L24 18M58 25l-4-16M76 30l12-14M40 62L24 74M58 67l-4 15M76 62l12 14M88 42q14-8 24-22M88 50q14 8 24 22','#4a2617')+'<ellipse cx="57" cy="46" rx="34" ry="23" fill="#7b3f22"/><path d="M38 27q-6 19 0 38M52 24q-6 22 0 44M66 25q-6 21 0 42" fill="none" stroke="#4a2617" stroke-width="2.4"/><ellipse cx="86" cy="46" rx="10" ry="14" fill="#5a2d18"/><path d="M36 46h40" stroke="#c98a5a" stroke-width="2" opacity=".5"/>',
'meal':_legs('M76 40l4 12M84 36l8 9M68 44l1 13','#8a5a14')+_worm('M18 66C36 74 52 36 92 34','#dda63a','#8a5a14',15)+'<circle cx="94" cy="34" r="8" fill="#a96f1c"/><circle cx="97" cy="31" r="1.8" fill="#140d04"/>',
'wax':_worm('M30 58C42 34 72 32 88 50','#f3e3bd','#b79a62',24)+'<circle cx="89" cy="53" r="10" fill="#8a5f35"/><circle cx="93" cy="51" r="1.8" fill="#140d04"/>'+_legs('M70 54l-2 9M78 58l0 9','#8a5f35',3),
'horn':_legs('M32 63v9M48 65v9M66 64v9M84 60v9','#2f7d32',5)+_worm('M24 56C44 66 72 60 90 42','#63c454','#2f8f3a',21)+'<path d="M27 46L14 26" stroke="#2f7d32" stroke-width="5" stroke-linecap="round"/><path d="M40 58l6-12M54 57l7-13M68 53l8-12" stroke="#f4fbe9" stroke-width="2.6" stroke-linecap="round"/><circle cx="93" cy="39" r="11" fill="#4fae45"/><circle cx="96" cy="36" r="2" fill="#10230f"/>',
'night':_worm('M14 62C32 20 52 20 62 46S90 74 106 34','#c77a72','#8e4a46',12)+_worm('M45 33l8 3','#e2a59a','#c77a72',13),
'red':_worm('M16 40C30 16 46 62 62 44S86 20 104 40','#d9483b','#8f2219',7)+_worm('M22 70C40 46 52 84 70 66s24-8 32-2','#e8604f','#8f2219',7),
'rodent':'<path d="M28 62C6 66 6 40 24 38" fill="none" stroke="#e79a9a" stroke-width="4" stroke-linecap="round"/><path d="M26 66c0-24 20-36 40-32 16 3 30 14 42 22-4 8-16 12-30 12z" fill="#c9c2bb"/><circle cx="72" cy="36" r="12" fill="#c9c2bb"/><circle cx="72" cy="36" r="6.5" fill="#f0b3b3"/><circle cx="88" cy="50" r="2.8" fill="#1c1512"/><circle cx="108" cy="57" r="3.4" fill="#e79a9a"/><path d="M100 56l14-8M101 60l15 3" stroke="#6d645c" stroke-width="1.2"/>'+_legs('M46 68v7M74 68v7','#e79a9a',4),
}
FD=[('cricket','Crickets','Everyday food for many lizards and frogs','Ventilated tub with egg carton','#ffe3a6'),
('roach','Dubia roaches','Everyday food, quiet and easy to keep','Warm, dry tub with egg carton','#f6cdb0'),
('meal','Mealworms','Part of a varied diet','In bran, kept cool','#fbeab0'),
('wax','Waxworms','Occasional treat, high in fat','Cool, not frozen','#d9d3f5'),
('horn','Hornworms','Extra water and variety','In their cup at room temperature','#d5f2c8'),
('night','Nightcrawlers','Turtles, larger fish and amphibians','Cool, damp bedding','#f8d0cb'),
('red','Red worms','Smaller turtles, fish and amphibians','Cool, damp bedding','#ffd3c2'),
('rodent','Feeder rodents','Snakes and other larger carnivores','Ask us about size and storage','#cfe6ee')]
def feeder_section():
    cards=''.join(f'<li><div class="jar" style="--t:{c}"><svg viewBox="0 0 120 90" aria-hidden="true">{ART[k]}</svg></div><h3>{n}</h3><p>{use}</p><small><b>Keeping:</b> {keep}</small></li>' for k,n,use,keep,c in FD)
    return f'<section id="feeders" class=""><div class="board feedx"><div class="wrap"><div class="fd-head"><div><h2>Live feeders</h2>{note}</div><a class="btn" href="{TEL}">Check today’s stock</a></div><ul class="fd">{cards}</ul></div></div></section>'
FCSS='''
.board.feedx{border-radius:0;padding-block:clamp(60px,7vw,100px)}
.fd-head{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap;margin-bottom:36px}.fd-head h2{margin-bottom:12px}.fd-head .lead{max-width:52ch;margin:0}.fd-head .btn{margin:0}
.board ul.fd{list-style:none;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.board ul.fd li{display:flex;flex-direction:column;justify-content:flex-start;gap:8px;padding:12px 12px 18px;background:#ffffff0f;border:1px solid #ffffff1f;border-radius:24px;font-size:1rem}
.board .jar{background:var(--t);border-radius:16px;padding:10px;display:grid;place-items:center}.jar svg{width:100%;max-width:190px;height:auto;transition:transform .3s}.fd li:hover .jar svg{transform:scale(1.1) rotate(-4deg)}
.board .fd h3{font-size:1.3rem;margin:8px 6px 0}.board .fd p{margin:0 6px;font-size:15px;line-height:1.45}.board .fd small{display:block;margin:auto 6px 0;padding-top:10px;border-top:1px solid #ffffff26;font-size:14px;line-height:1.45;color:#cfe0da;opacity:1}.board .fd small b{color:#fff}
@media(max-width:980px){.board ul.fd{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:520px){.board ul.fd{gap:10px}.board ul.fd li{padding:8px 8px 14px}.board .fd h3{font-size:1.08rem}.board .fd p{font-size:14px}}
'''
