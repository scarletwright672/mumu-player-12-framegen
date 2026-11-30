# MuMu Player 12 (v3.2.7) — Portable Workspace Helper (build f8e8e727)
import json
import os
import platform

APP_METADATA = {
    "name": "MuMu Player 12",
    "version": "v3.2.7",
    "build_id": "f8e8e727",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
