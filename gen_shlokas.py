import re, html, json
from shlokas_data import groups, OCCASIONS, TYPES, BASE
from shloka_texts import T
slug_of=lambda u: u.rsplit('/',1)[1][:-4]

src = open('events.html').read()
HEAD = src[:src.index('</header>') + len('</header>')]
HEAD = re.sub(r'<title>[^<]*</title>', '<title>Shlokas and stotras · Shri Kashi Vishwanath Ganesh Temple of Atlanta</title>', HEAD)
HEAD = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="Shlokas, stotras and mantras for each deity of a Hindu temple in Atlanta: Shiva, Ganesha, Venkateswara, Vishnu, Krishna, Hanuman, Lalitha, Durga, Muruga, Navagraha and Dakshinamurthy, plus prayers for every occasion and by type, each linking to the full text with meaning.">', HEAD)
FOOT = src[src.index('<footer>'):src.index('</footer>') + len('</footer>')]
T0 = src[src.index('<script>\n{'):]
TAIL = T0[:T0.index('</script>') + 9]

G = groups()
ORDER = ['shiva', 'ganesh', 'balaji', 'vishnu', 'krishna', 'hanuman', 'lalita', 'durga', 'kartikeya', 'navagraha', 'dakshinamurti']
DV = {'shiva': 'शिव', 'ganesh': 'गणेश', 'balaji': 'वेंकटेश्वर', 'vishnu': 'विष्णु', 'krishna': 'कृष्ण', 'hanuman': 'हनुमान', 'lalita': 'ललिता',
      'durga': 'दुर्गा', 'kartikeya': 'मुरुगन', 'navagraha': 'नवग्रह', 'dakshinamurti': 'दक्षिणामूर्ति'}

tabs = ''.join(f'<button role="tab" id="t-{k}" aria-controls="p-{k}" data-k="{k}" aria-selected="false">{G[k]["label"]}<span>{len(G[k]["items"])}</span></button>' for k in ORDER)
panels = ''
for k in ORDER:
    g = G[k]
    have = [(t, slug_of(u)) for t, u in g['items'] if slug_of(u) in T]
    fset = [t for t in g['featured'] if slug_of(dict(g['items'])[t]) in T]
    feat_items = [(t, slug_of(dict(g['items'])[t])) for t in fset] + [x for x in have if x[0] not in fset]
    feat = ''.join(f'<a class="fe" href="shloka.html#{s}">{html.escape(t)}</a>' for t, s in feat_items[:12])
    allx = ''.join((f'<li><a href="shloka.html#{slug_of(u)}">{html.escape(t)}</a></li>' if slug_of(u) in T else f'<li class="soon"><span>{html.escape(t)}</span><em>coming soon</em></li>') for t, u in g['items'])
    panels += f'''<section class="pn" role="tabpanel" id="p-{k}" aria-labelledby="t-{k}" hidden>
 <div class="ph"><div><span class="k">{DV[k]}</span><h2>{g["label"]} shlokas</h2><p class="note" style="margin:4px 0 0">{len(have)} of {len(g["items"])} on our site now, each with the original text, transliteration and meaning. More are being added.</p></div><a class="btn o" href="{g["page"]}">About {g["deity"]} →</a></div>
 {('<h3>Read and chant</h3><div class="fes">' + feat + '</div>') if feat else '<p class="note">Texts for this deity are being added.</p>'}
 <h3>All {g["label"]} shlokas</h3><ul class="sl">{allx}</ul>
</section>'''

OCC = [('Daily prayers','From waking to sleep',['karpura-gauram','shuklambaradharam','kausalya-supraja','kayena-vacha','mangalam-bhagavan-vishnu']),
 ('Health and protection','For healing and safety',['tryambakam-yajamahe','roga-nivarana-achyutananta','dhanvanthari-mantra','shulena-pahi-no-devi','buddhirbalam-yashodhairyam']),
 ('Work and success','For work, livelihood and success',['vakrathunda-mahakaya','karya-siddhi-hanuman-mantra','sriyah-kanthaya-kalyana-nidhaye']),
 ('Study','For students and learning',['nidhaye-sarvavidyanam','hari-sri-ganapataye-namah','gananamtva-ganapatim','buddhirbalam-yashodhairyam']),
 ('Home and family','For a happy home and marriage',['sarva-mangala-mangalye','vagarthaviva-sampruktau','katyayani-mantra']),
 ('For children','Simple verses for little ones',['mooshika-vahana','kararavindena-padaravindam','manojavam-maruthathulyavegam']),
 ('Mind and heart','For peace, courage and forgiveness',['tvameva-matha-cha','karacharana-kritham','apavitra-pavitro']),
 ('The spiritual path','For seekers',['om-namah-pranavarthaya','mauna-vyakhya','om-namah-shivaya','om-namo-bhagavate-vasudevaya'])]
TITLE = {slug_of(u): t for g in G.values() for t, u in g['items']}
occ = ''.join(f'<div class="oc"><b>{n}</b><span>{d}</span><div class="ocl">' + ''.join(f'<a href="shloka.html#{x}">{html.escape(TITLE[x])}</a>' for x in xs if x in T) + '</div></div>' for n, d, xs in OCC)

INDEX = json.dumps([[t, 'shloka.html#'+slug_of(u), G[k]['label'], k] for k in ORDER for t, u in G[k]['items'] if slug_of(u) in T])

BODY = '''
<style>
.shero{padding:clamp(40px,6vw,80px) max(5vw,16px) clamp(20px,3vw,32px)}
.shero h1{font-size:clamp(36px,4.6vw,56px)}
.ssearch{display:flex;gap:10px;margin-top:22px;max-width:560px}
.ssearch input{flex:1;min-height:48px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);font:17px Mukta;padding:0 20px}
.sres{list-style:none;margin:14px 0 0;padding:0;max-width:760px}
.sres li{display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-bottom:1px solid var(--line)}
.sres a{color:var(--ink);font-weight:600;text-decoration:none}.sres span{color:var(--soft);font-size:14px;white-space:nowrap}
.tabs{display:flex;gap:6px;overflow-x:auto;padding:4px 2px 12px;scrollbar-width:thin;max-width:100%;box-sizing:border-box}
#bydeity .wrap{min-width:0;overflow:hidden}
.tabs button{flex:none;display:flex;align-items:center;gap:8px;min-height:44px;padding:0 16px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--soft);font:600 15px Mukta;cursor:pointer}
.tabs button span{font-size:12px;padding:1px 7px;border-radius:999px;background:var(--alt)}
.tabs button[aria-selected=true]{background:var(--ink);border-color:var(--ink);color:var(--bg)}
.tabs button[aria-selected=true] span{background:rgba(255,255,255,.18)}
.pn{padding-top:18px}
.ph{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;flex-wrap:wrap;margin-bottom:8px}
.pn h3{font-size:19px;margin:26px 0 10px}
.fes{display:flex;flex-wrap:wrap;gap:8px}
.fe{padding:9px 16px;border-radius:999px;border:1px solid var(--gold);background:var(--goldbg);color:var(--ink);text-decoration:none;font-weight:600;font-size:15px}
.sl{list-style:none;margin:0;padding:0;columns:3 230px;column-gap:28px}
.sl li{break-inside:avoid;border-bottom:1px dashed var(--line)}
.sl a{display:block;padding:8px 0;color:var(--ink);text-decoration:none;font-size:16px}
.sl a:hover,.fe:hover{color:var(--gold)}
.sl .soon{display:flex;justify-content:space-between;gap:8px;padding:8px 0;color:var(--soft);font-size:16px}.sl .soon em{font-style:normal;font-size:12px;opacity:.7;white-space:nowrap}
.ocs,.tys{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,230px),1fr));gap:12px;margin-top:18px}
.oc,.ty{display:grid;gap:3px;padding:16px 18px;border-radius:12px;border:1px solid var(--line);background:var(--card);text-decoration:none;color:var(--ink)}
.ocl{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.ocl a{font-size:14px;padding:4px 10px;border-radius:999px;border:1px solid var(--line);text-decoration:none;color:var(--ink)}.ocl a:hover{border-color:var(--gold);color:var(--gold)}
.oc b,.ty b{font:400 19px Marcellus,serif}.oc span,.ty span{color:var(--soft);font-size:14px}.ty em{font-style:normal;color:var(--gold);font-size:13px;font-weight:700}
.oc:hover,.ty:hover{border-color:var(--gold)}
</style>
<section class="shero">
 <div class="wrap">
  <span class="k">श्लोक एवं स्तोत्र · Shlokas</span>
  <h1>Shlokas and stotras</h1>
  <p class="lead">Prayers for every deity of the temple, and for every occasion of life. Chant them at home, or come to the temple and chant them before the deity. Each shloka has the original text, a transliteration and its meaning.</p>
  <form class="ssearch" id="sf" role="search" onsubmit="return false"><input id="sq" type="search" placeholder="Search shlokas, e.g. Lingashtakam" aria-label="Search shlokas"></form>
  <ul class="sres" id="sres" aria-live="polite"></ul>
 </div>
</section>
<section class="band" style="padding-top:8px" id="bydeity">
 <div class="wrap">
  <h2>By deity</h2>
  <div class="tabs" role="tablist" aria-label="Deity">''' + tabs + '''</div>
  ''' + panels + '''
 </div>
</section>
<section class="band alt" id="occasions">
 <div class="wrap">
  <h2>Shlokas and prayers for every occasion</h2>
  <p class="lead">Verses for daily life, from waking to sleep and everything in between. Come to the temple and chant them together.</p>
  <div class="ocs">''' + occ + '''</div>
 </div>
</section>

'''
JS = '''
<script>
{
const $=s=>document.querySelector(s);
const IDX=''' + INDEX + ''';
const esc=t=>String(t).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const show=k=>{document.querySelectorAll('.tabs button').forEach(b=>b.setAttribute('aria-selected',b.dataset.k===k));document.querySelectorAll('.pn').forEach(p=>p.hidden=p.id!=='p-'+k);try{history.replaceState(null,'','#'+k)}catch(e){}};
document.querySelector('.tabs').addEventListener('click',e=>{const b=e.target.closest('button');if(b)show(b.dataset.k)});
const keys=[...document.querySelectorAll('.tabs button')].map(b=>b.dataset.k);
const h=location.hash.slice(1);show(keys.includes(h)?h:'shiva');
if(keys.includes(h))setTimeout(()=>{const t=document.getElementById('bydeity');if(t)t.scrollIntoView()},50);
$('#sq').addEventListener('input',()=>{const q=$('#sq').value.trim().toLowerCase();if(q.length<2){$('#sres').innerHTML='';return}
 const seen=new Set();const r=IDX.filter(([t,u])=>t.toLowerCase().includes(q)&&!seen.has(u)&&seen.add(u)).slice(0,20);
 $('#sres').innerHTML=r.length?r.map(([t,u,g])=>`<li><a href="${esc(u)}">${esc(t)}</a><span>${esc(g)}</span></li>`).join(''):'<li><span>No shloka matches. Try another spelling.</span></li>'});
}
</script>
'''
open('shlokas.html', 'w').write(HEAD + BODY + FOOT + TAIL + JS + '\n</body>\n</html>')
print('ok', sum(len(G[k]['items']) for k in ORDER))
