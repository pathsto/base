---
original: fe6e91a94132
---
# Someone else’s flaw and a misplaced quote

**Claim 3 is incorrect.** The description says “The **original** vulnerability was being exploited in the wild.” To find out which one is the original, you have to go back to the start of the paragraph: “Following the recent Chrome sandbox escape (CVE-2025-2783), various Firefox developers identified a similar pattern.” The flaw used in attacks was Chrome’s, CVE-2025-2783. It led them to a similar pattern in Firefox, CVE-2025-2857.

Correction: “Mozilla reports that the Chrome flaw that led to finding this one was being used in attacks. The advisory doesn’t say whether CVE-2025-2857 was used.”

To notice this, you had to ask what *original* refers to. The summary correctly picks up *exploited in the wild* but assigns it to a different flaw.

**Claim 5 is incorrect.** The Mac can be ruled out, but the header doesn’t say so. It lists “Firefox, Firefox ESR” and the versions, with no operating system. The limit is in the description: “This only affects Firefox on Windows. Other operating systems are unaffected.”

Correction: “The description limits the flaw to Windows; you need the second pass to rule out a Mac.” The conclusion was correct and its evidence didn’t exist. Anyone who repeats that method with another advisory will miss the scope.

**The rest hold up.**

- **1.** *Products* says “Firefox, Firefox ESR.” *Fixed in* lists Firefox 136.0.4, Firefox ESR 115.21.1 and Firefox ESR 128.8.1.
- **2.** It appears under *Fixed in*. Each version line has its own fix, so comparing 115 with 128 doesn’t help.
- **4.** The computer runs Windows and its version is earlier than the fixed one in its line. The system in the description and the version in the header both match. Unlike claim 5, it doesn’t attribute the fact to the wrong place.
- **6.** Both *Impact* fields read *critical*.

> **Source:** Mozilla, [MFSA 2025-19](https://www.mozilla.org/en-US/security/advisories/mfsa2025-19/), [CC BY-SA 3.0 or later](https://www.mozilla.org/en-US/foundation/licensing/website-content/). Changes: selection, bold type, explanations in plain words and our own analysis.
