---
original: 6db631098a0e
---
# Where the parameters are stored

The **parameters** are the numbers that are adjusted in training. To use the model you need to have them stored in a machine’s memory. How much they take up comes from one multiplication:

```text
bytes = number of parameters × bytes per number
```

A **byte** is 8 bits. The bytes per number are given data: they depend on how many digits each one is stored with. There are formats of 4, 2 and 1 byte. With fewer bytes more model fits, but each number gets rounded. That can change the replies, and it has to be measured.

## GB and GiB

Two similar units measure different things:

- **1 GB** (gigabyte) = 10⁹ bytes = 1,000,000,000.
- **1 GiB** (gibibyte) = 2³⁰ bytes = 1,073,741,824.

The GiB is about 7% larger. The same number of bytes gives a smaller number in GiB. The same “GB” can mean either one: memory is usually counted in powers of 2, and disks in powers of 10. Before comparing, find out which one it is and put everything in the same unit.

## A worked case

A fictional model says “3B”. The B stands for billion, a thousand million: it has 3,000,000,000 parameters. It is not trillions, and it is not bytes. It is stored with 2 bytes per number:

```text
3,000,000,000 × 2 = 6,000,000,000 bytes
6,000,000,000 / 10⁹ = 6 GB
6,000,000,000 / 2³⁰ = 5.59 GiB
```

On a machine with 8 GiB free, those parameters fit. With 4 bytes per number they would be 12 GB, or 11.18 GiB, and would not fit.

## What that calculation leaves out

It is the memory **only for storing the parameters**. Replying takes more: intermediate results, which grow with the text, and the machine’s other programs. Training takes much more: one common way of doing it stores four numbers per parameter, without counting the intermediate results.

If the parameters do not fit, with those bytes per number you cannot have them all together in that memory. If they fit, you still do not know whether the model works there.

And a longer conversation does not change this calculation. The parameters are the same with 10 tokens as with 10,000.

## Decide before going on

Fictional case. A model with 1200 million parameters is stored with 4 bytes per number. The machine has 4.6 GiB free. Do the parameters fit? What would you say about using it there? You can use a calculator. Keep your calculation for the check.

## To take away

- If the program resends the chat, each request carries everything that came before. The last request and the sum of the requests are two different numbers.
- When the window fills up, what is left out depends on the program that builds the request. A fact fitting does not guarantee that the reply uses it.
- When you double the tokens that are sent, the pairs that the mask leaves go to almost four times as many.
- Parameters times bytes per number gives the memory to store them, and nothing else. Compare GB with GB and GiB with GiB.

> **Sources:** the definitions of GB and GiB, and the confusion between the two, are in NIST, [Prefixes for binary multiples](https://physics.nist.gov/cuu/Units/binary.html). Link only. Multiplying parameters by bytes, and the four numbers per parameter in training, is an adaptation of Aston Zhang and colleagues, [Dive into Deep Learning, section 5.2](https://d2l.ai/chapter_builders-guide/parameters-state-memory.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary and other numbers.
