---
original: 26c9a338ee48
---
# The oral rehearsal

**Allowed help: no help.** Do not read “The case” until you have the clock ready. It is fictional.

It is a rehearsal. It shows you where you get stuck and it does not count as the stage’s oral, not even if you do it with another person.

## Get ready (5 min)

You need a clock, paper and a pencil. Choose how you will do it:

- **With another person.** Give them this page. They watch the clock, ask you two of the follow-up questions and read you the result of the change only when you have said your prediction. They do not need to know how to program.
- **Without another person.** Talk out loud all the same, as if you were explaining it to someone. Do not write it beforehand. When you finish, answer one follow-up question out loud.
- **If you do not speak or cannot do it out loud right now.** Do it the way you always communicate: with signs, with a text reader or writing without stopping. Use the same clock and do not go back to correct. Where it says “say”, go on in your own way.

This way of dividing the time is ours. Whoever gives you the oral may use another.

| Minutes | What you do |
| --- | --- |
| 0 to 3 | You read the request and say how you would solve it by hand |
| 3 to 9 | You trace the function, line by line |
| 9 to 13 | You decide whether it can be used and justify it |
| 13 to 16 | You write the variant |
| 16 to 20 | You predict the effect of the change and only then look at the result |

## The case (20 min)

Start the clock and only then read.

A community garden writes down who waters each day, one person per day. It asks for this: **“You receive the names in order, from day 1. When someone waters again, count how many days have passed since their previous turn: from day 1 to day 3, 2 have passed. Return the shortest wait of all. If nobody repeats, return 0”**.

```python
def rest(turns):
    last = {}
    shortest = 0
    day = 0
    for p in turns:
        day = day + 1
        if p in last:
            wait = day - last[p]
            if shortest == 0 or wait < shortest:
                shortest = wait
        last[p] = day
    return shortest
```

1. Say how you would solve it with a pencil, without looking at the code.
2. Trace `rest(["Eva", "Raúl", "Eva", "Eva"])`. In each round say `day`, what `last` holds and what `shortest` is.
3. The garden wants to use it tomorrow. Say what you answer and what backs it up. Include a case you would test and something you do not know.
4. Write a variant that returns the **longest** wait. If nobody repeats, it is still 0.
5. Someone changes the function: they put line 11 inside an `else:` of the `if` on line 7. That way, `last[p] = day` runs only the first time each person appears. Say what it will return with the same list from point 2 and why. Say also with which lists you are sure that nothing changes. Then look at the result, at the end of the page.

**Follow-up questions:** “Why can `shortest` start at 0 without being confused with a wait?”. “How many rounds does it do with 30 days? And with 60?”. “You got the prediction right. What does that prove?”.

If you are stuck for more than a minute, write down where and go on to the next one. At 20 minutes, stop: what was left out is a result too.

## Write down and compare (10 min)

1. Without correcting anything, write in one line what you said on each point, your prediction and where you got stuck. Next to it put your confidence, from 1 to 5.
2. Paste those lines on the site and only then open the solution. Next to each line of its list copy the sentence you said. If there is no sentence, that point is missing.

## The result of the change

Do not read it before saying your prediction. With `["Eva", "Raúl", "Eva", "Eva"]`, the changed function returns 2.

The case, the function and the way of dividing the time are our own. What the oral asks for comes from the [stage plan](https://github.com/pathsto/base/blob/main/tramos/programacion/tramo.en.json).
