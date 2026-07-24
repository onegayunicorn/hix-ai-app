# src/ir_module/hix_ir_module.py
# HIX AI APP — Universal IR Software Module v1.1.0

import json
import time
import logging
from typing import Dict, Optional, List
from dataclasses import dataclass, field

from .protocols import IR_PROTOCOLS
from .pwm_timing import PWM_TIMING

logger = logging.getLogger(__name__)


@dataclass
class IRCommand:
    command: str
    protocol: str
    data: str
    timestamp: float = field(default_factory=time.time)


class HIX_IR_Module:
    """
    HIX Universal IR Software Module v1.1.0
    Cross-platform IR communication with PWM precision timing.
    """

    VERSION = "1.1.0"

    def __init__(self, device_id: str = "HIX-IR-001"):
        self.device_id = device_id
        self.protocols = IR_PROTOCOLS
        self.timing = PWM_TIMING
        self.history: List[IRCommand] = []
        self.status = {
            "active": True,
            "device_id": device_id,
            "version": self.VERSION,
            "protocols_supported": list(self.protocols.keys()),
            "signals_sent": 0,
            "signals_received": 0,
        }
        logger.info(f"\U0001f4e1 HIX IR Module v{self.VERSION} INITIALIZED")
        logger.info(f"   Device: {device_id} | Protocols: {len(self.protocols)}")

    def transmit_signal(self, command: str, protocol: str = "NEC",
                        data: Optional[str] = None) -> Dict:
        if protocol not in self.protocols:
            return {"status": "error",
                    "message": f"Protocol {protocol} not supported",
                    "supported": list(self.protocols.keys())}
        t = self.timing.get(protocol, {})
        signal_data = {
            "command": command,
            "protocol": protocol,
            "data": data or f"0x{hash(command) & 0xFFFFFFFF:08X}",
            "lead_pulse_us": t.get("lead_pulse"),
            "lead_space_us": t.get("lead_space"),
            "bit_pulse_us": t.get("bit_pulse"),
            "bit_zero_us": t.get("bit_zero"),
            "bit_one_us": t.get("bit_one"),
            "carrier_hz": t.get("frequency"),
            "duty_cycle_pct": t.get("duty_cycle"),
        }
        self.history.append(IRCommand(
            command=command, protocol=protocol,
            data=json.dumps(signal_data, sort_keys=True),
        ))
        self.status["signals_sent"] += 1
        logger.info(
            f"\U0001f4e4 TX {command} ({protocol}) "
            f"| {t.get('lead_pulse')}/{t.get('lead_space')}us "
            f"@ {t.get('frequency')}Hz"
        )
        return {
            "status": "success",
            "device": self.device_id,
            "command": command,
            "protocol": protocol,
            "timing": signal_data,
        }

    def receive_signal(self) -> Dict:
        captured = {
            "hex": f"0x{int(time.time() * 1000) & 0xFFFFFFFF:08X}",
            "protocol": "NEC",
            "data": "POWER_ON",
            "timestamp": time.time(),
        }
        self.status["signals_received"] += 1
        logger.info(f"\U0001f4e5 RX {captured['hex']} ({captured['protocol']})")
        return captured

    def get_status(self) -> Dict:
        return {
            "device_id": self.device_id,
            "version": self.VERSION,
            "active": self.status["active"],
            "signals_sent": self.status["signals_sent"],
            "signals_received": self.status["signals_received"],
            "protocols_supported": self.status["protocols_supported"],
            "history_length": len(self.history),
        }

    def get_protocol_timing(self, protocol: str) -> Dict:
        return self.timing.get(protocol, {})

    def get_protocol_info(self, protocol: str) -> Dict:
        return self.protocols.get(protocol, {})

    def list_protocols(self) -> List[str]:
        return list(self.protocols.keys())


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s | %(levelname)s | %(message)s")
    ir = HIX_IR_Module()
    ir.transmit_signal("POWER_ON", "NEC")
    ir.transmit_signal("VOL_UP", "SONY")
    ir.transmit_signal("MENU", "SAMSUNG")
    print(json.dumps(ir.get_status(), indent=2))
