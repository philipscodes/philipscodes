# Vision 360 IT Operations Lab: backup and recovery drill

Everything runs locally against SQLite files the script creates from fictional transactions. No network, credentials, customer records, or external packages are used. Python 3.9+ is sufficient. No production connection or promotion is possible through this program.

## Run

1. Download [recovery_drill.py](./recovery_drill.py) and save it in an empty folder.
2. In that folder, run **python3 recovery_drill.py** (Windows: **py -3 recovery_drill.py**).
3. Use **python3 recovery_drill.py --json** to export machine-readable evidence.

## What the demonstration proves

- A recent fixture matches the separately held reference checksum, opens as a valid SQLite database, and contains the expected records.
- A changed file, an intact but stale backup, and a checksum-valid fixture with incorrect business data are all rejected without producing a restored database.
- The accepted backup is copied only to a new temporary sandbox. Two post-backup receipt events, including a negative adjustment, are applied once. A repeated journal does not double-count. Reusing a reference with a different value rolls back the entire batch.
- Four restored transactions match the synthetic source row for row, totaling AED 3,603.33. The source file checksum remains unchanged through recovery.

## Operating boundary

The reference digest lives in process memory and is trusted only in this scenario; checksums do not provide source authenticity. In real operations, independently protect the backup manifest and the reconciliation journal, verify their provenance, test restoration under real system constraints, and keep any production promotion behind an explicit authorized change. The six-hour backup age and 24-hour rejection threshold are simulated policy values, not an RPO commitment. The script's local timing is not an RTO measurement or an SLA. It does not test encryption, off-site retention or any hosting service.

## Verified run

This synthetic scenario passed all 10 checks in an isolated environment: the backup was verified, the restored ledger reconciled, and the source remained unchanged. The business decision is to verify recovery before promoting a copy, then apply newer records exactly once. This result does not establish that any production system or customer backup is recoverable.
