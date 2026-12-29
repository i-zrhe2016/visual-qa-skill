# Interval switch · FAIL / 周期切换未通过

[Source clip / 原始示例](interval-switch.mp4) · 480 × 260 · 20 fps · 2.50 s

This synthetic example illustrates a report. It does not document a defect in a live product.

这段模拟录像用于演示报告格式，不代表真实产品存在此缺陷。

## Evidence / 验收证据

The chart must stay visible while the interval changes from 1 min to 5 min. The new chart must display the selected interval.

从 1 分钟切换到 5 分钟时，图表应持续可见，最终周期应与选项一致。

| Time / 时间 | Expected / 预期 | Observed / 实际 | Verdict / 判定 |
| --- | --- | --- | --- |
| 0.95 s | 1 min chart visible / 可见 1 分钟图表 | [1 min chart / 1 分钟图表](before.png) | PASS |
| 1.00–1.35 s | Chart stays visible / 图表持续可见 | [5 min highlighted, chart absent / 5 分钟已高亮，图表区域为空](during.png) | FAIL |
| 1.40 s | 5 min chart visible / 可见 5 分钟图表 | [5 min chart / 5 分钟图表](after.png) | PASS |

## Recheck / 复核

Start with the 1 min chart. Select 5 min and watch the chart area until the replacement appears. In the reviewed interval (0.85–1.40 s), eight consecutive samples at 50 ms intervals show an empty chart area, about 0.4 s. The highlight is visible, but the exact input time and cause are unknown.

从 1 分钟图表切换至 5 分钟，持续观察图表区域。在 0.85–1.40 秒的复核区间内，每 50 毫秒检查一次，连续 8 个采样点显示图表区域为空，约持续 0.4 秒。画面可见选项高亮，无法确定实际点击时间或故障原因。
