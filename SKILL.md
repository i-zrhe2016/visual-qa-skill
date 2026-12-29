---
name: visual-qa-skill
description: Review UI recordings or record authorized user flows for video-based acceptance testing. Use for visual QA, flicker, blank frames, layout shifts, visible interaction feedback, and before/after comparisons. 输出带时间戳的视频验收报告，定位白屏、闪烁、跳动和交互异常。
---

# Visual QA Skill

Base every verdict on visible evidence in the recording. Use automation to operate the UI, record it and inspect the footage. Keep the application unchanged. Do not use source code, DOM state, logs, network responses or test exit codes to pass a visual check.

## 1. Define the scenario

Write down the starting screen, action, expected transition and expected final state. Evaluate the transition and the outcome separately. Use the user's requirements. If expectations are ambiguous, report the observation and identify the missing criterion. Do not invent timing thresholds.

## 2. Obtain continuous footage

- Review a supplied recording directly. Keep timestamps relative to the original recording, even when reviewing a short segment.
- For a live test, use an authorized test environment and an available recorder such as Playwright. Use test data and keep credentials and private details out of frame. Start recording before the action, capture visible input feedback and continue until the result settles. Finalize the recording and verify playback. Keep the original accessible to the requester.
- If recording or playback is unavailable, mark the affected checks UNVERIFIED and request the shortest missing clip. Never substitute a demo, a screenshot or a successful automation run for a recording of the target.

## 3. Inspect the timeline

1. Note the source, duration, resolution and frame rate when available. Scan for each interaction, then inspect the relevant region and interval at higher detail.
2. Check the initial state, transition and settled result. Look for blanks, flashes, jumps, obstruction, duplicate dialogs, stale content and missing feedback. For a continuity claim, inspect consecutive frames through the relevant interval, including normal frames on both sides. Sparse samples can reveal a defect but cannot rule out a brief one.
3. For a comparison, align both recordings by the same visible action. Note mismatched data, viewport or starting state. Without a baseline, assess the current clip only and mark the comparison UNVERIFIED.
4. Separate visible facts from explanations. Estimate response time only if both action and response are visible. State sampling precision and any cuts, dropped frames or capture artifacts that limit confidence. Never infer a backend result or a root cause from pixels alone.

## 4. Report the evidence

Use the user's language. Lead with the verdict and scope. Identify the recording, reviewed time range and sampling limits. Provide a row for each criterion.

| Time range | Action | Expected | Observed | Verdict |
| --- | --- | --- | --- | --- |

Include a recording reference when available, the shortest steps to reproduce any failure and the minimum footage needed for unresolved checks. Do not publish private recordings.

Apply these rules in order, within the requested scope.

1. **FAIL / 未通过** if any criterion visibly fails, even when the final screen is correct.
2. **UNVERIFIED / 未验证** if no failure is confirmed but required evidence is missing or ambiguous.
3. **PASS / 通过** only when the recording supports every required criterion at the necessary time resolution.
