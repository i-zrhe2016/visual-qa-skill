"""Keep a per-project history of missing video evidence and verified retests."""
import argparse
import json
import os
import re
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

CAUSES = {"access", "environment", "fixture", "capture", "instrument", "revision", "criteria"}
ID = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_.#-]{0,95}")


def identifier(value):
    if not isinstance(value, str) or not ID.fullmatch(value):
        raise ValueError("Use a short identifier with letters, numbers, dots, #, - or _")
    return value


def fields(obj, names):
    if not isinstance(obj, dict) or set(obj) != set(names):
        raise ValueError("Expected exactly these fields: " + ", ".join(names))


def check_entry(item):
    if not isinstance(item, dict):
        raise ValueError("Each check must be an object")
    verdict = item.get("verdict")
    if verdict == "UNVERIFIED":
        extra = ["cause", "tried", "missing", "next"]
        if not isinstance(item.get("cause"), str) or item["cause"] not in CAUSES:
            raise ValueError("Unknown cause")
    elif verdict in ("PASS", "FAIL"):
        extra = ["method", "evidence"]
    else:
        raise ValueError("Expected UNVERIFIED, PASS or FAIL")
    fields(item, ["ac", "key", "verdict"] + extra)
    for name in extra:
        value = item[name]
        if not isinstance(value, str) or not value.strip() or len(value) > 400:
            raise ValueError(f"Expected 1–400 characters in {name}")
        if re.search(r"[\x00-\x1f]|://|(?i:bearer\s|password\s*[=:]|token\s*[=:]|cookie\s*:)", value):
            raise ValueError("Remove URLs, credentials and control characters before recording")
    if verdict != "UNVERIFIED":
        clip = re.fullmatch(r"([a-zA-Z0-9_.-]+)@(\d+(?:\.\d+)?)-(\d+(?:\.\d+)?)", item["evidence"])
        if not clip or float(clip[2]) >= float(clip[3]):
            raise ValueError("Use clip-id@start-end with increasing times in seconds")
    return identifier(item["ac"]), identifier(item["key"])


def record(db, batch):
    fields(batch, ["scope", "run", "checks"])
    scope, run = identifier(batch["scope"]), identifier(batch["run"])
    if not isinstance(batch["checks"], list) or not batch["checks"]:
        raise ValueError("Expected a nonempty list of checks")
    saved = 0
    with db:
        db.execute("""CREATE TABLE IF NOT EXISTS events (
            scope TEXT, ac TEXT, key TEXT, run TEXT, detail TEXT,
            recorded TEXT DEFAULT CURRENT_TIMESTAMP, UNIQUE(scope, ac, key, run))""")
        db.execute("BEGIN IMMEDIATE")
        for item in batch["checks"]:
            ac, key = check_entry(item)
            identity = (scope, ac, key)
            existing = db.execute(
                "SELECT detail FROM events WHERE scope=? AND ac=? AND key=? AND run=?",
                (*identity, run)).fetchone()
            if existing:
                if json.loads(existing[0]) != item:
                    raise ValueError("Conflicting check in the same run. Use a fresh run for a retest")
                continue
            if item["verdict"] != "UNVERIFIED":
                last = db.execute(
                    "SELECT detail FROM events WHERE scope=? AND ac=? AND key=? ORDER BY rowid DESC LIMIT 1",
                    identity).fetchone()
                if not last or json.loads(last[0])["verdict"] != "UNVERIFIED":
                    raise ValueError("Only an open gap can receive a retest verdict")
            db.execute("INSERT INTO events(scope, ac, key, run, detail) VALUES (?,?,?,?,?)",
                       (*identity, run, json.dumps(item, ensure_ascii=False)))
            saved += 1
    return {"saved": saved, "duplicates": len(batch["checks"]) - saved}


def review(db, key=None):
    rows = db.execute("""SELECT scope, run, recorded, detail FROM events
                         WHERE (? IS NULL OR key=?) ORDER BY rowid""", (key, key))
    history = [dict(json.loads(detail), scope=scope, run=run, utc=stamp)
               for scope, run, stamp, detail in rows]
    if key:
        return history
    groups = {}
    for event in history:
        group = groups.setdefault(event["key"], {"key": event["key"], "runs": set(),
                                                 "open": {}, "last_retest": None})
        identity = (event["scope"], event["ac"])
        if event["verdict"] == "UNVERIFIED":
            group["runs"].add((event["scope"], event["run"]))
            group["open"][identity] = event
        else:
            group["open"].pop(identity, None)
            group["last_retest"] = event
    for group in groups.values():
        group["blocked_runs"] = len(group.pop("runs"))
        group["open"] = list(group["open"].values())
    return sorted(groups.values(), key=lambda g: (not g["open"], -g["blocked_runs"], g["key"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=identifier)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--record", action="store_true", help="Read one sanitized review batch from stdin")
    mode.add_argument("--key", type=identifier, help="Show history for one evidence key")
    args = parser.parse_args()
    state = Path(os.environ.get("XDG_STATE_HOME") or Path.home() / ".local" / "state")
    path = state / "visual-qa" / (args.project + ".sqlite3")
    try:
        if args.record:
            batch = json.load(sys.stdin)
            path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            with closing(sqlite3.connect(path)) as db:
                result = record(db, batch)
        elif path.exists():
            with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)) as db:
                result = review(db, args.key)
        else:
            result = []
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, ValueError, sqlite3.Error, TypeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
