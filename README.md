# Embodied Frontier

*Me and my robots.*

Two frontiers guide this lab. What can a machine reliably do in the physical world? What can I understand, build and explain today?

The first challenge is to put a block in a box with a ThinkRobotics LeRobot SO-101 leader, follower and one camera. Begin with a human controlling the arm. Measure repeatability. Then compare a hand-written controller with a policy learned from demonstrations.

## Start here

1. Read [current evidence and next action](PROGRESS.md) and the [task index](tasks/README.md).
2. Begin [001 · verify teleoperation](tasks/001-teleoperation/README.md) with motor power off. Predict before measuring. Try the [gripper lesson](tasks/001-teleoperation/lesson.md) and open [the interactive model](tasks/001-teleoperation/calibration.html) locally in a browser.
3. Use the [4–5 month roadmap](ROADMAP.md) to connect each checkpoint to mechanics, control, perception, machine learning and research.

## Offline setup

From the project root, on the prepared Mac, run the following. These checks never open a serial port. Inventory output contains private device identifiers.

```sh
source .venv/bin/activate
python tools/preflight.py
python -m unittest discover -s tests -v
```

For a new Apple Silicon Mac with Python 3.12, create an isolated environment first. On another platform omit the Mac constraints and follow the [official installation guide](https://huggingface.co/docs/lerobot/installation). Verify video dependencies separately before camera recording.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt -c constraints-macos-arm64.txt
python -m pip check
lerobot-teleoperate --help
```

[preflight.py](tools/preflight.py) lists local metadata. [read_registers.py](tools/read_registers.py) is a separate operator-run hardware tool. Read [the recovery procedure](tasks/001-teleoperation/recovery.md) before using it. Nothing starts teleoperation automatically.

## Lab practice

Write a prediction, change one variable, measure the outcome and explain the first discrepancy. Report trials, including failures, with software version, conditions and a repeatable procedure. Label simulated, manual and autonomous results separately. Keep device IDs, calibration JSON, private notes, raw media and datasets out of Git. Use ignored .local/ or task-specific private/ directories. Review staged changes before each public push.

[MIT license](LICENSE)
