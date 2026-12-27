# Phone layout. Appended last, so it wins over the earlier rules.
MCSS='''
.mapcard{display:none}
.nbm{display:none}
@media(max-width:860px){
/* footer links as even two-column tiles */
.ft .ft-cols{grid-template-columns:minmax(0,1fr);gap:22px}.ft .ft-cols>div,.ft .ft-cols>nav{grid-column:auto;min-width:0}.ft-brand{text-align:center}
.ft .ft-cols h3{text-align:center;margin:0 0 12px}
.ft .ft-cols ul{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px;margin:0;padding:0;list-style:none}
.ft .ft-cols li a,.ft .legal a{display:flex;align-items:center;justify-content:center;text-align:center;height:100%;min-height:46px;padding:8px 10px;border-radius:12px;background:#ffffff12;border:1px solid #ffffff1f;font-size:14.5px;line-height:1.3;text-decoration:none}
.ft .ft-end{display:flex;flex-direction:column;align-items:stretch;gap:12px;text-align:center}.ft .legal{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:0}
.frame.wide{aspect-ratio:600/440}
.shopmap iframe{display:none}
.mapcard{display:flex;flex-direction:column;align-items:center;text-align:center;gap:2px;padding:24px 18px 20px;border-radius:22px;color:#fff;text-decoration:none;background:radial-gradient(circle at 50% 0,#1fa39a80,transparent 60%),#0b4f56}
.mapcard i{display:grid;place-items:center;width:56px;height:56px;border-radius:50%;background:#fff;margin-bottom:10px}.mapcard svg{width:30px;height:30px;fill:#ff6b35}
.mapcard b{font:800 1.3rem/1.3 "Bricolage Grotesque",Inter,sans-serif}.mapcard span{font-size:15px;opacity:.9}
.mapcard em{align-self:stretch;margin-top:16px;padding:13px;border-radius:99px;background:var(--gold);color:#1a0a03;font-style:normal;font-weight:700}
/* top: address and phone as two equal tiles */
.napbar{border:0}.napbar .nb{display:none}
.napbar .nbm{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px;padding:8px 10px;max-width:520px;margin:auto}
.napbar .nbm a{display:flex;align-items:center;justify-content:center;gap:9px;min-height:52px;padding:6px 8px;border-radius:14px;line-height:1.25}
.napbar .nbm-ad{background:#ffffff14;border:1px solid #ffffff2e}
.napbar .nbm .nbm-ph{background:var(--gold);color:#1a0a03}.napbar .nbm-ph svg{fill:#1a0a03}
.nbm b{display:block;font-size:13.5px;white-space:nowrap}.nbm small{display:block;font-size:12px;color:inherit;opacity:.85;white-space:nowrap}
.hd2 .menu{min-width:46px;min-height:46px;justify-content:center}
.ft li a,.ft-end a,.legal a{display:inline-block;padding:11px 0}.ft li{margin:0}
.ft-num,address.nap>a{display:inline-block;padding:6px 0}
h3>a{display:inline-block;padding:11px 0}.split .frame.tall{min-height:0;height:auto;aspect-ratio:600/440;width:100%;max-width:520px;margin:auto;border-radius:24px}.split .frame.tall svg{display:block;width:100%;height:100%}.calc input{min-height:48px}
}
@media(max-width:380px){.napbar .nbm svg{display:none}}
@media(max-width:560px){
/* calling also lives in the bottom bar */
.hd2 .hcall{display:none}.hd2 .menu{margin-left:auto}.hd2 .menu span{display:inline}.hd2 .menu{padding:10px 16px}.hd2 .logoimg{height:44px}.hx{padding:8px 0;width:calc(100% - 28px)}
.hd2 #nav{max-height:calc(100svh - 170px);padding-bottom:16px}
.drop ul{grid-template-columns:1fr 1fr;gap:8px}.drop li a{flex-direction:column;text-align:center;gap:6px;padding:10px 6px;background:#f4f8f5}.drop li small{display:none}.mi{width:100%;height:60px}
.mobbar{padding-bottom:env(safe-area-inset-bottom)}
/* shorter sections */
.pad{padding-block:44px}
.stock .aisles{grid-template-columns:1fr 1fr;gap:10px}.aisles article{padding:16px 12px;border-radius:18px}.aisles h3{font-size:1.05rem;min-height:2.2em}.aisles li{font-size:13.5px;padding:7px 0}.aisles ul{margin:10px 0 14px}.aisles .more{font-size:13.5px;padding:11px 6px}.ask{grid-column:1/-1;padding:20px 16px}.ask-btns,.ask .btn{width:100%}
.world .creature{max-height:150px}.world{gap:14px}
.guides{gap:16px}.guides article{border-radius:22px}.guides .frame{width:100%;height:auto;min-height:0;aspect-ratio:16/10;border-radius:0}.guides .frame svg{display:block;width:100%;height:100%}.gtxt{padding:16px 18px 18px;text-align:center;align-items:center}.guides h3{font-size:1.2rem}.gtxt p{font-size:15px;margin:0 0 14px}.read{align-self:stretch;text-align:center;padding:11px 18px}
.ft{padding-block:40px}.ft-nap{padding:22px 14px;border-radius:24px}.ft-tag{margin:10px 0 18px}.ft-nap3{gap:10px}.ft-nap3>div{padding:18px 14px}.ft-nap3>div>svg{width:26px;height:26px;margin-bottom:6px}.ft-nap3 p{margin:6px 0 12px}
.ft-brand .logoimg{display:none}
}
'''

# Wrap every built map and add the card that phones see instead of the live map.
def phone_map():
    card=(f'<a class="mapcard" href="{DIR}" target="_blank" rel="noopener"><i>{PIN}</i><b>6744 Brockton Ave</b>'
          '<span>Riverside, CA 92506</span><span>Inside Brockton Arcade</span><em>Open in Google Maps</em></a>')
    done=0
    for f in glob.glob('site/*.html'):
        h=open(f,encoding='utf-8').read()
        new,n=re.subn(r'<iframe title="Map to the shop"[^>]*></iframe>',
                      lambda m:'<div class="shopmap">'+m[0].replace(' src=',' loading="lazy" src=')+card+'</div>',h)
        if n: open(f,'w',encoding='utf-8').write(new); done+=n
    assert done>=3,done
