#!/usr/bin/env python3
"""
Render a PySide6 app headless and save screenshots (light and dark), optionally driving it into states.

Usage:
  python scripts/render_qt.py APP.py --class MainWindow [--out shots] [--mode light|dark|both] [--drive drive.py]

How it works:
  - Loads APP.py WITHOUT starting the event loop (cuts the source at the first top-level
    `app = QApplication(` or `if __name__`).
  - Sets QT_QPA_PLATFORM=offscreen, creates QApplication (dark palette for dark mode), creates the window class.
  - Saves <out>/start_<mode>.png, then runs --drive (if given) and saves any shot("name") calls.

Drive script variables:  app, w (the window), shot(name), pump(n=3), plus everything defined in APP.py (ns).
Use it to test: long titles, long errors, expanded sections, busy/error states, window resize.
See scripts/example_drive_tubeless.py.
"""
import argparse, os, re, sys

def full_palette(mode, QPalette, QColor):
    """Complete light/dark palette so native-looking and palette-driven apps render correctly."""
    c = ({"Window": "#202326", "WindowText": "#eff0f1", "Base": "#1b1e20", "AlternateBase": "#232629",
          "Text": "#eff0f1", "Button": "#2a2e32", "ButtonText": "#eff0f1", "PlaceholderText": "#a0a4a8",
          "Highlight": "#3daee9", "HighlightedText": "#ffffff", "Link": "#58b8ee", "Mid": "#4a4f54"}
         if mode == "dark" else
         {"Window": "#fafafa", "WindowText": "#1b1b1b", "Base": "#ffffff", "AlternateBase": "#f0f0f0",
          "Text": "#1b1b1b", "Button": "#efefef", "ButtonText": "#1b1b1b", "PlaceholderText": "#707070",
          "Highlight": "#3daee9", "HighlightedText": "#ffffff", "Link": "#1d6fa5", "Mid": "#b8bcc0"})
    pal = QPalette()
    for role, hx in c.items():
        pal.setColor(getattr(QPalette, role), QColor(hx))
    return pal

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("app_file"); ap.add_argument("--class", dest="cls", required=True)
    ap.add_argument("--out", default="shots"); ap.add_argument("--mode", choices=["light", "dark", "both"], default="both")
    ap.add_argument("--drive"); ap.add_argument("--size")
    a = ap.parse_args()
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    os.makedirs(a.out, exist_ok=True)
    src = open(a.app_file, encoding="utf-8").read()
    m = re.search(r"^(app\s*=\s*QApplication\(|if\s+__name__)", src, re.M)
    if m:
        src = src[:m.start()]
    ns = {"__name__": "app_module", "__file__": a.app_file}
    sys.path.insert(0, os.path.dirname(os.path.abspath(a.app_file)))
    exec(compile(src, a.app_file, "exec"), ns)
    try:
        from PySide6.QtWidgets import QApplication
        from PySide6.QtGui import QPalette, QColor
    except ImportError:
        sys.exit("PySide6 is required: pip install PySide6")
    app = QApplication.instance() or QApplication(sys.argv)
    modes = ["light", "dark"] if a.mode == "both" else [a.mode]
    for mode in modes:
        app.setPalette(full_palette(mode, QPalette, QColor))
        w = ns[a.cls]()
        if a.size:
            w.resize(*[int(x) for x in a.size.lower().split("x")])
        w.show()
        def pump(n=3):
            for _ in range(n):
                app.processEvents()
        def shot(name, _mode=mode, _w=w):
            pump()
            path = os.path.join(a.out, f"{name}_{_mode}.png")
            _w.grab().save(path)
            print("saved", path, f"{_w.width()}x{_w.height()}")
        pump(); shot("start")
        if a.drive:
            dns = dict(ns); dns.update(app=app, w=w, shot=shot, pump=pump, mode=mode)
            exec(compile(open(a.drive, encoding="utf-8").read(), a.drive, "exec"), dns)
        w.close()

if __name__ == "__main__":
    main()
