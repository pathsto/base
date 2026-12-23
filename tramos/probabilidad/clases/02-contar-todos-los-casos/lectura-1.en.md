---
original: 6b6f47b7fb25
---
# Three ways to write the same cases

A fictional canteen. The daily menu includes **one dish and one drink**. The dishes are stew, quiche or schnitzel, and the drinks are water or juice. How many different menus can you order?

You could name combinations as they come to mind. With six, that may be enough. With twenty, it's easy to skip one or say another one twice without noticing. You need an order that warns you when one is missing.

## A worked example

**Ordered list.** Keep the first choice fixed and go through every second choice. Only when you run out do you change the first.

1. stew and water, stew and juice
2. quiche and water, quiche and juice
3. schnitzel and water, schnitzel and juice

**Table.** One row per dish and one column per drink. Each cell is a menu.

| | water | juice |
|---|---|---|
| **stew** | stew and water | stew and juice |
| **quiche** | quiche and water | quiche and juice |
| **schnitzel** | schnitzel and water | schnitzel and juice |

**Tree.** One branch per dish and, from each one, one branch per drink. Each path, from the start to a tip, is a menu.

![Tree of menus. Three branches leave the start: stew, quiche and schnitzel. Two leave each of them: water and juice. There are six tips in total.](img/arbol-menu-en.svg)

All three give the same six menus. They work because each menu has exactly one place: if one is missing, there's a gap, and if one appears twice, it's out of place.

- The **list** always works, as long as you stick to the order.
- The **table** is handy when you choose two things.
- The **tree** works when you choose three or more, or when your first choice changes what's left for the next one.

## When you can multiply

The tree has 3 dishes, and 2 drinks come out of each: 3 × 2 = 6. Multiplying works because **every branch splits into the same number**.

Now the canteen announces that the stew comes only with water. The stew branch has one tip and the others have two. You can no longer multiply 3 × 2. Add branch by branch: 1 + 2 + 2 = 5.

Before multiplying, ask yourself whether any branch is different. If one is, count the tips.

> **Source:** the comparison of the list, the table and the tree is adapted from [Grade 7, unit 8, lesson 8](https://im.kendallhunt.com/MS/students/2/8/8/index.html), by Illustrative Mathematics and Open Up Resources, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: the fictional canteen, the drawing and the case where you can't multiply are our own.
