"""Look of the Big Sky GUI: the rastering GUI's light theme, copied (colour tokens, font roles, one
stylesheet), so the lab's GUIs read as one family. Copied from GUIs/rastering/theme.py, not imported:
this repo stands alone.

Start-up order (HugeSkyController.pyw):
    bigsky_style.setup_high_dpi()      # before the QApplication exists
    app = QApplication(sys.argv)
    bigsky_style.apply(app)

A widget picks a font role with the dynamic property "role" (set in GuiBigSkyWidget.ui or in code):
    label.setProperty("role", "heading")
The state badges (LAMPS, SHUTTER, ...) get their colour from SingleLaserController._setLabelColor.
"""

# Colour tokens (rastering theme.py LIGHT).
#   ground  window ground      panel  raised panels / buttons   well  inputs, the log
#   ink     text               label  secondary text            dim   disabled text
#   rule    1 px separators    hover  pointer-over fill         edge  border of a live box or button
#   path    selection
T = {
    "ground": "#E9E7E3",
    "panel": "#F6F5F2",
    "well": "#FFFFFF",
    "ink": "#1B1C1F",
    "label": "#5B5750",
    "dim": "#A29E97",
    "rule": "#C8C4BD",
    "edge": "#857F77",
    "hover": "#ECEAE5",
    "path": "#0B6E9E",
}

# Font roles: (face, size in pt, weight); section headings are the QGroupBox rule below.
# Faces: display = Bahnschrift (headings, the state badges),
# sans = Segoe UI (everything else), mono = Cascadia Mono (the logs).
ROLES = {
    "body": ("sans", 10.0, 400),
    "small": ("sans", 9.0, 400),
    "title": ("display", 16.0, 600),
    "state": ("display", 11.0, 600),
    "job": ("display", 12.0, 400),
    "log": ("mono", 9.5, 400),
}

_FACE_CHOICES = {
    "sans": ("Segoe UI",),
    "display": ("Bahnschrift", "Segoe UI"),
    "mono": ("Cascadia Mono", "Cascadia Code", "Consolas", "Courier New"),
}


def setup_high_dpi():
    """Scale the GUI on the 150 % 4K monitors (device pixel ratio 1.5). Must run before the
    QApplication exists; Qt ignores it after. The same four settings as rastering's
    theme.setup_high_dpi()."""
    from PyQt5 import QtCore, QtGui
    if QtCore.QCoreApplication.instance() is not None:
        raise RuntimeError("bigsky_style.setup_high_dpi() must run before the QApplication exists")
    QtCore.QCoreApplication.setAttribute(QtCore.Qt.AA_EnableHighDpiScaling, True)
    QtCore.QCoreApplication.setAttribute(QtCore.Qt.AA_UseHighDpiPixmaps, True)
    QtGui.QGuiApplication.setHighDpiScaleFactorRoundingPolicy(
        QtCore.Qt.HighDpiScaleFactorRoundingPolicy.PassThrough)


def _faces():
    from PyQt5.QtGui import QFontDatabase
    families = set(QFontDatabase().families())
    return {key: next((f for f in choices if f in families), choices[-1])
            for key, choices in _FACE_CHOICES.items()}


def build_qss(faces):
    t = T
    roles = "\n".join(
        '*[role="%s"] { font-family: "%s"; font-size: %spt; font-weight: %d; }'
        % (name, faces[face], pt, weight) for name, (face, pt, weight) in ROLES.items())
    return """
QMainWindow { background: %(ground)s; }
QToolTip { background: %(panel)s; color: %(ink)s; border: 1px solid %(rule)s; padding: 4px 6px; }
""" % t + roles + """
*[role="small"] { color: %(label)s; }
*[role="small"]:disabled { color: %(dim)s; }

QTabWidget::pane { border: 1px solid %(rule)s; background: %(panel)s; top: -1px; }
QTabBar::tab { background: %(ground)s; border: 1px solid %(rule)s; border-bottom: none;
               padding: 5px 12px; margin-right: 2px; }
QTabBar::tab:selected { background: %(panel)s; }
QTabBar::tab:!selected:hover { background: %(hover)s; }

QGroupBox {
    border: none; border-top: 1px solid %(rule)s;
    margin-top: 22px; padding-top: 4px;
    font-family: "%(display)s"; font-size: 11.5pt;
}
QGroupBox::title {
    subcontrol-origin: margin; subcontrol-position: top left;
    left: 0px; top: 2px; padding: 0px; color: %(ink)s;
}

QPushButton {
    background: %(panel)s; color: %(ink)s;
    border: 1px solid %(edge)s; border-radius: 3px;
    padding: 5px 12px; min-height: 18px;
}
QPushButton:hover { background: %(hover)s; border-color: %(label)s; }
QPushButton:pressed { background: %(well)s; border: 2px solid %(ink)s; padding: 4px 11px; }
QPushButton:focus { border: 2px solid %(ink)s; padding: 4px 11px; }
QPushButton:checked { background: %(ink)s; color: %(well)s; border: 2px solid %(ink)s; padding: 4px 11px; }
QPushButton:disabled { color: %(dim)s; background: %(ground)s; border-color: %(rule)s; }

QLineEdit {
    background: %(well)s; color: %(ink)s;
    border: 1px solid %(edge)s; border-radius: 3px;
    padding: 4px 6px; min-height: 18px;
    selection-background-color: %(path)s; selection-color: %(well)s;
}
QLineEdit:hover { border-color: %(label)s; }
QLineEdit:focus { border: 2px solid %(ink)s; padding: 3px 5px; }
QLineEdit:disabled { color: %(dim)s; background: %(ground)s; border-color: %(rule)s; }

QCheckBox, QRadioButton { spacing: 8px; }
QCheckBox:disabled, QRadioButton:disabled { color: %(dim)s; }
QRadioButton::indicator { width: 14px; height: 14px; border: 1px solid %(edge)s; border-radius: 8px; background: %(well)s; }
QRadioButton::indicator:disabled { border-color: %(rule)s; background: %(ground)s; }
QRadioButton::indicator:checked {
    background: qradialgradient(cx: 0.5, cy: 0.5, radius: 0.5, fx: 0.5, fy: 0.5,
                                stop: 0 %(ink)s, stop: 0.55 %(ink)s, stop: 0.6 %(well)s, stop: 1 %(well)s);
}
QRadioButton::indicator:checked:disabled {
    background: qradialgradient(cx: 0.5, cy: 0.5, radius: 0.5, fx: 0.5, fy: 0.5,
                                stop: 0 %(dim)s, stop: 0.55 %(dim)s, stop: 0.6 %(ground)s, stop: 1 %(ground)s);
}

/* Spin boxes keep Fusion's own drawing (a stylesheet rule on them loses the arrows). */
QTextBrowser, QTextEdit { background: %(well)s; border: 1px solid %(rule)s; border-radius: 3px; }
QScrollBar:vertical { background: transparent; width: 10px; margin: 0px; }
QScrollBar::handle:vertical { background: %(edge)s; min-height: 28px; border-radius: 4px; margin: 1px; }
QScrollBar:horizontal { background: transparent; height: 10px; margin: 0px; }
QScrollBar::handle:horizontal { background: %(edge)s; min-width: 28px; border-radius: 4px; margin: 1px; }
QScrollBar::add-line, QScrollBar::sub-line { width: 0px; height: 0px; }
QScrollBar::add-page, QScrollBar::sub-page { background: transparent; }
""" % dict(t, display=faces["display"])


def apply(app):
    """Fusion style, the light palette, Segoe UI 10 pt, and the stylesheet."""
    from PyQt5 import QtGui, QtWidgets
    app.setStyle(QtWidgets.QStyleFactory.create("Fusion"))
    faces = _faces()
    c = QtGui.QColor
    pal = QtGui.QPalette()
    for role, key in ((QtGui.QPalette.Window, "ground"), (QtGui.QPalette.WindowText, "ink"),
                      (QtGui.QPalette.Base, "well"), (QtGui.QPalette.AlternateBase, "panel"),
                      (QtGui.QPalette.Text, "ink"), (QtGui.QPalette.Button, "panel"),
                      (QtGui.QPalette.ButtonText, "ink"), (QtGui.QPalette.ToolTipBase, "panel"),
                      (QtGui.QPalette.ToolTipText, "ink"), (QtGui.QPalette.Highlight, "path"),
                      (QtGui.QPalette.HighlightedText, "well"), (QtGui.QPalette.PlaceholderText, "dim")):
        pal.setColor(role, c(T[key]))
    for role in (QtGui.QPalette.Text, QtGui.QPalette.ButtonText, QtGui.QPalette.WindowText):
        pal.setColor(QtGui.QPalette.Disabled, role, c(T["dim"]))
    pal.setColor(QtGui.QPalette.Disabled, QtGui.QPalette.Base, c(T["ground"]))   # a disabled box is grey
    app.setPalette(pal)
    f = QtGui.QFont(faces["sans"])
    f.setPointSizeF(ROLES["body"][1])
    app.setFont(f)
    app.setStyleSheet(build_qss(faces))
