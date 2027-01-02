"""Builds book.html: the one booking link for pujas, archanas and seva sponsorships.
Bookings go to the temple's Google Apps Script backend, which saves them, adds them to the
temple calendar, emails the office and sends a WhatsApp alert (see backend/SETUP.md)."""
import re, json
src = open('events.html').read()
HEAD = src[:src.index('</header>') + len('</header>')]
HEAD = re.sub(r'<title>[^<]*</title>', '<title>Book a Puja or Archana · Shri Kashi Vishwanath Ganesh Temple of Atlanta</title>', HEAD, count=1)
HEAD = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="Online booking page of a Hindu temple in Atlanta: choose an archana, puja or seva, pick a date, and send the booking to the temple office in three steps.">', HEAD)
HEAD = HEAD.replace(' aria-current="page" style="color:var(--ink)"', '')
FOOT = src[src.index('<footer>'):src.index('</footer>') + len('</footer>')]
T0 = src[src.index('<script>\n{'):]
TAIL = T0[:T0.index('</script>') + 9]

idx = open('index.html').read()
m = re.search(r"const pujas=(\[.*?\]\]);", idx)
pujas = json.loads(m.group(1).replace("\\'", "’").replace("'", '"'))
api = re.search(r"const AI_ENDPOINT='([^']*)'", open('gen_gita_chat.py').read()).group(1)

POPULAR = ['Archana', 'Somvar Shiva Abhishekam', 'Rudrabhishek', 'Navagraha Shanti Puja', 'Shani Abhishekam', 'Satyanarayan Katha', 'Griha Pravesh', 'Vahan Puja']
ALL = [('Archana', 'For any deity, with sankalpam in your family’s name'), ('Somvar Shiva Abhishekam', 'Monday evenings, 7:00 PM')] + [(a, b) for a, b in pujas] + \
      [('Abhishekam: all deities, 1 week', 'Monthly seva'), ('Abhishekam: Pradosham', 'Monthly seva'), ('Abhishekam: Sankatahara Chaturthi', 'Monthly seva'),
       ('Homam: all in a month', 'Monthly seva'), ('Homam: Maha Ganapati', 'Monthly seva'), ('Homam: Navagraha', 'Monthly seva'),
       ('Agama Nitya Seva', 'Monthly seva'), ('Annadanam Seva', 'Monthly seva')]
D = dict(ALL)
NOSLOT = {'Archana', 'Somvar Shiva Abhishekam'} | {n for n, d in ALL if d == 'Monthly seva'}
card = lambda n, d, more=False: f'<button type="button" class="pc{" more" if more else ""}" data-p="{n}" data-s="{0 if n in NOSLOT else 1}"><b>{n}</b><small>{d}</small></button>'
opts = ''.join(card(n, D.get(n, '')) for n in POPULAR if n in D) + ''.join(card(n, d, True) for n, d in ALL if n not in POPULAR)

BODY = '''
<style>
.bhero{background:#5e0b10;color:#fff3dc;text-align:center;padding:clamp(34px,5vw,60px) max(5vw,16px)}
.bhero small{display:block;font:600 15px Mukta;letter-spacing:.12em;text-transform:uppercase;color:#f0c97a}
.bhero h1{color:#fff;font-size:clamp(34px,5vw,54px);margin:8px 0 10px}.bhero p{color:#f6dfb3;font-size:19px;margin:0 auto;max-width:640px}
.bk{max-width:860px;margin:0 auto;display:grid;gap:24px}
.bs{position:relative;padding:28px 22px 22px;border:1px solid var(--line);border-radius:16px;background:var(--card)}
.bs h2{font-size:22px;margin:0 0 14px;display:flex;justify-content:space-between;gap:10px;align-items:baseline}
.bs h2 button{display:none;font:600 15px Mukta;color:var(--gold);background:none;border:0;cursor:pointer;text-decoration:underline}
.bs.off{opacity:.45;pointer-events:none}.bs.done .body{display:none}.bs .pick{display:none;font-size:18px;margin:0}.bs.done .pick{display:block}
.bn{position:absolute;top:-16px;left:20px;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:var(--gold);color:#2a0a0c;font:700 18px Mukta}
.bs.done h2 button{display:inline}
.bs.done .bn{background:#3f8f4e;color:#fff}
.pg{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,190px),1fr));gap:10px}
.pc{display:grid;gap:2px;text-align:left;padding:14px;border-radius:12px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font:inherit;cursor:pointer;min-height:76px}
.pc b{font:400 18px Marcellus,serif}.pc small{font-size:13.5px;color:var(--soft);line-height:1.35}
.pc:hover,.dc:hover{border-color:var(--gold)}.pc.more{display:none}.pg.all .pc.more{display:grid}
.mbtn{margin-top:12px;font:600 15px Mukta;color:var(--gold);background:none;border:0;cursor:pointer;text-decoration:underline}
.dg{display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:8px}
.dc{display:grid;place-items:center;gap:0;padding:10px 6px;border-radius:12px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font:inherit;cursor:pointer}
.dc small{font-size:13px;color:var(--soft);text-transform:uppercase;letter-spacing:.06em}.dc b{font:400 26px Marcellus,serif;line-height:1.1}.dc em{font-style:normal;font-size:12px;color:var(--gold);min-height:15px}
.dc.on{border-color:var(--gold);background:var(--goldbg);box-shadow:0 0 0 1px var(--gold)}.dc.full{opacity:.45;cursor:not-allowed}.dc.full em{color:var(--soft)}
.slh{margin:18px 0 8px;font-size:15px;color:var(--soft)}.sg{display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:8px}
.sl{font:600 17px Mukta;min-height:52px;border-radius:10px;border:1px solid var(--gold);background:var(--bg);color:var(--ink);cursor:pointer}.sl:hover{background:var(--goldbg)}
.sl[disabled]{border-color:var(--line);color:var(--soft);text-decoration:line-through;cursor:not-allowed;background:transparent}
.nx{display:none;margin:0 0 16px}.nx p{margin:0 0 8px;font-size:15px;color:var(--soft)}.nx div{display:flex;flex-wrap:wrap;gap:8px}
.nxb{font:600 16px Mukta;padding:10px 16px;border-radius:999px;border:1px solid var(--gold);background:var(--goldbg);color:var(--ink);cursor:pointer}
.avn{margin:12px 0 0;font-size:14px;color:var(--soft)}
.opt{display:flex;flex-wrap:wrap;gap:16px;align-items:center;margin-top:14px;font-size:15px;color:var(--soft)}
.opt select,.opt input{font:inherit;font-size:15px;color:var(--ink);background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:6px 8px;min-height:40px}
.bk label{display:grid;gap:6px;font-size:15px;color:var(--soft)}
.bk .f2 input{font:inherit;font-size:17px;color:var(--ink);background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:12px;min-height:50px;width:100%;box-sizing:border-box}
.two{display:grid;grid-template-columns:1fr 1fr;gap:12px}@media(max-width:560px){.two{grid-template-columns:1fr}}
.sumb{padding:14px 16px;border-radius:12px;background:var(--goldbg);font:400 20px Marcellus,serif;margin:0 0 14px}
details.xtra{margin-top:10px;font-size:15px;color:var(--soft)}details.xtra summary{cursor:pointer;color:var(--gold);font-weight:600}
.bsend{width:100%;min-height:58px;font-size:18px;justify-content:center;margin-top:14px}
.bmsg{display:none;padding:14px;border-radius:12px;background:var(--goldbg);font-size:16px;margin-top:12px}
.hp{position:absolute;left:-9999px}
.bdone{display:none;text-align:center;padding:34px 22px;border:1px solid var(--gold);border-radius:16px;background:var(--goldbg)}
.bdone h2{margin:0 0 8px}.bdone .ref{font:400 26px Marcellus,serif;color:var(--gold)}
</style>
<main id="top">
<section class="bhero"><small>पूजा बुकिंग · Book a Pooja</small><h1>Book a Pooja in 3 Taps</h1><p>Choose the pooja, pick an open time, confirm. You see which times are still available.</p></section>
<section class="band"><div class="wrap">
 <form class="bk" id="bform" novalidate>
  <div class="bs" id="s1"><span class="bn">1</span><h2>Choose a Pooja <button type="button" data-edit="1">Change</button></h2><p class="pick" id="p1"></p>
   <div class="body"><div class="pg" id="pg">__OPTS__</div><button type="button" class="mbtn" id="more">See all poojas and sevas</button></div></div>
  <div class="bs off" id="s2"><span class="bn">2</span><h2><span id="s2t">Choose a Day and Time</span> <button type="button" data-edit="2">Change</button></h2><p class="pick" id="p2"></p>
   <div class="body"><div class="nx" id="nx"></div><div class="dg" id="dg"></div>
    <div id="slotw"><p class="slh" id="slh"></p><div class="sg" id="sg"></div></div>
    <p class="avn" id="avn"></p>
    <div class="opt"><label style="display:flex;gap:8px;align-items:center">Where <select id="b-where"><option>At the temple</option><option>At my home</option></select></label>
     <button type="button" class="mbtn" id="share" style="margin:0">Share this booking page</button></div></div></div>
  <div class="bs off" id="s3"><span class="bn">3</span><h2>Confirm</h2>
   <div class="body"><p class="sumb" id="sum"></p>
    <div class="two f2"><label>Your name<input id="b-name" autocomplete="name"></label><label>Phone<input id="b-phone" type="tel" autocomplete="tel"></label></div>
    <details class="xtra"><summary>Add email or gotram (optional)</summary><div class="two f2" style="margin-top:10px"><label>Email<input id="b-email" type="email" autocomplete="email"></label><label>Gotram<input id="b-gotra"></label></div></details>
    <label class="hp" aria-hidden="true">Leave empty<input id="b-hp" tabindex="-1" autocomplete="off"></label>
    <button class="btn g bsend" type="submit" id="b-send">Confirm Booking</button>
    <div class="bmsg" id="b-msg" role="status"></div></div></div>
 </form>
 <div class="bdone" id="b-done" role="status"><h2>Booking Received 🙏</h2><p class="ref" id="b-ref"></p><p id="b-sum"></p><p class="note" style="margin:10px 0 0">The temple office has your booking. Pandit ji will call you to confirm. Dakshina can be offered at the temple or on our <a href="index.html#give">Donate</a> section.</p><p style="margin-top:16px"><a class="btn o" href="book.html">Book Another Pooja</a></p></div>
</div></section>
</main>
<script>
{
const API='__API__',OFFICE='skvgtausa@gmail.com',KEY='kv-gita-devotee';
const $=s=>document.querySelector(s),st={p:'',d:''};
const me=(()=>{try{return JSON.parse(localStorage.getItem(KEY)||'null')||{}}catch(e){return{}}})();
if(me.name)$('#b-name').value=me.name;if(me.phone)$('#b-phone').value=me.phone;if(me.email)$('#b-email').value=me.email;if(me.gotra)$('#b-gotra').value=me.gotra;
const ymd=x=>`${x.getFullYear()}-${String(x.getMonth()+1).padStart(2,'0')}-${String(x.getDate()).padStart(2,'0')}`;
const nice=s=>new Date(s+'T12:00').toLocaleDateString('en-US',{weekday:'long',month:'long',day:'numeric'});
const sumT=()=>{$('#sum').textContent=`${st.p} · ${nice(st.d)}${st.h?' · '+t12(st.h):''} · ${$('#b-where').value}`};
const step=n=>{[1,2,3].forEach(i=>{const e=$('#s'+i);e.classList.toggle('off',i>n);e.classList.toggle('done',i<n)});if(n>1)$('#s'+n).scrollIntoView({behavior:'smooth',block:'center'});
 if(n===3){sumT();if(!$('#b-name').value)setTimeout(()=>$('#b-name').focus({preventScroll:true}),400)}};
const SLOTS_DEFAULT=['09:00','10:30','12:00','16:00','17:30','19:00'];let AV=null,avTried=false,selDay='';
const t12=h=>{const[H,M]=h.split(':').map(Number);return`${H%12||12}:${String(M).padStart(2,'0')} ${H<12?'AM':'PM'}`};
const loadAv=async()=>{if(avTried)return;avTried=true;try{if(!API)throw 0;const r=await fetch(API+'?action=availability');const j=await r.json();if(j&&j.days)AV=j}catch(_){AV=null}};
const dayInfo=d=>{const slots=(AV&&AV.slots)||SLOTS_DEFAULT;if(!AV){return{closed:false,slots:slots.map(h=>({h,open:!(d===ymd(new Date())&&+h.slice(0,2)<=new Date().getHours()+1)}))}}
 const x=AV.days[d]||{};if(x.closed)return{closed:true,slots:[]};return{closed:false,slots:slots.map(h=>({h,open:x[h]!=='full'}))}};
const nextOpen=(n=4)=>{const t=new Date(),out=[];for(let i=0;i<14&&out.length<n;i++){const x=new Date(t.getFullYear(),t.getMonth(),t.getDate()+i),d=ymd(x),inf=dayInfo(d);if(inf.closed)continue;for(const s of inf.slots){if(s.open){out.push([d,s.h]);if(out.length>=n)break}}}return out};
const short=d=>new Date(d+'T12:00').toLocaleDateString('en-US',{weekday:'short',month:'short',day:'numeric'});
const drawNext=(label)=>{const nx=$('#nx'),L=needSlot()?nextOpen():[];if(!L.length){nx.style.display='none';return}
 nx.style.display='block';nx.innerHTML=`<p>${label||'Next available times'}</p><div>${L.map(([d,h])=>`<button type="button" class="nxb" data-d="${d}" data-h="${h}">${short(d)} · ${t12(h)}</button>`).join('')}</div>`};
const needSlot=()=>{const b=[...document.querySelectorAll('.pc')].find(x=>x.dataset.p===st.p);return !b||b.dataset.s==='1'};
const drawDays=()=>{const t=new Date(),out=[];let first='';for(let i=0;i<14;i++){const x=new Date(t.getFullYear(),t.getMonth(),t.getDate()+i),d=ymd(x);
 const inf=dayInfo(d),open=inf.slots.filter(s=>s.open).length,full=needSlot()?(inf.closed||!open):!!inf.closed;if(!full&&!first)first=d;
 const tag=full?(inf.closed?'Closed':'Full'):needSlot()?`${open} open`:(i===0?'Today':i===1?'Tomorrow':(st.p.startsWith('Somvar')&&x.getDay()===1?'Monday':''));
 out.push(`<button type="button" class="dc${full?' full':''}" data-d="${d}" ${full?'disabled':''}><small>${x.toLocaleDateString('en-US',{weekday:'short'})}</small><b>${x.getDate()}</b><small>${x.toLocaleDateString('en-US',{month:'short'})}</small><em>${tag}</em></button>`)}
 $('#dg').innerHTML=out.join('');$('#s2t').textContent=needSlot()?'Choose a Day and Time':'Choose a Day';
 $('#slotw').style.display=needSlot()?'block':'none';
 $('#avn').textContent=AV?`Live availability${AV.updated?' · updated '+new Date(AV.updated).toLocaleTimeString('en-US',{hour:'numeric',minute:'2-digit'}):''}. Booked times are crossed out.`:'Pandit ji confirms the exact time with you by phone.';
 drawNext();
 if(needSlot())showSlots(selDay&&!document.querySelector(`.dc[data-d="${selDay}"].full`)?selDay:first)};
const showSlots=d=>{selDay=d;document.querySelectorAll('.dc').forEach(b=>b.classList.toggle('on',b.dataset.d===d));if(!d){$('#slh').textContent='No open times in the next two weeks. Please call the temple.';$('#sg').innerHTML='';return}
 const inf=dayInfo(d);$('#slh').textContent='Open times on '+nice(d);
 $('#sg').innerHTML=inf.slots.map(s=>`<button type="button" class="sl" data-h="${s.h}" ${s.open?'':'disabled aria-label="'+t12(s.h)+' booked"'}>${t12(s.h)}</button>`).join('')};
const choose=async p=>{st.p=p;$('#p1').textContent=p;step(2);$('#dg').innerHTML='<p class="avn">Checking availability…</p>';await loadAv();drawDays()};
$('#pg').addEventListener('click',e=>{const b=e.target.closest('.pc');if(b)choose(b.dataset.p)});
$('#more').addEventListener('click',e=>{$('#pg').classList.add('all');e.currentTarget.remove()});
const pick=(d,h)=>{st.d=d;st.h=h||'';$('#p2').textContent=nice(d)+(h?' · '+t12(h):'')+' · '+$('#b-where').value;step(3)};
$('#dg').addEventListener('click',e=>{const b=e.target.closest('.dc');if(!b||b.disabled)return;if(needSlot())showSlots(b.dataset.d);else pick(b.dataset.d)});
$('#nx').addEventListener('click',e=>{const b=e.target.closest('.nxb');if(b){selDay=b.dataset.d;pick(b.dataset.d,b.dataset.h)}});
$('#sg').addEventListener('click',e=>{const b=e.target.closest('.sl');if(b&&!b.disabled)pick(selDay,b.dataset.h)});
$('#share').addEventListener('click',async()=>{const u=location.origin&&location.origin!=='null'?location.origin+location.pathname:'https://skvgtausa.org/book.html',t='Book a pooja at Shri Kashi Vishwanath Ganesh Temple of Atlanta';
 try{if(navigator.share){await navigator.share({title:t,url:u});return}await navigator.clipboard.writeText(u);$('#share').textContent='Link copied'}catch(_){window.open('https://wa.me/?text='+encodeURIComponent(t+': '+u),'_blank','noopener')}});
$('#b-where').addEventListener('change',()=>{if(st.d){$('#p2').textContent=nice(st.d)+(st.h?' · '+t12(st.h):'')+' · '+$('#b-where').value;sumT()}});
document.querySelectorAll('[data-edit]').forEach(b=>b.addEventListener('click',()=>step(+b.dataset.edit)));
const q=new URLSearchParams(location.search).get('for');
if(q){const b=[...document.querySelectorAll('.pc')].find(x=>x.dataset.p.toLowerCase()===q.toLowerCase());if(b)choose(b.dataset.p)}
const msg=t=>{const m=$('#b-msg');m.style.display='block';m.innerHTML=t};
$('#bform').addEventListener('submit',async e=>{e.preventDefault();
 const v={type:'booking',what:st.p,date:st.d,time:st.h||'',where:$('#b-where').value,name:$('#b-name').value.trim(),phone:$('#b-phone').value.trim(),email:$('#b-email').value.trim(),gotra:$('#b-gotra').value.trim(),hp:$('#b-hp').value,page:location.pathname};
 const miss=[];if(!v.name)miss.push('your name');if(v.phone.replace(/\\D/g,'').length<7)miss.push('a phone number');
 if(miss.length){msg('Please add '+miss.join(' and ')+'.');return}
 try{localStorage.setItem(KEY,JSON.stringify(Object.assign({},me,{name:v.name,phone:v.phone,email:v.email||me.email||'',gotra:v.gotra})))}catch(_){}
 const btn=$('#b-send');btn.disabled=true;btn.textContent='Sending…';let ref='';
 try{if(!API)throw 0;const r=await fetch(API,{method:'POST',body:JSON.stringify(v)});const j=await r.json();
  if(j.error==='taken'){btn.disabled=false;btn.textContent='Confirm Booking';avTried=false;await loadAv();step(2);drawDays();drawNext('That time was just booked. These times are still open:');return}
  if(!j.ok)throw 0;ref=j.ref||''}
 catch(_){btn.disabled=false;btn.textContent='Confirm Booking';
  const pad=n=>String(n).padStart(2,'0'),D8=v.date.replace(/-/g,'');let dates;
  if(v.time){const s=new Date(v.date+'T'+v.time),e2=new Date(s.getTime()+90*60000),f=x=>`${x.getFullYear()}${pad(x.getMonth()+1)}${pad(x.getDate())}T${pad(x.getHours())}${pad(x.getMinutes())}00`;dates=f(s)+'/'+f(e2)}
  else{const nx=new Date(v.date+'T12:00');nx.setDate(nx.getDate()+1);dates=D8+'/'+`${nx.getFullYear()}${pad(nx.getMonth()+1)}${pad(nx.getDate())}`}
  const det=`${v.what}\nName: ${v.name}\nPhone: ${v.phone}\nEmail: ${v.email||'-'}\nGotram: ${v.gotra||'-'}\nWhere: ${v.where}`;
  const gc='https://calendar.google.com/calendar/render?action=TEMPLATE&text='+encodeURIComponent('🪔 '+v.what+' · '+v.name+' · '+v.phone)+'&dates='+dates+'&ctz=America/New_York&details='+encodeURIComponent(det)+'&location='+encodeURIComponent(v.where==='At the temple'?'5725 State Bridge Rd, Suite 101, Johns Creek, GA 30022':'Devotee home')+'&add='+encodeURIComponent(OFFICE);
  msg('We could not reach the booking system just now. Tap below to put the booking on the temple calendar instead: Google Calendar opens with the temple invited, then tap <b>Save</b>.<br><a class="btn g" style="margin-top:10px" target="_blank" rel="noopener" href="'+gc+'">Add to Temple Calendar</a> <a class="btn o" style="margin-top:10px" href="mailto:'+OFFICE+'?subject='+encodeURIComponent('Booking: '+v.what+' on '+v.date)+'&body='+encodeURIComponent(det)+'">Or email it</a>');return}
 $('#bform').style.display='none';const D=$('#b-done');D.style.display='block';
 $('#b-ref').textContent=ref?'Booking '+ref:'';$('#b-sum').textContent=`${v.what} · ${nice(v.date)}${v.time?' · '+t12(v.time):''} · ${v.where}`;D.scrollIntoView({behavior:'smooth',block:'center'});
});
}
</script>
'''
out = HEAD + BODY.replace('__OPTS__', opts).replace('__API__', api) + FOOT + TAIL + '\n</body>\n</html>\n'
open('book.html', 'w').write(out)
print('book.html', len(pujas) + 8, 'options')
