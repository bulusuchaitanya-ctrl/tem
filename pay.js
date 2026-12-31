/* Online payment links. Paste each Zeffy form link between the quotes, then rebuild.
   Empty = the site keeps using Zelle + WhatsApp. */
window.KV_PAY = {
  donate: 'https://www.zeffy.com/en-US/donation-form/donate-to-shri-kashi-vishwanath-ganesh-temple',  // Zeffy donation form (one-time)
  pillar: 'https://www.zeffy.com/en-US/ticketing/become-a-pillar-of-support-monthly-seva',  // Zeffy donation form set to monthly (Pillar of Support)
  seva:   ''   // Zeffy ticketing form (pujas, archanas, sevas)
};

/* Direct "give online" buttons, shown only when a link above is filled in. */
document.addEventListener('DOMContentLoaded', function () {
  var P = window.KV_PAY || {};
  function btn(href, text, after) {
    if (!href || !/^https:/.test(href) || !after) return;
    var p = document.createElement('p'); p.style.margin = '16px 0 0';
    var a = document.createElement('a'); a.className = 'btn g'; a.href = href; a.target = '_blank'; a.rel = 'noopener'; a.textContent = text;
    var s = document.createElement('span'); s.className = 'note'; s.style.marginLeft = '10px';
    s.textContent = 'Card, Apple Pay or bank · tax receipt emailed instantly';
    p.appendChild(a); p.appendChild(s); after.insertAdjacentElement('afterend', p);
  }
  btn(P.donate, 'Donate Online Now', document.querySelector('#give .lead'));
  if (document.querySelector('.which2')) btn(P.pillar, 'Become a Pillar Online', document.querySelector('#tiers') && document.querySelector('#tiers').previousElementSibling);
});
