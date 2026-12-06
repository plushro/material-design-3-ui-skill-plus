# Worked Example: Tubeless (PySide6 YouTube downloader)

A small desktop utility taken from a default-widget look to Material 3 in three rounds. Screenshots are in `assets/examples/` (view them before applying the lessons).

| File | Shows |
|------|-------|
| `tubeless_before_start.png`, `tubeless_before_detail.png` | Original: default Qt controls, bright green Download, tiny folder icon button, thumbnail beside text |
| `tubeless_after_light_start.png`, `tubeless_after_dark_start.png` | Start screen recipe: centered logo, title, helper, pill input, filled Check |
| `tubeless_after_light_detail.png`, `tubeless_after_dark_detail.png` | Media-detail recipe: back and secondary action row, one card, segmented type, quality select, collapsed trim, full-width Download |

## Round 1: semantic M3 pass (visible)

- Replaced scattered hex colors with one role table (light and dark, chosen from the OS palette).
- Button hierarchy: Check/Download filled, Cancel error-container, Back text, "Save as" outlined.
- Persistent labels replaced placeholder-only fields; icon-only folder button became labeled.
- Dialogs for routine success/errors became inline status messages with icon + text.

## Round 2: contrast, type scale, state layers (invisible)

Measured contrast, moved to the M3 type sizes and medium weights, added hover/pressed layers, rounded thumbnail, keyboard focus order and Esc to cancel. All correct, **but the user could not see a difference** ("looks the same"). Lesson: checklists produce polish; a redesign request needs a visible structural change (see the visible-change gate in `verification.md`).

## Round 3: layout recipes (visible)

- Start screen: hero composition (recipe 1).
- Detail screen: one card for the item, 2-option segmented control instead of a dropdown, optional trim hidden until requested (applied only when expanded), full-width primary action, secondary action moved to the top row (recipe 2).
- Result: window height roughly doubled in whitespace use but with far less visual noise; first impression changed completely.

## Round 4: stress testing the finished design

Testing with a 150-character title and a 6-line error found two more bugs that the earlier short-title tests missed: the title overlapped the thumbnail (wrapped text inside a `QStackedWidget` does not pass its height to the layout), and narrowing the window after a long error made it overlap again (the reserved height was stale). Fixes: cap and reserve the title, reserve the status height on text change and on `resizeEvent`, and shrink the thumbnail to fit the card at minimum width. Lesson: always run the hostile-content stress test in `verification.md`.

## Bugs the render step caught

- Window did not grow when the collapsed Trim section opened, so the thumbnail was squeezed and overlapped the next row. Fix: `fit_to_content()` after the layout updates (`qt-code-recipes.md` section 5).
- Focus ring landed on "Back" because focus was set on a hidden combo box. Fix: focus the first visible segmented button.
- Custom borders on the time editors removed their arrows. Fix: leave them native.

## Before/after checklist for similar tools

1. Is there exactly one filled button per screen?
2. Does one element own the focus of each screen (logo + input, or the card)?
3. Are options with 2 to 5 mutually exclusive values a segmented control?
4. Is anything optional collapsed?
5. Are messages inline with icon + text?
6. Does it look correct in light and dark, and survive a long title and a long error?
7. Did you look at the screenshots?

## Hybrid variant

`assets/examples/hybrid_native_light.png` / `hybrid_native_dark.png` show the same detail screen with native controls and the system palette plus Material layout ideas (`scripts/example_hybrid_qt.py`, recipe in `native-and-hybrid.md`). Choose it when the app should blend into the desktop.
