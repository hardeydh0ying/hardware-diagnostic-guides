# Component-Level Hardware Diagnostics & Repair Notes

A structured collection of field-tested electronic diagnostic workflows, motherboard power-rail troubleshooting procedures, and USB-C Power Delivery (PD) hardware modifications aimed at reducing e-waste and extending hardware lifecycles.

## Contents
- [`guides/usb-c-cc-pin-modification.md`](guides/usb-c-cc-pin-modification.md) — Fixing non-compliant USB-C peripherals that fail to negotiate 5V power from smart USB-C PD chargers.
- [`guides/power-rail-diode-vs-resistance.md`](guides/power-rail-diode-vs-resistance.md) — Diagnostic methodology correlating multimeter diode-mode voltage drop readings with DC resistance-to-ground measurements on buck-boost charging circuits.
- [`guides/thermal-short-injection-protocol.md`](guides/thermal-short-injection-protocol.md) — Safe voltage-injection protocol using macro-modified LWIR thermal imaging to isolate shorted MLCCs and leaking MOSFETs.

## Safety Disclaimer
Board-level diagnostics and voltage injection carry risks of permanent component damage if current limits are exceeded. Always verify schematic rail ratings before injecting voltage onto any power bus.
