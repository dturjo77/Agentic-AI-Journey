# Module 12: OOP II (about 80 min)

**Files:** create `m12_oop2.py` and `task12.py`. Each part has a **Think first** box, so write down your prediction before you run the code.

## Why it matters

Module 11 gave you the basics: a class bundles state and behavior, and `__init__` and `self` set up and use that state. This module makes your classes practical:

- **Class vs instance attributes** decide what is shared by all objects and what belongs to just one. Mixing them up causes some of the most confusing OOP bugs.
- **Different kinds of methods** (instance, class, static) let a class offer alternative constructors and helper tools.
- **`__str__` and `__repr__`** make objects readable when you print or debug them.
- **Objects holding lists and dicts** is how real programs are built: a `Library` holds `Book`s, a `Classroom` holds `Student`s, a `Cart` holds `Item`s.

It also builds on Module 10: objects need to convert to and from JSON dicts to be saved. The capstone relies on all of this.

## Part 1: Instance attributes vs class attributes

**Concept:**

- An **instance attribute** is set with `self.x = ...`. Every object has its own copy.
- A **class attribute** is defined directly in the class body. There is one copy, shared by all objects.

```python
class Dog:
    species = "Canis familiaris"        # class attribute: shared by every Dog
    count = 0                           # class attribute used as a counter

    def __init__(self, name, age):
        self.name = name                # instance attributes: one per object
        self.age = age
        Dog.count += 1                  # change the CLASS attribute via the class name

rex = Dog("Rex", 3)
bella = Dog("Bella", 5)

print(rex.name, bella.name)             # different
print(rex.species, bella.species)       # same, shared
print(Dog.species)                      # also reachable through the class
print(Dog.count)                        # 2
```

### Attribute lookup order

When you write `obj.x`, Python looks in the **object** first, then in its **class**. That explains the next trap.

```python
class Employee:
    raise_percent = 5                   # class attribute (company-wide default)

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def apply_raise(self):
        self.salary += self.salary * self.raise_percent / 100

a = Employee("Ana", 1000)
b = Employee("Rafi", 1000)

Employee.raise_percent = 10             # changes it for everyone
print(a.raise_percent, b.raise_percent) # 10 10

a.raise_percent = 20                    # creates a NEW instance attribute on 'a' only
print(a.raise_percent, b.raise_percent, Employee.raise_percent)   # 20 10 10
print(a.__dict__)                       # {'name': 'Ana', 'salary': 1000, 'raise_percent': 20}
print(b.__dict__)                       # no raise_percent: b still reads the class value
```

**Think first:** `a.raise_percent = 20` doesn't change `Employee.raise_percent`. Why? What does Python do when you *assign* to `obj.x`? (Assignment always creates or updates an attribute on the **object**. Reading falls back to the class.)

### The shared mutable class attribute trap

```python
class BadStudent:
    courses = []                        # ONE list shared by every student!

    def __init__(self, name):
        self.name = name

    def enroll(self, course):
        self.courses.append(course)     # mutates the shared list

a = BadStudent("Ana")
b = BadStudent("Rafi")
a.enroll("Python")
print(b.courses)                        # ['Python'] surprise!

class GoodStudent:
    def __init__(self, name):
        self.name = name
        self.courses = []               # a NEW list for each object

    def enroll(self, course):
        self.courses.append(course)

a = GoodStudent("Ana")
b = GoodStudent("Rafi")
a.enroll("Python")
print(b.courses)                        # []
```

**Rule:** Put **constants and counters** in class attributes. Put **per-object data**, especially lists and dicts, in `__init__`.

| | Instance attribute | Class attribute |
|---|---|---|
| Defined | `self.x = ...` in a method | directly in the class body |
| Copies | one per object | one for the whole class |
| Typical use | name, balance, items | constants, defaults, counters |
| Change affects | that object only | all objects that don't override it |

## Part 2: The three kinds of methods

```python
class Student:
    school = "BUET"                         # class attribute
    _count = 0

    def __init__(self, name, marks=None):
        self.name = name
        self.marks = marks if marks is not None else {}
        Student._count += 1

    # 1) INSTANCE method: works on one object, receives 'self'
    def average(self):
        return sum(self.marks.values()) / len(self.marks) if self.marks else 0

    # 2) CLASS method: receives the class ('cls'), not an object
    @classmethod
    def from_string(cls, text):             # alternative constructor
        """'Ana:Math=90,Physics=75' -> Student"""
        name, _, marks_text = text.partition(":")
        marks = {}
        for pair in marks_text.split(","):
            if "=" in pair:
                subject, mark = pair.split("=")
                marks[subject.strip()] = float(mark)
        return cls(name.strip(), marks)     # cls(...) works even for subclasses

    @classmethod
    def total_students(cls):
        return cls._count

    # 3) STATIC method: no self, no cls; just a function that lives in the class
    @staticmethod
    def grade_for(mark):
        return "A" if mark >= 80 else "B" if mark >= 60 else "C" if mark >= 40 else "F"

s = Student.from_string("Ana: Math=90, Physics=75")
print(s.name, s.marks, s.average())
print(Student.grade_for(s.average()))       # call through the class, no object needed
print(Student.total_students())
```

| Kind | First parameter | Gets access to | Use for |
|---|---|---|---|
| Instance method | `self` | the object and the class | behavior of one object |
| `@classmethod` | `cls` | the class only | alternative constructors, class-level data |
| `@staticmethod` | none | nothing automatic | helper related to the class |

**Think first:** Why does `from_string` use `cls(...)` instead of writing `Student(...)`? (If someone later subclasses `Student`, `cls` builds the right type automatically.)

## Part 3: `__str__` and `__repr__`

**Concept:** Special ("dunder") methods let your objects work with Python's built-in features.

- `__str__` returns a **friendly** string for users. `print(obj)` and `f"{obj}"` use it.
- `__repr__` returns an **unambiguous** string for developers, ideally something that looks like the code that creates the object. The REPL, debuggers, and lists of objects use it.

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

p = Point(3, 4)
print(p)                          # <__main__.Point object at 0x000...>   useless

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):                       # for developers
        return f"Point(x={self.x!r}, y={self.y!r})"

    def __str__(self):                        # for users
        return f"({self.x}, {self.y})"

p = Point(3, 4)
print(p)                  # (3, 4)               uses __str__
print(repr(p))            # Point(x=3, y=4)      uses __repr__
print(f"Location: {p}")   # Location: (3, 4)
print([p, Point(1, 2)])   # [Point(x=3, y=4), Point(x=1, y=2)]   lists use __repr__
print(str(p), repr(p))
```

**Rules:**

- Always write `__repr__`. It's the more important one.
- If you only write `__repr__`, `print` falls back to it. If you only write `__str__`, debugging output stays ugly.
- Use `!r` inside `__repr__` so strings show their quotes (`'Ana'`), which makes types obvious.

### Other useful dunder methods

```python
class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []                       # object holding a list

    def add(self, title, minutes):
        self.songs.append({"title": title, "minutes": minutes})
        return self

    def __len__(self):                        # len(playlist)
        return len(self.songs)

    def __iter__(self):                       # for song in playlist
        return iter(self.songs)

    def __contains__(self, title):            # "Song" in playlist
        return any(s["title"] == title for s in self.songs)

    def __getitem__(self, index):             # playlist[0], playlist[1:3]
        return self.songs[index]

    def __str__(self):
        total = sum(s["minutes"] for s in self.songs)
        return f"Playlist '{self.name}': {len(self)} songs, {total} min"

    def __repr__(self):
        return f"Playlist({self.name!r}, songs={len(self.songs)})"

pl = Playlist("Study")
pl.add("Song A", 3.5).add("Song B", 4).add("Song C", 2.5)
print(pl)
print(len(pl), "Song B" in pl, pl[0]["title"])
for song in pl:
    print(" -", song["title"])
print(sorted(pl, key=lambda s: s["minutes"])[0]["title"])
```

Add a dunder method only when it makes the object natural to use. Don't add them all just because they exist.

```python
# Comparison and equality
class Money:
    def __init__(self, amount):
        self.amount = amount

    def __eq__(self, other):
        return isinstance(other, Money) and self.amount == other.amount

    def __lt__(self, other):                  # enough for sorted() and min/max
        return self.amount < other.amount

    def __add__(self, other):                 # Money + Money
        return Money(self.amount + other.amount)

    def __repr__(self):
        return f"Money({self.amount})"

print(Money(5) == Money(5))                   # True (without __eq__ this would be False!)
print(Money(5) + Money(7))                    # Money(12)
print(sorted([Money(9), Money(2), Money(5)]))
```

## Part 4: Objects holding lists and dicts (composition)

**Concept:** A "container" class owns a collection of other objects and offers methods to manage it. The outside code asks the container, and doesn't poke at the list directly.

```python
class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.borrowed_by = None               # state: who has it

    @property
    def is_available(self):                   # looks like an attribute, computed on demand
        return self.borrowed_by is None

    def __repr__(self):
        status = "available" if self.is_available else f"borrowed by {self.borrowed_by}"
        return f"Book({self.title!r}, {self.author!r}, {self.year}, {status})"

class Library:
    def __init__(self, name):
        self.name = name
        self.books = {}                       # title (lowercase) -> Book
        self.members = set()

    def add_book(self, book):
        key = book.title.lower()
        if key in self.books:
            raise ValueError(f"duplicate book: {book.title}")
        self.books[key] = book

    def join(self, member):
        self.members.add(member)

    def _get(self, title):                    # leading _ = "internal helper"
        try:
            return self.books[title.lower()]
        except KeyError:
            raise KeyError(f"no such book: {title}") from None

    def borrow(self, title, member):
        if member not in self.members:
            raise PermissionError(f"{member} is not a member")
        book = self._get(title)
        if not book.is_available:
            raise ValueError(f"{book.title} is already borrowed by {book.borrowed_by}")
        book.borrowed_by = member

    def give_back(self, title):
        self._get(title).borrowed_by = None

    def available(self):
        return [b for b in self.books.values() if b.is_available]

    def borrowed_by(self, member):
        return [b.title for b in self.books.values() if b.borrowed_by == member]

    def __len__(self):
        return len(self.books)

lib = Library("Campus")
lib.add_book(Book("Python Basics", "Ana", 2020))
lib.add_book(Book("Data Structures", "Rafi", 2018))
lib.join("Mim")

lib.borrow("python basics", "Mim")
print(lib.available())
print(lib.borrowed_by("Mim"))

for action in [lambda: lib.borrow("Python Basics", "Mim"),
               lambda: lib.borrow("Missing", "Mim"),
               lambda: lib.borrow("Data Structures", "Stranger")]:
    try:
        action()
    except (ValueError, KeyError, PermissionError) as e:
        print(type(e).__name__, "-", e)
```

Notice the design choices:

- Books are stored in a **dict** for fast lookup, and the members in a **set** for uniqueness (Module 3 thinking).
- Errors are specific exceptions (Module 8).
- `@property` gives computed data without parentheses.
- The outside code never touches `lib.books` directly.

## Part 5: Properties and protecting data

```python
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius                # goes through the setter below

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):                     # read-only computed property
        return self._celsius * 9 / 5 + 32

t = Temperature(25)
print(t.celsius, t.fahrenheit)
t.celsius = 100                               # looks like a normal attribute, but validated
print(t.fahrenheit)
# t.fahrenheit = 5                            # AttributeError: no setter, so read-only
try:
    t.celsius = -500
except ValueError as e:
    print("Rejected:", e)
```

**Naming conventions** (Python trusts you and doesn't enforce them):

| Name | Meaning |
|---|---|
| `name` | public: use freely |
| `_name` | internal: please don't touch from outside |
| `__name` | name-mangled: avoids clashes in subclasses (rarely needed) |

Use a property when you want an attribute that is **validated**, **computed**, or **read-only**, without changing how callers use it.

## Part 6: Case studies

### Case 1: Shopping cart (object holding a list of objects)

```python
class Item:
    def __init__(self, name, price, qty=1):
        if price < 0 or qty < 1:
            raise ValueError("price must be >= 0 and qty >= 1")
        self.name, self.price, self.qty = name, price, qty

    @property
    def subtotal(self):
        return self.price * self.qty

    def __str__(self):
        return f"{self.name:<10} {self.qty:>3} x {self.price:>7.2f} = {self.subtotal:>8.2f}"

class Cart:
    VAT = 0.15                                  # class attribute: a business constant

    def __init__(self):
        self.items = []

    def add(self, item):
        for existing in self.items:             # merge duplicates
            if existing.name == item.name:
                existing.qty += item.qty
                return
        self.items.append(item)

    def remove(self, name):
        before = len(self.items)
        self.items = [i for i in self.items if i.name != name]
        return len(self.items) < before

    @property
    def subtotal(self):
        return sum(i.subtotal for i in self.items)

    @property
    def total(self):
        return round(self.subtotal * (1 + self.VAT), 2)

    def __len__(self):
        return sum(i.qty for i in self.items)

    def __str__(self):
        lines = [str(i) for i in self.items]
        lines += ["-" * 36, f"{'Subtotal':<25}{self.subtotal:>11.2f}",
                  f"{'Total (VAT)':<25}{self.total:>11.2f}"]
        return "\n".join(lines)

cart = Cart()
cart.add(Item("Pen", 10, 5))
cart.add(Item("Bag", 800))
cart.add(Item("Pen", 10, 3))                    # merges: Pen qty 8
print(cart)
print(len(cart), "units")
```

### Case 2: Classroom with statistics and JSON persistence

```python
import json
from pathlib import Path

class Student:
    def __init__(self, name, marks=None):
        self.name = name
        self.marks = dict(marks or {})

    def average(self):
        return sum(self.marks.values()) / len(self.marks) if self.marks else 0

    def to_dict(self):
        return {"name": self.name, "marks": self.marks}

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data.get("marks"))

    def __repr__(self):
        return f"Student({self.name!r}, avg={self.average():.1f})"

class Classroom:
    def __init__(self, name):
        self.name = name
        self.students = []

    def add(self, student):
        self.students.append(student)

    def top(self, n=3):
        return sorted(self.students, key=lambda s: s.average(), reverse=True)[:n]

    def subject_averages(self):
        totals = {}
        for s in self.students:
            for subject, mark in s.marks.items():
                totals.setdefault(subject, []).append(mark)
        return {sub: round(sum(v) / len(v), 1) for sub, v in totals.items()}

    def save(self, path):
        data = {"name": self.name, "students": [s.to_dict() for s in self.students]}
        Path(path).write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

    @classmethod
    def load(cls, path):
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        room = cls(data["name"])
        for d in data["students"]:
            room.add(Student.from_dict(d))
        return room

room = Classroom("CSE-101")
room.add(Student("Ana", {"Math": 90, "Physics": 75}))
room.add(Student("Rafi", {"Math": 60, "Physics": 95}))
print(room.top(1), room.subject_averages())
room.save("classroom.json")
print(Classroom.load("classroom.json").students)
```

### Case 3: Class attributes as a registry

```python
class Plugin:
    registry = {}                               # shared dict: name -> class

    def __init_subclass__(cls, **kwargs):       # runs whenever a subclass is defined
        super().__init_subclass__(**kwargs)
        Plugin.registry[cls.__name__.lower()] = cls

class CsvExporter(Plugin):
    def export(self, data): return ",".join(map(str, data))

class JsonExporter(Plugin):
    def export(self, data): return str(list(data))

print(list(Plugin.registry))                    # ['csvexporter', 'jsonexporter']
exporter = Plugin.registry["csvexporter"]()
print(exporter.export([1, 2, 3]))
```

This is an advanced preview. It shows that a class-level dict can act as shared lookup state.

### Case 4: Event scheduler (sorting and comparing objects)

```python
from datetime import datetime

class Event:
    def __init__(self, title, when):
        self.title = title
        self.when = when                        # a datetime

    def __lt__(self, other):                    # makes sorted(events) work
        return self.when < other.when

    def __repr__(self):
        return f"Event({self.title!r}, {self.when:%b %d %H:%M})"

class Calendar:
    def __init__(self):
        self.events = []

    def add(self, event):
        clash = next((e for e in self.events if e.when == event.when), None)
        if clash:
            raise ValueError(f"{event.title} clashes with {clash.title}")
        self.events.append(event)
        self.events.sort()                      # uses Event.__lt__

    def upcoming(self, now, limit=3):
        return [e for e in self.events if e.when >= now][:limit]

cal = Calendar()
cal.add(Event("Exam", datetime(2026, 12, 20, 10)))
cal.add(Event("Meeting", datetime(2026, 12, 17, 15)))
cal.add(Event("Lab", datetime(2026, 12, 18, 9)))
print(cal.upcoming(datetime(2026, 12, 16)))
```

### Case 5: Inventory with a low-stock report and a dict view

```python
class Product:
    def __init__(self, sku, name, price, stock):
        self.sku, self.name, self.price, self.stock = sku, name, price, stock

    def __repr__(self):
        return f"Product({self.sku!r}, {self.name!r}, stock={self.stock})"

class Inventory:
    LOW_STOCK = 5

    def __init__(self):
        self._products = {}                     # sku -> Product

    def add(self, product):
        self._products[product.sku] = product

    def __getitem__(self, sku):                 # inventory["P1"]
        return self._products[sku]

    def __contains__(self, sku):
        return sku in self._products

    def __len__(self):
        return len(self._products)

    def __iter__(self):
        return iter(self._products.values())

    def sell(self, sku, qty):
        product = self._products.get(sku)
        if product is None:
            raise KeyError(f"unknown SKU {sku}")
        if qty > product.stock:
            raise ValueError(f"only {product.stock} of {product.name} left")
        product.stock -= qty
        return qty * product.price

    def low_stock(self):
        return [p for p in self if p.stock <= self.LOW_STOCK]

inv = Inventory()
inv.add(Product("P1", "Pen", 10, 100))
inv.add(Product("P2", "Bag", 800, 4))
print(len(inv), "P2" in inv, inv["P1"])
print(inv.sell("P1", 10), inv.low_stock())
```

### Case 6: Bank with Transaction objects (an object that records history)

```python
from datetime import datetime

class Transaction:
    def __init__(self, kind, amount, balance_after):
        self.kind = kind
        self.amount = amount
        self.balance_after = balance_after
        self.time = datetime.now()

    def __str__(self):
        return f"{self.time:%H:%M:%S} {self.kind:<9}{self.amount:>9.2f}  bal={self.balance_after:.2f}"

class Account:
    _next_number = 1000                         # class-level counter

    def __init__(self, owner, balance=0):
        self.number = Account._next_number
        Account._next_number += 1
        self.owner = owner
        self._balance = balance
        self.history = []

    @property
    def balance(self):                          # read-only: change it only via methods
        return self._balance

    def _record(self, kind, amount):
        self.history.append(Transaction(kind, amount, self._balance))

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self._balance += amount
        self._record("deposit", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        if amount > self._balance:
            raise ValueError("insufficient funds")
        self._balance -= amount
        self._record("withdraw", amount)

    def __str__(self):
        return f"Account #{self.number} ({self.owner}): {self._balance:.2f}"

a, b = Account("Ana", 500), Account("Rafi")
a.deposit(250); a.withdraw(100)
print(a, "|", b)                                # numbers 1000 and 1001: unique
for t in a.history:
    print(t)
# a.balance = 1_000_000                         # AttributeError: read-only property
```

### Case 7: Vector math with operator methods

```python
import math

class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, other):  return Vector(self.x + other.x, self.y + other.y)
    def __sub__(self, other):  return Vector(self.x - other.x, self.y - other.y)
    def __mul__(self, k):      return Vector(self.x * k, self.y * k)       # v * 3
    def __rmul__(self, k):     return self * k                              # 3 * v
    def __eq__(self, other):   return isinstance(other, Vector) and (self.x, self.y) == (other.x, other.y)
    def __abs__(self):         return math.hypot(self.x, self.y)           # abs(v)
    def __bool__(self):        return bool(self.x or self.y)               # if v:
    def __repr__(self):        return f"Vector({self.x}, {self.y})"

v, w = Vector(3, 4), Vector(1, 2)
print(v + w, v - w, v * 2, 3 * v)
print(abs(v), v == Vector(3, 4), bool(Vector(0, 0)))
```

### Case 8: Stack and queue classes (data structure design)

```python
class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):  self._items.append(item)
    def pop(self):
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()
    def peek(self):        return self._items[-1] if self._items else None
    def is_empty(self):    return not self._items
    def __len__(self):     return len(self._items)
    def __repr__(self):    return f"Stack({self._items})"

def balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = Stack()
    for ch in text:
        if ch in "([{":
            stack.push(ch)
        elif ch in pairs:
            if stack.is_empty() or stack.pop() != pairs[ch]:
                return False
    return stack.is_empty()

print(balanced("{[()]}"), balanced("{[(])}"), balanced("(("))
```

### Case 9: Inheritance preview (reusing a class)

```python
class Shape:
    def __init__(self, name):
        self.name = name

    def area(self):
        raise NotImplementedError("subclasses must implement area()")

    def describe(self):                         # shared behavior, calls the subclass's area()
        return f"{self.name} with area {self.area():.2f}"

class Rectangle(Shape):                         # Rectangle IS-A Shape
    def __init__(self, w, h):
        super().__init__("Rectangle")           # run the parent's __init__
        self.w, self.h = w, h
    def area(self):
        return self.w * self.h

class Circle(Shape):
    def __init__(self, r):
        super().__init__("Circle")
        self.r = r
    def area(self):
        return 3.14159 * self.r ** 2

for shape in [Rectangle(3, 4), Circle(2)]:      # one loop, different behavior (polymorphism)
    print(shape.describe())
```

Use inheritance when the relationship is truly "is-a" (a Circle is a Shape). When the relationship is "has-a" (a Library has Books), use composition as in Part 4.

### Case 10: Debugging a broken class

Find and fix every bug **before** running it, and say what the output of the broken version would be:

```python
class Team:
    members = []                       # (1)
    size = 0

    def __init__(self, name):
        self.name = name

    def add(self, person):
        self.members.append(person)
        self.size = self.size + 1      # (2)

    def __str__(self):
        print(f"Team {self.name}")     # (3)

    def __len__(self):
        return self.size

a, b = Team("A"), Team("B")
a.add("Ana")
print(len(b))                          # what prints, and why?
print(b.members)                       # what prints, and why?
print(a)                               # what happens?
```

Answers to compare later: (1) `members` is a shared class list, so `b.members` shows `['Ana']`. (2) `size` creates an instance attribute on `a`, so `len(b)` is `0` while `b.members` is not empty, and the data disagrees with itself. (3) `__str__` must **return** a string. It returns `None`, so `print(a)` raises a `TypeError`.

## Thinking toolkit

1. **Per object or shared?** Ask "if I make a second object, should it get its own copy?" Yes means an instance attribute set in `__init__`. No means a class attribute.
2. **Stored or computed?** If a value can be derived from other state, make it a property or a method, so it can't go stale.
3. **Who is allowed to change this?** Expose methods that enforce the rules, and hide the raw data behind `_name` or a read-only property.
4. **What should the object say about itself?** Write `__repr__` first, then `__str__` if users need a friendlier form.
5. **Which collection fits?** Use a list for order, a dict for lookup by key, and a set for uniqueness. A container class often uses several.
6. **Is this "is-a" or "has-a"?** Prefer composition, and use inheritance only when the relationship is clear.
7. **How will it be saved?** Plan `to_dict` and `from_dict` early.
8. **Test with two objects**, and test the empty and error cases.

## Common mistakes

- Putting a list or dict in the class body when each object needs its own.
- Expecting `obj.attr = x` to change the class attribute. It creates an instance attribute that shadows it.
- Modifying a class attribute through `self` (`self.count += 1` creates an instance copy). Use `ClassName.count += 1`.
- `__str__` that prints instead of returning.
- Forgetting `__repr__`, so debugging shows `<... object at 0x...>`.
- Defining `__eq__` without thinking about `isinstance`, so comparing with `None` or other types crashes.
- Forgetting `@property` and then calling `obj.total` when `total` is a method (or the reverse).
- Using a property setter name that differs from the getter name.
- Forgetting `super().__init__(...)` in a subclass.
- Writing `@staticmethod` or `@classmethod` but keeping `self` as the first parameter.
- Exposing internal collections directly (`return self.items`), so callers can modify them. Return a copy (`list(self.items)`) if that matters.
- Overusing dunder methods, inheritance, or properties where a simple attribute would do.

## Mini tasks (`task12.py`)

For each task, create at least two objects, include one error case, and write a good `__repr__`.

1. **Attribute detective:** Predict the output of the `Employee.raise_percent` experiment in Part 1 before running it. Then explain, in comments, why `a.raise_percent = 20` didn't affect `b`.
2. **Counter class:** Make `Ticket` that numbers each new ticket automatically using a class attribute (`T-001`, `T-002`, ...). Add `Ticket.created()` as a `@classmethod` returning the total count.
3. **`__str__` and `__repr__`:** Give `Rectangle`, `Circle`, and `Student` both methods. Print an object, print a list of objects, and use an f-string with an object. Explain which method each one used.
4. **Playlist upgrade:** Add `__len__`, `__iter__`, `__contains__`, and `total_minutes` (a property). Add `shuffle()` using `random.shuffle` on a copy of the list. Add `remove(title)` that raises a clear error if the song is missing.
5. **Library project:** Extend Part 4 with due dates (`datetime`), a fine calculation (a static method taking days late), and `Library.save()` and `Library.load()` with JSON. Handle the file being missing.
6. **Gradebook:** Build `Gradebook` holding many `Student`s, with methods `add_student`, `record(name, subject, mark)`, `ranking()`, `subject_report()`, and `failing(threshold=40)`. Use dict and list comprehensions inside.
7. **Property practice:** `Person` with a validated `age` property (0 to 150) and a read-only `is_adult` property. Add `birth_year`, which is computed from the age.
8. **Operator overloading:** `Fraction` class (numerator, denominator) with `__add__`, `__mul__`, `__eq__`, `__lt__`, `__str__`, and simplification using `math.gcd`. Reject a zero denominator.
9. **Bank system:** Extend Case 6 with `SavingsAccount(Account)` that adds interest through a class attribute `rate`, and a rule that forbids going below a minimum balance. Add `transfer(from, to, amount)` and make sure a failed transfer leaves both balances unchanged.
10. **Bug hunt:** Fix Case 10 and describe each fix in a comment. Then write a short test that creates two `Team`s and proves they no longer share data.
11. **Bonus, mini project:** Build a command-line **Task Manager**: a `Task` class (title, priority, due date, done) and a `TaskManager` class holding a dict of tasks, with add, complete, delete, filter by status or priority, sorted listing, and JSON save and load. This is a warm-up for the capstone.
12. **Bonus, think:** In Case 1, `Cart.VAT` is a class attribute. In Case 6, `Account.number` is an instance attribute created from a class counter. Explain in two sentences why each choice is right for its case.

## Git checkpoint

```bash
git add .
git commit -m "Add module 12: OOP II, class vs instance attributes, dunders, composition"
git push
```

Say **next** for Module 13, the **Capstone**: a Student/Task Manager that combines classes, JSON persistence, error handling, and comprehensions. Paste your Case 10 answers or your Task Manager design if you'd like feedback first.
