#!/usr/bin/env python3
"""
CLI Diagnostic Helper for Motherboard Power-Rail Triage & USB-C CC Pull-Down Verification.
"""

import argparse
import sys

RAIL_PROFILES = {
    "vin": {"diode": (0.450, 0.680), "ohms_min": 100_000, "desc": "Main DC-In / Charger Input Rail"},
    "vsys": {"diode": (0.350, 0.550), "ohms_min": 10_000, "desc": "Primary System Power Bus (B+/VSYS)"},
    "vcore": {"diode": (0.005, 0.035), "ohms_min": 2, "desc": "CPU/GPU Low-Impedance Core Rail"},
    "usb_cc": {"diode": (0.500, 0.750), "ohms_min": 4_590, "desc": "USB-C CC1/CC2 Line (5.1k Rd nominal)"},
}


def analyze_rail(rail_type: str, diode_v: float, ohms: float) -> str:
    profile = RAIL_PROFILES[rail_type]
    d_min, d_max = profile["diode"]
    o_min = profile["ohms_min"]

    if ohms < 1.5 and rail_type != "vcore":
        return f"[CRITICAL SHORT] {rail_type.upper()}: {ohms} Ω indicates a dead short to GND (check MLCCs/high-side FETs)."

    if diode_v < d_min or ohms < o_min:
        return (
            f"[ANOMALY / LEAKAGE] {rail_type.upper()}: Diode={diode_v:.3f}V (expected {d_min}-{d_max}V), "
            f"Resistance={ohms} Ω (expected >= {o_min} Ω). Inspect downstream IC or gate-source leakage."
        )

    return f"[HEALTHY] {rail_type.upper()} ({profile['desc']}): Within nominal impedance parameters."


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze motherboard rail diode-mode and resistance readings.")
    parser.add_argument("--rail", choices=RAIL_PROFILES.keys(), required=True, help="Target rail category")
    parser.add_argument("--diode", type=float, required=True, help="Diode mode drop in Volts (red probe on GND)")
    parser.add_argument("--ohms", type=float, required=True, help="Resistance to GND in Ohms")
    args = parser.parse_args()

    print(analyze_rail(args.rail, args.diode, args.ohms))
    return 0


if __name__ == "__main__":
    sys.exit(main())
