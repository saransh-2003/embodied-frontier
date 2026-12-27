"""Read local metadata only. Never open a serial port, import LeRobot or move a motor."""

import argparse
import json
import os
import shutil
import sys
from importlib import metadata
from pathlib import Path

JOINTS = ("shoulder_pan", "shoulder_lift", "elbow_flex", "wrist_flex", "wrist_roll", "gripper")
FIELDS = ("id", "drive_mode", "homing_offset", "range_min", "range_max")


def cache_root():
    cache = Path(os.getenv("XDG_CACHE_HOME", "~/.cache"))
    hf = Path(os.getenv("HF_HOME", cache / "huggingface"))
    lerobot = Path(os.getenv("HF_LEROBOT_HOME", hf / "lerobot"))
    return Path(os.getenv("HF_LEROBOT_CALIBRATION", lerobot / "calibration")).expanduser()


def inspect_profile(path):
    """Check the standard six SO-101 records. File contents cannot establish identity."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return f"Cannot read JSON ({type(exc).__name__})"
    if not isinstance(data, dict) or set(data) != set(JOINTS):
        return "Unexpected joint names or missing joint"
    for expected_id, joint in enumerate(JOINTS, start=1):
        record = data[joint]
        if not isinstance(record, dict) or any(type(record.get(k)) is not int for k in FIELDS):
            return f"{joint}: missing or non-integer field"
        if record["id"] != expected_id:
            return f"{joint}: unexpected motor ID"
        if record["range_min"] >= record["range_max"]:
            return f"{joint}: empty or reversed range"
    return "Six records, expected IDs and increasing ranges. Identity and hardware unverified."


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--calibration-root", type=Path, default=cache_root(),
                        help="LeRobot calibration directory or one arm's profile directory")
    root = parser.parse_args().calibration_root.expanduser()
    print("LOCAL ONLY — keep paths, serial numbers and IDs private.")
    print("Python:", sys.executable, sys.version.split()[0])
    try:
        print("LeRobot:", metadata.version("lerobot"))
    except metadata.PackageNotFoundError:
        print("LeRobot: not in this Python environment")
    print("Teleoperate CLI:", shutil.which("lerobot-teleoperate") or "not on PATH")
    # On macOS cu.* and tty.* can represent the same physical device.
    ports = sorted(p for pattern in ("tty.usb*", "ttyACM*", "ttyUSB*")
                   for p in Path("/dev").glob(pattern))
    print("Serial candidates (roles unknown):", *ports or ["none matched"])
    print("Calibration search:", root)
    if root.is_dir():
        files = sorted(p for pattern in ("*.json", "*/*.json", "*/*/*.json")
                       for p in root.glob(pattern) if p.is_file() and not p.is_symlink())
        for path in files:
            print(path.relative_to(root), "—", inspect_profile(path))
        if not files:
            print("No profile candidates here.")
    else:
        print("Directory missing or inaccessible.")
    print("Inventory only. No device opened. Follow task 001 before motion.")


if __name__ == "__main__":
    main()
