"""What each control does, in one place: the hover text (tool tip) of each widget and the Help
window (menu Help) are both built from SECTIONS, so a note is edited once. The window itself
shows only names, values and buttons; the notes live here.

SECTIONS: (anchor, heading, [(objectName or None, what it is called on screen, note), ...]).
An objectName gets the note as its tool tip (apply_tooltips); None is a note for the Help window
only. "{not_lasers}" is filled in by the hub (HugeSkyController.NOT_LASERS).
"""

from PyQt5 import QtCore, QtWidgets

SECTIONS = [
    ("start", "Start and stop", [
        ("overallStatusLabel", "OVERALL",
         "What this tab last sent; the laser is not asked. DISCONNECTED: the serial link is "
         "down, and the tab tries to reconnect every 5 s."),
        ("temperatureStatusLabel", "TEMP",
         "Read from the laser (>cg) every 60 s; the time under it is the last read. "
         "COLD below 37 °C, WARMING from 37 °C, OK from 39 °C."),
        ("warmupButton", "Warm up",
         "Standby (>s), lamp trigger internal (>lpm0), lamps on (>a). The shutter stays closed."),
        ("startLasingButton", "Arm external",
         "Standby (>s), lamp trigger external (>lpm1), Q-switch trigger internal (>qsm0), "
         "lamps on (>a), shutter open (>r1), Q-switch on (>pq). The laser then fires on each "
         "external lamp trigger."),
        ("fullStopButton", "Full stop",
         "Standby (>s): the lamps stop, the shutter closes, the Q-switch is off. Sent whatever "
         "the badges show."),
        (None, "A job that fails",
         "Arm, warm up and full stop stop at the first step the laser does not answer, and the "
         "laser log names that step."),
        ("keepWarmCheckBox", "Keep warm",
         "The lamps fire by themselves. Below 37 °C the tab runs one warm-up, then none until "
         "the laser was back at 39 °C. A laser with lamps, shutter and Q-switch all on is left "
         "alone. The temperature is read every 60 s. BLACS can tick this box too."),
    ]),
    ("steps", "Step by step", [
        ("lampStatusLabel", "LAMPS, SHUTTER, Q-SWITCH",
         "What this tab last sent; the laser is not asked."),
        ("lampToggleButton", "Lamps on / Lamps off",
         "Lamps on is >a. Lamps off is standby (>s): the lamps stop, and the badges then show "
         "the shutter closed and the Q-switch off."),
        ("shutterToggleButton", "Open / Close shutter",
         ">r1 opens, >r0 closes. Needs the lamps on."),
        ("qSwitchToggleButton", "Q-switch on / off",
         ">pq starts, >sq stops. Needs the lamps on and the shutter open."),
        ("singlePulseButton", "Single pulse",
         "One Q-switch pulse (>oq). Needs lamps and shutter on, Q-switch off and the Q-switch "
         "trigger internal."),
    ]),
    ("settings", "Triggers, pulse rate and voltage", [
        ("qSwitchLabel", "Q-switch trigger",
         "Internal >qsm0, burst >qsm1, external >qsm2. Changes only in standby: the choices are "
         "grey while the lamps are on."),
        ("flashLampLabel", "Lamp trigger",
         "Internal >lpm0, external >lpm1. Changes only in standby: the choices are grey while "
         "the lamps are on."),
        ("FrequencyLabel", "Pulse rate",
         "The lamp rate on the internal trigger (>f); grey with the external lamp trigger. "
         "Enter in the box does what Set rate does. The box then shows the laser's answer."),
        ("flashLampVoltageLabel", "Lamp voltage",
         "Sets the lamp voltage (>vmo), 500 to 1400 V. Enter in the box does what Set voltage "
         "does. The box then shows the laser's read-back."),
        ("flashLampEnergyLabel", "Lamp energy",
         "Read from the laser (>ene) when the tab opens and at the next temperature read after a voltage change."),
        ("PowerEstimateLabel", "Power at 10 Hz",
         "An estimate from the lamp voltage and the calibration file in CalibrationFiles "
         "(the laser's own file, else the default one). The laser is not asked."),
        ("laserSaveButton", "Save configuration in laser",
         ">sav1: the laser stores its present configuration. Works while Type commands is on."),
    ]),
    ("log", "Laser log and typed commands", [
        ("terminalOutputTextBrowser", "Laser log",
         "Every command this tab sends and the laser's answer. Red lines name a failed step."),
        ("toggleInputButton", "Type commands",
         "While on, all controls above but Save configuration are locked (BLACS requests still "
         "run). Switching it off puts the laser in standby (>s) and reads it back."),
        ("terminalInputLineEdit", "Command box",
         "A Big Sky command without the >, for example cg. Enter sends it. The full list is in "
         "CommandsForBigSky.pdf."),
        (None, "Closing",
         "Closing a laser tab (its x) or the window puts that laser in standby (>s)."),
    ]),
    ("home", "Home tab", [
        ("refreshButton", "Scan COM ports for lasers",
         "Writes >sn to every COM port except {not_lasers} (other instruments) and the lasers "
         "already listed. A laser that answers gets a row."),
        ("saveButton", "Save tab names",
         "Writes the tab names to laserNames.pkl, by serial number. A tab opened with an empty "
         "name is called test<N>."),
        (None, "BLACS link",
         "BLACS sets and reads YAG_1 over the network (port 55540, values on 55541). A BLACS "
         "request moves the laser like a click here. The Home log lists the lasers open to "
         "BLACS."),
    ]),
    ("about", "About", [
        (None, "Questions", "alexjbrinson@gmail.com"),
    ]),
]


def _fill(text, fill):
    return text.format(**fill) if fill else text


def apply_tooltips(widget, fill=None):
    """Give each widget named in SECTIONS that lives under `widget` its note as a tool tip."""
    for _anchor, _heading, rows in SECTIONS:
        for name, _title, note in rows:
            if name is None:
                continue
            target = widget.findChild(QtWidgets.QWidget, name)
            if target is None and widget.objectName() == name:
                target = widget
            if target is not None:
                target.setToolTip(_fill(note, fill))
    # The badges of one row share one note, the buddy controls their label's note.
    pairs = (("lampStatusLabel", ("shutterStatusLabel", "qSwitchStatusLabel")),
             ("temperatureStatusLabel", ("lastUpdateLabel", "lastUpdateOutput")),
             ("qSwitchLabel", ("qSwitchRadioButton_0", "qSwitchRadioButton_1", "qSwitchRadioButton_2")),
             ("flashLampLabel", ("flashLampRadioButton_0", "flashLampRadioButton_1")),
             ("FrequencyLabel", ("frequencyDoubleSpinBox", "frequencyConfirmationButton")),
             ("flashLampVoltageLabel", ("flashLampVoltageSpinBox", "voltageConfirmationButton")),
             ("flashLampEnergyLabel", ("flashLampEnergyValue",)),
             ("PowerEstimateLabel", ("PowerEstimateValue",)))
    for source, targets in pairs:
        src = widget.findChild(QtWidgets.QWidget, source)
        for name in targets:
            w = widget.findChild(QtWidgets.QWidget, name)
            if src is not None and w is not None:
                w.setToolTip(src.toolTip())


def _html(fill):
    parts = []
    for anchor, heading, rows in SECTIONS:
        parts.append('<h3><a name="%s"></a>%s</h3>' % (anchor, heading))
        for _name, title, note in rows:
            note = _fill(note, fill).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            parts.append("<p><b>%s.</b> %s</p>" % (title, note))
    return "\n".join(parts)


class HelpWindow(QtWidgets.QDialog):
    """The Help window: every note of SECTIONS, one heading per section. It does not block the
    hub (not modal), so it can stay open beside the laser tab."""

    def __init__(self, parent=None, fill=None):
        super().__init__(parent)
        self.setWindowTitle("Big Sky help")
        self.setModal(False)
        self.text = QtWidgets.QTextBrowser(self)
        self.text.document().setDefaultStyleSheet(
            "h3 { margin-top: 12px; margin-bottom: 4px; } p { margin-top: 0px; margin-bottom: 6px; }")
        self.text.setHtml(_html(fill))
        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.addWidget(self.text)
        self.resize(560, 640)

    def showSection(self, anchor):
        self.show(); self.raise_(); self.activateWindow()
        self.text.scrollToAnchor(anchor)


def add_help_menu(window, fill=None):
    """A Help menu on the hub's menu bar: one entry per section, each opens the Help window there."""
    menu = window.menuBar().addMenu("&Help")
    window._helpWindow = None

    def open_at(anchor):
        if window._helpWindow is None:
            window._helpWindow = HelpWindow(window, fill)
        window._helpWindow.showSection(anchor)

    for anchor, heading, _rows in SECTIONS:
        if anchor == "about":
            menu.addSeparator()
        action = menu.addAction(heading)
        action.triggered.connect(lambda _checked=False, a=anchor: open_at(a))
    return menu
