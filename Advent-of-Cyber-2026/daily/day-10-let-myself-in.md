# Day 10 · Let Myself In

[← Previous](../daily/day-09-next-door-neighbour.md) · [All rooms](../README.md) · [Next →](../daily/day-11-say-the-magic-words.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## What does a parameterized query guarantee?

**Database queries** · A database operation has two separate design questions. How does the application pass a value into the statement? Which records should the caller be allowed to select? A review that addresses only the first question can miss a serious business rule.

## How I would review it

**Python sqlite3 and an in-memory table**

Read the fixed statement in the exercise. The placeholders receive the owner and invoice number as values. The owner condition limits the rows in scope. Identify the source of both values and check the return type before deciding what a caller should display.

## Practice lab · synthetic data

The query returns a one-element tuple for a permitted invoice and None when there is no matching row. That difference lets the caller handle an unavailable record without assuming an amount of zero. A real invoice worth zero would still be a valid row.

## What I would report

Parameter binding separates data from SQL syntax. The ownership condition handles a separate permission decision. I would keep a regression test for both known owners and an unknown identifier, then verify that every caller supplies its owner from trusted application state.

> **Takeaway**  
> SQL parameters keep supplied values separate from the structure of a query.

## Further reading

- [Reproduce the example](../practice/README.md)
- [Related room · Next Door Neighbour](../daily/day-09-next-door-neighbour.md)
- [Python · sqlite3](https://docs.python.org/3/library/sqlite3.html)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · Gwen Vongkasemsiri · 10 December 2026
