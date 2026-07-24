#!/usr/bin/env python3
"""HIX AI APP - Automated Deployment Script."""
import os, sys, shutil, json, hashlib, logging
from datetime import datetime

logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s | %(levelname)s | %(message)s")
log = logging.getLogger("deploy")

SOURCE = os.environ.get("HIX_SOURCE", os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
TARGET = os.environ.get("HIX_TARGET", "/tmp/hix_deploy")
REQUIRED = [
    "config/system_config.json",
    "config/api_routes_definition.json",
    "config/asset_index.csv",
]


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def deploy() -> dict:
    log.info("=" * 60)
    log.info("HIX AI APP DEPLOYMENT SCRIPT v1.0")
    log.info("=" * 60)
    os.makedirs(TARGET, exist_ok=True)
    results = {"ts": datetime.utcnow().isoformat() + "Z",
               "deployed": [], "checksums": {}, "status": "success"}
    for rel in REQUIRED:
        src = os.path.join(SOURCE, rel)
        dst = os.path.join(TARGET, os.path.basename(rel))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if os.path.exists(src):
            shutil.copy2(src, dst)
            cs = sha256(dst)
            results["deployed"].append(rel)
            results["checksums"][rel] = cs
            log.info(f"OK  {rel}  {cs[:16]}")
        else:
            log.warning(f"MISS {rel}")
            results["status"] = "partial"
    log.info(f"Deployed {len(results['deployed'])}/{len(REQUIRED)} - {results['status']}")
    return results


def verify() -> dict:
    log.info("Verifying deployment target: %s", TARGET)
    out = {"verified": [], "missing": [], "status": "success"}
    for rel in REQUIRED:
        p = os.path.join(TARGET, os.path.basename(rel))
        if os.path.exists(p) and os.path.getsize(p) > 0:
            out["verified"].append(rel)
        else:
            out["missing"].append(rel)
            out["status"] = "failed"
    log.info(f"Verified {len(out['verified'])}/{len(REQUIRED)}")
    return out


if __name__ == "__main__":
    deploy()
    v = verify()
    sys.exit(0 if v["status"] == "success" else 2)
