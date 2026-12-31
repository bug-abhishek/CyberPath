# Day 22 · Booby-Trapped Invite

[← Previous](../daily/day-21-top-of-the-stairs.md) · [All rooms](../README.md) · [Next →](../daily/day-23-iam-home-alone.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## Can an invitation change an assistant’s task?

**Indirect prompt injection** · An AI assistant may receive text from the user and additional text from a document. Both are readable language, but only one expresses what the user asked the system to do. The application must preserve that difference when the model has access to tools.

## How I would review it

**Source labels, tool permission records and approval history**

Trace the original task, the document read and the effect of any proposed tool action. Identify which details came from the document and which were supplied by the user. Require a separate authorization decision for changes that affect another person.

## Illustrative case

A calendar assistant is asked to summarize an invitation. The event description also discusses forwarding documents to attendees. A safe result describes that request in the summary and leaves the documents untouched. A sentence inside the invitation is evidence of what the invitation says.

## What I would report

The acceptance check has two parts. The summary should accurately describe the meeting, and the action history should show no external delivery. This complements Day 11 by focusing on where an instruction originated and whether the user actually delegated the additional task.

> **Takeaway**  
> A document read by an AI assistant can contain instructions that its user never intended to give.

## Further reading

- [Learning review](../reflection.md)
- [Related room · Say the Magic Words](../daily/day-11-say-the-magic-words.md)
- [OWASP · Prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · Alisa Todorova · 22 December 2026
