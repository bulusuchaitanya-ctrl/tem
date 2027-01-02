"""Adds the 'Book a Pooja' link to the main menu of every page (idempotent)."""
import glob
L = '<a href="book.html" class="bkn" title="Book a pooja online">Book a Pooja</a>'
CSS = '<style>.bkn{color:var(--gold)!important;font-weight:600;border:1px solid var(--gold);border-radius:8px;padding:6px 12px!important;margin-left:6px}.bkn[aria-current]{background:var(--goldbg)}</style>'
n = 0
for f in glob.glob('*.html'):
    s = open(f).read()
    if 'class="pil"' not in s: continue
    if 'class="bkn"' in s:
        if '.bkn{' not in s:
            s = s.replace('</head>', CSS + '</head>', 1); open(f, 'w').write(s); n += 1
        continue
    i = s.index('<a href="pillar.html" class="pil"')
    link = L.replace('class="bkn"', 'class="bkn" aria-current="page"') if f == 'book.html' else L
    s = s[:i] + link + s[i:]
    s = s.replace('</head>', CSS + '</head>', 1)
    open(f, 'w').write(s); n += 1
print('nav: Book a Pooja added to', n, 'pages')
