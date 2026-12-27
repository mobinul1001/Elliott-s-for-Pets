PIN='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7.5 7.5 0 0 0-7.500 7.500c0 5.500 7.500 12.500 7.500 12.500s7.500-7 7.500-12.500A7.500 7.500 0 0 0 12 2zm0 10.300a2.800 2.800 0 1 1 0-5.600 2.800 2.800 0 0 1 0 5.600z"/></svg>'
PH='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.600 10.800a15 15 0 0 0 6.600 6.600l2.200-2.200a1 1 0 0 1 1-.25 11 11 0 0 0 3.500.56 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.500a1 1 0 0 1 1 1 11 11 0 0 0 .57 3.500 1 1 0 0 1-.25 1z"/></svg>'
NAPBAR=(f'<div class="napbar"><div class="nbm"><a class="nbm-ad" href="{DIR}" target="_blank" rel="noopener">{PIN}<span><b>6744 Brockton Ave</b><small>Riverside, CA 92506</small></span></a>'
        f'<a class="nbm-ph" href="{TEL}">{PH}<span><b>(951) 222-2137</b><small>Tap to call</small></span></a></div><div class="nb"><a class="nb-ad" href="{DIR}" target="_blank" rel="noopener">{PIN}<span><b>{B}</b><span class="nb-x">, </span>6744 Brockton Ave, Riverside<span class="nb-x">, CA 92506</span></span></a>'
        f'<div class="nb-r"><p class="status"><i></i><span class="openline"></span></p><a class="nb-ph" href="{TEL}">{PH}(951) 222-2137</a></div></div></div>')
_a=foot.index('<div class="ft-cta">'); _b=foot.index('<div class="ft-end">')
foot=foot[:_a]+(f'<div class="ft-nap"><h2><img src="assets/logo-light.png" alt="{B}" width="808" height="287"></h2><p class="ft-tag">Full line pet supplies in Riverside County, California</p><div class="ft-nap3">'
 f'<div>{PIN}<h3>Address</h3><address>6744 Brockton Ave<br>Riverside, CA 92506</address><p>Inside Brockton Arcade</p><a class="btn ghost" href="{DIR}" target="_blank" rel="noopener">Get directions</a></div>'
 f'<div>{PH}<h3>Phone</h3><a class="ft-num" href="{TEL}">(951) 222-2137</a><span class="ft-fax">Fax (951) 222-2068</span><p>Call to check stock before you drive over.</p><a class="btn" href="{TEL}">Call the shop</a></div>'
 '<div><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm1 10.600 3.800 2.200-1 1.700L11 13.700V6h2z"/></svg><h3>Hours</h3><dl><div><dt>Mon to Fri</dt><dd>9 am to 9 pm</dd></div><div><dt>Saturday</dt><dd>9 am to 7 pm</dd></div><div><dt>Sunday</dt><dd>10 am to 7 pm</dd></div></dl><p class="status"><i></i><span class="openline"></span></p></div></div></div>'
 f'<div class="ft-cols"><div class="ft-brand"><a class="logo" href="index.html"><img class="logoimg" src="assets/logo-light.png" alt="{B}" width="808" height="287"></a><p>An independent pet store in Riverside, California for fish, birds, reptiles, small pets, dogs and cats.</p><a class="ft-ig" href="https://www.instagram.com/elliottsforpets/" target="_blank" rel="noopener">Follow us on Instagram</a></div>'
 '<nav aria-label="Shop"><h3>Shop</h3><ul>'+fl(PAGES[:6])+'</ul></nav>'
 '<nav aria-label="Learn"><h3>Learn</h3><ul>'+fl([(f'guide-{g[0]}.html',n) for g,n in zip(G,['First fish tank','Summer heat','Feeding insects','New puppy or kitten','Guinea pig care'])])+'</ul></nav>'
 '<nav aria-label="Company"><h3>Company</h3><ul>'+fl([('about.html','Our story'),('care-guides.html','All care guides'),('visit.html','Visit and holiday hours'),('contact.html','Contact')])+'</ul></nav></div>')+foot[_b:]
NCSS='''
.logoimg{display:block;height:58px;width:auto}.hd .logo{flex:none}.ft-brand .logoimg{height:80px}
@media(max-width:860px){.logoimg{height:46px}}
.ft .ft-nap h2 img{display:block;width:min(440px,100%);height:auto;margin:auto}.ft-tag{text-align:center;text-transform:none;letter-spacing:.2em;font-weight:600;margin:14px 0 30px}.ft-fax{display:block;margin-top:6px;font-size:15px;opacity:.85}
.napbar{background:#021b20;color:#fff;font-size:14.500px;border-bottom:1px solid #ffffff1f}
.nb{display:flex;justify-content:space-between;align-items:center;gap:6px 24px;flex-wrap:wrap;width:min(1180px,100% - 32px);margin:auto;padding:7px 0}
.napbar a{color:#fff;text-decoration:none;display:flex;align-items:center;gap:8px}.napbar a:hover{color:#ffc247}.napbar svg{width:16px;height:16px;fill:var(--gold);flex:none}
.nb-r{display:flex;align-items:center;gap:20px}.napbar .status{margin:0;font-size:14px}.napbar .status span{font-size:14px}.napbar .nb-ph{font-weight:700;font-size:17px;white-space:nowrap}
@media(max-width:860px){.napbar .status{display:none}.nb{font-size:13px;gap:4px 12px}.nb-r{width:100%}.napbar .nb-ph{font-size:16px;padding:3px 0}}

.ft-nap{padding:clamp(28px,4vw,52px);border-radius:32px;background:radial-gradient(circle at 85% 0,#1fa39a99,transparent 55%),#0b4f56}
.ft .ft-nap h2{margin:0;max-width:none}
.ft-nap3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.ft-nap3>div{display:flex;flex-direction:column;align-items:center;text-align:center;background:#04242bb3;border:1px solid #ffffff26;border-radius:24px;padding:28px 20px}
.ft-nap3>div>svg{width:34px;height:34px;fill:var(--gold);margin-bottom:10px}.ft .ft-nap3 h3{margin:0 0 12px}
.ft .ft-nap3 address,.ft-num{font:800 clamp(1.3rem,2vw,1.6rem)/1.35 "Bricolage Grotesque",Inter,sans-serif;font-style:normal;margin:0;color:#fff}.ft-num{white-space:nowrap}
.ft-nap3 p{margin:10px 0 18px;opacity:.85;font-size:15px}.ft-nap3 .btn{margin:auto 0 0}.ft-nap3 .btn.ghost{background:transparent;border:1px solid #ffffff80;color:#fff}
.ft .ft-nap3 dl{width:100%;margin:0}.ft-nap3 .status{margin:auto 0 0;padding-top:14px}
.ft-cols{grid-template-columns:1.6fr 1fr 1.2fr 1.2fr}
@media(max-width:900px){.ft-nap3{grid-template-columns:1fr}.ft-cols{grid-template-columns:1fr 1fr}.ft-brand{grid-column:1/-1}}
.nap{background:#fff;color:var(--ink);border-radius:22px;border-left:6px solid var(--gold);padding:20px 24px;font-size:1.08rem;line-height:1.8;max-width:520px;box-shadow:0 18px 36px -28px #062a3080}.nap strong{display:block;font:800 1.45rem "Bricolage Grotesque",Inter,sans-serif}.nap strong+br{display:none}.nap a{color:var(--ink);font-weight:800;font-size:1.3rem}
'''
