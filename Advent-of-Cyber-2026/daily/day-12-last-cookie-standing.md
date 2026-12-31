# Day 12 · Last Cookie Standing

[← Previous](../daily/day-11-say-the-magic-words.md) · [All rooms](../README.md) · [Next →](../daily/day-13-neighbourhood-watch.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## Can two buyers reserve the last headset?

**Concurrent requests** · The stock rule sounds simple until two requests arrive close together. If both read one available unit before either records its change, both can make a promise the shop cannot fulfil. A final stock count of zero alone might conceal that mistake.

## How I would review it

**SQLite conditional update and row count**

The sample uses a single update that requires a positive quantity before decrementing it. The function treats one changed row as a successful reservation. Inspect the decision returned to each caller as well as the final quantity in the table.

## Practice lab · synthetic data

The fixture begins with one headset. Two successive calls return True and False. The final count is zero. A missing product also returns False. The tests cover the last unit and a missing SKU, which have the same outward result for different reasons.

## What I would report

This is a sequential regression test. It leaves simultaneous connections, retries and payment failures untested. A production review would additionally check whether a repeated checkout can create more than one order and whether a failed payment releases a reservation exactly once.

> **Takeaway**  
> Two requests can each see the same remaining stock before either records a sale.

## Further reading

- [Reproduce the example](../practice/README.md)
- [Related room · Next Door Neighbour](../daily/day-09-next-door-neighbour.md)
- [SQLite · UPDATE](https://www.sqlite.org/lang_update.html)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · Bitten Tech · 12 December 2026
