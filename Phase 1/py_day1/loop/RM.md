# Module 2: Loops (about 45 min, detailed)

**Files:** create `m02_loops.py` for the parts and `task02.py` for the mini task. Predict each output before you run it.

## Why it matters

Loops repeat work without copy-pasting code. You use them to:

- process every row in a file
- validate input until it's correct
- search a list
- retry a failed operation
- walk through JSON-shaped data

Modules 3 to 10 all use loops. Lists, dicts, comprehensions, and file reading build directly on `for` and `while`.

## Part 1: `for` loop basics

**Concept:** `for` goes through each item of an iterable (list, string, range, dict, file) one at a time.

```python
# --- 1A: loop over a list ---
fruits = ["apple", "banana", "mango"]
for fruit in fruits:              # 'fruit' takes each value in turn
    print("I like", fruit)

# --- 1B: loop over a string (each character) ---
for ch in "Python":
    print(ch, end=" ")            # end=" " keeps output on one line
print()                           # newline after the loop

# --- 1C: accumulator pattern (the most common loop pattern) ---
numbers = [4, 8, 15, 16, 23, 42]
total = 0                         # 1) start with an initial value
for n in numbers:
    total += n                    # 2) update it on every pass
print("Total:", total)            # 3) use the result after the loop
print("Average:", total / len(numbers))
```

## Part 2: `range()` and `enumerate()`

**Concept:** `range(start, stop, step)` generates numbers. `stop` is **excluded**. Use `enumerate()` when you need the index and the value together.

```python
# --- 2A: range variants ---
for i in range(5):                # 0,1,2,3,4
    print(i, end=" ")
print()
for i in range(1, 6):             # 1..5
    print(i, end=" ")
print()
for i in range(10, 0, -2):        # 10,8,6,4,2 (counting down)
    print(i, end=" ")
print()

# --- 2B: the wrong way vs. the right way to get indexes ---
colors = ["red", "green", "blue"]
for i in range(len(colors)):      # works but clumsy
    print(i, colors[i])

for i, color in enumerate(colors, start=1):   # preferred
    print(i, color)

# --- 2C: loop over two lists together ---
names = ["Ana", "Rafi", "Mim"]
marks = [78, 91, 65]
for name, mark in zip(names, marks):          # pairs items by position
    print(f"{name}: {mark}")
```

**Predict first:** What does `list(range(3, 3))` give? What about `list(range(5, 0))`?

## Part 3: Looping over a dictionary

```python
student = {"name": "Ana", "age": 21, "city": "Dhaka"}

for key in student:                       # keys by default
    print(key)

for value in student.values():            # values only
    print(value)

for key, value in student.items():        # both (most useful)
    print(f"{key} -> {value}")
```

## Part 4: Nested loops

**Concept:** A loop inside a loop. The inner loop runs fully for each pass of the outer loop.

```python
# --- 4A: multiplication table ---
for i in range(1, 4):
    for j in range(1, 4):
        print(i * j, end="\t")    # \t is a tab
    print()                       # new line after each row

# --- 4B: star pattern ---
for row in range(1, 5):
    print("*" * row)              # string repetition

# --- 4C: list of lists (like a table) ---
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for row in matrix:
    for value in row:
        print(value, end=" ")
    print()
```

## Part 5: `while` loop

**Concept:** `while` repeats as long as a condition is True. Use it when you don't know in advance how many repetitions you need. **You must change something inside the loop that eventually makes the condition False.** Otherwise you get an infinite loop. Stop one with `Ctrl+C`.

```python
# --- 5A: counter loop ---
count = 1
while count <= 5:
    print("Count:", count)
    count += 1                    # forget this line -> infinite loop

# --- 5B: input validation (very common real use) ---
age = int(input("Enter age (1-120): "))
while age < 1 or age > 120:
    print("Invalid!")
    age = int(input("Enter age (1-120): "))
print("Accepted:", age)

# --- 5C: sentinel loop (stop when user types a special value) ---
total = 0
entry = input("Add a number (or 'done'): ")
while entry != "done":
    total += float(entry)
    entry = input("Add a number (or 'done'): ")
print("Sum:", total)
```

**for vs while:**

| Situation | Use |
|---|---|
| Known collection or fixed count | `for` |
| Repeat until a condition changes | `while` |
| Unknown number of attempts | `while` |

## Part 6: `break`

**Concept:** `break` exits the **nearest** loop immediately.

```python
# --- 6A: search and stop at first match ---
numbers = [3, 7, 12, 5, 20, 9]
for n in numbers:
    if n % 2 == 0:
        print("First even number:", n)
        break                     # no need to check the rest

# --- 6B: "while True" with break (menu/retry pattern) ---
while True:
    cmd = input("Command (hi/quit): ").strip().lower()
    if cmd == "quit":
        print("Bye")
        break
    elif cmd == "hi":
        print("Hello!")
    else:
        print("Unknown command")
```

## Part 7: `continue`

**Concept:** `continue` skips the rest of the current pass and jumps to the next one.

```python
# --- 7A: skip unwanted values ---
for n in range(1, 11):
    if n % 3 == 0:
        continue                  # skip multiples of 3
    print(n, end=" ")
print()

# --- 7B: skip bad data, process good data ---
raw = ["10", "abc", "25", "", "7"]
total = 0
for item in raw:
    if not item.isdigit():        # "abc" and "" fail this test
        print("Skipping:", repr(item))
        continue
    total += int(item)
print("Total of valid:", total)
```

## Part 8: `else` on loops

**Concept:** The `else` block runs only if the loop finished **without** hitting `break`. It's perfect for "search, and tell me if not found."

```python
# --- 8A: prime checker ---
n = 29
for d in range(2, n):
    if n % d == 0:
        print(n, "is not prime, divisible by", d)
        break
else:                             # runs only if no break happened
    print(n, "is prime")

# --- 8B: search with not-found message ---
users = ["ana", "rafi", "mim"]
target = "sara"
for u in users:
    if u == target:
        print("Found!")
        break
else:
    print(target, "not found")
```

**Predict first:** Change `n` to 28 and to 2. What prints? Why does 2 behave as it does?

## Part 9: Case studies

### Case 1: Number guessing game (while + break + conditions)

```python
import random                     # built-in module for random numbers

secret = random.randint(1, 20)
attempts = 0
max_attempts = 5

while attempts < max_attempts:
    guess = int(input("Guess (1-20): "))
    attempts += 1

    if guess == secret:
        print(f"Correct! You took {attempts} tries.")
        break
    elif guess < secret:
        print("Too low")
    else:
        print("Too high")
else:                             # no break -> player never guessed
    print("Out of attempts. The number was", secret)
```

### Case 2: Grade report (for + accumulator + min/max tracking)

```python
students = {"Ana": 78, "Rafi": 91, "Mim": 65, "Tuhin": 88}

total = 0
highest_name, highest_mark = None, -1
lowest_name, lowest_mark = None, 101

for name, mark in students.items():
    total += mark
    if mark > highest_mark:       # track the max manually
        highest_name, highest_mark = name, mark
    if mark < lowest_mark:        # track the min manually
        lowest_name, lowest_mark = name, mark

print(f"Average: {total / len(students):.1f}")   # .1f -> 1 decimal
print("Top:", highest_name, highest_mark)
print("Lowest:", lowest_name, lowest_mark)
```

### Case 3: Word frequency counter (for + dict)

```python
text = "the cat saw the dog and the dog saw the cat"
freq = {}

for word in text.split():         # split() -> list of words
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

for word, count in freq.items():
    print(word, count)

# Shortcut you'll see often: freq[word] = freq.get(word, 0) + 1
```

### Case 4: Login with limited retries (while + counter + else)

```python
correct_password = "py123"
tries = 0

while tries < 3:
    pw = input("Password: ")
    if pw == correct_password:
        print("Login successful")
        break
    tries += 1
    print(f"Wrong. {3 - tries} tries left")
else:
    print("Account locked")
```

### Case 5: Cleaning messy data (for + continue + accumulator)

```python
rows = [
    {"name": "Ana",  "price": "120"},
    {"name": "Rafi", "price": "N/A"},
    {"name": "",     "price": "80"},
    {"name": "Mim",  "price": "200"},
]

clean = []
total = 0
for row in rows:
    if not row["name"]:                  # empty name -> skip
        continue
    if not row["price"].isdigit():       # bad price -> skip
        continue
    price = int(row["price"])
    clean.append({"name": row["name"], "price": price})
    total += price

print(clean)
print("Total:", total)
```

This is the same shape as real JSON data, which Module 4 covers.

### Case 6: Pattern printing (nested for)

```python
n = 5
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))   # centered pyramid
```

### Case 7: Fibonacci and running a loop on its own output (while)

```python
a, b = 0, 1                       # tuple assignment: two values at once
while a < 100:
    print(a, end=" ")
    a, b = b, a + b               # next pair
print()
```

## Common mistakes

- Forgetting `+= 1` in a `while` loop causes an infinite loop.
- An off-by-one error: `range(5)` stops at 4.
- Changing a list while looping over it. Loop over a copy (`for x in items[:]`) if you need to remove items.
- Using `break` inside the inner loop and expecting it to stop the outer loop. It only stops the nearest loop.
- Comparing a `str` with an `int`, such as `"5" == 5`, which is False.

## Mini tasks

Put these in `task02.py`, one after another.

1. **Multiples:** Print all numbers from 1 to 50 divisible by 4 or 7, but skip those divisible by both (use `continue`).
2. **Sum until negative:** Keep asking for numbers. Stop when the user enters a negative number. Print the sum and the count of numbers entered.
3. **Vowel counter:** Take a sentence and count the vowels and consonants. Ignore spaces and punctuation.
4. **Password retry (with else):** Allow 3 attempts. Print "Welcome" on success or "Locked" if all attempts fail.
5. **Bonus, number-pattern triangle:**
   ```
   1
   1 2
   1 2 3
   1 2 3 4
   ```
6. **Bonus, prime list:** Print all primes from 2 to 50 using nested loops and `for...else`.

## Git checkpoint

```bash
git add .
git commit -m "Add module 2: loops and case studies"
git push
```

Paste any task whose output you can't explain, or say **next** for Module 3 (Lists & Dictionaries).