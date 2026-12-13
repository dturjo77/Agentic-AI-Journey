## Why it matters

Module 6 taught you to write functions. This module teaches you how functions behave in a real program.

- **Scope** explains why a variable exists in one place and not in another. Most "NameError" and "my variable didn't change" bugs come from scope.
- **`*args` and `**kwargs`** let a function accept any number of inputs. Libraries, decorators, and class constructors all use them.
- **Function-as-argument** lets you pass behaviour into a function, as in `sorted(key=...)`, `map`, `filter`, and callbacks.
- **Lambda** is a quick way to write tiny one-use functions for exactly those cases.

Modules 8 to 12 use all of this, especially in classes (`__init__(self, **kwargs)`) and when handling errors.

## Part 1: Scope and LEGB

**Concept:** A variable lives only in the region where it was created. When Python sees a name, it searches in this order, called **LEGB**:

1. **L**ocal: inside the current function.
2. **E**nclosing: inside any outer function that wraps the current one.
3. **G**lobal: at the top level of the file.
4. **B**uilt-in: names Python provides (`len`, `print`, `sum`).

It uses the first match it finds.

```python
# --- 1A: local vs global ---
x = "global"

def show():
    x = "local"          # a NEW local variable; does not touch the global one
    print("inside:", x)

show()
print("outside:", x)     # global

# --- 1B: reading a global is fine ---
rate = 0.15
def add_tax(price):
    return price * (1 + rate)     # reads global 'rate' (found by LEGB)
print(add_tax(100))

# --- 1C: locals disappear after the function ends ---
def make_temp():
    temp = 42
    return temp
make_temp()
# print(temp)            # NameError: 'temp' only existed inside the function

# --- 1D: the UnboundLocalError trap ---
counter = 0
def increment_bad():
    counter = counter + 1        # Python sees the assignment, so 'counter' is local;
                                 # but it is read before it has a value
# increment_bad()                # UnboundLocalError

# --- 1E: the global keyword (works, but avoid it) ---
counter = 0
def increment_global():
    global counter
    counter += 1
increment_global(); increment_global()
print(counter)                   # 2

# --- 1F: better: pass in, return out ---
def increment(value):
    return value + 1
counter = increment(counter)
print(counter)                   # 3

# --- 1G: shadowing built-ins (a classic bug) ---
nums = [3, 1, 2]
# sum = 10                       # now 'sum' is your int, not the built-in function
# print(sum(nums))               # TypeError: 'int' object is not callable
del_example = None               # (if you did shadow it: restart or `del sum`)
```

### Enclosing scope and `nonlocal`

```python
# --- 1H: enclosing scope ---
def outer():
    message = "from outer"       # enclosing variable
    def inner():
        print(message)           # inner finds it through E in LEGB
    inner()
outer()

# --- 1I: nonlocal lets inner CHANGE the enclosing variable ---
def make_counter():
    count = 0
    def tick():
        nonlocal count           # without this: UnboundLocalError
        count += 1
        return count
    return tick                  # return the inner function itself

counter_a = make_counter()
counter_b = make_counter()
print(counter_a(), counter_a(), counter_a())   # 1 2 3
print(counter_b())                             # 1  (independent state!)
```

`make_counter` is a **closure**: the inner function remembers `count` after `make_counter` has finished. It's a function holding state, a preview of why classes exist (Module 11).

### Think first: scope puzzles

Predict each output, then run it.

```python
# Puzzle 1
x = 5
def f():
    x = 10
f()
print(x)               # ?

# Puzzle 2
items = [1, 2]
def g():
    items.append(3)    # no assignment to the NAME 'items'
g()
print(items)           # ?  (why no error? you are mutating, not rebinding)

# Puzzle 3
items = [1, 2]
def h():
    items = [9, 9]     # creates a new local name
h()
print(items)           # ?

# Puzzle 4
def k():
    for i in range(3):
        pass
    print(i)           # ?  (do loop variables survive the loop?)
k()
```

**Thinking rule:** *Assignment creates a local name. Mutation changes the shared object.* This rule solves most scope and "why did my list change?" confusion.

## Part 2: `*args`: any number of positional arguments

**Concept:** `*args` collects extra positional arguments into a **tuple**. The name `args` is only a convention, and the `*` does the work.

```python
# --- 2A: basic ---
def total(*numbers):
    print(numbers, type(numbers))     # (1, 2, 3) <class 'tuple'>
    return sum(numbers)

print(total(1, 2, 3))
print(total(10))
print(total())                        # 0, an empty tuple is fine

# --- 2B: required + extra ---
def log(level, *messages):
    for m in messages:
        print(f"[{level}] {m}")

log("INFO", "started", "loading config", "ready")

# --- 2C: unpacking a list INTO arguments with * ---
values = [4, 8, 15]
print(total(*values))                 # same as total(4, 8, 15)

# --- 2D: real built-ins that use it ---
print(max(3, 9, 2))                   # max accepts many positional args
print(print.__doc__[:60])             # print(*values, sep=' ', end='\n', ...)

# --- 2E: parameters after *args become keyword-only ---
def join_words(*words, sep=" "):
    return sep.join(words)

print(join_words("a", "b", "c"))
print(join_words("a", "b", "c", sep="-"))
# join_words("a", "b", "-")           # "-" is just another word, not sep
```

## Part 3: `**kwargs`: any number of keyword arguments

**Concept:** `**kwargs` collects extra keyword arguments into a **dict**.

```python
# --- 3A: basic ---
def show_profile(**info):
    print(info, type(info))
    for key, value in info.items():
        print(f"{key}: {value}")

show_profile(name="Ana", age=21, city="Dhaka")

# --- 3B: unpack a dict INTO keyword arguments with ** ---
user = {"name": "Rafi", "age": 23}
show_profile(**user)                         # same as name="Rafi", age=23

def create_user(name, age, city="Unknown"):
    return {"name": name, "age": age, "city": city}
print(create_user(**user))                   # dict keys must match parameter names

# --- 3C: merge defaults with overrides ---
def make_config(**overrides):
    config = {"debug": False, "port": 8000, "host": "localhost"}
    config.update(overrides)                 # caller's values win
    return config

print(make_config())
print(make_config(debug=True, port=9000))

# --- 3D: the full parameter order ---
def everything(a, b=2, *args, key="k", **kwargs):
    print(a, b, args, key, kwargs)

everything(1)
everything(1, 5, 6, 7, key="z", x=10, y=20)
# Order rule: positional, defaults, *args, keyword-only, **kwargs
```

### Case: forwarding arguments (the wrapper pattern)

```python
def tracked_print(*args, **kwargs):
    print("[LOG]", end=" ")
    print(*args, **kwargs)                   # pass everything through unchanged

tracked_print("hello", "world", sep="-", end="!\n")
```

A wrapper that uses `*args, **kwargs` works with **any** function signature. This is how decorators work.

## Part 4: Functions are objects (function-as-argument)

**Concept:** In Python a function is a value. You can store it in a variable, put it in a list or dict, pass it to another function, and return it from one. Writing `f` means the function object, and `f()` means calling it.

```python
# --- 4A: function as a variable ---
def shout(text): return text.upper() + "!"
def whisper(text): return text.lower() + "..."

speak = shout                      # no parentheses: same function, new name
print(speak("hello"))

# --- 4B: function inside a list/dict ---
styles = {"loud": shout, "quiet": whisper}
for name, fn in styles.items():
    print(name, "->", fn("Python"))

choice = "quiet"
print(styles[choice]("Hi"))        # a dict can replace a long if/elif chain

# --- 4C: pass a function as an argument ---
def apply_twice(func, value):
    return func(func(value))

def add_ten(n): return n + 10
print(apply_twice(add_ten, 5))     # 25
print(apply_twice(shout, "hey"))

def apply_to_all(func, items):
    return [func(item) for item in items]

print(apply_to_all(len, ["a", "bb", "ccc"]))
print(apply_to_all(str.upper, ["a", "b"]))
```

**Think first:** What is the difference between `apply_twice(add_ten, 5)` and `apply_twice(add_ten(5), 5)`? Run the second one and read the error.

### Built-ins that take functions

```python
students = [
    {"name": "Ana",  "marks": 78},
    {"name": "Rafi", "marks": 91},
    {"name": "Mim",  "marks": 65},
]

def get_marks(s): return s["marks"]

# sorted / min / max accept key=function
print(sorted(students, key=get_marks))
print(max(students, key=get_marks)["name"])
print(sorted(["banana", "kiwi", "apple"], key=len))

# map: apply a function to every item (lazy, wrap in list)
print(list(map(str.upper, ["a", "b"])))

# filter: keep items where the function returns True
def passed(s): return s["marks"] >= 70
print(list(filter(passed, students)))
```

`map` and `filter` work, but a comprehension is usually clearer: `[s for s in students if s["marks"] >= 70]`. You still need to recognise `map` and `filter` in other people's code.

## Part 5: Returning functions (function factories)

```python
# --- 5A: a function that builds functions ---
def make_multiplier(factor):
    def multiply(n):
        return n * factor          # 'factor' is remembered (closure)
    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)
print(double(10), triple(10))      # 20 30

# --- 5B: configurable validators ---
def make_range_check(low, high):
    def check(value):
        return low <= value <= high
    return check

is_valid_age = make_range_check(1, 120)
is_valid_percent = make_range_check(0, 100)
print(is_valid_age(25), is_valid_percent(150))

# --- 5C: a simple decorator (function that wraps a function) ---
def announce(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with {args} {kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper

@announce                          # same as: add = announce(add)
def add(a, b):
    return a + b

add(2, 3)
add(a=10, b=5)
```

## Part 6: Lambda

**Concept:** `lambda parameters: expression` creates a small anonymous function. It contains **one expression** only, with no statements, and returns that expression's value automatically. Use it for short throwaway functions.

```python
# --- 6A: lambda vs def (same thing) ---
def square_def(n): return n ** 2
square_lambda = lambda n: n ** 2
print(square_def(4), square_lambda(4))

# --- 6B: multiple parameters, conditions ---
add = lambda a, b: a + b
bigger = lambda a, b: a if a > b else b
print(add(2, 3), bigger(7, 4))

# --- 6C: where lambda belongs: inline, as an argument ---
students = [("Ana", 78), ("Rafi", 91), ("Mim", 65)]
print(sorted(students, key=lambda s: s [git-scm](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup), reverse=True))
print(max(students, key=lambda s: s [git-scm](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup)))
print(sorted(["Banana", "apple", "Cherry"], key=lambda w: w.lower()))

# sort by two criteria: marks descending, then name ascending
data = [("Ana", 90), ("Zed", 90), ("Mim", 85)]
print(sorted(data, key=lambda s: (-s [git-scm](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup), s[0])))

# --- 6D: with map/filter ---
print(list(map(lambda n: n * 2, [1, 2, 3])))
print(list(filter(lambda n: n % 2 == 0, range(10))))

# --- 6E: lambda in a dict (a tiny calculator) ---
ops = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b if b != 0 else None,
}
print(ops["*"](6, 7))

# --- 6F: the late-binding trap ---
funcs = [lambda: i for i in range(3)]
print([f() for f in funcs])               # [2, 2, 2], all see the final i
funcs = [lambda i=i: i for i in range(3)]  # capture the value with a default
print([f() for f in funcs])               # [0, 1, 2]
```

**When to use which:**

| Situation | Choose |
|---|---|
| One short expression, used once as an argument | `lambda` |
| Needs a name, reuse, docstring, or multiple lines | `def` |
| Assigning a lambda to a name (`f = lambda ...`) | prefer `def` |

## Part 7: Case studies (thinking practice)

### Case 1: Flexible logger (`*args` and `**kwargs` together)

```python
def log(level, *messages, sep=" | ", **context):
    """log('ERROR', 'disk full', 'retrying', user='ana', code=507)"""
    line = f"[{level}] " + sep.join(messages)
    if context:
        details = ", ".join(f"{k}={v}" for k, v in context.items())
        line += f"  ({details})"
    print(line)

log("INFO", "started")
log("ERROR", "disk full", "retrying", user="ana", code=507)
```

**Think:** What would break if `sep` came before `*messages`?

### Case 2: One function, many behaviours (strategy pattern)

```python
def process(numbers, operation):
    return [operation(n) for n in numbers]

data = [1, 2, 3, 4]
print(process(data, lambda n: n ** 2))
print(process(data, lambda n: -n))
print(process(data, str))
print(process(data, float))
```

You wrote the loop once and changed the behaviour from outside. This is the central idea of function-as-argument.

### Case 3: Reusable filter and sort for records

```python
people = [
    {"name": "Ana",  "age": 21, "city": "Dhaka"},
    {"name": "Rafi", "age": 17, "city": "Sylhet"},
    {"name": "Mim",  "age": 25, "city": "Dhaka"},
    {"name": "Tuhin","age": 30, "city": "Khulna"},
]

def select(records, condition=None, sort_by=None, reverse=False):
    result = [r for r in records if condition is None or condition(r)]
    if sort_by:
        result = sorted(result, key=sort_by, reverse=reverse)
    return result

adults = select(people, condition=lambda p: p["age"] >= 18)
dhaka = select(people, lambda p: p["city"] == "Dhaka", sort_by=lambda p: p["age"])
oldest_first = select(people, sort_by=lambda p: p["age"], reverse=True)
print([p["name"] for p in adults])
print([p["name"] for p in dhaka])
print([p["name"] for p in oldest_first])
```

### Case 4: Menu dispatch table (replaces long if/elif)

```python
def add_contact(book):    book["new"] = "000"; print("added")
def show_contacts(book):  print(book)
def quit_app(book):       raise SystemExit

actions = {"1": add_contact, "2": show_contacts, "3": quit_app}

book = {}
while True:
    choice = input("1=add 2=show 3=quit: ").strip()
    action = actions.get(choice)
    if action is None:
        print("Invalid choice")
        continue
    action(book)
```

Adding a menu item now means adding one function and one dict entry, with no changes to the loop.

### Case 5: Memoization (a function remembering results)

```python
def memoize(func):
    cache = {}                         # enclosing state
    def wrapper(n):
        if n not in cache:
            cache[n] = func(n)
        return cache[n]
    return wrapper

@memoize
def slow_square(n):
    print(f"computing {n}")
    return n * n

print(slow_square(4))   # computes
print(slow_square(4))   # served from the cache, no "computing" line
```

### Case 6: Timing any function (decorator with `*args/**kwargs`)

```python
import time

def timed(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper

@timed
def sum_squares(n):
    return sum(i * i for i in range(n))

sum_squares(1_000_000)
```

### Case 7: Pipeline of functions

```python
def pipeline(value, *funcs):
    for f in funcs:
        value = f(value)
    return value

result = pipeline(
    "  Hello World  ",
    str.strip,
    str.lower,
    lambda s: s.replace(" ", "_"),
    lambda s: s + ".txt",
)
print(result)                  # hello_world.txt
```

### Case 8: Validation framework

```python
def validate(value, *rules):
    """Return a list of failed rule names. Empty list means valid."""
    return [rule.__name__ for rule in rules if not rule(value)]

def not_empty(s):   return len(s) > 0
def min_length(s):  return len(s) >= 8
def has_digit(s):   return any(c.isdigit() for c in s)
def has_upper(s):   return any(c.isupper() for c in s)

print(validate("abc", not_empty, min_length, has_digit, has_upper))
print(validate("Python123", not_empty, min_length, has_digit, has_upper))
```

### Case 9: Group by any rule

```python
def group_by(items, key_func):
    groups = {}
    for item in items:
        groups.setdefault(key_func(item), []).append(item)
    return groups

words = ["apple", "avocado", "banana", "blueberry", "cherry"]
print(group_by(words, lambda w: w[0]))          # by first letter
print(group_by(words, len))                     # by length
print(group_by(people, lambda p: p["city"]))    # records by city
print(group_by(range(10), lambda n: "even" if n % 2 == 0 else "odd"))
```

One function now groups anything by anything. Compare it with the repeated grouping loops from Modules 3 to 5.

### Case 10: Retry helper (preview of Module 8)

```python
import random

def retry(func, attempts=3, *args, **kwargs):
    for i in range(1, attempts + 1):
        result = func(*args, **kwargs)
        if result is not None:
            return result
        print(f"attempt {i} failed")
    return None

def flaky():
    return "ok" if random.random() > 0.6 else None

print(retry(flaky, attempts=5))
```

## Part 8: Thinking toolkit

Use these questions on every function you write.

1. **Inputs and outputs:** What goes in, and what comes out? Write the signature before the body.
2. **One job:** Can you describe it without the word "and"? If not, split it.
3. **Edge cases:** Think about an empty list, `None`, zero, a negative number, and a missing key.
4. **Where does this name come from?** Trace LEGB for every variable you read.
5. **Assignment or mutation?** Are you rebinding a name or changing a shared object?
6. **What varies?** If one part of your logic changes between uses, turn it into a function parameter.
7. **Can I name the pattern?** Filtering, mapping, grouping, accumulating, searching, and dispatching cover most programs.
8. **Predict, then run.** The gap between prediction and result shows what you misunderstand.

## Common mistakes

- Assigning to a global name inside a function without `global`. You create a new local instead, or get `UnboundLocalError`.
- Overusing `global`. Pass values in and return values out.
- Calling instead of passing: `apply(func())` vs `apply(func)`.
- Putting `*args` after `**kwargs`, which is a `SyntaxError`.
- Using a mutable default argument, a Module 6 carry-over.
- Writing a multi-line "lambda" or assigning a lambda to a name just to reuse it.
- The late-binding trap with lambdas in loops (Part 6F).
- Forgetting `return wrapper` in a decorator.
- Forgetting `return func(*args, **kwargs)` in a wrapper, so the original return value is lost.
- Shadowing a built-in such as `sum`, `list`, `max`, or `input`.

## Mini tasks (`task07.py`)

Write a docstring and 2+ `assert` checks for each.

1. **Scope detective:** Without running it, predict the output of the four puzzles in Part 1. Then run them and write one sentence explaining each.
2. `average(*numbers)`: return `0` for no arguments. Then call it with a list using `*`.
3. `build_url(base, *path_parts, **query)`: `build_url("site.com", "api", "users", page=2, sort="name")` returns `"site.com/api/users?page=2&sort=name"`.
4. **Custom sort:** Given a list of dicts (`name`, `marks`, `age`), sort by marks descending, then by name ascending, using `key=lambda`. Then write the same with a named `def` function and compare readability.
5. **Counter factory:** Write `make_counter(start=0, step=1)` using `nonlocal`. Create two counters and show their states are independent.
6. `apply_discount(prices, rule)`: `rule` is a function. Call it with a flat 10% rule, a "cheap items get 5%, expensive get 20%" rule, and a "no discount" rule.
7. **Dispatch calculator:** Rebuild your Module 6 calculator using a dict of lambdas, with no `if/elif` chain.
8. **Pipeline:** Using `pipeline()`, clean `"  ThE   quick BROWN fox "` into `"the-quick-brown-fox"`.
9. **Decorator:** Write `@count_calls`, which tracks how many times a function ran. Expose the count as `wrapper.calls`. Hint: a function can have attributes.
10. **Bonus, think hard:** Why does `[lambda: i for i in range(3)]` give all 2s? Explain it using LEGB and write the fix.
11. **Bonus, mini project:** Build a **report tool**. `report(records, *columns, sort_by=None, **filters)` prints a table with only the chosen columns. For example, `report(people, "name", "city", sort_by="age", city="Dhaka")` shows only Dhaka residents, sorted by age. Use `**filters` as equality conditions.

