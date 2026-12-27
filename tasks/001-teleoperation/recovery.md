# 001 · Moving the setup to a new computer

Changing laptops does not move a motor horn. Preserve the old files and inspect the actual settings first. Do **not** run motor setup, assign new bus IDs or write factory defaults.

## Inspect one arm at a time

This stage opens a real serial port. It has only been tested offline. Complete the [workspace, identity and stop checks](README.md) first. Use the verified port variables from step A. Close all other controllers. The arm must be at stable rest with no load. Have the supply cutoff within reach and stay clear when powering on. Use the matched supply for the selected board only. If anything moves unexpectedly, cut motor power immediately. Never handle powered wiring.

Run only the line for the physically identified board. Read the confirmation, check the board again and type its role. Power it down safely before preparing the other one.

```sh
python -m tools.read_registers leader "${LEADER_PORT:?}"
```

```sh
python -m tools.read_registers follower "${FOLLOWER_PORT:?}"
```

[The inspection code](../../tools/read_registers.py) opens the motor bus directly, checks communication, reads the limits, offset and current position for six joints, then closes without changing torque. Existing torque may remain active. Do not use this as a stop. It writes a private snapshot under `.local/snapshots/`, never a live profile. The role label is your assertion. The board cannot identify itself as leader or follower.

## Decide from evidence

- **Original profiles available.** Compare the register records with each corresponding JSON file. Check all six addresses, limits and offsets. Compare positions at matching physical references using the [lesson](lesson.md). If things agree and the assembly has not changed, use the original profiles. Investigate any discrepancy before motion.
- **Originals missing.** The motors can retain useful numbers. Feetech has no hardware drive-mode field here, so readback supplies zero regardless of any previous software inversion. Look for a saved setup command or backup. If this was the standard, non-inverted SO-101 setup and the ranges and neutral poses check out, review the snapshots together before extracting just the six joint records into new local profiles. Do not load the entire snapshot. A full 0–4095 range for wrist roll alone is expected. Identical full ranges everywhere may indicate defaults. An apparently valid file does not prove calibration.
- **When to recalibrate.** Justified if no trustworthy mapping can be recovered, a horn or motor was remounted, or a repeatable reference or endpoint discrepancy persists after checking port, identity, units, mechanics and power. A missing USB device, a single missed grasp or variable lag calls for another test first. Save the old evidence. Recalibration changes motor settings and can invalidate earlier demonstrations.

## Only if recalibration is justified

This is a separate, supervised procedure. Review the [official video and prompts](https://huggingface.co/docs/lerobot/so101#calibrate). Use a fresh profile ID for the affected arm. Confirm the new file does not already exist. Start low and unloaded, with the power stop ready. The command configures the board and can release torque. Never run both at once.

```sh
mkdir -p .local/profiles/follower .local/profiles/leader
```

Follower only, if needed, after setting a new FOLLOWER_ID and rechecking its port.

```sh
test ! -e ".local/profiles/follower/${FOLLOWER_ID:?}.json" &&
lerobot-calibrate --robot.type=so101_follower --robot.port="${FOLLOWER_PORT:?}" \
  --robot.id="$FOLLOWER_ID" --robot.calibration_dir="$PWD/.local/profiles/follower"
```

Leader only, if needed, after setting a new LEADER_ID and rechecking its port.

```sh
test ! -e ".local/profiles/leader/${LEADER_ID:?}.json" &&
lerobot-calibrate --teleop.type=so101_leader --teleop.port="${LEADER_PORT:?}" \
  --teleop.id="$LEADER_ID" --teleop.calibration_dir="$PWD/.local/profiles/leader"
```

Follow the installed middle-pose diagram. Only guide the arm by hand when prompted with torque disabled. Keep clear of pinch points and stop if there is resistance. Move the requested joints one at a time through their unobstructed ranges without forcing stops. The driver handles wrist roll separately. Inspect the saved ranges, document why the change was necessary and repeat 001 from the start.

Implementation references — [bus read, write and disconnect](https://github.com/huggingface/lerobot/blob/v0.7.1/src/lerobot/motors/motors_bus.py), [calibration command](https://github.com/huggingface/lerobot/blob/v0.7.1/src/lerobot/scripts/lerobot_calibrate.py), [profile lookup](https://github.com/huggingface/lerobot/blob/v0.7.1/src/lerobot/teleoperators/teleoperator.py).
