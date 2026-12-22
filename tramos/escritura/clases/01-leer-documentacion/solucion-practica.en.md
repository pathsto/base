---
original: 00636c7c757b
---
# Compare sentence by sentence

Your wording may differ. What has to match is the fact, the condition and the location of the quote.

## Locate

- **Product:** Firefox. **Fixed version:** 158.0.1. **Impact in the header:** *high*.

| Entry | Level | Does it have a *Description*? |
|---|---|---|
| CVE-2026-113399 | *high* | No |
| CVE-2026-113470 | *high* | Yes |
| CVE-2026-113400 | *moderate* | No |
| CVE-2026-113401 | *low* | No |

The last one is titled “Denial-of-service in the PDF Viewer component.” It matches “Denial of Service attacks,” one of the examples of *Low* in the key. A false sentence would be “all four flaws have high impact.”

## Check conditions

**Product:** Thunderbird. **Fixed version:** 153.5.1. **Impact:** *high* in the header and in all four entries.

| Entry | Key quote | What it means |
|---|---|---|
| CVE-2026-113866 | “When setting up an account” | It happens when setting up an account. The server lookup sent the username and password unencrypted, and someone on the network could obtain the password. |
| CVE-2026-113867 | “This bug only affects Thunderbird’s chat feature with XMPP accounts.” | It only affects people who use the chat with XMPP accounts. In that group, the person doesn’t need to do anything: “without any interaction.” |
| CVE-2026-113868 | “This affected accounts configured to use NTLM or GSSAPI authentication. The uninitialized memory disclosure only affected NTLM.” | There are two conditions. It affects accounts with NTLM or GSSAPI, two ways of signing in. The memory disclosure, which exposes data from memory, only happens with NTLM. |
| CVE-2026-113470 | “even if RemoteSettings is disabled by policy or otherwise unavailable” | The advisory **doesn’t say** in what situation the flaw is exploited, and it doesn’t limit who it affects. *Even if* isn’t a condition: it widens the scope. The update also brings the list of blocked certificates to computers that don’t get it through RemoteSettings, the channel Mozilla used earlier. |

*Only*, *when*, *even if* and *without* go under “stops me,” although not all of them set a limit: you have to read them to know whether they narrow or widen the scope. *Stanza*, *heap* and *base64* can wait: they name internal parts and don’t change who the flaw affects. NTLM and XMPP also stop you, even if you don’t fully understand them. You need to find out whether the account uses them.

**The note.** It says “**Many** of these flaws cannot be exploited through email.” It doesn’t say all. Also, the explanation is about what happens “when reading mail.” CVE-2026-113866 occurs when setting up an account. The conclusion “none of them affect me” doesn’t hold.

## Choose the version

| Computer | Decision | Evidence |
|---|---|---|
| A · Firefox 131.0.1 | Move to 131.0.2 | “Fixed in Firefox 131.0.2” |
| B · Firefox ESR 128.3.1 | Already has a fixed version | “Firefox ESR 128.3.1” |
| C · Firefox ESR 115.15.0 | Move to 115.16.1 | “Firefox ESR 115.16.1” |
| D · Thunderbird 128.3.0 | MFSA 2024-51 doesn’t mention Thunderbird. MFSA 2024-52 does: move to 128.3.1 | “Thunderbird 128.3.1,” under *Fixed in*, and the same code, CVE-2024-9680 |

For C, version 128.3.1 also has the fix, but it means switching lines. That’s a separate decision, and the advisory doesn’t ask for it. For A and C, the advisory doesn’t state “this version has the flaw.” It shows that the installed version is earlier than the fixed one in its own line, and that’s enough to recommend the update.

“We have had reports of this vulnerability being exploited in the wild” communicates that they received reports of real attacks using this flaw. The advisory doesn’t say how many, against whom or since when.

The higher-number rule fails, for example, with Firefox ESR 128.3.0. It’s higher than 115.16.1 but earlier than 128.3.1, the fixed version in its line.

## Another kind of document

| Claim | Verdict | Quote and section | What would reverse it |
|---|---|---|---|
| 1 | Incorrect | “Because a read-only field cannot be changed, `required` does not have any effect on inputs with the `readonly` attribute also specified.” *Attribute interactions* | Removing `readonly` |
| 2 | Incorrect | “a radio button in that group must be checked, although it doesn’t have to be the one on which the attribute is applied” Introduction | If they were *checkboxes* |
| 3 | Incorrect | “only the checkboxes with the `required` attribute are required” Introduction | If they were *radio buttons* |
| 4 | Correct | “The attribute is not supported on, or relevant to, range and color input types, as both have default values.” Introduction | If it were a text field |

For the first one, the start of the page seems to give the answer: with `required`, the person “must specify a value.” The exception is several paragraphs further down. Anyone who stops after the first pass misses it. In the second and third, the situation is almost the same and the rule changes with the type of field.

The page describes the rule. You haven’t checked how a particular browser behaves; for that you’d have to test the form.

> **Sources:** Mozilla, [MFSA 2026-111](https://www.mozilla.org/en-US/security/advisories/mfsa2026-111/), [2026-115](https://www.mozilla.org/en-US/security/advisories/mfsa2026-115/), [2024-51](https://www.mozilla.org/en-US/security/advisories/mfsa2024-51/), [2024-52](https://www.mozilla.org/en-US/security/advisories/mfsa2024-52/) and [Impact key](https://www.mozilla.org/en-US/security/advisories/), [CC BY-SA 3.0 or later](https://www.mozilla.org/en-US/foundation/licensing/website-content/). MDN contributors, [HTML attribute: required](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/required), [CC BY-SA 2.5 or later](https://creativecommons.org/licenses/by-sa/2.5/). Changes: selection of quotes, explanations in plain words and our own analysis.
