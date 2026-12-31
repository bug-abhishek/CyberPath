# Day 16 · Footprints in the Snow

[← Previous](../daily/day-15-who-turned-out-the-lights.md) · [All rooms](../README.md) · [Next →](../daily/day-17-unwrap-the-evidence.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## Why does a five-minute window give a different count?

**Authentication logs** · Log timestamps carry assumptions about location and clock settings. Sorting strings from different time zones makes apparently plausible timelines that can be hours out of order. An investigation should retain the original value and use a common time base for comparisons.

## How I would review it

**Python datetime and CSV records**

The sample parser requires a UTC offset. It converts every timestamp to UTC before sorting. For a success at 09:02 UTC, the five-minute window starts at 08:57. A denial exactly at 09:02 is excluded because it cannot be described as earlier.

## Practice lab · synthetic data

The source row stamped 14:30 in India becomes 09:00 UTC. That places it two minutes before the accepted event. The five-minute rule returns two matching denials. Shrinking the window to one minute returns zero. Expanding it to seven minutes brings the 08:55 event back and returns three.

## What I would report

The logs have not changed. The inclusion rule has. Reporting the window, identity fields and timezone makes the count reproducible. Clock drift remains a separate issue because converting time zones cannot correct a device that recorded the wrong time.

> **Takeaway**  
> A burst of failed logins and a later success may be related, but timing alone is weak evidence.

## Further reading

- [Reproduce the example](../practice/README.md)
- [Related room · Merry Christmas, Ya Filthy Animal](../daily/day-24-merry-christmas-ya-filthy-animal.md)
- [Python · datetime](https://docs.python.org/3/library/datetime.html)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · Cybersecurity with G · 16 December 2026
