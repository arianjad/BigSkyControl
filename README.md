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

**GUI Overview:**
The window opens at about 760 x 950 px at 150 % scaling, the size a laser tab needs, and keeps that size when the first laser tab opens. It has a Home tab and one tab per open laser. When a laser tab is shown, the keyboard focus is on its log, so a stray Space or Enter presses nothing.

- **Home:** one row per laser found on the COM ports (port, serial number, tab name, Open tab), then Scan COM ports for lasers (writes `>sn` to every COM port except COM10 and COM11), Save tab names (`laserNames.pkl`), and the log of lasers, tabs and the BLACS link.
- **Start and stop** (top of a laser tab): the OVERALL and TEMP badges, then Warm up (standby, lamp trigger internal, lamps on), Arm external (standby, lamp trigger external, Q-switch trigger internal, lamps, shutter, Q-switch on) and Full stop (standby, `>s`, sent whatever the badges show). TEMP is the one value read from the laser (`>cg`, every 60 s); the time beside it is when it was last read. Keep warm runs one warm-up when the laser is below 37 °C, then none until it was back at 39 °C.
- **Step by step:** the LAMPS, SHUTTER and Q-SWITCH badges, each above the button that changes it (`>a` / `>s`, `>r1` / `>r0`, `>pq` / `>sq`). The badges show what this tab last sent; the laser is not asked. Each needs the one to its left on. Single pulse (`>oq`) works with lamps and shutter on, Q-switch off and the Q-switch trigger internal.
- **Triggers, pulse rate and voltage:** the Q-switch trigger (internal, burst, external) and the lamp trigger (internal, external) change only in standby. The pulse rate applies only to the internal lamp trigger. Enter in the pulse-rate or voltage box does what its Set button does. The flashlamp voltage sets the output power: the YAG starts lasing near 750 V and may become unstable near 1200 V. Below it: the lamp energy the laser reports (`>ene`), and a power estimate from the default calibration file `CalibrationFiles/CalibrationDataBigSky.csv`. The per-serial files (`CalibrationDataBigSky<serial>.csv`) are not used: the serial number is still empty when the tab chooses the file (`fetchSerial` runs before the link counts as up). The label says the estimate is at 10 Hz; that is unconfirmed (an older version of this README said the curve is at 50 Hz). Save configuration in laser sends `>sav1` ("saving the current configuration", `CommandsForBigSky.pdf`).
- **Laser log:** every command sent and every answer. Type commands sends your own commands (without the `>`). While it is on, every control above except Save configuration is locked (BLACS requests still run); switching it off puts the laser in standby (`>s`) and reads its settings back.

To fire the laser, 3 conditions must be met: 1) the flashlamp must be firing (`>a`), 2) the shutter must be open (`>r1`; `>r0` closes it), and 3) the Q-switch must be pulsed (`>pq` for continuous pulsing). Arm external does all three in turn. Full stop sends standby (`>s`): `CommandsForBigSky.pdf` says it stops the lamp firing, and the tab then shows the shutter closed and the Q-switch off. Closing a laser's tab, or the window, sends the same to that laser.

The full command list: `CommandsForBigSky.pdf`.

**External Triggering:**
The trigger signals should be TTL high. The optimal delay between flashlamp and q-switch triggers is about 135μs. Our pulse widths are 1 μs long, and this seems to work fine. The pulse rate should be no higher than 56 Hz
