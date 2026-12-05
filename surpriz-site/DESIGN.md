# DESIGN.md — Бутикови торти „Сюрприз“

Direction chosen without UXKIN references (not connected). It is built from the
studio's own work: 93 photos of hand-made cakes, mostly ivory, lilac and plum
sugar work on a warm marble counter.

## Concept: „Витрина“ (the shop window)

The page behaves like a patisserie window. Cakes are shown under **arched
frames** that echo a glass cake dome, and sections are edged with a **piped
scallop border**, like the icing border on a cake board. These two details are
the only decoration; the photos do the rest.

What makes it catch the eye in the first second:
1. A very large serif headline next to a tall arched photo that slowly changes
   between four signature cakes.
2. One line of the headline swaps the occasion word (сватба → рожден ден → ...).
3. A tilted round "seal" with the real Google rating, like a bakery label.

What we avoid because it reads as generated: gradients, glass blur, emoji
icons, three identical cards, everything centred, gradient text, spinning
badges, parallax, confetti.

## Colour

| Token | Value | Role |
|---|---|---|
| `--cream` | #FBF8F3 | page background |
| `--cream-2` | #F4EDE4 | alternate section background (marble tone) |
| `--paper` | #FFFFFF | cards, lightbox frame |
| `--ink` | #2B2229 | body text, headings (14.5:1 on cream) |
| `--ink-muted` | #6B5E66 | secondary text (5.8:1 on cream) |
| `--ink-faint` | #8A7D85 | large text and decoration only (3.7:1) |
| `--line` | #E6DDD3 | borders, dividers |
| `--plum` | #5A3870 | primary: buttons, links, active filter (8.9:1; white on it 9.4:1) |
| `--plum-deep` | #47295A | hover/pressed primary |
| `--lilac` | #F3ECF5 | tinted panels, seal fill |
| `--lilac-mid` | #C9B8D2 | scallops, focus halo, text on dark (8.3:1 on ink) |
| `--focus` | #5A3870 | 3px focus ring with 2px cream offset |

No dark mode: a cake shop's photos are shot on light backgrounds and read best on cream.

### Photo sections
Three sections sit on a blurred photo of the studio's own cakes: the hero (sugar
flowers), the craft section (a tray of purple cupcakes) and the reviews (purple
sugar flowers). They are the dark beats of the page; everything between them stays
cream, so the page goes light, dark, light as you scroll.

- Images: `img/bg-*.webp`, made by `tools/build_backgrounds.py` with the blur baked in
  (6–16 KB each). Crops keep only cake, because blurred grey walls look dull.
- Veil: `--tint` #2E1B3B at 68% over the photo, fading to solid `--tint` at the top
  and bottom 120px so edges and scallops meet a flat colour.
- Inside `.photo-bg` the tokens are swapped (`--ink` cream, `--ink-muted` #E4DAE8,
  `--plum` #E3D0EE, white focus ring). The smallest text measures at least 4.5:1
  against the brightest point of the photo under it. Review cards keep the light colours.
- Edges: the hero and reviews end in cream scallops (`.scallop-bottom`); the reviews
  start with a dark scallop rising into the order section.

## Typography

- Display: **Cormorant Garamond** 500/600 + 500 italic (self-hosted, Cyrillic + Latin).
- Text: **Manrope** 400/500/600/700 (self-hosted, Cyrillic + Latin).

| Token | Size / line height | Use |
|---|---|---|
| `--t-display` | clamp(2.9rem, 6.4vw, 5.6rem) / 1.0 | hero H1 (Cormorant 500) |
| `--t-h2` | clamp(2.2rem, 4.2vw, 3.4rem) / 1.06 | section titles |
| `--t-h3` | clamp(1.45rem, 2vw, 1.75rem) / 1.2 | card and step titles (Cormorant 600) |
| `--t-quote` | clamp(1.6rem, 2.8vw, 2.25rem) / 1.3 | pull quote (Cormorant italic) |
| `--t-lead` | 1.1875rem / 1.6 | intro paragraphs |
| `--t-body` | 1.0625rem / 1.65 | body (17px) |
| `--t-small` | 0.9375rem / 1.5 | meta, captions |
| `--t-eyebrow` | 0.8125rem / 1.3, 600, +0.14em, uppercase | section labels |

Text columns max 62ch.

## Spacing

4-based scale: 4, 8, 12, 16, 24, 32, 48, 64, 96, 128 (`--s-1` … `--s-10`).
Section padding: clamp(72px, 11vw, 136px) top and bottom. Content width 1200px, gutters clamp(20px, 5vw, 48px).

## Shape and depth

- **Arch**: `border-radius: 50% 50% 0 0 / 34% 34% 0 0` hero; category tiles use a softer `999px 999px 18px 18px` pill-top.
- Radius: 10px small, 16px images, 999px buttons and chips.
- One shadow: `0 24px 48px -28px rgba(43,34,41,.38)` for raised photos only.
- Scallop edge: an SVG mask of semicircles, 28px wide, used at the top of the cream-2 sections.

## Components

- **Button, primary**: plum fill, white text, pill, 48px tall; hover plum-deep and lifts 1px; focus ring; no disabled state needed.
- **Button, secondary**: transparent, plum 1.5px border, plum text; hover lilac fill.
- **Link**: plum, underline offset 3px, thicker underline on hover.
- **Chip (gallery filter)**: pill, line border; active = plum fill, white text; `aria-pressed`.
- **Card (category)**: arch-top photo, Cormorant title, one line of text, whole card is a link.
- **Seal**: 132px circle, lilac fill, dashed plum inner ring, rotated −8°.
- **Navigation**: sticky, cream with 1px line on scroll; on phones a menu button opens a full-width panel.
- **Footer**: ink background, cream text, lilac-mid links.

## Motion (restrained)

| What | How | Timing |
|---|---|---|
| Hero photo | cross-fade between 4 cakes, tiny settle 1.04 → 1 | 6s per cake, 1.2s fade |
| Occasion word | old word slides up and out, new one in | every 2.8s |
| Section reveal | opacity 0 → 1, translateY 18px → 0, once | 700ms, ease-out, 80ms stagger |
| Photo hover | scale 1.035 | 600ms |

With `prefers-reduced-motion: reduce` there is no auto-play, no word swap and no reveal: everything shows at once.

## Imagery and icons

- Real photos only, from the studio's Facebook page (owner's OK needed before going live).
- Original designs only: no licensed characters (Disney, Marvel, Peppa…) and no fashion-brand logos.
- Keep one photo style per row (older marble-counter shots vs newer white-table shots).
- Icons: a handful of inline SVG line icons (phone, mail, pin, clock, facebook), 1.75px stroke, currentColor.
