# Interval switch · FAIL / 周期切换未通过

[Acceptance criteria / 验收标准](pr-acceptance.md) · [Source clip / 模拟录屏](interval-switch.mp4) · 480 × 260 · 20 fps · 2.50 s

**Desktop / 桌面端 FAIL** · 2 PASS · 1 FAIL · 1 UNVERIFIED

**Mobile / 移动端 UNVERIFIED** · 4 UNVERIFIED

**Overall / 双端汇总 FAIL** · 0 PASS · 1 FAIL · 3 UNVERIFIED

This exercise assigns the synthetic clip to Desktop. No mobile clip was supplied. 本例约定模拟录屏代表桌面端。视频分辨率不能说明实际视口或输入设备。未提供移动端录屏，结论仅限本例。

## Evidence / 验收证据

**User goal** — Switch from 1 min to 5 min while continuing to read the chart. The final interval is correct, but reading is interrupted for about 0.4 s.

**用户目标** — 从 1 分钟切到 5 分钟时，仍能继续看图。最终周期正确，但看图过程被打断了约 0.4 秒。

| ID | Surface / 观察面 | Action and expectation / 操作与预期 | Desktop / 桌面端 | Mobile / 移动端 | Verdict / 汇总 |
| --- | --- | --- | --- | --- | --- |
| AC-01 | UI | Select 5 min, highlight selection / 选择 5 分钟后高亮 | PASS · 0.95–1.00 s · [选择前](before.png) → 5 分钟高亮，可确认选择 | UNVERIFIED · 缺录 | UNVERIFIED |
| AC-02 | UI | Keep chart visible / 切换时图表持续可见 | FAIL · 1.00–1.35 s · [连续 8 帧空白](during.png)，阅读中断 | UNVERIFIED · 缺录 | FAIL |
| AC-03 | UI | Check final label / 核对最终周期 | PASS · 1.40 s, 2.25 s · [选项与图表均为 5 分钟](after.png)，可继续看图 | UNVERIFIED · 缺录 | UNVERIFIED |
| AC-04 | Runtime | Share one request / 重叠加载共用一次请求 | UNVERIFIED · 仅有图表，缺请求时间线，影响未知 | UNVERIFIED · 缺录 | UNVERIFIED |

## Recheck / 复核

Start with the 1 min chart. Select 5 min and watch the chart area until the replacement appears. The review sampled the clip at 4 fps and checked every frame from 0.85 to 1.40 s at 20 fps. The highlight is visible, but the exact input time and cause are unknown. For AC-04, record both load starts, the matching key and the complete Network timeline in one run.

从 1 分钟图表切换至 5 分钟，持续观察图表区域。全片每秒抽查 4 帧，0.85–1.40 秒按原始帧率每 50 毫秒逐帧复核。画面可见选项高亮，无法确定实际点击时间或空白原因。AC-04 需补录同一次运行的两次加载开始事件、相同的请求键及完整 Network 时间线。

移动端需补录从 1 分钟图表、点开菜单、点按 5 分钟到菜单收起和图表稳定的连续画面。AC-04 两端均需单独补录。桌面端的空白已足以判定 AC-02 失败，移动端的缺口仍保留。
