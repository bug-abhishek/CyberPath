# Day 15 · Who Turned Out the Lights?

[← Previous](../daily/day-14-the-pickpocket.md) · [All rooms](../README.md) · [Next →](../daily/day-16-footprints-in-the-snow.md)

**Completed** · Advent of Cyber 2026 · [Wareville](https://tryhackme.com/adventofcyber26)

## What can a network capture establish?

**Packet analysis** · One packet rarely describes an entire conversation. Direction, timing, transport and capture location affect the interpretation. A connection that looks quiet from one sensor can be invisible there because the traffic followed a different route.

## How I would review it

**Wireshark conversation statistics and capture notes**

For a saved training capture, record the time range and observation point. Group packets by endpoint pair and protocol. Compare bytes in each direction, then check whether the beginning and end of the exchange are present. Keep encrypted content outside any claim about readable data.

## Illustrative case

An illustrative capture shows 12 KB sent and 840 KB received by a workstation during a short encrypted connection. The workstation received substantially more than it sent. A software update, an image download and an ordinary web page could all produce this shape.

## What I would report

I would report the direction and approximate volume, then look for an authorized application log covering that interval. Without that second source I cannot name the file, identify a user or establish malicious intent. Even the byte count reflects the capture boundary.

> **Takeaway**  
> A packet is easier to interpret in the context of its conversation.

## Further reading

- [Learning review](../reflection.md)
- [Related room · Neighbourhood Watch](../daily/day-13-neighbourhood-watch.md)
- [Wireshark · Conversations](https://www.wireshark.org/docs/wsug_html_chunked/ChStatConversations.html)
- [Official creator guide](https://tryhackme.com/adventofcyber26/creators) · The Social Dork · 15 December 2026
