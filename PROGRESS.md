# Lab handoff · 28 December 2026

**Active — [001, step A](tasks/001-teleoperation/README.md).** The Mac is ready for offline work. Teleoperation, camera capture and physical motion are unverified. No serial port was opened and no calibration was written in setup.

**Next 10 minutes.** With motor power off, write the predictions in [the log](tasks/001-teleoperation/experiment.md), rehearse the power cutoff, identify both USB paths by one-cable removal and record the mapping privately. Then check the original laptop for the two matching profiles. If unavailable, follow [readback and recovery](tasks/001-teleoperation/recovery.md) before choosing whether to recalibrate.

| Evidence | Status |
|---|---|
| Hardware | Operator reports one assembled ThinkRobotics SO-101 leader, one follower and one camera. Calibrated on another laptop. This Mac is now primary. |
| Local setup | Apple Silicon, project .venv, Python 3.12.3, LeRobot 0.7.1 with core scripts and Feetech. pip check and both teleoperation and calibration help commands passed. Parsed the proposed options offline with dummy ports. |
| Inventory | Two USB modem paths observed. Roles unknown. Default calibration directory absent or inaccessible. Local inventory in ignored .local/. |
| Software evidence | Nine offline tests passed. Register calls tested with a simulated bus only. Browser controls checked. At 50%, the three illustrative targets matched LeRobot's offline conversion at 2,000, 2,100 and 1,800 ticks. |
| Missing evidence | Safe workspace and cutoff, port mapping, trustworthy calibration pair, three swivel and three gripper returns, clean stop. No robot performance claims. |

**Direction.** First principles first. Target robotics and ML engineering and research. Applications deferred. The [roadmap](ROADMAP.md) is provisional. Keep each task's log short and update [the index](tasks/README.md) with evidence before advancing. Public main at [saransh-2003/embodied-frontier](https://github.com/saransh-2003/embodied-frontier) was confirmed for reviewed checkpoints. Keep machine-specific data private.

## Resume prompt

> Continue task 001 in Embodied Frontier. Read PROGRESS.md, tasks/README.md and the selected task's notes before acting. Start at the first unverified check. Ask for my prediction, teach the mechanism and derive the math from what we can observe. Never assume the workspace is clear. Preserve calibration and require an operator at the stop before hardware access. Update the log, index and progress at the next checkpoint. Keep applications on hold.
