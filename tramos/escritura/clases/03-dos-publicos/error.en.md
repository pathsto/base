---
original: 3e2a293d1150
---
# The association’s two notes (20 min)

**No help** for deciding. You can use a dictionary for unfamiliar terms. The advisory is real: [MFSA 2026-64](https://www.mozilla.org/en-US/security/advisories/mfsa2026-64/). The association is **fictional**.

It’s July 1, 2026. The association has five computers with Thunderbird 140.12.0. The two in the front office look up addresses on an LDAP server, an address book shared over the network. The other three don’t use it. None of the five has Thunderbird’s chat set up. Pilar administers the devices and Rubén decides what time they get updated.

Someone wrote these notes and numbered the sentences. **Two contain an error.** A sentence contains an error if the advisory or the facts about the association contradict it. Being able to add a fact isn’t enough.

**For Pilar**

1. Update Thunderbird to version 140.12.1 on all five computers: they have 140.12.0 today.
2. One of the flaws, CVE-2026-57962, lets a malicious LDAP server keep sending data to Thunderbird without stopping, until it runs out of memory and closes.
3. The other one, CVE-2026-57963, lets someone put fake content and misleading links in the chat window, with a chat message or an HTML email.
4. The header says *high*, but only one of the two entries has that level.

**For Rubén**

5. I need you to choose a time to update Thunderbird on all five computers.
6. One of the flaws can make Thunderbird close on any of the five, if the address book server is malicious.
7. The highest level Mozilla gave these two flaws is *high*: it belongs to the chat flaw, and none of the five computers has chat set up.
8. The advisory doesn’t say whether anyone has already exploited these flaws.

First mark the two sentences you’d check first and why. Then compare all eight with the advisory and with the facts about the association. For each error, copy **the sentence or fact that refutes it** and write the correction. For the others, write down what supports them.

> **Source:** Mozilla, [MFSA 2026-64](https://www.mozilla.org/en-US/security/advisories/mfsa2026-64/), accessed December 22, 2026, [CC BY-SA 3.0 or later](https://www.mozilla.org/en-US/foundation/licensing/website-content/). The notes and their errors are original.
