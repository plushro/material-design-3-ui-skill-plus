# Localization, RTL and Adaptive Modes

## Text
- Allow **30% or more** growth in translated strings (German, Finnish, Russian often longer); never fix widths on labels or buttons.
- Wrap text; reserve two lines for titles; truncate dynamic text with tooltips.
- No sentence concatenation; use whole-sentence translatable strings with placeholders and plural forms (Qt: `tr()`, `%n`).
- Format dates, times, numbers, currencies and units by locale. Do not hardcode separators.
- No text inside images. Provide fallback fonts for CJK, Arabic, Hebrew, Indic scripts.
- Test with a pseudo-locale (long, accented strings) and one CJK and one RTL sample.

## Right-to-left (Arabic, Hebrew, Persian, Urdu)
- Mirror layout: back arrow, navigation order, progress direction, sidebars, form alignment.
- Do not mirror: media controls, numerals, logos, clocks; mirror only directional icons (arrows, back/forward).
- Qt: `QApplication.setLayoutDirection(Qt.RightToLeft)` to test; use layouts (not absolute positions).

## Text scaling
- Support OS font scaling up to at least 150%; no fixed heights on text; check wrapping and clipping at 150% and 200%.

## High contrast
- Do not rely on subtle tints or shadows for boundaries; keep visible borders on controls and focus.
- Web: honor `prefers-contrast` and `forced-colors`; use system colors in forced-colors mode.
- Desktop: prefer the system palette in approach A/B (`native-and-hybrid.md`).

## Reduced motion
- Honor the OS reduce-motion setting: replace large movement with fades or instant changes, stop looping animations (web: `prefers-reduced-motion`).
- Keep progress feedback (a bar) even without motion.

## Color schemes
- Follow system light/dark unless the user chooses otherwise; offer an override in settings for long-lived apps.
