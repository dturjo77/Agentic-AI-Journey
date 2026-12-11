## Why it matters

Programs hold groups of data: students, prices, settings, unique IDs. Each collection type fits a different job, and picking the right one makes code shorter, faster, and safer. JSON maps directly onto these types: a JSON array becomes a `list` and a JSON object becomes a `dict`. Modules 4, 5, and 10 depend on this.

## The 5 types at a glance

| Feature | List | Tuple | Dict | Set | Array (`array` module) |
|---|---|---|---|---|---|
| Syntax | `[1, 2]` | `(1, 2)` | `{"a": 1}` | `{1, 2}` | `array('i', [1, 2])` |
| Ordered | Yes | Yes | Yes (insertion order, 3.7+) | No | Yes |
| Indexed by | position | position | key | not indexable | position |
| Mutable | Yes | **No** | Yes | Yes (but items must be hashable) | Yes |
| Duplicates | Allowed | Allowed | Keys unique, values can repeat | **Not allowed** | Allowed |
| Mixed types | Yes | Yes | Yes | Yes (hashable only) | **No**, one numeric type |
| Typical use | general sequence | fixed record, return values | lookup by key, JSON objects | uniqueness, membership, set math | compact numeric data |
| Lookup speed | scan O(n) | scan O(n) | fast O(1) | fast O(1) | by index O(1) |

**Rule of thumb:**

- Ordered, changing collection: list.
- Fixed record that shouldn't change: tuple.
- Labelled data or lookup by name: dict.
- Unique items or fast "is it in here?": set.
- Large numeric data stored compactly: array (or NumPy in real projects).

## Part 1: List

**Concept:** An ordered, mutable sequence. It's the most-used collection.

```python
# --- 1A: create and index ---
nums = [10, 20, 30, 40, 50]
print(nums[0])       # 10  (first)
print(nums[-1])      # 50  (last; negative counts from the end)
print(len(nums))     # 5

# --- 1B: slicing [start:stop:step], stop is EXCLUDED ---
print(nums[1:4])     # [20, 30, 40]
print(nums[:3])      # [10, 20, 30]
print(nums[2:])      # [30, 40, 50]
print(nums[::2])     # [10, 30, 50]  every 2nd item
print(nums[::-1])    # reversed copy
copy = nums[:]       # shallow copy of the whole list

# --- 1C: modify ---
nums[0] = 99                 # change by index
nums.append(60)              # add to end
nums.insert(1, 15)           # insert at position 1
nums.extend([70, 80])        # add many items
print(nums)

# --- 1D: remove ---
nums.remove(15)              # remove first matching VALUE (error if missing)
last = nums.pop()            # remove and return last item
second = nums.pop(1)         # remove and return item at index 1
del nums[0]                  # delete by index
print(nums, last, second)

# --- 1E: useful methods ---
data = [5, 2, 9, 2, 7]
print(data.count(2))         # 2   how many times
print(data.index(9))         # 2   position of first match
data.sort()                  # sorts IN PLACE, returns None
data.reverse()               # reverses in place
print(data)
print(sorted([3, 1, 2]))     # sorted() returns a NEW list
print(sum(data), min(data), max(data))
print(7 in data)             # membership test

# --- 1F: the aliasing trap ---
a = [1, 2, 3]
b = a            # NOT a copy; both names point to the same list
b.append(4)
print(a)         # [1, 2, 3, 4]  surprise!
c = a.copy()     # a real (shallow) copy
c.append(5)
print(a, c)
```

**Predict first:** What does `[1, 2, 3].sort()` return? Print it and see why `x = x.sort()` is a bug.

## Part 2: Tuple

**Concept:** Like a list, but **immutable**. Use it for data that shouldn't change, such as coordinates, RGB colours, or function return values.

```python
point = (23.8, 90.4)          # (latitude, longitude)
print(point[0])
# point[0] = 1                # TypeError: tuple doesn't support item assignment

# Unpacking: assign each item to a name
lat, lon = point
print(lat, lon)

# Single-item tuple needs a trailing comma
one = (5,)
not_tuple = (5)               # this is just the int 5
print(type(one), type(not_tuple))

# Functions returning multiple values return a tuple
def min_max(values):
    return min(values), max(values)

lo, hi = min_max([4, 9, 1])
print(lo, hi)

# Swap without a temp variable
x, y = 1, 2
x, y = y, x
print(x, y)

# Tuples can be dict keys (lists cannot)
grid = {(0, 0): "start", (2, 3): "goal"}
print(grid[(2, 3)])

# Starred unpacking
first, *middle, last = (1, 2, 3, 4, 5)
print(first, middle, last)    # 1 [2, 3, 4] 5
```

Tuples have only two methods: `count()` and `index()`.

## Part 3: Dictionary

**Concept:** Key-value pairs. You look up values by key, not by position. Keys must be unique and hashable (str, int, tuple). Values can be anything.

```python
# --- 3A: create, read, write ---
student = {"name": "Ana", "age": 21, "city": "Dhaka"}
print(student["name"])               # KeyError if key is missing
print(student.get("phone"))          # None if missing (safe)
print(student.get("phone", "N/A"))   # custom default

student["age"] = 22                  # update
student["email"] = "ana@x.com"       # add new key
print(student)

# --- 3B: remove ---
removed = student.pop("city")        # remove key, return its value
del student["email"]
print(removed, student)

# --- 3C: views and iteration ---
print(student.keys())
print(student.values())
print(student.items())
for key, value in student.items():
    print(f"{key}: {value}")

# --- 3D: checking and merging ---
print("name" in student)             # checks KEYS, not values
student.update({"age": 23, "grade": "A"})   # merge/overwrite
print(student)
merged = {"a": 1} | {"b": 2}         # merge operator (Python 3.9+)

# --- 3E: setdefault and counting ---
counts = {}
for ch in "banana":
    counts[ch] = counts.get(ch, 0) + 1
print(counts)                        # {'b': 1, 'a': 3, 'n': 2}

groups = {}
for word in ["apple", "avocado", "banana", "blueberry", "cherry"]:
    groups.setdefault(word[0], []).append(word)   # create list if missing
print(groups)

# --- 3F: sorting a dict ---
marks = {"Ana": 78, "Rafi": 91, "Mim": 65}
by_mark = sorted(marks.items(), key=lambda kv: kv [git-scm](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup), reverse=True)
print(by_mark)                       # list of (name, mark) tuples
```

## Part 4: Set

**Concept:** An unordered collection of **unique, hashable** items. It's great for removing duplicates, fast membership checks, and maths-style operations.

```python
# --- 4A: create and basic ops ---
s = {1, 2, 3, 3, 2}
print(s)                     # {1, 2, 3}: duplicates vanish
empty = set()                # NOT {}, that makes an empty dict
s.add(4)
s.discard(10)                # no error if missing
# s.remove(10)               # KeyError if missing
print(2 in s)                # very fast lookup

# --- 4B: remove duplicates from a list ---
emails = ["a@x.com", "b@x.com", "a@x.com"]
unique = list(set(emails))   # order is NOT preserved
print(unique)
print(list(dict.fromkeys(emails)))   # unique AND keeps order

# --- 4C: set maths ---
python_class = {"Ana", "Rafi", "Mim"}
sql_class = {"Rafi", "Tuhin", "Mim"}
print(python_class | sql_class)   # union: in either
print(python_class & sql_class)   # intersection: in both
print(python_class - sql_class)   # difference: only in Python
print(python_class ^ sql_class)   # symmetric diff: in exactly one
print({"Ana"} <= python_class)    # subset test
```

Sets can't contain lists or dicts, because they aren't hashable. They can't be indexed either, so `s[0]` is an error. `frozenset` is the immutable version.

## Part 5: Array

**Concept:** Python's `array` module stores **one numeric type** compactly, which uses less memory than a list. In everyday code, lists are used far more often. For serious numeric work you'd use **NumPy** arrays, which come later in data and ML work.

```python
from array import array

# 'i' = signed int, 'f' = float, 'd' = double
a = array('i', [1, 2, 3, 4])
a.append(5)
print(a[0], a[-1], a[1:3])    # indexing and slicing work like lists
print(a.tolist())             # convert to normal list
# a.append(2.5)               # TypeError: only ints allowed
# a.append("x")               # TypeError

for x in a:
    print(x * 2, end=" ")
print()

# Memory comparison
import sys
lst = list(range(1000))
arr = array('i', range(1000))
print(sys.getsizeof(lst), sys.getsizeof(arr))   # array is smaller
```

## Part 6: Converting between types

```python
lst = [3, 1, 2, 3]
print(tuple(lst))                  # (3, 1, 2, 3)
print(set(lst))                    # {1, 2, 3}
print(list("abc"))                 # ['a', 'b', 'c']
pairs = [("a", 1), ("b", 2)]
print(dict(pairs))                 # {'a': 1, 'b': 2}
print(dict(zip(["x", "y"], [10, 20])))   # {'x': 10, 'y': 20}
print(list({"a": 1, "b": 2}))      # keys only: ['a', 'b']
```

## Part 7: Case studies

### Case 1: Shopping cart (list + dict)

```python
cart = []                                      # list of item dicts

def add_item(name, price, qty):
    cart.append({"name": name, "price": price, "qty": qty})

add_item("Pen", 10, 5)
add_item("Notebook", 60, 2)
add_item("Bag", 800, 1)

total = 0
for item in cart:
    line = item["price"] * item["qty"]
    print(f"{item['name']:<10} {item['qty']} x {item['price']} = {line}")
    total += line
print("Total:", total)
```

### Case 2: Phone book (dict lookup)

```python
book = {"Ana": "017111", "Rafi": "018222"}
name = input("Search name: ")
print(book.get(name, "Not found"))
book["Mim"] = "019333"                         # add contact
for n in sorted(book):                         # alphabetical order
    print(n, book[n])
```

### Case 3: Duplicate detection (set)

```python
ids = [101, 102, 103, 102, 104, 101]
seen = set()
duplicates = set()
for i in ids:
    if i in seen:
        duplicates.add(i)
    seen.add(i)
print("Duplicates:", duplicates)               # {101, 102}
```

### Case 4: Stack and queue (list vs deque)

```python
# Stack: last in, first out (undo history)
stack = []
stack.append("a"); stack.append("b"); stack.append("c")
print(stack.pop())                             # c

# Queue: first in, first out. list.pop(0) is slow, so use deque
from collections import deque
queue = deque(["a", "b", "c"])
queue.append("d")
print(queue.popleft())                         # a
```

### Case 5: Leaderboard (sorting a dict)

```python
scores = {"Ana": 78, "Rafi": 91, "Mim": 65, "Tuhin": 88}
ranking = sorted(scores.items(), key=lambda kv: kv [git-scm](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup), reverse=True)
for rank, (name, score) in enumerate(ranking, start=1):
    print(rank, name, score)
top3 = ranking[:3]                             # slicing the sorted list
print(top3)
```

### Case 6: Matrix as a list of lists

```python
grid = [[1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]]
print(grid [git-scm](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup))                              # 6: row 1, column 2
diagonal = [grid[i][i] for i in range(3)]      # preview of Module 5
print(diagonal)
transposed = list(zip(*grid))                  # rows <-> columns
print(transposed)

# TRAP: don't build a grid with [[0]*3]*3
bad = [[0] * 3] * 3                            # 3 references to the SAME row
bad[0][0] = 1
print(bad)                                     # every row changed!
good = [[0] * 3 for _ in range(3)]             # independent rows
```

### Case 7: Student records (tuple as fixed record + dict index)

```python
records = [("S1", "Ana", 78), ("S2", "Rafi", 91), ("S3", "Mim", 65)]
by_id = {sid: (name, mark) for sid, name, mark in records}
print(by_id["S2"])                             # ('Rafi', 91)
```

### Case 8: Common and unique items (set)

```python
a = ["python", "sql", "git", "linux"]
b = ["git", "docker", "python"]
print("Both know:", set(a) & set(b))
print("Only A:", set(a) - set(b))
print("All skills:", sorted(set(a) | set(b)))
```

### Case 9: Anagram check (dict counting vs sorting)

```python
def is_anagram(w1, w2):
    return sorted(w1.lower()) == sorted(w2.lower())

print(is_anagram("Listen", "Silent"))          # True
```

### Case 10: Inventory update (dict of dicts)

```python
inventory = {
    "pen":  {"price": 10, "stock": 100},
    "book": {"price": 60, "stock": 20},
}
inventory["pen"]["stock"] -= 5                 # sell 5 pens
inventory["bag"] = {"price": 800, "stock": 3}  # new product
for product, info in inventory.items():
    print(product, info["price"], info["stock"])
```

## Common mistakes

- `x = x.sort()` sets `x` to `None`, because `sort()` returns `None`.
- `b = a` doesn't copy a list. Use `a.copy()` or `a[:]`. For nested data, use `copy.deepcopy`.
- `{}` creates a dict, not a set. Use `set()` for an empty set.
- `d["missing"]` raises `KeyError`. Use `d.get(key, default)`.
- Modifying a list or dict while iterating over it causes bugs. Iterate over a copy, or build a new collection.
- Using a list as a dict key or set item raises `TypeError: unhashable type`.
- Expecting set order to be stable. Sort it when order matters.

## Mini tasks (`task03.py`)

1. **List stats:** Given `[12, 5, 8, 21, 5, 8, 3]`, print the sorted list, the largest and smallest values, the average, and the list with duplicates removed (keep the original order).
2. **Slicing drill:** From `list(range(1, 21))`, print the first 5, last 5, all evens, every 3rd item, and the reversed list, all using slices.
3. **Word counter:** Count the words in a sentence with a dict. Print the top 3 words by frequency.
4. **Contact manager:** Use a dict. Loop a menu: add, search, delete, list all, quit. Use `get()` so nothing crashes on a missing name.
5. **Set practice:** Two lists of students (Python class and SQL class). Print who is in both, in only one, and in either. Count how many are in neither of two given names.
6. **Type chooser:** For each situation, write down which of the 5 types you'd use and why:
   - days of the week
   - student ID to name mapping
   - unique visitors today
   - a GPS coordinate
   - 10,000 temperature readings
7. **Bonus, group by length:** Turn `["hi", "sun", "to", "code", "sky"]` into `{2: [...], 3: [...], 4: [...]}` with `setdefault`.

