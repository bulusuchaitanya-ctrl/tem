import re, json
src = open('events.html').read()
HEAD = src[:src.index('</header>') + len('</header>')]
HEAD = HEAD.replace('<title>Temple events calendar</title>', '<title>Pillar of Support · Shri Kashi Vishwanath Ganesh Temple of Atlanta</title>')
HEAD = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="Yearly membership programme of a Hindu temple in Atlanta: Pillar of Support tiers from Silver to Diamond, monthly abhishekam, homam and annadanam sevas, and an online membership sign-up, like a temple membership or recurring donation page.">', HEAD)
HEAD = HEAD.replace(' aria-current="page" style="color:var(--ink)"', '')
HEAD = HEAD.replace('<a href="pillar.html" class="pil">', '<a href="pillar.html" class="pil" aria-current="page">')
FOOT = src[src.index('<footer>'):src.index('</footer>') + len('</footer>')]
T0 = src[src.index('<script>\n{'):]
TAIL = T0[:T0.index('</script>') + 9]

TIERS = [('Silver', 31, '#b9bcc2', 'The First Flame', 'Every aarti begins with a single diya. Your seva keeps that first flame burning before every deity, the humble light that greets them at dawn and guides devotees home at dusk.'),
         ('Gold', 51, '#d6a64a', 'The Garland of Devotion', 'Marigold, jasmine, tulsi and fresh flowers offered each morning. Your seva helps adorn every deity in the temple, so each devotee who walks in sees the divine dressed in love.'),
         ('Platinum', 101, '#cfd4d8', 'The Sacred Abhishekam', 'Milk, honey, curd, ghee and sacred water offered as Vedic mantras are chanted. Your seva helps sustain the regular abhishekams for all the deities of our temple.'),
         ('Pearl', 151, '#efe7d6', 'The Rhythm of Daily Puja', 'Mangala Aarti before sunrise, Bhog at noon, Shayan Aarti at night. Your seva supports the priests and the daily puja of every deity, every single day.'),
         ('Sapphire', 201, '#2f4fa2', 'The Hands That Feed', 'No one leaves the Lord\'s house hungry. Your seva helps prepare annadanam, the prasad and community meals shared with every devotee.'),
         ('Ruby', 251, '#a3162e', 'The Festival Keeper', 'Ganesh Chaturthi, Navratri, Diwali, Ram Navami, Hanuman Jayanti, Maha Shivaratri. Your seva helps the temple celebrate the festivals that make the whole community one family.'),
         ('Diamond', 301, '#bfe3ee', 'The Eternal Light', 'Like the akhand jyoti that never goes out, your seva keeps the temple itself alive: the lights on, the doors open, a home for all our deities for generations.')]
SEVAS = [('Abhishekam: all deities, 1 week', 151, 'Abhishekam to every deity in the temple for one week each month'),
         ('Abhishekam: Pradosham', 55, 'Shiva abhishekam at dusk on Pradosham, twice a month'),
         ('Abhishekam: Sankatahara Chaturthi', 55, 'Ganesh abhishekam on Sankatahara Chaturthi each month'),
         ('Homam: all in a month', 101, 'Your family included in every homam of the month'),
         ('Homam: Maha Ganapati', 55, 'Maha Ganapati homam for removing obstacles'),
         ('Homam: Navagraha', 55, 'Navagraha homam for peace from all nine grahas'),
         ('Agama Nitya Seva', None, 'Support for the daily worship of the deities'),
         ('Annadanam Seva', None, 'Prasad and meals offered to devotees')]

tier_html = ''.join(
    f'<button type="button" class="tier" data-cat="Pillar of Support: {n}" data-amt="{a*12:,}" style="--c:{c}"><i aria-hidden="true"></i><b>{n} Pillar</b><small>{t}</small><span><em>${a*12:,}</em> / year</span><span class="pm">that is ${a} a month</span><p>{d}</p></button>'
    for n, a, c, t, d in TIERS)
seva_html = ''.join(
    f'<li><div><b>{n}</b><span>{d}</span></div><button type="button" class="btn o pick" data-cat="{n}" data-amt="{a or ""}">{("$" + str(a) + " / month") if a else "Any amount"}</button></li>'
    for n, a, d in SEVAS)
opts = ''.join(f'<option value="Pillar of Support: {n}" data-amt="{a}">Pillar of Support: {n} (${a})</option>' for n, a, c, t, d in TIERS) + \
       ''.join(f'<option value="{n}" data-amt="{a or ""}">{n}{" ($" + str(a) + ")" if a else ""}</option>' for n, a, d in SEVAS)

BODY = '''
<style>
.phero{position:relative;overflow:hidden;background:#5e0b10;color:#fff3dc;text-align:center;padding:clamp(54px,8vw,104px) max(5vw,16px)}
.phero::before{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at 50% 120%,rgba(214,166,74,.38),transparent 60%),radial-gradient(circle at 12% 10%,rgba(255,255,255,.06),transparent 40%);pointer-events:none}
.phero .wrap{position:relative;max-width:820px}
.phero small{display:block;font:600 15px Mukta;letter-spacing:.3em;text-transform:uppercase;color:#f0c97a}
.phero h1{font-size:clamp(38px,5.4vw,64px);margin:10px 0 18px;color:#fff;letter-spacing:.04em}
.phero p{font-size:clamp(18px,2vw,21px);line-height:1.6;color:#f6dfb3;margin:0 auto;max-width:680px}
.pillars{display:flex;justify-content:center;gap:clamp(12px,2.4vw,26px);margin:30px 0 0;opacity:.9}
.pillars span{width:12px;height:64px;border-radius:3px 3px 1px 1px;background:linear-gradient(#f3d58f,#b98326);box-shadow:0 0 18px rgba(240,201,122,.35)}
.pillars span:nth-child(even){height:52px;margin-top:12px}
.tiers{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,230px),1fr));gap:14px;margin-top:22px}
.tier{position:relative;display:grid;justify-items:center;align-content:start;gap:6px;padding:22px 12px 18px;border-radius:14px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer;font:inherit;transition:transform .15s,border-color .15s}
.tier:hover{transform:translateY(-2px);border-color:var(--gold)}
.tier[aria-pressed=true]{border-color:var(--gold);box-shadow:0 0 0 2px var(--gold)}
.tier i{width:38px;height:38px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff8,transparent 45%),var(--c);border:2px solid var(--gold)}
.tier b{font:400 21px Marcellus,serif}
.tier small{font:italic 15px Mukta,sans-serif;color:var(--gold);margin-top:-4px}.tier p{margin:4px 0 0;font-size:14.5px;line-height:1.5;color:var(--soft);text-align:center}.tier span{color:var(--soft);font-size:15px}.tier .pm{font-size:13px;margin-top:-6px}.tier em{font-style:normal;font-weight:700;font-size:19px;color:var(--ink)}
.slist{list-style:none;margin:20px 0 0;padding:0;border-top:1px solid var(--line)}
.slist li{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:16px 0;border-bottom:1px solid var(--line)}
.slist b{display:block;font-weight:600;font-size:17px}.slist span{color:var(--soft);font-size:15px}
.slist .btn{flex:none;min-height:42px;white-space:nowrap}
.which2{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:0 0 36px}.which2>*{display:grid;gap:4px;padding:16px 18px;border-radius:12px;border:1px solid var(--line);background:var(--card);text-decoration:none;color:var(--ink)}.which2 small{font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--gold)}.which2 b{font:400 21px Marcellus,serif}.which2 span{font-size:14px;color:var(--soft);line-height:1.45}.which2 .on{border-color:var(--gold);box-shadow:0 0 0 1px var(--gold)}
@media(max-width:560px){.which2{grid-template-columns:1fr}}
.pgrid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,440px);gap:clamp(28px,4vw,56px);align-items:start}
.pf{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:24px;display:grid;gap:14px;position:sticky;top:100px}
.pf h3{margin:0;font-size:15px;letter-spacing:.12em;text-transform:uppercase;font-family:Mukta;font-weight:700}
.pf .band2{background:#5e0b10;color:#fff;border-radius:8px;text-align:center;padding:11px;font-weight:600}
.pf .gift{font-size:14px;color:var(--soft);margin:-4px 0 0}
.pf label{display:grid;gap:6px;font-size:15px;font-weight:600;color:var(--ink)}
.pf input,.pf select{min-height:46px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);font:16px Mukta;padding:0 12px;width:100%}
.pf .money{display:flex;align-items:stretch;border:1px solid var(--line);border-radius:8px;overflow:hidden;background:var(--bg)}
.pf .money span{display:grid;place-items:center;padding:0 14px;background:var(--alt);color:var(--soft)}
.pf .money input{border:0;border-radius:0}
.pf .ph{display:grid;grid-template-columns:1fr 120px;gap:8px}
.pf .two{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.pf hr{border:0;border-top:1px solid var(--line);margin:4px 0}
.pf .err{color:#b3261e;font-size:14px;min-height:0}
.pf .done{display:none;background:var(--goldbg);border:1px solid var(--gold);border-radius:10px;padding:16px}
.pf .done.on{display:block}
.pf .done p{margin:0 0 10px}
.ways{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:16px;margin-top:20px}
.ways>div{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:20px}
.ways h3{font-size:19px;margin:0 0 6px}
.zq{display:flex;gap:16px;align-items:center}.zq img{border-radius:8px;background:#fff;padding:6px;flex:none}
@media(max-width:900px){.pgrid{grid-template-columns:1fr}.pf{position:static}}
@media(max-width:520px){.slist li{flex-direction:column;align-items:flex-start}.pf .two{grid-template-columns:1fr}}
</style>
<section class="phero" id="top">
 <div class="wrap">
  <small>You can make a difference! · Monthly giving</small>
  <h1>BE A PILLAR OF SUPPORT</h1>
  <p>We invite you to become a Pillar of Support for the temple, to sustain its day to day services. You can contribute monthly through ACH or credit card.</p>
  <div class="pillars" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span><span></span><span></span></div>
 </div>
</section>
<section class="band">
 <div class="wrap pgrid">
  <div>
   <div class="which2" aria-label="Pillar of Support or Donate"><div class="on"><small>You are here · yearly</small><b>Pillar of Support</b><span>Yearly membership · seven levels $372 to $3,612 a year · by card, Apple Pay or bank · sustains daily services</span></div><a href="index.html#give"><small>One time</small><b>Donate once →</b><span>Any amount, whenever you wish · by Zelle or in person · for a seva, festival or fund</span></a></div>
   <span class="k">स्तम्भ सेवा · Yearly membership</span>
   <h2>Pillar of Support levels</h2>
   <p class="lead">Like the pillars that hold up a mandir, Pillar families keep the lamps lit, the daily abhishekam and aartis going, and prasad on the table, all year round. Every Pillar family is remembered by name in the sankalpam throughout the year. Choose a level to join online.</p>
   <div class="tiers" id="tiers">''' + tier_html + '''</div>
   <h2 style="margin-top:48px">Seva sponsorships</h2>
   <p class="lead">Sponsor a seva for your family. Your names and gotram are included in the sankalpam. Tap a seva to book it with the temple office on WhatsApp.</p>
   <ul class="slist" id="slist">''' + seva_html + '''</ul>
   <h2 style="margin-top:48px">Other ways to join</h2>
   <div class="ways">
    <div><h3>By Zelle</h3><div class="zq"><img src="zelle-qr.png" width="104" height="104" alt="Zelle QR code for the temple"><p class="note" style="margin:0">Scan in your banking app and send your yearly membership amount. Zelle shows the recipient as <b>KASHI COMMUNITY</b>. Add "Pillar of Support" and your level in the memo.</p></div></div>
    <div><h3>In person or by phone</h3><p class="note" style="margin:0">Give at the temple office, or call <a href="tel:+13213105664">(321) 310-5664</a> or <a href="tel:+14702978118">(470) 297-8118</a> and we will set up your membership with you.</p></div>
   </div>
   <p class="note" style="margin-top:20px">Kashi Vishwanath Community Center of Atlanta Inc. is a 501(c)(3) nonprofit. Donations are tax-deductible to the extent permitted by law. Tax ID 42-4339563. Memberships renew yearly; you can change or cancel at any time.</p>
  </div>
  <aside class="pf" id="pfm">
   <h3>Join the Pillars of Support</h3>
   <div class="band2">Yearly Membership</div>
   <p class="gift" id="p-sel">Choose a level to see it here.</p>
   <a class="btn g" id="p-join" href="index.html#give" target="_blank" rel="noopener" style="display:block;text-align:center">Become a Pillar Online</a>
   <p class="note" style="margin:0;font-size:14px">Secure checkout on Zeffy by card, Apple Pay or bank (ACH). Your tax receipt is emailed instantly. Your membership renews each year and you can cancel any time.</p>
   <hr>
   <h3>Prefer Zelle?</h3>
   <p class="note" style="margin:0;font-size:14px">Send your yearly amount to <b>KASHI COMMUNITY</b> with "Pillar of Support" and your level in the memo, then WhatsApp the screenshot with your name and gotram to <a href="https://wa.me/13213105664">+1 (321) 310-5664</a>.</p>
  </aside>
 </div>
</section>
'''
JS = '''
<script>
{
const $=s=>document.querySelector(s),P=(window.KV_PAY||{}).pillar,ok=P&&/^https:/.test(P);
const join=$('#p-join');if(ok)join.href=P;else{join.href='https://wa.me/13213105664?text='+encodeURIComponent('Namaste, I would like to become a Pillar of Support. Name:  Gotram:  Level: ');join.textContent='Join on WhatsApp';}
document.querySelectorAll('.tier').forEach(t=>{t.setAttribute('aria-pressed','false');t.addEventListener('click',()=>{
 document.querySelectorAll('.tier').forEach(x=>x.setAttribute('aria-pressed',x===t));
 const n=t.querySelector('b').textContent,a=t.dataset.amt,sub=t.querySelector('small').textContent;
 $('#p-sel').innerHTML='';const b=document.createElement('b');b.textContent=n+' · $'+a+' / year';const br=document.createElement('br');const i=document.createElement('i');i.textContent=sub;$('#p-sel').append(b,br,i);
 join.textContent='Become a '+n+' Online';
 if(ok)window.open(P,'_blank','noopener');
 if(innerWidth<900)$('#pfm').scrollIntoView({behavior:'smooth',block:'start'});
});});
document.querySelectorAll('.pick').forEach(b=>b.addEventListener('click',()=>{window.open('https://wa.me/13213105664?text='+encodeURIComponent('Namaste, I would like to sponsor: '+b.dataset.cat+'. Name:  Gotram: '),'_blank','noopener');}));
}
</script>
'''
out = HEAD + BODY + FOOT + TAIL + '<script src="pay.js"></script>\n' + JS + '\n</body>\n</html>'
open('pillar.html', 'w').write(out)
print('ok')
