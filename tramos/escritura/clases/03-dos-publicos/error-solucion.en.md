---
original: e1c044bfc393
---
# One route too many and three computers too many

**Number 3 contains an error.** The advisory says “An attacker who can send HTML **chat messages** (via Matrix or XMPP).” Matrix and XMPP are two chat systems. HTML email doesn’t appear as a route for this flaw.

Correction: “The other one, CVE-2026-57963, lets someone put fake content and misleading links in the chat window, with a message sent through Matrix or XMPP.”

It’s easy to miss because Thunderbird is an email program and the advisory also says HTML. The word that decides is *chat*. With the error, Pilar could end up checking emails that the advisory doesn’t mention.

**Number 6 contains an error.** The effect and the server are right. The scope isn’t: the description talks about a server “which a Thunderbird user is configured to query.” In the association, only the two front office computers do that.

Correction: “One of the flaws can make Thunderbird close on the two front office computers, if the address book server is malicious.”

The sentence keeps one condition, “if the server is malicious,” and that makes it look complete. The other one is missing: the device has to query it. It changes Rubén’s decision, because someone who doesn’t have that problem could get interrupted first.

**The others hold up.**

- **1.** *Fixed in* says Thunderbird 140.12.1 and all five have an earlier version of the same line. It resembles number 6 because it talks about all five. The difference is that the outdated version is true of all of them, and querying the LDAP server isn’t.
- **2.** It matches “until it crashes due to memory exhaustion.” It doesn’t say how many computers query that server. It would help to add that they’re the two in the front office, but what it claims is correct.
- **4.** CVE-2026-57962 says *medium* and CVE-2026-57963 says *high*. Mozilla’s key uses *moderate*; here the page says *medium*.
- **5.** All five need the update, and choosing the time is Rubén’s part.
- **7.** It’s the level of CVE-2026-57963. The note would benefit from adding that this flaw is in the chat and that no computer has it set up. No sentence says otherwise, so that’s an improvement and not an error.
- **8.** There’s no sentence about attacks in the opening note or in either entry. The sentence reports that silence without turning it into “there were none.”

> **Source:** Mozilla, [MFSA 2026-64](https://www.mozilla.org/en-US/security/advisories/mfsa2026-64/), [CC BY-SA 3.0 or later](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Changes: selection, bold and original analysis.
