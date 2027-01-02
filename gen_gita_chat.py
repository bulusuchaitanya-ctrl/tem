"""Builds gita-chat.js (offline Bhagavad Gita guide, no API needed) and injects it into every page."""
import json, glob, re
from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate
from gita_verses import V

data = []
for ref, dev, mean, keys in V:
    iast = transliterate(dev.replace('॥', '||').replace('।', '|'), sanscript.DEVANAGARI, sanscript.IAST)
    data.append({'r': ref, 'd': dev, 't': re.sub(r'\s*\|+', '', iast).strip(), 'm': mean, 'k': keys.split()})

js = r"""/* Gita Guide: answers devotee questions with verses of the Bhagavad Gita. Runs fully in the browser. */
(function(){
const V=__DATA__;
const AI_ENDPOINT='https://script.google.com/macros/s/AKfycbw3qXgGiF_A4AzB1KIf_TOPkxj7rJgfC9G9bpT5oBwUJ1YKWsj6Qjs5lVgw1Fp_N_9U/exec'; // Google Apps Script web app URL (see backend/SETUP.md). Empty = uses Claude where available, else quick verse mode.
const $=s=>document.querySelector(s);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const stem=w=>w.toLowerCase().replace(/[^a-z]/g,'').replace(/(ing|ed|es|s)$/,'');
const KEYS=V.map(v=>new Set(v.k.map(stem)));
const CRISIS=/(suicid|kill myself|end my life|self.?harm|hurt myself|want to die|no reason to live)/i;
const TEMPLE=[
 [/(timing|open|close|hours|aarti time|when.*(open|temple))/i,'Today\'s aarti and darshan times are on the home page.','index.html#today'],
 [/(book|puja|pooja|archana|abhishek|seva)/i,'You can book a puja, archana or seva online in three steps, and the temple office confirms the time with you.','book.html'],
 [/(donat|zelle|give|contribut)/i,'Thank you for wishing to give. One-time gifts are on the Donate section; yearly membership is the Pillar of Support.','index.html#give'],
 [/(pillar|monthly|yearly|membership)/i,'The Pillar of Support is a yearly membership that sustains daily worship.','pillar.html'],
 [/(event|festival|calendar|navodaya)/i,'All festivals and events for 2027 are on the Events page.','events.html'],
 [/(shloka|stotra|chant|mantra|chalisa)/i,'Shlokas and stotras for every deity are on the Shlokas page.','shlokas.html'],
 [/(address|where is|location|direction|parking)/i,'The temple is at 5725 State Bridge Rd, Suite 101, Johns Creek, GA 30022.','index.html#visit']
];
function pick(q,min){
  const words=q.split(/\s+/).map(stem).filter(w=>w.length>2);
  const sc=KEYS.map((k,i)=>[words.reduce((a,w)=>a+(k.has(w)?1:0),0),i]).filter(x=>x[0]>=min).sort((a,b)=>b[0]-a[0]);
  return sc.slice(0,2).map(x=>V[x[1]]);
}
function verseHTML(v){
  return `<div class="gv"><div class="gr">Bhagavad Gita ${v.r}</div><div class="gd" lang="sa">${esc(v.d).replace(/\n/g,'<br>')}</div><div class="gt">${esc(v.t).replace(/\n/g,'<br>')}</div><div class="gm">${esc(v.m)}</div></div>`;
}
function answer(q){
  if(CRISIS.test(q)) return `<p>I am truly sorry you are carrying this. You do not have to face it alone. Please call or text <b>988</b> (Suicide and Crisis Lifeline, US) now, or 911 if you are in danger. You can also call the temple and ask to speak with Pandit ji.</p>`;
  if(/^(hi|hello|namaste|hari om|jai shri krishna|radhe|hey)\b/i.test(q.trim())) return `<p>Jai Shri Krishna 🙏 Ask me anything that is on your mind: work, family, worry, grief, study, anger or faith. I will share what Krishna teaches in the Bhagavad Gita.</p>`;
  let out='',tq=false;
  for(const [re,msg,href] of TEMPLE){ if(re.test(q)){ out+=`<p>${esc(msg)} <a href="${href}">Open</a></p>`; tq=true; break; } }
  const vs=pick(q,tq?2:1);
  if(vs.length){
    out+=`<p>Krishna speaks to this in the Bhagavad Gita:</p>`+vs.map(verseHTML).join('');
    out+=`<p class="gn">Quick answer mode: the full AI guide is not reachable right now. For guidance on your own situation, please speak with Pandit ji at the temple.</p>`;
  } else if(!out){
    out=`<p>Here is a teaching Krishna gives for every situation:</p>`+verseHTML(V.find(v=>v.r==='2.47'))+`<p class="gn">Tell me a little more, for example "I am worried about my job" or "how do I control anger", and I will find the verse that speaks to it.</p>`;
  }
  return out;
}
const PROMPT=`You are the Gita Guide of Shri Kashi Vishwanath Ganesh Temple of Atlanta (5725 State Bridge Rd, Suite 101, Johns Creek, GA). You are a warm, wise assistant. You are NOT Lord Krishna and never speak as him; you share what Krishna teaches Arjuna in the Bhagavad Gita.
Answer the devotee's actual question directly and specifically first, in 2 to 4 warm sentences, then connect it to the one or two Bhagavad Gita verses that fit it best, explaining how each verse applies to their exact situation.
Rules: quote only real verses whose chapter and verse number you are certain of; give the Sanskrit in Devanagari exactly as in the standard text; never invent a verse. If the question is factual about Hinduism, the Gita or the temple, answer it accurately and still link one relevant verse. For medical, legal, financial or family-crisis decisions, give gentle general guidance and suggest a qualified professional or Pandit ji. If unsure about a temple detail (timings, prices), say the devotee can check the website or call the temple. Address the devotee by first name sometimes. Be respectful of all faiths. Seva: where it fits naturally (questions about purpose, gratitude, karma, service, giving, blessings or the temple), gently mention that donating to the temple is a form of seva (dana) that is deeply appreciated, and that it sustains daily worship; Gita 17.20 describes pure giving. Never pressure anyone. Keep the answer under 170 words, plus verses.`;
const FORMAT=`Reply ONLY with JSON: {"answer": "your answer text (plain text, paragraphs separated by blank lines)", "verses": [{"ref": "2.47", "sanskrit": "Devanagari text", "transliteration": "IAST", "meaning": "plain English meaning"}]} with 1 or 2 verses.`;
function render(o){
  const paras=String(o.answer||'').split(/\n\s*\n/).filter(Boolean).map(p=>'<p>'+esc(p).replace(/\n/g,'<br>')+'</p>').join('');
  const vs=(Array.isArray(o.verses)?o.verses:[]).slice(0,2).filter(v=>/^\d{1,2}\.\d{1,2}$/.test(String(v.ref||'').trim()));
  return paras+vs.map(v=>{const local=V.find(x=>x.r===String(v.ref).trim());
    return verseHTML(local||{r:String(v.ref).trim(),d:String(v.sanskrit||''),t:String(v.transliteration||''),m:String(v.meaning||'')});}).join('');
}
function parseJSON(t){t=String(t||'');const i=t.indexOf('{'),j=t.lastIndexOf('}');return JSON.parse(t.slice(i,j+1));}
function transcript(hist,who){return hist.slice(-8).map(m=>(m.role==='user'?(who||'Devotee'):'Guide')+': '+m.content).join('\n');}
async function viaEndpoint(q,hist,who,email){
  const r=await fetch(AI_ENDPOINT,{method:'POST',body:JSON.stringify({type:'ask',question:q,name:who,email:email||'',history:hist.slice(-8)})});
  if(!r.ok) throw new Error('ai');
  const j=await r.json(); if(j.error) throw new Error(j.error); return render(j);
}
let SAMPLE=undefined; // undefined = not checked yet, null = unavailable
function loadSample(){ try{ if(window.claude&&window.claude.use){ window.claude.use('sample').then(s=>{SAMPLE=s||null;},()=>{SAMPLE=null;}); } else SAMPLE=null; }catch(e){SAMPLE=null;} }
async function waitSample(ms){const t=Date.now();while(SAMPLE===undefined&&Date.now()-t<ms)await new Promise(r=>setTimeout(r,150));return SAMPLE||null;}
async function viaClaude(q,hist,who){
  const s=await waitSample(4000); if(!s) throw new Error('none');
  const input=`${PROMPT}\n\nDevotee's first name: ${who||'friend'}\n\nConversation so far:\n${transcript(hist.slice(0,-1),who)||'(none)'}\n\nNew question from the devotee: ${q}\n\n${FORMAT}`;
  try{ return render(await s.json(input,{cache:false})); }
  catch(e){ if(e&&e.code==='not_granted') SAMPLE=null; throw e; }
}
const css=`#gfab{position:fixed;right:18px;bottom:18px;z-index:60;display:flex;align-items:center;gap:8px;padding:12px 16px;border-radius:999px;border:1px solid var(--gold,#a8761c);background:var(--card,#fff);color:var(--ink,#1d1a1b);font:500 15px/1 Mukta,system-ui,sans-serif;box-shadow:0 6px 24px rgba(0,0,0,.18);cursor:pointer}
#gfab b{color:var(--gold,#a8761c);font-family:Marcellus,serif;font-weight:400}
#gbox{position:fixed;right:18px;bottom:76px;z-index:61;width:min(380px,calc(100vw - 24px));height:min(560px,calc(100vh - 110px));display:none;flex-direction:column;background:var(--card,#fff);color:var(--ink,#1d1a1b);border:1px solid var(--line,#e7e1d9);border-radius:16px;box-shadow:0 12px 40px rgba(0,0,0,.25);overflow:hidden;font-family:Mukta,system-ui,sans-serif}
#gbox.on{display:flex}
#gbox header{padding:12px 14px;border-bottom:1px solid var(--line,#e7e1d9);display:flex;justify-content:space-between;align-items:center;background:var(--goldbg,#f6ecd8)}
#gbox header h3{margin:0;font:400 18px Marcellus,serif}#gbox header small{display:block;color:var(--soft,#6a6264);font-size:12px}
#gbox header .gx{border:0;background:none;font-size:22px;color:var(--ink,#1d1a1b);cursor:pointer}
#glog{flex:1;overflow:auto;padding:12px;display:flex;flex-direction:column;gap:10px}
.gmsg{max-width:92%;padding:9px 12px;border-radius:12px;line-height:1.45;font-size:15px}.gmsg p{margin:0 0 6px}.gmsg p:last-child{margin:0}
.gmsg.u{align-self:flex-end;background:var(--gold,#a8761c);color:#fff}.gmsg.b{align-self:flex-start;background:var(--alt,#f7f4ef)}
.gmsg a{color:var(--mar,#7a1b2c)}
.gv{border-left:3px solid var(--gold,#a8761c);padding:6px 10px;margin:6px 0;background:var(--card,#fff);border-radius:6px}
.gr{font:400 13px Marcellus,serif;color:var(--gold,#a8761c);letter-spacing:.03em}.gd{font-size:16px;margin:4px 0}.gt{font-style:italic;font-size:13px;color:var(--soft,#6a6264)}.gm{margin-top:4px}
.gn{font-size:13px;color:var(--soft,#6a6264)}
#gchips{display:flex;gap:6px;flex-wrap:wrap;padding:0 12px 8px}#gchips button{border:1px solid var(--line,#e7e1d9);background:none;color:var(--ink,#1d1a1b);border-radius:999px;padding:4px 10px;font:13px Mukta,sans-serif;cursor:pointer}
#ggform{display:flex;gap:6px;padding:10px;border-top:1px solid var(--line,#e7e1d9)}#ggform input{flex:1;min-width:0;padding:9px 11px;border-radius:10px;border:1px solid var(--line,#e7e1d9);background:var(--bg,#fff);color:var(--ink,#1d1a1b);font:15px Mukta,sans-serif}
#ggform button{padding:0 14px;border-radius:10px;border:0;background:var(--gold,#a8761c);color:#fff;font:500 15px Mukta,sans-serif;cursor:pointer}
#gbox footer{font-size:11px;color:var(--soft,#6a6264);padding:0 12px 8px}
#gintake{padding:4px 12px 12px;display:flex;flex-direction:column;gap:8px}#gintake label{font-size:13px;color:var(--soft,#6a6264)}#gintake input[type=text],#gintake input[type=tel],#gintake input[type=email]{width:100%;box-sizing:border-box;padding:9px 11px;border-radius:10px;border:1px solid var(--line,#e7e1d9);background:var(--bg,#fff);color:var(--ink,#1d1a1b);font:15px Mukta,sans-serif}
#gintake .ck{display:flex;gap:8px;align-items:flex-start;font-size:13px;color:var(--ink,#1d1a1b)}#gintake .ck input{margin-top:3px}
#gintake button{padding:10px;border-radius:10px;border:0;background:var(--gold,#a8761c);color:#fff;font:500 15px Mukta,sans-serif;cursor:pointer}#gerr{color:var(--mar,#7a1b2c);font-size:13px;min-height:1em}
#gtyping{font-size:13px;color:var(--soft,#6a6264);padding:0 12px 6px;display:none}#gtyping.on{display:block}
#gbox header .gme{font-size:11px;border:1px solid var(--line,#e7e1d9);border-radius:999px;padding:2px 8px;margin-right:6px;background:none;color:var(--soft,#6a6264);cursor:pointer}
#gbox [hidden]{display:none!important}
@media print{#gfab,#gbox{display:none!important}}`;
const KEY='kv-gita-devotee';
const getMe=()=>{try{return JSON.parse(localStorage.getItem(KEY)||'null');}catch(e){return null;}};
const setMe=v=>{try{localStorage.setItem(KEY,JSON.stringify(v));}catch(e){}};
function sendLead(me){ if(!AI_ENDPOINT) return; try{ fetch(AI_ENDPOINT,{method:'POST',mode:'no-cors',body:JSON.stringify(Object.assign({type:'lead',page:location.pathname},me))}); }catch(e){} }
function init(){
  const st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
  loadSample();
  const fab=document.createElement('button');fab.id='gfab';fab.type='button';fab.setAttribute('aria-controls','gbox');fab.innerHTML='🪈 <b>Ask the Gita</b>';
  const box=document.createElement('section');box.id='gbox';box.setAttribute('aria-label','Gita Guide chat');
  box.innerHTML=`<header><div><h3>Gita Guide</h3><small>Krishna's Wisdom From the Bhagavad Gita</small></div><div><button type="button" class="gme" hidden>Edit My Details</button><button type="button" class="gx" aria-label="Close">×</button></div></header>
<div id="glog" aria-live="polite"></div>
<form id="gintake" novalidate>
 <label for="gn1">Your Name</label><input type="text" id="gn1" autocomplete="name" required>
 <label for="gp1">Phone Number</label><input type="tel" id="gp1" autocomplete="tel" placeholder="(470) 555-0123" required>
 <label for="ge1">Email</label><input type="email" id="ge1" autocomplete="email" required>
 <label class="ck"><input type="checkbox" id="gc1" checked> The temple may contact me about events, pujas and festivals.</label>
 <div id="gerr" role="alert"></div><button>Start Chatting</button>
 <small class="gn">Your details and questions go only to the temple office and are never shared.</small>
</form>
<div id="gchips" hidden><button>I Am Stressed About Work</button><button>How Do I Control Anger?</button><button>I Lost Someone I Love</button><button>How Do I Focus My Mind?</button></div>
<div id="gtyping">The Gita Guide is reflecting…</div>
<form id="ggform" hidden><input id="gq" autocomplete="off" placeholder="Ask Your Question…" aria-label="Your question" maxlength="600"><button>Ask</button></form>
<footer>An AI guide that shares verses from the Bhagavad Gita. It is not Lord Krishna and can make mistakes; please confirm important matters with Pandit ji.</footer>`;
  document.body.append(fab,box);
  const log=$('#glog'),hist=[],intake=$('#gintake'),chat=$('#ggform'),chips=$('#gchips'),edit=box.querySelector('.gme');
  const add=(cls,html)=>{const d=document.createElement('div');d.className='gmsg '+cls;d.innerHTML=html;log.appendChild(d);log.scrollTop=log.scrollHeight;return d;};
  const first=me=>String(me&&me.name||'').trim().split(/\s+/)[0];
  const startChat=(me,isNew)=>{intake.hidden=true;chat.hidden=false;chips.hidden=false;edit.hidden=false;log.innerHTML='';
    add('b',`<p>Jai Shri Krishna, ${esc(first(me))} 🙏 ${isNew?'Thank you. ':''}I am the temple's Gita Guide. Ask anything that is on your heart, and I will answer and connect it with Krishna's words in the Bhagavad Gita.</p>`);};
  const showIntake=()=>{const me=getMe()||{};$('#gn1').value=me.name||'';$('#gp1').value=me.phone||'';$('#ge1').value=me.email||'';
    intake.hidden=false;chat.hidden=true;chips.hidden=true;edit.hidden=true;log.innerHTML='';
    add('b','<p>Jai Shri Krishna 🙏 Welcome to the temple\'s Gita Guide. Before we begin, please share your name, phone number and email so the temple can stay in touch with you.</p>');};
  const me0=getMe(); me0?startChat(me0,false):showIntake();
  intake.onsubmit=e=>{e.preventDefault();
    const name=$('#gn1').value.trim(),phone=$('#gp1').value.trim(),email=$('#ge1').value.trim(),consent=$('#gc1').checked;
    const err=!(name.length>=2)?'Please enter your name.':(phone.replace(/\D/g,'').length<10?'Please enter a valid phone number (10 digits or more).':(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)?'Please enter a valid email address.':''));
    $('#gerr').textContent=err; if(err) return;
    const me={name,phone,email,consent,at:new Date().toISOString()}; setMe(me); sendLead(me); startChat(me,true); $('#gq').focus();};
  edit.onclick=showIntake;
  let busy=false,nAns=0;
  const ask=async q=>{q=q.trim();if(!q||busy)return;busy=true;chips.hidden=true;const me=getMe()||{};add('u',esc(q));hist.push({role:'user',content:q});
    $('#gtyping').classList.add('on');let html;
    if(CRISIS.test(q)) html=answer(q);
    else { try{ html=AI_ENDPOINT?await viaEndpoint(q,hist,first(me),me.email):await viaClaude(q,hist,first(me)); }
      catch(e){ try{ html=AI_ENDPOINT?await viaClaude(q,hist,first(me)):answer(q); }catch(e2){ html=answer(q); } } }
    nAns++; if(!CRISIS.test(q)&&(nAns===1||nAns%3===0)&&!/donat|seva|dana/i.test(html)) html+=`<p class="gn">🙏 Donating to the temple is also a form of seva, and it is deeply appreciated. <a href="index.html#give">Donate</a> or <a href="pillar.html">Become a Pillar of Support</a>.</p>`;
    $('#gtyping').classList.remove('on');const d=add('b',html);hist.push({role:'assistant',content:d.textContent.slice(0,1500)});busy=false;};
  fab.onclick=()=>{box.classList.toggle('on');if(box.classList.contains('on'))(chat.hidden?$('#gn1'):$('#gq')).focus();};
  box.querySelector('.gx').onclick=()=>box.classList.remove('on');
  chat.onsubmit=e=>{e.preventDefault();const i=$('#gq');ask(i.value);i.value='';};
  chips.onclick=e=>{if(e.target.tagName==='BUTTON')ask(e.target.textContent);};
  document.addEventListener('keydown',e=>{if(e.key==='Escape')box.classList.remove('on');});
}
document.readyState==='loading'?document.addEventListener('DOMContentLoaded',init):init();
})();
"""
open('gita-chat.js', 'w').write(js.replace('__DATA__', json.dumps(data, ensure_ascii=False)))

TAG = '<script src="gita-chat.js" defer></script>'
for f in glob.glob('*.html'):
    s = open(f).read()
    if TAG not in s:
        s = re.sub(r'</body>', TAG + '\n</body>', s, count=1)
        open(f, 'w').write(s)
print('gita chat:', len(data), 'verses')
