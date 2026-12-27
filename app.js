const $$=(s,r=document)=>[...r.querySelectorAll(s)];
const store={get(){try{return JSON.parse(localStorage.getItem('efp'))||{}}catch{return{}}},set(v){try{localStorage.setItem('efp',JSON.stringify(v))}catch{}}};
const chosen=store.get(), secs=$$('section[data-label]');
function show(sec,i){$$('.picker button',sec).forEach(b=>b.setAttribute('aria-pressed',b.dataset.o==i));$$(':scope>.opt',sec).forEach(o=>o.hidden=o.dataset.o!=i)}
function summary(){document.getElementById('picks').textContent=secs.map(s=>s.dataset.label+': '+s.querySelector('.picker [aria-pressed=true]').textContent).join(' | ')}
secs.forEach(s=>{if(chosen[s.id]&&s.querySelector(`.picker [data-o="${chosen[s.id]}"]`))show(s,chosen[s.id]);
 $$('.picker button',s).forEach(b=>b.onclick=()=>{show(s,b.dataset.o);chosen[s.id]=b.dataset.o;store.set(chosen);summary();dispatchEvent(new Event('resize'))})});summary();
document.getElementById('copy').onclick=e=>{const t=document.getElementById('picks').textContent;navigator.clipboard?.writeText(t).then(()=>e.target.textContent='Copied',()=>e.target.textContent='Select the text above and copy it')};
$$('.tl button').forEach(b=>b.onclick=()=>{const r=b.closest('.dtabs');$$('.tl button',r).forEach(x=>x.setAttribute('aria-pressed',x===b));$$('.dp',r).forEach(p=>p.hidden=p.dataset.d!==b.dataset.d)});
// open/closed, always in shop time
function hoursFor(md,d){if(md==='12-25')return null;if(md==='12-31')return[9,19];return d===0?[10,19]:d===6?[9,19]:[9,21]}
function openState(now){const p=Object.fromEntries(new Intl.DateTimeFormat('en-US',{timeZone:'America/Los_Angeles',weekday:'short',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(now).map(x=>[x.type,x.value]));
 const d=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(p.weekday),h=hoursFor(p.month+'-'+p.day,d),t=+p.hour+p.minute/60,f=n=>(n%12||12)+(n<12?' am':' pm');
 if(h&&t>=h[0]&&t<h[1])return{open:true,d,text:'Open now until '+f(h[1])};
 if(h&&t<h[0])return{open:false,d,text:'Closed now. Opens today at '+f(h[0])};
 const nx=new Date(+now+864e5),n=openState.day(nx);return{open:false,d,text:'Closed now. Opens tomorrow'+(n?' at '+f(n[0]):'')}}
openState.day=x=>{const p=Object.fromEntries(new Intl.DateTimeFormat('en-US',{timeZone:'America/Los_Angeles',weekday:'short',month:'2-digit',day:'2-digit'}).formatToParts(x).map(a=>[a.type,a.value]));return hoursFor(p.month+'-'+p.day,['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(p.weekday))};
function tick(){const s=openState(new Date());$$('.openline').forEach(e=>e.textContent=s.text);$$('.status').forEach(e=>e.classList.toggle('on',s.open));$$('.hours tr').forEach(r=>r.classList.toggle('today',+r.dataset.d===s.d))}tick();setInterval(tick,60000);
// aquarium
const cv=document.querySelector('.tank'),cx=cv.getContext('2d'),still=matchMedia('(prefers-reduced-motion:reduce)').matches;let W=0,H=0,food=[];
const R=(a,b)=>a+Math.random()*(b-a),cols=['#f2a93b','#ff7a45','#ffd166','#e8f4f2','#7fd1c7','#f25c54'];
const fish=Array.from({length:14},(_,i)=>({x:R(0,1),y:R(.08,.9),s:R(16,38),v:R(.4,1)*(Math.random()<.5?-1:1),c:cols[i%6],p:R(0,7)}));
const bub=Array.from({length:28},()=>({x:R(0,1),y:R(0,1),r:R(2,6)}));
function size(){const r=cv.getBoundingClientRect();if(!r.width)return;const d=devicePixelRatio||1;W=r.width;H=r.height;cv.width=W*d;cv.height=H*d;cx.setTransform(d,0,0,d,0,0);if(still)draw(0)}
addEventListener('resize',size);
cv.addEventListener('pointerdown',e=>{const r=cv.getBoundingClientRect();for(let i=0;i<5;i++)food.push({x:e.clientX-r.left+R(-18,18),y:e.clientY-r.top+R(-8,8)})});
function draw(t){cx.clearRect(0,0,W,H);
 cx.lineCap='round';for(let i=0;i<W/34;i++){const x=i*34+((i*17)%23),h=50+((i*53)%140),sw=still?0:Math.sin(t/900+i)*14;cx.strokeStyle=i%3?'#2f8f5b':'#1f6b48';cx.lineWidth=7;cx.beginPath();cx.moveTo(x,H);cx.quadraticCurveTo(x-sw,H-h/2,x+sw,H-h);cx.stroke()}
 cx.fillStyle='#d9b77a';cx.beginPath();cx.moveTo(0,H);for(let x=0;x<=W+40;x+=40)cx.lineTo(x,H-18-Math.sin(x/90)*7);cx.lineTo(W,H);cx.fill();
 cx.strokeStyle='#ffffff66';cx.lineWidth=1.5;bub.forEach(b=>{if(!still){b.y-=.0007*b.r/3;if(b.y<0)b.y=1}cx.beginPath();cx.arc(b.x*W,b.y*H,b.r,0,7);cx.stroke()});
 food.forEach(f=>{f.y+=.5;cx.fillStyle='#8a5a2b';cx.beginPath();cx.arc(f.x,f.y,3,0,7);cx.fill()});food=food.filter(f=>f.y<H-20);
 fish.forEach(f=>{let x=f.x*W,y=f.y*H;if(!still){let near=null,best=220;food.forEach(o=>{const d=Math.hypot(o.x-x,o.y-y);if(d<best){best=d;near=o}});
   if(near){f.v=Math.abs(f.v)*(near.x>x?1:-1);x+=Math.sign(near.x-x)*1.6;y+=Math.sign(near.y-y)*1.1;if(best<f.s*.7)food.splice(food.indexOf(near),1)}else{x+=f.v;y+=Math.sin(t/700+f.p)*.35}
   if(x<-60)x=W+60;if(x>W+60)x=-60;f.x=x/W;f.y=Math.min(.92,Math.max(.05,y/H))}
  const s=f.s,w=still?0:Math.sin(t/140+f.p)*s*.18;cx.save();cx.translate(x,y);if(f.v<0)cx.scale(-1,1);cx.fillStyle=f.c;cx.beginPath();cx.ellipse(0,0,s,s*.55,0,0,7);cx.fill();cx.beginPath();cx.moveTo(-s*.8,0);cx.lineTo(-s*1.6,-s*.55+w);cx.lineTo(-s*1.6,s*.55+w);cx.fill();cx.fillStyle='#10201c';cx.beginPath();cx.arc(s*.55,-s*.1,Math.max(2,s*.1),0,7);cx.fill();cx.restore()})}
size();if(!still){const loop=t=>{if(cv.offsetParent){if(!W)size();draw(t)}requestAnimationFrame(loop)};requestAnimationFrame(loop)}
