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
The Play Golf page has not been built yet; its nav, mobile menu and footer links still point to `#`.

## Links

The HTML here uses the Webflow page paths; the build script rewrites them to the preview
files. In Webflow they are set as page links (Memberships' Compare button is a `#tiers` URL).

| Where | Button | Goes to |
| --- | --- | --- |
| Nav, mobile menu, footer (all pages) | Home, Memberships, Darts & Pool, Events, Contact | the matching page |
| Home hero | Join The Club | Memberships |
| Home Trackman | Members price card | Memberships |
| Home membership | Select Club / Gold / Platinum | Memberships |
| Home events | Book Your Event / Contact Our Team | Events / Contact |
| Home explore | Book Online (both cards) | Darts & Pool |
| Memberships hero | Compare Memberships / Talk To Our Team | `#tiers` / Contact |
| Memberships tiers and CTA | Select … Membership, Join The Club | Contact |
| Darts & Pool hero and CTA | Plan An Event | Events |
| Events hero and packages | View Packages / Enquire Now | `#packages` / `#enquire` |

Still `#`, waiting on the Play Golf page or a booking system: Book A Sim, Book A Simulator,
the public price card, Play Golf links, Book AR Darts, Book A Table, Book Online
(Darts & Pool), View The Menu, Get Directions, email and social links.

## Mobile menu

Below 991px the nav links hide and a menu button (`.nav-toggle`, three bars) shows next to
the phone number. It opens `.mobile-menu`, a full-screen navy panel inside the Nav component
with the logo, a close button (`.nav-close`), the six page links (`.mobile-link`) and a call
link (`.mobile-phone`). `.nav` sits at z-index 10 and the panel at 100. The panel is
`position: fixed`, so no ancestor of it may be given a transform: the hero intro animations
move `.nav-inner`, not `.nav`.

Forms (Events enquiry, Contact) post to Webflow forms named "Event Enquiry" and "Contact".
Their success and error messages use `.form-success` and `.form-error`.

Still placeholders: prices shown as `[$XX]`, opening hours, street address, email,
booking links (see Links above), map embed
and section photos.
