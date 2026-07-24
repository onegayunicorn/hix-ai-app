#!/usr/bin/env python3
"""HIX AI APP - 28-route automated smoke test."""
import json, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.api.routes import RouteRegistry
from src.core.orchestrator import orchestrator


def main() -> int:
    reg = RouteRegistry(ROOT / "config/api_routes_definition.json")
    print(f"HIX Route Smoke Test - {reg.active_count()} routes loaded")
    print("-" * 60)
    passed = 0
    failed = 0
    rows = []
    for rid in sorted(reg.routes):
        t0 = time.perf_counter()
        try:
            resp = reg.dispatch(rid)
            ok = resp.get("status") == "ok"
        except Exception as e:
            resp = {"status": "error", "error": str(e)}
            ok = False
        ms = (time.perf_counter() - t0) * 1000
        status = "PASS" if ok else "FAIL"
        if ok:
            passed += 1
        else:
            failed += 1
        rows.append(f"{rid:4s} {resp.get('route',''):30s} {status:4s} {ms:5.1f}ms")
    print("\n".join(rows))
    print("-" * 60)
    total = passed + failed
    coherence = orchestrator.get_status()["coherence"]
    print(f"Passed {passed}/{total}  Coherence {coherence:.0%}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
