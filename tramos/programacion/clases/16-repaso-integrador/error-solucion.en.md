---
original: 47898d57d051
---
# Three notes to correct

I would correct **L, N and Q**.

**L is false.** The request says “according to those taps”, and according to those taps Ana and Leo left and Tina is still there. The expected result is 1 and it returns 1. The person who locks up counted something else: the people who were there. Someone may have come in without tapping their card. I would sign: “With Monday’s taps it returns what was asked for. It does not match what the person who locks up counted, and that has to be looked into at the door”.

**N is false.** It looks at a quantity that is no use for knowing whether it ends. The useful one is the number of taps left to go through: it goes down by one each time and the list does not change. I would sign: “The loop ends, because it does one round per tap”.

**Q is false.** With `["Ana", "Ana", "Ana"]` Ana comes in, leaves and comes in again: 1 is expected. With the change, the third time also subtracts and it returns −1. The reason the note gives is true and not enough: what matters is whether someone is inside **now**, not whether they ever tapped. I would sign: “With that change the same comes out if nobody taps their card more than twice”.

## Why the others are right

- **J.** It starts: there is nobody and `how_many` is 0. It goes on: each round changes a single person, to `False` with −1 or to `True` with +1.
- **K and O** come from the same thing. Each tap adds or subtracts 1, so the number of people switches between even and odd in each round. It starts at 0, which is even. With an even number of taps it ends even, and with an odd one, odd. If it is odd, it cannot be 0. They are two sentences about **all** the lists, and no single test shows them.
- **M.** On Monday nobody tapped more than twice. With the change, `how_many` goes 1, 2, 3, 2 and 1, the same as before.
- **P** is similar to L and goes as far as the facts allow. The taps do not show who came in without a card, or whether the person who locks up counted wrong.
- **R.** One round per tap. Having many or few people does not change how many times the body is repeated.

L and P look at the same difference: one uses it to blame the function and the other leaves the question open. M and Q look at the same change: one speaks about one list and the other, about all of them. A sentence about “any list” falls with a single one, and to hold it up you need a reason like the one for K and O.

The program, the tables and the notes are our own.
