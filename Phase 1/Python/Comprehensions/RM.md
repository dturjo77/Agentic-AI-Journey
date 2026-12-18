## Why it matters

Most data work follows one pattern: take a collection, filter it, transform it, and produce a new collection. A comprehension does this in one readable line, with no `append()` boilerplate. You'll see them constantly in real Python code, especially for JSON-shaped data (Module 4) and for building lookup tables. A comprehension that grows past roughly 80 characters or two levels is usually better as a normal loop.

## Part 1: List comprehension

**Concept:** `[expression for item in iterable]` builds a new list. Read it as "give me *expression* for each *item* in *iterable*."

```python
# --- 1A: loop vs comprehension ---
squares_loop = []
for n in range(1, 6):
    squares_loop.append(n ** 2)

squares = [n ** 2 for n in range(1, 6)]    # same result, one line
print(squares_loop == squares)             # True
print(squares)                             # [1, 4, 9, 16, 25]

# --- 1B: transform each item ---
names = ["ana", "rafi", "mim"]
print([n.title() for n in names])          # ['Ana', 'Rafi', 'Mim']
print([len(n) for n in names])             # [3, 4, 3]
print([c.upper() for c in "abc"])          # works on any iterable

# --- 1C: convert types ---
raw = ["10", "20", "30"]
print([int(x) for x in raw])               # [10, 20, 30]
print(sum(int(x) for x in raw))            # 60 (generator, see Part 7)
```

## Part 2: Comprehension with a condition (filter)

**Concept:** `[expr for item in iterable if condition]`. The `if` at the **end** filters, so only items where the condition is True are kept.

```python
nums = list(range(1, 21))

# --- 2A: filter only ---
evens = [n for n in nums if n % 2 == 0]
print(evens)

# --- 2B: filter + transform ---
even_squares = [n ** 2 for n in nums if n % 2 == 0]
print(even_squares)

# --- 2C: multiple conditions ---
print([n for n in nums if n % 2 == 0 and n % 3 == 0])   # [6, 12, 18]
print([n for n in nums if n > 5 if n < 10])             # chained ifs = AND

# --- 2D: filter strings ---
words = ["apple", "kiwi", "banana", "fig", "cherry"]
print([w for w in words if len(w) > 4])
print([w for w in words if w.startswith("b") or w.endswith("y")])
print([w for w in words if "a" in w])
```

## Part 3: `if/else` inside a comprehension

**Concept:** When you want to **transform** items differently (not drop them), put `if/else` at the **front**, before the `for`.

```python
nums = [1, 2, 3, 4, 5, 6]

# Filter form (if at END): drops items
print([n for n in nums if n % 2 == 0])                 # [2, 4, 6]

# Conditional-expression form (if/else at FRONT): keeps every item
print(["even" if n % 2 == 0 else "odd" for n in nums])
# ['odd', 'even', 'odd', 'even', 'odd', 'even']

# Both together: transform, then filter
print([n * 10 if n % 2 == 0 else n for n in nums if n != 3])

# Clamp negatives to zero
temps = [22, -5, 30, -1, 18]
print([t if t >= 0 else 0 for t in temps])             # [22, 0, 30, 0, 18]
```

**Memory trick:** `if` alone goes at the end (filter). `if ... else` goes at the front (choose a value).

**Predict first:** What does `[n for n in nums if n % 2 == 0 else 0]` do? Run it. Why is it a `SyntaxError`?

## Part 4: Nested loops in comprehensions

**Concept:** Multiple `for` clauses are read in the same order as nested loops, outer first.

```python
# --- 4A: all pairs (like nested loops) ---
pairs = []
for x in [1, 2, 3]:
    for y in ["a", "b"]:
        pairs.append((x, y))

pairs2 = [(x, y) for x in [1, 2, 3] for y in ["a", "b"]]
print(pairs == pairs2)       # True

# --- 4B: flatten a list of lists ---
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [value for row in matrix for value in row]
print(flat)                  # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# --- 4C: build a matrix (comprehension inside comprehension) ---
table = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print(table)                 # [[1, 2, 3], [2, 4, 6], [3, 6, 9]]

# --- 4D: transpose ---
print([[row[c] for row in matrix] for c in range(3)])

# --- 4E: safe grid (fixes the Module 3 aliasing trap) ---
grid = [[0] * 3 for _ in range(3)]    # independent rows
grid[0][0] = 1
print(grid)                           # only the first row changed
```

In `[value for row in matrix for value in row]` the order is the same as `for row in matrix: for value in row:`. Beginners often read it backwards.

## Part 5: Dictionary comprehension

**Concept:** `{key_expr: value_expr for item in iterable if condition}`

```python
# --- 5A: build from a list ---
names = ["Ana", "Rafi", "Mim"]
lengths = {n: len(n) for n in names}
print(lengths)                         # {'Ana': 3, 'Rafi': 4, 'Mim': 3}

# --- 5B: squares lookup ---
print({n: n ** 2 for n in range(1, 6)})

# --- 5C: from two lists with zip ---
subjects = ["Math", "Physics", "Chemistry"]
marks = [88, 76, 92]
report = {s: m for s, m in zip(subjects, marks)}
print(report)

# --- 5D: filter a dict ---
passed = {s: m for s, m in report.items() if m >= 80}
print(passed)

# --- 5E: transform values ---
prices = {"pen": 10, "book": 60, "bag": 800}
with_vat = {item: round(p * 1.15, 2) for item, p in prices.items()}
print(with_vat)

# --- 5F: swap keys and values ---
codes = {"BD": "Bangladesh", "IN": "India"}
print({v: k for k, v in codes.items()})

# --- 5G: conditional value ---
grades = {n: ("pass" if m >= 40 else "fail") for n, m in {"Ana": 78, "Tuhin": 35}.items()}
print(grades)

# --- 5H: index a list of dicts by id ---
students = [{"id": 1, "name": "Ana"}, {"id": 2, "name": "Rafi"}]
by_id = {s["id"]: s for s in students}
print(by_id [docs.github](https://docs.github.com/enterprise/11.10.340/user/articles/adding-an-existing-project-to-github-using-the-command-line)["name"])
```

If two items produce the same key, the **later one overwrites** the earlier one. Swapping keys and values can therefore lose data when values repeat.

## Part 6: Set comprehension

**Concept:** `{expression for item in iterable if condition}`. It produces **unique** items, with no key-value colon.

```python
# --- 6A: unique values ---
words = ["Apple", "apple", "BANANA", "banana", "Cherry"]
print({w.lower() for w in words})      # {'apple', 'banana', 'cherry'}

# --- 6B: unique lengths ---
print({len(w) for w in words})

# --- 6C: unique with filter ---
text = "Hello World, from Python!"
print({c.lower() for c in text if c.isalpha()})

# --- 6D: set maths on results ---
a = {x for x in range(1, 11) if x % 2 == 0}
b = {x for x in range(1, 11) if x % 3 == 0}
print(a & b)    # {6}
print(a | b)

# Remember: {} makes a dict. An empty set must be set().
```

## Part 7: Generator expressions (the lazy cousin)

**Concept:** Round brackets create a **generator**. It produces items one at a time instead of building the whole list in memory. It's ideal when you only want to feed the result into `sum`, `max`, `any`, `all`, or `join`.

```python
nums = range(1, 1_000_001)

total = sum(n * n for n in nums)       # no giant list in memory
print(total)

print(any(n > 999_999 for n in nums))  # stops as soon as it finds True
print(all(n > 0 for n in nums))

print(", ".join(str(n) for n in range(5)))   # "0, 1, 2, 3, 4"

# A generator can be consumed only ONCE
gen = (n * 2 for n in range(3))
print(list(gen))   # [0, 2, 4]
print(list(gen))   # []  already used up!

# Size comparison
import sys
print(sys.getsizeof([n for n in range(10_000)]))   # big
print(sys.getsizeof((n for n in range(10_000))))   # tiny
```

## Part 8: Comprehension quick reference

| Type | Syntax | Result |
|---|---|---|
| List | `[expr for x in it if cond]` | `list` |
| Dict | `{k: v for x in it if cond}` | `dict` |
| Set | `{expr for x in it if cond}` | `set` |
| Generator | `(expr for x in it if cond)` | lazy `generator` |
| Tuple | `tuple(expr for x in it)` | `tuple` (there is no tuple comprehension) |

## Part 9: Case studies

### Case 1: Clean messy input data

```python
raw = ["  Ana ", "RAFI", "", "  mim", "   ", "tuhin  "]
clean = [n.strip().title() for n in raw if n.strip()]   # drop empty strings
print(clean)    # ['Ana', 'Rafi', 'Mim', 'Tuhin']
```

### Case 2: Filter and transform a list of dicts (JSON-shaped)

```python
products = [
    {"name": "Pen",      "price": 10,  "stock": 100},
    {"name": "Notebook", "price": 60,  "stock": 0},
    {"name": "Bag",      "price": 800, "stock": 5},
    {"name": "Bottle",   "price": 250, "stock": 12},
]

in_stock = [p["name"] for p in products if p["stock"] > 0]
print(in_stock)

cheap = [p for p in products if p["price"] < 300]
print(len(cheap))

# add a computed field to each dict (creates NEW dicts)
with_value = [{**p, "stock_value": p["price"] * p["stock"]} for p in products]
print(with_value[0])

# lookup table: name -> price
price_of = {p["name"]: p["price"] for p in products}
print(price_of["Bag"])

total_value = sum(p["price"] * p["stock"] for p in products)
print(total_value)
```

### Case 3: Grading with conditional labels

```python
scores = {"Ana": 78, "Rafi": 91, "Mim": 65, "Tuhin": 35}

def grade(m):
    return "A" if m >= 80 else "B" if m >= 60 else "C" if m >= 40 else "F"

print({n: grade(m) for n, m in scores.items()})
print([n for n, m in scores.items() if m >= 60])
print({g for g in (grade(m) for m in scores.values())})   # unique grades
```

### Case 4: Group and count with comprehensions

```python
words = ["apple", "avocado", "banana", "blueberry", "cherry", "apricot"]

# unique first letters
letters = sorted({w[0] for w in words})

# group: letter -> list of words
groups = {L: [w for w in words if w[0] == L] for L in letters}
print(groups)

# count per group
print({L: len(ws) for L, ws in groups.items()})
```

This is clear but loops over `words` once per letter. For huge data, use the `setdefault` loop from Module 3, which is faster.

### Case 5: Flatten nested JSON

```python
orders = [
    {"customer": "Ana",  "items": ["pen", "bag"]},
    {"customer": "Rafi", "items": ["book"]},
    {"customer": "Mim",  "items": []},
]

all_items = [item for o in orders for item in o["items"]]
print(all_items)                      # ['pen', 'bag', 'book']

pairs = [(o["customer"], item) for o in orders for item in o["items"]]
print(pairs)

print({o["customer"]: len(o["items"]) for o in orders})
print([o["customer"] for o in orders if not o["items"]])   # empty orders
```

### Case 6: Safe parsing with comprehension

```python
raw = ["10", "abc", "25", "", "7.5", "42"]

valid_ints = [int(x) for x in raw if x.isdigit()]
print(valid_ints)                     # [10, 25, 42]

invalid = [x for x in raw if not x.isdigit()]
print(invalid)                        # ['abc', '', '7.5']
```

Comprehensions can't contain `try/except`. For complex parsing, write a helper function and call it from the comprehension (Module 6).

### Case 7: Text processing

```python
sentence = "Python makes data processing easy and fun"

print([len(w) for w in sentence.split()])
print([w for w in sentence.split() if len(w) > 4])
print({w: len(w) for w in sentence.split()})
print("".join(c for c in sentence if c not in "aeiou"))   # remove vowels
print("".join(w[0].upper() for w in sentence.split()))    # acronym: PMDPEAF
print([w[::-1] for w in sentence.split()])                # reverse each word
```

### Case 8: Matrix and grid operations

```python
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

print([[x * 2 for x in row] for row in matrix])    # double every value
print([sum(row) for row in matrix])                # row sums
print([sum(col) for col in zip(*matrix)])          # column sums
print([matrix[i][i] for i in range(3)])            # main diagonal
print([x for row in matrix for x in row if x % 2 == 0])   # all evens, flattened
```

### Case 9: Number puzzles

```python
# Pythagorean triples with c <= 30
triples = [(a, b, c)
           for a in range(1, 31)
           for b in range(a, 31)
           for c in range(b, 31)
           if a * a + b * b == c * c]
print(triples)

# Primes below 50 (readable version)
primes = [n for n in range(2, 50)
          if all(n % d != 0 for d in range(2, int(n ** 0.5) + 1))]
print(primes)

# FizzBuzz in one expression
print(["FizzBuzz" if i % 15 == 0 else "Fizz" if i % 3 == 0
       else "Buzz" if i % 5 == 0 else i for i in range(1, 16)])
```

### Case 10: Inventory report combining everything

```python
inventory = {
    "pen":  {"price": 10,  "stock": 100},
    "book": {"price": 60,  "stock": 0},
    "bag":  {"price": 800, "stock": 5},
}

low_or_out = [name for name, d in inventory.items() if d["stock"] < 10]
values = {name: d["price"] * d["stock"] for name, d in inventory.items()}
report = [f"{n:<6}{v:>8}" for n, v in sorted(values.items(), key=lambda kv: kv [git-scm](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup), reverse=True)]
print(low_or_out)
print("\n".join(report))
```

## When not to use a comprehension

```python
# Too hard to read. Use a normal loop instead.
result = [y for x in data if x.get("a") for y in x["a"] if y > 0 and y % 2 == 0 if y not in seen]

# Side effects (printing, appending elsewhere) don't belong in comprehensions.
[print(n) for n in range(3)]    # works but builds a useless list. Use a for loop.
```

Use a comprehension when you're building a new collection from an old one. Use a normal loop when you need side effects, many steps, `break`, or `try/except`.

## Common mistakes

- Putting a filter `if` at the front (or `if/else` at the end), which causes a `SyntaxError`.
- Reading nested `for` clauses in the wrong order.
- Using `{}` for an empty set, or expecting a "tuple comprehension" from `(x for x in ...)`, which is a generator.
- Reusing an exhausted generator.
- Using a comprehension just for side effects.
- Writing one unreadable line to look clever.
- Overwritten keys in a dict comprehension when keys repeat.
- Forgetting that a comprehension's loop variable doesn't leak into the surrounding scope in Python 3.

## Mini tasks (`task05.py`)

For each one, write the loop version first, then convert it to a comprehension.

1. From `range(1, 51)`, make a list of numbers divisible by 5 but not by 10.
2. Given `["  Ana", "RAFI  ", "", "mim", " "]`, return clean title-cased names, dropping blanks.
3. Make a dict of `{word: length}` for words longer than 3 letters in a sentence.
4. Given a list of student dicts with `name` and `marks`, produce:
   - names of those who passed (`marks >= 40`)
   - a `{name: "pass" | "fail"}` dict
   - the average of those who passed (use a generator expression with `sum`)
5. Flatten `[[1, 2],  [docs.github](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-authentication-to-github), [], [4, 5, 6]]` and keep only odd numbers.
6. Build a 5×5 multiplication table as a list of lists, then print it neatly.
7. Given `["Apple", "apple", "APPLE", "Banana", "banana"]`, use a set comprehension to find the unique lowercase words.
8. Invert `{"a": 1, "b": 2, "c": 1}`. What happens to the duplicate value? Fix it so no data is lost (hint: a dict of lists, built with a loop).
9. **Bonus:** Given a list of order dicts (`customer`, `items` list of `{name, price}`), produce `{customer: total}` using one dict comprehension with a nested `sum`.
10. **Bonus:** Rewrite your Module 4 "group names by dept" task using comprehensions. Then decide: is the loop version or the comprehension version more readable? Why?

