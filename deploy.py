#!/usr/bin/env python3
"""Repo-root deployment entrypoint."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts"))
from deploy import deploy, verify

if __name__ == "__main__":
    deploy()
    verify()
