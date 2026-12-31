# What I took away from Advent of Cyber

[← Portfolio](README.md) · [Run the practice lab](practice/README.md) · [Earlier forensic work](forensics.md)

I completed the 24 daily rooms and all ten Cypher Creek side quests. The practical work was my favourite part. Guidance videos helped me follow the logic, and I want to get better at explaining that logic without a video in front of me.

## Three decisions worth remembering

### 1. Decide what belongs in a count

The [authentication exercise](daily/day-16-footprints-in-the-snow.md) makes a useful interview example. Five failed sign-ins appear in the file. Only two match the successful sign-in under the stated rule. With a seven-minute window the result becomes three. All three counts can be correct, depending on what was measured.

When I present a number, I want the reader to know which records I included, which I left out and why. That habit transfers directly to looking at logs during a team CTF.

### 2. Check a result from both sides

The [invoice example](daily/day-09-next-door-neighbour.md) makes more sense to me as a shop problem. If North cannot read South’s invoice, the permission check might work. The invoice might also be missing. Showing that South can still read the same invoice removes that ambiguity.

The same idea applies to a suggested fix. If I restrict access, I should show that the intended user can still do their job.

### 3. Keep the limits of a tool visible

In my [memory practical](forensics.md), I could list processes from a captured image. That gave me a starting point for questions about the system at acquisition time. I could not reconstruct every process that had run before acquisition from that list alone. The difference between a snapshot and a history is one I want to remember when reporting findings.

## Skills and evidence

| Area | Work a reader can inspect | Next independent check |
| --- | --- | --- |
| Incident analysis | [Event timeline](practice/README.md) | Rebuild the timeline by hand before running Python |
| Application security | [Ownership and stock tests](practice/test_review.py) | Design an additional case for a legitimate zero-value invoice |
| Digital forensics | [Disk and RAM observations](forensics.md) | Document a clean sample with acquisition, analysis and review notes |
| AI security | [Source and permission decisions](daily/day-22-booby-trapped-invite.md) | Compare a read-only summary with a separately authorized action |
| Cloud security | [Role review](daily/day-23-iam-home-alone.md) | Draw a permission diagram for a fictional reporting service |
| Communication | [Analyst handoff](daily/day-24-merry-christmas-ya-filthy-animal.md) | Ask a teammate which conclusion they can reproduce |

## How I would work in a three-person CTF team

One person owns the active task, another checks the evidence, and a third keeps the shared record current. Rotate those responsibilities so everyone gets practical time. Each handoff should preserve the last confirmed fact, any assistance used and the next open question. Private notes stay with the team under the event rules.

## Authorship and evidence

The completion record and earlier coursework are my own account. I used guidance videos during the event and AI assistance to organize this portfolio, draft explanations and prepare the separate practice code. The fictional cases illustrate concepts. They do not establish which tools I used in a particular room or that I solved every task independently.
