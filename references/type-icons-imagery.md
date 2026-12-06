# Typography, Icons and Imagery (in depth)

Use after the basic scale in `typography.md` / `tokens.md`.

## Typography

Use after the basic scale in `typography.md` / `tokens.md`.

### Choosing fonts

- Start with the **system UI font** (fast, familiar, localized, hinted): Segoe UI Variable (Windows), SF (Apple), Roboto/Noto Sans or Cantarell/Inter on Linux/Android.
- Add one brand font only with a reason. Maximum **2 families**, use weight and size for hierarchy instead.
- Bundle fonts only with a suitable license (for example SIL OFL fonts); keep a fallback stack.
- Qt: load bundled fonts with `QFontDatabase.addApplicationFont(path)`; then use the family name in the stylesheet.

### Scale and rhythm

- Use a small scale (4 to 6 sizes). Utility apps: 12 / 14 / 16 / 24.
- Body 14 to 16 px; minimum 12 px; line height 1.4 to 1.6 for body, tighter for headings.
- Weights: 400 body, 500 titles/labels/buttons, 700 only for emphasis. 500 renders only if the font has a Medium face.
- Line length 45 to 75 characters for reading text; do not let paragraphs span a wide window.

### Details that look professional

- **Tabular numbers** for columns, timers, sizes (CSS `font-variant-numeric: tabular-nums`; in Qt choose a font with tabular figures or right-align numbers).
- Align baselines in rows (label next to value).
- Sentence case; avoid long all-caps text; letter-spacing only for small caps labels.
- Truncate with an ellipsis and tooltip; never clip mid-glyph; reserve space for 2 lines of titles.
- Dark theme: slightly lighter text weight and not pure white.
- Do not stretch or fake bold/italic; use real font faces.

### Languages

- Provide fallbacks for CJK, Arabic, Hebrew, Devanagari; test mixed-script strings.
- Arabic/Hebrew are RTL (see `localization.md`); do not use letter-spacing on them.

## Icons, logos and imagery

### Icons

- Use **one icon set and one style** (for example Material Symbols: outlined, rounded or sharp; Apache 2.0 license). Do not mix filled and outlined randomly.
- Sizes: 20 (dense), 24 (default), 40 (feature). Align to the pixel grid; optical center, not just bounding box.
- Use icon + text for important actions. Icon-only is acceptable only for universal icons (close, search, settings) and needs an accessible name and tooltip.
- Meaning is conventional: down arrow + tray = download, folder = location, trash = delete, check = done, warning triangle = caution. Do not invent metaphors.
- Color: icons use the text/role color (`onSurfaceVariant`, `primary`), never an unrelated hue.
- Qt: use SVG icons; recolor by painting with `QPainter` composition mode `SourceIn` using the current role color so icons follow light/dark.

### App icon and logo mark

- Simple geometric glyph on a solid or tonal shape; recognizable at 16 px and 512 px.
- Provide SVG plus PNG sizes (16, 32, 48, 64, 128, 256, 512).
- One or two colors from the palette; no fine detail, no text.
- In the UI, a logo mark can be a glyph on a `primaryContainer` circle (see the Tubeless start screen).

### Imagery

- Fix aspect ratios (16:9 video, 1:1 avatar, 4:3 photo); crop to fill and center; round corners 12 px inside cards.
- Placeholder: neutral surface tone, not a broken-image glyph.
- Text over images needs a scrim (dark-to-transparent) so contrast stays at least 4.5:1.
- Alt text or accessible description for informative images; none for decoration.
- Illustrations: one style, limited palette taken from the theme, used sparingly (empty states, onboarding).
