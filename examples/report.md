# Interval switch · FAIL / 周期切换未通过

[Source clip / 原始示例](interval-switch.mp4) · 480 × 260 · 20 fps · 2.50 s

This synthetic example illustrates a report. It does not document a defect in a live product.

这段模拟录像用于演示报告格式，不代表真实产品存在此缺陷。

## Evidence / 验收证据

**User goal** — Switch from 1 min to 5 min while continuing to read the chart. The final interval is correct, but reading is interrupted for about 0.4 s.

**用户目标**：从 1 分钟切到 5 分钟时，仍能继续看图。最终周期正确，但看图过程被打断了约 0.4 秒。

| Time / 时间 | Action / 操作 | Expected / 预期 | Observed / 实际 | Task impact / 用户影响 | Verdict / 判定 |
| --- | --- | --- | --- | --- | --- |
| 0.95 s | Start / 切换前 | 1 min visible / 显示 1 分钟 | [1 min chart / 1 分钟图表](before.png) | Can read the original chart / 可查看原图 | PASS |
| 1.00–1.35 s | Switch / 切换中 | Chart stays visible / 图表持续可见 | [5 min highlighted, chart absent / 5 分钟高亮，图表为空](during.png) | Neither chart is available to read / 新旧图表均不可见，阅读中断 | FAIL |
| 1.40 s | Check result / 确认结果 | 5 min visible / 显示 5 分钟 | [5 min chart / 5 分钟图表](after.png) | Can resume reading / 可继续看图 | PASS |

## Recheck / 复核

Start with the 1 min chart. Select 5 min and watch the chart area until the replacement appears. In the reviewed interval (0.85–1.40 s), eight consecutive samples at 50 ms intervals show an empty chart area, about 0.4 s. The highlight is visible, but the exact input time and cause are unknown.

从 1 分钟图表切换至 5 分钟，持续观察图表区域。在 0.85–1.40 秒的复核区间内，每 50 毫秒检查一次，连续 8 个采样点显示图表区域为空，约持续 0.4 秒。画面可见选项高亮，无法确定实际点击时间或故障原因。
