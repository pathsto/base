---
original: 90e4600c544b
---
# Compare the facts before the words

Your notes can have a different order, tone and recommendation. What has to match is what happens, whom it affects, under what condition and what’s left to do.

## Compare the headers

| Fact | MFSA 2026-67 | MFSA 2026-08 | Whoever administers | Whoever decides |
|---|---|---|---|---|
| Product | Firefox | Thunderbird | To know which devices to check | To know which work gets interrupted |
| Fixed version | 152.0.6 | 140.7.1 | To install and check | Doesn’t use it |
| Impact | *critical* | *moderate* | To order their tasks | To estimate whether it can wait, together with the description |

Facts missing from the headers:

- **2026-67:** “We are aware that exploit code for this is public however we are not aware of any attacks in the wild abusing this flaw.” There’s public code for exploiting the flaw, and Mozilla doesn’t know of any attacks.
- **2026-08:** “If the user had additionally allowed loading of the remote content.” Besides decrypting the email, the person has to have allowed remote content. Another condition from the description works too, such as the person having to ask to decrypt the message.

Question 4 has two valid answers. The 2026-08 header doesn’t show that the flaw only affects people who do certain things, and someone could stop the whole team. The 2026-67 header doesn’t say that the code is already public, and someone could leave it for another day. Your answer works if it names the decision that would change.

## First advisory: the register computer

Rosa has to update C1, C2 and C4 and check C5. Omar has to decide what time the register gets interrupted.

| Fact | Rosa | Omar | Why |
|---|---|---|---|
| Version 152.0.6 | Yes | No | It’s the number Rosa will compare against |
| C1, C2 and C4 out of date, C5 not checked | Yes | Yes | For Omar it’s enough to know how many there are and that one is the register |
| Public code, no known attacks | Yes | Yes | It changes how long it makes sense to wait |
| *Critical* | Yes | Yes, explained | The word alone doesn’t tell Omar what could happen |
| CVE codes | Yes | No | They’re for looking things up |
| Component names | No | No | They don’t change the update or the time |
| Ten minutes with Firefox closed | Yes | Yes | It’s what the decision costs |

Other marks are valid too if you explain what that person would use the fact for. Omar’s note can’t leave out the time needed, the possible times, what could happen and both parts of the description.

**Note for Rosa**

> Update Firefox to version 152.0.6 on C1, C2 and C4, and check which version C5 has. C3 is already up to date. Version 152.0.6 fixes CVE-2026-15718 and CVE-2026-15719, both *critical*, the level for flaws that allow an attacker’s code to run. Mozilla says there’s public code for exploiting them and that it doesn’t know of any attacks. Start with C2 and C4; for C1, the register, wait for Omar’s time. When you finish, write down the version on each device.

**Note for Omar**

> I need you to choose when to close the register for ten minutes: today at 1 p.m. or after 6 p.m. Firefox has to be updated because it has two flaws at Mozilla’s highest level. According to its key, flaws at that level allow an attacker’s code to run and programs to be installed just from normal browsing. There’s already public code for exploiting them, and Mozilla says it doesn’t know of any attacks. The register is one of the three out-of-date computers; one more still has to be checked. I recommend doing it at 1 p.m., because the code is already public.

The *Description* has two parts joined by *however*. With only the first, the note is too alarming. With only the second, it’s too reassuring. Writing “there were no attacks” would also be a mistake: Mozilla says it doesn’t know of any.

You can also defend recommending 6 p.m., if the note gives Omar the same facts.

## Second advisory: the encrypted emails

What has to happen:

| Condition | In the advisory |
|---|---|
| The person asks to decrypt an OpenPGP message | “When a user explicitly requested Thunderbird to decrypt an inline OpenPGP message” |
| The message is inside a formatted email | “embedded in a text section of an email that was formatted and styled with HTML and CSS” |
| They allowed that email’s remote content to load | “If the user had additionally allowed loading of the remote content” |
| The sender prepared it for that purpose | “the email was crafted by the sender” |

All four have to happen together. The first two can go in a single row. What matters is that remote content isn’t missing.

| Device | Can everything happen? | Why |
|---|---|---|
| T1 | Yes | Earlier version, decrypts emails and allows remote content |
| T2 | No, with this configuration | Never allows remote content |
| T3 | No, with this use | Doesn’t decrypt emails |
| T4 | No, because of the version | Already has 140.7.1 |

**Note for Nadia**

> Update Thunderbird to version 140.7.1 on T1, T2 and T3, and start with T1. T4 already has it. It fixes CVE-2026-0818, *moderate*: a crafted email made it possible to extract the decrypted content of an OpenPGP message if the person asked to decrypt it and also allowed remote content to load. Of the three, only T1 combines both things today. T2 and T3 have the earlier version too, and a change in configuration or use would put them in the same situation.

**Note for Iván**

> I need you to decide whether T1 stops opening encrypted emails until first thing tomorrow, when Nadia updates it. An email prepared by its sender can expose what was encrypted. For that to happen, the person has to decrypt it and also allow the email to load content from the internet. Today only T1 combines that use with the version that lacks the fix. T2 and T4 can keep opening them; T3 doesn’t decrypt them today and shouldn’t start until it’s updated. I recommend that T1 wait, because the update is tomorrow, or not allow that content until then.

The second option comes from the condition: the description makes remote content a requirement. The advisory doesn’t present it as a solution, so the note offers it as its own recommendation. You can also defend recommending just one of the two options for T1, if the note keeps the same facts. With either one, T3 doesn’t start decrypting emails until it’s updated.

**Bigger:** “Any encrypted email can be exposed.” *Any* erases the conditions and would stop T2 and T4 from working. **Smaller:** “Some encrypted emails may display with different formatting.” *Formatting* replaces the effect, which is extracting the secret content.

The four things agree in both notes: decrypted content is extracted, today it affects T1, with remote content allowed, and three devices still need updating. Iván’s note doesn’t say there are three, because the decision is about T1. Saying “three” there would be correct if it makes clear that T2 can carry on as before and that T3 shouldn’t start decrypting emails before it’s updated.

## Third advisory: Thursday’s outing

**Note for Irma**

> I need you to decide whether M1 goes out tomorrow in case Teo can’t get it updated today. The other three phones already have the fix, so this advisory doesn’t affect them. The fix is in Firefox for iOS 144, which came out in October; what was published in December is the advisory. The flaw is level *low*: a malicious site can make a downloaded file show a misleading name. I recommend not calling off the outing and, if M1 goes without the update, not downloading files with it.

**Note for Teo**

> This afternoon, update Firefox on phone M1. Before you start, look at the version number: it says 143.0 now. When you finish it has to say 144 or a higher number. The other three are fine already: 144.0, 144.2 and 145.1. If you can’t find the number or the update doesn’t show up, let me know before 6 p.m.

The criterion is what each person is going to do. Irma understands what *Right-to-Left Override* is, but that fact doesn’t help decide whether to go. It can go at the end if Irma is interested, never in place of the decision. Teo has no technical training and still needs the most technical fact in the two notes, the version number, written in a way that can be used.

The sentence that answers the suggestion is “the fix for CVE-2025-14744 was included in the original release; but this advisory was not published until December 16, 2025.” The header says *Announced* December 15 and the note says December 16. That one-day difference doesn’t change either note.

If you suggested that M1 not go out until it’s updated, that’s fine too: it’s Irma’s decision and your note provides what’s needed to make it. What the advisory doesn’t support is holding back all four.

> **Sources:** Mozilla, [MFSA 2026-67](https://www.mozilla.org/en-US/security/advisories/mfsa2026-67/), [MFSA 2026-08](https://www.mozilla.org/en-US/security/advisories/mfsa2026-08/), [MFSA 2025-97](https://www.mozilla.org/en-US/security/advisories/mfsa2025-97/) and [Impact key](https://www.mozilla.org/en-US/security/advisories/), [CC BY-SA 3.0 or later](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Changes: selection of quotes, original notes and analysis.
