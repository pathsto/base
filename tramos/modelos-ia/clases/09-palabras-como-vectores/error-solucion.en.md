---
original: 9be9689eb59c
---
# What had to be calculated

I would correct **C, E, F and I**.

**A is correct.** The product is 2 × 1 for `the`, 2 × 1 for `grows` and 1 × 1 for `fast`: 5. The lengths are 3.1623 and 1.7321. `slowly` makes the vector of `plant` longer and contributes nothing to the product.

**B is correct.** Each note contributes its neighbors twice. The product is multiplied by 4 and each length by 2, so the quotient stays the same. The counts doubled and there is not a single new sentence: more copied appearances are not more evidence.

**C is false.** The products are right, but the division is missing. `hose` and `waters`: 16 / (4.4721 × 4.6904) = 0.76. `hose` and `garden`: 14 / (4.4721 × 4) = 0.78. `waters` wins on the product because its vector is longer. I would sign: “`hose` ends up slightly closer to `garden`, 0.78 against 0.76, and with two notes that difference does not say much”.

**D is correct.** No note has both. They are similar because they share `the`, `is`, `damp` and `waters`. The product is 9 + 4 + 1 + 1 = 15, and the lengths are 4 and 4.1231.

**E is false.** The vector of `plant` in those three columns is `[0, 0, 0]`: its length is 0 and you cannot divide. By the report’s rule it should say “no data”. A 0 would say that they were compared and share nothing. I would sign: “With those three columns there is no way to compare `plant`”.

**F is false.** The 0.83 is calculated correctly. What it shows is that both appear after `is` and near `garden`. A dry garden and a damp one are opposites. Minimal test: replace one with the other in `the garden is dry` and see whether the note still says the same. I would sign: “`dry` and `damp` are used in similar places in these notes”.

**G is correct.** `fast` has `plant`, `grows` and `weed`; `dry` has `garden`, `is` and `very`. Both have neighbors and none match. That is why 0 is a measurement here, and in E it is not.

**H is correct.** The product is 1 × 1 for `plant` and 2 × 1 for `grows`: 3. The lengths are 2.4495 and 1.4142. `weed` makes the vector of `fast` longer and contributes nothing to the product. H explains where the number comes from; F adds a meaning that the number does not have.

**I is false.** With a window of 1, both are left with a single neighbor, `grows`. The similarity rises to 1.00. Minimal test: redo both vectors. `plant`, which they shared, is gone, but so is `weed`, which set them apart. I would sign: “With a window of 1 they end up at 1.00, with a single column”.

**J is correct.** Without `the`, the product goes from 5 to 3 and the lengths are 2.4495 and 1.4142: 0.87. With `the` it was 0.91.

## What to look at

C compares products without dividing. E confuses “there is no data” with “nothing in common”. F reads meaning where there is use. I assumes the effect of the window without redoing the calculation. Before signing a similarity, ask which columns make it up, how many notes are behind it and with which window.

The notes and the calculations are our own.
