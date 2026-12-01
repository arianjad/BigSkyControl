# BigSkyControl
Derived from Alex Brinson's [BigSkyControlAmbitious repo](https://github.com/alexjbrinson/BigSkyControlAmbitious):

Like the old Big Sky Gui, but capable of controlling multiple lasers

**Quick start:** 
- Check that the chiller (the chongus box) is filled with distilled water.
- To turn on the laser, flip the switch on the chiller. You’ll know it’s on if it’s being loud.
- There should be a custom cable connected to the back of the chiller. 
- The other end of the custom cable should branch out into a serial connector, plus two BNCs. The serial output should be connected to a computer using a USB to RS-232 cable, e.g. https://www.usbgear.com/FTDI-LED.html. 
- If you intend to externally trigger the laser head, then connect the BNCs to a pulse generator, see external trigger section for more details.
- Using a terminal window, navigate to the `BigSkyControl` directory, then launch the multi-laser hub with `pythonw HugeSkyController.pyw` (preferred; `BigSkyControllerAmbitious.py` is the per-laser widget loaded by the hub, not a standalone entry point — the historical single-laser `BigSkyControllerSimplified.py` no longer exists). PyQt5 + pyqtgraph + pyserial required. The `guis` conda env on this machine already has them.

<img width="458" height="269" alt="image" src="https://github.com/user-attachments/assets/d1972fc9-98da-4e4e-95f1-1e3e7476e446" />

**GUI Overview:**
The window opens at the size its content needs (about 760 x 1070 px at 150 % scaling) and has one tab per laser plus a Home tab.

- **Home:** one row per laser found on the COM ports (port, serial number, tab name, Open tab), then Scan COM ports for lasers (writes `>sn` to every COM port except COM10 and COM11), Save tab names (`laserNames.pkl`), and the log of lasers, tabs and the BLACS link.
- **Start and stop** (top of a laser tab): the overall state and temperature badges, then Warm up (lamps on the internal trigger, shutter closed), Arm external (lamps on the external trigger, Q-switch trigger internal, shutter open, Q-switch on) and Full stop (standby, `>s`). The words under each button list its steps. Keep warm starts a warm-up when the laser is below 37 °C.
- **Step by step:** each badge (lamps, shutter, Q-switch) sits next to the button that changes it, with its command (`>a`, `>r1`, `>pq`, ...). Each needs the one above it on. Single pulse (`>oq`) works with lamps on, shutter open, Q-switch off and the Q-switch trigger internal.
- **Triggers, pulse rate and voltage:** the Q-switch trigger (internal, burst, external) and the lamp trigger (internal, external) change only in standby. The pulse rate applies only to the internal lamp trigger. Enter in the pulse-rate or voltage box does what its Set button does. The flashlamp voltage sets the output power: the YAG starts lasing near 750 V and may become unstable near 1200 V. Below it: the lamp energy the laser reports, and a power estimate from the laser's calibration file in `CalibrationFiles/` (`CalibrationDataBigSky<serial>.csv`, else the default `CalibrationDataBigSky.csv`). Save configuration in laser sends `>sav1`.
- **Laser log:** every command sent and every answer. Type commands sends your own commands (without the `>`); while it is on, the other controls are locked, and switching it off puts the laser in standby and reads its settings back.

To fire the laser, 3 conditions must be met: 1) the flashlamp must be firing (`>a`), 2) the shutter must be open (`>r1`; `>r0` closes it), and 3) the Q-switch must be pulsed (`>pq` for continuous pulsing). Arm external does all three in turn. Full stop (`>s`) closes the shutter and stops both the flashlamp and the Q-switch. Closing a laser's tab, or the window, does the same for that laser.

The full command list: `CommandsForBigSky.pdf`.

**External Triggering:**
The trigger signals should be TTL high. The optimal delay between flashlamp and q-switch triggers is about 135μs. Our pulse widths are 1 μs long, and this seems to work fine. The pulse rate should be no higher than 56 Hz
