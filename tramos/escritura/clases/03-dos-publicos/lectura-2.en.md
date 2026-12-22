---
original: a2a0bff64a99
---
# Different words, same fact (8 min)

For whoever decides, you often have to replace a technical term with everyday words. The risk is changing the fact as well. Use this order:

1. **Does this person need the term to do their part?** If so, leave it as it is and explain it right there. If not, go on.
2. **What happens, seen from the outside?** Write that instead of the name of the flaw.
3. **Go back to the advisory and compare three things:** what happens, whom it affects and under what condition.

It’s easy to skip the third step. A sentence can be easy to read and say something else.

## A case to complete

The real advisory [MFSA 2026-81](https://www.mozilla.org/en-US/security/advisories/mfsa2026-81/) is about a *moderate* flaw that was fixed in version 155 of Firefox for iOS. The description says:

> “A malicious webpage could stall a popup's cross-origin navigation after commit, causing the address bar to display the destination origin while continuing to render attacker-controlled content.”

A *popup* is a window that the page itself opens. *Cross-origin navigation* is, roughly, moving to another site. *Render* means to show on screen.

The team is fictional: a delivery group uses Firefox on iPhones. These are three attempts for the person who coordinates deliveries and decides whether the phones get used today:

| Attempt | What happened to the fact |
|---|---|
| “In Firefox on the iPhone, every page could be fake” | It got bigger. The advisory talks about a malicious page that opens a popup |
| “There’s a visual glitch in the address bar” | It got smaller. It leaves out that an attacker controls the content |
| “A malicious page can steal the passwords on the iPhone” | It changed. The advisory describes a deception about which site you’re looking at |

Copy and complete on paper:

> If someone uses Firefox on the iPhone to open a ______ page, that page can open a window where the bar shows the address of ______ and the content is controlled by ______.

Keep your sentence for the check.

## When to leave the technical term

For whoever administers, “Firefox for iOS 155” doesn’t get simplified. It’s the number they’ll compare against. Changing it to “the latest version” looks clearer and removes exactly the fact they need: today’s latest may not be the same one a month from now.

Don’t add a term to sound precise, either. If the note for whoever decides says *cross-origin*, that person has to find out what it means before they can decide.

> **Sources:** Mozilla, [MFSA 2026-81](https://www.mozilla.org/en-US/security/advisories/mfsa2026-81/), [CC BY-SA 3.0 or later](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Changes: explanation of terms, original attempts and a sentence to complete. The recommendation to keep necessary terms and explain them where they’re used is adapted from Digital.gov, [Avoid jargon](https://digital.gov/guides/plain-language/principles/avoid-jargon), [public domain in the U.S., according to GSA’s policies](https://www.gsa.gov/website-information/website-policies). Changes: summary and application to security advisories.
