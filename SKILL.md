---
name: material-design-3-ui
description: Design, redesign or review UI/UX with Material Design 3 (layouts, palettes, contrast, UX writing, testing) on web, mobile, desktop and Qt. Asks what you want if unclear. Use for nicer UI requests.
metadata:
  version: 1.7.0
---

# Material Design 3 UI + UX

Read this file first. For anything else read INDEX.md (one line per file) or use a task bundle below. Never read all references.

## Step 0: what does the user want?

If the request is vague (an uploaded file with no instructions, "improve this", "help with my UI"), ask first with tappable options (ask_user_input_v0 allows 2 to 4 options per question; otherwise list them numbered):
1. Q1 "What do you want to do?": Redesign or improve a screen / Make a color palette / Review for problems / Something else.
2. If "Something else": Improve button labels and error messages / Plan user testing / You decide (I review and suggest).
Skip the menu when the request is already clear ("make this UI nicer" = redesign). Map the choice to a task bundle: redesign = A, palette = C, review = D, text = F, testing = G, you decide = D then suggest A, F, G. If the user picks "You decide", review the file, then offer the 2 or 3 most valuable next actions.

## Step 1 (required): decide the look, then record it

Ask unless already known (conversation, code, memory): "Match your desktop, own look, or a mix?" Include "You decide". Record the answer in the handoff.
- Defaults: Android = Material. Web or cross-platform product = Material. Utility on the user's own desktop (KDE, GNOME, Windows, macOS) = Native or Hybrid; Material needs a reason. User says own look/modern/Material = Material.
- Stay consistent: if the app already has a look (global stylesheet, theme dict, native controls), extend it. Replace it only on a redesign request. Reuse existing tokens.
- Details and the tested hybrid recipe: references/native-and-hybrid.md.

## Core rules

Do:
- Ask 3 to 5 cheap questions when users/goals are unknown (references/ux-discovery.md). Unanswered = labeled assumption; never block.
- Structure first (layout recipe), then style. One focal element per screen.
- One filled primary action per screen; Cancel/destructive looks different. 2 to 5 exclusive choices = segmented control, not dropdown.
- Hide optional controls; apply their values only when expanded.
- Semantic color roles only; palettes from one seed (scripts/palette.py). No literal neutral hex in screens.
- Cover states: default, hover, focus, pressed, disabled, loading, error, empty, success.
- Errors and routine success inline: icon + text + recovery. Dialogs only for blocking decisions.
- Contrast: text 4.5:1, UI boundaries 3:1. Never color alone for meaning. Visible focus ring. Names on icon-only controls.
- Render and look (light, dark, hostile content) before saying done.

Don't: add radii/pastels/shadows and call it Material; card every section; round everything; use chips/FABs/tabs as generic controls; put gradients on controls, status or text; apply Material blindly on a desktop where fitting the OS matters.

## Core numbers (cheat card)

- Spacing rhythm 4: 4, 8, 12, 16, 24, 32. Window margin 24 to 32. Label-to-field 4. Related controls 12. Groups 16 to 24.
- Type (px): headline 24, title 16 (weight 500), body 14, label 12. Min 12. Line length 45 to 75 chars.
- Shape: fields 4, inline messages 8, cards 16, thumbnails 12, buttons full (height/2).
- Control height: 40 pointer desktop, 48 touch/primary. Window min width about 460 to 520.
- State layers: hover 8%, focus 10%, pressed 10 to 12%; disabled content 38%, disabled container 12%.
- Surfaces: page `surface`, one `surfaceContainer` tier for cards. One accent (`primary`) used sparingly.
- Light accents tone 40 on tone 100 text; dark accents tone 80 on tone 20; surfaces dark tone 6 to 12.
- Hostile-content test: 150+ char title, 6-line error, every optional section open, min width, resize after content change, empty value.

## Task bundles (load exactly these)

| Task | Load |
|---|---|
| A. Redesign / "nicer" / "simpler" app screen | ux-discovery, native-and-hybrid, layout-recipes, tokens (+palette.py if own look), verification |
| B. New app or screen | A + component-selection (+ navigation / forms-and-input if needed) + ux-core |
| C. Colors / theme / gradients / charts | color-picking, color-advanced, accessibility, palette.py |
| D. Review / audit existing UI | ux-core, accessibility, anti-patterns, audit.py, verification |
| E. Qt/PySide implementation | native-and-hybrid (hybrid) or qt-code-recipes (custom), desktop-and-qt, render_qt.py |
| F. UI text only | ux-core (writing section) |
| G. User testing | usability-test-kit + assets/usability-test-sheet.html |
| H. Web / CSS | web-css-recipes, layout-recipes, tokens |
| I. Tables, queues, pickers, onboarding | components-advanced, component-selection |
| J. Fonts, icons, logo, images | type-icons-imagery |
| K. Translation, RTL, text scale, high contrast | localization, accessibility |
All paths are under references/ unless stated. Anything not listed: use INDEX.md.

## Tools (run, do not read)

- `python scripts/palette.py palette SEED` scheme + contrast report; also contrast, harmony, gradient, from-image, chart, cvd, convert.
- `python scripts/audit.py PATH` literal colors, fixed sizes, dialogs, missing names, stacked-widget wrap risk. Cannot see layout bugs.
- `python scripts/render_qt.py APP.py --class Window --drive drive.py` headless light/dark screenshots + state driving.

## Workflow

0. Intent (above). 1. Look decision (above) and discovery. 2. Structure (recipe). 3. Theme (native palette, or seed -> palette.py). 4. Components, states, UX text, accessibility. 5. Build. 6. Verify: render light/dark, hostile-content test, audit.py, visible-change gate. 7. Review with ux-core; recommend a 3-person test for important decisions. 8. Self-check and hand off.

## Visible-change gate (redesign / "nicer" / "simpler")

At least 3 of 5 must change visibly vs before: layout structure, component types, hierarchy, surface/color treatment, identity. Fewer = polish only: apply a layout recipe. If the user says "looks the same", admit it was subtle and deliver a clearly different version. Skip only for explicit small tweaks. These thresholds are heuristics.

## Self-check before finishing (required)

1. Name the bundle you used; confirm each file was read, or state why skipped. 2. Look decision and assumptions are in the handoff. 3. Screenshots viewed, stress test passed.
Score 0/1/2 with evidence: task clarity, hierarchy, component semantics, token discipline (audit.py), adaptive (2 sizes), states/feedback, accessibility (numbers, keyboard), UX text, restraint, visual result. Any 0 in semantics, states or accessibility blocks approval; no evidence = max 1.

## Handoff

Look decision; assumptions; layout; theme roles; component map; states; UX text; accessibility; motion (only if meaningful); implementation notes; verification note (rendered, measured, not checked: e.g. "not checked on your real desktop theme"). When asked to build, deliver working code.

## Platform

Android/Compose: androidx.compose.material3, verify API claims. Web/desktop/Qt: reproduce M3 semantics and token relationships, keep native accessibility and input conventions.
