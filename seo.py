"""Adds search-engine tags to every page (titles, descriptions, keywords, canonical,
Open Graph, Twitter, structured data), and writes robots.txt and sitemap.xml.
Safe to run again: it replaces its own block each time."""
import glob, json, re, datetime, html
from gen_events import EV

BASE = 'https://skvgtausa.org/'          # the temple's live domain; change here if it moves
NAME = 'Shri Kashi Vishwanath Ganesh Temple of Atlanta'
SHORT = 'Kashi Vishwanath Ganesh Temple Atlanta'
ADDR = {'@type': 'PostalAddress', 'streetAddress': '5725 State Bridge Rd, Suite 101', 'addressLocality': 'Johns Creek',
        'addressRegion': 'GA', 'postalCode': '30022', 'addressCountry': 'US'}
PHONE = '+1-321-310-5664'
EMAIL = 'skvgtausa@gmail.com'
SOCIAL = ['https://www.facebook.com/Ganeshtempleofatlanta', 'https://www.instagram.com/kashivishwnathganeshtemple/',
          'https://www.youtube.com/channel/UCyuourdYWz5IrDkTThv5w_A']
TODAY = datetime.date.today().isoformat()
CORE_KW = 'Hindu temple Atlanta, Atlanta temples, Johns Creek temple, Hindu temple Johns Creek GA, Kashi Vishwanath temple Atlanta, Ganesh temple Atlanta, Shiva temple Atlanta, Hindu temple near me, Alpharetta Hindu temple, Duluth Hindu temple, North Atlanta temple'

DEITY = {
 'shiva': ('Baba Vishwanath (Shiva)', 'Shiva temple in Atlanta', 'Shiva temple Atlanta, Rudrabhishek Atlanta, Monday Shiva abhishekam, Maha Shivaratri Atlanta, Jyotirlinga, Kashi Vishwanath'),
 'ganesh': ('Shri Ganesh', 'Ganesh temple in Atlanta', 'Ganesh temple Atlanta, Ganesh Chaturthi Atlanta, Sankashti Chaturthi, Ganapati homam'),
 'balaji': ('Sri Venkateswara (Balaji)', 'Balaji temple in Atlanta', 'Balaji temple Atlanta, Venkateswara temple Atlanta, Vaikuntha Ekadashi Atlanta, Tirupati Balaji'),
 'hanuman': ('Shri Hanuman', 'Hanuman temple in Atlanta', 'Hanuman temple Atlanta, Hanuman Jayanti Atlanta, Hanuman Chalisa, Tuesday Hanuman puja'),
 'dakshinamurti': ('Sri Dakshinamurti', 'Dakshinamurti at our Atlanta temple', 'Dakshinamurti, Guru Dakshinamurti stotram, Thursday guru puja, Atlanta temple'),
 'sai': ('Shri Sai Baba of Shirdi', 'Sai Baba in Atlanta', 'Sai Baba temple Atlanta, Shirdi Sai Baba, Thursday Sai aarti, Sai Baba Johns Creek'),
 'nagendra': ('Sri Nagendra Swamy', 'Nagendra Swamy in Atlanta', 'Nagendra Swamy, Naga Panchami Atlanta, Naga Chaturthi, Sarpa dosha puja'),
 'kartikeya': ('Sri Kartikeya (Murugan)', 'Murugan temple in Atlanta', 'Murugan temple Atlanta, Kartikeya, Skanda Shashti Atlanta, Thaipusam Atlanta'),
 'lalita': ('Sri Lalita Devi', 'Devi temple in Atlanta', 'Lalita Devi, Devi temple Atlanta, Lalitha Sahasranamam, Navratri Atlanta, Durga puja'),
 'navagraha': ('Navagraha, the Nine Grahas', 'Navagraha temple in Atlanta', 'Navagraha temple Atlanta, Navagraha shanti puja, Shani abhishekam Atlanta, Shani dosha'),
}

PAGES = {
 'index.html': (f'{NAME} | Hindu Temple in Johns Creek, GA',
   'Banaras-style Hindu temple in Johns Creek, North Atlanta. Daily aarti, Rudrabhishek, pujas for Shiva, Ganesh, Balaji, Hanuman and Devi, festivals and online seva booking.',
   CORE_KW + ', aarti timings Atlanta, puja booking Atlanta, Hindu priest Atlanta'),
 'deities.html': (f'Our Deities | {SHORT}',
   'Meet the deities of our Johns Creek temple: Baba Vishwanath (Shiva), Ganesh, Balaji, Hanuman, Dakshinamurti, Sai Baba, Nagendra, Murugan, Lalita Devi and the Navagrahas.',
   CORE_KW + ', Hindu deities, temple deities Atlanta'),
 'events.html': (f'Hindu Festivals and Events 2027 in Atlanta | {SHORT}',
   'The 2027 Hindu festival calendar for Atlanta: Maha Shivaratri, Navratri, Diwali, Ganesh Chaturthi, Holi and weekly pujas at our Johns Creek temple, with dates and timings.',
   'Hindu festivals Atlanta 2027, Diwali Atlanta 2027, Navratri Atlanta, Maha Shivaratri Atlanta 2027, Ganesh Chaturthi Atlanta, Holi Atlanta, temple events Johns Creek, ' + CORE_KW),
 'devotional.html': ('Panchang for Atlanta Today: Tithi, Nakshatra, Rahu Kaal | ' + SHORT,
   'Daily Hindu panchang calculated for Atlanta and Johns Creek, GA: tithi, nakshatra, yoga, sunrise, Rahu Kaal, muhurat, vrat dates and how the Hindu calendar works outside India.',
   'panchang Atlanta, Hindu calendar Atlanta, tithi today Atlanta, Rahu Kaal Atlanta, ekadashi Atlanta, muhurat today USA, Hindu calendar USA'),
 'pillar.html': (f'Pillar of Support Yearly Membership | {SHORT}',
   'Become a Pillar of Support: yearly temple membership from $372 a year. Sustain daily worship, abhishekam, annadanam and festivals at our Johns Creek Hindu temple.',
   'temple membership Atlanta, donate Hindu temple Atlanta, temple seva sponsorship, ' + CORE_KW),
 'book.html': (f'Book a Puja or Archana Online | {SHORT}',
   'Book an archana, puja, homam or seva sponsorship online at our Johns Creek Hindu temple in three steps. The temple office confirms the time with you.',
   'book puja Atlanta, archana booking Atlanta, Hindu priest Atlanta, home puja Atlanta, Rudrabhishek Atlanta, ' + CORE_KW),
 'shlokas.html': (f'Shlokas and Stotras with Meaning | {SHORT}',
   'Hindu shlokas, stotras and chalisas with Devanagari text, transliteration and meaning: Lingashtakam, Hanuman Chalisa, Ganesha Pancharatnam, Navagraha Stotram and more.',
   'shlokas with meaning, Hanuman Chalisa lyrics meaning, Lingashtakam meaning, Shiva stotram, Ganesha shloka, Navagraha stotram, Sanskrit prayers'),
 'shloka.html': (f'Read and Chant Shlokas | {SHORT}',
   'Read and chant Hindu shlokas and stotras in Devanagari with transliteration and meaning, from the temple library of Shri Kashi Vishwanath Ganesh Temple of Atlanta.',
   'shloka with meaning, stotram lyrics, Sanskrit shloka transliteration, Hindu prayers'),
}
for k, (n, t, kw) in DEITY.items():
    PAGES[f'deity-{k}.html'] = (f'{n} | {t[0].upper()+t[1:].replace(" temple in"," Temple in").replace(" in Atlanta"," in Atlanta, GA")}',
        f'Learn about {n} at Shri Kashi Vishwanath Ganesh Temple of Atlanta in Johns Creek: story, meaning, festivals, pujas, mantras and shlokas.',
        kw + ', ' + CORE_KW)

OG_IMG = {'index.html': 'kashi-dham.jpg', 'events.html': 'k-trinity.jpg', 'pillar.html': 'k-shivling2.jpg'}
DEITY_IMG = {'shiva': 'k-shiva.jpg', 'ganesh': 'k-ganesh.jpg', 'balaji': 'k-balaji.jpg', 'hanuman': 'k-hanuman2.jpg',
             'dakshinamurti': 'k-dakshinamurti.jpg', 'sai': 'k-sai2.jpg', 'nagendra': 'k-naga.jpg', 'kartikeya': 'k-murugan.jpg',
             'lalita': 'k-lalita3.jpg', 'navagraha': 'k-navagraha.jpg'}
CRUMB = {'deities.html': 'Our Deities', 'events.html': 'Events', 'devotional.html': 'Panchang', 'pillar.html': 'Pillar of Support', 'book.html': 'Book a Puja',
         'shlokas.html': 'Shlokas', 'shloka.html': 'Read a Shloka'}

def temple():
    return {'@type': ['HinduTemple', 'PlaceOfWorship'], '@id': BASE + '#temple', 'name': NAME,
            'alternateName': ['Kashi Vishwanath Ganesh Temple', 'Ganesh Temple of Atlanta', 'Kashi Vishwanath Temple Atlanta'],
            'url': BASE, 'logo': BASE + 'logo.png', 'image': [BASE + 'kashi-dham.jpg', BASE + 'k-shivling2.jpg'],
            'description': PAGES['index.html'][1], 'address': ADDR, 'telephone': PHONE, 'email': EMAIL, 'sameAs': SOCIAL,
            'isAccessibleForFree': True, 'publicAccess': True, 'areaServed': ['Johns Creek', 'Alpharetta', 'Duluth', 'Cumming', 'Suwanee', 'Atlanta'],
            'parentOrganization': {'@type': 'NGO', 'name': 'Kashi Vishwanath Community Center of Atlanta Inc.', 'taxID': '42-4339563', 'address': ADDR}}

def events_ld():
    out = []
    for e in EV:
        s, en, tm, title, kind, deity, desc = e[0], e[1], e[2], e[3], e[4], e[5], e[6]
        if en < TODAY: continue
        out.append({'@type': 'Event', 'name': f'{title} at {SHORT}', 'startDate': s, 'endDate': en,
                    'eventStatus': 'https://schema.org/EventScheduled', 'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode',
                    'description': desc[:300], 'image': [BASE + 'navodaya.jpg'] if 'Navodaya' in title else [BASE + 'kashi-dham.jpg'],
                    'location': {'@type': 'Place', 'name': NAME, 'address': ADDR},
                    'organizer': {'@type': 'Organization', 'name': NAME, 'url': BASE}})
    return out

def block(f):
    title, desc, kw = PAGES[f]
    url = BASE if f == 'index.html' else BASE + f
    m = re.match(r'deity-(\w+)\.html', f)
    img = BASE + (DEITY_IMG[m.group(1)] if m else OG_IMG.get(f, 'kashi-dham.jpg'))
    e = lambda x: html.escape(x, quote=True)
    tags = [f'<meta name="description" content="{e(desc)}">', f'<meta name="keywords" content="{e(kw)}">',
            '<meta name="robots" content="index, follow, max-image-preview:large">', f'<link rel="canonical" href="{url}">',
            '<meta name="geo.region" content="US-GA"><meta name="geo.placename" content="Johns Creek, Georgia">',
            '<meta name="theme-color" content="#5e0b10">', '<link rel="icon" href="logo.png">', '<link rel="apple-touch-icon" href="logo.png">',
            f'<meta property="og:type" content="website"><meta property="og:site_name" content="{e(NAME)}"><meta property="og:locale" content="en_US">',
            f'<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">',
            f'<meta property="og:url" content="{url}"><meta property="og:image" content="{img}">',
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}">',
            f'<meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{img}">']
    graph = []
    if f == 'index.html':
        graph.append(temple())
        graph.append({'@type': 'WebSite', '@id': BASE + '#site', 'url': BASE, 'name': NAME, 'publisher': {'@id': BASE + '#temple'}, 'inLanguage': 'en-US'})
    else:
        name = CRUMB.get(f) or (DEITY[m.group(1)][0] if m else title)
        items = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': BASE}]
        if m: items.append({'@type': 'ListItem', 'position': 2, 'name': 'Our Deities', 'item': BASE + 'deities.html'})
        items.append({'@type': 'ListItem', 'position': len(items) + 1, 'name': name, 'item': url})
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': items})
        graph.append({'@type': 'WebPage', 'url': url, 'name': title, 'description': desc, 'isPartOf': {'@type': 'WebSite', 'url': BASE, 'name': NAME},
                      'about': {'@type': 'HinduTemple', 'name': NAME, 'address': ADDR}})
    if f == 'events.html':
        graph += events_ld()
    ld = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('<', '\\u003c')
    tags.append(f'<script type="application/ld+json">{ld}</script>')
    return title, '<!--seo-->\n' + '\n'.join(tags) + '\n<!--/seo-->'

for f in sorted(glob.glob('*.html')):
    if f not in PAGES:
        print('seo: no entry for', f); continue
    s = open(f).read()
    title, blk = block(f)
    s = re.sub(r'\n?<!--seo-->.*?<!--/seo-->', '', s, flags=re.S)
    s = re.sub(r'<title>.*?</title>', '<title>' + html.escape(title, quote=False) + '</title>', s, count=1, flags=re.S)
    s = s.replace('</title>', '</title>\n' + blk, 1)
    if '<html lang=' not in s: s = s.replace('<html', '<html lang="en"', 1)
    open(f, 'w').write(s)

open('robots.txt', 'w').write(f'User-agent: *\nAllow: /\nDisallow: /scripts/\nDisallow: /backend/\n\nSitemap: {BASE}sitemap.xml\n')
pri = {'index.html': '1.0', 'events.html': '0.9', 'deities.html': '0.8', 'devotional.html': '0.8', 'pillar.html': '0.8', 'book.html': '0.8', 'shlokas.html': '0.7'}
urls = ''.join(f'  <url><loc>{BASE if f == "index.html" else BASE + f}</loc><lastmod>{TODAY}</lastmod><priority>{pri.get(f, "0.6")}</priority></url>\n'
               for f in sorted(PAGES, key=lambda x: (x != 'index.html', x)) if f != 'shloka.html')
open('sitemap.xml', 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
print('seo:', len(PAGES), 'pages tagged')
