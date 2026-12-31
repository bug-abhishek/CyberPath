# Day 23 · IAM Home Alone

[← Previous](../daily/day-22-booby-trapped-invite.md) · [All rooms](../README.md) · [Next →](../daily/day-24-merry-christmas-ya-filthy-animal.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## Who can use a cloud role, and what can it do?

**Cloud identities** · A role review starts with two different documents. A trust policy describes who may assume the role under specified conditions. Permissions policies describe actions and resources. Effective access can also depend on boundaries, resource policies and explicit restrictions.

## How I would review it

**AWS IAM policy review and CloudTrail event history**

Draw the relationship from the requesting identity to the role and then to the resource. Mark each edge with its supporting policy or event. Keep a configured permission separate from an observed action. Record the account and time range covered by the audit source.

## Illustrative case

A reporting role is intended to read monthly summaries. Its policy refers to a wider collection that also includes draft reports. That deserves review even if the available audit history only contains reads of final summaries. Policy breadth and historical activity are different findings.

## What I would report

I would verify which conditions and other controls apply, narrow the policy to the reporting requirement where appropriate and confirm that the scheduled report still runs. Before claiming that no drafts were read, check that the relevant data events were recorded for the period.

> **Takeaway**  
> An AWS role can confer temporary permissions. Its trust policy and permissions policy answer different questions.

## Further reading

- [Learning review](../reflection.md)
- [Related room · Top of the Stairs](../daily/day-21-top-of-the-stairs.md)
- [AWS · IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · Tech With Jono · 23 December 2026
