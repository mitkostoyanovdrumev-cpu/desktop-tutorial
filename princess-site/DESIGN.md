# DESIGN.md: Сладкарница „Принцес“

UXKIN wasn't connected, so this direction is **not** based on other sites. It comes from the shop's own photos:
- The sunny café has **painted plank tables in raspberry red, cream, slate and blue**, blue and green chairs and a plant wall.
- The display cases are full of cakes.
- Their own Facebook cake shots are styled on **dark chocolate marble with gold**.
- Prices and specials are handwritten on **chalkboards**.
- The brand jar has a small **crown**.

The page structure is reused from the Surpriz concept (`../surpriz-site`). The identity is new.

## Concept: „Витрината и терасата“

The page is a friendly neighbourhood café that also makes serious celebration cakes. It has three signature details and no other decoration:

1. **Chalkboard tag.** A small cocoa label with handwritten cream text, like their real chalkboards. It labels photos: "днес във витрината", "по поръчка", "без захар". Use at most one tag per photo and a few per section.
2. **Plank stripe.** A 6px band of uneven stripes in the table colours. It appears in three places: under the header, above the footer and at the top of the order card.
3. **Crown.** A tiny line crown sits above the wordmark and is reused as the bullet on the hero seal. That's all.

The rhythm alternates light and dark sections: light café, **dark chocolate** photo sections (hero, custom cakes, reviews), then light again.

We avoid gradients by habit, glass blur, emoji icons, three identical cards, centring everything, gradient text, parallax and confetti.

## Colour

| Token | Value | Role |
|---|---|---|
| `--cream` | #FFF9F2 | page background (warm, sunny) |
| `--cream-2` | #F8EEE3 | alternate sections |
| `--paper` | #FFFFFF | cards, chips |
| `--ink` | #2A1D1A | text, headings. 15.6:1 on cream |
| `--ink-muted` | #6B5750 | secondary text. 6.5:1 on cream |
| `--line` | #EBDDD0 | borders, dividers |
| `--berry` | #A3213F | **primary**: buttons, links, active chip. 7.1:1 on cream; white on it 7.4:1 |
| `--berry-deep` | #82182F | hover/pressed |
| `--blush` | #FBEAEC | tinted panels, chip hover |
| `--gold` | #C9973A | decoration only (crown, stars, seal ring). Never text on light |
| `--gold-light` | #E9C77B | gold text on cocoa. 10.2:1 |
| `--cocoa` | #2B1A16 | dark sections, chalk tags, footer |
| `--focus` | #A3213F | 3px ring, 2px offset (white inside dark sections) |

Plank colours (stripe only): #A3213F, #F3E6D8, #5E6B73, #2F5E8C, #D9C2A7.

### Photo sections (dark)
These are the hero, custom cakes and reviews sections:
- **Photo:** one of their own photos, blurred in advance (`tools/build_backgrounds.py`).
- **Veil:** `--cocoa` at 72%, fading to solid cocoa over the top and bottom 120px.
- **Colours inside:** `--ink` → cream, `--ink-muted` → #EADBD2, `--berry` → #F6C9D2 (blush pink for links), white focus ring. Review cards stay light.
- **Contrast:** all text is at least 4.5:1 against the brightest pixel under it.

## Typography

- **Display: Playfair Display** 600, plus 500 italic for the emphasised half of headlines. It's a classic pastry-shop serif with full Cyrillic.
- **Text: Manrope** 400/500/600/700.
- **Hand: Caveat** 600, only for chalk tags and one handwritten note per section. Never body text.

| Token | Size / line height | Use |
|---|---|---|
| `--t-display` | clamp(2.6rem, 5.8vw, 5rem) / 1.04 | hero H1 |
| `--t-h2` | clamp(2rem, 3.8vw, 3.1rem) / 1.1 | section titles |
| `--t-h3` | clamp(1.3rem, 1.8vw, 1.55rem) / 1.25 | card titles (Playfair 600) |
| `--t-quote` | clamp(1.4rem, 2.4vw, 1.95rem) / 1.35 | pull quote (Playfair italic) |
| `--t-lead` | 1.1875rem / 1.6 | intros |
| `--t-body` | 1.0625rem / 1.65 | body (17px) |
| `--t-small` | 0.9375rem / 1.5 | meta, captions |
| `--t-eyebrow` | 0.8125rem / 1.3, 700, +0.14em, uppercase | section labels |
| `--t-hand` | 1.35rem / 1 | chalk tags (Caveat 600) |

Text columns max 62ch.

## Spacing, shape, depth

- **Spacing:** 4-based scale `--s-1`…`--s-10` (4, 8, 12, 16, 24, 32, 48, 64, 96, 128).
- **Section padding:** clamp(72px, 10vw, 128px).
- **Width:** content 1200px; gutters clamp(20px, 5vw, 48px).
- **Radius:** 10px small, 18px photos, 999px buttons, chips and tags.
- **Shadow:** a single one, `0 24px 48px -28px rgba(42,29,26,.42)`, used on raised photos only.

## Components

- **Buttons:**
  - Primary: berry, white text, pill, 52px tall (44px small). Hover berry-deep and lift 1px.
  - Secondary: berry outline.
  - On dark sections: cream fill with cocoa text, or a white outline.
- **Chip (gallery filter):** paper with a line border. Active is berry with white text. Uses `aria-pressed`.
- **Chalk tag:** cocoa pill with Caveat cream text, slightly rotated (−3°), pinned to a photo corner. On the big photo in a dark section it flips to cream with berry text (`.chalk--media`) so it still stands out.
- **Category tile:** square photo with 18px radius, a chalk tag with the name, one line of text below. The whole tile is a link to the gallery filter.
- **Seal:** 124px cream circle with a gold dashed ring, pinned to the hero photo and rotated −8°: crown, "торти", "по поръчка" in berry Caveat, "за всеки празник". Its colours are fixed, because it sits inside a dark `.photo-bg` section.
- **Nav:** sticky cream bar with the plank stripe under it. On phones a menu button opens a full-width panel.
- **Footer:** cocoa with cream text and gold-light links. The plank stripe sits on top.

## Motion

- **Hero:** four photos cross-fade every 6s.
- **Sections:** content reveals once on scroll (700ms, ease-out).
- **Photos:** scale to 1.035 on hover.
- **Reduced motion:** nothing auto-plays and everything shows at once.

## Imagery

- **Sources:** real photos only, from the shop's Google listing (customer uploads) and Facebook page (their own shots, cut from screenshots).
- **Placement:** the Facebook tiles are ~400px, so they appear only as gallery and category thumbnails. The large spots use 800px+ photos.
- **Before going live:** get the owner's OK and their original files.
- **Private people:** no photos with recognisable customers. Cakes with first names are fine because the shop published them, but keep them small.
- **Icons:** inline SVG line icons, 1.75px stroke, currentColor.
