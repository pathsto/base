---
original: 4d6344bc48ca
---
# Where a time comes from (8 min)

A written time looks like a solid fact. But someone or something put it there. Before using it, ask: **who noted it, when, and with which clock?**

## A worked example

A **fictional** case. In a bakery, the oven went off. These times were left:

| Time | What it says | Where it comes from |
|---|---|---|
| 04:12 | The oven dropped below 150 degrees. | The oven's memory, which stores the temperature every minute. |
| 04:20 | “The oven went off, I don't know what happened.” | A message from the baker, with the phone's time. |
| “Around 4” | The power went out for a second. | A neighbor said so three days later. |
| 09:00 | “Early this morning we had a problem with the oven.” | A sign on the door. |

All four are useful, but not for the same thing:

- **04:12 was stored by a device at that moment.** It doesn't depend on anyone's memory. It says when the temperature dropped. It doesn't say when the oven went off, which may have been a while earlier.
- **04:20 was stored by the phone when the message went out.** It shows that by then the baker already knew. They may have noticed earlier.
- **“Around 4” comes from a memory.** It can help you know what to look for. With that alone you can't say whether the power cut came before or after 04:12.
- **09:00 is the time of the sign.** The problem came earlier. The time something is published and the time it happened are two different facts.

## The clock matters too

A time stored by a device (a *timestamp*) is only as good as its clock. If the oven's clock is ten minutes slow, 04:12 is really 04:22, and the 04:20 message now comes first. When you combine times from two clocks, the order can flip.

Look at three things:

1. **The time zone.** 06:00 UTC is 03:00 in Buenos Aires. Convert everything to a single reference before putting it in order.
2. **The difference between clocks.** If it was checked, correct for it. If it isn't known, write that down.
3. **The detail.** A time without seconds can be any moment within that minute.

> **Source:** the problems with clocks and time zones are adapted from [Guide to Computer Security Log Management (SP 800-92)](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf), by Karen Kent and Murugiah Souppaya, NIST (2006), and the lack of detail from [Guide to Integrating Forensic Techniques into Incident Response (SP 800-86)](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), by Karen Kent, Suzanne Chevalier, Tim Grance and Hung Dang, NIST (2006). Both are United States government publications, not subject to copyright in that country. Changes: translation, summary and the bakery case.
