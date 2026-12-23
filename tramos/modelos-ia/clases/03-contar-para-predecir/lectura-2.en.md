---
original: 93e2891f2b53
---
# Reading the text from a file

So far the data was written inside the program. It is better to keep a long text separately, in a file, and have the program read it. This is the first new piece of Python in this class.

Fictional case. In a folder there is a text file, `text.txt`, with a single line: `the café and the bar`. In the same folder there is `read.py`:

```python
with open("text.txt", encoding="utf-8") as file:
    text = file.read()
tokens = text.split()
tokens.append("<end>")
print(tokens)
```

You run it from that folder with `python3 read.py` and this comes out:

```text
['the', 'café', 'and', 'the', 'bar', '<end>']
```

## Line by line

- **`open("text.txt", encoding="utf-8")`** opens the file for reading. The name goes in quotes and Python looks for it in the folder you run the program from.
- **`with … as file:`** gives it the name `file` while the indented lines are carried out. When those lines end, Python closes it.
- **`file.read()`** returns the whole content in a single string.
- **`text.split()`** cuts that string at the spaces and at the line breaks, and returns the list of pieces. Several spaces in a row count as a single cut.
- **`append`** you already know: it adds the end token to the list.

Reading the file does not change it. `<end>` stays in the list, not in `text.txt`.

## What encoding="utf-8" is for

A file stores numbers, not letters. The **encoding** is the rule that says which letter each number is. UTF-8 is the most widely used today, and it is the one to choose when saving.

If you do not state it, in Python 3.14 the rule depends on the computer. The same program can work on yours and read wrongly on another. Read with `encoding="cp1252"`, a rule that some Windows computers still use, the same file gives:

```text
['the', 'cafÃ©', 'and', 'the', 'bar', '<end>']
```

There was no warning. For the program, `cafÃ©` is a token like any other, and it will count with it.

At other times there is a warning. If the file was saved with another rule and you read it as UTF-8, Python may stop with a `UnicodeDecodeError`. You fix it by saving the file again, in UTF-8. If the name is wrong or the file is in another folder, the error is `FileNotFoundError`.

## A token is what was left between two spaces

`split` does not know what a word is. With `It rains, and it blows.` you get `It`, `rains,`, `and`, `it` and `blows.`, with the comma and the period attached. For the table, `It` and `it` are two different tokens and each one has its row.

In this class, the texts come in lowercase and without punctuation, so that you do not have to decide that now.

## Complete the reason

Copy this on your sheet and complete it before going on:

- If `text.txt` has 40 words separated by spaces, `tokens` has ____ elements, because ____.
- If I put each sentence on a different line, the list ____, because ____.
- If `text.txt` is empty, `tokens` is ____.

Keep your answers. The practice puts them to the test.

> **Sources.** The Python rules are explained in our own words from [The Python Tutorial, section 7.2](https://docs.python.org/3.14/tutorial/inputoutput.html#reading-and-writing-files), and [Built-in Types, `str.split`](https://docs.python.org/3.14/library/stdtypes.html#str.split), by the Python Software Foundation. Link only. The programs and the examples are our own.
