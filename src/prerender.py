#!/usr/bin/env python3
"""Write the script-built text of the Kingdoms and Glossary pages straight into their HTML, so search engines see it
on the first visit. Runs after trippage.py (build.py calls it). Needs Playwright with Chromium; skips if missing.
- Kingdoms: the kingdom cards, plus a "Read about each kingdom" list with every kingdom's story (static, collapsed).
- Glossary: every term and its explanation (the page's script redraws the same list on load, so search still works)."""
import os, threading, http.server, functools, socketserver
HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.environ.get('DIST', os.path.join(HERE, '..', 'site'))
try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None
    print('prerender skipped: Playwright is not installed')

HEAD = {'en': ('Read about each kingdom', 'The story, rulers, records and temples of every kingdom, in one place.'),
        'id': ('Kisah tiap kerajaan', 'Kisah, raja, sumber sejarah, dan candi dari setiap kerajaan, dalam satu tempat.')}

STORIES_JS = r"""async () => {
  const out = [];
  for (const b of [...document.querySelectorAll('#klist [data-kgo]')]) {
    b.click(); await new Promise(r => setTimeout(r, 60));
    const k = document.getElementById('kbody').cloneNode(true);
    const name = k.querySelector('h2')?.textContent.trim() || '', date = k.querySelector('.kdate')?.textContent.trim() || '';
    k.querySelectorAll('#kclose,.close,.kbar,.kdate,h2,.kacts,.knav,.tnote').forEach(x => x.remove());
    k.querySelectorAll('h3').forEach(h => { const n = document.createElement('h4'); n.innerHTML = h.innerHTML; h.replaceWith(n) });
    k.querySelectorAll('.ktem').forEach(t => { const ul = document.createElement('ul'); ul.className = 'ktl';
      t.querySelectorAll('button').forEach(x => { const li = document.createElement('li'); li.innerHTML = x.innerHTML; ul.appendChild(li) }); t.replaceWith(ul) });
    k.querySelectorAll('[id]').forEach(x => x.removeAttribute('id'));
    out.push({slug: b.dataset.kgo, name, date, html: k.innerHTML.trim()});
    document.getElementById('kclose')?.click(); await new Promise(r => setTimeout(r, 30));
  }
  return {list: document.getElementById('klist').innerHTML, stories: out,
          note: (document.querySelector('#kbody .tnote')||{}).textContent || ''};
}"""

def esc(t): return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def run():
    H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=DIST)
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    H = functools.partial(Q, directory=DIST)
    class S(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
    srv = S(('127.0.0.1', 0), H); port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1200, 'height': 900})
            pg.route('**/*', lambda r: r.abort() if not r.request.url.startswith(f'http://127.0.0.1:{port}') else r.continue_())
            for k, pre in (('en', ''), ('id', 'id/')):
                # kingdoms
                f = os.path.join(DIST, pre + 'kingdoms/index.html'); s = open(f, encoding='utf-8').read()
                pg.goto(f'http://127.0.0.1:{port}/{pre}kingdoms/'); pg.wait_for_selector('#klist [data-kgo]')
                d = pg.evaluate(STORIES_JS)
                a = '<div class="klist" id="klist"></div>'; assert s.count(a) == 1, f
                h, lede = HEAD[k]
                st = ''.join(f'<details class="gdet kdet" id="story-{x["slug"]}"><summary><h3>{esc(x["name"])}</h3><span>{esc(x["date"])}</span></summary><div class="kstory">{x["html"]}</div></details>' for x in d['stories'])
                s = s.replace(a, f'<div class="klist" id="klist">{d["list"]}</div>\n  <div class="kstories"><h3 class="ksh">{h}</h3><p class="tlede">{lede}</p>{st}</div>')
                open(f, 'w', encoding='utf-8').write(s)
                # glossary
                f = os.path.join(DIST, pre + 'glossary/index.html'); s = open(f, encoding='utf-8').read()
                pg.goto(f'http://127.0.0.1:{port}/{pre}glossary/'); pg.wait_for_selector('#gbody details')
                g = pg.evaluate("() => document.getElementById('gbody').innerHTML")
                a = '<div id="gbody"></div>'; assert s.count(a) == 1, f
                open(f, 'w', encoding='utf-8').write(s.replace(a, f'<div id="gbody">{g}</div>'))
                print(f'prerendered {k}: {len(d["stories"])} kingdom stories, glossary {len(g)//1000} kB')
            b.close()
    finally:
        srv.shutdown()

if sync_playwright: run()
