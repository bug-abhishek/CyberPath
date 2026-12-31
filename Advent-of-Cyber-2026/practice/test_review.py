import unittest
from pathlib import Path
from datetime import timedelta
from review import load_events, failures_before, sample_store, invoice, reserve


class TimelineTests(unittest.TestCase):
    def setUp(self):
        self.rows = load_events(Path(__file__).with_name("events.csv"))
        self.login = next(row for row in self.rows if row["event"] == "accepted")

    def test_order(self):
        self.assertEqual(self.rows[1]["time"].isoformat(), "2026-12-15T09:00:00+00:00")

    def test_window(self):
        self.assertEqual(failures_before(self.rows, self.login), 2)
        self.assertEqual(failures_before(self.rows, self.login, 1), 0)
        self.assertEqual(failures_before(self.rows, self.login, 7), 3)

    def test_exclude_other_identities_and_simultaneous_events(self):
        event = dict(self.login, event="denied")
        earlier = dict(event, time=event["time"] - timedelta(seconds=1))
        other = [{**earlier, key: "other"} for key in ("user", "source", "host")]
        self.assertEqual(failures_before(other + [event], self.login), 0)


class StoreTests(unittest.TestCase):
    def setUp(self):
        self.db = sample_store()
        self.addCleanup(self.db.close)

    def test_allowed_record(self):
        self.assertEqual(invoice(self.db, "north", 40), (900,))

    def test_owner_boundary(self):
        self.assertIsNone(invoice(self.db, "north", 41))
        self.assertEqual(invoice(self.db, "south", 41), (600,))

    def test_unknown_invoice(self):
        self.assertIsNone(invoice(self.db, "north", 99))

    def test_last_unit(self):
        self.assertTrue(reserve(self.db, "headset"))
        self.assertFalse(reserve(self.db, "headset"))
        self.assertEqual(self.db.execute("SELECT units FROM stock").fetchone(), (0,))

    def test_unknown_item(self):
        self.assertFalse(reserve(self.db, "charger"))
