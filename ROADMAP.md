# Embodied Frontier · 4–5 month roadmap

Start 28 December 2026. Use late April to late May 2027 as a checkpoint for **robotics engineering, machine learning and research**. Applications are deferred. The aim is to understand a complete experiment from the sensor reading to the conclusion. Frontier research independence will take longer.

Our running question is simple. **When a block moves two centimetres, why does a previously successful grasp miss, and what information would let the arm correct it?** Keep the box and camera fixed. First solve one pose, then change one thing, then test on a pose we held back.

## What to show

1. **A reliable pick-and-place bench.** One object, one box, fixed camera. Publish a reproducible test, failure traces, a regression test (a test that catches a bug if it returns), and a short uncut demo. Label manual and autonomous results separately.
2. **A controlled robot learning experiment.** Use the same definitions to compare hand-written and learned actions. Publish the split, baseline, ablation (change one design choice), uncertainty and one result that changed the next experiment. A negative result is useful if the comparison is sound.

## How to study

For each checkpoint, predict what you will see before running code. Draw the mechanism. Define the variables, units and assumptions. Derive the simplest model that could explain it. Implement the part you just derived and test a boundary case. Measure the error and try to prove your explanation wrong. Finish by teaching it back without notes.

| Window | Mathematical question | Test of understanding |
|---|---|---|
| Month 1 | How do two rulers describe the same motion? How uncertain is a success rate? | Convert counts to a target, distinguish bias from spread and estimate how much ten trials tell us. |
| Month 2 | How do joint rotations move a point? | Predict a small tip displacement in millimetres, then compare with a measured displacement. |
| Month 3 | How does feedback correct error? | Predict what changes when an observation arrives late. Find a failure in simulation before testing hardware. |
| Month 4 | How can demonstrations change a prediction? | Compute a weight update on paper, reproduce it in code and explain a failure on a new start. |
| Month 5 | What would falsify a research claim? | Reproduce a bounded result or document why it failed, then isolate one new variable. |

**Starting point.** Familiar with Python variables, conditionals, loops and functions. Algebra, trigonometry, calculus and probability are available for refreshers as the experiments need them. Physical performance and independent implementation are still unmeasured. The supplied tools are scaffolding. For teaching and review, follow the [lab coaching approach](AGENTS.md).

**Three questions per experiment.** What does my model predict, and under which assumptions? What measurement would tell me the system works? If the result surprises me, which two explanations could I separate with one more test?

At each milestone, record one problem you wanted to keep working on, one you could debug independently and one where you needed help. Compare those notes across controls, perception, learning and systems before choosing a specialty.

## M1 · First night to early month 1 · 2–5 active hours

**Question.** If I repeat the same small motion, what should repeat on the other arm? Explain sensor counts, calibration, a target versus an observation, and the difference between repeatability and accuracy.

- [ ] **10–20 min** — [001](tasks/001-teleoperation/README.md). Rehearse the stop with power off. Predict which USB name will disappear, identify both boards, then record the result privately.
- [ ] **20–60 min** — Recover the old profiles and validate IDs and units. Calculate a gripper target by hand. A missing profile or changed hardware can add hours. Keep this checkpoint open until resolved.
- [ ] **15–30 min** — After preflight, three marked returns of one joint and three small gripper cycles. Save every attempt and stop cleanly.
- [ ] **20–45 min** — [002](tasks/002-manual-pick/README.md). Try one slow manual pick, lift, transport, release and retreat. Identify the first failing stage. Reset only after a safe stop.
- [ ] **30–90 min** — Explain the motion path without notes, write the counting function, then read [ACT, Fig. 8d](https://arxiv.org/pdf/2304.13705#page=10). Why might fewer updates cost a human time even when the target is correct?

**Gate.** Needs the existing rig, matching calibration or justified replacement, and an operator at the stop. Pass 001 and 002. Demonstrate one controlled manual placement and explain one test that could disprove your diagnosis. Keep the diagram and your explanation as the first lab note.

## M2 · Month 1 · 18–32 hours

**Question.** Can another person reproduce the result? After M1, fix the camera and record ten consecutive manual attempts at the same marks. Define attempt and success before trial 1. Learn arrays, timestamps, rates, medians and failure counts. Separate a camera frame's capture time from the time the program receives it.

- [ ] Use [003](tasks/003-trial-audit/README.md) to turn trial records into a tested Python report. Capture one successful run and the most informative failure if one occurs. A deliberately damaged copy of a log must be labelled synthetic.
- [ ] Compare camera timestamps and command intervals if available. Measure median and 95th percentile gaps. Explain clock alignment before claiming latency. Test a duplicate, a missing frame and a unit error offline.
- [ ] Model a trial as 1 for success and 0 for failure. Derive the sample mean by summing these values. For independent trials with constant success probability p, derive the variance p(1−p)/n of the mean of n trials. Test the independence assumption by plotting results in order. Practice, heat or fatigue may change p. Rerun the report from a fresh checkout.

**Gate.** Publish raw counts, success fraction, time for successes, failure breakdown, a sanitized fixture, one command to rebuild the report and tests that catch the injected errors. Reconcile the output with a hand count. Defend why the denominator includes failed starts. Camera drivers and video formats can add 4–10 hours. Save timestamps and stills first if blocked.

## M3 · Months 2–3 · 36–65 hours

**Question.** Where is the block relative to the arm, and how should a missed target change the next action? Needs M2 data, basic vectors, trig and basic Python. Split into independent checkpoints.

- [ ] **Controls.** Measure two link lengths. Derive tip position from two angles by adding projected link vectors. Predict the effect of a small angle change, then compare with a stationary observation. Distinguish forward kinematics (angles to position) from inverse (desired position to angles). Start with a planar model. For one link of length L at angle θ from horizontal, x = L cos θ and y = L sin θ. Derive the second link using the sum of the two relative angles. Differentiate with respect to each angle in radians. The resulting matrix of slopes is the Jacobian. Check it with small numerical differences. Explain why motion along a fully extended arm is difficult.
- [ ] **Perception.** Map image points to a marked flat table using at least four well-spaced non-collinear correspondences. Test unseen marks in millimetres. A raised block top breaks the plane assumption. Compare error with available jaw clearance before grasping.
- [ ] **Motion and contact.** In simulation, compare two paths to the same grasp. Check joint limits and clearance along the whole path. Predict what happens to slip when only acceleration changes. Then isolate friction in a separate run. Explain the difference between a geometric path and its timing.
- [ ] **Feedback.** For a scalar target r and measured position x at step t, write eₜ = r − xₜ. In an ideal simulation assume xₜ₊₁ = xₜ + k eₜ, where k is a dimensionless fraction. Derive eₜ₊₁ and predict the behavior at k = 0.5, 1 and 1.5. Now delay the measurement by one step. The toy model omits inertia, friction and the motor's own control loop. Never copy these gains to the servo.
- [ ] **Systems.** Draw camera, computer and servo clocks. Replay a trace offline, drop a frame and test a stale-data stop. Optional after this works, use [ROS 2](https://docs.ros.org/en/rolling/Tutorials.html) on Linux to publish and replay the same timestamped messages. Explain what two processes must agree on to interpret a position.
- [ ] **Control experiment.** In [MuJoCo](https://mujoco.readthedocs.io/en/stable/overview.html), model links, joints, actuators, gravity, friction and contact. Start with two links and compare fixed moves with feedback using measured error. Test delay and limits there first. For the real rig, review bounds, stop, stale frames and collision paths. Supervise one low-speed, unloaded stage at a time before a grasp. No blind trajectory replay.

**Gate.** Draw camera → table → arm frames, quantify held-out error, reproduce one fault and its fix from logs. Compare fixed waypoints with a camera correction on the same marked starts, ten trials each if safe. State how many need intervention. Simulation checks logic. Real cable drag, compliance, grip, backlash, camera timing and stopping need bench tests. If unsafe, publish the offline result and mark physical transfer open. Draw the controller and justify each transition on a whiteboard.

## M4 · Months 3–4 · 35–65 hours

**Question.** Does imitation help when the start moves? Needs audited observations, action units, a baseline and a safe evaluation route. Start in simulation if real trials are blocked.

- [ ] Label five demonstrations and inspect aligned image, joint and target sequences. Debug on one sequence, then collect a pilot of 20–40 usable episodes if warranted. Hold out whole sessions and object positions before training. Never split adjacent frames across train and test.
- [ ] Derive mean squared prediction error from one action difference. For a scalar observation x, weight w, bias b and demonstrated target a, start with prediction wx+b and loss (wx+b−a)². Derive both derivatives and check them by nudging one parameter. Implement one update with arrays, then compare with PyTorch automatic differentiation. Add an image or block location only after this works. Beat or explain a comparison with repeating the last action. Record seeds, data version, action scaling, compute time and error by joint.
- [ ] Start with behavior cloning, which fits demonstrated actions to observations. Compare one-step prediction with a short action sequence. Use ACT (Action Chunking with Transformers) to study how one model predicts several actions together. Inspect predictions offline and test in simulation. Require the M3 hardware checks, reviewed outputs, bounds and supervision for any physical rollout. Use matched starts and report completions, interventions, duration and first failing stage separately for each condition.

**Gate.** Explain why low held-out prediction error can coexist with failed grasps. Show at least one closed-loop comparison, explicitly naming the environment. Defend the split and one error trace. Explain how observations, targets and training losses differ. Compute, synchronization and data collection may double the estimate. Cut model size first.

## M5 · Months 4–5 · 24–45 hours

**Question.** Which finding survives a new test? Needs a trusted baseline. Choose a specialty by comparing time spent, enjoyment, independent debugging and quality of explanations across the four areas.

- [ ] Read one paper in full. Recreate one published comparison with the authors' task, code, settings and metric where feasible. First choice is [ACT](https://tonyzhaozh.github.io/aloha/) simulated cube transfer, Fig. 8a, two chunk lengths for one reported baseline. Check [paper](https://arxiv.org/pdf/2304.13705#page=10) and released code for exact settings before committing compute. If unavailable, label a smaller analogue as an adaptation.
- [ ] Register the expected direction, alternative explanation and a result that would change your mind. Repeat with several seeds if affordable. Report counts, spread and deviations from the paper. Change only one factor next, such as start position. Freeze the evaluation before tuning.
- [ ] Package two short case studies with one failure each, versions, commands, result tables and limits. Practice a 90-second explanation, a 10-minute technical defense and a live code change. Ask a reviewer to reproduce the result.

**Gate.** A reader can trace a claim to data and rerun the analysis. Explain at least one equation, assumption and competing interpretation. Choose the next experiment from the largest unexplained discrepancy. A full paper reproduction can exceed this window. Report partial coverage honestly.

## One task, four approaches

A **policy** is a rule for choosing an action. At step *t*, observe an image and joint positions, choose a target, execute a bounded portion, then observe again. A named goal or recent history may also enter the rule. Mistakes change the next observation. A human makes these decisions in teleoperation.

| Approach | How it chooses what to do | Data and fair test |
|---|---|---|
| Hand-written | Track the block, move above it, descend, close, check lift, transfer and release. Stop on uncertainty. | Geometry and thresholds. Measure misses as starts move. |
| Imitation learning | Fit a mapping from observations to demonstrated targets or short sequences. | Time-aligned examples. Evaluate on unseen starts and count recoveries. |
| Reinforcement learning | Improve choices through repeated attempts and a reward, such as credit for stable delivery. | Simulated transitions and rewards. Check whether pushing the block earns points without a grasp. Score true delivery separately. |
| Vision-language-action (VLA) | A pretrained model combines an image and instruction to predict actions, possibly with joint state. | Compatible robot/action interface and labelled examples. Swap instruction or object with the scene fixed. One box cannot establish language understanding. |

[Isaac Sim](https://developer.nvidia.com/isaac/sim) is another simulation platform. [GR00T](https://huggingface.co/docs/lerobot/groot) is a model family. Defer both until a role or experiment needs them. Use MuJoCo first for a small, inspectable mechanics question.

## Reading path

- M1–2 — [Zhao et al., Fig. 8d](https://arxiv.org/pdf/2304.13705#page=10) report 62% longer completion times at 5 versus 50 Hz across their study. Six people used a different rig and tasks. Compute the update intervals and inspect recorded traces offline. This does not predict our slowdown.
- M3 — In [Skild's S1 report, Fig. 2](https://skild.ai/blogs/s1), trace the video prompt to an action. Explain how showing a demonstration at inference differs from fitting on demonstrations. Design a test that separates copying a path from following a goal.
- M4–5 — Read [Physical Intelligence's π1 evaluation](https://www.pi.website/blog/pi1) and [technical report](https://www.pi.website/download/pi1.pdf). Separate completion from throughput. Compare two imaginary policies that trade speed for reliability. Then trace one training equation, define every symbol and identify what data our bench lacks. These are the teams' claims.

Use one page per paper. Write the exact claim, figure, axes, comparison, equation, assumptions, missing details, smallest replication and one follow-up that could refute your explanation. Label author claims, our measurements and hypotheses separately.

## When time is tight

Finish M1–2 and one measured M3 fault and fix. Simplify to fixed marks, a two-link simulation and a small offline predictor. Preserve the math, failed trials, honest comparisons and teach-back. Defer middleware, large training runs and new hardware. Later, a conveyor adds prediction under delay. Chess adds board-state perception, precision and recovery. Pick one after the stationary task is dependable.

## Career checkpoint, when requested

Keep the two projects reproducible now. Later, compare them with current robotics engineer, ML engineer and research roles at well-funded teams. Check compensation, location, mentorship and real experiment ownership then. For each core skill, link an independent implementation or mark the gap. Practice debugging a trace, deriving an equation and defending a design in a mock interview. Start applications when the learner chooses. No active application targets or quotas.
