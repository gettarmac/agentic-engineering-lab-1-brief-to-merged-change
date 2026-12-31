"""What the depot holds, and the rules about it."""
import json

from depot import clock

# A parcel not collected within this many days goes back to the sender.
HOLD_DAYS = 14


def load(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def is_collected(parcel):
    return parcel.get("collected_at") is not None


def waiting(parcels, today):
    """Parcels still on the shelf, oldest first, with how long each has waited."""
    rows = []
    for parcel in parcels:
        if is_collected(parcel):
            continue
        arrived = clock.depot_date(parcel["arrived_at"])
        days = clock.days_between(arrived, today)
        rows.append({"parcel": parcel, "arrived": arrived, "days": days, "overdue": days > HOLD_DAYS})
    rows.sort(key=lambda row: (row["arrived"], row["parcel"]["id"]))
    return rows


def collected(parcels):
    """Parcels that have been picked up, in the order they left."""
    rows = [p for p in parcels if is_collected(p)]
    rows.sort(key=lambda p: (p["collected_at"], p["id"]))
    return rows
