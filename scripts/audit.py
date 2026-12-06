#!/usr/bin/env python3
"""
Quick UI source audit for the material-design-3-ui skill. Standard library only.

Usage: python scripts/audit.py PATH [PATH...]     (files or folders; .py .css .scss .html .js .ts .tsx .jsx .kt .qss .xml)

Reports (heuristics, review each hit; layout bugs still need render_qt.py):
  - literal colors (#RGB/#RRGGBB) OUTSIDE theme-token definitions
  - fixed sizes that can clip text (Qt setFixedHeight/Width/Size, CSS height in px on text containers is not checked)
  - modal dialogs used for routine messages (QMessageBox information/warning/critical)
  - icon-only buttons without accessible names (Qt: setIcon with no text and no setAccessibleName nearby)
  - stylesheets/colors applied per widget (setStyleSheet count)
Exit code 1 when any literal color is found outside the theme block, else 0.
"""
import os, re, sys

EXT = {".py", ".css", ".scss", ".html", ".js", ".ts", ".tsx", ".jsx", ".kt", ".qss", ".xml"}
HEX = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
TOKEN_LINE = re.compile(r"""^\s*["']?[A-Za-z][A-Za-z0-9_-]*["']?\s*[:=]\s*["']#|^\s*--[\w-]+\s*:|val\s+\w+\s*=\s*Color\(|^\s*["'][\w]+["']\s*:\s*["']#""")
THEME_NAMES = re.compile(r"\b(LIGHT|DARK|PALETTE|THEME|COLORS?|TOKENS?)\b\s*=")

def files(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
        else:
            for root, dirs, fs in os.walk(p):
                dirs[:] = [d for d in dirs if d not in {".git", "node_modules", "__pycache__", "venv", ".venv"}]
                for f in fs:
                    if os.path.splitext(f)[1] in EXT:
                        yield os.path.join(root, f)

def audit(path):
    try:
        lines = open(path, encoding="utf-8", errors="ignore").read().splitlines()
    except OSError:
        return [], []
    literal, other = [], []
    in_theme = 0
    for i, line in enumerate(lines, 1):
        if THEME_NAMES.search(line) and "{" in line:
            in_theme = line.count("{") - line.count("}")
            continue
        if in_theme > 0:
            in_theme += line.count("{") - line.count("}")
            continue
        for m in HEX.finditer(line):
            if TOKEN_LINE.search(line):
                continue
            literal.append((i, m.group(0), line.strip()[:90]))
        if re.search(r"setFixed(Height|Width|Size)\(", line):
            other.append((i, "fixed size can clip text/scaling", line.strip()[:90]))
        if re.search(r"QMessageBox\.(information|warning|critical)\(", line):
            other.append((i, "modal dialog: use inline status unless it blocks a decision", line.strip()[:90]))
        if "setStyleSheet(" in line:
            other.append((i, "per-widget stylesheet (prefer one theme stylesheet)", line.strip()[:90]))
        if re.search(r"\.setIcon\(", line):
            ctx = "\n".join(lines[max(0, i - 6):i + 6])
            if "setAccessibleName" not in ctx and re.search(r'QPushButton\(\s*\)|QToolButton\(', ctx):
                other.append((i, "icon-only control: add accessible name + tooltip", line.strip()[:90]))
    text = "\n".join(lines)
    if "QStackedWidget" in text and "setWordWrap(True)" in text and "heightForWidth" not in text:
        other.append((0, "wrapped text inside QStackedWidget: its height is not passed to the layout; reserve it (see qt-code-recipes.md)", path))
    if re.search(r"Q(LineEdit|ComboBox|PushButton|TimeEdit)\(", text) and "setAccessibleName" not in text:
        other.append((0, "no accessible names set anywhere (name fields and icon-only controls)", path))
    if "fit_to_content" not in text and re.search(r"setVisible\(|\.hide\(\)|\.show\(\)", text) and "adjustSize" not in text and "QWidget" in text:
        other.append((0, "content shows/hides but the window never re-fits (check squeezed layouts after expanding sections)", path))
    return literal, other

def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    total_literal = 0
    for f in files(sys.argv[1:]):
        lit, oth = audit(f)
        if not lit and not oth:
            continue
        print(f"\n{f}")
        for i, h, t in lit[:25]:
            print(f"  L{i:<4} literal color {h}: {t}")
        if len(lit) > 25:
            print(f"  ... {len(lit) - 25} more literal colors")
        for i, msg, t in oth[:15]:
            print(f"  L{i:<4} {msg}: {t}")
        total_literal += len(lit)
    print(f"\nliteral colors outside theme blocks: {total_literal}")
    sys.exit(1 if total_literal else 0)

if __name__ == "__main__":
    main()
