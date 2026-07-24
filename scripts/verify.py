#!/usr/bin/env python3
"""HIX AI APP - Post-deployment verification."""
import json, os, sys, hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED_FILES = [
    "src/core/orchestrator.py",
    "src/ir_module/hix_ir_module.py",
    "src/ir_module/pwm_timing.py",
    "src/ir_module/protocols.py",
    "config/system_config.json",
    "config/api_routes_definition.json",
    "config/asset_index.csv",
]


def check_file(p: Path) -> dict:
    if not p.exists():
        return {"ok": False, "reason": "missing"}
    if p.stat().st_size == 0:
        return {"ok": False, "reason": "empty"}
    return {"ok": True, "size": p.stat().st_size,
            "sha256": hashlib.sha256(p.read_bytes()).hexdigest()[:16]}


def main() -> int:
    report = {"files": {}, "status": "ok"}
    for rel in REQUIRED_FILES:
        report["files"][rel] = check_file(ROOT / rel)
    with open(ROOT / "config/asset_index.csv") as f:
        rows = f.read().strip().splitlines()
    report["assets_indexed"] = max(0, len(rows) - 1)
    with open(ROOT / "config/api_routes_definition.json") as f:
        routes = json.load(f).get("routes", [])
    report["routes_defined"] = len(routes)
    if report["assets_indexed"] < 78 or report["routes_defined"] < 28:
        report["status"] = "incomplete"
    if any(not r["ok"] for r in report["files"].values()):
        report["status"] = "failed"
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "ok" else 3


if __name__ == "__main__":
    sys.exit(main())
