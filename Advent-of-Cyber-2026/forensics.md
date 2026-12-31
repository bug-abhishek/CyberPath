# From my coursework · USB and memory forensics

[← Portfolio](README.md) · [File analysis](daily/day-17-unwrap-the-evidence.md) · [Windows telemetry](daily/day-18-homemade.md)

These are two earlier B.Sc. Cyber Security practicals, separate from Advent of Cyber. The observations below come from my lab notes. Raw evidence and machine-specific details are omitted.

## 01 · Hidden and deleted files on a USB drive

**Question**  
Can a normal folder view account for everything I prepared on a training drive?

**Setup**  
I used a 64 GB FAT32 USB drive. I prepared two hidden files, a hidden folder and deleted test material. I created an E01 image with FTK Imager and opened a case in Autopsy. I used the timeline and keyword search during the review.

| Source | What I could establish | What remains uncertain |
| --- | --- | --- |
| Prepared test set | Hidden entries and deleted material were separate cases in the exercise | The test setup alone cannot establish what survived acquisition |
| File-system review | The hidden and deleted entries could be distinguished in the case | A listed deleted name says little about the integrity of its former contents |
| Timeline | Times help put the entries into an order for review | A timestamp alone cannot identify who performed an action |

**What I would report**  
A hidden entry may still refer to an allocated file. Deletion changes how the filesystem tracks an entry and its storage. I would report the presence of an entry separately from successful recovery of the file. The available notes do not justify a claim of complete recovery or a verified acquisition hash.

## 02 · What was present in a Windows RAM image?

**Question**  
What information could I establish before judging whether a process deserved investigation?

I captured memory with DumpIt and examined it with Volatility 3. The first useful result came from `windows.info`. I then used `windows.pslist` to inspect the process list.

| Output | Recorded observation | Interpretation |
| --- | --- | --- |
| System information | 64-bit Windows and eight logical processors reported | Context for interpreting this particular capture |
| Process listing | System, Registry, smss.exe and services.exe appeared | The plugin returned recognizable Windows entries |
| Process listing | Multiple svchost.exe entries appeared | A repeated process name by itself gives no verdict on any instance |

**What I would check next**  
Compare process identifiers, parents, start times and paths for an instance of interest. A separate network review would need its own results. I have not claimed a network finding from the process list.

## What these practicals have in common

Both exercises start with an artifact and end with a narrower statement than the headline might suggest. A directory entry can survive without a complete file. A process listing can show a name without explaining its behaviour. My next report should preserve enough detail for a second analyst to check the interpretation.
