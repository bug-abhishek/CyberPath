# Day 13 · Neighbourhood Watch

[← Previous](../daily/day-12-last-cookie-standing.md) · [All rooms](../README.md) · [Next →](../daily/day-14-the-pickpocket.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## Which events belong in the alert?

**Alert triage** · A dashboard total depends on how the query groups records. A count across the entire portal answers a different question from a count for one account and device. Writing the rule in ordinary language before calculating it makes the alert easier to defend.

## How I would review it

**SIEM concepts and a Python event table**

Choose the accepted login as the reference point. Look back five minutes on the same host for the same account and source. Include events at the start of the interval and exclude the reference time. Keep the excluded rows available for review.

## Practice lab · synthetic data

The sample has five denials across the file. Two qualify. The earlier 08:55 event is outside the interval, the 09:00:15 event belongs to kiosk B and the 09:04 event occurs after the accepted login. The 09:03 export is a different event type.

## What I would report

The count supports reviewing one login sequence. It gives no reason to claim five attempts against one session. I would ask whether the kiosk was shared, whether the account owner expected the login and whether the billing action can be linked through a session record.

> **Takeaway**  
> An alert is a reason to investigate. Its severity alone cannot establish what happened.

## Further reading

- [Reproduce the example](../practice/README.md)
- [Related room · Footprints in the Snow](../daily/day-16-footprints-in-the-snow.md)
- [Python · datetime](https://docs.python.org/3/library/datetime.html)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · Bearded IT Dad · 13 December 2026
