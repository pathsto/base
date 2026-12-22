---
original: d41d3a113948
---
# Where is each fact?

A **security advisory** is a document that says which flaw was fixed in a program. You don’t need to understand every line to get started. On the first pass, you only look for where each fact is and copy it exactly as it appears.

That’s what headings and field names are for: they let you scan the page and stop where the information you need is.

## A worked example

This is the beginning of Mozilla’s advisory [MFSA 2026-105](https://www.mozilla.org/en-US/security/advisories/mfsa2026-105/), accessed on December 22, 2026.

> **Security Vulnerabilities fixed in Firefox for iOS 157.1**
>
> **Announced** October 5, 2026
>
> **Impact** high
>
> **Products** Firefox for iOS
>
> **Fixed in** Firefox for iOS 157.1

You’ll see these field names in every advisory in this class.

| On the page | What it tells you | What I write down |
|---|---|---|
| *Products* | Which programs the advisory covers | Firefox for iOS |
| *Fixed in* | Which version has the fix | Firefox for iOS 157.1 |
| *Impact* | The level given to the advisory as a whole | high |

I go through the page in this order.

1. **Title.** It tells me which product and version the advisory is about.
2. **Fields.** I copy the product, version and impact exactly. *Fixed in* names the version that **has the fix**. Reading it as “the flaw is in 157.1” reverses the meaning.
3. **Entry titles.** There are two further down, and each starts with a CVE, such as `CVE-2026-103418`: the code that identifies that flaw. Each entry has its own *Impact*: the first says *high* and the second says *moderate*.

The third step adds something the header didn’t show. The *high* at the top doesn’t apply to both flaws. In this advisory it matches the highest level among the entries, although the page doesn’t explain how it is chosen.

## What goes in the record

Each fact comes with its quote and its location.

- Fixed version: 157.1. Quote: “Fixed in Firefox for iOS 157.1.” Location: header.
- Impact: *high* in the header; *high* and *moderate* in the entries.

With the location written down, someone else can find the sentence and check your reading. You still don’t know what *high* means or when each flaw occurs. That’s what the second pass is for.

> **Sources:** Mozilla, [MFSA 2026-105](https://www.mozilla.org/en-US/security/advisories/mfsa2026-105/), [CC BY-SA 3.0 or later](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Changes: excerpt from the header, notes on the fields and our own explanation. The idea of using headings to scan a document was adapted from Digital.gov, [Headings](https://digital.gov/guides/plain-language/design/headings), public domain.
