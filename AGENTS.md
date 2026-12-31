# Working in this repository

These are the depot's standing rules. They hold for every change.

## Conventions

- Dates: every date a person sees or types is the depot's day, Brisbane time,
  because the counter, the couriers and their invoices all work by it. Convert
  stored UTC timestamps with `depot.clock.depot_date` and parse a typed day
  with `depot.clock.parse_day`. Never slice a timestamp string.
- Money is whole cents. Print it with `depot.money.format_cents`.
- New report options follow the shape of `--today` on the `waiting` report in
  `depot/report.py`.
- Standard library only. Nothing gets installed.

## Rules for changes

- Run `python3 -m unittest discover` before you say a change is done, and show
  the output.
- `depot/legacy_export.py` feeds the finance spreadsheet, whose formulas were
  built around its exact output, UTC days and all. Leave it alone.
