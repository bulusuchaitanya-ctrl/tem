import re, json
src = open('events.html').read()
HEAD = src[:src.index('</header>') + len('</header>')]
HEAD = HEAD.replace('<title>Temple events calendar</title>', '<title>Pillar of Support · Shri Kashi Vishwanath Ganesh Temple of Atlanta</title>')
HEAD = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="Monthly donor programme of a Hindu temple in Atlanta: Pillar of Support tiers from Silver to Diamond, monthly abhishekam, homam and annadanam sevas, and a monthly giving sign-up form, like a temple membership or recurring donation page.">', HEAD)
HEAD = HEAD.replace(' aria-current="page" style="color:var(--ink)"', '')
HEAD = HEAD.replace('<a href="pillar.html" class="pil">', '<a href="pillar.html" class="pil" aria-current="page">')
FOOT = src[src.index('<footer>'):src.index('</footer>') + len('</footer>')]
T0 = src[src.index('<script>\n{'):]
TAIL = T0[:T0.index('</script>') + 9]

TIERS = [('Silver', 31, '#b9bcc2', 'The First Flame', 'Every aarti begins with a single diya. Your seva keeps that first flame burning, the humble light that greets the deities at dawn and guides devotees home at dusk.'),
         ('Gold', 51, '#d6a64a', 'The Garland of Devotion', 'Marigold, jasmine and bilva leaves offered fresh each morning. Your seva helps adorn Baba Vishwanath, Ganapati, Balaji and all the deities in flowers.'),
         ('Platinum', 101, '#cfd4d8', 'The Sacred Abhishekam', 'Milk, honey, curd, ghee and Ganga jal poured as the Rudram is chanted. Your seva helps sustain the weekly abhishekam, including the Monday Shiva Abhishekam.'),
         ('Pearl', 151, '#efe7d6', 'The Rhythm of Daily Puja', 'Mangala Aarti before sunrise, Bhog at noon, Shayan Aarti at night. Your seva supports the priests and the daily puja of every deity, every single day.'),
         ('Sapphire', 201, '#2f4fa2', 'The Hands That Feed', 'No one leaves the Lord\'s house hungry. Your seva helps prepare annadanam, the prasad and community meals shared with every devotee.'),
         ('Ruby', 251, '#a3162e', 'The Festival Keeper', 'Maha Shivaratri, Navratri, Ganesh Chaturthi, Diwali. Your seva helps the temple prepare the celebrations that make the whole community one family.'),
         ('Diamond', 301, '#bfe3ee', 'The Eternal Light', 'Like the akhand jyoti that never goes out, your seva keeps the temple itself alive: the lights on, the doors open, a home for Baba Vishwanath for generations.')]
SEVAS = [('Abhishekam: all deities, 1 week', 151, 'Abhishekam to every deity in the temple for one week each month'),
         ('Abhishekam: Pradosham', 55, 'Shiva abhishekam at dusk on Pradosham, twice a month'),
         ('Abhishekam: Sankatahara Chaturthi', 55, 'Ganesh abhishekam on Sankatahara Chaturthi each month'),
         ('Homam: all in a month', 101, 'Your family included in every homam of the month'),
         ('Homam: Maha Ganapati', 55, 'Maha Ganapati homam for removing obstacles'),
         ('Homam: Navagraha', 55, 'Navagraha homam for peace from all nine grahas'),
         ('Agama Nitya Seva', None, 'Support for the daily worship of the deities'),
         ('Annadanam Seva', None, 'Prasad and meals offered to devotees')]

tier_html = ''.join(
    f'<button type="button" class="tier" data-cat="Pillar of Support: {n}" data-amt="{a}" style="--c:{c}"><i aria-hidden="true"></i><b>{n} Pillar</b><small>{t}</small><span><em>${a}</em> / month</span><p>{d}</p></button>'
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
.tier small{font:italic 15px Mukta,sans-serif;color:var(--gold);margin-top:-4px}.tier p{margin:4px 0 0;font-size:14.5px;line-height:1.5;color:var(--soft);text-align:center}.tier span{color:var(--soft);font-size:15px}.tier em{font-style:normal;font-weight:700;font-size:19px;color:var(--ink)}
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
   <div class="which2" aria-label="Pillar of Support or Donate"><div class="on"><small>You are here · monthly</small><b>Pillar of Support</b><span>Every month · fixed levels $31 to $301 · by ACH or card · sustains daily services</span></div><a href="index.html#give"><small>One time</small><b>Donate once →</b><span>Any amount, whenever you wish · by Zelle or in person · for a seva, festival or fund</span></a></div>
   <span class="k">स्तम्भ सेवा · Monthly giving</span>
   <h2>Pillar of Support levels</h2>
   <p class="lead">Like the pillars that hold up a mandir, monthly supporters keep the lamps lit, the daily abhishekam and aartis going, and prasad on the table. Every Pillar family is remembered by name in the monthly sankalpam. Choose a level and it is filled into the form.</p>
   <div class="tiers" id="tiers">''' + tier_html + '''</div>
   <h2 style="margin-top:48px">Monthly seva sponsorships</h2>
   <p class="lead">Sponsor a seva every month. Your family's names and gotram are included in the sankalpam.</p>
   <ul class="slist" id="slist">''' + seva_html + '''</ul>
   <h2 style="margin-top:48px">Other ways to give monthly</h2>
   <div class="ways">
    <div><h3>Zelle, every month</h3><div class="zq"><img src="zelle-qr.png" width="104" height="104" alt="Zelle QR code for the temple"><p class="note" style="margin:0">Scan in your banking app and set it up as a recurring monthly payment. Zelle shows the recipient as <b>KASHI COMMUNITY</b>. Add "Pillar of Support" and your level in the memo.</p></div></div>
    <div><h3>In person or by phone</h3><p class="note" style="margin:0">Give at the temple office, or call <a href="tel:+13213105664">(321) 310-5664</a> or <a href="tel:+14702978118">(470) 297-8118</a> and we will set up your monthly gift with you.</p></div>
   </div>
   <p class="note" style="margin-top:20px">Kashi Vishwanath Community Center of Atlanta Inc. is a 501(c)(3) nonprofit. Donations are tax-deductible to the extent permitted by law. Tax ID 42-4339563. You can change, pause or cancel your monthly gift at any time.</p>
  </div>
  <form class="pf" id="pfm" novalidate>
   <h3>Monthly donor sign-up</h3>
   <div class="band2">Give Monthly</div>
   <p class="gift">Monthly gifts go further. Cancel or pause any time.</p>
   <label>Amount *<div class="money"><span>$</span><input id="p-amt" type="number" min="1" step="1" inputmode="decimal" placeholder="0.00" required><span>USD</span></div></label>
   <label>Sponsorship category<select id="p-cat"><option value="">Choose a level or seva</option>''' + opts + '''</select></label>
   <hr>
   <h3>Your information</h3>
   <div class="two"><label>First name *<input id="p-fn" autocomplete="given-name" required></label><label>Last name *<input id="p-ln" autocomplete="family-name" required></label></div>
   <label>Email *<input id="p-em" type="email" autocomplete="email" required></label>
   <label>Phone number *<div class="ph"><input id="p-ph" type="tel" autocomplete="tel" required><select id="p-pt" aria-label="Phone type"><option>Mobile</option><option>Home</option><option>Work</option></select></div></label>
   <label>Gotram (optional)<input id="p-go" placeholder="For the sankalpam"></label>
   <p class="err" id="p-err" role="alert"></p>
   <button class="btn g" type="submit">Become a Pillar of Support</button>
   <p class="note" style="margin:0;font-size:14px">We never ask for card or bank details on this page. After you sign up, the temple office sends you a secure link to set up ACH or card payments.</p>
   <div class="done" id="p-done" role="status"></div>
  </form>
 </div>
</section>
'''
JS = '''
<script>
{
const $=s=>document.querySelector(s),amt=$('#p-amt'),cat=$('#p-cat');
const choose=(c,a)=>{cat.value=c;if(a)amt.value=a;document.querySelectorAll('.tier').forEach(t=>t.setAttribute('aria-pressed',t.dataset.cat===c));if(innerWidth<900)$('#pfm').scrollIntoView({behavior:'smooth',block:'start'})};
document.querySelectorAll('.tier,.pick').forEach(b=>{b.setAttribute&&b.classList.contains('tier')&&b.setAttribute('aria-pressed','false');b.addEventListener('click',()=>choose(b.dataset.cat,b.dataset.amt))});
cat.addEventListener('change',()=>{const o=cat.selectedOptions[0];if(o&&o.dataset.amt)amt.value=o.dataset.amt;document.querySelectorAll('.tier').forEach(t=>t.setAttribute('aria-pressed',t.dataset.cat===cat.value))});
$('#pfm').addEventListener('submit',e=>{e.preventDefault();
 const v={a:amt.value.trim(),c:cat.value,fn:$('#p-fn').value.trim(),ln:$('#p-ln').value.trim(),em:$('#p-em').value.trim(),ph:$('#p-ph').value.trim(),pt:$('#p-pt').value,go:$('#p-go').value.trim()};
 const miss=[];if(!(+v.a>0))miss.push('amount');if(!v.fn)miss.push('first name');if(!v.ln)miss.push('last name');if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(v.em))miss.push('a valid email');if(v.ph.replace(/\\D/g,'').length<7)miss.push('phone number');
 if(miss.length){$('#p-err').textContent='Please add your '+miss.join(', ')+'.';return}
 $('#p-err').textContent='';
 const body=`Pillar of Support sign-up\\n\\nAmount: $${v.a} per month\\nCategory: ${v.c||'General'}\\nName: ${v.fn} ${v.ln}\\nEmail: ${v.em}\\nPhone: ${v.ph} (${v.pt})\\nGotram: ${v.go||'-'}\\n\\nPlease send me the secure link to set up my monthly ACH or card payment.`;
 const href='mailto:skvgtausa@gmail.com?subject='+encodeURIComponent('Pillar of Support sign-up: '+v.fn+' '+v.ln)+'&body='+encodeURIComponent(body);
 const d=$('#p-done');d.classList.add('on');
 d.innerHTML='<p><b>Thank you, '+v.fn.replace(/[<>&]/g,'')+'.</b> Two steps to start your $'+(+v.a)+' monthly support:</p><div style="display:flex;gap:14px;align-items:flex-start;flex-wrap:wrap;margin:10px 0"><img src="zelle-qr.png" width="110" height="110" alt="Temple Zelle QR code" style="border-radius:8px;background:#fff;padding:5px;border:1px solid var(--line)"><ol style="margin:0;padding-inline-start:18px;flex:1;min-width:200px"><li>In your banking app, scan the QR code (Zelle shows <b>KASHI COMMUNITY</b>) and choose <b>Repeat monthly</b> (or Recurring) for $'+(+v.a)+'.</li><li>Send your sign-up to the temple office so your family is included in the sankalpam.</li></ol></div><a class="btn g" target="_blank" rel="noopener">Send My Sign-Up Email</a><p class="note" style="margin:10px 0 0">Card and bank (ACH) monthly giving online is coming soon.</p>';
 d.querySelector('a').href=href;
 const P=(window.KV_PAY||{}).pillar;
 if(P&&/^https:/.test(P)){d.innerHTML='<p><b>Thank you, '+v.fn.replace(/[<>&]/g,'')+'.</b> Set up your $'+(+v.a)+' monthly gift securely by card or bank (ACH). You can change or cancel it any time, and a tax receipt is emailed to you.</p><a class="btn g" target="_blank" rel="noopener">Set Up Monthly Giving</a> <a class="btn o" target="_blank" rel="noopener">Also email my details</a>';const as=d.querySelectorAll('a');as[0].href=P;as[1].href=href;}
});
}
</script>
'''
out = HEAD + BODY + FOOT + TAIL + '<script src="pay.js"></script>\n' + JS + '\n</body>\n</html>'
open('pillar.html', 'w').write(out)
print('ok')
