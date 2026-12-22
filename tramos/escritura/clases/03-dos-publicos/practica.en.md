---
original: 9da42e1ccc1b
---
# Three advisories, two notes for each

**Help allowed: none** for choosing the facts and writing. **Documentation** for unfamiliar terms: you can use a dictionary. Don’t use page translators or assistants. Paper or a text file is enough. You don’t need to create accounts or install anything.

The advisories are real. The places, people and devices are **fictional**. Keep the first version of each note. If you correct something, write next to it what made you change it.

## Compare the headers (25 min)

You’ll work with two advisories: [MFSA 2026-67](https://www.mozilla.org/en-US/security/advisories/mfsa2026-67/), for Firefox, and [MFSA 2026-08](https://www.mozilla.org/en-US/security/advisories/mfsa2026-08/), for Thunderbird, an email program.

Before you open them, write down which facts you expect to find in the header and which one you think is most useful to each reader.

1. Copy the product, fixed version and impact from each header. Put them in a table, one advisory per column.
2. Next to each fact, write what whoever administers would use it for and what whoever decides would use it for. If someone wouldn’t use it, write that down.
3. Read the full descriptions. In each advisory, look for a fact that isn’t in the header and that could change what gets decided. Copy the sentence.
4. Which of the two headers would give you a more mistaken idea if you didn’t read the rest? Justify it with the sentence you copied.

**To pick this up later**, save the table and the two sentences. When you come back, explain from memory which fact was missing from each header.

## First advisory: the register computer (45 min)

A sewing workshop has five computers. Rosa administers them. Omar coordinates the workshop and decides when the register can be interrupted. The other computers can be updated at any time. It’s the morning of Wednesday, July 15, 2026. This is Rosa’s list:

| Device | Use | Firefox |
|---|---|---|
| C1 | Register, open 9 a.m. to 6 p.m. | 152.0.5 |
| C2 | Design | 152.0.5 |
| C3 | Orders | 152.0.6 |
| C4 | Storeroom | 152.0.4 |
| C5 | Spare, turned off | not checked |

To update, Firefox has to be closed. Rosa estimates ten minutes per device. The register runs in Firefox. It can be interrupted today at 1 p.m., with customers in the shop, or after 6 p.m.

Use [MFSA 2026-67](https://www.mozilla.org/en-US/security/advisories/mfsa2026-67/) and the [impact key](https://www.mozilla.org/en-US/security/advisories/).

1. Write in one sentence what Rosa has to do after reading and, in another, what Omar has to decide.
2. Make a table with all the facts you have, from the advisory and from the workshop. Mark whether each goes in Rosa’s note, in Omar’s, in both or in neither. In three rows, explain why.
3. Write the note for Rosa, up to six sentences long.
4. Write the note for Omar, up to six sentences long. If you recommend something, make it clear that it’s a recommendation.
5. Both entries have the same *Description*. Separate its two parts and check that neither got lost in Omar’s note.

**To pick this up later**, save both notes. When you come back, cover the advisory and underline the action or the decision in each one. If it isn’t in the first sentence, rewrite it.

## Second advisory: the encrypted emails (45 min)

A translation studio receives some emails encrypted with OpenPGP: their content can only be read after decrypting it. Nadia administers the computers. Iván coordinates the team and has to decide whether anyone stops opening those emails until Nadia updates, first thing tomorrow. It’s Monday, February 2, 2026.

| Device | Thunderbird | Decrypts OpenPGP emails? | Allows remote content to load? |
|---|---|---|---|
| T1 | 140.7.0 | Yes | Yes, from some senders |
| T2 | 140.7.0 | Yes | No, never |
| T3 | 140.7.0 | No | Yes |
| T4 | 140.7.1 | Yes | Yes, from some senders |

*Remote content* is what the email fetches from the internet when you open it, such as an image.

Use [MFSA 2026-08](https://www.mozilla.org/en-US/security/advisories/mfsa2026-08/). The description is one long idea: split it at the words *when*, *if* and *and*.

1. List everything that has to happen for the content of the email to be extracted. Next to each item, copy the part of the sentence that says it.
2. Without going back to the device table, write down how many you expect to meet every condition. Then check them one by one.
3. Write both notes, up to six sentences each.
4. Take the sentence in Iván’s note that describes the flaw. Write one version that makes it bigger and another that makes it smaller. Say which word in each one changed the fact.
5. Put the four things from both notes side by side: what happens, whom it affects, under what condition and what’s left to do.

**To pick this up later**, save the list of conditions and the notes. When you come back, say from memory why T2 and T3 aren’t in the same situation as T1.

## Third advisory: Thursday’s outing (35 min)

This part has no guiding questions. It’s Wednesday, December 17, 2025. Tomorrow a community radio station is covering a fair with four iPhones. Someone on the team read the title of [MFSA 2025-97](https://www.mozilla.org/en-US/security/advisories/mfsa2025-97/) and suggests calling off the outing until the phones are updated.

Irma runs the station and decides whether they go. Irma is an engineer and knows these systems well. Teo is a volunteer with no technical training. This afternoon Teo will check and update the phones.

| Phone | Firefox for iOS |
|---|---|
| M1 | 143.0 |
| M2 | 144.0 |
| M3 | 144.2 |
| M4 | 145.1 |

*Right-to-Left Override* is an invisible character that makes part of a text display from right to left.

Submit a note for Irma and another for Teo. Explain what criterion you used to choose the facts for each one and which sentence in the advisory answers the suggestion to call off the outing.

**To pick this up later**, save the notes and mark the one you’re least sure about.

## Test and compare (25 min)

1. Choose one pair of notes. If someone can help you, give them just one and ask: “What would you do now?” Then give them the other. If nobody is around, let some time pass and answer yourself, using only what the note says.
2. Before you hear each answer, write down which one you expect. If it’s different, find the sentence that caused it and correct it.
3. In the practice field, leave the header table, the three pairs of notes, the list of conditions and the correction you made.
4. Before you open the worked solution, write down which note you expect to differ. Then compare the facts, not the words: your notes can be right and sound different.

> **Sources:** Mozilla, [MFSA 2026-67](https://www.mozilla.org/en-US/security/advisories/mfsa2026-67/), [MFSA 2026-08](https://www.mozilla.org/en-US/security/advisories/mfsa2026-08/), [MFSA 2025-97](https://www.mozilla.org/en-US/security/advisories/mfsa2025-97/) and [Impact key](https://www.mozilla.org/en-US/security/advisories/), accessed December 22, 2026, [CC BY-SA 3.0 or later](https://www.mozilla.org/en-US/foundation/licensing/website-content/). The cases, device lists and instructions are original.
