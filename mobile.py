# Phone layout. Appended last, so it wins over the earlier rules.
MCSS='''
@media(max-width:860px){
.hd2 .menu{min-width:46px;min-height:46px;justify-content:center}
.ft li a,.ft-end a,.legal a{display:inline-block;padding:11px 0}.ft li{margin:0}
.napbar .nb-ph{min-height:42px}.ft-num,address.nap>a{display:inline-block;padding:6px 0}
h3>a{display:inline-block;padding:11px 0}.nb{flex-wrap:nowrap}.nb-r{width:auto;flex:none}.nb-ad{min-width:0;min-height:42px}.split .frame.tall{min-height:0;height:420px}.split .frame.tall svg{width:100%;height:100%}.calc input{min-height:48px}
}
@media(max-width:560px){
/* top: one slim address and phone row, then logo and menu. Calling lives in the bottom bar. */
.nb{gap:10px;padding:0;width:calc(100% - 28px)}
.nb-ad{font-size:13px;line-height:1.3}.nb-ad b,.nb-ad .nb-x{display:none}
.napbar .nb-ph{font-size:14px;gap:6px}
.hd2 .hcall{display:none}.hd2 .menu{margin-left:auto}.hd2 .menu span{display:inline}.hd2 .menu{padding:10px 16px}.hd2 .logoimg{height:44px}.hx{padding:8px 0;width:calc(100% - 28px)}
.hd2 #nav{max-height:calc(100svh - 170px);padding-bottom:16px}
.drop ul{grid-template-columns:1fr 1fr;gap:8px}.drop li a{flex-direction:column;text-align:center;gap:6px;padding:10px 6px;background:#f4f8f5}.drop li small{display:none}.mi{width:100%;height:60px}
.mobbar{padding-bottom:env(safe-area-inset-bottom)}
/* shorter sections */
.pad{padding-block:44px}
.stock .aisles{grid-template-columns:1fr 1fr;gap:10px}.aisles article{padding:16px 12px;border-radius:18px}.aisles h3{font-size:1.05rem;min-height:2.2em}.aisles li{font-size:13.5px;padding:7px 0}.aisles ul{margin:10px 0 14px}.aisles .more{font-size:13.5px;padding:11px 6px}.ask{grid-column:1/-1;padding:20px 16px}.ask-btns,.ask .btn{width:100%}
.world .creature{max-height:150px}.world{gap:14px}.split .frame.tall{min-height:0;height:260px}.split .frame.tall svg{width:100%;height:100%}
.guides{gap:14px}.guides article{display:grid;grid-template-columns:104px minmax(0,1fr);border-radius:20px}.guides .frame{height:100%;min-height:0;aspect-ratio:auto}.guides .frame svg{width:100%;height:100%}.gtxt{padding:14px}.guides h3{font-size:1.08rem}.gtxt p{font-size:14px;margin:0 0 10px}.read{padding:6px 14px;font-size:13.5px}
.ft{padding-block:40px}.ft-nap{padding:22px 14px;border-radius:24px}.ft-tag{margin:10px 0 18px}.ft-nap3{gap:10px}.ft-nap3>div{padding:18px 14px}.ft-nap3>div>svg{width:26px;height:26px;margin-bottom:6px}.ft-nap3 p{margin:6px 0 12px}
.ft-brand .logoimg{display:none}
}
'''
