"""What each control does, in one place: the hover text (tool tip) of each widget and the Help
window (menu Help) are both built from SECTIONS, so a note is edited once. The window itself
shows only names, values and buttons; the notes live here.

SECTIONS: (anchor, heading, [(objectName or None, what it is called on screen, note), ...]).
An objectName gets the note as its tool tip (apply_tooltips); None is a note for the Help window
only. "{not_lasers}" is replaced by the hub's list (HugeSkyController.NOT_LASERS); no other
placeholder exists, so a note may hold any character.
"""

import textwrap

from PyQt5 import QtCore, QtWidgets

TIP_WIDTH = 64      # characters per tool-tip line: plain-text tips never wrap by themselves

SECTIONS = [
    ("start", "Start and stop", [
        ("overallStatusLabel", "OVERALL",
         "What this tab last sent; the laser is not asked. DISCONNECTED: the serial link is "
         "down. A link that was up is retried every 5 s; a tab whose first open failed is not."),
        ("temperatureStatusLabel", "TEMP",
         "Read from the laser (>cg) every 60 s; the time under it is the last read. "
         "COLD below 37 °C, WARMING from 37 °C, OK from 39 °C."),
        ("warmupButton", "Warm up",
         "Standby (>s), lamp trigger internal (>lpm0), lamps on (>a). The SHUTTER badge then "
         "shows closed; the laser is not asked."),
        ("startLasingButton", "Arm external",
         "Standby (>s), lamp trigger external (>lpm1), Q-switch trigger internal (>qsm0), "
         "lamps on (>a), shutter open (>r1), Q-switch on (>pq). The laser then lases on the "
         "external lamp triggers."),
        ("fullStopButton", "Full stop",
         "Standby (>s): the lamps stop; the badges then show the shutter closed and the "
         "Q-switch off. Sent whatever the badges show. Lamps off sends the same command."),
        (None, "A job that fails",
         "Arm, warm up and full stop stop at the first step the laser does not answer, or "
         "whose trigger mode reads back different, and the laser log names that step."),
        ("keepWarmCheckBox", "Keep warm",
         "The lamps fire by themselves. Below 37 °C the tab runs one warm-up, then none until "
         "the laser was back at 39 °C. A laser with lamps, shutter and Q-switch all on is left "
         "alone. The temperature is read every 60 s. BLACS can tick this box too. It keeps "
         "working while Type commands is on; a serial disconnect unticks it. Before the first "
         "temperature read (TEMP: not read) the laser counts as cold: ticking the box starts "
         "a warm-up at once."),
    ]),
    ("steps", "Step by step", [
        ("lampStatusLabel", "LAMPS, SHUTTER, Q-SWITCH",
         "What this tab last sent; the laser is not asked."),
        ("lampToggleButton", "Lamps on / Lamps off",
         "Lamps on is >a. Lamps off is standby (>s), the same command as Full stop: the lamps "
         "stop, and the badges then show the shutter closed and the Q-switch off."),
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
         "Read from the laser (>ene) when the tab opens, and at the next 60 s temperature read "
         "after a voltage change."),
        ("PowerEstimateLabel", "Power estimate",
         "Interpolated from the lamp voltage and the default calibration file "
         "(CalibrationFiles/CalibrationDataBigSky.csv), for 10 Hz as the old label said; "
         "the file's rep rate is not confirmed. The laser is not asked."),
        ("laserSaveButton", "Save configuration in laser",
         ">sav1: the laser stores its present configuration. Works while Type commands is on."),
    ]),
    ("log", "Laser log and typed commands", [
        (None, "Laser log",
         "The commands sent by this tab's buttons and jobs, the laser's answers, and red lines "
         "naming a failed step. Not listed: some of BLACS's sets, and the standby sent at "
         "closing."),
        ("toggleInputButton", "Type commands",
         "While on, all controls above but Save configuration are locked (BLACS requests still "
         "run, and so does Keep warm). Switching it off puts the laser in standby (>s) and "
         "reads it back."),
        ("terminalInputLineEdit", "Command box",
         "A Big Sky command without the >, for example cg. Enter sends it. The full list is in "
         "CommandsForBigSky.pdf."),
        (None, "Closing",
         "Closing a laser tab (its x) or the window puts that laser in standby (>s)."),
    ]),
    ("home", "Home tab", [
        ("refreshButton", "Scan COM ports for lasers",
         "Writes >sn to every COM port except {not_lasers} (other instruments) and the lasers "
         "already listed. The same scan runs when the hub starts. A laser that answers gets a "
         "row. Off in no-laser mode."),
        ("openTab", "Open tab",
         "Opens the laser's COM port, reads its settings and temperature, and opens it to "
         "BLACS under its connection name; the Home log shows that name (YAG_1 for the "
         "laser BLACS drives, SN_<serial> for any other)."),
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
    for key, value in (fill or {}).items():
        text = text.replace("{%s}" % key, value)
    return text


def note(name, fill=None):
    """The tool-tip text of one name in SECTIONS (wrapped), or '' if it has none."""
    for _anchor, _heading, rows in SECTIONS:
        for row_name, _title, text in rows:
            if row_name == name:
                return textwrap.fill(_fill(text, fill), TIP_WIDTH)
    return ""


def apply_tooltips(widget, fill=None):
    """Give each widget named in SECTIONS that lives under `widget` its note as a tool tip."""
    for _anchor, _heading, rows in SECTIONS:
        for name, _title, _text in rows:
            target = widget.findChild(QtWidgets.QWidget, name) if name else None
            if target is not None:
                target.setToolTip(note(name, fill))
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
        for _name, title, text in rows:
            text = _fill(text, fill).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            parts.append("<p><b>%s.</b> %s</p>" % (title, text))
    return "\n".join(parts)


class HelpWindow(QtWidgets.QDialog):
    """The Help window: every note of SECTIONS, one heading per section. It does not block the
    hub (not modal), so it can stay open beside the laser tab."""

    def __init__(self, parent=None, fill=None):
        super().__init__(parent)
        self.setWindowTitle("Big Sky help")
        self.setWindowFlag(QtCore.Qt.WindowContextHelpButtonHint, False)
        self.setModal(False)
        self.text = QtWidgets.QTextBrowser(self)
        self.text.document().setDefaultStyleSheet(
            "h3 { margin-top: 12px; margin-bottom: 4px; } p { margin-top: 0px; margin-bottom: 6px; }")
        self.text.setHtml(_html(fill))
        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.addWidget(self.text)
        self.resize(560, 640)

    def _padBottom(self):
        """Room under the last section, so every heading can scroll to the top of the view."""
        root = self.text.document().rootFrame()
        fmt = root.frameFormat()
        fmt.setBottomMargin(self.text.viewport().height())
        root.setFrameFormat(fmt)

    def showSection(self, anchor):
        self.show(); self.raise_(); self.activateWindow()
        self._padBottom()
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
