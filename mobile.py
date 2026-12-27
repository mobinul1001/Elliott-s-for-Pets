# Phone layout. Appended last, so it wins over the earlier rules.
MCSS='''
.nbm{display:none}
@media(max-width:860px){
.frame.wide{aspect-ratio:600/440}
iframe[title="Map to the shop"]{display:block;width:100%;height:320px;min-height:0;border-radius:20px}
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
