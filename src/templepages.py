#!/usr/bin/env python3
"""Write one page per temple, EN and ID: site/temples/<slug>/ and site/id/temples/<slug>/, plus an index of all
temples (site/temples/ and site/id/temples/) and a share picture per temple (site/temples/og/<slug>.jpg).
The text, facts, map and drawing are read from the built atlas page itself (window.CA), so the temple pages always
match the atlas. Needs Playwright with Chromium; skips if missing. build.py calls it after the atlas pages are built."""
import os, re, json, html, hashlib, datetime, threading, http.server, functools, socketserver
HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.environ.get('DIST', os.path.join(HERE, '..', 'site'))
BASE = os.environ.get('BASE', 'https://thecandiatlas.org').rstrip('/')
try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None
    print('temple pages skipped: Playwright is not installed')

_src = open(os.path.join(HERE, 'downloads.py'), encoding='utf-8').read().split('\nDLICON')[0]
_g = {'__file__': os.path.join(HERE, 'downloads.py')}
exec(_src, _g)
BASE_CSS, brand, FLAG_EN, FLAG_ID = _g['CSS'], _g['brand'], _g['FLAG_EN'], _g['FLAG_ID']
ATLAS = open(os.path.join(HERE, 'index.html'), encoding='utf-8').read()

HASH = dict(kalimantan='kalimantan', sumatra='sumatra', west='west-java', central='central-java', east='east-java', bali='bali', nusa='nusa-tenggara')  # same as hashOf in index.html
L = {'en': dict(home='/', back='← Back to the atlas', crumb='Temples', map='See it on the atlas map', gmap='Open in Google Maps',
               share='Share this temple', copied='Link copied', copy='Copy this link:', visit='Visiting', read='Read more',
               more='More temples in this region', all='All temples', kingdom='Kingdom', ititle='All temples in the atlas',
               ilede='Every temple and ancient site in The Candi Atlas, by region. Each one has its own page with its history, a drawing and how to visit it.',
               ihead='Temples', n='{n} sites', lic='Reuse with credit, not for sale:', desc_tail=' · The Candi Atlas'),
     'id': dict(home='/id/', back='← Kembali ke atlas', crumb='Candi', map='Lihat di peta atlas', gmap='Buka di Google Maps',
               share='Bagikan candi ini', copied='Tautan disalin', copy='Salin tautan ini:', visit='Berkunjung', read='Bacaan lanjut',
               more='Candi lain di wilayah ini', all='Semua candi', kingdom='Kerajaan', ititle='Semua candi di atlas',
               ilede='Semua candi dan situs kuno di The Candi Atlas, menurut wilayah. Setiap candi punya halamannya sendiri, lengkap dengan sejarah, gambar, dan cara berkunjung.',
               ihead='Candi', n='{n} situs', lic='Boleh dipakai ulang dengan mencantumkan sumber, tidak untuk dijual:', desc_tail=' · The Candi Atlas')}

GRAB = r"""() => {
  const $ = i => document.getElementById(i), out = [], regs = {};
  for (const [k, g] of Object.entries(CA.REG)) regs[k] = g.title;
  for (const t of CA.ALLT) {
    CA.open(t);
    const l = $('dlink');
    out.push({slug: CA.TSLUG[CA.tid(t)], reg: t.reg, en: t.n, name: $('dname').textContent, kingdom: CA.tr(t.k), kslug: CA.KPID[t.k] || '',
      kcol: $('dk').style.background, facts: $('dfacts').innerHTML, note: $('dnote').innerHTML, notetext: $('dnote').textContent,
      flag: $('dflag').textContent, flagok: $('dflag').classList.contains('ok'),
      link: l.style.display === 'none' ? null : [l.href, l.textContent], vis: $('dvis').innerHTML, read: $('dread').innerHTML,
      mini: $('mini').innerHTML, drawing: $('drawing').innerHTML, dcap: $('dcap').textContent, dterms: $('dterms').innerHTML,
      gmap: $('gmap').href, lat: t.lat, lon: t.lon, d: t.d, p: t.p, typ: t.t});
  }
  return {temples: out, regs, order: Object.keys(CA.REG)};
}"""

def css_for(classes):
    """Atlas CSS rules whose selectors only use classes found in the drawings and maps."""
    css = ''.join(re.findall(r'<style>(.*?)</style>', ATLAS, flags=re.S))
    css = re.sub(r'@media[^{]*\{(?:[^{}]*\{[^}]*\})*\s*\}', '', css)
    keep = []
    for sel, body in re.findall(r'([^{}]+)\{([^}]*)\}', css):
        parts = [x.strip() for x in sel.split(',') if x.strip()]
        ok = parts and all(re.fullmatch(r'(?:svg\s+)?((?:\.[\w-]+)+)', x) and all(c in classes for c in re.findall(r'\.([\w-]+)', x)) for x in parts)
        if ok: keep.append(f'{sel.strip()}{{{body.strip()}}}')
    return '\n'.join(dict.fromkeys(keep))

def fix(h, home):
    """Glossary buttons become links to the glossary page; any other button becomes plain text."""
    h = re.sub(r'<button type="button" class="gl" data-g="([\w-]+)">(.*?)</button>', rf'<a class="gl" href="{home}glossary/#g-\1">\2</a>', h)
    h = re.sub(r'<button\b[^>]*data-kgo2?="([\w-]+)"[^>]*>(.*?)</button>', rf'<a href="{home}kingdoms/#kingdom-\1">\2</a>', h, flags=re.S)
    return re.sub(r'<button\b[^>]*>(.*?)</button>', r'<span>\1</span>', h, flags=re.S)

def short(t, n=155):
    t = re.sub(r'\s+', ' ', t).strip()
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0].rstrip(',;:') + '…'

PAGE_CSS = r'''
.crumbs{font-size:14px;margin:0 0 10px;color:var(--soft)}.crumbs a{color:inherit;font-weight:700}
.tcard{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(18px,3vw,34px);background:var(--card);border:2px solid var(--ink);border-radius:14px;box-shadow:5px 5px 0 var(--ink);padding:clamp(18px,3.5vw,34px)}
@media(max-width:820px){.tcard{grid-template-columns:minmax(0,1fr)}}
.tcard h1{font-size:clamp(30px,5vw,46px);letter-spacing:-.01em;margin:8px 0 4px;line-height:1.1}
.kp{display:inline-block;font-size:13px;font-weight:800;padding:4px 12px;border-radius:12px;color:#2b2833;text-decoration:none;border:1.5px solid transparent}
a.kp:hover{border-color:var(--ink)}a.kp::after{content:" ›"}
.tcard dl{display:grid;grid-template-columns:8.5em minmax(0,1fr);gap:6px 12px;margin:14px 0;font-size:15.5px}.tcard dt{font-weight:700}.tcard dd{margin:0}
.tcard .note{font-size:17px;line-height:1.6;margin:0 0 12px}
.flag{font-size:13px;background:var(--cream);color:#2b2833;padding:6px 10px;border-radius:8px;display:inline-block}.flag.ok{background:#E6EBE0;color:#3d6324}
.srcl{display:inline-block;margin-top:10px;color:var(--coral);font-weight:800}
.tcard h2{font-size:19px;margin:22px 0 4px;padding-top:14px;border-top:2px solid var(--ink)}
.vul{margin:6px 0 8px;padding-left:20px;display:grid;gap:6px;font-size:15px;line-height:1.45}
.vsrc{font-size:13px;color:var(--soft);margin:6px 0;line-height:1.45}.vsrc a,.rlist a{color:var(--coral);font-weight:700}
.rlist{list-style:none;margin:4px 0 8px;padding:0;display:grid;gap:10px}.rlist small{display:block;color:var(--soft);font-size:13px}
.gl{color:inherit;text-decoration:underline;text-decoration-color:var(--coral);text-decoration-thickness:2px;text-underline-offset:3px}
.mini{background:#fbfbf5;border:2px solid var(--ink);border-radius:14px;padding:8px;margin-bottom:12px}.mini svg,.draw svg{display:block;width:100%;height:auto}
.acts{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:16px}
.acts a,.acts button{flex:1 1 180px;display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;padding:8px 16px;border-radius:24px;border:2px solid var(--ink);font:inherit;font-weight:800;font-size:15px;text-decoration:none;cursor:pointer;box-shadow:3px 3px 0 var(--ink)}
.acts .am{background:#4E4A59;color:#fbfbf5}.acts .ag{background:var(--card);color:inherit}.acts .as{background:#ED6A5A;color:#2b2833;flex-basis:100%}
.acts a:hover,.acts button:hover{transform:translate(-1px,-1px)}
.draw{background:#fbfbf5;border:1px solid var(--line);border-radius:14px;padding:10px;margin:0;background-image:linear-gradient(#eceee6 1px,transparent 1px),linear-gradient(90deg,#eceee6 1px,transparent 1px);background-size:20px 20px}
.draw figcaption{font-size:13px;color:#5D576B;padding:6px 4px 0}
.dterms{display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center;font-size:13px;color:#5D576B;padding:8px 4px 0}
.dterms .gl{background:var(--cream);border:1px solid var(--ink);border-radius:14px;padding:3px 10px;text-decoration:none;color:#2b2833}
.more{margin-top:34px}.more h2{font-size:22px;margin:0 0 12px}
.tl{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px}
.tl a{display:block;background:var(--card);border:2px solid var(--ink);border-radius:12px;padding:10px 14px;text-decoration:none;color:inherit;font-weight:800;box-shadow:3px 3px 0 var(--ink)}
.tl a:hover{transform:translate(-1px,-1px)}.tl small{display:block;font-weight:600;color:var(--soft);font-size:13px;margin-top:2px}
.reg{margin:0 0 30px}.reg h2{font-size:24px;margin:0 0 4px}.reg p{margin:0 0 12px;color:var(--soft)}
.toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);z-index:400;background:#2b2833;color:#fff;font-weight:700;padding:10px 18px;border-radius:999px}
'''
SHARE_SVG = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 13.5 6.8 4M15.4 6.5l-6.8 4"/></svg>'
SHARE_JS = """<script>{const b=document.getElementById("tshare");if(b)b.onclick=async()=>{const u=location.origin+location.pathname,t=document.title;
if(navigator.share){try{await navigator.share({title:t,url:u});return}catch(e){if(e&&e.name==="AbortError")return}}
try{await navigator.clipboard.writeText(u);const d=document.createElement("div");d.className="toast";d.setAttribute("role","status");d.textContent=b.dataset.ok;document.body.appendChild(d);setTimeout(()=>d.remove(),2200)}catch(_){prompt(b.dataset.copy,u)}}}</script>"""

def shell(k, title, desc, here, other_en, other_id, og, body, extra_head=''):
    t = L[k]
    en_cur = 'aria-current="true"' if k == 'en' else ''; id_cur = 'aria-current="true"' if k == 'id' else ''
    return f'''<!doctype html>
<html lang="{k}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{BASE}{here}">
<link rel="alternate" hreflang="en" href="{BASE}{other_en}"><link rel="alternate" hreflang="id" href="{BASE}{other_id}"><link rel="alternate" hreflang="x-default" href="{BASE}{other_en}">
<meta property="og:type" content="article"><meta property="og:site_name" content="The Candi Atlas">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{BASE}{og}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:url" content="{BASE}{here}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
{extra_head}<style>{CSS}</style>
</head>
<body>
<div class="band" aria-hidden="true"></div>
<div class="top wrap">
  {brand.format(home=t['home'])}
  <div class="tright"><a class="back" href="{t['home']}temples/">{t['back']}</a>
  <div class="lang" role="group" aria-label="Language / Bahasa"><a href="{other_en}" hreflang="en" lang="en" {en_cur}>{FLAG_EN}<span>EN</span><span class="sr">English</span></a><a href="{other_id}" hreflang="id" lang="id" {id_cur}>{FLAG_ID}<span>ID</span><span class="sr">Bahasa Indonesia</span></a></div></div>
</div>
<main class="wrap" style="padding-top:clamp(18px,3vw,30px)">
{body}
</main>
<footer class="wrap">The Candi Atlas · <a href="{t['home']}">thecandiatlas.org</a> · {t['lic']} <a href="https://creativecommons.org/licenses/by-nc/4.0/" rel="license noopener" target="_blank">CC BY-NC 4.0</a></footer>
{SHARE_JS}
</body>
</html>
'''

CSS = BASE_CSS + PAGE_CSS

def temple_page(k, x, same):
    t = L[k]; home = t['home']; pre = '' if k == 'en' else '/id'
    here = f'{pre}/temples/{x["slug"]}/'
    title = f'{x["name"]} ({x["d"]}){t["desc_tail"]}'
    desc = short(x['notetext'])
    kp = (f'<a class="kp" style="background:{x["kcol"]}" href="{home}kingdoms/#kingdom-{x["kslug"]}">{html.escape(x["kingdom"])}</a>' if x['kslug']
          else f'<span class="kp" style="background:{x["kcol"]}">{html.escape(x["kingdom"])}</span>')
    src = f'<a class="srcl" href="{html.escape(x["link"][0])}" target="_blank" rel="noopener">{html.escape(x["link"][1])} →</a>' if x['link'] else ''
    more = ''.join(f'<li><a href="{pre}/temples/{o["slug"]}/">{html.escape(o["name"])}<small>{html.escape(o["d"])}</small></a></li>' for o in same if o['slug'] != x['slug'])
    ld = [{"@context": "https://schema.org", "@type": "TouristAttraction", "name": x['name'], "description": desc, "url": BASE + here,
           "image": f'{BASE}/temples/og/{x["slug"]}.jpg', "geo": {"@type": "GeoCoordinates", "latitude": x['lat'], "longitude": x['lon']},
           "address": {"@type": "PostalAddress", "addressLocality": x['p'], "addressCountry": "ID"}, "inLanguage": k, "license": "https://creativecommons.org/licenses/by-nc/4.0/",
           "isPartOf": {"@type": "WebSite", "name": "The Candi Atlas", "url": BASE + home}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "The Candi Atlas", "item": BASE + home},
              {"@type": "ListItem", "position": 2, "name": t['crumb'], "item": f'{BASE}{pre}/temples/'},
              {"@type": "ListItem", "position": 3, "name": x['name'], "item": BASE + here}]}]
    body = f'''<nav class="crumbs" aria-label="Breadcrumb"><a href="{home}">The Candi Atlas</a> › <a href="{pre}/temples/">{t['crumb']}</a> › <a href="{pre}/temples/#{HASH[x['reg']]}">{html.escape(x['regname'])}</a></nav>
<article class="tcard">
  <div>
    {kp}
    <h1>{html.escape(x['name'])}</h1>
    <dl>{fix(x['facts'], home)}</dl>
    <p class="note">{fix(x['note'], home)}</p>
    <span class="flag{' ok' if x['flagok'] else ''}">{html.escape(x['flag'])}</span><br>{src}
    <h2>{t['visit']}</h2>{fix(x['vis'], home)}
    <h2>{t['read']}</h2>{fix(x['read'], home)}{STORYBOX.get(x['slug'], {}).get('id' if pre else 'en', '')}
  </div>
  <div>
    <div class="mini">{x['mini']}</div>
    <div class="acts"><a class="am" href="{home}temples/#t-{x['slug']}">{t['map']}</a><a class="ag" href="{html.escape(x['gmap'])}" target="_blank" rel="noopener">{t['gmap']}</a>
      <button type="button" class="as" id="tshare" data-ok="{t['copied']}" data-copy="{t['copy']}">{SHARE_SVG}<span>{t['share']}</span></button></div>
    <figure class="draw"><div>{x['drawing']}</div><figcaption>{html.escape(x['dcap'])}</figcaption><div class="dterms">{fix(x['dterms'], home)}</div></figure>
  </div>
</article>
<section class="more"><h2>{t['more']}</h2><p style="margin:-6px 0 12px;color:var(--soft)">{html.escape(x['regname'])}</p><ul class="tl">{more}</ul>
<p><a href="{pre}/temples/" style="font-weight:800;color:inherit">{t['all']} →</a></p></section>'''
    head = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'
    return here, shell(k, title, desc, here, f'/temples/{x["slug"]}/', f'/id/temples/{x["slug"]}/', f'/temples/og/{x["slug"]}.jpg', body, head)

def index_page(k, data):
    t = L[k]; pre = '' if k == 'en' else '/id'
    secs = ''
    order = [r for r in ('east', 'central', 'west', 'bali', 'sumatra', 'kalimantan', 'nusa') if r in data['regs']] + [r for r in data['order'] if r not in ('east', 'central', 'west', 'bali', 'sumatra', 'kalimantan', 'nusa')]
    for r in order:
        ts = sorted([x for x in data['temples'] if x['reg'] == r], key=lambda x: x['name'])
        if not ts: continue
        li = ''.join(f'<li><a href="{pre}/temples/{x["slug"]}/">{html.escape(x["name"])}<small>{html.escape(x["d"])}</small></a></li>' for x in ts)
        secs += f'<section class="reg" id="{r}"><h2>{html.escape(data["regs"][r])}</h2><p>{t["n"].format(n=len(ts))}</p><ul class="tl">{li}</ul></section>'
    body = f'<nav class="crumbs" aria-label="Breadcrumb"><a href="{t["home"]}">The Candi Atlas</a> › {t["crumb"]}</nav><h1 style="font-size:clamp(30px,5vw,46px);margin:0 0 6px">{t["ititle"]}</h1><p style="max-width:62ch;margin:0 0 26px;font-size:17px">{t["ilede"]}</p>{secs}'
    return shell(k, f'{t["ititle"]} · The Candi Atlas', t['ilede'], f'{pre}/temples/', '/temples/', '/id/temples/', '/thumbnail.jpg', body)

OG_HTML = '''<html><head><style>body{{margin:0}}#c{{width:1200px;height:630px;box-sizing:border-box;background:#F4F1BB;font-family:Inter,system-ui,sans-serif;color:#2b2833;display:grid;grid-template-columns:1fr 520px;gap:30px;padding:56px 60px;position:relative}}
#c::before{{content:"";position:absolute;inset:0 0 auto 0;height:18px;background:#ED6A5A}}
.l{{display:flex;flex-direction:column;justify-content:center}}.b{{font-weight:800;font-size:28px;margin-bottom:24px;display:flex;align-items:center;gap:12px}}
h1{{font-size:{fs}px;line-height:1.05;margin:0 0 18px;letter-spacing:-.01em}}.m{{font-size:28px;font-weight:600;color:#5D576B}}
.k{{display:inline-block;margin-top:22px;font-weight:800;font-size:24px;padding:6px 18px;border-radius:16px;border:2px solid #2b2833;background:{kc};align-self:flex-start}}
.d{{background:#fbfbf5;border:3px solid #2b2833;border-radius:22px;box-shadow:8px 8px 0 #2b2833;display:flex;align-items:center;justify-content:center;padding:14px}}
.d svg{{width:100%;height:auto;max-height:470px}}{css}</style></head><body><div id="c"><div class="l"><div class="b">{logo}The Candi Atlas</div><h1>{name}</h1><div class="m">{meta}</div><span class="k">{king}</span></div><div class="d">{drawing}</div></div></body></html>'''

def run():
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    H = functools.partial(Q, directory=DIST)
    class S(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
    srv = S(('127.0.0.1', 0), H); port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    urls = []
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1200, 'height': 900})
            pg.route('**/*', lambda r: r.abort() if not r.request.url.startswith(f'http://127.0.0.1:{port}') else r.continue_())
            got = {}
            for k, path in (('en', '/'), ('id', '/id/')):
                pg.goto(f'http://127.0.0.1:{port}{path}'); pg.wait_for_function('() => window.CA && CA.ALLT.length')
                got[k] = pg.evaluate(GRAB)
            classes = set()
            for x in got['en']['temples']:
                for c in re.findall(r'class="([^"]+)"', x['drawing'] + x['mini']): classes |= set(c.split())
            global CSS
            CSS = BASE_CSS + PAGE_CSS + css_for(classes)
            for k, data in got.items():
                for x in data['temples']: x['regname'] = data['regs'][x['reg']]
                pre = '' if k == 'en' else 'id/'
                for x in data['temples']:
                    same = sorted([o for o in data['temples'] if o['reg'] == x['reg']], key=lambda o: o['name'])
                    here, page = temple_page(k, x, same)
                    f = os.path.join(DIST, pre + 'temples', x['slug'], 'index.html'); os.makedirs(os.path.dirname(f), exist_ok=True)
                    open(f, 'w', encoding='utf-8').write(page); urls.append(here)
                f = os.path.join(DIST, pre + 'temples', 'index.html'); open(f, 'w', encoding='utf-8').write(index_page(k, data))
                urls.append(f'/{pre}temples/')
            # share pictures (English names), only redrawn when missing or when the temple's details changed
            og = os.path.join(DIST, 'temples', 'og'); os.makedirs(og, exist_ok=True)
            logo = re.search(r'<a class="brand".*?(<svg.*?</svg>)', ATLAS, re.S)
            logo = logo.group(1) if logo else ''
            stamp_f = os.path.join(og, 'stamps.json')
            stamps = json.load(open(stamp_f)) if os.path.exists(stamp_f) else {}
            pg.set_viewport_size({'width': 1200, 'height': 630}); n = 0
            for x in got['en']['temples']:
                meta = x['d']
                key = hashlib.sha1('|'.join((x['name'], meta, x['kingdom'], x['kcol'], x['drawing'])).encode()).hexdigest()[:16]
                out = os.path.join(og, x['slug'] + '.jpg')
                if stamps.get(x['slug']) == key and os.path.exists(out): continue
                fs = 76 if len(x['name']) < 18 else 60 if len(x['name']) < 28 else 48
                pg.set_content(OG_HTML.format(fs=fs, kc=x['kcol'] or '#E6EBE0', css=CSS, logo=logo.replace('<svg', '<svg width="44" height="44"', 1),
                    name=html.escape(x['name']), meta=html.escape(meta), king=html.escape(x['kingdom']), drawing=x['drawing']))
                pg.locator('#c').screenshot(path=out, type='jpeg', quality=85); stamps[x['slug']] = key; n += 1
            json.dump(stamps, open(stamp_f, 'w'))
            b.close()
            print(f'temple pages written: {len(got["en"]["temples"])} temples x 2 languages, {n} share pictures drawn')
    finally:
        srv.shutdown()
    return urls

STORYBOX = {
 'candi-sukuh': {
  'en': '<h2>Stories in stone</h2><p>A cursed goddess, a haunted graveyard and a prince tied to a tree. Tap the Sudamala reliefs: <a href="/reliefs/sudamala-sukuh/" style="font-weight:800;color:inherit">The prince, the curse and the graveyard →</a></p>',
  'id': '<h2>Kisah di batu</h2><p>Dewi yang dikutuk, kuburan berhantu, dan pangeran yang diikat di pohon. Sentuh relief Sudamala: <a href="/id/relief/sudamala-candi-sukuh/" style="font-weight:800;color:inherit">Pangeran, kutukan, dan kuburan →</a></p>'},
 'candi-jago': {
  'en': '<h2>Stories in stone</h2><p>Follow a demon who wants to be good to the underworld and back: <a href="/reliefs/kunjarakarna-jago/" style="font-weight:800;color:inherit">A demon’s tour of hell →</a></p>',
  'id': '<h2>Kisah di batu</h2><p>Ikuti raksasa yang ingin jadi baik ke neraka, lalu pulang lagi: <a href="/id/relief/kunjarakarna-candi-jago/" style="font-weight:800;color:inherit">Raksasa jalan-jalan ke neraka →</a></p>'},
 'candi-penataran': {
  'en': '<h2>Stories in stone</h2><p>Follow Hanuman into Rawana’s city, one relief at a time: <a href="/reliefs/hanuman-penataran/" style="font-weight:800;color:inherit">Hanuman’s fiery mission →</a></p>',
  'id': '<h2>Kisah di batu</h2><p>Ikuti Hanoman masuk ke kota Rahwana, relief demi relief: <a href="/id/relief/hanoman-candi-penataran/" style="font-weight:800;color:inherit">Misi berapi Hanoman →</a></p>'},
 'candi-kidal': {
  'en': '<h2>Stories in stone</h2><p>Tap the Garuda reliefs and find out how he won his mother’s freedom: <a href="/reliefs/garudeya-kidal/" style="font-weight:800;color:inherit">Garuda frees his mother →</a></p>',
  'id': '<h2>Kisah di batu</h2><p>Sentuh relief Garuda dan cari tahu bagaimana ia membebaskan ibunya: <a href="/id/relief/garudeya-candi-kidal/" style="font-weight:800;color:inherit">Garuda membebaskan ibunya →</a></p>'},
 'yeh-pulu': {
  'en': '<h2>Stories in stone</h2><p>Meet the farmers and hunters of the rock wall and solve the puzzle: <a href="/reliefs/yeh-pulu-everyday-life/" style="font-weight:800;color:inherit">The mystery wall of Yeh Pulu →</a></p>',
  'id': '<h2>Kisah di batu</h2><p>Berkenalanlah dengan para petani dan pemburu di dinding batu ini, lalu ikut menebak ceritanya: <a href="/id/relief/keseharian-yeh-pulu/" style="font-weight:800;color:inherit">Dinding misterius Yeh Pulu →</a></p>'},
 'candi-tinggi-muaro-jambi': {
  'en': '<h2>Explore it in 3D</h2><p>See this temple with its walls, moat and canals in our interactive reconstruction: <a href="/3d/muaro-jambi/" style="font-weight:800;color:inherit">Muaro Jambi in 3D →</a></p>',
  'id': '<h2>Jelajahi dalam 3D</h2><p>Lihat candi ini beserta pagar, parit, dan kanalnya dalam rekonstruksi interaktif kami: <a href="/id/3d/muaro-jambi/" style="font-weight:800;color:inherit">Muaro Jambi 3D →</a></p>'},
 'candi-gumpung-muaro-jambi': {
  'en': '<h2>Explore it in 3D</h2><p>See this temple with its walls, moat and canals in our interactive reconstruction: <a href="/3d/muaro-jambi/" style="font-weight:800;color:inherit">Muaro Jambi in 3D →</a></p>',
  'id': '<h2>Jelajahi dalam 3D</h2><p>Lihat candi ini beserta pagar, parit, dan kanalnya dalam rekonstruksi interaktif kami: <a href="/id/3d/muaro-jambi/" style="font-weight:800;color:inherit">Muaro Jambi 3D →</a></p>'},
 'candi-kedaton-muaro-jambi': {
  'en': '<h2>Explore it in 3D</h2><p>See this temple with its walls, moat and canals in our interactive reconstruction: <a href="/3d/muaro-jambi/" style="font-weight:800;color:inherit">Muaro Jambi in 3D →</a></p>',
  'id': '<h2>Jelajahi dalam 3D</h2><p>Lihat candi ini beserta pagar, parit, dan kanalnya dalam rekonstruksi interaktif kami: <a href="/id/3d/muaro-jambi/" style="font-weight:800;color:inherit">Muaro Jambi 3D →</a></p>'},
 'candi-bajang-ratu': {
  'en': '<h2>Explore Majapahit in 3D</h2><p>See how this place fits into the Majapahit capital: <a href="/palaces/majapahit/" style="font-weight:800;color:inherit">the palace</a> and <a href="/3d/majapahit-neighbourhood/" style="font-weight:800;color:inherit">a neighbourhood</a> in 3D.</p>',
  'id': '<h2>Jelajahi Majapahit dalam 3D</h2><p>Lihat bagaimana tempat ini menjadi bagian dari ibu kota Majapahit: <a href="/id/istana/majapahit/" style="font-weight:800;color:inherit">istananya</a> dan <a href="/id/3d/permukiman-majapahit/" style="font-weight:800;color:inherit">sebuah permukiman</a> dalam 3D.</p>'},
 'gapura-wringin-lawang': {
  'en': '<h2>Explore Majapahit in 3D</h2><p>See how this place fits into the Majapahit capital: <a href="/palaces/majapahit/" style="font-weight:800;color:inherit">the palace</a> and <a href="/3d/majapahit-neighbourhood/" style="font-weight:800;color:inherit">a neighbourhood</a> in 3D.</p>',
  'id': '<h2>Jelajahi Majapahit dalam 3D</h2><p>Lihat bagaimana tempat ini menjadi bagian dari ibu kota Majapahit: <a href="/id/istana/majapahit/" style="font-weight:800;color:inherit">istananya</a> dan <a href="/id/3d/permukiman-majapahit/" style="font-weight:800;color:inherit">sebuah permukiman</a> dalam 3D.</p>'},
 'candi-tikus': {
  'en': '<h2>Explore Majapahit in 3D</h2><p>See how this place fits into the Majapahit capital: <a href="/palaces/majapahit/" style="font-weight:800;color:inherit">the palace</a> and <a href="/3d/majapahit-neighbourhood/" style="font-weight:800;color:inherit">a neighbourhood</a> in 3D.</p>',
  'id': '<h2>Jelajahi Majapahit dalam 3D</h2><p>Lihat bagaimana tempat ini menjadi bagian dari ibu kota Majapahit: <a href="/id/istana/majapahit/" style="font-weight:800;color:inherit">istananya</a> dan <a href="/id/3d/permukiman-majapahit/" style="font-weight:800;color:inherit">sebuah permukiman</a> dalam 3D.</p>'},
'prambanan': {
  'en': '<h2>Stories in stone</h2><p>Tap the Ramayana reliefs of the Shiva temple and follow the story scene by scene: <a href="/reliefs/ramayana-prambanan/" style="font-weight:800;color:inherit">The Ramayana in stone →</a></p>',
  'id': '<h2>Kisah di batu</h2><p>Sentuh relief Ramayana di Candi Siwa dan ikuti ceritanya adegan demi adegan: <a href="/id/relief/ramayana-prambanan/" style="font-weight:800;color:inherit">Ramayana di dinding batu →</a></p>'},
 'candi-mendut': {
  'en': '<h2>Stories in stone</h2><p>Tap Mendut’s animal fables, from the flying tortoise to the brave little crab: <a href="/reliefs/mendut-animal-fables/" style="font-weight:800;color:inherit">Talking animals of Candi Mendut →</a></p>',
  'id': '<h2>Kisah di batu</h2><p>Sentuh fabel binatang di Mendut, dari kura-kura terbang sampai kepiting kecil yang pemberani: <a href="/id/relief/fabel-binatang-candi-mendut/" style="font-weight:800;color:inherit">Binatang yang bisa bicara di Candi Mendut →</a></p>'},
 'borobudur': {
  'en': '<h2>Stories in stone</h2><p>Tap the famous ship reliefs and learn how an 8th-century Javanese ship was built: <a href="/reliefs/borobudur-ships/" style="font-weight:800;color:inherit">Ships of Borobudur →</a></p><p>Then look under the temple’s feet, at the panels it keeps hidden: <a href="/reliefs/karmawibhangga-borobudur/" style="font-weight:800;color:inherit">The secret floor of Borobudur →</a></p>',
  'id': '<h2>Kisah di batu</h2><p>Sentuh relief kapal yang terkenal dan pelajari bagaimana kapal Jawa abad ke-8 dibuat: <a href="/id/relief/kapal-borobudur/" style="font-weight:800;color:inherit">Kapal-kapal Borobudur →</a></p><p>Lalu intip panel yang disembunyikan di bawah kakinya: <a href="/id/relief/karmawibhangga-borobudur/" style="font-weight:800;color:inherit">Lantai rahasia Borobudur →</a></p>'}}

def sitemap(urls):
    f = os.path.join(DIST, 'sitemap.xml'); s = open(f, encoding='utf-8').read()
    s = re.sub(r'<url><loc>[^<]*/temples/[^<]*</loc>.*?</url>\n?', '', s)
    today = datetime.date.today().isoformat()
    add = ''.join(f'<url><loc>{BASE}{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls)
    open(f, 'w', encoding='utf-8').write(s.replace('</urlset>', add + '</urlset>'))

if sync_playwright: sitemap(run())
