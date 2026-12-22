---
original: a8e7638a103e
---
# Which condition changes the fact?

On the second pass, you go back to the facts you located and read the sentences that explain them in full. Now the small words matter: *only*, *if*, *except*, *unless*, *no*.

## The impact key

[Mozilla’s advisories page](https://www.mozilla.org/en-US/security/advisories/) defines each level under “Impact key.”

| Level | Original text | In plain words |
|---|---|---|
| *Critical* | “Vulnerability can be used to run attacker code and install software, requiring no user interaction beyond normal browsing.” | It lets an attacker run their code and install programs while the person just browses as usual. |
| *High* | “Vulnerability can be used to gather sensitive data from sites in other windows or inject data or code into those sites, requiring no more than normal browsing actions.” | It lets an attacker collect sensitive data from sites open in other windows, or put data or code into them, through normal browsing. |
| *Moderate* | “Vulnerabilities that would otherwise be High or Critical except they only work in uncommon non-default configurations or require the user to perform complicated and/or unlikely steps.” | They would be high or critical, but they only work with unusual settings that aren’t the factory ones, or they need complicated or unlikely steps. |
| *Low* | “Minor security vulnerabilities such as Denial of Service attacks, minor data leaks, or spoofs.” | Minor flaws: denial of service (making something stop responding), small data leaks (data that gets out) or spoofs (imitations meant to deceive). |

*Low* goes on to give an exception: an undetectable spoof of the signs of a secure connection (*SSL indicia*) would have *High* impact.

Look at *Moderate*. *Would otherwise be* means “would be, if it weren’t for what follows.” The level is lower because the flaw needs less likely circumstances. The sentence doesn’t promise that the damage will be small.

## An example to complete

Let’s go back to [MFSA 2026-105](https://www.mozilla.org/en-US/security/advisories/mfsa2026-105/).

**First entry, *high*.** The description says the flaw allowed “attacker-controlled markup to execute code.” In other words, content prepared by the attacker could run code. That resembles *inject code* in the key. I don’t find an unusual condition in the description.

**Second entry, *moderate*.** It says:

> “Firefox for iOS could autofill saved credentials into a new page **if** cross-origin navigation occurred **while** the saved-login UI was open.”

*Autofill* means completing a field automatically; here, with the saved credentials (username and password). *Cross-origin navigation* is, roughly, moving to a page on another site. *Saved-login UI* is the part of the interface that offers those credentials.

Complete this on paper: “The *moderate* level is consistent with the key because the clause starting with *if* requires ______.”

We write “is consistent” because the advisory doesn’t say why Mozilla chose that level. The comparison with the key is our own reading.

## When a word stops you

Before looking it up, ask whether it changes **who** is affected, **which version** or **under what condition**. If it changes any of the three, look it up. If it only names an internal part, mark it and move on. *Markup* can wait; *only* and *if* can’t.

> **Source:** Mozilla, [Impact key](https://www.mozilla.org/en-US/security/advisories/) and [MFSA 2026-105](https://www.mozilla.org/en-US/security/advisories/mfsa2026-105/), [CC BY-SA 3.0 or later](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Changes: selection, rewording in plain language, bold type and a sentence to complete.
