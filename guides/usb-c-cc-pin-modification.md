# USB-C Legacy Device Modification: Fixing Smart Charger Compatibility

## Symptom
Many budget rechargeable peripherals (wireless mice, portable soldering irons, LED lamps) include a USB Type-C receptacle wired strictly to `VBUS` and `GND`, leaving the Configuration Channel (`CC1` and `CC2`) pins floating. 

When connected to a standard USB-A-to-C cable, 5V is supplied continuously. However, when connected to a compliant USB-C PD power supply (E-Marked cable or smart charger), the charger detects no `Rd` pull-down resistor on `CC1`/`CC2` and refuses to enable `VBUS` (0V output).

## Root Cause
Per the USB Type-C specification, an Upstream Facing Port (UFP / sink device) must present a **5.1kΩ (±10%) pull-down resistor (`Rd`)** to `GND` on each `CC` pin independently to signal a 5V VBUS request.

## Hardware Fix
1. **Locate CC Pads:** Expose the USB-C receptacle pins or trace pads on the device PCB (`CC1` = Pin A5, `CC2` = Pin B5).
2. **Isolate or Bridge:** 
   - *Best Practice:* Solder a dedicated `5.1kΩ` 0402/0603 SMD resistor from `CC1` to `GND`, and a second `5.1kΩ` resistor from `CC2` to `GND`.
   - *Space-Constrained Alternative:* If board space only permits a single resistor on non-E-marked cables, bridging `CC1` and `CC2` with a ~`4.7kΩ`–`5.1kΩ` pull-down to `GND` enables power delivery in single-orientation setups (note: separate resistors are required for full cable-flip compliance with E-marked cables).
3. **Verification:** Connect a USB-C PD charger and verify `5.0V–5.2V` across `VBUS` and `GND` in both cable orientations.
