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

| ID | Source | Surface | Starting state and action | Visible pass condition | Visible failure | What to capture |
| --- | --- | --- | --- | --- | --- | --- |
| AC-01 | R1 | UI | With 1 min visible, select 5 min | The 5 min control becomes highlighted | It stays unselected or a different interval is highlighted | Selector before and after selection |
| AC-02 | R2 | UI | Watch the chart during that switch | A chart stays visible until the new one appears | The chart area goes blank, even briefly | Uncut chart area from before selection through replacement |
| AC-03 | R3 | UI | Check the settled chart | The chart label reads 5 min | The settled chart displays another interval | Selector and final chart label together |
| AC-04 | R4 | Runtime | Trigger two overlapping loads for the same uncached key | Both loads share one outbound data request | Both independently send the same request | Load starts, key, initiators and full Network timeline through settlement |

| 编号 | 来源 | 观察面 | 起点与操作 | 通过条件 | 失败表现 | 必须录到 |
| --- | --- | --- | --- | --- | --- | --- |
| AC-01 | R1 | UI | 显示 1 分钟图表时选择 5 分钟 | 5 分钟选项变为高亮 | 未高亮或高亮了其他周期 | 选择前后的周期控件 |
| AC-02 | R2 | UI | 在同一次切换中观察图表 | 新图出现前，图表一直可见 | 图表区域出现空白，哪怕只有一瞬 | 从选择前到新图出现的连续画面 |
| AC-03 | R3 | UI | 等画面稳定后核对周期 | 图表标注为 5 分钟 | 稳定后显示其他周期 | 选项和最终图表标注同屏 |
| AC-04 | R4 | Runtime | 对同一未缓存的键触发两次重叠加载 | 两次加载共用一次数据请求 | 两次加载各自发出相同请求 | 两次加载开始事件、请求键、发起方及完整 Network 时间线 |

### One take per device / 每端一次录完三项

Use the same build and equivalent chart data. Record Desktop and Mobile separately for AC-01 through AC-03. For this example AC-04 tests each client’s requests independently.

两端使用同一版本和等价的图表数据。AC-01 至 AC-03 每端各录一次。AC-04 检查各端发出的请求，每端单独取证。

| Device / 设备 | Action / 操作 | Keep visible / 画面重点 |
| --- | --- | --- |
| Desktop · 1440 × 900 | Click 5 min / 鼠标点击 5 分钟 | Selector and chart / 周期控件与图表 |
| Mobile · 390 × 844 | Tap the interval menu, then 5 min / 点开周期菜单，点按 5 分钟 | Touch feedback, menu dismissal and chart / 触控反馈、菜单收起过程和图表 |

1. Frame the interval selector and the 1 min chart together. 让周期控件和 1 分钟图表同时入镜。
2. Select 5 min once and keep recording the control and chart without cuts. 选择一次 5 分钟，连续录制控件和图表。
3. Stop when the new chart label is stable and readable. 新图表的周期标注稳定可读后停止录制。

A clip that skips the transition leaves AC-02 unverified, even if the last frame is correct.

如果剪掉了切换过程，即使最终画面正确，AC-02 也只能标为未验证。

**Needs confirmation / 待确认** — When a second interval is selected before the first finishes loading, should the last selection win? 连续切换时，是否应始终显示最后一次选择的周期？

### Separate recording / 单独补录 AC-04

Capture two matching load starts and the Network panel in the same run. Show the cache state, preserve the full request window and distinguish retries from independent sends. If only one load is visible, the recording cannot establish deduplication.

同一次运行中录到两个相同键的加载开始事件和 Network 面板。展示缓存状态，保留完整请求过程，区分重试和独立发起的请求。只看到一次加载，无法证明去重。
