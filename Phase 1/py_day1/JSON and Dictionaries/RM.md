# Module 10: JSON and Dictionaries (about 60 min)

**Files:** create `m10_json.py` and `task10.py`. Run everything from the same folder, so the `.json` files land beside your code.

This module reads and writes files, and Module 9 (File I/O) is where that is taught in depth. You can still start now. The next section gives the only file basics you need, and you can do Module 9 afterwards.

## Why it matters

JSON is the standard text format for exchanging data. Web APIs, config files, and app data all use it. It maps almost one-to-one onto the Python dicts and lists you already know from Modules 3 and 4. Once you can load, change, and save JSON, you can make a program remember its data between runs. The capstone does exactly that.

## Part 0: Minimal file primer

```python
# 'with' opens the file and closes it automatically, even if an error happens
with open("hello.txt", "w", encoding="utf-8") as f:   # "w" = write (overwrites)
    f.write("Hello file\n")

with open("hello.txt", "r", encoding="utf-8") as f:   # "r" = read
    print(f.read())
```

Always pass `encoding="utf-8"`. It prevents garbled text, especially for Bangla characters, and avoids Windows default-encoding surprises.

## Part 1: JSON vs Python

**Concept:** JSON is **text** that follows strict rules. A Python dict is an **object in memory**. The `json` module converts between them.

| JSON | Python |
|---|---|
| `{ }` object | `dict` |
| `[ ]` array | `list` |
| `"text"` | `str` |
| `12`, `3.5` | `int`, `float` |
| `true` / `false` | `True` / `False` |
| `null` | `None` |

JSON rules that differ from Python:

- Keys must be **double-quoted strings**.
- Strings use **double quotes** only.
- No trailing commas and no comments.
- `true`, `false`, and `null` are lowercase.
- There's no tuple, set, or datetime type.

```json
{
  "name": "Ana",
  "age": 21,
  "active": true,
  "skills": ["Python", "SQL"],
  "address": {"city": "Dhaka", "zip": null}
}
```

## Part 2: The four functions

The trick is the trailing **s**. `s` stands for **string**.

| Function | Direction | Works with |
|---|---|---|
| `json.dumps(obj)` | Python to JSON text | a string |
| `json.loads(text)` | JSON text to Python | a string |
| `json.dump(obj, f)` | Python to JSON text | a file |
| `json.load(f)` | JSON text to Python | a file |

```python
import json

student = {
    "name": "Ana",
    "age": 21,
    "active": True,
    "skills": ["Python", "SQL"],
    "address": {"city": "Dhaka", "zip": None},
}

# --- 2A: dumps: Python -> JSON string ---
text = json.dumps(student)
print(text)                    # one line; True became true, None became null
print(type(text))              # <class 'str'>

# --- 2B: loads: JSON string -> Python ---
back = json.loads(text)
print(back["skills"][0])       # Python
print(type(back))              # <class 'dict'>
print(back == student)         # True: a perfect round trip

# --- 2C: pretty printing ---
print(json.dumps(student, indent=2))
print(json.dumps(student, indent=2, sort_keys=True))   # alphabetical keys

# --- 2D: compact form (smaller, for sending over a network) ---
print(json.dumps(student, separators=(",", ":")))

# --- 2E: file versions: dump/load ---
with open("student.json", "w", encoding="utf-8") as f:
    json.dump(student, f, indent=2)           # write

with open("student.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)                     # read
print(loaded["address"]["city"])
```

Open `student.json` in your editor and look at it. Seeing the real file makes the idea concrete.

**Think first:** What does `json.dumps("hello")` return? What about `json.dumps(None)` and `json.dumps(True)`? Predict, then run them. Notice that JSON text can be a bare value, not just an object.

## Part 3: What changes in the round trip

Some Python values don't survive `dumps` then `loads` unchanged. Knowing these surprises prevents quiet bugs.

```python
data = {
    "tuple": (1, 2, 3),
    "int_key": {1: "one", 2: "two"},
    "none": None,
    "bool": True,
}
back = json.loads(json.dumps(data))
print(back)
# tuple became a list:       [1, 2, 3]
# int keys became strings:   {"1": "one", "2": "two"}
print(back["int_key"] [git-scm](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup) if 1 in back["int_key"] else "key 1 not found")   # not found!
print(back["int_key"]["1"])                                               # "one"
```

| Python value | After JSON round trip |
|---|---|
| tuple | list |
| dict with int keys | keys become strings |
| set | **TypeError**, can't serialise |
| datetime, Decimal, custom object | **TypeError**, can't serialise |
| `float("nan")` | writes `NaN`, which isn't strict JSON |

```python
# --- 3A: handling unsupported types ---
from datetime import datetime

record = {"name": "Ana", "joined": datetime(2026, 12, 16, 9, 30), "tags": {"a", "b"}}
# json.dumps(record)   # TypeError: Object of type datetime is not JSON serializable

def to_json_safe(obj):
    """Called by json only for objects it doesn't know how to write."""
    if isinstance(obj, datetime):
        return obj.isoformat()          # "2026-12-16T09:30:00"
    if isinstance(obj, set):
        return sorted(obj)              # a set becomes a sorted list
    raise TypeError(f"Cannot serialise {type(obj).__name__}")

print(json.dumps(record, default=to_json_safe, indent=2))

# --- 3B: non-English text (Bangla!) ---
person = {"name": "সুদীপ্ত", "city": "ঢাকা"}
print(json.dumps(person))                          # escaped: \u09b8...
print(json.dumps(person, ensure_ascii=False))      # readable Bangla

with open("person.json", "w", encoding="utf-8") as f:
    json.dump(person, f, ensure_ascii=False, indent=2)
```

## Part 4: Errors you'll meet

```python
# --- 4A: invalid JSON text ---
bad_texts = [
    "{'name': 'Ana'}",         # single quotes
    '{"name": "Ana",}',        # trailing comma
    '{"name": Ana}',           # unquoted value
    "",                        # empty
    "{ not json }",
]
for t in bad_texts:
    try:
        json.loads(t)
    except json.JSONDecodeError as e:
        print(f"{t!r:25} -> {e.msg} (line {e.lineno}, col {e.colno})")

# --- 4B: file problems ---
def load_json(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"{path} not found")
    except json.JSONDecodeError as e:
        print(f"{path} is not valid JSON: {e}")
    return None

print(load_json("missing.json"))
```

`JSONDecodeError` is a subclass of `ValueError`. Catching `ValueError` also catches it. The error gives you the exact line and column of the problem, so read it like a traceback (Module 8).

**Common JSON mistakes:** single quotes, trailing commas, comments, an unquoted key, and writing Python `True` by hand in a JSON file.

## Part 5: Load, modify, save: the central pattern

Almost every JSON program follows this cycle:

1. **Load** the file into a dict or list.
2. **Modify** it in memory.
3. **Save** it back.

```python
import json
from pathlib import Path

# A robust pair of helpers you'll reuse in the capstone
def load_data(path, default=None):
    """Return the data in 'path', or 'default' if the file is missing or empty."""
    p = Path(path)
    if not p.exists():
        return default
    try:
        with p.open("r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print(f"Warning: {path} is corrupted, using default")
        return default

def save_data(path, data):
    """Write 'data' safely: write a temp file first, then replace the real one."""
    p = Path(path)
    tmp = p.with_suffix(".tmp")
    with tmp.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    tmp.replace(p)                      # swap in one step; the old file is never left half-written

# Using them
students = load_data("students.json", default=[])
students.append({"id": len(students) + 1, "name": "Ana", "marks": 78})
save_data("students.json", students)
print(load_data("students.json"))
```

Run this script three times and watch the list grow. That's your program's memory.

## Part 6: Case studies

### Case 1: Config file with defaults

```python
DEFAULT_CONFIG = {"theme": "light", "language": "en", "font_size": 12, "recent": []}

def load_config(path="config.json"):
    user = load_data(path, default={})
    return {**DEFAULT_CONFIG, **user}        # user values override the defaults

def save_config(config, path="config.json"):
    save_data(path, config)

cfg = load_config()
cfg["theme"] = "dark"
cfg["recent"].append("report.txt")
save_config(cfg)
print(load_config())
```

This works even on the first run, because missing keys fall back to defaults. If a newer version adds a setting, old config files still work.

### Case 2: Student CRUD (create, read, update, delete)

```python
FILE = "students.json"

def add_student(name, marks):
    students = load_data(FILE, default=[])
    new_id = max((s["id"] for s in students), default=0) + 1   # unique ID
    students.append({"id": new_id, "name": name, "marks": marks})
    save_data(FILE, students)
    return new_id

def find_student(student_id):
    return next((s for s in load_data(FILE, []) if s["id"] == student_id), None)

def update_marks(student_id, marks):
    students = load_data(FILE, [])
    for s in students:
        if s["id"] == student_id:
            s["marks"] = marks
            save_data(FILE, students)
            return True
    return False

def delete_student(student_id):
    students = load_data(FILE, [])
    remaining = [s for s in students if s["id"] != student_id]
    if len(remaining) == len(students):
        return False
    save_data(FILE, remaining)
    return True

add_student("Rafi", 91)
print(find_student(1))
update_marks(1, 95)
delete_student(99)           # False, nothing to delete
```

`max(..., default=0) + 1` avoids reusing an ID after a delete. Using `len(students) + 1` can create duplicates.

### Case 3: Reading a real API-shaped response

```python
response_text = """
{
  "status": "ok",
  "page": 1,
  "users": [
    {"id": 1, "name": "Ana",  "email": "ana@x.com", "address": {"city": "Dhaka"}},
    {"id": 2, "name": "Rafi", "email": null,        "address": null},
    {"id": 3, "name": "Mim"}
  ]
}
"""
data = json.loads(response_text)

for user in data.get("users", []):
    email = user.get("email") or "no email"                  # handles missing AND null
    city = (user.get("address") or {}).get("city", "unknown")
    print(f"{user['name']:<5} {email:<10} {city}")
```

This is the safe-access pattern from Module 4, now on parsed text. Real APIs return exactly this sort of messy shape.

### Case 4: Convert between JSON and CSV-style tables

```python
users = [
    {"name": "Ana", "age": 21, "city": "Dhaka"},
    {"name": "Rafi", "age": 23, "city": "Sylhet"},
]

# rows -> columns
columns = {key: [u[key] for u in users] for key in users[0]}
print(columns)                  # {'name': ['Ana', 'Rafi'], 'age': [21, 23], ...}

# a simple text table
headers = list(users[0])
print(" | ".join(f"{h:<8}" for h in headers))
for u in users:
    print(" | ".join(f"{str(u[h]):<8}" for h in headers))
```

### Case 5: Deep copy using JSON, and comparing data

```python
original = {"name": "Ana", "skills": ["Python"]}
clone = json.loads(json.dumps(original))     # a quick deep copy of JSON-safe data
clone["skills"].append("SQL")
print(original["skills"])                    # ['Python'], unchanged
```

`copy.deepcopy` is the more general tool, but this shows what "round trip" gives you.

### Case 6: Statistics from a JSON file of records

```python
sales = json.loads("""[
  {"item": "pen",  "qty": 10, "price": 5,   "region": "north"},
  {"item": "book", "qty": 3,  "price": 60,  "region": "south"},
  {"item": "pen",  "qty": 20, "price": 5,   "region": "south"},
  {"item": "bag",  "qty": 1,  "price": 800, "region": "north"}
]""")

revenue_by_item, revenue_by_region = {}, {}
for s in sales:
    amount = s["qty"] * s["price"]
    revenue_by_item[s["item"]] = revenue_by_item.get(s["item"], 0) + amount
    revenue_by_region[s["region"]] = revenue_by_region.get(s["region"], 0) + amount

report = {"total": sum(revenue_by_item.values()),
          "by_item": revenue_by_item,
          "by_region": revenue_by_region}
print(json.dumps(report, indent=2))
save_data("sales_report.json", report)
```

### Case 7: Appending to a log (JSON Lines)

One big JSON file must be rewritten each time. **JSON Lines** (`.jsonl`) stores one JSON object per line, so you can append cheaply and read line by line.

```python
def log_event(event, path="events.jsonl"):
    with open(path, "a", encoding="utf-8") as f:           # "a" = append
        f.write(json.dumps(event, ensure_ascii=False) + "\n")

def read_events(path="events.jsonl"):
    events = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line_no, line in enumerate(f, start=1):
                line = line.strip()
                if not line:
                    continue
                try:
                    events.append(json.loads(line))
                except json.JSONDecodeError:
                    print(f"line {line_no} is corrupt, skipped")
    except FileNotFoundError:
        pass
    return events

log_event({"type": "login", "user": "ana"})
log_event({"type": "purchase", "user": "ana", "amount": 250})
print(read_events())
```

A corrupt line costs you one record instead of the whole file.

### Case 8: Schema checking before trusting data

```python
def validate_student(s):
    """Return a list of problems with a student dict. Empty list means OK."""
    problems = []
    if not isinstance(s, dict):
        return ["record is not an object"]
    for key, expected in [("id", int), ("name", str), ("marks", (int, float))]:
        if key not in s:
            problems.append(f"missing '{key}'")
        elif not isinstance(s[key], expected) or isinstance(s[key], bool):
            problems.append(f"'{key}' has wrong type ({type(s[key]).__name__})")
    if isinstance(s.get("marks"), (int, float)) and not 0 <= s["marks"] <= 100:
        problems.append("marks must be 0-100")
    return problems

incoming = json.loads('[{"id":1,"name":"Ana","marks":88},{"id":"2","name":"Rafi"},5]')
for rec in incoming:
    print(rec, "->", validate_student(rec) or "OK")
```

`isinstance(True, int)` is `True` in Python, so the extra bool check matters. Never trust data from a file or API until you've checked it.

### Case 9: Merging and diffing two JSON documents

```python
old = {"name": "Ana", "age": 21, "skills": ["Python"]}
new = {"name": "Ana", "age": 22, "city": "Dhaka"}

added   = {k: new[k] for k in new.keys() - old.keys()}
removed = {k: old[k] for k in old.keys() - new.keys()}
changed = {k: (old[k], new[k]) for k in old.keys() & new.keys() if old[k] != new[k]}
print("added:", added)
print("removed:", removed)
print("changed:", changed)
```

Dict key views behave like sets, which is why `-` and `&` work here.

### Case 10: Mini-app: a JSON-backed to-do list

```python
TODO_FILE = "todos.json"

def list_todos():
    for t in load_data(TODO_FILE, []):
        mark = "x" if t["done"] else " "
        print(f"[{mark}] {t['id']}. {t['title']}")

def add_todo(title):
    todos = load_data(TODO_FILE, [])
    todos.append({"id": max((t["id"] for t in todos), default=0) + 1,
                  "title": title, "done": False})
    save_data(TODO_FILE, todos)

def complete_todo(todo_id):
    todos = load_data(TODO_FILE, [])
    for t in todos:
        if t["id"] == todo_id:
            t["done"] = True
            save_data(TODO_FILE, todos)
            return True
    return False

def main():
    actions = {"1": lambda: add_todo(input("Title: ").strip()),
               "2": list_todos,
               "3": lambda: print("done" if complete_todo(int(input("ID: "))) else "not found")}
    while True:
        choice = input("1=add 2=list 3=complete q=quit: ").strip()
        if choice == "q":
            break
        action = actions.get(choice)
        try:
            action() if action else print("Invalid choice")
        except ValueError:
            print("Please enter a valid number")

if __name__ == "__main__":
    main()
```

This uses nearly everything so far: dicts, lists, functions, dispatch tables with lambdas, exceptions, and JSON persistence. Run it twice and confirm your to-dos survive.

## Thinking toolkit

1. **Name the shape first.** Is the file a list of dicts, a dict of lists, or a dict of dicts? Write a sample before you write code.
2. **Load, modify, save.** Never edit the file text directly.
3. **Plan for missing files, empty files, and corrupt files.** The first run of any program has no data yet.
4. **Check the data's shape** before trusting it, especially from outside sources.
5. **Choose the right container:** a list when order matters or IDs repeat, and a dict keyed by ID when you look things up often.
6. **Know what doesn't survive.** Tuples become lists, int keys become strings, and sets and dates need a conversion.
7. **Keep data separate from logic.** Functions do the work and the JSON file holds the state.

## Common mistakes

- Mixing up `dump`/`dumps` and `load`/`loads`. The `s` versions use strings and the others use files.
- Opening a file in `"w"` mode and then reading it, or writing without closing. Use `with`.
- Forgetting `encoding="utf-8"` and `ensure_ascii=False` with Bangla text.
- Writing JSON by hand with single quotes or a trailing comma.
- Expecting `int` keys back after a round trip.
- Assuming the file exists on the first run.
- Opening with `"w"` mode before you've loaded the old data. That erases it instantly. Load first, then write.
- Calling `json.load(f)` on an empty file, which raises `JSONDecodeError`.
- Trying to dump a `set`, `datetime`, or custom object without `default=`.
- Using `len(items) + 1` as an ID after deletions.
- Modifying the loaded data and forgetting to call `save_data`.

## Mini tasks (`task10.py`)

1. **Round trip:** Make a dict that contains every JSON type. `dumps` it, print it, `loads` it, and check that the two dicts are equal. Then add a tuple and an int key, and explain what changed.
2. **Error lab:** Write five invalid JSON strings (one for each mistake in Part 4). Catch each `JSONDecodeError` and print its line and column.
3. **Contacts book:** Store contacts in `contacts.json`. Support add, search by name, update, delete, and list. Make sure it works on the first run, when no file exists.
4. **Safe loader:** Write `load_data` yourself without looking at the example. It must survive a missing file, an empty file, and a corrupted file.
5. **Bangla test:** Save a Bangla name and city with and without `ensure_ascii=False`. Open both files and describe the difference.
6. **Datetime support:** Store a list of events with `datetime` values using `default=`. Then write a loader that turns the ISO strings back into `datetime` objects with `datetime.fromisoformat`.
7. **Report:** Given a JSON list of orders (customer, items with price and qty), write `order_report.json` containing the total per customer and the best-selling item.
8. **Config merge:** Implement Case 1 with a nested config (`{"ui": {"theme": ..., "font": ...}}`). A shallow `{**a, **b}` merge will wipe out nested defaults, so write a recursive `deep_merge(defaults, overrides)`.
9. **Bonus, validator:** Extend Case 8 so a loader accepts only valid student records. Valid ones go to `students.json` and invalid ones go to `rejected.json` with their problem lists.
10. **Bonus, JSON Lines analytics:** Log 20 random events with Case 7. Then read the file and count events by type with a dict comprehension or a loop.
11. **Bonus, think:** Why does `save_data` write to a `.tmp` file and then replace the real one? What could go wrong with a direct write if the program crashed halfway?

## Git checkpoint

```bash
git add .
git commit -m "Add module 10: JSON and dictionaries"
git push
```

Don't commit private data. Add generated files such as `config.json` or `todos.json` to `.gitignore` if they hold anything personal.

You skipped Module 9, so say **next** when you're ready to go back for File I/O. It covers modes, paths, line-by-line reading, and `pathlib` properly. Otherwise say **skip** to continue to Module 11 (OOP I: classes, `__init__`, `self`).
