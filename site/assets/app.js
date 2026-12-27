const $$=(s,r=document)=>[...r.querySelectorAll(s)];
// open/closed, always in shop time
function hoursFor(md,d){if(md==='12-25')return null;if(md==='12-31')return[9,19];return d===0?[10,19]:d===6?[9,19]:[9,21]}
function openState(now){const p=Object.fromEntries(new Intl.DateTimeFormat('en-US',{timeZone:'America/Los_Angeles',weekday:'short',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(now).map(x=>[x.type,x.value]));
 const d=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(p.weekday),h=hoursFor(p.month+'-'+p.day,d),t=+p.hour+p.minute/60,f=n=>(n%12||12)+(n<12?' am':' pm');
 if(h&&t>=h[0]&&t<h[1])return{open:true,d,text:'Open now until '+f(h[1])};
 if(h&&t<h[0])return{open:false,d,text:'Closed now. Opens today at '+f(h[0])};
 const nx=new Date(+now+864e5),n=openState.day(nx);return{open:false,d,text:'Closed now. Opens tomorrow'+(n?' at '+f(n[0]):'')}}
openState.day=x=>{const p=Object.fromEntries(new Intl.DateTimeFormat('en-US',{timeZone:'America/Los_Angeles',weekday:'short',month:'2-digit',day:'2-digit'}).formatToParts(x).map(a=>[a.type,a.value]));return hoursFor(p.month+'-'+p.day,['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(p.weekday))};
function tick(){const s=openState(new Date());$$('.openline').forEach(e=>e.textContent=s.text);$$('.status').forEach(e=>e.classList.toggle('on',s.open));$$('.hours tr').forEach(r=>r.classList.toggle('today',+r.dataset.d===s.d))}tick();setInterval(tick,60000);
const mb=document.querySelector('.menu');mb.onclick=()=>mb.setAttribute('aria-expanded',document.getElementById('nav').classList.toggle('open'));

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
const calc=document.querySelector('.calc');if(calc){const run=()=>{const v=n=>+calc.elements[n].value||0,g=v('l')*v('w')*v('h')/231;calc.parentNode.querySelector('.result').textContent='About '+g.toFixed(1)+' gallons. The water alone weighs about '+Math.round(g*8.34)+' pounds.'};calc.oninput=run;calc.onsubmit=e=>e.preventDefault();run()}
const fd=document.querySelector('.finder');if(fd){const run=()=>{const {s,t,h}=fd.elements;let r;if(h.value==='no')r=s.value==='s'?'Look at a betta in a heated 5 gallon tank.':'Look at a community fish tank.';else if(t.value==='low')r=s.value==='s'?'A crested gecko needs a tall home but little daily time. Handle it gently and briefly.':'Look at a leopard gecko or corn snake.';else r=s.value==='l'?'A dog, a cat or a pair of guinea pigs could suit you.':s.value==='m'?'Look at a pair of rats or guinea pigs.':'Look at a Syrian hamster, with room for a large cage.';fd.parentNode.querySelector('.result').textContent=r};fd.onchange=run;run()}

(()=>{const d=document.querySelector('.drop');if(!d)return;const b=d.querySelector('.drop-b'),hover=matchMedia('(hover:hover) and (min-width:981px)');
const set=o=>{d.classList.toggle('open',o);b.setAttribute('aria-expanded',o)};
b.addEventListener('click',e=>set(hover.matches&&e.detail>0?true:!d.classList.contains('open')));
d.addEventListener('mouseenter',()=>hover.matches&&set(true));d.addEventListener('mouseleave',()=>hover.matches&&set(false));
d.addEventListener('focusout',e=>{if(!d.contains(e.relatedTarget))set(false)});
document.addEventListener('click',e=>{if(!d.contains(e.target)||e.target.closest('a'))set(false)});
addEventListener('keydown',e=>{if(e.key==='Escape'&&d.classList.contains('open')){set(false);b.focus()}})})();
