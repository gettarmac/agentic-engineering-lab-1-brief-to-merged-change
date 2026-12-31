import io
import json
import os
import tempfile
import unittest
from datetime import date

from depot import clock, parcels, report
from depot.money import format_cents

SHELF = [
    {"id": "P-0001", "recipient": "A", "arrived_at": "2026-03-01T14:30:00Z", "collected_at": None, "courier": "Brisbane Couriers", "fee_cents": 750},
    {"id": "P-0002", "recipient": "B", "arrived_at": "2026-02-10T01:00:00Z", "collected_at": None, "courier": "Brisbane Couriers", "fee_cents": 750},
    {"id": "P-0003", "recipient": "C", "arrived_at": "2026-03-01T01:00:00Z", "collected_at": "2026-03-03T02:00:00Z", "courier": "Northside Freight", "fee_cents": 1200},
    {"id": "P-0004", "recipient": "D", "arrived_at": "2026-03-01T02:00:00Z", "collected_at": "2026-03-02T14:30:00Z", "courier": "Brisbane Couriers", "fee_cents": 950},
]


def run(*argv):
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "parcels.json")
        with open(path, "w", encoding="utf-8") as handle:
            json.dump(SHELF, handle)
        out = io.StringIO()
        code = report.main(["--data", path, *argv], out)
        return code, out.getvalue()


class ClockTest(unittest.TestCase):
    def test_a_late_evening_utc_timestamp_is_the_next_depot_day(self):
        self.assertEqual(clock.depot_date("2026-03-01T14:30:00Z"), date(2026, 3, 2))

    def test_a_morning_utc_timestamp_is_the_same_depot_day(self):
        self.assertEqual(clock.depot_date("2026-03-01T01:00:00Z"), date(2026, 3, 1))


class MoneyTest(unittest.TestCase):
    def test_cents_print_as_dollars(self):
        self.assertEqual(format_cents(750), "$7.50")
        self.assertEqual(format_cents(12000), "$120.00")


class WaitingTest(unittest.TestCase):
    def test_waiting_lists_only_parcels_on_the_shelf(self):
        code, text = run("waiting", "--today", "2026-03-09")
        self.assertEqual(code, 0)
        self.assertIn("P-0001", text)
        self.assertNotIn("P-0003", text)
        self.assertIn("2 parcels", text)

    def test_waiting_counts_days_from_the_depot_day_of_arrival(self):
        rows = parcels.waiting(SHELF, date(2026, 3, 9))
        first = [row for row in rows if row["parcel"]["id"] == "P-0001"][0]
        self.assertEqual(first["days"], 7)

    def test_a_parcel_past_the_hold_is_flagged_for_return(self):
        _, text = run("waiting", "--today", "2026-03-09")
        line = [line for line in text.splitlines() if line.startswith("P-0002")][0]
        self.assertIn("RETURN TO SENDER", line)


class CollectedTest(unittest.TestCase):
    def test_collected_lists_every_pickup_with_its_depot_day(self):
        code, text = run("collected")
        self.assertEqual(code, 0)
        self.assertIn("P-0004  2026-03-03  Brisbane Couriers  $9.50", text)
        self.assertIn("P-0003  2026-03-03  Northside Freight  $12.00", text)

    def test_collected_ends_with_the_count_and_the_fees(self):
        _, text = run("collected")
        self.assertEqual(text.splitlines()[-1], "2 parcels, $21.50")


if __name__ == "__main__":
    unittest.main()
