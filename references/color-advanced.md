# Advanced Color: Gradients, Status Colors, Charts, Color Vision, Dark Mode

Use with `color-picking.md`. Tool: `scripts/palette.py`.

## 1. Gradients

M3 expresses depth with **tonal surfaces**, not gradients. Gradients are allowed for decorative and brand moments only.

**Acceptable:** hero/marketing backgrounds, splash/onboarding art, illustration, a large decorative header, media scrims (dark-to-transparent over photos for legible text), loading shimmer.

**Avoid:** buttons and controls (use flat roles), text containers, status/error areas, anything that carries meaning, charts where the gradient implies data.

**How to build a good one**
1. Use **two or three stops** from the same color family: for example primary tone 40 to primary tone 80, or seed to its analogous neighbor (about 30 degrees of hue apart).
2. Interpolate in **OKLab**, not raw RGB. RGB blends between distant hues pass through muddy gray; OKLab stays clean.
   ```bash
   python scripts/palette.py gradient "#006874" "#97F0FF" --steps 5
   ```
   The tool prints stops, a CSS `linear-gradient(...)` and a Qt `qlineargradient(...)` string.
3. Keep the lightness and chroma change modest; big jumps look cheap.
4. Direction: 135 degrees (top-left to bottom-right) feels natural; use vertical for scrims.
5. **Text on a gradient:** compute contrast against the *worst* stop behind the text, and require 4.5:1 there. If you cannot, put the text on a flat container or add a scrim.
6. Dark theme needs its own stops (tone 20 to tone 40, lower chroma). Do not reuse the light gradient.
7. Large smooth gradients can band. Keep them subtle or split into two overlapping layers.

## 2. Status colors (success, warning, info, error)

M3 ships `error`; real apps also need the others. The generator produces `success`, `warning` and `info` families with the same four roles as primary (`main`, `on`, `container`, `onContainer`), with hues gently pulled toward the seed (harmonized, up to 15 degrees) so they feel related but stay recognizable.

| Status | Container use | Always pair with |
|--------|---------------|------------------|
| error | failed action, validation, blocked state | warning icon + text, recovery action |
| warning | caution, irreversible soon, degraded | triangle icon + text |
| info | neutral notice, tip, progress note | info icon + text |
| success | completed, saved | check icon + text |

Rules:
- Banner/inline message: container fill + onContainer text + leading icon. For small text-only success, `success` main color on `surface` is fine.
- **Never rely on color alone**: always icon or text prefix (the Tubeless app prefixes "⚠ " and "✓ ").
- Do not use the brand color for status meaning. Keep error red distinguishable from a red/orange brand by hue and by icon.
- Check pairs: the tool's report covers all `on*` on container/main pairs in both themes.

## 3. Charts and data visualization

Pick the palette type by the data:

| Data | Palette | How |
|------|---------|-----|
| Categories (no order), up to 6 to 8 | **Categorical** | `python scripts/palette.py chart --n 6 --seed "#00BCD4"` or the color-blind-safe Okabe-Ito set `chart --n 8 --safe` |
| Ordered low to high | **Sequential** | one hue, lightness steps: `gradient` between tone 90 and tone 30 of one family |
| Above/below a midpoint | **Diverging** | two distinct hues with a neutral midpoint (for example info blue to neutral to warning orange) |
| One series matters | **Highlight** | everything `outline`/gray, the focus series in `primary` |

Okabe-Ito (color-blind-safe categorical): `#E69F00 #56B4E9 #009E73 #F0E442 #0072B2 #D55E00 #CC79A7 #000000`.

Rules:
- More than 6 to 8 categories: group, filter, or use small multiples. Never rely on a 12-color rainbow.
- **Direct labels** on lines/bars beat legends; otherwise legend order matches visual order.
- Add a second encoding (marker shape, dash pattern, direct label) for any series that must be told apart.
- Gridlines `outlineVariant`, axis text `onSurfaceVariant`, chart background `surface` or `surfaceContainer`.
- Dark mode: lighter, slightly less saturated series colors (the generator raises lightness for `--mode dark`).
- Provide a text/table alternative for important charts.
- Contrast: graphical objects need 3:1 against the chart background.

## 4. Color vision deficiency (color blindness)

About 1 in 12 men and 1 in 200 women have a color-vision deficiency, most often red/green (deutan/protan). Tritan (blue/yellow) is rare.

- **Never encode meaning by hue alone.** Add icon, text, position, pattern or label.
- Differ in **lightness** as well as hue; lightness differences survive every deficiency.
- Avoid pairing red with green, blue with purple, or green with brown as the only distinction.
- Check: 
  ```bash
  python scripts/palette.py cvd "#D55E00" "#009E73"      # simulated colors
  python scripts/palette.py chart --n 6 --seed "#00BCD4"  # reports closest pair under each deficiency
  ```
  The report prints the smallest perceptual difference (OKLab, scaled by 100) between any two series under normal vision and each deficiency. Targets used by the tool: at least 10 normally and at least 6 under simulation; below that, add direct labels or patterns, or use `--safe`.

## 5. Dark theme color rules

- Surfaces are tone 4 to 24 neutrals, not pure black. Text is tone 90 (`onSurface`), not pure white.
- Accents move to **tone 80** (lighter, less saturated) so they glow less and keep contrast.
- Depth comes from surface tone steps (`surfaceContainerLow` to `Highest`), not shadows.
- Reduce brightness of large images or add a scrim; avoid large saturated areas.
- Re-check every pair in dark; passing in light does not imply passing in dark.

## 6. State layers and opacity

Interaction states overlay the content color on the container:

| State | Overlay opacity |
|-------|-----------------|
| hover | 8% |
| focus | 10% |
| pressed | 10% to 12% |
| dragged | 16% |
| disabled content | 38% of `onSurface`; disabled container 12% of `onSurface` |

Toolkits that cannot layer overlays (Qt stylesheets) approximate them by pre-blending: `blend(container, onContainer, 0.08)` (see `qt-code-recipes.md`). Do not signal state by hue shift.

## 7. Quick decision list

- Need a palette: seed + `palette`.
- Need accent colors for art: `harmony`.
- Need a smooth blend: `gradient` (OKLab).
- Need statuses: use the generated success/warning/info/error families.
- Need chart colors: `chart` or Okabe-Ito, with direct labels.
- Need to prove accessibility: `contrast`, and the palette report.
