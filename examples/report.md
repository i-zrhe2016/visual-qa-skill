# Interval switch · FAIL / 周期切换未通过

[Acceptance criteria / 验收标准](pr-acceptance.md) · [Source clip / 模拟录屏](interval-switch.mp4) · 480 × 260 · 20 fps · 2.50 s

**2 PASS · 1 FAIL · 1 UNVERIFIED** — This verdict covers the synthetic clip only.

**2 项通过 · 1 项未通过 · 1 项未验证**。结论仅适用于这段模拟录屏。

## Evidence / 验收证据

**User goal** — Switch from 1 min to 5 min while continuing to read the chart. The final interval is correct, but reading is interrupted for about 0.4 s.

**用户目标** — 从 1 分钟切到 5 分钟时，仍能继续看图。最终周期正确，但看图过程被打断了约 0.4 秒。

| ID | Surface / 观察面 | Time / 时间 | Action / 操作 | Expected / 预期 | Observed / 实际 | Impact / 影响 | Verdict / 判定 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AC-01 | UI | 0.95–1.00 s | Select 5 min / 选 5 分钟 | Selection highlighted / 选项高亮 | [No highlight / 未高亮](before.png) → 5 min highlighted / 5 分钟高亮 | Selection is clear / 可确认选择 | PASS |
| AC-02 | UI | 1.00–1.35 s | Switch / 切换中 | Chart stays visible / 图表持续可见 | [Blank for 8 frames / 连续 8 帧空白](during.png) | Reading interrupted / 阅读中断 | FAIL |
| AC-03 | UI | 1.40 s, 2.25 s | Check result / 核对结果 | Label matches selection / 标注与选项一致 | [Both show 5 min / 均为 5 分钟](after.png) | Reading resumes / 可继续看图 | PASS |
| AC-04 | Runtime | Missing / 缺失 | Overlapping loads / 重叠加载 | One shared request / 共用一次请求 | Only the chart is visible / 仅有图表画面 | Unknown / 未知 | UNVERIFIED |

## Recheck / 复核

Start with the 1 min chart. Select 5 min and watch the chart area until the replacement appears. The review sampled the clip at 4 fps and checked every frame from 0.85 to 1.40 s at 20 fps. The highlight is visible, but the exact input time and cause are unknown. For AC-04, record both load starts, the matching key and the complete Network timeline in one run.

从 1 分钟图表切换至 5 分钟，持续观察图表区域。全片每秒抽查 4 帧，0.85–1.40 秒按原始帧率每 50 毫秒逐帧复核。画面可见选项高亮，无法确定实际点击时间或空白原因。AC-04 需补录同一次运行的两次加载开始事件、相同的请求键及完整 Network 时间线。
