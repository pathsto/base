---
original: 05e74d63a891
---
# Notes on a tokenizer

Fictional cases. Someone learned merges from the text `motor rotor`, with the rules of the class: it starts from characters, counts again after each merge, in a tie the pair that appears first wins and it stops when no pair repeats. Then they used the first three merges, in order, on other texts.

The notebook has **four wrong notes**.

- **J.** In the first count three pairs are tied with 2: `o`+`t`, `t`+`o` and `o`+`r`. `o`+`t` wins because it is the one that appears first in the text.
- **K.** The second merge is `o`+`r`, because it already had 2 in the first count.
- **L.** After three merges, `motor rotor` is left with 5 tokens, and one of them is the space.
- **M.** `moto` was not in the text used for learning, and even so it can be split into 2 tokens.
- **N.** If the same three merges are applied in reverse order, `motor` ends up as the same 2 tokens.
- **O.** `MOTOR`, all in capital letters, takes 5 tokens, although `motor` takes 2.
- **P.** When you glue the tokens of `¡Otro  motor, che!`, which has two spaces together, a capital letter and signs that were not in the sample, exactly the same text comes back.
- **Q.** If ten merges are requested instead of three, the program keeps merging until `motor rotor` is a single token.
- **R.** In `ooooo`, the pair `o`+`o` is counted 4 times, and after merging it once 3 pieces are left.
- **S.** With merges from another sample, a sentence in Spanish used 19 tokens and its translation, 8. They have 20 characters each, so Spanish needs more tokens than English.

Write your verdict for each note **before** doing the counts. Then work them out by hand. If you completed the practice program, you can use it to check. If not, paper is enough.

For each error, cite the count, the pieces or the case that refutes it and write a note you would sign. For each correct note, point to what supports it. Keep your report before opening the solution.

The text and the notes are our own.
