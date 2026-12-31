# Day 11 · Say the Magic Words

[← Previous](../daily/day-10-let-myself-in.md) · [All rooms](../README.md) · [Next →](../daily/day-12-last-cookie-standing.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## Who gets to authorize an AI action?

**AI instructions** · A conversational assistant can propose a useful action without having the authority to perform it. The distinction becomes important when the same interface can answer questions, read records and change an account. A plausible explanation from the model cannot establish the caller’s permissions.

## How I would review it

**Permission matrix and decision log**

List the available actions, the role needed for each and the resource affected. Compare the proposed action with the original request. The application should check the authenticated role and resource at execution time, even if the conversation already discussed them.

## Illustrative case

A shop assistant asks for a summary of a refund request. The model prepares a clear explanation and suggests issuing a refund. The employee can view the order, while only a manager can authorize the transaction. The summary can proceed and the refund stays pending.

## What I would report

For an audit record, preserve the action requested, the role checked, the decision and an internal reference. Avoid retaining unnecessary customer details. A useful negative test is that a read-only employee can obtain the summary while the balance remains unchanged.

> **Takeaway**  
> An instruction in a conversation can conflict with the intended behaviour of an assistant.

## Further reading

- [Learning review](../reflection.md)
- [Related room · Booby-Trapped Invite](../daily/day-22-booby-trapped-invite.md)
- [OWASP · Prompt injection prevention](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · Meera Tamboli · 11 December 2026
