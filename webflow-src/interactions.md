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

# Inner page interactions

Scoped to Memberships, Darts & Pool, Events and Contact. Reduced-motion visitors skip to the
end state.

| Interaction | Trigger | What moves |
| --- | --- | --- |
| Inner pages – Hero intro | Page load | page-hero-bg zooms 1.12 → 1 (2.4s); nav drops in; page-title rises word by word; page-lead fades up |
| Inner pages – Reveal: *class* (9 interactions) | Scroll, element top at 85% | each section-head, step-card, stat, tier, split, faq-item, cta-inner, contact-grid and map-placeholder fades and rises 40px as it enters |
| Card hover lift | Hover | now site-wide, so the Memberships tiers lift too |
| Footer reveal | Scroll | now set on the Footer component, so it runs on every page |

Webflow allows only one scroll trigger per interaction, which is why each revealed class has
its own interaction.
