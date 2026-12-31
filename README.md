# Parcel depot reports

> **This is practice code.** It belongs to lab 1 of [Agentic engineering](https://gettarmac.com/agentic-engineering), Tarmac's free course on building software with AI coding tools. The business, the people and the data are made up. You turn a vague request into a clear brief, have an AI coding tool make the change, and check the result.

The reports the depot counter runs each morning. Parcels arrive from couriers,
wait on the shelf, and are collected by the people they are addressed to. The
courier is paid a handling fee for each parcel collected.

Nothing to install. You need Python 3.9 or newer.

```sh
python3 -m depot.report waiting --today 2026-03-09   # what is still on the shelf
python3 -m depot.report collected                    # what has been picked up
python3 -m unittest discover                         # the tests
```

## What is where

| Part | File |
| --- | --- |
| The reports and their options | `depot/report.py` |
| The rules: what is waiting, what is collected, the 14-day hold | `depot/parcels.py` |
| The depot's day (Brisbane, UTC+10, all year) | `depot/clock.py` |
| Money as cents, printed as dollars | `depot/money.py` |
| The old CSV export finance still reads | `depot/legacy_export.py` |
| The parcels | `data/parcels.json` |
| The tests | `tests/` |

Timestamps in the data are UTC. Every date a person sees or types is the
depot's own day, so it goes through `depot/clock.py`. A parcel collected at
14:30 UTC on 1 March was collected at half past midnight on 2 March in the
depot.
