# Бутикови торти „Сюрприз“ — website concept

A one-page website in Bulgarian for the cake studio at ул. „Адам Мицкевич“ 3а, Sofia.
Made as a pitch for the owner: **not published anywhere**, and marked `noindex`.

- **To look at it:** open `preview/surpriz-preview.html` in any browser (one file, everything inside).
- **The real site:** `index.html` + `css/` + `js/` + `img/` + `fonts/`. Upload these to any static host.

## Before it goes live
- Get the owner's OK to use their photos and customers' reviews (taken from their public Facebook and Google pages).
- Ask for a price list if they want prices shown (the site says "price on request").
- Remove the "Концепция за нов уебсайт…" line in the footer and the `noindex` meta tag.
- Optional: the Cyrillic shows the Bulgarian letter forms (д like g, т like m) because the page is `lang="bg"`. For Russian-style forms, set `font-feature-settings: "locl" 0` on `body`.

## Editing
- Copy and layout: `src/index.src.html`; captions: `tools/captions.json`.
- Rebuild: `python3 tools/build_images.py` (only when photos change), then `python3 tools/build_html.py`, then `python3 tools/build_preview.py`.
- Design rules: `DESIGN.md`. Source photos and notes: `materials/`.
