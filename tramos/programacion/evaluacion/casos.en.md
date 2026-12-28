---
original: c315d9e392ab
---

# Cases to check yourself in Problem solving and programming

Two cases, each with its variant. All of them are **fictional** and none comes from the classes. In each one there is a request you have not seen and a short function that someone else wrote to meet it.

## How to use them

1. **Answer.** Choose a case (A or B) and answer it **without notes, without searching, without help and without running code**. Paper and a pencil are enough. Answer the questions in order, without reading the next one until you finish the one you are on. Write the answers out in full and keep them.
2. **Write down your confidence.** Before comparing, give each question a number from 1 (very little) to 5 (a lot).
3. **Look only at the new data.** It is the first paragraph of “To compare”. Cover the rest. Write whether you were right and explain, following the rounds, where that result comes from.
4. **Compare and tick.** Read the rest and tick the [checklist](lista.en.md) with your sentence, your table or your calculation next to each box.
5. **Another day, the variant.** Without looking at what you did before, solve the variant of the same case (A2 or B2) and repeat steps 2 to 4. It measures the same things with a different rule: don't expect the same answer.

<!-- con-niveles
**If you are doing only the essential classes, use case A and its variant, A2.** B and B2 also ask for classes for going deeper: they are for the full version. If something is left at “not yet”, don't go on to B: review, and ask your assistant for a new case and its variant on classes 10 to 13, with the same five criteria. Or wait a few weeks and solve A and A2 again without looking at what you wrote. Either way counts, as long as the case and its variant are done on different days.
-->

Allow about an hour and a quarter to answer and another half hour to compare and tick. You can take a break between the two. That is an estimate: we haven't measured it with students yet. If it takes you longer, finish anyway, because time isn't assessed.

**Your function and your plan can be different from the ones written here.** They are valid if they meet the request for every allowed input. On paper, a forgotten sign doesn't count as a mistake if it is clear what each line does and what depends on what.

**What “boundary” means here.** An input where something changes or there is almost nothing: the empty list, a single item or an exact distance.

If you have Python at hand afterwards, you can run your function with the tests in “To compare”. You don't need to.

If a criterion is left at “not yet”, the checklist says what to review and how to go on. The [examiner](examinador.en.md) is optional: a text to paste into your own assistant, which gives you a practice oral with new problems and does not decide whether you passed. We haven't tested it in any assistant yet.

<!-- con-niveles
**Help for question 3 of cases A and A2: come back here when you reach that question.** If you don't know where to start, try the lists by number of items: first the shortest one allowed, then those with one more item, and so on until the function fails. To explain why a number of items cannot fail, trying some lists is not enough: see which ways the `if` can go in each pass, and explain what happens in each one.
-->

---

## Case A · The corridor light

A building put a sensor in a 12-metre corridor. Each time someone walks by, the light stays on for 5 minutes counted from that pass. If it was already on, the 5 minutes are counted again from the new pass.

The person who manages the building asks for this: **“Tell me how many minutes in total the light was on”**. The minutes after the last pass count too.

The passes arrive in a list of whole minutes, from 0 up, from lowest to highest and with no repeats. The list may be empty. For example, with `[4, 10]` it is 10 minutes: from 4 to 9 and from 10 to 15. At minute 15 it is already off.

Someone in the building wrote this function:

```python
def minutes_lit(passes):
    total = 0
    end = 0
    for minute in passes:
        if minute >= end:
            total = total + 5
            end = minute + 5
        else:
            total = total + minute + 5 - end
    return total
```

1. **Understand and plan.** Without looking at the function, work out the right answer for `[0, 3, 12, 16]` and for the empty list. Show the calculation and say why the empty list gives that. Then write a plan in steps, without code, that works for any list. Say what has to be remembered or marked while going through it.
2. **Trace the function.** Trace `minutes_lit([3, 5, 20])` by hand. Make a table with one row per round and write down the values of `minute`, `total` and `end` when it finishes. Say what the function returns. Work out separately what the rule asks for, with the calculation in view, and say whether it matches.
3. **The shortest counterexample.** The function does not meet the request. Find a list with the smallest possible number of passes for which it fails. Write the expected result and what it returns, with the calculations. Explain why it can't fail with fewer passes.
4. **Write or fix.** Write out in full a function that meets the request: it can be this one, fixed, or another. Trace it by hand with your counterexample and with two other lists, one of them a boundary. Write down the expected result before tracing it.
5. **Defend and predict.** It has two parts:
   - Explain why your function meets the request for **any** allowed list, not only for the ones you tested.
   - Go back to the original function, without your fix. With `[10, 15, 18]` it returns 13. Someone changes `>=` to `>` and says it makes no difference. Predict what it returns now for that list and write the reason. You check it in “To compare”.

### To compare (A)

**The new data.** With the change, `minutes_lit([10, 15, 18])` returns 15. Before reading on, write whether you were right and explain, following the rounds, where that result comes from.

**1 · Understand and plan.** For `[0, 3, 12, 16]` it is **17**: from 0 to 8 is 8 minutes and from 12 to 21 is 9. For the empty list it is **0**, because nobody turned the light on.

One possible plan: “For each pass, I check whether the light has gone off. If it has, I add 5. If it is still on, I add only the extra time. I write down until when it stays on now”. Another: “I add 5 for the last pass and, for each of the others, the time until the next one, up to 5”. Another: “I draw a row of minutes, mark the 5 for each pass without marking the same one twice, and count the marks”.

- **Must be there:** what is done when a pass arrives with the light on, and what is remembered: until when it lasts, the minute of the previous pass or the minutes already marked.
- **For outstanding:** say that the 12 metres aren't needed: the light depends only on when someone walks by.

**2 · Trace the function.** It returns **12**.

| Round | `minute` | `total` | `end` |
|---|---|---|---|
| before | | 0 | 0 |
| 1 | 3 | 5 | 8 |
| 2 | 5 | 7 | 8 |
| 3 | 20 | 12 | 25 |

The rule also gives 12: from 3 to 10 is 7 and from 20 to 25 is 5. For this list they match.

- **Must be there:** `end` is still 8 after the second round.
- **For outstanding:** say why the error doesn't show here. The pass at 5 extends the light until 10 and `end` was left at 8, but the next one doesn't arrive until 20, after both.

**3 · The shortest counterexample.** It has **3 passes**. For example, for `[0, 2, 4]` the expected result is 9 (from 0 to 9) and the function returns 11: `total` goes through 5, 7 and 11. Any list of 3 where each pass comes less than 5 minutes after the previous one works, and no other list of 3 does.

With fewer it can't fail. With none, it returns 0. With one, 5. With two, `end` was set correctly in the first round and the second one calculates correctly. The error is that this second round doesn't update `end`, and it takes a third one for that to show.

- **Must be there:** the reason for 0, 1 and 2 passes. “I tried several with two and they work” isn't enough.

**4 · Write or fix.** `end` has to change in every round, after the calculation:

```python
def minutes_lit(passes):
    total = 0
    end = 0
    for minute in passes:
        if minute >= end:
            total = total + 5
        else:
            total = total + minute + 5 - end
        end = minute + 5
    return total
```

Another one that also meets the request, using the distance to the previous pass:

```python
def minutes_lit(passes):
    total = 0
    previous = None
    for minute in passes:
        if previous is None or minute - previous >= 5:
            total = total + 5
        else:
            total = total + minute - previous
        previous = minute
    return total
```

Yours has to give this for all of them:

| List | Expected |
|---|---|
| `[]` | 0 |
| `[0, 4, 8]` | 13 |
| `[0, 6, 12]` | 15 |
| `[1, 3, 20]` | 12 |

- **A fix that looks good and fails:** putting `end = minute + 5` in the `else` before adding. The calculation then gives 0, and for `[0, 1]` it returns 5.

**5 · Defend and predict.** A defense for the first function: after each round, `total` is how long the light will have been on if nobody else walks by, and `end` is when it goes off. It holds before starting, with 0 and 0. Each round preserves it: if the light was off, 5 whole minutes are added, and if it was on, only the time from `end` to `minute + 5` is added. Then `end` is updated. When it finishes, all the passes have been seen and `total` is what was asked for. For the second function another sentence holds, with `previous` instead of `end`.

- **Must be there:** a reason that holds for any allowed list, not a list of tests. It can be something that is true at the end of every round or another argument that covers all the cases.

The change gives 15 and not 13. With 10, `total` is left at 5 and `end` at 15. With 15, `15 > 15` is false and it goes to the `else`: it adds 15 + 5 − 15 = 5, the same as before, but `end` stays at 15. With 18, `18 > 15` is true and it adds another 5. Anyone who predicted 13 saw that in the tie 5 is added either way, and missed `end`. Being wrong doesn't lower the criterion if you explain where.

- **For outstanding:** say what that run doesn't show. It speaks about a single list. In the fixed function, the same change alters no result: in the tie both branches add 5 and `end` is always updated.

---

## Case A2 · The drinking fountain in the square (another day)

The drinking fountain in a square is 30 metres from the entrance and has a button. When someone presses it, water runs for 4 seconds. If someone presses it while water is running, nothing happens: the water doesn't last longer or start again.

The person who maintains it asks for this: **“Tell me how many presses were unnecessary”**, that is, how many were made while water was running.

The presses arrive in a list of whole seconds, from 0 up, from lowest to highest and with no repeats. The list may be empty. If the water starts at second 10, it stops at 14, and a press at 14 makes it run again.

Someone wrote this function:

```python
def extra_presses(presses):
    extra = 0
    previous = -4
    for second in presses:
        if second - previous < 4:
            extra = extra + 1
        previous = second
    return extra
```

1. **Understand and plan.** Without looking at the function, work out the right answer for `[1, 3, 8, 10, 15]` and for the empty list. Show how you know. Then write a plan in steps, without code, that works for any list. Say what has to be remembered or marked while going through it.
2. **Trace the function.** Trace `extra_presses([2, 5, 9, 20])` by hand. Make a table with one row per round and write down the values of `second`, `extra` and `previous` when it finishes. Say what the function returns. Work out separately what the rule asks for, with the calculation in view, and say whether it matches.
3. **The shortest counterexample.** The function does not meet the request. Find a list with the smallest possible number of presses for which it fails. Write the expected result and what it returns, with the calculations. Explain why it can't fail with fewer presses.
4. **Write or fix.** Write out in full a function that meets the request: it can be this one, fixed, or another. Trace it by hand with your counterexample and with two other lists, one of them a boundary. Write down the expected result before tracing it.
5. **Defend and predict.** It has two parts:
   - Explain why your function meets the request for **any** allowed list, not only for the ones you tested.
   - Go back to the original function, without your fix. With `[0, 4, 9, 13]` it returns 0. Someone changes `<` to `<=`. Predict what it returns now for that list and write the reason. You check it in “To compare”.

### To compare (A2)

**The new data.** With the change, `extra_presses([0, 4, 9, 13])` returns 3. Before reading on, write whether you were right and explain, following the rounds, where that result comes from.

**1 · Understand and plan.** For `[1, 3, 8, 10, 15]` it is **2**. The press at 1 gives water until 5, so the one at 3 is unnecessary. The one at 8 gives water until 12, so the one at 10 is unnecessary. The one at 15 starts it again. For the empty list it is **0**: there were no presses.

One possible plan: “I remember when the last press that made water run was. If the new press comes before 4 seconds have gone by, I count it and don't change what I remember. If not, it starts the water: I remember that one”. Another: “I write down when the water stops and compare each press with that second”.

- **Must be there:** what is remembered (the last press that started the water, or when it stops) and that an unnecessary press does **not** change it.
- **For outstanding:** say that the 30 metres aren't needed: the water depends only on when the button is pressed.

**2 · Trace the function.** It returns **1**.

| Round | `second` | `extra` | `previous` |
|---|---|---|---|
| before | | 0 | −4 |
| 1 | 2 | 0 | 2 |
| 2 | 5 | 1 | 5 |
| 3 | 9 | 1 | 9 |
| 4 | 20 | 1 | 20 |

The rule also gives 1: the press at 2 runs the water until 6, the one at 5 is unnecessary, and the ones at 9 and 20 start it. For this list they match.

- **Must be there:** `previous` becomes 5 in the second round, even though that press was unnecessary.
- **For outstanding:** say why the error doesn't show here. 9 is exactly 4 seconds after 5 and also more than 4 after 2, which was the one that started the water: either one gives the same.

**3 · The shortest counterexample.** It has **3 presses**. For example, for `[0, 3, 5]` the expected result is 1: the press at 0 runs the water until 4, the one at 3 is unnecessary and the one at 5 starts it. The function returns 2, because it compares 5 with 3. Any list of 3 where each press comes less than 4 seconds after the previous one and the third comes 4 or more after the first works. No other list of 3 fails.

With fewer it can't fail. With none, it returns 0. With one, subtracting −4 gives 4 or more and it isn't counted. With two, the press before the second is the first, which always starts the water: comparing with it is the right thing. An unnecessary press is needed in the middle.

- **Must be there:** the reason for 0, 1 and 2 presses. “I tried several with two and they work” isn't enough.

**4 · Write or fix.** Only a press that starts the water should be remembered:

```python
def extra_presses(presses):
    extra = 0
    started = -4
    for second in presses:
        if second - started < 4:
            extra = extra + 1
        else:
            started = second
    return extra
```

Another one that also meets the request, using the second when the water stops:

```python
def extra_presses(presses):
    extra = 0
    stop = 0
    for second in presses:
        if second < stop:
            extra = extra + 1
        else:
            stop = second + 4
    return extra
```

Yours has to give this for all of them:

| List | Expected |
|---|---|
| `[]` | 0 |
| `[0, 1]` | 1 |
| `[0, 4]` | 0 |
| `[0, 5, 8]` | 1 |
| `[2, 3, 4, 5, 6, 7]` | 4 |

- **A fix that looks good and fails:** starting the name that remembers at 0 instead of −4. For `[0]` it counts the first press as unnecessary.

**5 · Defend and predict.** A defense for the first function: after each round, `started` is the last press that made water run and `extra` is the number of unnecessary presses seen so far. Before starting there were none, and the −4 makes the first press start the water even if it is at 0. In each round, if less than 4 seconds have gone by since `started`, water is running: the press is counted and `started` stays the same. If not, the water has stopped: that press starts it and is remembered. When it finishes, all of them have been seen.

- **Must be there:** a reason that holds for any allowed list, not a list of tests. It can be something that is true at the end of every round or another argument that covers all the cases.

The change gives 3 and not 0. With 0, the subtraction is 0 − (−4) = 4, and `4 <= 4` is true: even the first press is counted. With 4 it gives 4 and it is counted. With 9 it gives 5 and it isn't. With 13 it gives 4 and it is counted. Anyone who predicted 2 saw the distances between presses and missed the one between the first and −4. Being wrong doesn't lower the criterion if you explain where.

- **For outstanding:** say what that run doesn't show. It speaks about a list where three subtractions give exactly 4. If no subtraction gives 4, the change doesn't show, and that wouldn't mean it makes no difference.

---

## Case B · The lost gloves

A club keeps in a box the gloves that people lose. All of them are grey. One list has the sizes of the left gloves and another, those of the right ones.

The person who looks after the box asks for this: **“Tell me how many pairs can be made, at most”**. A pair is a left glove and a right one of the same size. Each glove can be in only one pair.

The sizes are whole numbers. The lists come in any order, may have repeats and may be empty.

Someone in the club wrote this function:

```python
def pairs(left, right):
    count = 0
    for size in left:
        if size in right:
            count = count + 1
    return count
```

1. **Understand and plan.** Without looking at the function, work out the right answer for left `[6, 7, 9, 9]` and right `[9, 7, 8, 9]`, and also for no left gloves and right `[8]`. Show how you know. Then write a plan in steps, without code, that works for any two lists. Say what has to be remembered or marked while going through them.
2. **Trace the function.** Trace `pairs([6, 8, 9, 7], [7, 6, 5])` by hand. Make a table with one row per round and write down the values of `size`, the `if` condition and `count` when it finishes. Say what the function returns. Work out separately what the rule asks for, with the calculation in view, and say whether it matches.
3. **The shortest counterexample.** The function does not meet the request. Find two lists for which it fails, with the smallest possible number of gloves between them. Write the expected result and what it returns, with the calculations. Explain why it can't fail with fewer gloves.
4. **Write or fix.** Write out in full a function that meets the request: it can be this one, fixed, or another. Trace it by hand with your counterexample and with two other inputs, one of them a boundary. Write down the expected result before tracing it.
5. **Defend and predict.** It has two parts:
   - Explain why your function meets the request for **any** two allowed lists, not only for the ones you tested.
   - Go back to the original function, without your fix. `pairs([7, 7, 8], [7, 8, 8, 8])` returns 3. Someone swaps the lists and calls `pairs([7, 8, 8, 8], [7, 7, 8])`. Predict what it returns and write the reason. You check it in “To compare”.

### To compare (B)

**The new data.** `pairs([7, 8, 8, 8], [7, 7, 8])` returns 4. Before reading on, write whether you were right and explain, following the rounds, where that result comes from.

**1 · Understand and plan.** For `[6, 7, 9, 9]` and `[9, 7, 8, 9]` it is **3**: one of size 7 and two of size 9. The 6 and the 8 are left over. With no left gloves it is **0**: each pair needs one.

One possible plan: “I count how many right gloves there are of each size. For each left one, I check whether any of its size remains. If so, I add a pair and take that right glove off the count”. Another: “For each size, I count left and right gloves, take the smaller number and add”. Another: “I cross out a right glove each time I use it”.

- **Must be there:** that a used glove is no longer available, or that for each size the smaller number decides.
- **For outstanding:** say that the colour isn't needed: it is the same for all of them, and a pair depends only on size and side.

**2 · Trace the function.** It returns **2**.

| Round | `size` | `size in right` | `count` |
|---|---|---|---|
| before | | | 0 |
| 1 | 6 | `True` | 1 |
| 2 | 8 | `False` | 1 |
| 3 | 9 | `False` | 1 |
| 4 | 7 | `True` | 2 |

The rule also gives 2: one pair of size 6 and one of size 7. For these lists they match.

- **Must be there:** all four rounds, including the two where `count` doesn't change.
- **For outstanding:** say why the error doesn't show here. No size is repeated among the left gloves, so no right glove is used twice.

**3 · The shortest counterexample.** It has **3 gloves**: two left and one right, all of the same size. For example, for `[7, 7]` and `[7]` the expected result is 1 and the function returns 2. Only the size can change: with any other way of splitting 3 gloves it doesn't fail.

With fewer it can't fail. To count too many, two left gloves have to use the same right one, and that is already 3 gloves. It never counts too few: each left glove that goes into a pair finds its size in the other list.

- **Must be there:** the reason for 0, 1 and 2 gloves. Checking them is also valid: if one list is empty it gives 0, and with one on each side it gives 1 if the size matches and 0 if not.

**4 · Write or fix.** The number of right gloves that remain has to be remembered:

```python
def pairs(left, right):
    remaining = {}
    for size in right:
        if size in remaining:
            remaining[size] = remaining[size] + 1
        else:
            remaining[size] = 1
    count = 0
    for size in left:
        if size in remaining and remaining[size] > 0:
            count = count + 1
            remaining[size] = remaining[size] - 1
    return count
```

Another one that also meets the request, using the smaller number for each size:

```python
def how_many(items, wanted):
    times = 0
    for size in items:
        if size == wanted:
            times = times + 1
    return times
def pairs(left, right):
    seen = []
    count = 0
    for size in left:
        if size not in seen:
            seen.append(size)
            a = how_many(left, size)
            b = how_many(right, size)
            if a < b:
                count = count + a
            else:
                count = count + b
    return count
```

Taking each used glove out of the list of right gloves is also valid. If you do it on the list you received and not on a copy, that list ends up changed for whoever called the function: say so.

Yours has to give this for all of them:

| Left | Right | Expected |
|---|---|---|
| `[]` | `[]` | 0 |
| `[6]` | `[7]` | 0 |
| `[7]` | `[6, 7]` | 1 |
| `[6, 6, 7]` | `[7, 7, 6]` | 2 |
| `[7, 7, 7, 7]` | `[7, 7, 7]` | 3 |

- **A fix that looks good and fails:** counting each size only once. For four left and three right gloves of size 7 it gives 1 instead of 3.

**5 · Defend and predict.** A defense for the first function: after each round of the second loop, `count` is the number of pairs already made and `remaining` says how many right gloves of each size are still free. It holds before starting: there are no pairs and all of them are free. In each round, if one of that size remains, a pair is made and it is taken off. If none remains, that left glove can't go with any. A right glove only works for its own size, so using it takes nothing away from the other sizes, and that is why it is the maximum.

- **Must be there:** why no glove is used twice and why no possible pair is missed.

Swapping the lists gives 4 and not 3. Now the loop goes through four gloves, and all four sizes, 7, 8, 8 and 8, are in the other list. The only 8 in the second list is used three times. What was asked for is 2 in both orders. Anyone who predicted 3 thought that the order doesn't matter: that holds for the request and not for this function. Being wrong doesn't lower the criterion if you explain where.

- **For outstanding:** say what that run doesn't show. Two calls giving different results prove that at least one is wrong. Giving the same doesn't prove that they are right: for `[7, 7, 8]` and `[7, 8, 8]` it returns 3 in both orders, and 2 was expected.

---

## Case B2 · The market tour (another day)

A market offers a 90-minute tour in several languages. Each guide speaks only one language and takes **up to two people**, who have to speak that language. Each visitor speaks only one language.

The person who organises it asks for this: **“Tell me how many people get a guide, at most”**.

One list has the languages of the guides and another, those of the visitors. They come in any order, may have repeats and may be empty.

Someone wrote this function:

```python
def with_guide(guides, visitors):
    places = {}
    for language in guides:
        places[language] = 2
    count = 0
    for language in visitors:
        if language in places and places[language] > 0:
            count = count + 1
            places[language] = places[language] - 1
    return count
```

1. **Understand and plan.** Without looking at the function, work out the right answer for guides `["Portuguese", "French"]` and visitors `["French", "English", "Portuguese", "French", "French"]`, and also for no guides and visitors `["French"]`. Show how you know. Then write a plan in steps, without code, that works for any two lists. Say what has to be remembered or marked while going through them.
2. **Trace the function.** Trace `with_guide(["French", "English"], ["English", "Italian", "English", "French", "English"])` by hand. Make a table with one row per round of the second loop and write down the values of `language`, `count` and each entry in `places` when it finishes. Say what the function returns. Work out separately what the rule asks for, with the calculation in view, and say whether it matches.
3. **The shortest counterexample.** The function does not meet the request. Find two lists for which it fails, with the smallest possible number of people between them. Write the expected result and what it returns, with the calculations. Explain why it can't fail with fewer people.
4. **Write or fix.** Write out in full a function that meets the request: it can be this one, fixed, or another. Trace it by hand with your counterexample and with two other inputs, one of them a boundary. Write down the expected result before tracing it.
5. **Defend and predict.** It has two parts:
   - Explain why your function meets the request for **any** two allowed lists, not only for the ones you tested.
   - Go back to the original function, without your fix. For guides `["French", "German"]` and visitors `["French", "French", "French", "French", "German"]` it returns 3. Someone changes `> 0` to `>= 0`. Predict what it returns now for those lists and write the reason. You check it in “To compare”.

### To compare (B2)

**The new data.** With the change, the function returns 4 for those lists. Before reading on, write whether you were right and explain, following the rounds, where that result comes from.

**1 · Understand and plan.** It is **3**: two of the three who speak French and the one who speaks Portuguese. The one who speaks English has no guide. With no guides it is **0**: there is nobody to take anyone.

One possible plan: “For each guide, I add 2 places to their language. For each visitor, I check whether a place remains in their language. If so, I count that person and take the place off”. Another: “For each language, I compare twice the number of guides with the number of visitors, take the smaller and add”.

- **Must be there:** that a language has 2 places for each guide who speaks it, and that each place is taken only once.
- **For outstanding:** say that the 90 minutes aren't needed: only the languages and the two places per guide matter.

**2 · Trace the function.** It returns **3**.

| Round | `language` | `count` | places for French | places for English |
|---|---|---|---|---|
| before | | 0 | 2 | 2 |
| 1 | English | 1 | 2 | 1 |
| 2 | Italian | 1 | 2 | 1 |
| 3 | English | 2 | 2 | 0 |
| 4 | French | 3 | 1 | 0 |
| 5 | English | 3 | 1 | 0 |

The rule also gives 3: two who speak English and one who speaks French. For these lists they match.

- **Must be there:** that in the last round there is no place left for English and nothing changes.
- **For outstanding:** say why the error doesn't show here. No language is repeated in the list of guides, so none loses places.

**3 · The shortest counterexample.** It has **5 people**: two guides and three visitors, all of the same language. For example, for `["French", "French"]` and `["French", "French", "French"]` the expected result is 3 and the function returns 2. Only the language can change: with any other way of splitting 5 people it doesn't fail.

With fewer it can't fail. The error is that, when a language appears a second time in the list of guides, no places are added: it is set to 2 again. For that to happen there have to be two guides with the same language, and for it to show, more than two visitors who speak it. That is 2 + 3 = 5.

- **Must be there:** both conditions, a repeated language in the list of guides and more than two visitors who speak it, with the reason.

**4 · Write or fix.** Each guide has to add places:

```python
def with_guide(guides, visitors):
    places = {}
    for language in guides:
        if language in places:
            places[language] = places[language] + 2
        else:
            places[language] = 2
    count = 0
    for language in visitors:
        if language in places and places[language] > 0:
            count = count + 1
            places[language] = places[language] - 1
    return count
```

Another one that also meets the request, using the smaller number for each language:

```python
def how_many(items, wanted):
    times = 0
    for language in items:
        if language == wanted:
            times = times + 1
    return times
def with_guide(guides, visitors):
    seen = []
    count = 0
    for language in visitors:
        if language not in seen:
            seen.append(language)
            offered = how_many(guides, language) * 2
            needed = how_many(visitors, language)
            if offered < needed:
                count = count + offered
            else:
                count = count + needed
    return count
```

Yours has to give this for all of them:

| Guides | Visitors | Expected |
|---|---|---|
| `[]` | `[]` | 0 |
| `["French"]` | `["English", "French"]` | 1 |
| `["French", "English"]` | `["English"]` | 1 |
| `["French", "English"]` | `"French"` three times | 2 |
| `["French", "English"]` | `["French", "French", "French", "English"]` | 3 |
| `["French", "French"]` | `"French"` three times | 3 |
| `"French"` three times | `"French"` seven times | 6 |

- **A fix that looks good and fails:** adding 1 instead of 2 when the language was already there. For two guides and three visitors who speak French it gives 3, which is right, and for three guides and seven visitors it gives 4 instead of 6.

**5 · Defend and predict.** A defense for the first function: when the first loop ends, `places` has 2 for each guide with that language. After each round of the second one, `count` is the number of people already placed and `places` says how many are still free. In each round, if one remains, that person takes it and it is taken off. If none remains, nobody else can take them. A place only works for its own language, so taking it takes nothing away from the others, and that is why it is the maximum.

- **Must be there:** why no place is taken twice and why nobody is left out while there is a place in their language.

The change gives 4 and not 3. The places for French go through 2, 1 and 0. With `>= 0`, at 0 it still accepts one more person and they drop to −1. The fourth one finds −1 and doesn't get in. That is 3 for French and 1 for German. Anyone who predicted 5 assumed that nobody was left out any more, and anyone who predicted 3, that 0 didn't count. Being wrong doesn't lower the criterion if you explain where.

- **For outstanding:** say what that run doesn't show. For German the change doesn't show, because its places weren't filled. With few people, the changed function seems to work.
