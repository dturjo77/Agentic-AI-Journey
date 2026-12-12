## Part 1: String basics

**Concept:** A string is an ordered, **immutable** sequence of characters. You can index and slice it like a list, but you can't change a character in place. Every "modification" returns a new string.

```python
# --- 1A: indexing and slicing ---
s = "Python Programming"
print(s[0])          # P
print(s[-1])         # g
print(s[0:6])        # Python
print(s[7:])         # Programming
print(s[::-1])       # reversed
print(len(s))        # 18
# s[0] = "J"         # TypeError: strings are immutable

# --- 1B: immutability in action ---
s2 = s.replace("Python", "Java")   # returns a NEW string
print(s, "|", s2)                  # original unchanged

# --- 1C: operators ---
print("ab" + "cd")       # concatenation
print("ab" * 3)          # repetition: ababab
print("Py" in s)         # True
print("-" * 30)          # handy separator line
```

## Part 2: Essential string methods

```python
text = "  Hello, World!  "

# --- 2A: case and whitespace ---
print(text.strip())         # remove spaces from both ends
print(text.lstrip(), "|")   # left only
print(text.rstrip(), "|")   # right only
print("hello".upper(), "HELLO".lower())
print("hello world".title())        # Hello World
print("hello".capitalize())         # Hello
print("Hello".swapcase())           # hELLO

# --- 2B: searching ---
s = "banana"
print(s.find("an"))         # 1   (index of first match, -1 if none)
print(s.rfind("an"))        # 3   (last match)
print(s.index("na"))        # 2   (like find, but ValueError if none)
print(s.count("a"))         # 3
print(s.startswith("ba"), s.endswith("na"))

# --- 2C: replace, split, join ---
print("a-b-c".replace("-", "+"))        # a+b+c
words = "the quick brown fox".split()   # split on any whitespace
print(words)                            # ['the', 'quick', 'brown', 'fox']
print("a,b,c".split(","))               # ['a', 'b', 'c']
print("a,b,c".split(",", 1))            # ['a', 'b,c'], max one split
print("-".join(words))                  # the-quick-brown-fox
print("".join(["a", "b", "c"]))         # abc
print("line1\nline2".splitlines())       # ['line1', 'line2']

# --- 2D: checking content ---
print("123".isdigit(), "12a".isdigit())
print("abc".isalpha(), "abc1".isalnum())
print("   ".isspace(), "Hello".istitle())
print("hello".islower(), "HELLO".isupper())

# --- 2E: padding and alignment ---
print("7".zfill(3))              # 007
print("hi".center(10, "*"))      # ****hi****
print("hi".ljust(6, ".") + "|")  # hi....|
print("hi".rjust(6, ".") + "|")  # ....hi|
```

**Predict first:** What does `"a b  c".split(" ")` give compared with `"a b  c".split()`? Run both and note the difference with double spaces.

## Part 3: Formatting

```python
name, score, price = "Ana", 87.456, 1234567.891

# f-strings (preferred)
print(f"{name} scored {score}")
print(f"{score:.1f}")            # 87.5   (1 decimal)
print(f"{price:,.2f}")           # 1,234,567.89   (thousands separator)
print(f"{name:>10}|{name:<10}|{name:^10}|")   # right, left, center
print(f"{5:03d}")                # 005
print(f"{0.256:.1%}")            # 25.6%
print(f"{name!r}")               # 'Ana' (repr form, great for debugging)
print(f"{2 + 3 = }")             # 2 + 3 = 5  (self-documenting, 3.8+)

# older styles you'll meet in other people's code
print("Hi %s, you are %d" % ("Ana", 21))
print("Hi {}, you are {}".format("Ana", 21))
```

## Part 4: Escape characters, raw and multi-line strings

```python
print("Tab\tseparated")
print("Line1\nLine2")
print("She said \"hi\"")
print('It\'s fine')
print("C:\\Users\\Ana")          # backslash must be doubled...
print(r"C:\Users\Ana")           # ...or use a raw string (r"")

poem = """Roses are red,
Violets are blue."""            # triple quotes keep line breaks
print(poem)
```

## Part 5: Looping over strings and character work

```python
word = "Hello World"

vowels = 0
for ch in word.lower():
    if ch in "aeiou":
        vowels += 1
print("Vowels:", vowels)

# ord() and chr(): characters <-> numbers
print(ord("A"), chr(66))         # 65 B

# Caesar cipher (shift by 3)
def caesar(text, shift):
    result = ""
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            result += chr((ord(ch) - base + shift) % 26 + base)
        else:
            result += ch          # keep spaces/punctuation
    return result

secret = caesar("Hello, World!", 3)
print(secret)                     # Khoor, Zruog!
print(caesar(secret, -3))         # back to original
```

Building strings with `+=` inside big loops is slow. For large data, collect pieces in a list and `"".join()` them at the end.

## Part 6: String case studies

### Case 1: Palindrome checker (clean, then compare)

```python
def is_palindrome(text):
    # keep only letters/digits, lowercase everything
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]

print(is_palindrome("A man, a plan, a canal: Panama"))   # True
print(is_palindrome("Python"))                           # False
```

### Case 2: Parsing a CSV line

```python
line = "  Ana , 21 , Dhaka ,  87.5 "
parts = [p.strip() for p in line.split(",")]
name, age, city, mark = parts
record = {"name": name, "age": int(age), "city": city, "mark": float(mark)}
print(record)
```

### Case 3: Email validator (basic rules)

```python
def check_email(email):
    email = email.strip().lower()
    if email.count("@") != 1:
        return False
    user, domain = email.split("@")
    if not user or "." not in domain:
        return False
    if domain.startswith(".") or domain.endswith("."):
        return False
    return True

for e in ["ana@x.com", "ana@@x.com", "ana@xcom", " Rafi@Mail.COM "]:
    print(repr(e), check_email(e))
```

### Case 4: Word frequency from a paragraph

```python
text = """Python is fun. Python is powerful, and Python is popular!"""
cleaned = text.lower()
for p in ".,!?":
    cleaned = cleaned.replace(p, "")   # strip punctuation
freq = {}
for w in cleaned.split():
    freq[w] = freq.get(w, 0) + 1
for w, c in sorted(freq.items(), key=lambda kv: kv [git-scm](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup), reverse=True):
    print(f"{w:<10}{c}")
```

### Case 5: Username generator and name formatter

```python
full_name = "  rafiqul   ISLAM  "
parts = full_name.split()                   # handles messy spacing
pretty = " ".join(p.capitalize() for p in parts)
username = (parts[0][0] + parts[-1]).lower()
print(pretty, username)                     # Rafiqul Islam rislam
```

### Case 6: Text report with alignment

```python
items = [("Pen", 5, 10.0), ("Notebook", 2, 60.5), ("Bag", 1, 800.0)]
print(f"{'Item':<10}{'Qty':>5}{'Price':>10}")
print("-" * 25)
for name, qty, price in items:
    print(f"{name:<10}{qty:>5}{price:>10.2f}")
```

### Case 7: Password strength

```python
def strength(pw):
    score = 0
    if len(pw) >= 8:                        score += 1
    if any(c.isupper() for c in pw):        score += 1
    if any(c.islower() for c in pw):        score += 1
    if any(c.isdigit() for c in pw):        score += 1
    if any(not c.isalnum() for c in pw):    score += 1
    return ["Very weak", "Weak", "Fair", "Good", "Strong", "Excellent"][score]

print(strength("abc"), strength("Py@thon123"))
```

## Part 7: Nesting basics

**Concept:** Collections can hold other collections. JSON data is almost always nested.

| JSON | Python |
|---|---|
| object `{}` | `dict` |
| array `[]` | `list` |
| string | `str` |
| number | `int` / `float` |
| true / false | `True` / `False` |
| null | `None` |

You read nested data by chaining accesses, one level at a time.

```python
# --- 7A: dict of lists ---
courses = {
    "Ana":  ["Python", "SQL"],
    "Rafi": ["Python", "Git", "Linux"],
}
print(courses["Rafi"] [git-scm](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup))         # Git
courses["Ana"].append("Git")
for student, subjects in courses.items():
    print(student, "->", ", ".join(subjects))

# --- 7B: list of dicts (the most common JSON shape) ---
students = [
    {"id": 1, "name": "Ana",  "marks": 78},
    {"id": 2, "name": "Rafi", "marks": 91},
    {"id": 3, "name": "Mim",  "marks": 65},
]
print(students [git-scm](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup)["name"])        # Rafi
students.append({"id": 4, "name": "Tuhin", "marks": 88})
for s in students:
    print(s["id"], s["name"], s["marks"])

# --- 7C: dict of dicts ---
users = {
    "ana":  {"age": 21, "city": "Dhaka"},
    "rafi": {"age": 23, "city": "Sylhet"},
}
users["ana"]["age"] += 1
print(users["rafi"]["city"])

# --- 7D: deep nesting (typical API response) ---
company = {
    "name": "TechBD",
    "address": {"city": "Dhaka", "geo": {"lat": 23.8, "lon": 90.4}},
    "employees": [
        {"name": "Ana", "skills": ["Python", "SQL"], "contact": {"email": "ana@x.com"}},
        {"name": "Rafi", "skills": ["Git"], "contact": {}},
    ],
}
print(company["address"]["geo"]["lat"])             # 23.8
print(company["employees"][0]["skills"] [git-scm](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup))         # SQL
print(company["employees"][0]["contact"]["email"])  # ana@x.com
```

**Reading tip:** Read a chain like `company["employees"][0]["skills"] [git-scm](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup)` left to right: company, then the employees list, then item 0, then its skills list, then item 1.

## Part 8: Safe access

**Problem:** Real data is messy. Keys go missing, values are `None`, and lists are empty. Direct access then crashes with `KeyError`, `IndexError`, or `TypeError`.

```python
rafi = company["employees"] [git-scm](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup)

# print(rafi["contact"]["email"])    # KeyError: 'email'

# --- 8A: .get() with a default ---
print(rafi["contact"].get("email", "no email"))

# --- 8B: chained .get() for deep paths ---
lat = company.get("address", {}).get("geo", {}).get("lat")
print(lat)
zip_code = company.get("address", {}).get("zip", "unknown")
print(zip_code)

# --- 8C: the None trap ---
data = {"contact": None}
# data.get("contact", {}).get("email")  -> AttributeError! key exists but is None
safe = (data.get("contact") or {}).get("email")   # "or {}" handles None too
print(safe)

# --- 8D: safe list access ---
items = []
first = items[0] if items else None               # avoid IndexError
print(first)

# --- 8E: membership check before access ---
if "address" in company and "geo" in company["address"]:
    print(company["address"]["geo"])

# --- 8F: reusable helper for any depth ---
def dig(data, *path, default=None):
    """Walk through nested dicts/lists. Return default if anything is missing."""
    current = data
    for step in path:
        try:
            current = current[step]
        except (KeyError, IndexError, TypeError):
            return default
    return current

print(dig(company, "employees", 0, "skills", 1))              # SQL
print(dig(company, "employees", 1, "contact", "email"))       # None
print(dig(company, "employees", 9, "name", default="n/a"))    # n/a
```

You'll learn `try/except` properly in Module 8, so for now just see that the helper never crashes.

## Part 9: Modifying nested data and copies

```python
import copy

original = {"name": "Ana", "skills": ["Python"]}

shallow = original.copy()
shallow["skills"].append("SQL")
print(original["skills"])       # ['Python', 'SQL'], shared inner list!

deep = copy.deepcopy(original)
deep["skills"].append("Git")
print(original["skills"])       # unchanged, deep copy is independent

# Adding keys at depth: make sure the parent exists first
profile = {}
profile.setdefault("address", {})["city"] = "Dhaka"
print(profile)
```

## Part 10: Nesting case studies

### Case 1: Query a list of dicts

```python
students = [
    {"id": 1, "name": "Ana",   "dept": "CSE", "marks": 78},
    {"id": 2, "name": "Rafi",  "dept": "EEE", "marks": 91},
    {"id": 3, "name": "Mim",   "dept": "CSE", "marks": 65},
    {"id": 4, "name": "Tuhin", "dept": "EEE", "marks": 88},
]

# filter
passed = []
for s in students:
    if s["marks"] >= 70:
        passed.append(s)
print([s["name"] for s in passed])

# find one by id
target = None
for s in students:
    if s["id"] == 3:
        target = s
        break
print(target)

# sort by marks, descending
ranked = sorted(students, key=lambda s: s["marks"], reverse=True)
print([s["name"] for s in ranked])

# max
best = max(students, key=lambda s: s["marks"])
print(best["name"])
```

### Case 2: Group list of dicts into dict of lists

```python
by_dept = {}
for s in students:
    by_dept.setdefault(s["dept"], []).append(s["name"])
print(by_dept)                  # {'CSE': ['Ana', 'Mim'], 'EEE': ['Rafi', 'Tuhin']}

# average per group
for dept, group in by_dept.items():
    marks = [s["marks"] for s in students if s["dept"] == dept]
    print(dept, sum(marks) / len(marks))
```

### Case 3: Flatten nested data

```python
orders = [
    {"customer": "Ana",  "items": [{"name": "Pen", "price": 10}, {"name": "Bag", "price": 800}]},
    {"customer": "Rafi", "items": [{"name": "Book", "price": 60}]},
]

flat = []
for order in orders:
    for item in order["items"]:
        flat.append({"customer": order["customer"], **item})   # ** merges dicts
for row in flat:
    print(row)

totals = {o["customer"]: sum(i["price"] for i in o["items"]) for o in orders}
print(totals)                   # {'Ana': 810, 'Rafi': 60}
```

### Case 4: Index a list by key (fast lookup)

```python
by_id = {s["id"]: s for s in students}
print(by_id [docs.github](https://docs.github.com/enterprise/11.10.340/user/articles/adding-an-existing-project-to-github-using-the-command-line)["name"])         # Rafi, with no loop needed
```

### Case 5: Messy API response with safe access

```python
response = {
    "status": "ok",
    "data": {
        "users": [
            {"name": "Ana", "profile": {"age": 21, "tags": ["a", "b"]}},
            {"name": "Rafi", "profile": None},
            {"name": "Mim"},
        ]
    },
}

for user in response.get("data", {}).get("users", []):
    profile = user.get("profile") or {}
    age = profile.get("age", "unknown")
    tags = profile.get("tags", [])
    print(f"{user['name']:<6} age={age} tags={len(tags)}")
```

### Case 6: Walk any nested structure (recursion preview)

```python
def count_leaves(data):
    if isinstance(data, dict):
        return sum(count_leaves(v) for v in data.values())
    if isinstance(data, list):
        return sum(count_leaves(v) for v in data)
    return 1                    # a plain value counts as one leaf

print(count_leaves(company))
```

### Case 7: Text to nested data (strings + nesting together)

```python
raw = """Ana:Python,SQL
Rafi:Git,Linux,Python
Mim:SQL"""

skills = {}
for line in raw.splitlines():
    name, items = line.split(":")
    skills[name] = [x.strip() for x in items.split(",")]
print(skills)

# reverse: who knows each skill?
who = {}
for name, lst in skills.items():
    for skill in lst:
        who.setdefault(skill, []).append(name)
print(who)
```

### Case 8: Pretty-print nested data

```python
import pprint
pprint.pprint(company, width=60)

# Preview of Module 10: JSON text with indentation
import json
print(json.dumps(company, indent=2))
```

### Case 9: Gradebook summary (list of dicts with nested lists)

```python
gradebook = [
    {"name": "Ana",  "scores": [78, 85, 90]},
    {"name": "Rafi", "scores": [91, 88, 95]},
    {"name": "Mim",  "scores": []},          # edge case: empty list
]
for g in gradebook:
    scores = g["scores"]
    avg = sum(scores) / len(scores) if scores else 0   # avoid ZeroDivisionError
    print(f"{g['name']:<6} avg={avg:.1f} best={max(scores, default='-')}")
```

## Common mistakes

- Trying to change a string in place (`s[0] = "x"`) raises `TypeError`. Build a new string instead.
- Forgetting to reassign: `s.strip()` alone does nothing useful, so write `s = s.strip()`.
- `split(" ")` vs `split()`. The second handles repeated whitespace.
- `.get("a", {})` still fails when the key exists with value `None`. Use `(x.get("a") or {})`.
- A shallow copy shares inner lists and dicts. Use `copy.deepcopy`.
- Using `find()` and then treating `-1` as a valid index.
- Dividing by `len(list)` when the list is empty.
- Comparing `"10" < "9"`, which is True for strings. Convert to `int` first.

## Mini tasks (`task04.py`)

1. **Text cleaner:** Take messy input like `"   hELLo   wORLD   from   pYTHON  "`. Output `"Hello World From Python"`.
2. **Acronym maker:** `"portable network graphics"` becomes `"PNG"`.
3. **Count letters:** For a sentence, build a dict of letter frequencies (ignore spaces and case) and print the 3 most common.
4. **Log parser:** For each line like `"2026-12-11 ERROR Disk full"`, extract the date, level, and message into a list of dicts. Then count how many of each level there are.
5. **Student nested data:** Build a `list` of 4 student dicts, each with a `name`, `dept`, and `scores` list. Print each student's average, the top student, and a dict that groups names by dept.
6. **Safe access challenge:** Given a list of user dicts where some are missing `address`, some have `address: None`, and some lack `city`, print every user's city or `"Unknown"` without a single crash.
7. **Bonus, flatten and total:** Use the `orders` data from Case 3 and print a formatted receipt per customer, with aligned columns and a total.
8. **Bonus, anagram groups:** Group `["listen", "silent", "enlist", "google", "gogole", "cat", "act"]` into lists of anagrams (hint: use `"".join(sorted(word))` as the dict key).

