# Picking, Generating and Matching Colors

Use this reference when the task involves choosing a brand/seed color, building a palette, matching a logo, or exporting colors for a toolkit. The command-line helper is `scripts/palette.py` (Python 3.8+, standard library only; Pillow optional for images).

## Workflow

1. **Choose a seed** (a single brand-ish color).
2. **Pick a variant** (how colorful the UI should be).
3. **Generate** the light and dark scheme and read the contrast report.
4. **Adjust** the seed or variant if a check fails, or if the result feels wrong.
5. **Export** to the target (CSS variables, Python dict, Compose, JSON).
6. **Look at it** in a real screen (see `verification.md`).

```bash
python scripts/palette.py palette "#00BCD4" --variant tonal --format python
python scripts/palette.py palette "#6750A4" --format css --mode light
python scripts/palette.py from-image logo.png --n 4
python scripts/palette.py contrast "#FFFFFF" "#006874"
```

The tool builds tones whose luminance matches Material's tone scale (tone 40 vs tone 100 pairs reach about 4.5:1), then assigns the standard M3 roles: primary/secondary/tertiary families, error, surfaces (dim, bright, five container levels), outlines, inverse roles, plus **success, warning and info** families. It is an approximation of Material Color Utilities; confirm in Material Theme Builder (m3.material.io/theme-builder) for release-critical branding.

## Choosing a seed

Start from, in this order:

1. **The user's existing brand color or logo.** Use `from-image` to list candidates; take the most saturated large area, not the background.
2. **The product's mood and domain.** If nothing exists, choose by the table below, then confirm with the user.
3. **What the color must live next to.** Avoid a seed that collides with status colors (a red brand makes error states ambiguous; a green brand blurs success).

| Mood / domain | Seed hue family | Notes |
|---------------|-----------------|-------|
| Trust, finance, enterprise | Blue (OKLCH hue 240 to 265) | Safe, but generic; add a distinct tertiary |
| Calm, health, utility | Teal / cyan (190 to 215) | Good for tools; reads clean in light and dark |
| Growth, eco, money-positive | Green (140 to 160) | Do not reuse for success semantics without differentiating |
| Creative, premium | Violet / purple (290 to 320) | M3's default family |
| Energy, food, sport | Orange / red-orange (30 to 55) | Keep error red clearly different |
| Playful, consumer | Pink / magenta (330 to 360) | Use `vibrant` sparingly |
| Neutral, editorial, dev tools | Gray with a hint of hue | Use the `neutral` variant |

Rules of thumb: choose a seed with moderate lightness (OKLCH L 0.5 to 0.75) and chroma 0.08 to 0.20. Seeds that are near-white, near-black or fluorescent produce flat or harsh schemes.

## Variants

| Variant | Behavior | Use when |
|---------|----------|----------|
| `tonal` (default) | Calm, medium chroma, M3-like | Most apps; UI should not shout |
| `vibrant` | Higher chroma for primary and tertiary | Playful, consumer, marketing-led |
| `fidelity` | Keeps the seed's own chroma | The brand color must stay recognizable |
| `neutral` | Almost gray with a whisper of hue | Editorial, pro tools, documents |

## Matching colors (harmony)

```bash
python scripts/palette.py harmony "#00BCD4" --scheme analogous
```

| Scheme | Result | Use for |
|--------|--------|---------|
| analogous (+/-30 deg) | Calm, cohesive | Gradients, illustration, secondary accents |
| complementary (+180) | Maximum contrast in hue | One strong accent against the seed; use small areas |
| split (150/210) | Contrast with less tension | Accent plus supporting hue |
| triadic (120/240) | Lively, balanced | Charts, playful brands |
| tetradic | Rich but hard to control | Illustration only |
| monochrome | One hue, different lightness | Dense tools, backgrounds |

In M3 you rarely need harmony for the UI itself: the generated secondary and tertiary families already supply controlled accent hues. Use harmony for illustration, charts and marketing assets.

## Reading and converting formats

```bash
python scripts/palette.py convert "#00BCD4"   # hex, rgb, hsl, oklch, luminance
```

- **Hex / RGB:** what toolkits consume.
- **HSL:** familiar, but lightness is not perceptual (equal L does not look equally light across hues). Do not build palettes by changing HSL lightness.
- **OKLCH:** perceptual lightness, chroma and hue. Use it to compare colors and to build gradients and chart palettes.
- **Tone (CIE L*):** Material's lightness scale (0 to 100). A 40-point tone gap gives about 3:1 contrast and a 50-point gap about 4.5:1.

Export targets from the script: `--format css | python | compose | json`. For Qt, use `python` and feed the dict into the stylesheet builder (`qt-code-recipes.md`). For Android, prefer a Theme Builder export when available. For Flutter/others, take the JSON and map names.

## Dynamic color

Use platform dynamic color (Android 12+, some desktop/OS accents) when the user wants the UI to follow their wallpaper or system accent. Keep a static fallback scheme from a seed for older systems and for brand-critical screens.

## Anti-patterns

- Hand-picking many unrelated hex values instead of one seed + generated roles.
- Using the brand color as a large background (it should be an accent; surfaces stay neutral).
- Changing HSL lightness to make "light" and "dark" variants (use tone-based roles).
- A pure `#000000` / `#FFFFFF` page background in dark/light themes (use surface roles; pure white-on-black glares).
- Reusing the same role for decoration and for meaning (e.g. error red for a promo badge).
