# Day 18 · Homemade

[← Previous](../daily/day-17-unwrap-the-evidence.md) · [All rooms](../README.md) · [Next →](../daily/day-19-battle-plan.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## When is a familiar Windows process worth reviewing?

**Windows telemetry** · The same application can be used for ordinary administration or unexpected activity. A process name alone provides little context. The account, parent process, time and associated records help explain how it started and whether it fits the device’s normal use.

## How I would review it

**Sysmon process creation records and Volatility 3**

For a live monitoring example, compare process creation events with the approved job schedule. For a memory image, document the acquisition time and inspect the process list as a snapshot. Keep these two types of evidence separate because a snapshot can miss a short-lived process.

## Illustrative case

A scripting process appears during a maintenance window. Its parent is the management agent and the account matches the approved job. This makes routine maintenance plausible. A matching job identifier and change ticket would make the explanation stronger. The process name by itself settles very little.

## What I would report

My earlier memory practical returned familiar names including services.exe and svchost.exe. That establishes presence in the listing. To evaluate a particular instance I would need more context, such as its parent, executable location and start time. The process list alone cannot certify the machine as clean.

> **Takeaway**  
> A familiar executable can be used in an unusual context.

## Further reading

- [Earlier forensic work](../forensics.md)
- [Related room · Who’s Home?](../daily/day-01-whos-home.md)
- [Microsoft · Sysmon](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · Anu Sharma · 18 December 2026
