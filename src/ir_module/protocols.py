# src/ir_module/protocols.py
# HIX AI APP — IR Protocol Registry

IR_PROTOCOLS = {
    "NEC": {
        "name": "NEC Protocol",
        "description": "Universal TV / DVD control",
        "bits": 32, "address_bytes": 1, "command_bytes": 1,
        "repeat_code": "0xFFFFFFFF",
        "typical_commands": [
            "POWER", "VOL_UP", "VOL_DOWN", "MUTE",
            "CH_UP", "CH_DOWN", "MENU", "OK",
        ],
    },
    "SONY": {
        "name": "Sony SIRC Protocol",
        "description": "AV Receivers, Projectors",
        "bits": 12, "address_bytes": 1, "command_bytes": 1,
        "repeat_code": None,
        "typical_commands": ["POWER", "VOL_UP", "VOL_DOWN", "INPUT", "MUTE"],
    },
    "SAMSUNG": {
        "name": "Samsung Protocol",
        "description": "Smart Home Appliances",
        "bits": 32, "address_bytes": 1, "command_bytes": 1,
        "repeat_code": "0xE0E0",
        "typical_commands": ["POWER", "VOL_UP", "VOL_DOWN", "MENU", "SOURCE"],
    },
    "RC5": {
        "name": "Philips RC5 Protocol",
        "description": "Industrial Automation",
        "bits": 14, "address_bytes": 1, "command_bytes": 1,
        "repeat_code": None,
        "typical_commands": ["POWER", "VOL_UP", "VOL_DOWN", "STANDBY"],
    },
    "RC6": {
        "name": "Philips RC6 Protocol",
        "description": "Extended Consumer Devices",
        "bits": 20, "address_bytes": 1, "command_bytes": 1,
        "repeat_code": None,
        "typical_commands": ["POWER", "VOL_UP", "VOL_DOWN", "MENU", "GUIDE"],
    },
}
