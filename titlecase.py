"""Give every title on the site Title Case: headings, item names and schedule names.
Run after the page generators (see build.sh)."""
import re, glob, json

SMALL = {'a', 'an', 'and', 'as', 'at', 'but', 'by', 'for', 'from', 'in', 'into', 'of', 'on', 'or', 'the', 'to', 'with', 'via', 'vs', 'per', 'nor'}

def tc(text):
    out, first = [], True
    for tok in re.split(r'(\s+)', text):
        if not tok or tok.isspace():
            out.append(tok); continue
        m = re.match(r'^([^A-Za-z]*)([A-Za-z][\w\'’-]*)(.*)$', tok)
        if not m:
            out.append(tok)
            if re.search(r'[A-Za-z\u0900-\u097F0-9]', tok): first = False
            continue
        pre, word, post = m.groups()
        low = word.lower()
        if (word[0].islower() and (first or low not in SMALL or pre.endswith(('(', '“', '"')))) or ('-' in word):
            word = '-'.join(p[:1].upper() + p[1:] if p and p[0].islower() and (i > 0 or first or low not in SMALL) else p for i, p in enumerate(word.split('-')))
        out.append(pre + word + post)
        first = post.endswith((':', '·', '—', '?', '!'))
    return ''.join(out)

def tc_html(inner):
    # title-case text outside tags and outside ${...} template expressions
    parts = re.split(r'(<[^>]+>|\$\{[^}]*\})', inner)
    return ''.join(p if (p.startswith('<') or p.startswith('${')) else tc(p) for p in parts)

def fix_file(f):
    s = open(f, encoding='utf-8').read(); o = s
    s = re.sub(r'(<h([1-4])\b[^>]*>)(.*?)(</h\2>)', lambda m: m.group(1) + tc_html(m.group(3)) + m.group(4), s, flags=re.S)
    # item titles inside lists, cards and tiles
    for cls in ('pl', 'slist'):
        s = re.sub(r'(<ul class="' + cls + r'"[^>]*>)(.*?)(</ul>)', lambda m: m.group(1) + re.sub(r'(<b>)([^<]*)(</b>)', lambda n: n.group(1) + tc(n.group(2)) + n.group(3), m.group(2)) + m.group(3), s, flags=re.S)
    s = re.sub(r'(<(?:a|div|button) class="(?:oc|ty|tier|card|pcall)"[^>]*>(?:(?!</?(?:a|div|button)\b).)*?<b>)([^<]*)(</b>)', lambda m: m.group(1) + tc(m.group(2)) + m.group(3), s, flags=re.S)
    s = re.sub(r'(<div class="which2?"[^>]*>.*?</div>\s*</?(?:a|div))', lambda m: re.sub(r'(<b>)([^<]*)(</b>)', lambda n: n.group(1) + tc(n.group(2)) + n.group(3), m.group(1)), s, flags=re.S)
    s = re.sub(r'(<summary><b>)([^<]*)(</b>)', lambda m: m.group(1) + tc(m.group(2)) + m.group(3), s)
    s = re.sub(r'(<div class="weekly">)(.*?)(</div>\s*<p)', lambda m: m.group(1) + re.sub(r'(<b>)([^<]*)(</b>)', lambda n: n.group(1) + tc(n.group(2)) + n.group(3), m.group(2)) + m.group(3), s, flags=re.S)
    # buttons and button-like links
    s = re.sub(r'(<(a|button)\b[^>]*class="[^"]*\bbtn\b[^"]*"[^>]*>)([^<]+)(</\2>)', lambda m: m.group(0) if '${' in m.group(3) else m.group(1) + tc(m.group(3)) + m.group(4), s)
    # menu, footer and breadcrumb links
    s = re.sub(r'(<nav class="menu"[^>]*>)(.*?)(</nav>)', lambda m: m.group(1) + re.sub(r'(<a\b[^>]*>)([^<]+)(</a>)', lambda n: n.group(1) + tc(n.group(2)) + n.group(3), m.group(2)) + m.group(3), s, flags=re.S)
    s = re.sub(r'(<footer>)(.*?)(</footer>)', lambda m: m.group(1) + re.sub(r'(<div>\s*<h3>[^<]*</h3>)(.*?)(</div>)', lambda d: d.group(1) + re.sub(r'(<a\b[^>]*>)([^<]+)(</a>)', lambda n: n.group(1) + tc(n.group(2)) + n.group(3), d.group(2)) + d.group(3), m.group(2), flags=re.S) + m.group(3), s, flags=re.S)
    s = re.sub(r'(<(?:p|div) class="crumb"[^>]*>)(.*?)(</(?:p|div)>)', lambda m: m.group(1) + tc_html(m.group(2)) + m.group(3), s, flags=re.S)
    # small labels above values
    s = re.sub(r'(<div class="(?:meta|sfacts|facts)"[^>]*>)(.*?)(</div>\s*</div>)', lambda m: m.group(1) + re.sub(r'(<small>)([^<]+)(</small>)', lambda n: n.group(1) + tc(n.group(2)) + n.group(3), m.group(2)) + m.group(3), s, flags=re.S)
    if f == 'index.html':
        # schedule names: [minutes,'Name','desc']
        s = re.sub(r"(\[\d{2,4},')([^']+)(')", lambda m: m.group(1) + tc(m.group(2)) + m.group(3), s)
        # puja and fund names: ['Name','desc'] pairs inside these arrays
        for arr in ('pujas', 'funds', 'vis'):
            s = re.sub(r'(const ' + arr + r'=\[)(.*?)(\];)', lambda m: m.group(1) + re.sub(r"(\[')([^']+)(',)", lambda n: n.group(1) + tc(n.group(2)) + n.group(3), m.group(2)) + m.group(3), s, flags=re.S)
        # sponsorship tiers [amount,'Name','desc']
        s = re.sub(r"(\[\d{2,4},')([^']+)(','[^']*'\])", lambda m: m.group(1) + tc(m.group(2)) + m.group(3), s)
        # home festival list: ['date','date','Title','desc',...]
        s = re.sub(r"(\['\d{4}-\d\d-\d\d','\d{4}-\d\d-\d\d',')([^']+)(')", lambda m: m.group(1) + tc(m.group(2)) + m.group(3), s)
    if f == 'events.html':
        m = re.search(r'const EV=(\[.*?\]);\n', s, re.S)
        if m:
            ev = json.loads(m.group(1))
            for e in ev: e[3] = tc(e[3])
            s = s[:m.start(1)] + json.dumps(ev) + s[m.end(1):]
    if s != o:
        open(f, 'w', encoding='utf-8').write(s)
        return True
    return False

if __name__ == '__main__':
    changed = [f for f in sorted(glob.glob('*.html')) if fix_file(f)]
    print('title-cased:', ', '.join(changed))
