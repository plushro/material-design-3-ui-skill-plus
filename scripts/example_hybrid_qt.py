# Hybrid recipe demo: NATIVE controls + SYSTEM palette + Material layout ideas (hierarchy, spacing, feedback).
# No global stylesheet. Colors come from QPalette; only the status color is a literal (chosen per theme).
import sys
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QColor, QFont, QPalette, QPixmap, QPainter
from PySide6.QtWidgets import (QApplication, QButtonGroup, QComboBox, QFrame, QHBoxLayout, QLabel,
                               QProgressBar, QPushButton, QToolButton, QTimeEdit, QVBoxLayout, QWidget)

def is_dark(w):
    return w.palette().window().color().lightness() < 128

def status_color(w, tone):               # the only literal colors; contrast-checked, per theme
    return {"error": "#FFB4AB" if is_dark(w) else "#BA1A1A", "success": "#7FD99A" if is_dark(w) else "#1B6E3A"}.get(tone)

def set_role_color(label, role):
    pal = label.palette(); pal.setColor(QPalette.WindowText, label.palette().color(role)); label.setPalette(pal)

class HybridDemo(QWidget):
    def __init__(self):
        super().__init__()
        self.setMinimumWidth(460)
        root = QVBoxLayout(self); root.setContentsMargins(24, 24, 24, 24); root.setSpacing(12)

        top = QHBoxLayout()
        back = QToolButton(); back.setText("Back"); back.setArrowType(Qt.LeftArrow)
        back.setToolButtonStyle(Qt.ToolButtonTextBesideIcon); back.setAutoRaise(True)
        save = QToolButton(); save.setText("Save as..."); save.setAutoRaise(True)
        top.addWidget(back); top.addStretch(); top.addWidget(save); root.addLayout(top)

        card = QFrame(); card.setFrameShape(QFrame.StyledPanel); card.setAutoFillBackground(True)
        pal = card.palette(); pal.setColor(QPalette.Window, card.palette().color(QPalette.Base)); card.setPalette(pal)
        cl = QVBoxLayout(card); cl.setContentsMargins(16, 16, 16, 16); cl.setSpacing(8)
        thumb = QLabel(); thumb.setFixedHeight(120); thumb.setAlignment(Qt.AlignCenter)
        pm = QPixmap(380, 120); pm.fill(self.palette().color(QPalette.Highlight)); thumb.setPixmap(pm)
        title = QLabel("A video title that can run long and wrap onto a second line"); title.setWordWrap(True)
        f = title.font(); f.setWeight(QFont.DemiBold); f.setPointSizeF(f.pointSizeF() * 1.15); title.setFont(f)
        duration = QLabel("Duration: 12:34"); set_role_color(duration, QPalette.PlaceholderText)
        for wdg in (thumb, title, duration): cl.addWidget(wdg)
        root.addWidget(card)

        seg = QHBoxLayout(); seg.setSpacing(0); group = QButtonGroup(self)
        for i, name in enumerate(("MP4", "MP3")):
            b = QPushButton(("✓ " if i == 0 else "") + name); b.setCheckable(True); b.setChecked(i == 0)
            group.addButton(b, i); seg.addWidget(b, 1)
        group.setExclusive(True); root.addLayout(seg)
        group.idClicked.connect(lambda idx: [b.setText(("✓ " if group.id(b) == idx else "") + ("MP4", "MP3")[group.id(b)]) for b in group.buttons()])

        q = QLabel("Quality"); set_role_color(q, QPalette.PlaceholderText); root.addWidget(q)
        combo = QComboBox(); combo.addItems(["1080p · 51 MB", "720p · 30 MB"]); root.addWidget(combo)

        trim = QToolButton(); trim.setText("Trim video"); trim.setCheckable(True); trim.setAutoRaise(True)
        trim.setArrowType(Qt.DownArrow); trim.setToolButtonStyle(Qt.ToolButtonTextBesideIcon); root.addWidget(trim, alignment=Qt.AlignLeft)
        box = QWidget(); bl = QHBoxLayout(box); bl.setContentsMargins(0, 0, 0, 0)
        for text in ("From", "To"):
            bl.addWidget(QLabel(text)); e = QTimeEdit(); e.setDisplayFormat("HH:mm:ss"); bl.addWidget(e, 1)
        box.setVisible(False); root.addWidget(box)
        trim.toggled.connect(lambda on: (box.setVisible(on), trim.setArrowType(Qt.UpArrow if on else Qt.DownArrow)))

        self.download = QPushButton("Download"); self.download.setDefault(True); self.download.setMinimumHeight(36)
        root.addWidget(self.download)
        self.progress = QProgressBar(); self.progress.setValue(42); root.addWidget(self.progress)
        self.status = QLabel(""); self.status.setWordWrap(True); root.addWidget(self.status)

    def show_status(self, text, tone=""):
        prefix = {"error": "⚠ ", "success": "✓ "}.get(tone, "")
        self.status.setText(prefix + text)
        col = status_color(self, tone)
        pal = self.status.palette()
        pal.setColor(QPalette.WindowText, QColor(col) if col else self.palette().color(QPalette.PlaceholderText))
        self.status.setPalette(pal)

if __name__ == "__main__":
    app = QApplication(sys.argv); w = HybridDemo(); w.show(); sys.exit(app.exec())
