# src/ir_module/pwm_timing.py
# HIX AI APP — PWM Timing Tables (microseconds)

PWM_TIMING = {
    "NEC": {
        "lead_pulse": 9000, "lead_space": 4500,
        "bit_pulse": 560, "bit_zero": 560, "bit_one": 1690,
        "repeat_pulse": 9000, "repeat_space": 2250,
        "frequency": 38000, "duty_cycle": 33,
    },
    "SONY": {
        "lead_pulse": 2400, "lead_space": 600,
        "bit_pulse": 600, "bit_zero": 600, "bit_one": 1200,
        "frequency": 40000, "duty_cycle": 33,
    },
    "SAMSUNG": {
        "lead_pulse": 4500, "lead_space": 4500,
        "bit_pulse": 560, "bit_zero": 560, "bit_one": 1690,
        "frequency": 38000, "duty_cycle": 33,
    },
    "RC5": {
        "lead_pulse": 889, "lead_space": 889,
        "bit_pulse": 889, "bit_zero": 889, "bit_one": 889,
        "frequency": 36000, "duty_cycle": 33,
    },
    "RC6": {
        "lead_pulse": 2666, "lead_space": 889,
        "bit_pulse": 444, "bit_zero": 444, "bit_one": 1333,
        "frequency": 36000, "duty_cycle": 33,
    },
}
