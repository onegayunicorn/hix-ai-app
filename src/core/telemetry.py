# src/core/telemetry.py
# HIX AI APP — System Telemetry

import time
import threading
import logging
from typing import Dict, Callable

logger = logging.getLogger(__name__)


class Telemetry:
    def __init__(self, interval: int = 30):
        self.interval = interval
        self.metrics: Dict[str, float] = {
            "coherence": 0.87,
            "load_pct": 0.73,
            "nodes_online": 118.0,
            "node_coverage_pct": 0.92,
            "enc_active_pct": 0.73,
            "storage_pct": 0.56,
            "uptime_days": 14.31,
            "qubit_frequency_phz": 4.96,
        }
        self.history: Dict[str, list] = {k: [] for k in self.metrics}
        self._running = False
        self._thread = None
        self.callbacks: list = []

    def start(self):
        if self._running:
            return
        self._running = True
        self._thread = threading.Thread(target=self._loop, daemon=True)
        self._thread.start()
        logger.info("Telemetry started")

    def stop(self):
        self._running = False
        if self._thread:
            self._thread.join(timeout=2)

    def _loop(self):
        import random
        while self._running:
            for k in self.metrics:
                if k == "uptime_days":
                    self.metrics[k] += self.interval / 86400.0
                elif k.endswith("_pct") or k == "coherence":
                    self.metrics[k] = max(0.0, min(1.0,
                        self.metrics[k] + random.uniform(-0.01, 0.01)))
                else:
                    self.metrics[k] = max(0, self.metrics[k] + random.uniform(-2, 2))
                self.history[k].append((time.time(), self.metrics[k]))
                if len(self.history[k]) > 1000:
                    self.history[k].pop(0)
            for cb in self.callbacks:
                try:
                    cb(dict(self.metrics))
                except Exception as e:
                    logger.error(f"Telemetry callback error: {e}")
            time.sleep(self.interval)

    def snapshot(self) -> Dict:
        return {**self.metrics, "timestamp": time.time()}


telemetry = Telemetry()
