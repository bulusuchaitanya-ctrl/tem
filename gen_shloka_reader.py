import re, html, json
from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate
from shlokas_data import groups
from shloka_texts import T, TITLES_LANG

src = open('events.html').read()
HEAD = src[:src.index('</header>') + len('</header>')]
HEAD = re.sub(r'<title>[^<]*</title>', '<title>Shloka · Shri Kashi Vishwanath Ganesh Temple of Atlanta</title>', HEAD)
HEAD = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="Read and chant Hindu shlokas and stotras: original Devanagari text, transliteration and meaning, for Shiva, Ganesha, Vishnu, Krishna, Hanuman, the Divine Mother, Navagraha and Dakshinamurthy, from a temple in Atlanta.">', HEAD)
FOOT = src[src.index('<footer>'):src.index('</footer>') + len('</footer>')]
T0 = src[src.index('<script>\n{'):]
TAIL = T0[:T0.index('</script>') + 9]

G = groups()
slug_of = lambda u: u.rsplit('/', 1)[1][:-4]
ORDER = ['shiva', 'ganesh', 'balaji', 'vishnu', 'krishna', 'hanuman', 'lalita', 'durga', 'kartikeya', 'navagraha', 'dakshinamurti']

VOW = set('aāiīuūṛṝḷeoṃḥ')
def hindi_schwa(word):
    # drop the final inherent 'a' of Hindi words: caraṇa -> caraṇ (keep short words like 'na')
    if len(word) > 2 and word.endswith('a') and word[-2] not in VOW and word[-2:] not in ('ya',):
        return word[:-1]
    return word

def translit(text, lang):
    out = []
    for line in text.split('\n'):
        t = transliterate(line, sanscript.DEVANAGARI, sanscript.IAST)
        t = t.replace('~', 'ṃ').replace('||', ' ‖').replace('|', ' |').replace('  ', ' ').replace('‖ |', '‖')
        if lang == 'hi':
            t = ' '.join('-'.join(hindi_schwa(p) for p in w.split('-')) for w in t.split(' '))
        out.append(t)
    return '\n'.join(out)

DATA = {}
for k in ORDER:
    g = G[k]
    seq = [slug_of(u) for t, u in g['items'] if slug_of(u) in T]
    for t, u in g['items']:
        s = slug_of(u)
        if s in T and s not in DATA:
            d = T[s]
            i = seq.index(s)
            DATA[s] = dict(title=t, group=g['label'], gk=k, page=g['page'], deity=g['deity'], lang=TITLES_LANG[d['lang']],
                           text=d['text'], tr=translit(d['text'], d['lang']), meaning=d['meaning'],
                           prev=seq[i - 1] if i > 0 else None, next=seq[i + 1] if i + 1 < len(seq) else None)
for s, d in DATA.items():
    for n in ('prev', 'next'):
        if d[n]: d[n] = [d[n], DATA.get(d[n], {}).get('title') or next(t for g in G.values() for t, u in g['items'] if slug_of(u) == d[n])]

BODY = '''
<style>
.rd{padding:clamp(32px,5vw,64px) max(5vw,16px)}
.rd .wrap{max-width:860px}
.crumb{font-size:15px;color:var(--soft)}.crumb a{color:var(--gold);text-decoration:none}
.rd h1{font-size:clamp(32px,4.4vw,50px);margin:8px 0 6px}
.tagl{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:22px}.tagl span{font-size:13px;font-weight:600;padding:3px 11px;border-radius:999px;background:var(--goldbg);color:var(--gold)}
.viewsw{display:flex;gap:6px;margin:0 0 18px}.viewsw button{min-height:40px;padding:0 14px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--soft);font:600 14px Mukta;cursor:pointer}.viewsw button[aria-pressed=true]{background:var(--ink);border-color:var(--ink);color:var(--bg)}
.verses{display:grid;gap:22px}
.vs{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px 24px;position:relative}
.vs .n{position:absolute;top:14px;right:16px;font-size:12px;color:var(--soft)}
.sdv{font-family:"Noto Sans Devanagari",Mukta,sans-serif;font-size:clamp(19px,2.2vw,23px);line-height:1.85;white-space:pre-line;color:var(--ink)}
.tr{font-size:16px;line-height:1.75;white-space:pre-line;color:var(--soft);margin-top:12px;font-style:italic}
body.only-dv .tr{display:none}body.only-tr .sdv{display:none}body.only-tr .tr{margin-top:0;font-size:18px;color:var(--ink)}
.mean{margin-top:26px;padding:20px 24px;border-left:3px solid var(--gold);background:var(--alt);border-radius:0 12px 12px 0}
.mean h2{font-size:21px;margin:0 0 8px}.mean p{margin:0;line-height:1.7}
.pn2{display:flex;justify-content:space-between;gap:12px;margin-top:30px;flex-wrap:wrap}
.pn2 a{flex:1;min-width:200px;padding:14px 18px;border:1px solid var(--line);border-radius:12px;text-decoration:none;color:var(--ink);background:var(--card)}
.pn2 small{display:block;color:var(--soft);font-size:13px}.pn2 a:last-child{text-align:right}
.notfound{padding:40px 0}
.tools{display:flex;gap:10px;flex-wrap:wrap;margin-top:22px}
</style>
<section class="rd"><div class="wrap" id="rd"><p class="notfound">Choose a shloka from the <a href="shlokas.html">Shlokas page</a>.</p></div></section>
'''
JS = '''
<script>
{
const D=''' + json.dumps(DATA, ensure_ascii=False) + ''';
const esc=t=>String(t).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
let mode='both';try{mode=localStorage.getItem('kv-shloka-view')||'both'}catch(e){}
const apply=()=>{document.body.classList.toggle('only-dv',mode==='dv');document.body.classList.toggle('only-tr',mode==='tr');document.querySelectorAll('.viewsw button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===mode))};
const render=()=>{const s=decodeURIComponent(location.hash.slice(1));const d=D[s];const box=document.getElementById('rd');
 if(!d){box.innerHTML='<p class="notfound">Choose a shloka from the <a href="shlokas.html">Shlokas page</a>.</p>';return}
 document.title=d.title+' · Shri Kashi Vishwanath Ganesh Temple of Atlanta';
 const dv=d.text.split(/\\n\\s*\\n/),tr=d.tr.split(/\\n\\s*\\n/);
 const verses=dv.map((v,i)=>`<div class="vs">${dv.length>1?`<span class="n">${i+1}</span>`:''}<div class="sdv" lang="${d.lang.startsWith('Hindi')?'hi':'sa'}">${esc(v)}</div><div class="tr">${esc(tr[i]||'')}</div></div>`).join('');
 box.innerHTML=`<div class="crumb"><a href="shlokas.html">Shlokas</a> · <a href="shlokas.html#${d.gk}">${esc(d.group)}</a></div>
 <h1>${esc(d.title)}</h1><div class="tagl"><span>${esc(d.group)}</span><span>${esc(d.lang)}</span>${dv.length>1?`<span>${dv.length} verses</span>`:''}</div>
 <div class="viewsw" role="group" aria-label="Show"><button data-m="both">Text and transliteration</button><button data-m="dv">Devanagari only</button><button data-m="tr">Transliteration only</button></div>
 <div class="verses">${verses}</div>
 <div class="mean"><h2>Meaning</h2><p>${esc(d.meaning)}</p></div>
 <div class="tools"><a class="btn o" href="${d.page}">About ${esc(d.deity)} →</a><a class="btn o" href="shlokas.html#${d.gk}">More ${esc(d.group)} shlokas</a></div>
 <div class="pn2">${d.prev?`<a href="#${d.prev[0]}"><small>← Previous</small>${esc(d.prev[1])}</a>`:'<span></span>'}${d.next?`<a href="#${d.next[0]}"><small>Next →</small>${esc(d.next[1])}</a>`:''}</div>`;
 document.querySelectorAll('.viewsw button').forEach(b=>b.addEventListener('click',()=>{mode=b.dataset.m;try{localStorage.setItem('kv-shloka-view',mode)}catch(e){}apply()}));
 apply();scrollTo(0,0)};
addEventListener('hashchange',render);render();
}
</script>
'''
open('shloka.html', 'w').write(HEAD + BODY + FOOT + TAIL + JS + '\n</body>\n</html>')
print('ok', len(DATA))
