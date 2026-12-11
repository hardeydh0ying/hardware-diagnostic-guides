# Correlating Diode-Mode Drop vs. Resistance-to-Ground on Charging Rails

## Overview
When diagnosing dead-board conditions or battery charging failures (e.g., around buck-boost controllers such as `ISL9241` or `BQ24780S`), relying solely on either diode mode or resistance mode can produce false positives.

## Measurement Comparison Matrix

| Rail Type | Typical Diode Mode (Red on GND) | Typical Resistance to GND | Diagnostic Interpretation |
| :--- | :--- | :--- | :--- |
| **Main Input (`VIN` / `DCIN`)** | `0.450V – 0.650V` | `> 100 kΩ` | Healthy high-impedance input path |
| **Main System Bus (`B+` / `VSYS`)** | `0.380V – 0.520V` | `10 kΩ – 80 kΩ` | Normal downstream IC impedance |
| **CPU / GPU Core Rails (`VCORE`)** | `0.005V – 0.030V` | `2 Ω – 15 Ω` | Normal low-impedance silicon core (do not confuse with a dead short) |
| **Hard Shorted Rail** | `0.000V – 0.003V` | `< 1.0 Ω` | Shorted MLCC capacitor or failed high-side MOSFET |
| **Leaking MOSFET / Damaged IC** | `0.080V – 0.180V` | `30 Ω – 250 Ω` | Partial silicon breakdown; rail pulls down under load |

## Diagnostic Workflow
1. **Remove All Power:** Disconnect AC adapter, main battery, and CMOS/RTC coin cell. Allow bulk capacitors to discharge for 30 seconds.
2. **Diode Mode Sweep:** Place the **red probe on chassis/signal GND** and probe power inductors with the black probe.
3. **Cross-Check Anomalies in Ohms:** Any non-core rail reading below `0.250V` in diode mode should be re-measured in resistance (`Ω`) mode to distinguish between normal low-impedance silicon rails and genuine partial shorts.
4. **Gate-to-Source Leakage Check:** Before replacing a charging IC, measure resistance between `Gate` and `Source` on input/switching N-channel MOSFETs (`AON7410` / `SIS412DN`). Anything under `10 kΩ` indicates gate oxide breakdown.
