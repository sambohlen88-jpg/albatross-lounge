"""Assemble webflow-src/<page>/*.html|css into local preview pages.
CDN asset URLs are mapped to local copies in preview/assets.
Inner pages use <!--NAV--> as the spot for the shared nav component; the
shared footer component is appended after the last section.
Webflow page paths (/memberships etc.) are mapped to the preview files, and a small
script stands in for the IX3 mobile-menu open/close interactions."""
import glob, os, re
here = os.path.dirname(os.path.abspath(__file__))
cdn = re.compile(r"https://cdn\.prod\.website-files\.com/[0-9a-f]+/[0-9a-f]+_")
read = lambda p: open(os.path.join(here, p)).read()
home_css = [open(c).read() for c in sorted(glob.glob(os.path.join(here, 'home', '*.css')))]
all_css = '\n'.join(home_css + [read('shared/inner.css'), read('leagues/leagues.css')])
home_hero = read('home/01-hero.html')
nav = re.search(r'<nav class="nav">.*?</nav>', home_hero).group(0)
footer = read('home/06-footer.html').strip()
head = """<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<style>
@font-face{font-family:'TAN Aegean';src:url(TAN-Aegean-Regular.otf) format('opentype');font-weight:400}
@font-face{font-family:'Open Sauce Sans';src:url(OpenSauceSans-400.woff2) format('woff2');font-weight:400}
@font-face{font-family:'Open Sauce Sans';src:url(OpenSauceSans-500.woff2) format('woff2');font-weight:500}
:root{--navy:#293148;--navy-light:#4B536A;--cream:#FFFCEE;--cream-dark:#F5F1DF;--sand:#ECE6C9;--gold:#D8C577;--gold-light:#E6D48C;--white:#FFFFFF;
--font-heading:'TAN Aegean','Times New Roman',Georgia,serif;--font-body:'Open Sauce Sans',Arial,sans-serif}
*{box-sizing:border-box} body{margin:0} img{max-width:100%;vertical-align:middle} h1,h2,h3{margin:0}
"""
# Stand-in for the IX3 "Mobile menu – open/close" interactions.
menu_js = """<script>
var m=document.querySelector('.mobile-menu');
document.querySelector('.nav-toggle').onclick=function(e){e.preventDefault();m.style.display='flex'};
document.querySelector('.nav-close').onclick=function(e){e.preventDefault();m.style.display='none'};
</script>"""
pages = {'home': 'index.html', 'memberships': 'memberships.html', 'darts-pool': 'darts-pool.html',
         'events': 'events.html', 'contact': 'contact.html',
         'leagues': 'leagues.html'}
for folder, out in pages.items():
    parts = [open(p).read() for p in sorted(glob.glob(os.path.join(here, folder, '*.html')))]
    if folder != 'home':
        parts.append(footer)
    first = parts[0].rstrip().replace('<!--NAV-->', nav)
    assert first.endswith('</div>')
    doc = first[:-6] + '\n'.join(parts[1:]) + '</div>'
    if folder == 'leagues':
        doc = doc.replace('<div class="league-data"></div>', '<div class="league-data">' + read('leagues/embed/sample-data.html') + read('leagues/embed/league-embed.html') + '</div>')
    doc = cdn.sub('assets/', doc)
    doc = re.sub(r'href="/([a-z-]*)"', lambda m: 'href="%s"' % ((m.group(1) + '.html') if m.group(1) else 'index.html'), doc)
    open(os.path.join(here, 'preview', out), 'w').write(
        head + cdn.sub('assets/', all_css) + '\n</style></head><body>' + doc + menu_js + '</body></html>')
    print('ok', out, len(parts), 'parts')
