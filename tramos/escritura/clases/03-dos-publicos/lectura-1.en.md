---
original: d270fb0cd327
---
# What will they do with this? (8 min)

The same **security advisory** is used by people who have to do different things. Before you rewrite it, answer one question for each person who will read it:

**What do they have to do after reading?**

The answer tells you which facts to include. In this class there are two readers:

- **Whoever administers** the devices has to update, check or report that nothing is needed.
- **Whoever decides** has to choose between options: when it gets done, what gets interrupted, what can wait.

## A worked case

The advisory is real: [MFSA 2023-39](https://www.mozilla.org/en-US/security/advisories/mfsa2023-39/). It’s about a flaw in Mozilla VPN, a program that sends the internet connection through an intermediate server. In short, it says:

- **Impact:** moderate. **Fixed in:** Mozilla VPN 2.16.1 (Linux).
- It affects version 2.16.0 and earlier for Linux.
- The flaw “allowed any local user to configure arbitrary VPN setups”: anyone with a user account on that computer could configure a VPN however they liked.
- “This bug only affects Mozilla VPN on Linux.”
- The cause is in Polkit and D-Bus, two internal pieces of Linux.

The place is fictional. A library has Mozilla VPN 2.16.0 on three computers: two in the reading room, running Linux, where each volunteer logs in with their own account, and a Windows laptop. Lucía administers them. Ernesto organizes the shifts and decides when the room can close.

| Fact | Does Lucía need it? | Does Ernesto need it? |
|---|---|---|
| Fixed version, 2.16.1 | Yes, to know what to install and check that the job is done | No |
| Linux only | Yes, to know which ones to update because of this advisory | Yes: they’re the two in the reading room |
| What the flaw allows | Yes | Yes, to decide whether it can wait |
| The code CVE-2023-4104 | Yes, to look up more information | No |
| Polkit and D-Bus | No, they aren’t needed to update | No |
| The computers are needed for half an hour | Yes | Yes, that’s what Ernesto has to decide |

Look at the fifth row. Being technical doesn’t send a fact to Lucía’s note. It goes in if it helps with the task.

**Note for Lucía**

> Update Mozilla VPN to version 2.16.1 on the two computers in the reading room. They have 2.16.0, with a flaw (CVE-2023-4104) that lets anyone with an account on the machine configure a VPN however they like. It only affects Linux, so this advisory doesn’t cover the laptop. Wait for the time Ernesto chooses. Advisory: MFSA 2023-39.

**Note for Ernesto**

> I need you to choose half an hour to close the reading room: tomorrow before opening or Friday afternoon. A program on its two computers has to be updated. Until that’s done, anyone with an account there can change where the internet connection goes out. The laptop doesn’t have this problem. I recommend tomorrow, because several people use those computers.

## What changed and what didn’t

The **facts chosen**, the **order** and the **words** changed. Each note starts with what that person has to do. The recommendation is presented as one, and the decision is still Ernesto’s.

What happens and whom it affects didn’t change. Both notes talk about the same two computers.

> **Sources:** Mozilla, [MFSA 2023-39](https://www.mozilla.org/en-US/security/advisories/mfsa2023-39/), [CC BY-SA 3.0 or later](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Changes: selection and original notes. The idea of finding out what each audience needs and writing to each one separately is adapted from Digital.gov, [Write for the reader](https://digital.gov/guides/plain-language/principles/write-for-reader), [public domain in the U.S., according to GSA’s policies](https://www.gsa.gov/website-information/website-policies). Changes: summary and application to security advisories. The library and its notes are fictional.
