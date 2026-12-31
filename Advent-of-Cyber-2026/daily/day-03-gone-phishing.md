# Day 03 · Gone Phishing

[← Previous](../daily/day-02-key-under-the-mat.md) · [All rooms](../README.md) · [Next →](../daily/day-04-home-alone.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## Would I approve this payment request?

**Phishing awareness** · A convincing email can use a real supplier’s name, familiar branding and a believable amount. The more important detail is the decision it asks the reader to make. A change to payment information deserves independent verification even when the message looks routine.

## How I would review it

**Mail client, full headers and supplier directory**

Preserve the message inside the approved reporting system. Compare the visible sender, reply address and authentication results. Then check the request against established business procedures. An authenticated domain still leaves room for a compromised mailbox or an unauthorized request.

## Illustrative case

A supplier asks a store to change the bank details on an outstanding invoice before closing time. The display name matches the previous thread. The reply address is different and the invoice amount is correct. A call to a number already in the supplier directory could settle what the email cannot.

## What I would report

Pause the change and record the reason as an unverified payment instruction. Keep the verdict open until the supplier confirms it through a separate channel. This protects the transaction without accusing a legitimate sender prematurely.

> **Takeaway**  
> A familiar display name can hide an unfamiliar sending address.

## Further reading

- [Learning review](../reflection.md)
- [Related room · Open House](../daily/day-05-open-house.md)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · Eva Benn · 3 December 2026
