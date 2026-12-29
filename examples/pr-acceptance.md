# PR → Video acceptance criteria / 视频验收标准

This fictional PR is a planning example. The [matching review](report.md) uses the same IDs.

这是一份虚构的 PR 摘要，用于演示录制前怎样生成验收标准。[配套审查报告](report.md) 沿用同一组编号。

## Input / PR 摘要

**Keep the chart readable when changing intervals / 切换周期时保持图表可读**

| Source / 来源 | Requirement / 需求 |
| --- | --- |
| R1 | Highlight the selected interval. 选中的周期应高亮。 |
| R2 | Keep a chart visible throughout the switch. 切换期间图表应持续可见。 |
| R3 | Show the selected interval on the replacement chart. 新图表的周期应与选择一致。 |
| R4 | Deduplicate identical data requests. 合并相同的数据请求。 |

The diff also touches cancellation of pending loads. The PR does not specify behavior for repeated clicks.

Diff 还涉及取消待处理的加载任务。PR 没有明确连续点击时的预期行为。

## Recording plan / 录制计划

**Goal** — Keep reading the chart while switching from 1 min to 5 min.

**用户目标** — 从 1 分钟切换到 5 分钟，期间能继续看图。

| ID | Source | Starting state and action | Visible pass condition | Visible failure | What to capture |
| --- | --- | --- | --- | --- | --- |
| AC-01 | R1 | With 1 min visible, select 5 min | The 5 min control becomes highlighted | It stays unselected or a different interval is highlighted | Selector before and after selection |
| AC-02 | R2 | Watch the chart during that switch | A chart stays visible until the new one appears | The chart area goes blank, even briefly | Uncut chart area from before selection through replacement |
| AC-03 | R3 | Check the settled chart | The chart label reads 5 min | The settled chart displays another interval | Selector and final chart label together |

| 编号 | 来源 | 起点与操作 | 通过条件 | 失败表现 | 必须录到 |
| --- | --- | --- | --- | --- | --- |
| AC-01 | R1 | 显示 1 分钟图表时选择 5 分钟 | 5 分钟选项变为高亮 | 未高亮或高亮了其他周期 | 选择前后的周期控件 |
| AC-02 | R2 | 在同一次切换中观察图表 | 新图出现前，图表一直可见 | 图表区域出现空白，哪怕只有一瞬 | 从选择前到新图出现的连续画面 |
| AC-03 | R3 | 等画面稳定后核对周期 | 图表标注为 5 分钟 | 稳定后显示其他周期 | 选项和最终图表标注同屏 |

### One take / 一次录完三项

1. Frame the interval selector and the 1 min chart together. 让周期控件和 1 分钟图表同时入镜。
2. Select 5 min once and keep recording the control and chart without cuts. 选择一次 5 分钟，连续录制控件和图表。
3. Stop when the new chart label is stable and readable. 新图表的周期标注稳定可读后停止录制。

A clip that skips the transition leaves AC-02 unverified, even if the last frame is correct.

如果剪掉了切换过程，即使最终画面正确，AC-02 也只能标为未验证。

**Needs confirmation / 待确认** — When a second interval is selected before the first finishes loading, should the last selection win? 连续切换时，是否应始终显示最后一次选择的周期？

**Outside video scope / 视频无法验证** — R4 requires network evidence. A single visible chart update cannot prove a single request. R4 需要网络请求记录，图表只更新一次无法证明只发出了一次请求。
