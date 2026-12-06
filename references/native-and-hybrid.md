# Native Fit, Hybrid and Material: Decide the Look

Material 3 is a design system, not the only correct look. Decide the look **before styling**, and record the decision.

## Required decision (ask first, every time)

Ask: "Should it match your desktop, have its own look, or a mix?" Skip the question only when the user already said, the project already has a look (see "Stay consistent"), or memory has it. Record the answer in your handoff.

| Situation | Default |
|---|---|
| Android app | Material 3 |
| Web or cross-platform product that must look the same everywhere | Material 3 (custom) |
| Utility the user runs on their own desktop (KDE, GNOME, Windows, macOS) | **Native or Hybrid**; Material needs a reason |
| Brand-led or marketing-style app | Custom (M3 tokens fine) |
| User says "own look" / "modern" / "Material" | Material (full custom) |
| User unsure | Hybrid on desktop, Material on web |

## Stay consistent (existing apps)

Before restyling, detect the current look: a global stylesheet or theme dict (custom look), only palette/native controls (native), or a mix. **Extend it, do not replace it**, unless the user asked for a redesign. Reuse existing tokens and component styles; list what you changed.

## Three approaches in Qt

- **A. Native:** platform style and system palette, no global stylesheet. Apply layout, hierarchy, labels and feedback rules only.
- **B. Hybrid (recommended default on a desktop the user lives in):** native controls, colors from `QPalette` roles, plus Material *layout ideas*: one primary action, a card for the item, segmented choice, collapsed options, inline status with icon + text, 24 px margins and a 4 px rhythm.
- **C. Full custom M3:** one stylesheet from generated roles (the Tubeless example). Strongest identity; will not match the desktop theme; you must handle light/dark yourself.

## Hybrid recipe (tested)

Working example: `scripts/example_hybrid_qt.py` (render with `render_qt.py`; screenshots `assets/examples/hybrid_native_light.png` and `hybrid_native_dark.png`).

Rules:
1. No global stylesheet; native controls keep their platform look and behavior.
2. Colors from the palette: surfaces `Window`/`Base`, text `WindowText`/`Text`, secondary text `PlaceholderText`, accent `Highlight`. Never hardcode neutral colors.
3. The **only literal colors** are status colors (error, success), chosen per theme and contrast-checked (`palette.py contrast`).
4. Primary action = the default button (`setDefault(True)`) with a bit more height (36 to 40); Cancel is a normal button.
5. A card = `QFrame` with `autoFillBackground` and the `Base` color from the palette.
6. Segmented choice = checkable buttons in a `QButtonGroup`, spacing 0, with a "✓" on the selected one.
7. Optional controls collapsed behind a `QToolButton` toggle with an arrow.
8. Status = colored text with a symbol prefix, wrapped; reserve height if it sits in a stacked widget.
9. Use the system accent via `QPalette.Highlight`; fonts follow the system (scale titles by size/weight, not by a new font).
10. Verify in light and dark with `render_qt.py`; the offscreen platform shows Fusion, the real KDE/GNOME/Windows look will differ slightly, so tell the user it was not checked on their desktop.

## Platform traits to respect (general)

- **KDE (Breeze):** follows the system color scheme and accent; Ctrl-based shortcuts; menu bar and toolbars are normal for apps; avoid heavy custom chrome.
- **GNOME (Adwaita):** header bar with title and primary action, generous spacing, rounded corners, light/dark and accent from the system; prefer fewer menus.
- **Windows (Fluent):** system accent and Mica-style backgrounds, rounded corners, title bar integration; Ctrl shortcuts.
- **macOS (HIG):** Cmd shortcuts, menu bar at top, sidebar and toolbar patterns, system font.

Check the current official guidelines before claiming platform-specific details; these notes are general orientation, not a spec.

## Practical rules

- Keep standard shortcuts per platform (Ctrl vs Cmd) and standard dialogs (file pickers).
- Respect system font size, dark mode and accent.
- Do not fake native chrome; use the real controls.
- If you ship approach C, say so, and make sure it works in both themes.
