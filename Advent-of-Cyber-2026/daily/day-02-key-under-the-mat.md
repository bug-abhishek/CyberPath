# Day 02 · Key Under the Mat

[← Previous](../daily/day-01-whos-home.md) · [All rooms](../README.md) · [Next →](../daily/day-03-gone-phishing.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## What changes when one password is exposed?

**Password reuse** · Password reuse ties otherwise independent services together. A strong password still creates that dependency if it is copied across sites. A second factor changes what is required to complete sign-in, while recovery methods determine how someone can regain access when a factor is lost.

## How I would review it

**Password manager and account activity history**

Review the provider’s security page from a trusted device. Separate a warning about an exposed password from a record of a successful login. Check enrolled factors, recovery details and existing sessions. Record the actions taken without placing a password or recovery code in a report.

## Illustrative case

A student gets a reuse warning for a study site and email. The study site shows no recent activity. Email is the recovery channel for several services, so its security matters even if the warning first appeared elsewhere. The warning alone cannot establish that anyone read a message.

## What I would report

The priority is protecting the recovery account, replacing reused credentials everywhere and reviewing active sessions. A useful closure record would list which services were reviewed, when access was checked and which uncertainties remain.

> **Takeaway**  
> A password exposed on one service can put other accounts at risk when it is reused.

## Further reading

- [Learning review](../reflection.md)
- [Related room · The Pickpocket](../daily/day-14-the-pickpocket.md)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · UnixGuy · 2 December 2026
