## Why it matters

Real programs meet bad input, missing files, broken network calls, and unexpected data. Without exception handling, one bad value crashes the whole program. With it, you can recover, report clearly, and clean up. The rest of the course relies on this:

- Module 9 (file I/O) needs it because files go missing.
- Module 10 (JSON) needs it because JSON can be malformed.
- Modules 11 and 12 use `raise` to protect objects from invalid state.
- The capstone survives bad input only because of it.

An exception is a signal, not a disaster. Python raises it when something goes wrong, and your code decides what happens next.

## Part 1: What an exception is, and how to read a traceback

**Concept:** When Python can't continue, it creates an exception object and starts unwinding the call stack. If nothing catches it, the program stops and prints a **traceback**.

Create this file and run it. It will crash on purpose.

```python
# --- 1A: a deliberate crash with three function layers ---
def parse_age(text):
    return int(text)              # ValueError happens here

def read_user(raw):
    age = parse_age(raw["age"])   # called from here
    return {"age": age}

def main():
    data = {"age": "twenty"}
    print(read_user(data))        # called from here

main()
```

Python prints something like this:

```
Traceback (most recent call last):
  File "m08_exceptions.py", line 13, in <module>
    main()
  File "m08_exceptions.py", line 11, in main
    print(read_user(data))
  File "m08_exceptions.py", line 7, in read_user
    age = parse_age(raw["age"])
  File "m08_exceptions.py", line 3, in parse_age
    return int(text)
ValueError: invalid literal for int() with base 10: 'twenty'
```

**How to read it, step by step:**

1. **Start at the bottom.** The last line is `ErrorType: message`. Here it's a `ValueError` and the bad value was `'twenty'`.
2. **Look at the line just above it.** That's where the error happened (`return int(text)`).
3. **Read upward** to see who called whom. The order is oldest call at the top and newest call at the bottom.
4. **Find your own file's lines.** Ignore lines from Python's internal libraries unless the bug is there.

| Part of the traceback | What it tells you |
|---|---|
| Exception type | *What kind* of problem (`ValueError`, `KeyError`, ...) |
| Message | *Details*, often the bad value or missing key |
| Last "File" line | *Where* it blew up |
| Lines above it | *How the program got there* (the call chain) |

**Think first:** If you change `"twenty"` to `"20"`, the program works. What if you change `raw["age"]` to `raw["years"]`? Which line does the traceback point to, and which exception type appears? Predict it, then try.

## Part 2: The common built-in exceptions

Trigger each one on purpose, in a scratch file, and read its traceback. Do this once and you'll recognise them instantly forever.

```python
# Run each line ONE AT A TIME (uncomment one, run, read the traceback, re-comment)

# int("abc")                  # ValueError       right type, wrong value
# "5" + 5                     # TypeError        wrong type for the operation
# [1, 2, 3][10]               # IndexError       position doesn't exist
# {"a": 1}["b"]               # KeyError         key doesn't exist
# 10 / 0                      # ZeroDivisionError
# undefined_name              # NameError        name was never defined
# open("nope.txt")            # FileNotFoundError
# None.upper()                # AttributeError   'NoneType' has no attribute 'upper'
# int(None)                   # TypeError
# "abc".foo()                 # AttributeError   method doesn't exist
# import notamodule           # ModuleNotFoundError (a kind of ImportError)
# for i in 5: pass            # TypeError        'int' object is not iterable
# float("1,5")                # ValueError
# (1, 2)[0] = 9               # TypeError        tuple is immutable
```

| Exception | Typical cause | Typical fix |
|---|---|---|
| `ValueError` | Right type, unusable value (`int("abc")`) | Validate, or catch and re-ask |
| `TypeError` | Wrong type (`"5" + 5`, calling `None`) | Convert types, check for `None` |
| `KeyError` | Missing dict key | `.get()`, or `in` check |
| `IndexError` | List position out of range | Check `len()`, or use a safe access helper |
| `AttributeError` | Object lacks that attribute, often `None` | Check that the value isn't `None` |
| `ZeroDivisionError` | Division by zero | Check the divisor first |
| `FileNotFoundError` | Wrong path or filename | Check the path, or catch it |
| `NameError` | Typo, or the variable isn't defined yet | Fix the spelling or the order |
| `IndentationError` / `SyntaxError` | Code isn't valid Python | Fix before the program even starts |

`SyntaxError` happens before the program runs, so you can't catch it with `try/except` in the same file.

## Part 3: `try` and `except`

**Concept:** Put risky code in `try`. If an exception occurs, Python jumps to the matching `except` block, and the rest of the `try` block is skipped.

```python
# --- 3A: the basic shape ---
try:
    number = int(input("Enter a number: "))
    print("Double:", number * 2)
except ValueError:
    print("That was not a valid number.")

print("Program continues...")        # runs either way

# --- 3B: what gets skipped ---
try:
    print("step 1")
    x = int("abc")                    # exception here
    print("step 2")                   # NEVER runs
except ValueError:
    print("caught")

# --- 3C: catching the exception object for details ---
try:
    int("abc")
except ValueError as e:
    print("Error type:", type(e).__name__)
    print("Message:", e)

# --- 3D: several except blocks, specific first ---
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
    except TypeError:
        print("Both values must be numbers")
    return None

print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide(10, "2"))

# --- 3E: one handler for several types ---
try:
    value = {"a": [1, 2]}["a"] [git-scm](https://git-scm.com/book/it/v2/Per-Iniziare-First-Time-Git-Setup)
except (KeyError, IndexError) as e:
    print("Lookup failed:", repr(e))
```

**Think first:** In 3B, why does `"step 2"` never print? What if the `try` block contained a loop? Does the loop continue after the exception?

## Part 4: `else` and `finally`

**Concept:**

- `else` runs only if the `try` block had **no** exception. Put code there that depends on the risky step succeeding.
- `finally` runs **always**: after success, after a caught error, even after an uncaught one or a `return`. Use it for cleanup.

```python
# --- 4A: the full shape ---
def read_number(text):
    try:
        n = int(text)                 # risky part only
    except ValueError:
        print("invalid:", text)
        return None
    else:
        print("parsed OK")            # only when no exception
        return n
    finally:
        print("done with", repr(text))   # always

print(read_number("42"))
print(read_number("x"))

# --- 4B: finally runs even with return ---
def demo():
    try:
        return "from try"
    finally:
        print("cleanup still runs")

print(demo())

# --- 4C: why else exists: keep the try block small ---
# Worse: a huge try block can hide bugs by catching errors you didn't expect
try:
    n = int(text := "5")
    result = 100 / n                  # a ZeroDivisionError here is caught by accident
except ValueError:
    print("bad number")

# Better: only the risky call is in try, the rest is in else
try:
    n = int("5")
except ValueError:
    print("bad number")
else:
    result = 100 / n                  # a bug here shows up clearly, not hidden
    print(result)

# --- 4D: finally for cleanup (preview of Module 9) ---
f = None
try:
    f = open("data.txt", "w")
    f.write("hello")
except OSError as e:
    print("file problem:", e)
finally:
    if f:
        f.close()                     # always close, even after an error
# (Module 9 shows the cleaner `with open(...)` that does this for you)
```

| Block | Runs when | Use it for |
|---|---|---|
| `try` | always starts | the risky operation (keep it small) |
| `except X` | `try` raised an `X` | recovering or reporting |
| `else` | `try` raised nothing | code that depends on success |
| `finally` | always, at the end | cleanup (close, release, log) |

## Part 5: The exception hierarchy and catching broadly

**Concept:** Exceptions form a family tree. Catching a parent catches all its children.

```
BaseException
 ├── KeyboardInterrupt      (Ctrl+C)
 ├── SystemExit
 └── Exception              <- almost everything you handle is below here
      ├── ArithmeticError → ZeroDivisionError
      ├── LookupError     → KeyError, IndexError
      ├── ValueError
      ├── TypeError
      ├── OSError         → FileNotFoundError, PermissionError
      └── ... many more
```

```python
# --- 5A: catching a parent ---
try:
    {}["x"]
except LookupError:                  # catches both KeyError and IndexError
    print("lookup problem")

# --- 5B: order matters: specific BEFORE general ---
try:
    int("abc")
except ValueError:
    print("specific handler wins")
except Exception:
    print("general fallback")

# --- 5C: the bare except trap ---
# try:
#     risky()
# except:                 # catches EVERYTHING, even Ctrl+C. Almost never right.
#     pass                # and silently hides the bug

# --- 5D: acceptable broad catch: at the top of a program, with logging ---
import traceback

def main():
    raise RuntimeError("unexpected!")

try:
    main()
except Exception:
    print("Something went wrong. Details saved.")
    traceback.print_exc()            # prints the full traceback, but you keep control
```

**Rules for good handling:**

1. Catch the **most specific** exception you can handle.
2. Never write `except: pass`. A silent failure is the worst bug.
3. Handle only what you can actually fix. Otherwise let it propagate upward.
4. Keep the `try` block as small as possible.

## Part 6: `raise`: creating your own errors

**Concept:** You can raise an exception when your code detects a problem. This is how a function refuses bad input clearly instead of producing wrong results.

```python
# --- 6A: raise a built-in exception ---
def set_age(age):
    if not isinstance(age, int):
        raise TypeError("age must be an integer")
    if age < 0 or age > 120:
        raise ValueError(f"age out of range: {age}")
    return age

try:
    set_age(-5)
except ValueError as e:
    print("Rejected:", e)

# --- 6B: re-raise after logging ---
def load(path):
    try:
        return open(path).read()
    except FileNotFoundError:
        print(f"[log] missing file: {path}")
        raise                         # same exception continues upward

# --- 6C: custom exception classes ---
class InsufficientFunds(Exception):
    """Raised when a withdrawal exceeds the balance."""
    def __init__(self, balance, amount):
        super().__init__(f"balance {balance} is less than {amount}")
        self.balance = balance
        self.amount = amount

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFunds(balance, amount)
    return balance - amount

try:
    withdraw(100, 500)
except InsufficientFunds as e:
    print("Failed:", e)
    print("Short by:", e.amount - e.balance)

# --- 6D: exception chaining (keep the original cause) ---
def parse_price(text):
    try:
        return float(text)
    except ValueError as e:
        raise ValueError(f"invalid price: {text!r}") from e   # shows both errors in the traceback

# --- 6E: assert for developer checks ---
def average(nums):
    assert len(nums) > 0, "average() needs at least one number"
    return sum(nums) / len(nums)
```

Use `raise` for **bad input or a broken rule**. Use `assert` to catch *your own* programming mistakes during development. Don't use `assert` to validate user input, because Python can disable assertions with `-O`.

## Part 7: LBYL vs EAFP

Two styles of thinking:

- **LBYL** (Look Before You Leap): check conditions first.
- **EAFP** (Easier to Ask Forgiveness than Permission): just try it, then handle the failure. This is the idiomatic Python style.

```python
data = {"name": "Ana"}

# LBYL
if "age" in data:
    age = data["age"]
else:
    age = None

# EAFP
try:
    age = data["age"]
except KeyError:
    age = None

# Often the shortest is the built-in: data.get("age")
```

**Think about it:** For user input like `"42"`, `int(text)` inside `try/except` is better than checking `text.isdigit()`, because `isdigit()` rejects `"-5"` and `" 7 "` while `int()` accepts them. EAFP avoids repeating the language's own rules.

## Part 8: Case studies

### Case 1: Bulletproof input helper

```python
def ask_number(prompt, low=None, high=None):
    """Keep asking until the user gives a valid number within the range."""
    while True:
        text = input(prompt)
        try:
            value = float(text)
        except ValueError:
            print("Please enter a number.")
            continue
        if low is not None and value < low:
            print(f"Must be at least {low}.")
        elif high is not None and value > high:
            print(f"Must be at most {high}.")
        else:
            return value

age = ask_number("Age: ", 1, 120)
```

### Case 2: Safe calculator

```python
def calculate(expression):
    parts = expression.split()
    try:
        a, op, b = parts                 # ValueError if not exactly 3 parts
        a, b = float(a), float(b)        # ValueError for bad numbers
        if op == "+": return a + b
        if op == "-": return a - b
        if op == "*": return a * b
        if op == "/": return a / b       # ZeroDivisionError
        raise ValueError(f"unknown operator {op!r}")
    except ZeroDivisionError:
        return "Error: division by zero"
    except ValueError as e:
        return f"Error: {e}"

for expr in ["6 * 7", "10 / 0", "abc + 1", "5 ^ 2", "1 +"]:
    print(expr, "->", calculate(expr))
```

### Case 3: Cleaning messy data and reporting failures

```python
raw = ["10", "abc", "25", "", "7.5", "-3", None]

good, bad = [], []
for item in raw:
    try:
        good.append(float(item))
    except (ValueError, TypeError) as e:     # TypeError covers None
        bad.append((item, type(e).__name__))

print("good:", good)
print("bad: ", bad)
```

Collecting failures instead of stopping on the first is how real data pipelines work.

### Case 4: Retry with limited attempts

```python
import random

def unreliable():
    if random.random() < 0.7:
        raise ConnectionError("network down")
    return "data"

def fetch_with_retry(attempts=5):
    last_error = None
    for i in range(1, attempts + 1):
        try:
            return unreliable()
        except ConnectionError as e:
            last_error = e
            print(f"attempt {i} failed: {e}")
    raise RuntimeError(f"gave up after {attempts} attempts") from last_error

try:
    print(fetch_with_retry())
except RuntimeError as e:
    print("Final failure:", e)
```

### Case 5: Validating a nested record (collect all problems)

```python
def validate_student(record):
    errors = []
    try:
        name = record["name"]
        if not isinstance(name, str) or not name.strip():
            errors.append("name must be non-empty text")
    except KeyError:
        errors.append("name is missing")

    try:
        marks = float(record["marks"])
        if not 0 <= marks <= 100:
            errors.append("marks must be 0-100")
    except KeyError:
        errors.append("marks is missing")
    except (ValueError, TypeError):
        errors.append("marks must be a number")
    return errors

tests = [
    {"name": "Ana", "marks": "88"},
    {"name": "", "marks": 120},
    {"marks": "abc"},
    {},
]
for t in tests:
    print(t, "->", validate_student(t) or "OK")
```

### Case 6: Custom exceptions for a bank

```python
class BankError(Exception):
    """Base class for all bank errors."""

class InsufficientFunds(BankError):
    pass

class InvalidAmount(BankError):
    pass

def withdraw(balance, amount):
    if amount <= 0:
        raise InvalidAmount("amount must be positive")
    if amount > balance:
        raise InsufficientFunds(f"need {amount - balance} more")
    return balance - amount

for amt in [50, -10, 500]:
    try:
        print("new balance:", withdraw(100, amt))
    except InsufficientFunds as e:
        print("Declined:", e)
    except BankError as e:                 # catches any other bank problem
        print("Bank error:", e)
```

A shared base class lets callers catch "any bank error" or one specific kind.

### Case 7: `finally` for guaranteed cleanup

```python
class Resource:
    def __init__(self, name):
        self.name = name
        print("open", name)
    def close(self):
        print("close", self.name)

def use_resource(fail):
    r = Resource("db")
    try:
        if fail:
            raise RuntimeError("boom")
        print("work done")
    finally:
        r.close()                    # runs in both cases

use_resource(False)
try:
    use_resource(True)
except RuntimeError:
    print("handled outside")
```

### Case 8: Decorator that catches and logs errors

```python
def safe(default=None):
    def decorator(func):
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                print(f"[{func.__name__}] {type(e).__name__}: {e}")
                return default
        return wrapper
    return decorator

@safe(default=0)
def parse_int(text):
    return int(text)

print(parse_int("12"), parse_int("x"))
```

This combines Module 7 (decorators, `*args`) with this module. Be careful with this pattern. It can hide real bugs if used everywhere.

### Case 9: Debugging exercise

Each snippet has a bug. For each, **predict the exception and the failing line** before you run it, then fix it.

```python
# Bug A
def get_last(items):
    return items[len(items)]

# Bug B
total = 0
for price in ["10", "20", "30"]:
    total += price

# Bug C
user = {"name": "Ana"}
print(user["email"].lower())

# Bug D
def process(data):
    data.sort()
result = process([3, 1, 2])
print(result[0])

# Bug E
numbers = [1, 2, 3]
for i in range(4):
    print(numbers[i] * 2)
```

Answers to compare later: A is an `IndexError` (off by one), B is a `TypeError` (`int += str`), C is a `KeyError` (use `.get`), D is a `TypeError` (`None[0]`, because `sort()` returns `None`), and E is an `IndexError` on the fourth pass.

### Case 10: Mini-framework: a safe "load and summarise" function

```python
def summarise(rows):
    """rows: list of dicts with a 'score' key. Returns stats plus a list of problems."""
    scores, problems = [], []
    for index, row in enumerate(rows):
        try:
            scores.append(float(row["score"]))
        except KeyError:
            problems.append(f"row {index}: missing 'score'")
        except (ValueError, TypeError):
            problems.append(f"row {index}: bad score {row['score']!r}")

    try:
        average = sum(scores) / len(scores)
    except ZeroDivisionError:
        average = None
    return {"count": len(scores), "average": average, "problems": problems}

rows = [{"score": "80"}, {"score": "x"}, {}, {"score": 95}, {"score": None}]
print(summarise(rows))
print(summarise([]))
```

## Part 9: Thinking toolkit for errors

1. **Read the traceback bottom-up.** What type, what message, which line, and who called it?
2. **Reproduce it with the smallest example** before changing anything.
3. **Ask what you assumed.** Did you assume a key exists, a list isn't empty, or a value isn't `None`?
4. **Decide who should handle it.** Can this function fix the problem, or should the caller decide? If it can't recover, let it propagate.
5. **Choose between a default and a failure.** Returning `None` or `0` silently can hide bugs. Raise when a value is truly required.
6. **Keep `try` small and `except` specific.**
7. **Think about cleanup.** Anything opened or started needs a `finally` (or, in Module 9, `with`).
8. **Give errors a useful message.** Include the bad value and the expectation: `f"age out of range: {age}"`.

## Common mistakes

- **`except: pass`**: it silently swallows everything.
- **A giant `try` block**: it hides which line actually failed.
- **Catching `Exception` too early** and then continuing as if nothing happened.
- **Wrong order of `except` blocks**: a general handler placed first makes the specific ones unreachable.
- **Using exceptions for normal flow** when a simple `if` is clearer.
- **Returning an error string** where a caller needs to distinguish success from failure. Raise instead, or return a clear sentinel.
- **Forgetting `finally` cleanup** or leaving a file open.
- **`raise e` instead of `raise`** when re-raising. Plain `raise` preserves the original traceback.
- **Putting code that must run only on success inside `try`**. Use `else`.
- **Not printing the message** (`except ValueError:` with no `as e`), which makes debugging harder.

## Mini tasks (`task08.py`)

Each task needs a docstring and at least two `assert`-style checks (or `try/except AssertionError` demos).

1. **Traceback reading:** Write a three-function chain that crashes with a `KeyError`. Paste the traceback into a comment and annotate each line: who called whom, and which line failed.
2. **Exception zoo:** Trigger `ValueError`, `TypeError`, `KeyError`, `IndexError`, `ZeroDivisionError`, `AttributeError`, and `FileNotFoundError` on purpose. Catch each one and print `type(e).__name__` plus the message.
3. `safe_int(text, default=None)`: return the integer or the default. Test with `"42"`, `" 7 "`, `"-3"`, `"4.5"`, `""`, `None`, and `"abc"`.
4. `safe_get(data, *path, default=None)`: rebuild your Module 4 `dig()` helper using `try/except (KeyError, IndexError, TypeError)`.
5. **Menu program:** Build a number-guessing game that never crashes, whatever the user types. Handle non-numbers, empty input, and out-of-range numbers.
6. `withdraw(balance, amount)` with custom exceptions `InvalidAmount` and `InsufficientFunds` that inherit from `BankError`. Write a loop that tries five transactions and reports each outcome.
7. **Batch processor:** Given a list of strings, convert each to `float`, collect valid numbers and `(index, error)` pairs for bad ones, and print a summary. Never stop on the first failure.
8. **`finally` experiment:** Write a function that has `return` inside `try`, and a `print` inside `finally`. Predict the order of the output, then check. Then try a `return` inside `finally` and explain, in a comment, why that is a bad idea.
9. **Bug hunt:** Fix all five bugs in Case 9. For each, write one comment describing the wrong assumption behind it.
10. **Bonus, retry decorator:** `@retry(times=3, exceptions=(ConnectionError,))` that re-runs the function on those exceptions and re-raises the last one when attempts run out.
11. **Bonus, validation report:** Extend Case 5 to validate a list of student dicts and print a formatted report: how many valid, how many invalid, and the most common error message.

