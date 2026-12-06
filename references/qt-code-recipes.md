# Qt / PySide6 Code Recipes (tested patterns)

These patterns were used and rendered headless in a PySide6 app (light and dark). Adapt names to your project. Prefer GUI-free verification (`verification.md`).

## 1. Theme tokens and one stylesheet

```python
LIGHT = {"primary": "#006874", "onPrimary": "#FFFFFF", "primaryContainer": "#97F0FF",
         "onPrimaryContainer": "#001F24", "surface": "#F5FAFB", "onSurface": "#171D1E",
         "onSurfaceVariant": "#3F484A", "surfaceContainer": "#E9EFF0",
         "outline": "#6F797A", "outlineVariant": "#BFC8CA",
         "errorContainer": "#FFDAD6", "onErrorContainer": "#410002"}
DARK = {...}   # generate both with:  python scripts/palette.py palette "#00BCD4" --format python

def is_dark_theme():
    return QApplication.palette().window().color().lightness() < 128

def rgba(hex_color, alpha):                 # alpha 0..1 -> integer 0..255 for QSS
    c = QColor(hex_color)
    return f"rgba({c.red()}, {c.green()}, {c.blue()}, {int(alpha * 255)})"

def blend(base_hex, overlay_hex, alpha):    # pre-blended "state layer"
    b, o = QColor(base_hex), QColor(overlay_hex)
    mix = lambda x, y: round(x * (1 - alpha) + y * alpha)
    return QColor(mix(b.red(), o.red()), mix(b.green(), o.green()), mix(b.blue(), o.blue())).name()

def repolish(w):                            # call after changing a dynamic property
    w.style().unpolish(w); w.style().polish(w)
```

In the window constructor: `self.colors = DARK if is_dark_theme() else LIGHT; self.setStyleSheet(build_stylesheet(self.colors))`. Only the theme dicts and `build_stylesheet` may contain hex values.

## 2. Button variants by dynamic property

```python
btn.setProperty("variant", "filled")        # filled | outlined | text | danger | segL | segR
```
```css
QPushButton { border-radius: 20px; padding: 0 24px; min-height: 40px; font-weight: 500; }
QPushButton[variant="filled"] { background-color: PRIMARY; color: ON_PRIMARY; border: 2px solid transparent; }
QPushButton[variant="filled"]:hover   { background-color: BLEND_8; }
QPushButton[variant="filled"]:pressed { background-color: BLEND_12; }
QPushButton[variant="filled"]:disabled { background-color: rgba(onSurface,12%); color: rgba(onSurface,38%); }
QPushButton[variant]:focus { border: 2px solid ON_SURFACE; }
```
Switch at runtime (e.g. Download to Cancel):
```python
def set_variant(button, variant):
    button.setProperty("variant", variant); repolish(button)
```

## 3. Segmented control (2 to 5 exclusive options)

```python
row = QHBoxLayout(); row.setSpacing(0)
for i, (name, variant) in enumerate((("MP4", "segL"), ("MP3", "segR"))):
    b = QPushButton(name); b.setCheckable(True); b.setProperty("variant", variant)
    b.clicked.connect(lambda _=False, i=i: self.choose_type(i))
    row.addWidget(b, 1); self.type_buttons.append(b)
def sync_type_buttons(self, index):          # also show a check so selection is not color-only
    for i, b in enumerate(self.type_buttons):
        on = i == index; b.setChecked(on); b.setText(("✓ " if on else "") + NAMES[i])
```
Keep a hidden `QComboBox` as the source of truth if existing code reads it. Use `segL`/`segR` styles with only the outer corners rounded and `border-left: none` on the right segment. For more than two options, add a `segM` variant with no rounded corners.

## 4. Card, input pill, logo

```css
QFrame#card { background-color: SURFACE_CONTAINER; border-radius: 16px; }
QFrame#card QLabel { background-color: transparent; }
QLineEdit#url { background-color: SURFACE_CONTAINER; border: 2px solid transparent;
                border-radius: 24px; padding: 0 20px; min-height: 44px; }
QLineEdit#url:focus { border: 2px solid PRIMARY; padding: 0 20px; }
```
Round a thumbnail (crop to fill, then clip):
```python
def rounded_pixmap(source, size, radius):
    scaled = source.scaled(size, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
    out = QPixmap(size); out.fill(Qt.transparent)
    p = QPainter(out); p.setRenderHint(QPainter.Antialiasing)
    path = QPainterPath(); path.addRoundedRect(QRectF(0, 0, size.width(), size.height()), radius, radius)
    p.setClipPath(path)
    p.drawPixmap((size.width() - scaled.width()) // 2, (size.height() - scaled.height()) // 2, scaled)
    p.end(); return out
```
A simple logo mark: draw a filled circle in `primaryContainer` and an arrow/glyph in `onPrimaryContainer` with `QPainter` (rounded pen caps), then `label.setPixmap(...)`.

## 4b. Inline feedback with a tone

```python
def show_status(self, label, text, tone=""):          # tone: "", "error", "success"
    prefix = {"error": "⚠ ", "success": "✓ "}.get(tone, "")
    text = re.sub(r"\x1b\[[0-9;]*m", "", text).replace("ERROR: ", "")   # strip terminal colors
    label.setText(prefix + text[:400]); label.setProperty("tone", tone); repolish(label)
```
```css
QLabel[tone="error"]   { background-color: ERROR_CONTAINER; color: ON_ERROR_CONTAINER; border-radius: 8px; padding: 8px 12px; }
QLabel[tone="success"] { color: PRIMARY; font-weight: 500; }
```
Use `label.setWordWrap(True)` for any label that can show long text.

## 5. Window that grows and shrinks with its content

Problem: a window sized once (for example `adjustSize()` at start) keeps its height when you reveal more content, so widgets get squeezed and overlap. Fix: resize from the layout's real height **after** the layout updates.

```python
def fit_to_content(self):
    layout = self.layout()
    need = max(layout.minimumSize().height(), layout.totalHeightForWidth(self.width()))
    self.resize(self.width(), need)

# when content changes (expand a section, load data, switch page):
QTimer.singleShot(0, self.fit_to_content)       # deferred so the layout has updated
```
Do not use `QLayout.SetMinimumSize` if you also rely on `setMinimumWidth`: the constraint replaces your minimum width.

## 6. Keyboard and focus

```python
def keyPressEvent(self, event):
    if event.key() == Qt.Key_Escape and self.downloading:
        self.cancel_download(); return
    super().keyPressEvent(event)

self.url_input.setFocus()                 # start on the first input
self.type_buttons[0].setFocus()           # move focus to the next logical control after loading
widget.setAccessibleName("Trim start")    # name every field and icon-only control
```
Do not call `setFocus()` on a hidden widget (focus falls to the first focusable widget).

## 7. Qt stylesheet pitfalls (learned the hard way)

- **Custom borders on `QTimeEdit`/`QSpinBox` remove the native arrows.** Leave them native, or supply arrow images for `::up-button`/`::down-button`.
- **Specificity:** `QPushButton[variant="filled"]` beats `QPushButton:focus`. Write focus/hover/pressed rules per variant, or use `QPushButton[variant]:focus` placed **after** the variant rules.
- **ID selectors beat pseudo-class rules:** `QLineEdit#url` overrides `QLineEdit:focus`; add `QLineEdit#url:focus`.
- **A global `QWidget { background-color: ... }` paints every label.** Add `QFrame#card QLabel { background-color: transparent; }` for labels on cards.
- **Dynamic property changes need `unpolish/polish`** to take effect.
- **`QLabel` with word wrap and `setFixedHeight`** will clip; do not fix heights on text.
- **`rgba()` alpha** is an integer 0 to 255 in practice; compute it.
- **Rounded `QLabel` images:** QSS `border-radius` does not clip a pixmap; clip with `QPainterPath` (see above).
- **Font weight 500** only appears if the font has a Medium face; otherwise it falls back to regular or bold.
- **Screenshots:** `QT_QPA_PLATFORM=offscreen` needs no display; `QSystemTrayIcon` and some native dialogs are unavailable there.

## 7b. Layout bugs found by stress testing

- **Wrapped labels inside a `QStackedWidget` (or any page container) do not pass their height to the parent layout.** A long error then squeezes neighbors (a title overlapping a thumbnail). Reserve the height yourself:
  ```python
  def reserve_status_height(self):
      width = max(self.width() - 56, 200)
      self.bottom_stack.setMinimumHeight(self.status.heightForWidth(width) + 4)
  ```
  Call it when the text changes **and** in `resizeEvent` (the wrap width changes when the window narrows).
- **Grow, do not fight the user:** after content changes call `fit_to_content()`; from `resizeEvent` only grow when the window is too short:
  ```python
  def grow_if_needed(self):
      need = max(self.layout().minimumSize().height(), self.layout().totalHeightForWidth(self.width()))
      if self.height() < need: self.resize(self.width(), need)
  ```
- **Cap dynamic titles:** truncate to about 80 characters with an ellipsis, reserve two lines (`setMinimumHeight`), set `setAlignment(Qt.AlignLeft | Qt.AlignTop)`, and put the full text in a tooltip.
- **Fixed-width images in cards** must not exceed the card's inner width at the minimum window width (window min width minus margins minus card padding).

## 8. Patterns to verify in your own app (not rendered in the example)

- **Drag and drop a link/file:** `self.setAcceptDrops(True)`; in `dragEnterEvent` accept `event.mimeData().hasUrls() or hasText()`; in `dropEvent` read `event.mimeData().text()` and put it in the input.
- **Desktop notification when a long task ends and the window is not active:** `QSystemTrayIcon(icon, self).showMessage(title, text)` (create the tray icon once; check `QSystemTrayIcon.isSystemTrayAvailable()`).
- **Persist choices:** `QSettings("Org", "App")` for last folder, last type, window geometry (`saveGeometry/restoreGeometry`).
- **Keep the UI responsive:** run network/disk work in a `QThread` worker and communicate by signals; never block the UI thread.
