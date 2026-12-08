# Webflow source

Each homepage section in `home/` is the exact HTML and CSS sent to Webflow
(site "Albatross Lounge", Home page) through the Webflow MCP WHTML builder.
`var(--…)` values map to the site's Webflow variables (Navy, Gold, Cream, Font Heading, Font Body…).

Local preview: `python3 webflow-src/build_preview.py` writes `webflow-src/preview/index.html`
(it needs the fonts and images copied into `preview/`, which is git-ignored).

Webflow-specific rules followed here:
- no descendant selectors; use combo classes (`.tier-inner.is-dark`)
- at most two classes per element
- only Webflow breakpoints: 991px, 767px, 479px
