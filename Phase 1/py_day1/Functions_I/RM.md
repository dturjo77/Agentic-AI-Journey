## Why it matters

Without functions you copy-paste the same logic everywhere, and then fix the same bug in ten places. A function gives a block of logic a name, so you can reuse it, test it, and understand it in isolation. Almost everything after this module depends on it:

- Module 7 deepens functions with scope, `*args`, and passing functions as arguments.
- Module 8 wraps risky function calls in `try/except`.
- Modules 11 and 12 turn functions into methods inside classes.
- The capstone is a set of small functions working together.

## Part 1: Defining and calling a function

**Concept:** `def name(parameters):` defines a function. The indented body runs only when you **call** it with `name(arguments)`. A *parameter* is the variable in the definition and an *argument* is the actual value you pass in.

```python
# --- 1A: simplest function: no input, no output value ---
def greet():
    print("Hello from a function!")

greet()          # the call; nothing runs until you do this
greet()          # reuse it as many times as you want

# --- 1B: one parameter ---
def greet_person(name):          # 'name' is a parameter
    print(f"Hello, {name}!")

greet_person("Ana")              # "Ana" is an argument
greet_person("Rafi")

# --- 1C: defining is not calling ---
def never_called():
    print("You will not see this")
# Nothing prints, because we never called it.

# --- 1D: a function must be defined BEFORE the line that calls it runs ---
# say_bye()          # NameError if called here, before the def below
def say_bye():
    print("Bye")
say_bye()            # fine
```

**Naming rules:** Use `snake_case` (`calculate_total`), start with a verb (`get_`, `calc_`, `is_`, `print_`), and avoid names that clash with built-ins (`list`, `sum`, `max`, `str`).

## Part 2: `return` vs `print`

**Concept:** `print` shows something to a human. `return` hands a value **back to the caller** so the program can use it. A function without `return` gives back `None`. `return` also exits the function immediately.

```python
# --- 2A: print vs return ---
def add_print(a, b):
    print(a + b)             # shows it, but gives nothing back

def add_return(a, b):
    return a + b             # hands the value back

x = add_print(2, 3)          # prints 5
print(x)                     # None!  nothing was returned

y = add_return(2, 3)         # nothing printed
print(y)                     # 5
print(add_return(2, 3) * 10) # 50, you can use the result further

# --- 2B: return exits immediately ---
def first_negative(nums):
    for n in nums:
        if n < 0:
            return n         # leaves the function right here
    return None              # reached only if no negative was found

print(first_negative([4, 7, -2, 9]))   # -2
print(first_negative([1, 2, 3]))       # None

# --- 2C: return multiple values (actually a tuple) ---
def min_max(values):
    return min(values), max(values)

low, high = min_max([4, 9, 1, 7])      # unpacking, Module 3
print(low, high)
result = min_max([4, 9, 1, 7])
print(result, type(result))            # (1, 9) <class 'tuple'>

# --- 2D: return a list or a dict ---
def split_even_odd(nums):
    evens = [n for n in nums if n % 2 == 0]
    odds = [n for n in nums if n % 2 != 0]
    return {"even": evens, "odd": odds}

print(split_even_odd([1, 2, 3, 4, 5]))
```

**Predict first:** What does `print(print("hi"))` display? Why?

## Part 3: Positional arguments

**Concept:** Positional arguments are matched to parameters **by position**, so order matters. The number of arguments must match, otherwise you get a `TypeError`.

```python
def describe_pet(animal, name):
    print(f"{name} is a {animal}.")

describe_pet("dog", "Rex")     # Rex is a dog.
describe_pet("Rex", "dog")     # dog is a Rex.   (wrong order, no error!)

# describe_pet("dog")                  # TypeError: missing 1 required argument
# describe_pet("dog", "Rex", "extra")  # TypeError: takes 2 but 3 were given
```

Python can't detect a swapped order of two strings. Keyword arguments protect you from this.

## Part 4: Keyword arguments

**Concept:** You pass `parameter=value`. Order no longer matters, and the call becomes self-documenting.

```python
def create_user(name, age, city):
    return {"name": name, "age": age, "city": city}

# positional
print(create_user("Ana", 21, "Dhaka"))

# keyword: any order, much clearer
print(create_user(city="Sylhet", name="Rafi", age=23))

# mixed: positional FIRST, then keyword
print(create_user("Mim", age=20, city="Khulna"))

# create_user(name="Ana", 21, "Dhaka")   # SyntaxError: positional after keyword
# create_user("Ana", name="Rafi", age=1, city="x")  # TypeError: multiple values for 'name'
```

## Part 5: Default arguments

**Concept:** A parameter can have a default value. The caller can omit it. Parameters with defaults must come **after** those without.

```python
# --- 5A: basic defaults ---
def power(base, exponent=2):
    return base ** exponent

print(power(5))        # 25  (default exponent)
print(power(5, 3))     # 125
print(power(2, exponent=10))

# --- 5B: practical defaults ---
def greet(name, greeting="Hello", punctuation="!"):
    return f"{greeting}, {name}{punctuation}"

print(greet("Ana"))
print(greet("Ana", "Hi"))
print(greet("Ana", punctuation="?"))            # skip the middle one
print(greet("Ana", greeting="Welcome", punctuation="."))

# def bad(a=1, b):   # SyntaxError: non-default argument follows default argument

# --- 5C: the mutable default trap (famous bug!) ---
def add_task_bad(task, tasks=[]):     # the list is created ONCE, at definition time
    tasks.append(task)
    return tasks

print(add_task_bad("a"))    # ['a']
print(add_task_bad("b"))    # ['a', 'b']   surprise! it remembered

# Fix: use None as the default and create the list inside
def add_task(task, tasks=None):
    if tasks is None:
        tasks = []
    tasks.append(task)
    return tasks

print(add_task("a"))        # ['a']
print(add_task("b"))        # ['b']
```

Never use a list, dict, or set as a default value. Use `None` and create the object inside the function.

## Part 6: Docstrings, type hints, and good style

```python
def calculate_discount(price: float, percent: float = 10) -> float:
    """Return the price after applying a percentage discount.

    price   -- original price (>= 0)
    percent -- discount percentage, default 10
    """
    return price - price * percent / 100

print(calculate_discount(1000))
print(calculate_discount(1000, 25))
help(calculate_discount)                     # shows the docstring
print(calculate_discount.__doc__)
```

Type hints (`price: float`, `-> float`) are documentation only. Python doesn't enforce them. A docstring is the triple-quoted string right under the `def`. Write one for every function you'd be embarrassed to explain later.

## Part 7: Functions calling functions

**Concept:** Real programs are small functions combined. Each function does **one job**.

```python
def get_average(scores):
    return sum(scores) / len(scores) if scores else 0

def get_grade(avg):
    if avg >= 80: return "A"
    if avg >= 60: return "B"
    if avg >= 40: return "C"
    return "F"

def make_report(name, scores):
    avg = get_average(scores)               # calls another function
    return f"{name}: avg={avg:.1f}, grade={get_grade(avg)}"

print(make_report("Ana", [78, 85, 90]))
print(make_report("Mim", []))               # edge case handled
```

## Part 8: Case studies

### Case 1: Temperature converter (return + default arguments)

```python
def convert_temp(value, to="C"):
    """Convert between Celsius and Fahrenheit. to='C' or 'F'."""
    if to == "C":
        return (value - 32) * 5 / 9
    elif to == "F":
        return value * 9 / 5 + 32
    return None                              # unknown unit

print(round(convert_temp(98.6), 1))          # 37.0
print(convert_temp(100, to="F"))             # 212.0
print(convert_temp(10, to="K"))              # None
```

### Case 2: Validation functions that return booleans

```python
def is_even(n):
    return n % 2 == 0                        # returns True/False directly

def is_valid_age(age):
    return isinstance(age, int) and 0 < age < 120

def is_strong_password(pw):
    return len(pw) >= 8 and any(c.isdigit() for c in pw) and any(c.isupper() for c in pw)

print(is_even(10), is_valid_age(-5), is_strong_password("Py12345678"))

# Functions named is_/has_ that return bool read very naturally in conditions:
if is_valid_age(25):
    print("Age OK")
```

### Case 3: Reusable input helper (while + return)

```python
def ask_int(prompt, low=0, high=100):
    """Keep asking until the user enters an integer between low and high."""
    while True:
        text = input(prompt).strip()
        if not text.isdigit():
            print("Please enter a whole number.")
            continue
        value = int(text)
        if low <= value <= high:
            return value                     # return exits the loop AND the function
        print(f"Enter a number between {low} and {high}.")

age = ask_int("Age: ", 1, 120)
print("Accepted", age)
```

### Case 4: Text utilities

```python
def clean_name(raw):
    """'  rafiqul   ISLAM ' -> 'Rafiqul Islam'"""
    return " ".join(p.capitalize() for p in raw.split())

def count_vowels(text):
    return sum(1 for ch in text.lower() if ch in "aeiou")

def is_palindrome(text):
    cleaned = "".join(c.lower() for c in text if c.isalnum())
    return cleaned == cleaned[::-1]

def make_username(full_name):
    parts = clean_name(full_name).split()
    return (parts[0][0] + parts[-1]).lower()

print(clean_name("  rafiqul   ISLAM "))
print(count_vowels("Programming"))
print(is_palindrome("Was it a car or a cat I saw?"))
print(make_username("  sudipta   TURJA "))
```

### Case 5: Statistics function returning a dict

```python
def describe(numbers):
    """Return summary stats for a list of numbers."""
    if not numbers:
        return {"count": 0, "sum": 0, "mean": None, "min": None, "max": None}
    return {
        "count": len(numbers),
        "sum": sum(numbers),
        "mean": round(sum(numbers) / len(numbers), 2),
        "min": min(numbers),
        "max": max(numbers),
    }

print(describe([12, 5, 8, 21, 5]))
print(describe([]))
stats = describe([4, 8, 15])
print(stats["mean"])
```

### Case 6: Working with nested data (Module 4 meets functions)

```python
students = [
    {"id": 1, "name": "Ana",  "dept": "CSE", "marks": 78},
    {"id": 2, "name": "Rafi", "dept": "EEE", "marks": 91},
    {"id": 3, "name": "Mim",  "dept": "CSE", "marks": 65},
]

def find_by_id(students, student_id):
    for s in students:
        if s["id"] == student_id:
            return s
    return None                              # explicit "not found"

def top_student(students):
    return max(students, key=lambda s: s["marks"]) if students else None

def names_in_dept(students, dept):
    return [s["name"] for s in students if s["dept"] == dept]

def average_marks(students, dept=None):
    chosen = [s["marks"] for s in students if dept is None or s["dept"] == dept]
    return sum(chosen) / len(chosen) if chosen else 0

print(find_by_id(students, 2))
print(find_by_id(students, 99))
print(top_student(students)["name"])
print(names_in_dept(students, "CSE"))
print(average_marks(students), average_marks(students, dept="CSE"))
```

### Case 7: Mutable arguments (functions can change your data)

```python
def add_bonus_in_place(scores, bonus):
    """Modifies the ORIGINAL list. Returns None."""
    for i in range(len(scores)):
        scores[i] += bonus

def with_bonus(scores, bonus):
    """Returns a NEW list. Original untouched."""
    return [s + bonus for s in scores]

marks = [50, 60, 70]
new_marks = with_bonus(marks, 5)
print(marks, new_marks)      # [50, 60, 70] [55, 65, 75]

add_bonus_in_place(marks, 5)
print(marks)                 # [55, 65, 75]  the original changed
```

Lists and dicts are passed by reference, so a function can change the caller's data. Numbers and strings are immutable, so they can't be changed that way. Prefer returning a new value unless in-place is clearly intended and named that way (like `list.sort()`).

### Case 8: Shopping cart with small functions

```python
def add_item(cart, name, price, qty=1):
    cart.append({"name": name, "price": price, "qty": qty})

def cart_total(cart, discount_percent=0):
    subtotal = sum(i["price"] * i["qty"] for i in cart)
    return subtotal * (1 - discount_percent / 100)

def print_receipt(cart, discount_percent=0):
    print(f"{'Item':<10}{'Qty':>4}{'Total':>10}")
    for i in cart:
        print(f"{i['name']:<10}{i['qty']:>4}{i['price'] * i['qty']:>10.2f}")
    print(f"{'TOTAL':<14}{cart_total(cart, discount_percent):>10.2f}")

cart = []
add_item(cart, "Pen", 10, 5)
add_item(cart, "Bag", 800)
print_receipt(cart, discount_percent=10)
```

### Case 9: Number functions

```python
def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False                     # early return
    return True

def primes_upto(limit):
    return [n for n in range(2, limit + 1) if is_prime(n)]

def factorial(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

def fibonacci(count):
    seq, a, b = [], 0, 1
    for _ in range(count):
        seq.append(a)
        a, b = b, a + b
    return seq

print(primes_upto(30))
print(factorial(5), fibonacci(10))
```

### Case 10: Simple calculator with a menu (everything together)

```python
def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b):
    if b == 0:
        return None                          # signal "cannot divide"
    return a / b

def calculate(a, op, b):
    if op == "+": return add(a, b)
    if op == "-": return subtract(a, b)
    if op == "*": return multiply(a, b)
    if op == "/": return divide(a, b)
    return None

def main():
    while True:
        text = input("Calc (e.g. 6 * 7, or q): ").strip()
        if text == "q":
            break
        parts = text.split()
        if len(parts) != 3:
            print("Format: number operator number")
            continue
        a, op, b = parts
        result = calculate(float(a), op, float(b))
        print("Result:", result if result is not None else "invalid")

main()
```

## Part 9: Pure functions and the `main()` pattern

```python
# A pure function: same input -> same output, no side effects. Easy to test.
def square(n):
    return n * n

# Check your functions with simple assertions
assert square(4) == 16
assert is_prime(7) is True
assert is_prime(1) is False
assert clean_name(" ana  RAHMAN ") == "Ana Rahman"
print("All checks passed")

# Standard script layout
def main():
    print("Program running")

if __name__ == "__main__":     # runs main() only when this file is executed directly,
    main()                     # not when it's imported by another file
```

## Common mistakes

- **Forgetting `return`**: the function gives back `None`, so later math fails with `TypeError`.
- **Printing instead of returning**: you can't reuse the result.
- **Forgetting the parentheses**: `greet` is the function object and `greet()` calls it.
- **Mutable default arguments** (`def f(x, items=[])`).
- **Positional argument after keyword argument**: it raises `SyntaxError`.
- **Wrong argument count**: it raises `TypeError`.
- **Unreachable code after `return`**: those lines never run.
- **Doing too much in one function**: split it, so each function has one clear job.
- **Reassigning a parameter and expecting the caller's variable to change**: `x = x + 1` inside a function doesn't affect the caller's number.
- **Returning inside a loop by accident**: `return` on the first pass exits the whole function.

## Mini tasks (`task06.py`)

For each one, add a docstring and at least two `assert` checks.

1. `area_rectangle(width, height=None)`: if `height` is missing, treat it as a square.
2. `bmi(weight, height)`: return a tuple `(value, category)`. Reuse your Module 1 logic.
3. `count_words(text)`: return a dict of word frequencies (ignore case and punctuation).
4. `is_leap_year(year)`: return `True` or `False`. A year is a leap year if it's divisible by 4, except century years, which must be divisible by 400.
5. `clean_list(items, remove_duplicates=True, sort=False)`: strip strings, drop empties, and optionally deduplicate (keeping order) and sort.
6. `average_by_dept(students)`: take a list of student dicts and return `{dept: average}`. Handle an empty list.
7. `safe_divide(a, b, default=None)`: return `default` instead of crashing on a zero divisor.
8. **Mini project, Grade Book:** write `add_student`, `find_student`, `class_average`, `top_student`, and `print_report`. Store students as a list of dicts and keep `main()` as a simple menu.
9. **Bonus:** Explain in a comment why `def f(x, items=[])` is dangerous, then demonstrate and fix it.
10. **Bonus:** Write `apply_discount(prices, percent)` twice, once changing the list in place and once returning a new list. Show the difference with a before and after print.

