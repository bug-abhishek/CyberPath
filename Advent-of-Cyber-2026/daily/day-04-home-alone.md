# Day 04 · /home Alone

[← Previous](../daily/day-03-gone-phishing.md) · [All rooms](../README.md) · [Next →](../daily/day-05-open-house.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## Why did the same filename lead to two results?

**Linux paths** · A path is part of the evidence. In a shell, the current working directory supplies context that disappears when a command is copied into a notebook. Two files can share the same short name while belonging to different stages of an investigation.

## How I would review it

**Linux shell and file metadata**

On a practice copy, use `pwd` to record the working directory and `ls -la` to include dotfiles. Compare full paths, byte counts and timestamps. If a symbolic link is involved, document the link and its destination separately. Keep derived files in a different directory.

## Illustrative case

Suppose a case contains `original/report.txt` and `working/report.txt`. The second file has extra lines added during analysis. A note saying “report.txt contains 14 lines” leaves another analyst unable to reproduce the observation. Adding the directory and naming the transformation fixes the ambiguity.

## What I would report

This connects with my disk-forensics practical. Distinguishing an original image from an exported file matters just as much as distinguishing directories. A clear path and a short description of how a copy was produced make the note usable by someone else.

> **Takeaway**  
> A relative path depends on the current directory. An absolute path starts at the filesystem root.

## Further reading

- [Earlier forensic work](../forensics.md)
- [Related room · Unwrap the Evidence](../daily/day-17-unwrap-the-evidence.md)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · Cyber Sasha · 4 December 2026
