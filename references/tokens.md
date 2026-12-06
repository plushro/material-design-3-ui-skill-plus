# Concrete Token Starter Set

Use this reference when a design or implementation needs real values instead of role names. The table below is an **example** for a teal seed. Do not copy it for another brand: generate a scheme from the product's own seed with `scripts/palette.py palette SEED` (see `color-picking.md`), which also adds secondary, tertiary, surface-container tiers, inverse roles and success/warning/info families, and prints a contrast report. The tool approximates Material Color Utilities; for release-critical branding confirm in Material Theme Builder (m3.material.io/theme-builder). Never present these values as official generated output.

## Color roles (teal seed example)

| Role | Light | Dark |
|---|---|---|
| primary | #006874 | #4FD8EB |
| onPrimary | #FFFFFF | #00363D |
| primaryContainer | #97F0FF | #004F58 |
| onPrimaryContainer | #001F24 | #97F0FF |
| surface | #F5FAFB | #0E1415 |
| onSurface | #171D1E | #DEE3E5 |
| onSurfaceVariant | #3F484A | #BFC8CA |
| surfaceContainer | #E9EFF0 | #1A2122 |
| outline | #6F797A | #899294 |
| outlineVariant | #BFC8CA | #3F484A |
| errorContainer | #FFDAD6 | #93000A |
| onErrorContainer | #410002 | #FFDAD6 |

Plan to add secondary/tertiary, `error`/`onError`, and the other surface-container tones when the UI needs them.

## Type scale (size/line height, weight)

| Role | Large | Medium | Small |
|---|---|---|---|
| Display | 57/64 | 45/52 | 36/44 |
| Headline | 32/40 | 28/36 | 24/32 |
| Title | 22/28 | 16/24 (500) | 14/20 (500) |
| Body | 16/24 | 14/20 | 12/16 |
| Label | 14/20 (500) | 12/16 (500) | 11/16 (500) |

Small tools and desktop utilities usually need only: Headline Small (screen name), Title Medium (item titles), Body Medium (content), Label Medium (field labels, metadata).

## Shape scale

none 0 · extra-small 4 · small 8 · medium 12 · large 16 · extra-large 28 · full (pill).

Typical use: text fields 4, inline error/info containers 8, cards 12, buttons full. Do not give every element the same radius.

## Spacing

Use a 4 px rhythm: 4, 8, 12, 16, 24, 32. Window/page margin 24 to 28 on desktop. Gap between label and its field 4. Gap between related controls 12. Gap between groups 16 to 24.

## Interaction state layers

hover 8% · focus 10% · pressed 10% · dragged 16% (overlay of the content color).
Disabled: content at 38% opacity of onSurface, container at 12% of onSurface.

## Elevation levels

0, 1, 3, 6, 8, 12 dp. Prefer tonal surface roles first; add shadow only for real overlap (menus, dialogs, FABs).

## Status and chart tokens

Generated alongside the main scheme (same four roles each: `main`, `on`, `container`, `onContainer`):

`error`, `success`, `warning`, `info` (light main = tone 40, container = tone 90; dark main = tone 80, container = tone 30).

Chart series: `python scripts/palette.py chart --n 6 --seed SEED --mode light|dark`, or Okabe-Ito for color-blind safety. Gridlines `outlineVariant`; axis text `onSurfaceVariant`.

## Where to go for what

- Pick or generate colors, harmony, image seeds: `color-picking.md`
- Gradients, status, charts, color blindness, dark mode: `color-advanced.md`
- Using tokens in Qt stylesheets: `qt-code-recipes.md`
