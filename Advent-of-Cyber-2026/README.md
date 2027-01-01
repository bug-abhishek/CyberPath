# Advent of Cyber 2026

[![Main event 24 of 24](https://img.shields.io/badge/Wareville-24%2F24-176B58)](#wareville) [![Side quests 10 of 10](https://img.shields.io/badge/Cypher_Creek-10%2F10-3556A7)](#cypher-creek) [![Python 3.10 or newer](https://img.shields.io/badge/Python-3.10%2B-52525B)](practice/README.md)

**[Abhishek](https://github.com/bug-abhishek) · B.Sc. Cyber Security · TryHackMe**

I completed all 24 daily rooms and 10 side quests. I used guidance videos alongside the hands-on labs. This journal shows how I would explain the evidence behind a decision, from a sign-in alert to an invoice permission check.

## Certificates of completion

TryHackMe issued both certificates to Abhishek on **1 January 2027**. Select a preview to open the original PDF.

| Advent of Cyber 2026 | Advent of Cyber 2026 · SideQuest |
| :---: | :---: |
| [![Main event certificate for Abhishek](certificates/advent-of-cyber.jpg)](certificates/advent-of-cyber.pdf) | [![SideQuest certificate for Abhishek](certificates/sidequest.jpg)](certificates/sidequest.pdf) |
| [View PDF](certificates/advent-of-cyber.pdf) · [24 daily room notes](#wareville) | [View PDF](certificates/sidequest.pdf) · [10 side quest reflections](#cypher-creek) |

## Start with a finding

**Five failed sign-ins appear in the practice file. Only two belong in the alert.** One happened too early, one came from another kiosk and one happened after the success. [Inspect the seven rows](practice/events.csv) or [run the analysis](practice/README.md).

| If you have… | Read | What you can check |
| --- | --- | --- |
| 1 minute | [Final reflection](reflection.md) | Three decisions I want to carry into future CTFs |
| 3 minutes | [My disk and memory practicals](forensics.md) | What I observed in Autopsy and Volatility 3, with limits |
| 5 minutes | [Offline Python lab](practice/README.md) | Timeline, invoice ownership and stock reservations with eight tests |
| A specific topic in mind | [Daily journal](#wareville) · [Side quests](#cypher-creek) | Individual notes for each of the 34 rooms |

## How to read this portfolio

The daily cases and code are independent teaching examples prepared with AI assistance. The coursework page describes my earlier practicals. Side quest reflections cover study habits without disclosing challenge details. No flags, room answers, credentials or raw evidence are included.

## Wareville

| Day | Room notes | Focus |
| --- | --- | --- |
| Day 01 | [Who’s Home?](daily/day-01-whos-home.md) | Windows accounts |
| Day 02 | [Key Under the Mat](daily/day-02-key-under-the-mat.md) | Password reuse |
| Day 03 | [Gone Phishing](daily/day-03-gone-phishing.md) | Phishing awareness |
| Day 04 | [/home Alone](daily/day-04-home-alone.md) | Linux paths |
| Day 05 | [Open House](daily/day-05-open-house.md) | Public information |
| Day 06 | [hLLM Alone](daily/day-06-hllm-alone.md) | Language models |
| Day 07 | [Home (Page) Alone](daily/day-07-home-page-alone.md) | Web requests |
| Day 08 | [Behind Every Door](daily/day-08-behind-every-door.md) | Web exposure |
| Day 09 | [Next Door Neighbour](daily/day-09-next-door-neighbour.md) | Object permissions |
| Day 10 | [Let Myself In](daily/day-10-let-myself-in.md) | Database queries |
| Day 11 | [Say the Magic Words](daily/day-11-say-the-magic-words.md) | AI instructions |
| Day 12 | [Last Cookie Standing](daily/day-12-last-cookie-standing.md) | Concurrent requests |
| Day 13 | [Neighbourhood Watch](daily/day-13-neighbourhood-watch.md) | Alert triage |
| Day 14 | [The Pickpocket](daily/day-14-the-pickpocket.md) | Information stealers |
| Day 15 | [Who Turned Out the Lights?](daily/day-15-who-turned-out-the-lights.md) | Packet analysis |
| Day 16 | [Footprints in the Snow](daily/day-16-footprints-in-the-snow.md) | Authentication logs |
| Day 17 | [Unwrap the Evidence](daily/day-17-unwrap-the-evidence.md) | File forensics |
| Day 18 | [Homemade](daily/day-18-homemade.md) | Windows telemetry |
| Day 19 | [Battle Plan](daily/day-19-battle-plan.md) | Assessment scope |
| Day 20 | [Casing the Joint](daily/day-20-casing-the-joint.md) | Service inventory |
| Day 21 | [Top of the Stairs](daily/day-21-top-of-the-stairs.md) | Linux permissions |
| Day 22 | [Booby-Trapped Invite](daily/day-22-booby-trapped-invite.md) | Indirect prompt injection |
| Day 23 | [IAM Home Alone](daily/day-23-iam-home-alone.md) | Cloud identities |
| Day 24 | [Merry Christmas, Ya Filthy Animal](daily/day-24-merry-christmas-ya-filthy-animal.md) | Capstone review |

## Cypher Creek

| Quest | Completion record | Gear collected |
| --- | --- | --- |
| SQ01 | [The Unwinnable Game](side-quests/sq-01-the-unwinnable-game.md) | Climbing harness |
| SQ02 | [Box Office](side-quests/sq-02-box-office.md) | Climbing rope |
| SQ03 | [Doctors Orders](side-quests/sq-03-doctors-orders.md) | Water flask |
| SQ04 | [Hand-Me-Down](side-quests/sq-04-hand-me-down.md) | Lantern |
| SQ05 | [Silent Night](side-quests/sq-05-silent-night.md) | Hiking boots |
| SQ06 | [The Matryoshka](side-quests/sq-06-the-matryoshka.md) | Carabiner |
| SQ07 | [Peak 404 - Summit Not Found](side-quests/sq-07-peak-404-summit-not-found.md) | Locking carabiner |
| SQ08 | [The Stream](side-quests/sq-08-the-stream.md) | Climbing gloves |
| SQ09 | [Dashing Through the CAN-mas](side-quests/sq-09-dashing-through-the-can-mas.md) | Compass |
| SQ10 | [The Scaling of Mt. Ransummit](side-quests/sq-10-the-scaling-of-mt-ransummit.md) | Field notebook |

## Event references

[Main event](https://tryhackme.com/adventofcyber26) · [Creator schedule](https://tryhackme.com/adventofcyber26/creators) · [Side quest map](https://tryhackme.com/adventofcyber26/sidequest) · [Sharing rules](https://help.tryhackme.com/en/articles/18629256-advent-of-cyber-2026-terms-and-conditions)
