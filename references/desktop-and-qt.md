# Desktop Apps and Qt/PySide (and other non-Android toolkits)

Use this reference when the target is a desktop app, utility, or a toolkit without an official Material library (Qt/PySide, Tkinter, Swing, GTK, Electron without MUI). The goal is to reproduce M3 **semantics and token relationships**, not Android visuals.

Related: `layout-recipes.md` (structure), `qt-code-recipes.md` (tested code), `verification.md` (render and check), `examples-tubeless.md` (worked example).

## 1. Adaptations from the mobile rules

- **Targets:** 48 dp is the touch baseline. For pointer-first desktop apps use a minimum 40 px control height with generous padding; keep 48 for any touch-capable window.
- **Keyboard is primary:** every control reachable by Tab in a logical order, Enter triggers the primary action, Esc cancels or closes, visible focus ring on every control.
- **Window, not device:** design for a resizable window with a sensible minimum size. Text wraps; never fix heights on text containers.
- **System theme:** follow the OS light/dark setting. In Qt: `QApplication.palette().window().color().lightness() < 128`.
- **Native widgets:** keep native behavior where custom styling breaks it (spin boxes lose their arrows when given custom borders). Behavioral consistency beats pixel-perfect styling.
- **Pointer states:** hover is a real state on desktop (8% layer). Show it on every interactive element.

## 2. Window sizing and resize behavior

- Set a **minimum width** (about 440 to 520 for a utility) and let the height follow content.
- When content appears, disappears or changes (expanding a section, loading data, switching pages), **recompute the window height from the layout's real minimum**, deferred until the layout has updated (`QTimer.singleShot(0, ...)`). Sizing the window once at start causes squeezed, overlapping widgets later.
- Remember geometry between runs (`saveGeometry`/`restoreGeometry`) for apps people live in; skip it for one-shot utilities.
- Cap reading width (about 560 to 720) for forms and text; use panes for wider windows (list-detail).
- Provide a layout that is still correct at the minimum size and at 150% font scale.
- Test: open every collapsible section, then shrink the window.

## 3. Menus, shortcuts and commands

- Standard shortcuts: Ctrl+O open, Ctrl+S save, Ctrl+Q quit, Ctrl+, preferences, F1 help, Esc cancel/close, Enter confirm, Ctrl+F find.
- Anything reachable by a shortcut must also be reachable visibly (button or menu). Show the shortcut in the tooltip or menu item.
- Simple tools may need no menu bar; do not add one just to look like an app. Put rare actions in an overflow/"more" menu.
- Destructive shortcuts need confirmation or undo.

## 4. Drag and drop, paste and files

- Accept drops where the user would naturally drop (the input area or the whole window) and show a clear drop state (outline in `primary`, label "Drop to add").
- Always keep the paste path working (Ctrl+V into the field); drop is an enhancement.
- Validate the dropped content and show an inline error if unsupported.
- Remember the last used folder; offer "Save as..." only as a secondary action when a default is acceptable.

## 5. Long tasks, progress and notifications

- Never block the UI thread; run work in a worker and report with signals.
- Show determinate progress when possible, indeterminate otherwise, plus a text stage ("Downloading...", "Converting...").
- The primary button becomes **Cancel** while busy (error-container style); Esc also cancels.
- When a task ends while the window is not focused, send a desktop notification (`QSystemTrayIcon.showMessage` or the OS API). Do not notify for routine in-window actions.
- Show the result inline and offer the next step ("Open folder").

## 6. System tray and background behavior

- Use a tray icon only if the app truly keeps working in the background. Provide a way to quit that is visible (tray menu "Quit").
- Closing the window should not silently keep a process running; ask once or make it a clear setting.
- Provide a tooltip and accessible name for the tray icon.

## 7. Simplicity checklist for small tools

1. One primary action per screen, filled; everything else outlined or text.
2. Hide optional or advanced controls behind a text-button toggle, and apply their values **only when expanded**.
3. Prefer one centered column with 24 to 32 px margins over dense multi-column layouts.
4. Put recoverable errors and routine success **inline**, near the action, with an icon and text. Reserve modal dialogs for blocking decisions.
5. Every field has a persistent label. Placeholder text is a hint only.
6. Use icon + text for buttons unless the icon is universal; if icon-only, give it an accessible name and tooltip.
7. Distinguish Cancel/destructive from the primary action (error-container role).
8. Choose from 2 to 5 exclusive options with a segmented control, not a dropdown.

## 8. Qt/PySide implementation pattern (summary)

- Define `LIGHT` and `DARK` dicts of semantic roles (generate them with `scripts/palette.py`) and build **one** stylesheet from them in a function. No hex values elsewhere.
- Express emphasis with dynamic properties (`variant`, `tone`) and selectors; call `unpolish/polish` after changing them.
- Style focus per variant; ID selectors and attribute selectors override generic pseudo-class rules.
- Use `setAccessibleName`, `setMinimumHeight/Width`, word wrap on text labels.
- See `qt-code-recipes.md` for complete tested snippets and the stylesheet pitfalls list.

## 9. Review questions

- Does it look correct in both OS themes?
- Can the whole task be done with the keyboard alone?
- Is any optional control visible that most users never need?
- Does resizing, expanding a section, a long title or larger fonts clip anything?
- Did you look at screenshots in light and dark?
- Does the design look visibly different from the old one when a redesign was requested?
