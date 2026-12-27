"""Operator-run inspection of one SO-101. Never loads a robot driver or installs a profile."""

import argparse
import json
from dataclasses import asdict
from importlib.metadata import version
from pathlib import Path

from tools.preflight import JOINTS


def make_bus(port):
    if version("lerobot") != "0.7.1":
        raise RuntimeError("Review the bus API before changing the pinned LeRobot version.")
    from lerobot.motors import Motor, MotorNormMode, SerialMotorsBus

    motors = {}
    for motor_id, name in enumerate(JOINTS, start=1):
        mode = MotorNormMode.RANGE_0_100 if name == "gripper" else MotorNormMode.DEGREES
        motors[name] = Motor(motor_id, "sts3215", mode)
    return SerialMotorsBus(port=port, motors=motors)


def read_once(bus):
    try:
        bus.connect()
        records = {name: asdict(record) for name, record in bus.read_calibration().items()}
        position = bus.sync_read("Present_Position", normalize=False)
        if set(records) != set(JOINTS) or set(position) != set(JOINTS):
            raise ValueError("Incomplete response. Check power and wiring with power off.")
        return {"registers": records, "position_ticks": position}
    finally:
        # The default disconnect writes torque state. Leave the incoming state untouched.
        bus.disconnect(disable_torque=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("arm", choices=("leader", "follower"))
    parser.add_argument("port", help="Physically identified USB serial port")
    args = parser.parse_args()
    if not Path(args.port).is_char_device():
        parser.error("Expected a serial device. Recheck the USB mapping.")
    folder = Path(__file__).resolve().parents[1] / ".local" / "snapshots"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / f"{args.arm}.json"
    if path.exists():
        parser.error("Snapshot already exists. Archive it before repeating.")
    print("Task 001 only. Arm at rest, workspace clear, motor power cutoff in reach.")
    print("No torque or target commands. Existing torque state will NOT change.")
    if input(f"Confirm the {args.arm} on {args.port} by typing its role: ").strip() != args.arm:
        parser.error("Cancelled without connecting.")
    result = read_once(make_bus(args.port))
    with path.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, indent=2)
    print(f"Saved private evidence to .local/snapshots/{path.name}")
    print("Feetech software inversion is unknown. Do not use this snapshot as a profile.")


if __name__ == "__main__":
    main()
