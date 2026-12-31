# Day 17 · Unwrap the Evidence

[← Previous](../daily/day-16-footprints-in-the-snow.md) · [All rooms](../README.md) · [Next →](../daily/day-18-homemade.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## What does a file really contain?

**File forensics** · The extension is a label. The opening bytes may identify a format family. A parser can test whether the internal structure makes sense. Metadata can add context, but it can also be missing, stale or inherited from another file. These signals answer different questions.

## How I would review it

**File properties, ExifTool and a forensic working copy**

Record the source, acquisition method and path before examining a copy. Compare the extension with a format identification result. If a tool reports embedded material, check whether the containing format normally includes that structure. Preserve the original and label any extracted copies.

## Illustrative case

A file called poster.jpg is identified as a PNG by a format reader. A second viewer opens the image correctly as PNG. This supports a mismatch between the name and content. A simple export or rename could explain the discrepancy. There is no evidence here of deliberate concealment.

## What I would report

A defensible finding would record the expected format, observed format, method and uncertainty. My earlier USB practical also separated hidden entries from deleted entries. Those properties describe directory state, whereas this example concerns content. Combining them into a single “suspicious file” label loses useful detail.

> **Takeaway**  
> A filename extension, file signature and metadata describe different properties of a file.

## Further reading

- [Earlier forensic work](../forensics.md)
- [Related room · /home Alone](../daily/day-04-home-alone.md)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · Isabella Rocha · 17 December 2026
