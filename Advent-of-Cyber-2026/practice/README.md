# Offline practice · Seven records and a one-unit shop

[← Portfolio](../README.md) · [Code](review.py) · [Tests](test_review.py) · [Input CSV](events.csv)

This independent exercise uses invented records and an in-memory SQLite database. It makes no network requests and requires no account, packages or TryHackMe files.

## Reproduce the results

From the repository root, use Python 3.10 or later. On Windows, substitute `py` for `python3` if needed.

```sh
cd Advent-of-Cyber-2026/practice
python3 review.py
python3 -m unittest -v
```

The test suite contains eight checks. Each database test starts with a fresh store.

## 01 · Count only events that meet the rule

The source file mixes local time and UTC. Convert to UTC, then match the host, account and source of the accepted login. Include the five minutes before 09:02 and exclude 09:02 itself.

| UTC | Source | Event | Decision |
| --- | --- | --- | --- |
| 08:55:00 | kiosk-a | Denied | Too early |
| 09:00:00 | kiosk-a | Denied | Count it. The input uses 14:30 at UTC+05:30 |
| 09:00:15 | kiosk-b | Denied | Different source |
| 09:00:35 | kiosk-a | Denied | Count it |
| 09:02:00 | kiosk-a | Accepted | Reference point |
| 09:03:00 | kiosk-a | Export | Different host and event type |
| 09:04:00 | kiosk-a | Denied | Later than the reference point |

**Result** · Two denials qualify. The export warrants a separate question because the file provides no shared session identifier. The same identity label can appear on multiple systems.

**Try changing one assumption** · In a copy, change the 09:00:15 source from kiosk-b to kiosk-a. Predict the new result before running the program. The matching count should rise to three while the total remains five. The original fixture tests intentionally expect two.

## 02 · Test the ownership boundary

North may read invoice 40. Invoice 41 belongs to South. The database lookup includes both owner and ID. Keeping the ID fixed while switching the simulated owner verifies that a missing row for North is meaningful. The caller supplies the owner in this toy example. A deployed service would need a trusted authentication layer.

## 03 · Check the last reservation

The store begins with a single headset. A conditional update decreases the quantity only when stock remains. The first call changes one row and the second changes none. The final count is also checked. This models sequential requests and leaves true concurrent transactions for a separate test.

## Recorded output

```text
08:55:00 UTC portal denied kiosk-a
09:00:00 UTC portal denied kiosk-a
09:00:15 UTC portal denied kiosk-b
09:00:35 UTC portal denied kiosk-a
09:02:00 UTC portal accepted kiosk-a
  Prior matching denials in five minutes: 2
09:03:00 UTC billing export kiosk-a
09:04:00 UTC portal denied kiosk-a
Event totals: {'accepted': 1, 'denied': 5, 'export': 1}
North reads invoice 40: (900,)
North reads invoice 41: None
Two reservations for one unit: [True, False]
```

[Alert triage](../daily/day-13-neighbourhood-watch.md) · [Invoice permissions](../daily/day-09-next-door-neighbour.md) · [Last unit](../daily/day-12-last-cookie-standing.md)
