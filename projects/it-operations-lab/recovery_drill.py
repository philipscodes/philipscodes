#!/usr/bin/env python3
"""A local SQLite recovery rehearsal; only program-generated fixtures are accepted."""
import argparse
from contextlib import closing
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import shutil
import sqlite3
import tempfile

NOW = datetime(2026, 12, 20, 12, tzinfo=timezone.utc)
FRESH = NOW - timedelta(hours=6)
MAX_AGE = timedelta(hours=24)
BASE = (("R-001", 145834), ("R-002", 79166))
LATER = (("R-003", 145833), ("R-004", -10500))
SCHEMA = "CREATE TABLE receipts (ref TEXT PRIMARY KEY NOT NULL, minor INTEGER NOT NULL CHECK(typeof(minor)='integer'))"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def readonly(path):
    return sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)


def ledger(path):
    with closing(readonly(path)) as db:
        return db.execute("SELECT ref, minor FROM receipts ORDER BY ref").fetchall()


def replay(db, changes):
    applied = 0
    with db:
        for ref, minor in changes:
            prior = db.execute("SELECT minor FROM receipts WHERE ref=?", (ref,)).fetchone()
            if prior is None:
                db.execute("INSERT INTO receipts VALUES (?, ?)", (ref, minor))
                applied += 1
            elif prior[0] != minor:
                raise ValueError(f"conflicting amount for {ref}")
    return applied


def restore(backup, expected_hash, taken, destination):
    age = NOW - taken
    if age < timedelta(0) or age > MAX_AGE:
        return "rejected_freshness"
    if digest(backup) != expected_hash:
        return "rejected_checksum"
    with closing(readonly(backup)) as candidate:
        if candidate.execute("PRAGMA integrity_check").fetchall() != [("ok",)]:
            return "rejected_sqlite_integrity"
        if ledger(backup) != list(BASE):
            return "rejected_expected_records"
    # Destination is internal, in a new temporary directory; exclusive creation.
    with backup.open("rb") as source, destination.open("xb") as target:
        shutil.copyfileobj(source, target)
    return "restored_to_sandbox"


def drill():
    start = datetime.now(timezone.utc)
    with tempfile.TemporaryDirectory(prefix="v360-synthetic-") as temp:
        root = Path(temp)
        source, backup, sandbox = (root / n for n in ("source.sqlite", "backup.sqlite", "restore.sqlite"))
        with closing(sqlite3.connect(source)) as db:
            db.execute(SCHEMA)
            db.commit()
            replay(db, BASE)
            with closing(sqlite3.connect(backup)) as destination:
                db.backup(destination)
            replay(db, LATER)
        trusted_fixture_checksum = digest(backup)
        source_before = digest(source)
        damaged = root / "damaged.sqlite"
        shutil.copyfile(backup, damaged)
        # Model disk/storage corruption by appending a byte to a disposable copy.
        with damaged.open("ab") as bad:
            bad.write(b"\x00")
        wrong = root / "wrong.sqlite"
        shutil.copyfile(backup, wrong)
        with closing(sqlite3.connect(wrong)) as db, db:
            db.execute("UPDATE receipts SET minor=minor+1 WHERE ref='R-001'")
        cases = []

        def observe(label, expected, actual):
            cases.append({"check": label, "expected": expected, "observed": actual, "pass": actual == expected})

        observe("changed backup rejected", "rejected_checksum", restore(damaged, trusted_fixture_checksum, FRESH, sandbox))
        observe("stale backup rejected", "rejected_freshness", restore(backup, trusted_fixture_checksum, NOW-timedelta(days=2), sandbox))
        observe("wrong records rejected even with matching fixture checksum", "rejected_expected_records", restore(wrong, digest(wrong), FRESH, sandbox))
        observe("no output for rejected inputs", False, sandbox.exists())
        restored = restore(backup, trusted_fixture_checksum, FRESH, sandbox)
        observe("fresh backup restored only to scratch", "restored_to_sandbox", restored)
        if restored == "restored_to_sandbox":
            with closing(sqlite3.connect(sandbox)) as db:
                db.execute("PRAGMA integrity_check").fetchall()
                observe("post-backup journal items applied", 2, replay(db, LATER))
                observe("replayed journal does not duplicate transactions", 0, replay(db, LATER))
                try:
                    replay(db, (("R-005", 100), ("R-003", 10)))
                    conflict = "not blocked"
                except ValueError:
                    conflict = "blocked"
                observe("conflicting journal rolled back atomically", ["blocked", 0], [conflict, db.execute("SELECT count(*) FROM receipts WHERE ref='R-005'").fetchone()[0]])
            readings = ledger(sandbox)
            observe("restored ledger matches all synthetic source records", ledger(source), readings)
        else:
            readings = []
        observe("source was not modified by recovery", source_before, digest(source))
        cases[-1]["expected"] = "unchanged"
        cases[-1]["observed"] = "unchanged" if cases[-1]["pass"] else "changed"
        return {
            "mode": "synthetic lab only",
            "fixture_time_utc": NOW.isoformat(),
            "backup_age_hours": 6,
            "demo_maximum_age_hours": 24,
            "completed_utc": datetime.now(timezone.utc).isoformat(),
            "local_run_seconds": round((datetime.now(timezone.utc)-start).total_seconds(), 3),
            "restored_receipts": len(readings),
            "restored_total_minor": sum(x[1] for x in readings),
            "currency": "AED (simulated)",
            "cases": cases,
            "passed": all(case["pass"] for case in cases),
        }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Print the drill evidence as JSON")
    args = parser.parse_args()
    result = drill()
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print("Vision 360 IT Operations Lab | Synthetic backup and recovery")
        for case in result["cases"]:
            print(f"{'PASS' if case['pass'] else 'FAIL'}  {case['check']}")
        print(f"Reconciled {result['restored_receipts']} entries; total {result['restored_total_minor']/100:,.2f} simulated AED.")
        print("No production access. No promotion. No live recovery SLA established.")
    raise SystemExit(0 if result["passed"] else 1)
