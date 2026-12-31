# Day 08 · Behind Every Door

[← Previous](../daily/day-07-home-page-alone.md) · [All rooms](../README.md) · [Next →](../daily/day-09-next-door-neighbour.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## What should a release contain?

**Web exposure** · A website’s navigation is a poor inventory of the files shipped with it. An old export can stay in a deployment even after its menu entry disappears. The practical lesson for a project owner is to control the build output and check the access policy for each class of content.

## How I would review it

**Build manifest and deployment configuration**

Compare a local release bundle with the approved file list. Classify entries as public assets, internal resources or unexpected additions. Review the publishing rules for each directory. Keep the presence of a file separate from proof that a visitor could retrieve it.

## Illustrative case

A student project includes a sample invoice in the documentation folder. The static site generator copies the whole folder into the release. The invoice has no visible link. At this point the evidence establishes an unintended inclusion. Establishing public access requires checking how that build was served.

## What I would report

Remove the document from the release inputs, rebuild and compare the new manifest. A small automated check for unexpected exports can catch the same mistake next time. If the original contained real customer data, involve the owner in reviewing potential exposure.

> **Takeaway**  
> Removing a link from navigation leaves the underlying resource in place.

## Further reading

- [Learning review](../reflection.md)
- [Related room · Next Door Neighbour](../daily/day-09-next-door-neighbour.md)
- [OWASP · Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · Brenda Leyva · 8 December 2026
