# Day 14 · The Pickpocket

[← Previous](../daily/day-13-neighbourhood-watch.md) · [All rooms](../README.md) · [Next →](../daily/day-15-who-turned-out-the-lights.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## What remains at risk after a password reset?

**Information stealers** · An account can have several kinds of access material. A password helps establish identity, a session keeps the user signed in and an application grant may allow a separate service to continue working. Each has its own lifetime and revocation mechanism.

## How I would review it

**Account activity and endpoint incident records**

Write down the earliest credible exposure time and which device was involved. Separate suspected access from confirmed actions. Check the provider’s session history and connected applications. Keep secret values out of the case record and follow the organization’s incident procedures.

## Illustrative case

A staff member reports a suspicious download. A password change is recorded at 11:10, but an earlier browser session still appears in the account inventory. Its presence does not establish misuse. It does show why a password-change receipt alone gives an incomplete account of recovery.

## What I would report

A closure note should identify which sessions were revoked, which grants were reviewed and whether the endpoint was cleared for use. If session history is unavailable, record that gap. A clean-looking activity list cannot rule out actions the provider never logged.

> **Takeaway**  
> A stolen session can remain useful even after a password change.

## Further reading

- [Learning review](../reflection.md)
- [Related room · Key Under the Mat](../daily/day-02-key-under-the-mat.md)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · Talking Sasquach · 14 December 2026
