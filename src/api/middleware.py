# src/api/middleware.py
# HIX AI APP — API Middleware (auth, rate limit, logging, coherence check)

import time
import hashlib
import logging
from collections import defaultdict, deque
from typing import Dict, Callable

logger = logging.getLogger(__name__)


class AuthMiddleware:
    def __init__(self, valid_tokens: Dict[str, str] = None):
        self.tokens = valid_tokens or {"hix-demo-token": "admin"}

    def check(self, token: str) -> Dict:
        if not token:
            return {"ok": False, "reason": "missing token"}
        if token not in self.tokens:
            return {"ok": False, "reason": "invalid token"}
        return {"ok": True, "user": self.tokens[token]}


class RateLimiter:
    def __init__(self, max_requests: int = 1000, window_sec: int = 60):
        self.max = max_requests
        self.window = window_sec
        self.hits: Dict[str, deque] = defaultdict(deque)

    def allow(self, key: str) -> bool:
        now = time.time()
        q = self.hits[key]
        while q and now - q[0] > self.window:
            q.popleft()
        if len(q) >= self.max:
            return False
        q.append(now)
        return True


class CoherenceGuard:
    """Blocks destructive operations if coherence drops below threshold."""
    def __init__(self, threshold: float = 0.70):
        self.threshold = threshold
        self.coherence: float = 0.87

    def update(self, value: float):
        self.coherence = value

    def allow(self, destructive: bool = False) -> bool:
        if destructive and self.coherence < self.threshold:
            logger.warning("Coherence guard blocked destructive operation "
                           f"({self.coherence:.2f} < {self.threshold})")
            return False
        return True


class RequestLogger:
    def __init__(self):
        self.log: list = []

    def record(self, method: str, endpoint: str, status: int, latency_ms: float):
        entry = {
            "ts": time.time(),
            "method": method, "endpoint": endpoint,
            "status": status, "latency_ms": latency_ms,
        }
        self.log.append(entry)
        if len(self.log) > 10000:
            self.log.pop(0)
        logger.info(f"{status} {method} {endpoint} ({latency_ms:.1f}ms)")

    def summary(self) -> Dict:
        if not self.log:
            return {}
        total = len(self.log)
        ok = sum(1 for e in self.log if 200 <= e["status"] < 400)
        avg = sum(e["latency_ms"] for e in self.log) / total
        return {"total": total, "ok": ok, "error": total - ok,
                "avg_latency_ms": round(avg, 2)}
