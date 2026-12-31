# Day 01 · Who’s Home?

[All rooms](../README.md) · [Next →](../daily/day-02-key-under-the-mat.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## Which account was active?

**Windows accounts** · An account can exist for months without anyone using it. The first distinction I want to make in a Windows review is between a configured identity, an attempted sign-in and an established session. Each requires a different source. A screenshot of the Users panel only answers the first part.

## How I would review it

**Windows Event Viewer and the account inventory**

Start with the machine and time range. Record the account identifier alongside its display name, then separate successful events from failures. Check the logon type before describing a person as physically present. A network connection can produce account activity while nobody is at the keyboard.

## Practice lab · synthetic data

The portal recorded one successful sign-in for clerk. A billing export followed a minute later under the same label. The two systems agree on the name, but the sample contains no shared session identifier. That leaves open whether one session produced both events.

## What I would report

An account name is useful for filtering. For attribution I would ask for a session identifier, the authentication method and the device assignment at that time. A shared till would make a name alone especially weak evidence.

> **Takeaway**  
> An account list shows who could sign in. Event logs show which accounts actually had activity.

## Further reading

- [Reproduce the example](../practice/README.md)
- [Related room · Homemade](../daily/day-18-homemade.md)
- [Microsoft · Sysmon](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · NetworkChuck · 1 December 2026
