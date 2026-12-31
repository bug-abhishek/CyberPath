"""Offline exercises for the CyberPath learning journal. Python 3.10+."""
from collections import Counter
from datetime import datetime, timezone, timedelta
from pathlib import Path
import csv
import sqlite3


def load_events(filename):
    with Path(filename).open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    for row in rows:
        stamp = datetime.fromisoformat(row["time"])
        if stamp.utcoffset() is None:
            raise ValueError("Time zone required")
        row["time"] = stamp.astimezone(timezone.utc)
    return sorted(rows, key=lambda row: row["time"])


def failures_before(events, success, minutes=5):
    """Count earlier failures for this account, source and host in a fixed window."""
    start = success["time"] - timedelta(minutes=minutes)
    return sum(
        row["event"] == "denied"
        and start <= row["time"] < success["time"]
        and all(row[k] == success[k] for k in ("user", "source", "host"))
        for row in events
    )


def sample_store():
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE invoices (id INTEGER PRIMARY KEY, owner TEXT, amount INTEGER);
        INSERT INTO invoices VALUES (40, 'north', 900), (41, 'south', 600);
        CREATE TABLE stock (sku TEXT PRIMARY KEY, units INTEGER CHECK(units >= 0));
        INSERT INTO stock VALUES ('headset', 1);
    """)
    return db


def invoice(db, session_owner, invoice_id):
    # The calling application must supply the authenticated owner.
    return db.execute(
        "SELECT amount FROM invoices WHERE owner = ? AND id = ?",
        (session_owner, invoice_id),
    ).fetchone()


def reserve(db, sku):
    with db:
        result = db.execute(
            "UPDATE stock SET units = units - 1 WHERE sku = ? AND units > 0",
            (sku,),
        )
    return result.rowcount == 1


def main():
    events = load_events(Path(__file__).with_name("events.csv"))
    for row in events:
        print(row["time"].strftime("%H:%M:%S UTC"), row["host"], row["event"], row["source"])
        if row["event"] == "accepted":
            print("  Prior matching denials in five minutes:", failures_before(events, row))
    print("Event totals:", dict(sorted(Counter(e["event"] for e in events).items())))
    db = sample_store()
    try:
        print("North reads invoice 40:", invoice(db, "north", 40))
        print("North reads invoice 41:", invoice(db, "north", 41))
        print("Two reservations for one unit:", [reserve(db, "headset") for _ in range(2)])
    finally:
        db.close()


if __name__ == "__main__":
    main()
