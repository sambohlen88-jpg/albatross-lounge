# Homepage interactions (Webflow IX3)

All are scoped to the Home page. Reduced-motion visitors skip straight to the end state
(reveals) or get no motion (parallax, hover).

| Interaction | Trigger | What moves |
| --- | --- | --- |
| Home – Hero intro | Page load | hero-bg zooms 1.12 → 1 (2.6s); nav drops in; logo fades up; h1 rises word by word; features fade; buttons rise |
| Home – Hero parallax | Scroll (scrub), hero top → hero bottom | hero-bg drifts down 18% |
| Home – Trackman reveal | Scroll, section top at 70% | trackman-text rises; price-card stagger |
| Home – Club reveal | Scroll, section top at 70% | section-head rises; tier stagger |
| Home – Events reveal | Scroll, section top at 65% | events-panel slides in from left |
| Home – Explore reveal | Scroll, section top at 70% | heading rises; explore-card stagger |
| Home – Footer reveal | Scroll, footer-grid top at 90% | footer-col stagger |
| Card hover lift | Hover on price-card, tier, explore-card | lifts 8px, settles back on leave |

When the hero video is added, keep it inside `.hero-bg` (or give the video element the
same position) so the zoom and parallax keep working.
