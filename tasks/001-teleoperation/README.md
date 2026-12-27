# 001 · Does the follower return to the same mark?

**Active · M1 · 45–110 min plus recovery time.** Objective — verify a small, unloaded leader-to-follower movement using the existing calibration wherever possible. The operator moves the leader by hand. The computer repeatedly sends targets to the follower. This is teleoperation.

**Prerequisites.** Both assembled SO-101 arms, the supplies matched to those exact motors, secure table mounts, access to the power cutoff, an operator present, paper and tape. Leave the camera out of the control loop for now.

## A · Predict and identify with motor power off

1. Open the [log](experiment.md). Our question is whether each USB name can be tied to one physical arm. Leave both USB cables attached for the first observation.
2. With no program driving the arms, put both in a low, stable, unloaded rest position. A powered arm can move as soon as control starts. It can also drop when torque disappears. Use a rated, reachable switch that cuts power to the motor supplies from outside the reach of both arms. Identify the follower cutoff and rehearse reaching it with power off. If you cannot cut power immediately, stop here.
3. Check clamps, cable slack, supply labels and connectors with power off. Keep the follower's full sweep clear of bodies, pets, fragile items and the leader. Keep hands away from its joints and jaws. Only handle the leader during teleoperation. Never force a joint. Do not plug or unplug motor leads under power.
4. From the project root on this Mac, with motor supplies off, run the following. It only lists files, USB names and installed software.

   ```sh
   source .venv/bin/activate
   python tools/preflight.py
   ```

5. Call the original names A and B. Keep the aliases tied to the names even when the list order changes. Predict what will change when you disconnect **only the leader USB** at the computer. What evidence supports your prediction? Record any uncertainty. Now test, rerun the inventory, reconnect and rerun. Predict the result for the follower before repeating the test. Label the cables and recheck both paths. A Mac may list both tty and cu names for one board. The tool lists tty names. If the boards do not enumerate on USB alone or multiple names change unexpectedly, pause and review the [official port procedure](https://huggingface.co/docs/lerobot/so101). Never guess from the order.
6. Save the mapping in ignored `.local/` notes. Set `LEADER_PORT` and `FOLLOWER_PORT` in your terminal to the exact, different paths you verified. Never commit the values.

**Pause point.** Either port identity uncertain, power mismatch, loose mount or no safe cutoff → leave power off and resolve that first. The [vendor kit](https://thinkrobotics.com/products/so-arm101-hugging-face-lerobot) and [LeRobot guide](https://huggingface.co/docs/lerobot/so101) describe different setup steps. This lab's checks and trial thresholds are conservative choices, not manufacturer safety ratings.

## B · Preserve calibration before connecting a controller

- First choice, on the original laptop find the matching two JSON files under `~/.cache/huggingface/lerobot/calibration/` or the original configured path. Check the version, environment overrides, filenames and physical arm identities. Typical folders are `robots/so_follower/` and `teleoperators/so_leader/`. Older versions may use other names. Copy only those files privately to this Mac with original names, one per folder under `.local/profiles/follower/` and `.local/profiles/leader/`. Keep the originals.
- Run `python tools/preflight.py --calibration-root .local/profiles`. Expect two six-joint files. Review every range, ID, direction and offset. A file passing this structural check can still belong to a different arm. The filename without .json is the profile ID. The numeric ID inside is a motor address.
- If the laptop is unavailable or to cross-check, use the [register inspection](recovery.md). It requires a person at the power switch. The default LeRobot robot connection can configure motors and enter calibration. Never use it as a passive probe. Resolve any mismatch **before** continuing.
- Work through the [gripper lesson](lesson.md) and predict three returns in the log. With power off, put reference marks on stationary paper outside the sweep, visible behind a moving feature from one fixed viewpoint. Pick a leader start A, a nearby B and a follower return band one tape width wide. Record its width and viewpoint before testing. This is a visual check, not a calibrated distance at the gripper.

## C · Supervised motion only after A and B

**Stop plan.** For normal shutdown bring both arms low and stable, hold the leader steady, use Ctrl+C in the controlling terminal and confirm exit. Assume holding torque may disappear. Switch off the supplies before touching the follower. On a jump, unexpected direction, grinding, binding, drift, stalled program or impending contact, **cut motor power immediately** from outside the sweep. Stay clear of the falling arm. Then stop the process and record the first symptom. USB disconnect and Ctrl+C are not emergency stops.

1. Verify the profiles match these arms, units match, and no other program has either port. Set `LEADER_ID` and `FOLLOWER_ID` to the verified filename stems, without .json. Match all joints and gripper openings visually in a stable low pose with clear travel, away from limits. Do this while unpowered and never force them. Mismatched initial positions can produce a sudden catch-up move. If uncertain, stop.
2. Recheck the power cutoff, clear the area and power the matched boards per kit instructions. Have a second person on the switch if you cannot operate it while controlling the leader. **This command can move all joints immediately.** The template uses explicit profile folders and degree mode for both arms. Run only when every check passes. If asked to calibrate or write a file, abort without accepting the prompt. On this version even pressing Enter to reuse a file at a mismatch can write to the motors.

   ```sh
   test "${LEADER_PORT:?}" != "${FOLLOWER_PORT:?}" &&
   test -f ".local/profiles/leader/${LEADER_ID:?}.json" &&
   test -f ".local/profiles/follower/${FOLLOWER_ID:?}.json" &&
   lerobot-teleoperate \
     --robot.type=so101_follower --robot.port="$FOLLOWER_PORT" \
     --robot.id="$FOLLOWER_ID" --robot.calibration_dir="$PWD/.local/profiles/follower" \
     --robot.use_degrees=true \
     --teleop.type=so101_leader --teleop.port="$LEADER_PORT" \
     --teleop.id="$LEADER_ID" --teleop.calibration_dir="$PWD/.local/profiles/leader" \
     --teleop.use_degrees=true
   ```

3. Hold still first. If stable, turn only the leader's base swivel a tiny amount toward B, pause, then slowly return to A. Use the same viewpoint and wait two seconds at A. Watch direction relative to each base, lag, shaking, unintended joint movement and where the follower settles. Stop on anything unexpected. If clean, repeat for three cycles total.
4. With the rest of the arm still, make three small partial gripper open-and-return movements away from either end. Observe without placing anything in the jaws. Shut down as rehearsed. Log every cycle, including aborts.

**Done when** three consecutive swivel returns land within the chosen band in the expected direction, three gripper cycles track without stalls or surprises, normal stop is confirmed, and the operator explains why a consistent return can still be wrong. Record evidence in [experiment.md](experiment.md). This checks a small region only. Test each additional joint over a small unloaded motion before using it in 002.

## D · Diagnose the first discrepancy

| Observation | Next discriminating check, after safe shutdown |
|---|---|
| Port missing or busy, timeout, wrong model or missing motor | Recheck USB identity, other programs, matching supply and daisy chain with power off. Isolate one board. Recalibration cannot fix communication. |
| Calibration prompt or startup jump | Verify both file paths, IDs, versions, degree settings, physical start poses and motor readback. Keep the full first error privately. |
| Same offset on every return | Check viewpoint, mounting, matching physical references and the saved midpoint. Inspect for a slipped horn or changed assembly. |
| Error grows with opening, clips early or reverses | Compare saved range, direction and units per arm. Inspect the linkage with power off. Never drive farther to find a limit. |
| Variable return, chatter, heat or intermittent delay | Check for loose hardware, power, cable drag or gaps in the data. Stop using a hot or damaged unit. Inspect before any retest. |

**Work and evidence.** Local software setup and offline checks recorded in [progress](../../PROGRESS.md). No arm test yet. **Open** — port roles, profile source and return behavior. **Next** — complete A through the first prediction with motor power off.

Sources for this version — [teleoperation example](https://huggingface.co/docs/lerobot/il_robots), [loop and cleanup](https://github.com/huggingface/lerobot/blob/v0.7.1/src/lerobot/scripts/lerobot_teleoperate.py), [profile write prompt](https://github.com/huggingface/lerobot/blob/v0.7.1/src/lerobot/robots/robot.py), [follower connection](https://github.com/huggingface/lerobot/blob/v0.7.1/src/lerobot/robots/so_follower/so_follower.py).
