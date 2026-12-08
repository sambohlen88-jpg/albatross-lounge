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
| Nav, mobile menu, footer (all pages) | Home, Memberships, Darts & Pool, Events, Contact, Leagues | the matching page |
| Home hero | Join The Club | Memberships |
| Home Trackman | Members price card | Memberships |
| Home membership | Select Club / Gold / Platinum | Memberships |
| Home events | Book Your Event / Contact Our Team | Events / Contact |
| Home explore | Book Online (both cards) | Darts & Pool |
| Memberships hero | Compare Memberships / Talk To Our Team | `#tiers` / Contact |
| Memberships tiers and CTA | Select … Membership, Join The Club | Contact |
| Darts & Pool hero and CTA | Plan An Event | Events |
| Events hero and packages | View Packages / Enquire Now | `#packages` / `#enquire` |
| Leagues hero | View The Table / Join The League | `#table` / `#join` |

Still `#`, waiting on the Play Golf page or a booking system: Book A Sim, Book A Simulator,
the public price card, Play Golf links, Book AR Darts, Book A Table, Book Online
(Darts & Pool), View The Menu, Get Directions, email and social links.

## Mobile menu

Below 991px the nav links hide and a menu button (`.nav-toggle`, three bars) shows next to
the phone number. It opens `.mobile-menu`, a full-screen navy panel inside the Nav component
with the logo, a close button (`.nav-close`), the seven page links (`.mobile-link`) and a call
link (`.mobile-phone`). `.nav` sits at z-index 10 and the panel at 100. The panel is
`position: fixed`, so no ancestor of it may be given a transform: the hero intro animations
move `.nav-inner`, not `.nav`.

With seven links the desktop nav is tighter: 15px links, a 20px gap and a phone number that
doesn't wrap from 992px up, back to 17px and 26px from 1280px (Webflow's "large" breakpoint).

Forms (Events enquiry, Contact, Leagues) post to Webflow forms named "Event Enquiry", "Contact"
and "League Application".
Their success and error messages use `.form-success` and `.form-error`.

Still placeholders: prices shown as `[$XX]`, opening hours, street address, email,
booking links (see Links above), map embed
and section photos.

## Leagues page

`leagues/` holds the `/leagues` page: hero, league table, rules, and the application form
(team name; name, email and phone for players 1–2 required, players 3–4 optional).

The table and fixtures come from two CMS collections:

- **League Teams**: one item per team (Name).
- **League Fixtures**: Week (number), Date, Home Team and Away Team (references to League
  Teams), Home Score and Away Score. Scores stay blank until the match is played.

On the page, two hidden Collection Lists inside `.league-data` (display none) write every team
and fixture out as data attributes (`.lg-team[data-team]`,
`.lg-fx[data-week][data-date][data-home][data-away][data-hs][data-as]`). An HTML Embed
(`leagues/embed/league-embed.html`, built from `league.js` and `league-embed.css`) reads them
in the browser and fills in:

- **Standings**: P, W, D, L, +/- and Pts. A fixture counts once both scores are numbers.
  3 points for a win, 1 for a draw. Ties break on points difference, then points scored.
- **Week N Fixtures**: the lowest week with an unplayed fixture. A result entered early shows
  its score there.
- **Week N Results**: the latest played week before the current one.
- When every fixture has a score: "Season Complete" and the leader is named.

To update results an admin opens CMS → League Fixtures, fills in Home Score and Away Score,
and publishes. Nothing else needs touching: the table recalculates and the fixtures move on
to the next week once all of a week's scores are in. A Collection List shows at most 100 items,
so a season can hold up to 100 fixtures.

`leagues/embed/sample-data.html` mirrors the rendered CMS lists for the local preview only.
The CMS currently holds six sample teams and 15 sample fixtures (weeks 1–2 played); replace
them before launch. Bracketed text on the page (season name, start date, match night, entry
fee, format details) is placeholder.

