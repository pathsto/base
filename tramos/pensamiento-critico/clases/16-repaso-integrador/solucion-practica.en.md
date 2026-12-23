---
original: 1f0bb964550b
---
# To review your closing work

Your words are going to be different. For appendix D and the museum, compare the fact you used and how far you went. For the dossier, use the criteria.

## 1. Appendix D

| Fact | “Root Causes” | “Trigger” | With the class's questions |
|---|---|---|---|
| (a) A resource is lost | Yes | Yes, as a *latent bug* | Cause: it was already there, and it would stay there if they didn't fix it |
| (b) Suddenly a huge number of people are searching | Yes, as an exceptional load | Yes, as a sudden increase | Trigger: it's what happened that day |
| (c) The new word | Yes | Doesn't name it | Trigger: it's also from that day, and it took the searches to the defect |

**The report doesn't separate them the way the class does.** The increase in searches and the defect appear on both lines. The footnote helps to understand it: “Root Causes” tells the circumstances of the incident, and the whole combination fits there. “Trigger” has no note, so the appendix doesn't say what it means by that word. Neither is wrong. They're two ways of arranging the same facts.

If you put “cause” or “both” for (c), that works if you wrote why: the word turned up that day, and its being missing from the texts also made the failure possible.

**The three actions.**

- *Plug file descriptor leak* acts on the defect, that is, on the cause.
- *Add load shedding* keeps an increase from bringing everything down. It doesn't keep it from arriving. If you put that it acts on the trigger, because it cuts the load, that works too.
- *Update playbook* is for responding better. It doesn't touch either one.

No action tries to get people to search less. The trigger was out of their control, and the next one can be different. What they could change was the defect and how much load the service can take.

**With the defect fixed.** “Root Causes” talks about a combination and makes clear that, on a normal day, the defect alone goes unnoticed. It doesn't say what the load alone would have done, and neither does “Trigger.” If you wrote that the load alone wouldn't have been enough, you got it from “combination,” as in class 2. That works if you made clear that the report takes it for granted and doesn't show it. “Nothing would have happened,” without that, says more than those lines do.

## 2. Criteria for any dossier

| Part | It's closed if… | Something's missing if… |
|---|---|---|
| The claims | There are three, each one says a single thing and something could rule it out. | One is an opinion, or joins two facts. |
| The passages | Someone else finds them with what you wrote. | There's a summary of yours in their place. |
| The verdicts | You reach them by reading the passage. If the only source is the company, they say “according to the company.” | You have to add “surely…” |
| The sources | You counted origins, not texts. If two numbers are alike, you said what each one measures. | You added as support something that measures something else. |
| What wasn't decided | It says why, where you looked and who would have the evidence. | It says “it isn't there” and nothing more. |
| The objection | It's in its strongest version and the answer weakens it, or the card changed. | The answer is true and the objection is the same as before. |
| The finding | It names who it matters to, and its limit is about this finding. | The limit would do for any piece of work. |
| The help | It says what was asked for, what was ruled out and why, and how what was accepted was checked. | It says “I used help” and nothing more. |
| The review | It says what you validated it with and what you couldn't check. | It suggests that someone else approved it. |

Three verdicts that are the same aren't a problem. Neither is it that none could be decided.

### A complete example: the prepared dossier, closed

**What had to be fixed.**

- **Card 2.** The verdict is right and the reason is wrong. The report's 50% counts requests; Kentik's 52%, traffic volume. A single request can move a huge amount of data. They aren't two measurements of the same thing. The claim is supported by Kentik's passage, without adding the other one. Its limit was missing too.
- **Card 3.** “It isn't there” doesn't say where it was looked for or who would know. “How far it goes” was left empty, and that's the place to tell it.
- **The objection** was unanswered, and the **finding** had nobody it mattered to and no limit.
- **All three** were missing the day they were read. Otherwise, **card 1** was already fine.

**Verification report**

1. **What was checked.** The Cloudflare outage of June 21, 2022. The class wrote the three claims from the company's report and Kentik's measurement.
2. **Each result.** All read on December 22, 2026.
   - *According to the company, the change reached all its data centers at the same time.* **Ruled out.** Report, timeline: 03:56, “We deploy the change to our first location”; 06:27, “The rollout reached the MCP-enabled locations.” If it reached one place at 03:56 and others at 06:27, it wasn't at the same time. Limit: they're times given by the company; we didn't see the logs.
   - *According to Kentik's measurement, traffic volume to Cloudflare fell by about half.* **Supported.** Kentik, paragraph below the chart: “52% drop in traffic volume to Cloudflare.” 52% is about half. Limit: it's the networks Kentik observes, and it measures volume, not requests.
   - *An alarm warned about the outage before any person did.* **Couldn't be decided.** The report says that at 06:32 they declared an internal incident. It doesn't say who or what noticed it. Neither does the [status page](https://www.cloudflarestatus.com/incidents/xvs51y9qs9dj). Cloudflare would know.
3. **How many separate sources there are.** Two: Cloudflare, which wrote the report and the status page, and Kentik.
4. **Against it.** Nothing contradicts the second. For the third, the whole report and the notices on the status page were read, and nothing turned up.
5. **Objection.** “Kentik doesn't see the whole internet, so its 52% doesn't show how much it fell in total.” Answer: it's right about the total. The claim already said “according to Kentik's measurement,” and the limit about the networks it observes was added.
6. **Finding.** “An outside company measured, in the networks it observes, a 52% drop in traffic volume to Cloudflare.” It matters to whoever reviews a provider's outages: they can look for an outside measurement, as well as the provider's report. Limit: “It measures traffic volume, not how many requests or how many people.”
7. **Help received.** A dictionary, for *drop* and *rollout*. No assistant was used.
8. **How it was validated.** With the questions in “Review,” card by card. It wasn't possible to check who or what first warned about the outage, or to see the company's logs. It's an example from the class and doesn't count as anyone's project.

If you took out card 2 because of the objection, you gave in too much: the 52% is still what Kentik measured.

## 3. The oral

### List to compare yourself with

Check a line only if you can copy next to it the sentence you said.

- [ ] **I rebuilt it.** I said the final conclusion, the premises and something taken for granted.
- [ ] **I assessed the step.** I said whether it follows, named the flaw or explained why there isn't one, and showed it with numbers from the case.
- [ ] **I weighed the evidence.** I separated what can be checked from opinion. I said which source is useful, whether it's primary for that question, what it can't say, what would rule the claim out and how much certainty there is.
- [ ] **I saw what was accepted without checking.** I pointed out where the bias shows up and how to check the assistant's answer.
- [ ] **I decided, predicted and checked.** I justified the decision with facts from the case. I gave numbers before looking. Then I said whether I got it right, why, and what the fact doesn't prove.
- [ ] **I finished in 20 minutes or less,** and I know where I got stuck.

The first five follow the criteria in the [stage checklist](https://github.com/pathsto/base/blob/main/tramos/pensamiento-critico/evaluacion/lista.en.md), in a shorter form. Compared with the recording or with what you noted, it shows what you said. To find what you missed, ask a question against your best sentence and answer it.

### One possible answer

**Rebuilding.** “They want to convince me to buy the 40 blue ones. The reasons: 20 came back broken and 15 were gray. From there they get that the gray ones are badly made, which is an intermediate conclusion, and from that one, the purchase. It takes for granted that as many gray ones are lent as blue ones.”

**The step.** “It doesn't follow: it compares how many broke without looking at how many were lent. 900 gray ones and 300 blue ones were lent: three times as many. It's what I'd expect if the two models broke equally. 15 out of 900 is one in every 60 loans, and so is 5 out of 300.”

**The evidence.** “Whether they break more can be checked. That they're ‘badly made’ is an opinion until someone says what it measures. The notebook is useful. It's primary for knowing how many were lent and how they came back. It doesn't say how or when they broke. That the gray ones break more per loan would be ruled out by the calculation giving the same for both models, and in October it does. It's confirmed that 15 of the 20 broken ones were gray. That the model is worse has no support in these facts. It's a single month, with few breakages.”

**What was accepted without checking.** “The tour guide was already convinced and added the case that agreed. Three out of four loans are of gray ones, so seeing a gray one break is what you'd expect even if the guide is wrong. It would show by counting the broken blue ones, for each loan. The assistant names a source that exists: I open it. There are three times as many **broken** gray ones. It doesn't say they break three times more, because three times as many were lent too.”

**Deciding.** “I wouldn't choose the model because of this fact. I'd look at the price, and at what the 20 broke from.” Buying blue ones for another reason works too, if you say it.

**Predicting.** “If one breaks in every 60 loans, I expect 5 gray ones and 15 blue ones. If the person in charge were right, with 300 loans the gray ones would have to break quite a bit more than one in every 60.”

**Checking.** “It was 6 and 14. It's close to what I said, and now most of the broken ones are blue. It doesn't prove that the two models are equal: with so few breakages, one or two change the calculation. We don't know who used each one either.”

**The follow-up about the schools.** It changes something: if the gray ones are used by groups that knock them about more, the gray model could be tougher and the calculation wouldn't show it. It's one more reason not to decide by the 15 out of 20.

**Common mistakes.** Saying “it's a fallacy” and not naming the 900 and the 300. Answering that the notebook is wrong, when nothing suggests it. Jumping to “the blue ones are worse.” Giving the prediction after looking.

> **Source:** appendix D is from [*Site Reliability Engineering*](https://sre.google/sre-book/example-postmortem/), by Betsy Beyer, Chris Jones, Jennifer Petoff and Niall Richard Murphy (eds.), © 2017 Google, Inc., [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.en). The passages in the example are short quotations from [Cloudflare's report](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/), by Tom Strickx and Jeremy Hartman, and from [Kentik's measurement](https://www.kentik.com/analysis/cloudflare-suffers-30-minute-outage/), by Doug Madory, without an open license. The classifications, the criteria and the answers are this class's, not the sources'.
