# Example drive script for scripts/render_qt.py (Tubeless). Variables available: app, w, shot, pump, mode.
# Copy and adapt: feed realistic AND hostile content, then screenshot every state that matters.
from PySide6.QtGui import QImage, QColor
from PySide6.QtCore import QBuffer, QByteArray, QIODevice

img = QImage(320, 180, QImage.Format_RGB32); img.fill(QColor("#c0507a"))
ba = QByteArray(); buf = QBuffer(ba); buf.open(QIODevice.WriteOnly); img.save(buf, "PNG")
fmts = [{"format_id": "137", "vcodec": "avc1", "height": 1080, "tbr": 2000, "filesize": 50_000_000},
        {"format_id": "140", "vcodec": "none", "acodec": "mp4a", "abr": 128, "filesize": 4_000_000}]

# 1) normal content
w.on_formats_fetched(fmts, "Short title", 754, bytes(ba), ""); pump()
w.choose_type(0); w.format_combo.setCurrentIndex(0); shot("detail_normal")

# 2) hostile content: 3+ line title, expanded optional section, 6-line error
w.on_formats_fetched(fmts, "A very long video title that keeps going " * 6, 754, bytes(ba), ""); pump()
w.choose_type(0); w.format_combo.setCurrentIndex(0)
w.trim_button.setChecked(True); pump()
w.show_status(w.status, "ERROR: [youtube] abc: " + "Sign in to confirm you are not a bot. " * 6, "error"); pump(5)
shot("detail_long_title_long_error")

# 3) busy state, then a narrow window
w.set_downloading(True); w.progress_bar.setValue(420); shot("busy")
w.set_downloading(False); w.resize(w.minimumWidth(), w.height()); shot("min_width")
