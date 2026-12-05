# DESIGN.md: Сладкарница „Принцес“ (version 2)

UXKIN wasn't connected, so this direction is **not** based on other sites. It comes from the shop's own photos:
- Their cakes are **pink, pistachio, chocolate and gold**.
- The sunny hall has colourful tables, **blue and green chairs** and a plant wall.
- Their own Facebook cake shots are styled on **dark chocolate marble with gold lights**.
- Prices are handwritten on **chalkboards**.
- The brand jar has a small **crown**.

The page structure is reused from the Surpriz concept (`../surpriz-site`). The identity is new.

## What changed in version 2 (owner feedback)

- **Stripe removed:** the striped "plank" line under the header, on the footer and on the order card is gone.
- **Colour everywhere:** no plain white or cream sections are left. Every section has its own colour.
- **More modern:**
  - Rounded "sheet" sections that stack over each other.
  - A tile grid with one big tile.
  - Pill labels and a glass header.
  - A rotating badge and a moving band.
- **Motion:** see the Motion section below.
- **New opening photo:** the birthday cake with gold lights replaces the soft window photo.

## Concept: „Витрината и терасата“

The page is a friendly neighbourhood café that also makes serious celebration cakes. Its signature details are:

1. **Chalkboard tag.** A small handwritten (Caveat) label pinned to a photo corner: "по поръчка", "на парче", "солено".
2. **Crown.** A line crown sits above the wordmark. It also appears in the hero badge, the faint watermark on the order card and the footer.
3. **Sheets.** Each section is a coloured sheet with rounded top corners (`--r-sheet`) that overlaps the one before it. The colour change is the section divider, so there are no lines or stripes.

### Section colours, top to bottom

1. Hero: dark photo
2. Band: berry
3. Витрината: rose
4. По поръчка: dark photo
5. Галерия: caramel
6. Празненства: berry-night
7. Мястото: pistachio
8. Отзиви: dark photo
9. Контакти: rose
10. Footer: cocoa

Light tinted sections have a soft white glow in one corner (radial gradients), so they don't look flat.

We avoid purple gradients, gradient text, emoji icons, three identical cards and centring everything.

## Colour

| Token | Value | Role |
|---|---|---|
| `--ink` | #2A1D1A | text, headings. 12.6:1 on rose, caramel and pistachio |
| `--ink-muted` | #5E4A44 | secondary text. 6.4:1 on the tints, 8.3:1 on white |
| `--berry` | #A3213F | **primary**: buttons, links, active chip, band. 5.7:1 on the tints; white on it 7.4:1 |
| `--berry-deep` | #82182F | hover/pressed |
| `--berry-night` | #8E1C37 | the parties section. Cream text 8.5:1, `--gold-soft` 6.3:1 |
| `--rose` | #F7DCE2 | Витрината and Контакти sections |
| `--caramel` | #F2E0C6 | gallery section |
| `--pistachio` | #DEE7CB | the place section; feature icons |
| `--gold` | #C9973A | decoration only (crown, stars). Never text on light |
| `--gold-light` | #E9C77B | gold text on cocoa. 10.2:1 |
| `--gold-soft` | #F2D79A | gold text on berry |
| `--cocoa` | #2B1A16 | dark sections, footer, top bar |
| `--cream` | #FFF9F2 | cards and buttons on dark sections, header glass |

### Photo sections (dark)
These are the hero, custom cakes and reviews sections:
- **Photo:** one of their own photos, blurred in advance (`tools/build_backgrounds.py`). The hero uses the gold-lit birthday cake, custom cakes uses the black and gold jubilee cake, and reviews uses the terrace.
- **Veil:** `--cocoa` at 74%.
- **Colours inside:** `--ink` → cream, `--ink-muted` → #EADBD2, `--berry` → #F6C9D2. Review cards and the order card stay light.
- **Contrast:** all text is at least 4.7:1 against the brightest pixel under it.

### Berry section (parties)
Inside, `--ink` turns cream, `--ink-muted` turns #F9DCE2 and `--berry` turns `--gold-soft`. Buttons are cream with berry text.

## Typography

- **Display: Playfair Display** 600, plus 500 italic for the emphasised half of headlines.
- **Text: Manrope** 400/500/600/700.
- **Hand: Caveat** 600, only for chalk tags, step numbers and one handwritten note per section.

| Token | Size / line height | Use |
|---|---|---|
| `--t-display` | clamp(2.6rem, 5.8vw, 5rem) / 1.04 | hero H1 |
| `--t-h2` | clamp(2.1rem, 4.2vw, 3.5rem) / 1.06 | section titles |
| `--t-h3` | clamp(1.3rem, 1.8vw, 1.55rem) / 1.25 | card titles |
| `--t-quote` | clamp(1.4rem, 2.4vw, 1.95rem) / 1.35 | pull quote (italic) |
| `--t-lead` | 1.1875rem / 1.6 | intros |
| `--t-body` | 1.0625rem / 1.65 | body (17px) |
| `--t-small` | 0.9375rem / 1.5 | meta, captions |
| eyebrow | 0.75rem, 700, +0.14em, uppercase | section label inside a pill |

## Spacing, shape, depth

- **Spacing:** 4-based scale `--s-1`…`--s-10` (4, 8, 12, 16, 24, 32, 48, 64, 96, 128).
- **Section padding:** clamp(72px, 10vw, 128px), plus `--r-sheet` at the bottom for the overlap.
- **Width:** content 1200px; gutters clamp(20px, 5vw, 48px).
- **Radius:**
  - 24px photos, 28px big cards and tiles, 20–22px small cards.
  - `--r-sheet` clamp(28px, 4vw, 56px) for sections.
  - Pills for buttons, chips, tags and eyebrows.
- **Shadows:**
  - `--shadow-card` (soft, two layers) for cards and tiles.
  - A deep drop shadow for big photos on dark sections.

## Components

- **Header:** sticky cream glass (backdrop blur). It gets shorter and gains a soft shadow once the page scrolls. Nav links get an underline that draws in on hover, and the current section is underlined. Below 1200px a menu button opens a panel; its links rise in one after another.
- **Eyebrow:** a pill with a dot, in the section's accent colour.
- **Buttons:**
  - Primary: berry pill, 54px tall, with a coloured shadow. On hover it lifts 2px and the arrow slides.
  - Secondary: outline.
  - On dark sections the primary button is cream.
- **Hero badge:** a cream circle with "ТОРТИ ПО ПОРЪЧКА ✦ ЗА ВСЕКИ ПРАЗНИК ✦" written around it, turning slowly, with a gold crown on berry in the middle.
- **Rating chip:** a cream pill "★ 4,9 · 79 отзива в Google" floating on the hero photo.
- **Slideshow controls:** three progress bars that fill over 6s, plus pause.
- **Band:** a berry strip with what they sell, scrolling slowly. Every other item is gold italic. It pauses on hover.
- **Tiles (bento):** three columns. "Витрината" is 2×2 and five tiles are 1×1. Photo fills the tile, with a dark gradient at the bottom, a white title and a cream chalk tag. On hover the photo zooms, the tile lifts and the arrow button turns white and points up-right. On phones there are two columns; the big tile and the last tile are full width.
- **Chip (gallery filter):** white glass pill. The active one is berry.
- **Gallery item:** 20px radius. On hover the photo zooms and a zoom icon pops in.
- **Feature card:** white glass card with a pistachio icon tile.
- **Reviews:** cream cards. On phones they become a side-scrolling carousel.
- **Footer:** cocoa with the address and links. Their name is huge and outlined in faint gold at the bottom, cut by the bottom edge.
- **Floating call button:** a berry pill on phones and tablets. It appears once you scroll past the hero.

## Motion

All motion is off with `prefers-reduced-motion: reduce`. Then nothing auto-plays and everything shows at once.

- **Hero entrance:**
  - The title rises line by line.
  - The other text fades up.
  - The photo scales in.
  - The badge spins in and the rating chip pops in, then floats gently.
- **Slideshow:** 3 photos cross-fade, each with a slow zoom (Ken Burns). It advances when its progress bar is full and pauses on demand.
- **Scroll reveals:**
  - Text fades up 32px, staggered by its position in the group.
  - Big photos open from a rounded inset (clip-path) while settling from a slight zoom.
  - The line between the order steps draws itself, and the step numbers pop in.
- **Counters:** 4,9 and 100% count up when the reviews come into view.
- **Gallery:** filtered photos pop in one after another, and the lightbox photo scales in.
- **Depth (Chrome and Edge, scroll-linked):** the small party photos and the "по поръчка" tag drift slightly while you scroll.
- **Hovers:** photo zoom, card lift, arrows nudge, and the crown tilts.

## Imagery

- **Sources:** real photos only, from the shop's Google listing (customer uploads) and Facebook page (their own shots, cut from screenshots).
- **Large spots:** these use only the sharpest photos (800px+): the birthday and jubilee cakes, the party table, the display cases and the hall.
- **400px Facebook tiles:** these appear only as thumbnails and small tiles.
- **One place each:** every photo appears once outside the gallery (the gallery shows them all).
- **Before going live:** get the owner's OK and their original files.
- **Private people:** no photos with recognisable customers. Cakes with first names are fine because the shop published them.
- **Icons:** inline SVG line icons, 1.75px stroke, currentColor.
