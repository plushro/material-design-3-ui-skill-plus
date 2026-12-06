# Verification: Render It, Look at It, Prove It

A UI is not done when the code looks right. It is done when you have **looked at the result** in the states that matter. Use this reference for every UI task that produces runnable code, and before any final approval.

## 1. Render and look (required when you can run code)

Always capture screenshots of: each main screen, **light and dark**, the busy/error states, and one large-text or narrow-window case when relevant. Then view them.

### Qt / PySide6 (headless)
```python
import os, sys
os.environ["QT_QPA_PLATFORM"] = "offscreen"
from PySide6.QtWidgets import QApplication
app = QApplication(sys.argv)
w = MainWindow(); w.show(); app.processEvents()
w.grab().save("shot_start.png")
# drive state, then process events again before grabbing
```
- Skip the line that starts the event loop (`app.exec()`); import the module without running it, or guard the entry point with `if __name__ == "__main__":`.
- To test dark, set the application palette window color dark **before** creating the window.
- Call `app.processEvents()` after any change that resizes or toggles visibility (timers such as `QTimer.singleShot(0, ...)` need it to fire).
- Feed fake data (a generated PNG as a thumbnail, a long title, a long error) to expose wrapping and clipping.

### Web
Use a headless browser (Playwright/Puppeteer) to screenshot at 360, 768 and 1280 wide, light and dark (`prefers-color-scheme`), with real-length content.

### Other toolkits
Use the toolkit's off-screen or screenshot facility. If none exists, say plainly that the visual check was not possible and list what was verified by reading code only.

Native/hybrid apps: render with `render_qt.py` too (it applies a full light/dark palette); the offscreen platform shows the Fusion style, so say the real desktop theme was not checked.

### Hostile-content stress test (required)

Realistic short data hides layout bugs. Always also render with:
- a **3+ line title** (about 150 to 250 characters) and a title with no spaces;
- a **5 to 6 line error message**;
- every optional/collapsible section **open**, then close it again;
- the window at its **minimum width** and after a **resize following a content change** (a long error shown, then narrowed);
- 150% font scale when possible;
- an empty value and a very long single word.
Look for overlap, clipping, squeezed widgets, and a window that does not grow or shrink with its content.

Qt: `python scripts/render_qt.py APP.py --class Window --drive drive.py` renders light and dark and runs your state script (see `scripts/example_drive_tubeless.py`). `scripts/audit.py` catches code smells but **not** layout bugs: only screenshots do.

## 2. Visible-change gate (stops invisible polish)

A request like "make it nicer / simpler / more modern" must produce a result a person can **see** is different within one second. Before delivering, compare before and after screenshots side by side and answer:

| Dimension | Changed visibly? |
|-----------|------------------|
| Layout structure (composition, alignment, centering, grouping) | |
| Component types (dropdown -> segmented control, icon-only -> labeled, plain rows -> one card) | |
| Hierarchy (one clear primary action, one focal element) | |
| Surface/color treatment (background tiers, accent usage, state colors) | |
| Identity (logo mark, type scale, imagery, empty states) | |

**Note:** the gate (3 of 5), the contrast and color-blind thresholds, and the audit checks are practical heuristics, not standards.

**Rule:** for a restyle or redesign request, at least **three** dimensions must change visibly. If fewer, you produced polish, not a redesign: escalate by applying a layout recipe (`layout-recipes.md`) before delivering.

If the user says "it looks the same", treat that as a failed delivery, not a misunderstanding. Say plainly that the previous change was subtle, then make a clearly different version. Do not defend the earlier version.

Exception: when the user explicitly asks for "small tweaks" or "keep the layout", subtle is correct. State that you kept the structure.

## 3. Evidence for the self-audit

Scores need evidence, otherwise they drift upward. For each category write what proves it:

| Category | Acceptable evidence |
|----------|---------------------|
| Task clarity | name the single primary action on each screen |
| Hierarchy | name the focal element; screenshot reviewed |
| Component semantics | list each control and why that component |
| Token discipline | no literal colors outside the theme block (grep result) |
| Adaptive behavior | screenshots at two window sizes |
| States & feedback | screenshots or code paths for loading, error, success, disabled, cancel |
| Accessibility | contrast numbers (`scripts/palette.py contrast` or `palette`), keyboard path, accessible names |
| Expressive restraint | how many elements are emphasized (should be few) |

A category with no evidence scores 0 or 1, not 2.

## 4. Mechanical checks worth running

- **Source audit:** `python scripts/audit.py PATH` lists literal colors outside theme blocks, fixed sizes that clip, modal dialogs used for routine messages, per-widget stylesheets and unnamed icon-only controls. A clean run (0 literal colors) is the evidence for the Token discipline score.

- **Contrast:** `python scripts/palette.py contrast FG BG`, or generate a scheme and read the "Contrast checks" block. Text 4.5:1, large text and UI boundaries 3:1.
- **Literal colors:** search the source for hex literals outside the theme definition.
- **Keyboard path:** can the whole task be done with Tab, Enter and Esc? Is the focus ring visible on every control?
- **Resize:** open the optional/advanced section and shrink the window. Does anything clip or overlap? (A fixed window height with expanding content is a common defect: size the window from the layout's real minimum height after the content changes.)
- **Text scale:** simulate larger fonts; nothing may clip.
- **Long content:** a 120-character title, a 300-character error, an empty value.

## 5. Report what you verified

Finish with a short verification note: which screens and themes you looked at, what you measured, and anything you could not check. Do not claim a real-world flow (downloads, payments, network) works if you only rendered the UI.
