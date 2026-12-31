# Day 06 · hLLM Alone

[← Previous](../daily/day-05-open-house.md) · [All rooms](../README.md) · [Next →](../daily/day-07-home-page-alone.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## What makes an AI summary trustworthy?

**Language models** · A language model generates text from context. It can turn an incomplete sequence into a polished story, including causal links the source never established. In an investigation I want the convenience of a summary while preserving the ability to check each claim.

## How I would review it

**Source table and claim review**

Split the draft into claims about counts, timing, identity and cause. For each one, identify the source rows and repeat any calculation independently. Where the evidence cannot resolve a question, keep that uncertainty in the final sentence.

## Practice lab · synthetic data

Imagine a generated summary saying “five failed logins led to a successful intrusion.” The practice file contains five denials in total. One occurs after the success, one comes from a different kiosk and one falls outside the five-minute window. Only two meet the stated rule. The data also lacks a verdict about authorization.

## What I would report

A better summary is “Two matching denials preceded an accepted login within five minutes. The reason remains unknown.” The difference matters because the first version might trigger unnecessary escalation. The second gives a reviewer a reproducible count and a precise next question.

> **Takeaway**  
> A model can generate a convincing sentence even when its factual claim is wrong.

## Further reading

- [Reproduce the example](../practice/README.md)
- [Related room · Footprints in the Snow](../daily/day-16-footprints-in-the-snow.md)
- [OWASP · Prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · Cyber with Ben · 6 December 2026
