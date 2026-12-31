# Day 05 · Open House

[← Previous](../daily/day-04-home-alone.md) · [All rooms](../README.md) · [Next →](../daily/day-06-hllm-alone.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## What could a document disclose unintentionally?

**Public information** · An outward-facing PDF can contain properties that never appear on the printed page. Reviewing those fields is a practical way to think about public information from the publisher’s perspective. It also shows why a name found in a document deserves context.

## How I would review it

**PDF properties and ExifTool**

Work with a document you own. Compare the visible title with the embedded title, author, creation software and dates. Keep any sensitive values in a private review. After producing a cleaned copy, reopen that exact file and check both the visible content and the properties.

## Illustrative case

A college club reuses a poster template. The new poster names the current organizers while the author field carries the previous secretary’s name. Two plausible explanations are inherited template metadata and direct editing by the previous secretary. The field alone cannot distinguish them.

## What I would report

The useful finding is that an outdated identifier would be published. A responsible report can describe the field and the fix without copying the identifier. Add a final exported-file review to the release checklist, especially when several people share templates.

> **Takeaway**  
> Document metadata can reveal author names or software details that the visible page omits.

## Further reading

- [Learning review](../reflection.md)
- [Related room · Unwrap the Evidence](../daily/day-17-unwrap-the-evidence.md)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · David Ackerman · 5 December 2026
