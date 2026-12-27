# 003 · Measure repeatability

**Queued · M2 · 5–10 hours.** Objective — estimate repeatability under one fixed condition and explain what the estimate leaves out. Needs [002](../002-manual-pick/README.md), its stop procedure, its success definition and a fixed camera or consistent observer. Leave camera timing claims open without timestamped data.

**Next action.** Before collecting more data, predict a success count out of ten. Freeze the block, tape marks, viewpoint, reset rule and time limit. Record ten consecutive starts, including aborts. Stop on unsafe behavior. Never continue just to fill a table.

- Save a sanitized trials.csv here with trial ID, condition, start time, end time, success (0/1), first failure and intervention. State clock and units. Log the scene, prediction, changed variable, observation and next test here. Keep original recordings in private/.
- Hand-count results. Derive successes divided by attempts. Explain how removing a failed start would change it. Write a shared Python summary under tools/ and link it here. Test an empty file, duplicate ID, missing result, invalid duration and an all-failure batch. Do not silently drop rows or invent a median time when no trial succeeds.
- Report total, fraction, failure categories and median successful duration. Plot the sequence. Could practice or fatigue explain a trend? Change only one condition for the next experiment.

**Done when** all attempts reconcile with the hand count, a fresh checkout reproduces the summary, tests pass and the conclusion identifies one limit of the sample. **Work and evidence.** No trials yet. **Open question.** Which stage dominates failures, if any?
