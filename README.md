# Visual QA Skill

**Review code changes from the user's perspective.**

[简体中文](README.zh-CN.md) · [Skill instructions](SKILL.md) · [Example report](examples/report.md)

Give your coding agent a screen recording and the task a user wants to complete. It reviews the visible effects of a code change, explains how they affect that task, and links each finding to a moment you can replay.

1. What is the user trying to do?
2. What feedback do they see when they act?
3. Can they finish without losing their place? If something interrupts the task, at which step does it happen?

## The final screen passes. The transition fails.

> As a chart reader, I want to switch from **1 min** to **5 min** without losing sight of the chart.

| 0.95 s · Before | 1.20 s · During | 1.40 s · After |
| --- | --- | --- |
| ![1 min chart](examples/before.png) | ![5 min selected with an empty chart area](examples/during.png) | ![5 min chart](examples/after.png) |

At 1.00 s, the **5 min** control lights up. For about **0.4 seconds**, neither chart is visible. The user can see that the selection changed, but has to pause reading until the new chart appears. A test that waits for the 5 min chart can still pass.

**Review finding** — The selected interval is correct. The interruption breaks the requirement to keep the chart visible. On the next build, replay the same switch and check both conditions.

[Watch the 2.5-second synthetic clip](examples/interval-switch.mp4) · [Inspect the timestamped verdict](examples/report.md)

## What video adds to traditional QA

| Method | Question it answers well | Example |
| --- | --- | --- |
| Unit or API test | Did the logic produce the expected data? | Check the values in a 5 min candle. |
| End-to-end assertion | Did a specified action produce a specified state? | Select 5 min and confirm the chart updates. |
| Screenshot comparison | Does a captured state match a baseline? | Compare chart layout after loading. |
| Manual exploratory testing | What feels wrong when a person uses the product? | Try different switching speeds and investigate surprises. |
| **Video review** | What was visible between the action and the result? | Find the blank interval and show reviewers where to replay it. |

Traditional tests can check transitions too. A targeted automated check is particularly useful for a known, repeatable regression. Video review helps when you know the experience you want, such as “keep the chart visible,” but haven't enumerated every way it might break. It can also flag unexpected movement or a duplicate dialog for follow-up.

## Try it

Use an agent that can inspect video frames. Give it [SKILL.md](SKILL.md) as instructions and attach the [sample MP4](examples/interval-switch.mp4). If your agent supports skill folders, place this repository in its skills directory under the name `visual-qa-skill`.

> Review this change from the chart reader's perspective. I need to keep reading while switching to 5 min. Check continuity and the final interval separately. For each issue, show when it happened and how it affected the task.

For a live test, provide an authorized test URL, steps and visible acceptance criteria. The agent needs browser control and a recorder such as Playwright. For a before/after review, provide two clips of the same flow with matching data and viewport.

This repository contains instructions and examples. The host agent supplies recording and video analysis tools. Use test data and keep credentials out of recordings.

## Reading a report

- **FAIL** — Footage shows a requirement was violated.
- **UNVERIFIED** — Evidence is missing, ambiguous or too sparse to decide.
- **PASS** — All requested visual checks are supported within the reviewed footage.

The verdict applies to the recorded run. Sparse samples can miss a flash. A recording alone cannot confirm database writes, calculation accuracy or the cause of a delay. Keep deterministic tests for those checks.

[MIT License](LICENSE)
