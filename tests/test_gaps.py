"""Exercise the CLI across separate review sessions without using real history."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
GAP = dict(ac="AC-04", key="network.overlap", verdict="UNVERIFIED", cause="capture",
           tried="查看图表录屏", missing="两次加载的键和时间线", next="同屏录制 Network")
RETEST = dict(ac="AC-04", key="network.overlap", verdict="PASS",
              method="同步录制加载事件和请求时间线", evidence="capture@0-3.5")


class GapHistory(unittest.TestCase):
    def setUp(self):
        state = tempfile.TemporaryDirectory()
        self.addCleanup(state.cleanup)
        self.state = Path(state.name)
        self.env = dict(os.environ, XDG_STATE_HOME=state.name)

    def cli(self, *args, project="charts", batch=None, reject=False):
        command = [sys.executable, str(ROOT / "scripts/gaps.py"), project, *args]
        if batch is not None:
            command.append("--record")
        result = subprocess.run(command, env=self.env, text=True, capture_output=True,
                                input=json.dumps(batch))
        if reject:
            self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
            return result.stderr
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def save(self, run, *checks, scope="pr-42", **kwargs):
        return self.cli(batch=dict(scope=scope, run=run, checks=checks), **kwargs)

    def test_plan_only_leaves_no_files(self):
        self.assertEqual(self.cli(), [])
        self.assertEqual(list(self.state.iterdir()), [])

    def test_repeated_batch_and_shared_observation(self):
        batch = [GAP, dict(GAP, ac="AC-05")]
        self.assertEqual(self.save("a", *batch)["saved"], 2)
        self.assertEqual(self.save("a", *batch)["duplicates"], 2)
        self.save("b", RETEST)
        group, = self.cli()
        self.assertEqual(group["blocked_runs"], 1)
        self.assertEqual([e["ac"] for e in group["open"]], ["AC-05"])
        self.assertEqual(group["last_retest"]["method"], RETEST["method"])

    def test_fail_closes_measurement_and_recurrence_reopens(self):
        self.save("a", GAP)
        self.save("b", dict(RETEST, verdict="FAIL"))
        self.assertEqual(self.cli()[0]["open"], [])
        self.save("c", GAP)
        self.save("a", GAP)
        group, = self.cli()
        self.assertEqual(group["blocked_runs"], 2)
        self.assertEqual(group["open"][0]["run"], "c")
        self.assertEqual(group["last_retest"]["verdict"], "FAIL")
        self.assertEqual([e["run"] for e in self.cli("--key", GAP["key"])], ["a", "b", "c"])

    def test_scope_project_and_part_isolation(self):
        self.save("a", GAP, dict(GAP, key="ui.transition"))
        self.save("a", GAP, scope="pr-43")
        self.save("b", RETEST)
        self.assertEqual(self.cli(project="other"), [])
        network, ui = self.cli()
        self.assertEqual(network["open"][0]["scope"], "pr-43")
        self.assertEqual(ui["open"][0]["scope"], "pr-42")
        self.assertEqual(len(self.cli("--key", "ui.transition")), 1)

    def test_desktop_evidence_cannot_close_mobile_gap(self):
        self.save("a", dict(GAP, key="mobile.network.overlap"))
        self.save("b", dict(RETEST, key="desktop.network.overlap"), reject=True)
        self.save("b", RETEST, reject=True)
        self.assertEqual(self.cli()[0]["open"][0]["run"], "a")
        self.save("c", dict(RETEST, key="mobile.network.overlap"))
        self.assertEqual(self.cli()[0]["open"], [])

    def test_prioritize_open_then_frequent_blockers(self):
        self.save("a", GAP, dict(GAP, key="dom.ids"))
        self.save("b", GAP)
        self.assertEqual([g["key"] for g in self.cli()], ["network.overlap", "dom.ids"])
        self.save("c", RETEST)
        self.assertEqual([g["key"] for g in self.cli()], ["dom.ids", "network.overlap"])

    def test_retest_requires_open_gap_and_interval(self):
        self.save("a", RETEST, reject=True)
        self.save("b", GAP)
        for value in ("", "missing", "shot@3-2", "shot@1-1"):
            self.save("c", dict(RETEST, evidence=value), reject=True)
        self.save("c", RETEST)
        self.save("d", RETEST, reject=True)
        self.assertEqual(len(self.cli("--key", GAP["key"])), 2)

    def test_batch_rolls_back_on_conflict(self):
        self.save("a", GAP)
        self.save("a", dict(GAP, ac="AC-06"), dict(GAP, cause="access"), reject=True)
        self.assertEqual(len(self.cli()[0]["open"]), 1)

    def test_rejects_unsafe_and_incomplete_entries(self):
        self.cli(project="../bad", reject=True)
        for item in (dict(GAP, tried="Bearer example"), dict(GAP, missing="https://demo.invalid"),
                     dict(GAP, next="  "), dict(GAP, cause="unknown"), dict(GAP, log="extra")):
            self.save("a", item, reject=True)
        self.assertEqual(self.cli(), [])

    def test_documented_example(self):
        guide = (ROOT / "references/gaps.md").read_text(encoding="utf-8")
        batches = re.findall(r"<<'JSON'\n(.*?)\nJSON", guide, re.S)
        self.assertEqual(len(batches), 2)
        for batch in batches:
            self.cli(batch=json.loads(batch))
        mobile, desktop = self.cli()
        self.assertEqual(mobile["key"], "mobile.network.overlap")
        self.assertEqual([e["ac"] for e in mobile["open"]], ["AC-04"])
        self.assertIsNone(mobile["last_retest"])
        self.assertEqual(desktop["key"], "desktop.network.overlap")
        self.assertEqual(desktop["open"], [])
        self.assertEqual(desktop["last_retest"]["verdict"], "FAIL")


if __name__ == "__main__":
    unittest.main()
