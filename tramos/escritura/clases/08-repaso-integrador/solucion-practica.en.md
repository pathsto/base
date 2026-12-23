---
original: b1f5b0a65831
---
# Compare what it reaches, what happens and what gets published

## An advisory for two audiences

**Header.** Firefox for iOS; fixed in 143.1; *moderate*; September 28, 2025.

| Scope | Impact |
|---|---|
| “Firefox for iOS,” versions without the fix in 143.1 | “allowing information from private tabs to escape Incognito mode” |
| People browsing in “private tabs” | “even after the user closed all tabs” |
| “non-HTML temporary documents”: content that isn’t a web page | “could be viewed after closing private tabs” |

*Moderate* doesn’t go in either column. It’s the level Mozilla gave it. It doesn’t say how many of your devices are affected.

| Device | Does it reach it today? | Why |
|---|---|---|
| E1 | Yes | It’s missing the fix and it’s used with private tabs |
| E2 | No, because of the version | It already has 143.1 |
| E3 | No, because of the use | It’s missing the fix and nobody opens private tabs. If that changes, it’s reached |
| E4 | The advisory doesn’t say | It’s about Firefox for iOS, and E4 uses Android |

For E4, “this advisory doesn’t reach it” is fine. “E4 is safe” says too much: the advisory doesn’t talk about Android.

**What it doesn’t say.** There are several answers: what information was left, who could see it, whether anyone took advantage of it, whether updating deletes what had been left, which version the flaw goes back to. The one about deleting matters for E1 and also for E2, which was lent out the same way and may have been updated recently.

**Note for Elba**

> Please update Firefox for iOS to version 143.1 on E1 and E3; today they have 143.0. Start with E1, which is lent out and used with private tabs. The flaw (CVE-2025-10859, *moderate*) let information from those tabs be seen after closing them, when something that wasn’t a web page had been opened. E2 already has 143.1. The advisory, MFSA 2025-79, is only about Firefox for iOS: it says nothing about E4 or about whether updating deletes what was left.

**Note for Matías**

> I need you to decide whether E1 is lent out before 2 p.m., when Elba updates it. On that iPhone, information from a private tab may still be available after it’s closed. It can happen to someone who opens a document there, such as a PDF, and not an ordinary page. We don’t know whether it has happened to anyone. I recommend lending out E2 and keeping E1 back until the afternoon. If both have to be lent out, tell people not to open documents, such as a PDF, in private tabs on E1.

Lending out E1 with the warning can be defended too. What you can’t write is that it steals passwords, that data has already leaked or that it affects all four devices.

## Closing the report

**1. The two versions.** There are three sentences to correct:

| Sentence | What’s wrong |
|---|---|
| 2 | The technical version says 4 of **9**. The 10 also counts R6, which is canceled |
| 3 | Nobody wrote down who came. It isn’t known whether anyone was left without a rehearsal |
| 5 | It’s known when the form changed. Nobody looked at the bookings before that, so it isn’t known when it started |

Sentences 1, 4, 6 and 7 hold. The executive version is missing a limit: only one week was looked at.

Sentence 4 is true and is missing from the technical version. Add it there as a second result: one try on Tuesday the 20th, with its screenshot, which doesn’t show that it always happens.

**2. One possible version**

> Lila, I need you to decide by Friday the 23rd whether we confirm bookings by hand until the form is fixed or carry on as we have been. In the week of October 12 to 17, 4 of the 9 confirmed bookings overlapped with another one: on Monday and on Friday. When that happens, the second group can arrive and find the room taken: in both cases, for an hour. We don’t know whether it actually happened, because nobody wrote down who came. On Tuesday the 20th I tried the form and it accepted a taken time without a warning. I looked at only one week and I don’t know how long it’s been going on. I recommend confirming them by hand, which takes about ten minutes a day, until we’ve checked the fix, planned for Monday, November 2. The steps are in the attached report.

**It can’t leave out:** 4 of 9, what can happen to a group, that one week was looked at and a measure with an end. **No version can claim:** that groups were left without a rehearsal, that the bookings overlap completely, that it all started on the 5th or that with the fix it won’t happen again.

“Two pairs of bookings” works too. They’re the same four.

**3. The verification**

| Result | Evidence | How it was checked | What it doesn’t show |
|---|---|---|---|
| 4 of 9 confirmed bookings overlap | `reservas.csv`: R1 with R2, R8 with R9 | I repeated the four steps and got the same. Repeated only by the person who wrote it | Other weeks, or whether the groups ran into each other |
| The form accepted a taken time | Screenshot from Tuesday the 20th | I tried it once, with permission, and canceled it afterward | That it always accepts it, or since when |

**4. The help.** “I asked an assistant for a title. I rejected ‘Chaos in the rehearsal room’ because it exaggerates: it’s 4 of 9 in one week. I accepted ‘Overlapping bookings in the rehearsal room’ after checking that it’s what the table shows.”

**5. The folder**

| What | What to do |
|---|---|
| `informe-tecnico.md` | It gets published |
| `resumen-ejecutivo.md` | It gets published with “whoever coordinates the room” instead of the name |
| `reservas.csv` | It gets published with only the report’s four columns |
| `captura-formulario.png` | Crop it, or take it again without the email tab |
| `notas.txt` | It doesn’t get published |
| The two commits | They don’t get published. `notas.txt` and the phone numbers are still in the first one. Since nothing has gone out yet, start a new repository and copy only the clean files, without the `.git` folder |

One thing is missing: the form still accepts taken times. Before publishing, ask Lila for permission and wait for the fix. Changing the password just in case is fine too; if nobody else has seen it, it isn’t required.

**If you closed a finding of your own,** compare the same things: equal numbers, a limit in both versions, one row per result and no data that points to anyone. If there was nothing to remove from your folder, write down what you checked to know that.

> **Sources:** the short quotations are from Mozilla, [MFSA 2025-79](https://www.mozilla.org/en-US/security/advisories/mfsa2025-79/), [CC BY-SA 3.0 or later](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Changes: selection and our own notes. The cases and their analysis are our own.
