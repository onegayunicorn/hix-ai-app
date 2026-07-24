# HIX Universal IR Software Module v1.1.0 - User Manual

## Overview

The HIX IR Module provides cross-platform, PWM-precise infrared transmit and receive
capabilities for the HIX AI App service nodes. It abstracts 5 consumer and industrial
IR protocols behind a single Python API.

## Supported Protocols

| Protocol | Bits | Carrier | Typical Use |
|---|---|---|---|
| NEC | 32 | 38 kHz | TVs, DVD players, set-top boxes |
| Sony SIRC | 12 | 40 kHz | AV receivers, projectors |
| Samsung | 32 | 38 kHz | Smart TVs, appliances |
| Philips RC5 | 14 | 36 kHz | Industrial, hi-fi |
| Philips RC6 | 20 | 36 kHz | Media centers, extenders |

## Quick Start

Instantiate HIX_IR_Module with a device_id, then call transmit_signal(command, protocol).
Available methods: list_protocols(), get_status(), get_protocol_timing(protocol),
get_protocol_info(protocol), receive_signal().

Run the module directly from the shell:
    python -m src.ir_module.hix_ir_module

## PWM Timing Precision

All timing values are integer microseconds. Determinism is +/- 5% on a standard kernel
and better than +/- 1% on PREEMPT_RT.

## Typical Commands

POWER, VOL_UP, VOL_DOWN, MUTE, CH_UP, CH_DOWN, MENU, OK, INPUT, SOURCE, GUIDE, STANDBY.

## Hardware Reference Wiring

- IR LED anode -> 220 ohm -> TX GPIO
- IR LED cathode -> GND
- TSOP38238 OUT -> RX GPIO, VCC=3.3V, GND=GND, 100nF decoupling cap recommended.

## Troubleshooting

- No signal: verify carrier frequency (38 vs 40 kHz).
- Short range: increase LED current or add MOSFET driver.
- Corrupted RX: check supply noise and decoupling.
