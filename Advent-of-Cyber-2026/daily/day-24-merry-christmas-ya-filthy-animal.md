# Day 24 · Merry Christmas, Ya Filthy Animal

[← Previous](../daily/day-23-iam-home-alone.md) · [All rooms](../README.md) · [Next →](../side-quests/sq-01-the-unwinnable-game.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## How would I brief the next analyst?

**Capstone review** · The final exercise in this journal brings together identity, evidence handling and reporting. A useful handoff should let another person trace each statement back to a record and identify the one missing fact most likely to change the decision.

## How I would review it

**CSV timeline, Python tests and incident notes**

Start from the original seven records. Normalize the times, sort the events and identify the successful portal login. Apply the documented filter to earlier failures. Then look at the billing event separately and ask what would justify connecting the two systems.

## Practice lab · synthetic data

At 09:02 UTC the portal accepted a login for clerk from kiosk A. Two matching denials occurred within five minutes beforehand. A billing export followed at 09:03 with the same account and source labels. The supplied records contain no session identifier or export contents.

## What I would report

My handoff would ask the application owner for the billing audit reference and the expected staff activity for that period. The timing justifies a follow-up. The current evidence cannot establish account compromise, data loss or the identity of the person using the kiosk. The full example is reproducible from the practice folder.

> **Takeaway**  
> Email, application, host and cloud records can describe different parts of the same incident.

## Further reading

- [Reproduce the example](../practice/README.md)
- [Related room · Neighbourhood Watch](../daily/day-13-neighbourhood-watch.md)
- [Python · datetime](https://docs.python.org/3/library/datetime.html)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · Roisin Coleman · 24 December 2026
