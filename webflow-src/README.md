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

## Inner pages

`memberships/`, `darts-pool/`, `events/` and `contact/` hold the sections sent to the
matching Webflow pages (slugs `/memberships`, `/darts-pool`, `/events`, `/contact`).
Their shared CSS is `shared/inner.css`. Each page is wrapped in `.page-wrapper` and uses the
site-wide **Nav** and **Footer** components (`<!--NAV-->` marks where the Nav instance sits;
the build script injects the home nav markup there for the local preview).
The Play Golf page has not been built yet; its nav and footer links still point to `#`.

The HTML here keeps `href="#"` for links that were set in Webflow afterwards:

| Page | Link | Goes to |
| --- | --- | --- |
| Nav / Footer (all pages) | Home, Memberships, Darts & Pool, Events, Contact | the matching page |
| Memberships hero | Compare Memberships | `#tiers` (the `.anchor` div at the top of the tiers section) |
| Memberships hero | Talk To Our Team | Contact page |
| Darts & Pool hero and CTA | Plan An Event | Events page |
| Events hero | View Packages / Enquire Now | `#packages` / `#enquire` |

Forms (Events enquiry, Contact) post to Webflow forms named "Event Enquiry" and "Contact".
Their success and error messages use `.form-success` and `.form-error`.

Still placeholders: prices shown as `[$XX]`, opening hours, street address, email,
booking links (Book Online, Book AR Darts, Join The Club, tier buttons), map embed
and section photos.
