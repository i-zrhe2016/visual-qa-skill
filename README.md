# Visual QA Skill

[简体中文](README.zh-CN.md) · [Skill instructions](SKILL.md) · [Example report](examples/report.md)

A video-based acceptance testing skill for coding agents. Give your agent a screen recording and a requirement. It reviews the interaction and returns timestamps you can replay to check each finding.

## The final screen passes. The transition fails.

Switch a chart from **1 min** to **5 min**. The chart must stay visible throughout the switch.

| 0.95 s · Before | 1.20 s · During | 1.40 s · After |
| --- | --- | --- |
| ![1 min chart](examples/before.png) | ![5 min selected with an empty chart area](examples/during.png) | ![5 min chart](examples/after.png) |

A test waiting for the 5 min chart can pass. A screenshot taken after loading can match its baseline. **The chart still disappears for about 0.4 seconds.** A reviewer can jump to 1.00 s to see the gap and use the same acceptance criterion on the next build.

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

> Review the attached interval switch. The chart must stay visible and end at 5 min. Judge each requirement separately. Show timestamps for any failure.

For a live test, provide an authorized test URL, steps and visible acceptance criteria. The agent needs browser control and a recorder such as Playwright. For a before/after review, provide two clips of the same flow with matching data and viewport.

This repository contains instructions and examples. The host agent supplies recording and video analysis tools. Use test data and keep credentials out of recordings.

## Reading a report

- **FAIL** — Footage shows a requirement was violated.
- **UNVERIFIED** — Evidence is missing, ambiguous or too sparse to decide.
- **PASS** — All requested visual checks are supported within the reviewed footage.

The verdict applies to the recorded run. Sparse samples can miss a flash. A recording alone cannot confirm database writes, calculation accuracy or the cause of a delay. Keep deterministic tests for those checks.

[MIT License](LICENSE)
