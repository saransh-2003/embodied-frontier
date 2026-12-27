# Lab handoff · 28 December 2026

**Active — [001, step A](tasks/001-teleoperation/README.md).** The Mac is ready for offline work. Teleoperation, camera capture and physical motion are unverified. No serial port was opened and no calibration was written in setup.

**Next 10 minutes.** Rehearse the cutoff with motor supplies off. Name the two USB entries A and B privately. Ask for a prediction about the leader-only USB removal before the operator unplugs anything. Record the first observation in [the log](tasks/001-teleoperation/experiment.md). Get a new prediction before testing the follower. Later, check the original laptop for the two matching profiles. If unavailable, follow [readback and recovery](tasks/001-teleoperation/recovery.md) before choosing whether to recalibrate.

| Evidence | Status |
|---|---|
| Hardware | Operator reports one assembled ThinkRobotics SO-101 leader, one follower and one camera. Calibrated on another laptop. This Mac is now primary. |
| Local setup | Apple Silicon, project .venv, Python 3.12.3, LeRobot 0.7.1 with core scripts and Feetech. pip check and both teleoperation and calibration help commands passed. Parsed the proposed options offline with dummy ports. |
| Inventory | Two USB modem paths observed. Roles unknown. Default calibration directory absent or inaccessible. Local inventory in ignored .local/. |
| Software evidence | Nine offline tests passed. Register calls tested with a simulated bus only. Browser controls checked. At 50%, the three illustrative targets matched LeRobot's offline conversion at 2,000, 2,100 and 1,800 ticks. |
| Missing evidence | Safe workspace and cutoff, port mapping, trustworthy calibration pair, three swivel and three gripper returns, clean stop. No robot performance claims. |

**Direction.** First principles first. Target robotics and ML engineering and research. Applications deferred. The [roadmap](ROADMAP.md) is provisional. Keep each task's log short and update [the index](tasks/README.md) with evidence before advancing. Public main at [saransh-2003/embodied-frontier](https://github.com/saransh-2003/embodied-frontier) was confirmed for reviewed checkpoints. Keep machine-specific data private.

## Resume prompt

> Continue task 001 in Embodied Frontier. Read AGENTS.md, PROGRESS.md, tasks/README.md and the selected task's notes. Start at the first unverified check. Ask for my prediction and let me try the derivation and code first. Give one hint at a time. Save full solutions for when I ask. Preserve calibration and check safety before hardware access. Keep applications on hold.
