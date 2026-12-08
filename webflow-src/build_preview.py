"""Assemble webflow-src/home/*.html|css into a local preview page.
CDN asset URLs are mapped to local copies in preview/assets."""
import glob, os, re
here = os.path.dirname(os.path.abspath(__file__))
parts = sorted(glob.glob(os.path.join(here, 'home', '*.html')))
html, css = [], []
for p in parts:
    html.append(open(p).read())
    c = p[:-5] + '.css'
    if os.path.exists(c):
        css.append(open(c).read())
first = html[0].rstrip()
assert first.endswith('</div>')
doc = first[:-6] + '\n'.join(html[1:]) + '</div>'
style = '\n'.join(css)
cdn = re.compile(r"https://cdn\.prod\.website-files\.com/[0-9a-f]+/[0-9a-f]+_")
doc = cdn.sub('assets/', doc)
style = cdn.sub('assets/', style)
head = """<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<style>
@font-face{font-family:'TAN Aegean';src:url(TAN-Aegean-Regular.otf) format('opentype');font-weight:400}
@font-face{font-family:'Open Sauce Sans';src:url(OpenSauceSans-400.woff2) format('woff2');font-weight:400}
@font-face{font-family:'Open Sauce Sans';src:url(OpenSauceSans-500.woff2) format('woff2');font-weight:500}
:root{--navy:#293148;--navy-light:#4B536A;--cream:#FFFCEE;--cream-dark:#F5F1DF;--sand:#ECE6C9;--gold:#D8C577;--gold-light:#E6D48C;--white:#FFFFFF;
--font-heading:'TAN Aegean','Times New Roman',Georgia,serif;--font-body:'Open Sauce Sans',Arial,sans-serif}
*{box-sizing:border-box} body{margin:0} img{max-width:100%;vertical-align:middle} h1,h2,h3{margin:0}
"""
open(os.path.join(here, 'preview', 'index.html'), 'w').write(head + style + '\n</style></head><body>' + doc + '</body></html>')
print('ok', len(parts), 'sections')
