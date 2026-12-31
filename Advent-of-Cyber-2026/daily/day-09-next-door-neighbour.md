# Day 09 · Next Door Neighbour

[← Previous](../daily/day-08-behind-every-door.md) · [All rooms](../README.md) · [Next →](../daily/day-10-let-myself-in.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## Who is allowed to read invoice 41?

**Object permissions** · An invoice belongs to a specific customer or branch. Knowing the invoice number is useful for selecting the record, but the application still needs a trusted identity to decide who may read it. A reliable test includes both an allowed case and a denied case.

## How I would review it

**Python unittest and SQLite**

The practice database assigns invoice 40 to North and invoice 41 to South. The lookup binds both the authenticated owner and the requested identifier. Hold the requested invoice constant while changing the simulated owner. Then keep the owner constant and ask for a missing record.

## Practice lab · synthetic data

North receives a row containing 900 for invoice 40 and no row for 41. South receives a row containing 600 for invoice 41. The positive South result matters because it establishes that the record exists. Without it, the North result could be explained by missing data.

## What I would report

The exercise verifies ownership filtering inside one database function. A real application also needs to derive the owner from a trusted session and apply equivalent checks to downloads and exports. The example deliberately has no web login, so it cannot establish those properties.

> **Takeaway**  
> Being signed in establishes identity. Access to each specific record still needs an authorization decision.

## Further reading

- [Reproduce the example](../practice/README.md)
- [Related room · Let Myself In](../daily/day-10-let-myself-in.md)
- [OWASP · Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · Medusa · 9 December 2026
