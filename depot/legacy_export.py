"""The old CSV export, kept because the finance spreadsheet reads its output.

Its dates are the UTC day, not the depot's day. Finance's formulas were built
around that, so the output must stay exactly as it is. Do not copy this file's
date handling into anything new; new code goes through depot/clock.py.
"""
import csv
import sys

from depot import parcels


def export(rows, out):
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["id", "collected_on", "courier", "fee_cents"])
    for parcel in rows:
        collected_on = parcel["collected_at"][:10]
        writer.writerow([parcel["id"], collected_on, parcel["courier"], parcel["fee_cents"]])


if __name__ == "__main__":
    export(parcels.collected(parcels.load(sys.argv[1])), sys.stdout)
