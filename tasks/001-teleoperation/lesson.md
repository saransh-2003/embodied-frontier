# Two rulers, one command

**Predict first.** Imagine a small mark on the leader trigger. Squeeze to that mark three times. If the follower stops at the same opening each time, have you proved that opening is correct? What independent measurement could tell you?

Try the [interactive gripper model](calibration.html) locally in a browser. All numbers below are invented examples. No hardware is connected to the lesson.

```mermaid
flowchart LR
  H[Hand] --> L[Leader encoder]
  L -->|ticks| P[Computer uses leader range]
  P -->|gripper %| F[Computer uses follower range]
  F -->|target ticks| S[Follower servo]
  S --> J[Moving jaw]
  J -->|measured position| S
  J -->|operator sees result| H
```

An **encoder** is a sensor that reports position as counts, or ticks. Your two motors need not report the same number for comparable poses. If the leader reads 1,500 ticks and its saved range runs from 1,000 to 2,000, it has travelled 500 of 1,000 ticks. The useful quantity is the fraction, 0.5. The follower's range might run from 1,200 to 2,800. Half of that span is 800. Its target is 2,000 ticks.

For an increasing, non-inverted gripper, let *x* be the leader's reported ticks after its motor offset. Let *a*, *b* be its saved low and high ticks, and *c*, *d* the follower's. Assume positive spans and an in-range reading.

- Fraction of travel **u = (x − a) / (b − a)**. The ticks cancel. LeRobot sends 100u in gripper units.
- Follower target **y = c + u(d − c)** ticks. The software bounds the fraction and converts to integer ticks. The servo uses its own position feedback to drive toward that target. Friction, load or lost motion can keep it from arriving.

Gripper percentage measures motor travel. Jaw separation in millimetres depends on the linkage. The other five joints in our degree configuration use **θ = (x − m) × 360 / 4095** for a 4,096-count STS3215, where m is the midpoint of that joint's two recorded limits. Zero here is a calibration reference. A mathematical model of the arm may use another zero.

### What calibration records

The standard LeRobot procedure first places joints near mid-travel and sets a motor reference. It then samples hand-guided ranges. The current SO driver assigns wrist roll the full encoder range separately. This describes the installed software. The previous laptop's exact procedure is unknown.

| Field | What it means | Why it matters |
|---|---|---|
| id | Address of one motor on this arm's bus | Associates a joint name with a motor. Separate from the profile filename and USB port. |
| homing_offset | Motor reference shift in counts | Feetech subtracts the stored offset from its underlying position. Never subtract it again from the reported reading. A changed reference makes old limits suspect. |
| range_min, range_max | Low and high counts in that reference | Define midpoint for degree mode and span for percentage mode. They do not describe obstacles. |
| drive_mode | Direction flag where software inversion applies | In this driver it can flip the gripper percentage. The degrees branch uses its own midpoint formula. Feetech readback alone cannot recover a custom software inversion. |

**Try a new case.** Predict the targets at 1,250 and 1,750 leader ticks. Then shift both follower limits by +100. Does the error grow? Now restore the lower limit and change just the upper limit to 2,400. Test in the model. Explain the result without the slider.

<details><summary>Check after predicting</summary>

Reference targets are 1,600 and 2,400. A uniform shift adds 100 to both. Shortening the range gives 1,500 and 2,100, errors of −100 and −300. A repeatable bias can persist even with zero spread. Repeatability asks how closely repeated results agree. Accuracy asks how close they are to a trusted reference. A return mark tests the first. To check the second, measure the actual jaw gap against an independently established intended gap.

</details>

Read the code in [MotorCalibration and the bus conversions](https://github.com/huggingface/lerobot/blob/v0.7.1/src/lerobot/motors/motors_bus.py), [leader](https://github.com/huggingface/lerobot/blob/v0.7.1/src/lerobot/teleoperators/so_leader/so_leader.py) and [follower](https://github.com/huggingface/lerobot/blob/v0.7.1/src/lerobot/robots/so_follower/so_follower.py). Trace one gripper value from get_action to send_action.
