# Mailroom — Python Concepts (Revision Notes)

A running list of every Python idea we've used in this project, in plain English,
with a tiny example from our own code. Read top to bottom to recall "what is
Python" all at once. We add to this as we learn more.

---

## 1. Running Python with uv

We never run Python directly — we use **uv**, which manages the project's Python
version and its virtual environment for us.

```
uv run read_subscribers.py          # run a script
uv run python checks.py             # run Python on a file
uv run mailroom.py subscribers      # run a script with an extra word after it
```

- A **script** is just a text file ending in `.py` full of Python instructions.
- Python runs a script **top to bottom**, one line at a time.

---

## 2. Variables and assignment

A **variable** is a name that holds a value. The `=` sign means "put the value
on the right into the name on the left" (it is NOT "equals" in the maths sense).

```python
count = 0            # make a name "count", put 0 in it
count = count + 1    # take whatever count is, add 1, store it back
```

So `count = count + 1` means "the new count is the old count plus one."

---

## 3. Strings (text)

A **string** is text, written inside quotes: `"hello"`, `"tea-curious"`.

Useful things we did to strings:

### `.strip()` — trim the edges
Removes spaces and newline characters from the start and end of a string.

```python
line.strip()         # "Ayesha,...form\n"  ->  "Ayesha,...form"
```

### `.split(",")` — break into pieces
Cuts a string wherever it finds the given character, giving back a **list** of
the pieces.

```python
"a,b,c".split(",")   # -> ["a", "b", "c"]
```

### `in` — is this piece inside?
Checks whether a smaller string appears inside a bigger one. Gives `True` or `False`.

```python
"@" in "ayesha@example.com"   # -> True
"@" in "first_name,last_name" # -> False  (the header has no @)
```

`in` also works on a **list** — "is this value one of the items?":

```python
group = "gift-buyers"
group in ["tea-curious", "gift-buyers", "daily-drinkers"]   # -> True
"coffee-people" in ["tea-curious", "gift-buyers", "daily-drinkers"]  # -> False
```

Mailroom uses this to spot a typed group that isn't real and print
`No such group: ...` instead of a misleading count of 0.

### `+` — glue strings together
Joins two strings into one.

```python
"Total: " + "24"     # -> "Total: 24"
```

---

## 4. Numbers and `str()`

Numbers (like `0`, `24`) are a different type from text. You **cannot** glue a
number straight onto text with `+`. `str(...)` turns a number into text first.

```python
"Total: " + str(24)  # -> "Total: 24"   (works)
"Total: " + 24       # error! can't glue text and a number
```

---

## 5. Lists and indexing

A **list** is an ordered collection of items, like the pieces from `.split()`.
You grab one item by its **position (index)**, and Python counts from **0**.

```python
parts = "Ayesha,Khan,ayesha@example.com,tea-curious".split(",")
# parts[0] -> "Ayesha"          (first)
# parts[1] -> "Khan"
# parts[2] -> "ayesha@example.com"   (the email column)
# parts[3] -> "tea-curious"          (the group column)
```

The first item is `[0]`, not `[1]`. This trips up everyone at first.

---

## 6. Reading a file

### `with open(...)`
Opens a file so we can read it, and automatically closes it again when we're done.

```python
with open("data/subscribers.csv") as file:
    ...
```

Note: each line read from a file carries an invisible newline (`\n`) at its end —
that's why we use `.strip()` before printing, to avoid double blank lines.

---

## 7. Loops — `for`

A **loop** repeats the same instructions for each item in a collection.
`for line in file:` runs the indented block once per line in the file.

```python
for line in file:
    print(line.strip())      # this runs once for every line
```

Whatever is **indented** under the `for` is the repeated part.

---

## 8. Conditions — `if`

An **if** statement runs its indented block only when a condition is `True`.

```python
if "@" in line:
    count = count + 1        # only counts lines that have an @
```

If the condition is `False`, the block is skipped.

### `else` — "otherwise, do this instead"
`else` attaches a second block that runs **only when the `if` condition was
`False`**. Exactly one of the two blocks runs — never both.

```python
if len(sys.argv) > 2:                # a group name was typed?
    group = sys.argv[2]
    print(group + ": " + str(count_group(group)))   # print just that group
else:                                # otherwise (no group given)
    print("Total subscribers: " + str(count_all())) # print everything
```

So `uv run mailroom.py subscribers gift-buyers` takes the `if` branch (prints one
group), while `uv run mailroom.py subscribers` takes the `else` branch (prints all).

---

## 9. True / False and comparisons

A condition always boils down to **`True`** or **`False`** (these are called
**booleans**).

| You write | Means | Example result |
|-----------|-------|----------------|
| `==` | is equal to | `5 == 5` -> `True` |
| `!=` | is NOT equal to | `5 != 5` -> `False` |

The `!` means "not", so `!=` is "not equal to".

```python
if parts[3] == group:        # only when the group column matches
if email != "email":         # skip the header row (whose value is "email")
```

---

## 10. Combining conditions — `and`

`and` joins two conditions; the whole thing is `True` only when **both** are `True`.

```python
if len(sys.argv) > 1 and sys.argv[1] == "subscribers":
    ...
# runs only if BOTH: (a) a word was typed AND (b) that word is "subscribers"
```

---

## 11. Functions — `def` and `return`

A **function** is a named recipe you can run whenever you want. `def` creates it;
`return` sends a result back to whoever called it.

```python
def count_all():            # define a function named count_all
    count = 0
    ...
    return count            # hand the final number back

total = count_all()         # run it, catch the result in "total"
```

A function can also take **information in**, written in the brackets:

```python
def count_group(group):     # "group" is handed in when you call it
    ...

count_group("tea-curious")  # runs count_group with group = "tea-curious"
```

---

## 12. Modules and the command line — `import`, `sys`

A **module** is a ready-made toolbox. `import` brings one in.

```python
import sys                  # tools for talking to the command line
```

- `sys.argv` is the **list of words you typed** on the command line, so the
  program can "hear" what you asked it to do.
  - `sys.argv[0]` is always the script's own name.
  - `sys.argv[1]` is the first word you added after it (e.g. `subscribers`).
- `len(...)` tells you **how many** items are in a list.

What `sys.argv` looks like for different commands:

| What you type | `sys.argv` becomes | `len(sys.argv)` |
|---------------|--------------------|-----------------|
| `mailroom.py` | `["mailroom.py"]` | 1 |
| `mailroom.py subscribers` | `["mailroom.py", "subscribers"]` | 2 |
| `mailroom.py hello world` | `["mailroom.py", "hello", "world"]` | 3 |

Mailroom uses this on line 24:

```python
if len(sys.argv) > 1 and sys.argv[1] == "subscribers":
```

Plain English: *"If you typed at least one word after the filename, AND that word
is `subscribers`, then run the counts."* The `len(sys.argv) > 1` check comes first
on purpose — it stops the program from crashing by asking for `sys.argv[1]` when
you only typed the filename (so position `[1]` doesn't exist yet).

---

## 13. What a CSV file is

A **CSV** ("comma-separated values") is a plain text table. The first line is
usually a **header** naming the columns; every line after is one row of data,
with columns separated by commas.

```
first_name,last_name,email,group,joined_on,consent   <- header (not a subscriber)
Ayesha,Khan,ayesha.khan@example.com,tea-curious,...   <- one subscriber
```

That header line is why a file with 25 lines holds only 24 subscribers.

---

## 14. Dictionaries

A **dictionary** stores pairs of `key -> value`. Think of a labelled set of
boxes: the **key** is the label, the **value** is what's in the box. We use one
to hold each group's running count.

```python
counts = {"tea-curious": 0, "gift-buyers": 0, "daily-drinkers": 0}
#           key            value   key         value   ...
```

Things we do with a dictionary:

- **Look up a value by its key** with `[ ]` (like a list, but the label is a word,
  not a number):

  ```python
  counts["gift-buyers"]        # -> the count stored under "gift-buyers"
  ```

- **Update a value** — read it, change it, store it back:

  ```python
  counts[group] = counts[group] + 1   # add one to that group's count
  ```

- **Check if a key exists** with `in` (checks the keys, not the values):

  ```python
  "gift-buyers" in counts      # -> True
  "coffee-people" in counts    # -> False  (used to catch typos)
  ```

- **Loop over it** — a `for` over a dictionary gives you its **keys**:

  ```python
  for group in counts:
      print(group + ": " + str(counts[group]))
  ```

Why it helped Mailroom: the three real group names now live in **one place**
(the dictionary), instead of being retyped in the validity check and the print
lines. Add a fourth group later, and you only change that one dictionary.

---

## 15. Dates

A date read from a file is just **text** at first (e.g. `"2026-09-14"`). To compare
dates safely, turn that text into a real **date** value.

```python
from datetime import date            # borrow Python's built-in date tool

since = date.fromisoformat("2026-10-01")   # text -> a real date
```

Once they're real dates, you compare them like numbers on a timeline — **earlier
dates are "smaller"**:

```python
date.fromisoformat("2026-09-14") >= since   # -> False  (Sept is before Oct)
date.fromisoformat("2026-10-02") >= since   # -> True   (Oct 2 is after Oct 1)
```

So `joined >= since` means "joined **on or after** the cutoff." Mailroom uses this
for `mailroom.py since 2026-10-01`, which counts subscribers who joined on or after
that day.

**Two traps worth remembering (from lesson 13.9):**

1. **Direction is easy to flip.** "Since Oct 1" keeps Oct and later, and drops
   September — not the other way around.
2. **Avoid "today" in testable code.** Code using today's date gives a different
   answer every day (and can differ by computer/timezone). We pass the date in as
   an argument instead, so the result is fixed and `checks.py` can rely on it.

---

*More concepts get added here as we build Mailroom further.*
