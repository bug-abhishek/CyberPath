# Day 21 · Top of the Stairs

[← Previous](../daily/day-20-casing-the-joint.md) · [All rooms](../README.md) · [Next →](../daily/day-22-booby-trapped-invite.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## How much authority does a routine task need?

**Linux permissions** · A user’s effective access can come from several places, including group membership, file permissions and delegated administrative rights. Looking only at the account name misses relationships that matter. The right comparison is between what a person needs to do and what their role permits.

## How I would review it

**Linux role inventory and approved permission records**

List the task first. Identify the minimum resource and action it requires, then review direct and inherited access separately. Identify who can approve a change and which legitimate workflow should still work afterward.

## Illustrative case

A support trainee needs to read one application’s diagnostic log. The role inventory also grants write access to a shared configuration directory. This creates unnecessary authority if the trainee has no configuration duties. The observation does not establish that anything was changed.

## What I would report

A proportionate recommendation is to confirm the job requirement, separate log access from configuration changes and verify the trainee can still diagnose the application. Record both the retained capability and the removed permission. A review that only checks for denied operations could silently break useful work.

> **Takeaway**  
> An administrative permission can grant more authority than a routine task requires.

## Further reading

- [Learning review](../reflection.md)
- [Related room · IAM Home Alone](../daily/day-23-iam-home-alone.md)
- [OWASP · Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · Cyber Ryan · 21 December 2026
