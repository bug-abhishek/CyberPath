# Day 19 · Battle Plan

[← Previous](../daily/day-18-homemade.md) · [All rooms](../README.md) · [Next →](../daily/day-20-casing-the-joint.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## Where does permission end?

**Assessment scope** · Scope is a working agreement about assets, activities, time and responsibilities. A project can depend on a third-party payment service without giving its owner the authority to approve testing of that service. A clear boundary should survive changes in personnel during an assessment.

## How I would review it

**Scope register and decision log**

Write down the authorized environment, the named owner, the permitted activities and the stop conditions. Mark dependencies separately. If a new dependency appears, record the question and route it to the owner before expanding the work.

## Illustrative case

A fictional college project authorizes a review of a local invoice demo with generated data. The demo references an external payment provider. The local database checks are covered by the agreement. Any interaction with the provider would need separate authorization, so the exercise stays offline.

## What I would report

A useful handoff gives another teammate enough information to continue without guessing. It identifies the exact dataset, the permitted work, where results belong and whom to contact if real customer information appears. The practice folder in this repository follows a narrow boundary by using generated records only.

> **Takeaway**  
> Written scope defines which assets and activities a security assessment covers.

## Further reading

- [Learning review](../reflection.md)
- [Related room · Casing the Joint](../daily/day-20-casing-the-joint.md)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · Vicious Chxld · 19 December 2026
