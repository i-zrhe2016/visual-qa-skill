# Visual QA Skill

**Review code changes from the user's perspective.**

[简体中文](README.zh-CN.md) · [Skill instructions](SKILL.md) · [Acceptance checklist](examples/pr-acceptance.md) · [Example report](examples/report.md)

Give your coding agent a pull request (PR). It turns the user's task into video acceptance criteria and recording steps. Once you supply footage, it reviews each criterion by ID, explains the impact on the task and points to a moment you can replay. You can also start with a recording and a user task.

1. What is the user trying to do?
2. What feedback do they see when they act?
3. Can they finish without losing their place? If something interrupts the task, at which step does it happen?

## Generate video acceptance criteria from a PR

**Before recording**, replace `PR_URL` with a PR link or `owner/repo#123`.

> Use $visual-qa-skill to generate video acceptance criteria and recording steps for PR_URL. For each check, show its source, the action, visible pass and fail conditions, and what to capture.

The agent reads the PR description, linked requirements and diff, and records the head SHA. If it cannot access the repository, paste the description and relevant diff.

Risks inferred from the diff need confirmation. Explicit internal requirements keep their IDs. The plan names the Runtime view, fields and change to record. A PR alone yields a checklist and recording steps without verdicts.

**After recording**, attach the clip and identify the build you recorded. Include the checklist if you start a new conversation.

> Review this recording against the original IDs. For each one, report the time range, observed behavior, impact on the task and verdict. Identify any steps I need to record again.

One continuous recording can cover three independent checks for an interval switch.

| ID | Visible pass condition | What to keep in frame |
| --- | --- | --- |
| AC-01 | Selecting 5 min highlights that control | Selector before and after selection |
| AC-02 | A chart stays visible throughout the switch | Uncut transition from the old chart to the new one |
| AC-03 | The new chart is labeled 5 min | Selected control and settled chart label together |

[Example PR and recording plan](examples/pr-acceptance.md) → [Synthetic clip](examples/interval-switch.mp4) → [Review by ID](examples/report.md)

## Use missing evidence to improve the next recording

> Use $visual-qa-skill to review this clip for project `demo-chart`. Record checks that could not be verified. Use that history to plan a short trial capture next time.

In the [example report](examples/report.md), AC-02 shows a blank chart and fails. AC-04 remains UNVERIFIED because the chart alone cannot show whether two overlapping loads shared a request.

1. **Record the gap.** Save what was tried, the missing signal and the smallest next step. Replaying a batch is safe. Repeated blockers rise in priority by distinct review attempts.
2. **Plan a trial capture.** For the next matching requirement, check that both load starts, matching keys and the entire Network timeline are legible. Planning alone leaves history unchanged.
3. **Retest and reuse.** Save a demonstrated method and clip interval once the evidence supports a verdict. Even a product FAIL can close an evidence gap. Reuse the method with fresh evidence on future runs. A recurring blocker reopens the gap.

Use the full repository and Python 3.9+ with standard-library SQLite. Run `python3 scripts/gaps.py demo-chart` from the repository to read the summary. History stays on the host under `~/.local/state/visual-qa/` by default. Set `XDG_STATE_HOME` to a persistent location when needed. Separate hosts do not sync automatically. When storage is unavailable, the agent includes a sanitized handoff in the report. No automatic uploads or changes to shared instructions. See the [record and retest example](references/gaps.md).

## Verify function performance

Keep the original ID under **Runtime / Performance**. For a plan, specify timing boundaries and recording steps. For an authorized live test, record a microbenchmark calling the real function or an instrumented trace with call boundaries. Show revisions, inputs, warm-up, sample counts, output checks, durations and variation.

> Example AC-07b. Use 2,000 cancelled orders and document OCO grouping. Compare `advanceReplay` on identical candles. Report one 60-bar call separately from 60 single-bar calls.

A comparison can be complete even if the target is slower. Judge a required improvement against its stated criterion. If noise masks the direction, leave the speedup unverified. Function timing, scan counts and visible smoothness require separate evidence.

## The final screen passes. The transition fails.

> As a chart reader, I want to switch from **1 min** to **5 min** without losing sight of the chart.

| 0.95 s · Before | 1.20 s · During | 1.40 s · After |
| --- | --- | --- |
| ![1 min chart](examples/before.png) | ![5 min selected with an empty chart area](examples/during.png) | ![5 min chart](examples/after.png) |

At 1.00 s, the **5 min** control lights up. For about **0.4 seconds**, neither chart is visible. The user can see that the selection changed, but has to pause reading until the new chart appears. A test that waits for the 5 min chart can still pass.

**AC-01 and AC-03 pass. AC-02 fails.** Record the same switch on the next build and recheck continuity using the original checklist.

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

This repository contains instructions, examples and a local history script. The host agent supplies recording and video analysis tools. Use test data and keep credentials out of recordings.

## Reading a report

- **FAIL** — Footage shows a requirement was violated.
- **UNVERIFIED** — Evidence is missing, ambiguous or too sparse to decide.
- **PASS** — All requested visual checks are supported within the reviewed footage.

The verdict applies to the recorded run. If the agent cannot match the recorded build to the target PR revision, it reports the clip findings and marks that revision UNVERIFIED. Sparse samples can miss a flash. For internal claims, record direct evidence. For example, show two distinct scheduler execution starts with the same signature and the triggering condition between them. Two network requests alone cannot identify two scheduler runs.

Play back a short trial to check that DevTools or existing diagnostics are legible. If only the page is captured, use authorized window capture or a synchronized recording linked by run ID and event. Keep tokens, payloads and private data off screen. Missing evidence leaves the ID UNVERIFIED and prevents an overall PASS.

[MIT License](LICENSE)
