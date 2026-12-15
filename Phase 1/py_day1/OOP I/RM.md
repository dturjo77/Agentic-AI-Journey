# Module 11: OOP I (about 75 min)

**Files:** create `m11_oop1.py` and `task11.py`. Each part has a **Think first** box, so write down your prediction before you run the code.

## Why it matters

So far your data and your functions have lived apart. A student is a dict, and `average(student)` and `print_report(student)` are separate functions that take that dict. That works for small programs. As programs grow, you pass the same dicts around everywhere, any function can put wrong data into them, and it gets hard to see which functions belong to which data.

A **class** keeps a thing's **state** (its data) and its **behavior** (the functions that work on that data) together in one place. The ideas you already know come back:

- Module 3: dicts hold state.
- Module 6: functions give behavior.
- Module 7: a closure (`make_counter`) already held state inside a function. Classes do this more clearly.
- Module 8: `raise` lets an object refuse invalid data.
- Module 10: objects convert to and from dicts for JSON.

## Part 1: The problem classes solve

```python
# --- 1A: the dict-and-functions way ---
account = {"owner": "Ana", "balance": 1000}

def deposit(acc, amount):
    acc["balance"] += amount

def withdraw(acc, amount):
    if amount > acc["balance"]:
        raise ValueError("insufficient funds")
    acc["balance"] -= amount

deposit(account, 500)
withdraw(account, 200)
print(account)

# Weaknesses:
account["balance"] = -99999          # nothing stops this
account["balanse"] = 5               # a typo silently creates a new key
deposit({"owner": "Rafi"}, 10)       # KeyError: wrong kind of dict passed in
# Nothing links "deposit" to "account". It's only a naming convention.
```

**Think first:** List three ways the code above can go wrong without any error message. Then compare your list with the weaknesses written in the comments.

## Part 2: Class vs object

**Concept:**

- A **class** is a blueprint: it describes what data and actions things of this kind have.
- An **object** (or **instance**) is one real thing built from that blueprint. Each object has its own data.
- Analogy: a house plan is the class and each house built from it is an object.

```python
# --- 2A: the smallest class ---
class Dog:
    pass                          # an empty blueprint

rex = Dog()                       # calling the class creates an object
bella = Dog()
print(type(rex))                  # <class '__main__.Dog'>
print(rex is bella)               # False: two separate objects
print(isinstance(rex, Dog))       # True

# --- 2B: attributes can be added to an object (not recommended, shown for understanding) ---
rex.name = "Rex"
rex.age = 3
print(rex.name, rex.age)
# print(bella.name)               # AttributeError: bella has no 'name'. Each object is separate.
```

Adding attributes by hand to each object is exactly the mess `__init__` fixes.

## Part 3: `__init__` and `self`

**Concept:**

- `__init__` is a special method. Python calls it automatically right after creating an object. Use it to set up the object's starting state.
- `self` is the object itself. Python passes it as the first argument of every method automatically. Inside the class you write `self.balance` to mean "this object's balance".
- `self.x = value` creates an **instance attribute**, data that belongs to one object.

```python
class Dog:
    def __init__(self, name, age):     # self is filled in by Python
        self.name = name               # store the argument on the object
        self.age = age

    def bark(self):                    # a method: a function inside a class
        print(f"{self.name} says woof!")

    def birthday(self):
        self.age += 1                  # changes THIS object's data only

rex = Dog("Rex", 3)                    # __init__ runs; you pass name and age only
bella = Dog("Bella", 5)

rex.bark()                             # Rex says woof!
bella.bark()                           # Bella says woof!
rex.birthday()
print(rex.age, bella.age)              # 4 5, independent states
```

### What happens on `Dog("Rex", 3)`

1. Python creates a new empty `Dog` object.
2. It calls `Dog.__init__(that_object, "Rex", 3)`. That's why `self` is the first parameter.
3. `__init__` sets `self.name` and `self.age`.
4. The finished object is returned and stored in `rex`.

### `self` demystified

```python
# These two calls are the same thing:
rex.bark()                  # what you write
Dog.bark(rex)               # what Python actually does: the object becomes 'self'

# 'self' is only a convention, but ALWAYS use the name self.
```

**Think first:** What error do you get if you write `def bark():` (no `self`) and call `rex.bark()`? Try it and read the message. It says "takes 0 positional arguments but 1 was given", because Python silently passed the object.

## Part 4: Methods, attributes, and the dot

```python
class Counter:
    def __init__(self, start=0):
        self.value = start             # state

    def increment(self, step=1):       # behavior that changes state
        self.value += step
        return self                    # returning self allows chaining (shown below)

    def reset(self):
        self.value = 0

    def is_zero(self):                 # behavior that reads state
        return self.value == 0

a = Counter()
b = Counter(100)
a.increment()
a.increment(5)
b.increment()
print(a.value, b.value)               # 6 101
print(a.is_zero(), b.is_zero())

a.increment().increment().increment() # chaining works because increment returns self
print(a.value)                         # 9

# Compare this class with Module 7's make_counter: same idea, clearer structure.
```

| Term | Meaning | Example |
|---|---|---|
| Class | blueprint | `Counter` |
| Object / instance | one thing from the blueprint | `a`, `b` |
| Attribute | data stored in an object | `a.value` |
| Method | function defined in a class | `a.increment()` |
| `__init__` | setup run on creation | `Counter(100)` |
| `self` | the current object | `self.value` |

## Part 5: Objects holding lists and dicts

```python
class Student:
    def __init__(self, name):
        self.name = name
        self.marks = {}               # dict of subject -> mark (created PER object)

    def add_mark(self, subject, mark):
        if not 0 <= mark <= 100:
            raise ValueError(f"mark must be 0-100, got {mark}")
        self.marks[subject] = mark

    def average(self):
        if not self.marks:
            return 0
        return sum(self.marks.values()) / len(self.marks)

    def best_subject(self):
        if not self.marks:
            return None
        return max(self.marks, key=self.marks.get)

ana = Student("Ana")
rafi = Student("Rafi")
ana.add_mark("Math", 90)
ana.add_mark("Physics", 75)
rafi.add_mark("Math", 60)

print(ana.average(), rafi.average())       # 82.5 60.0
print(ana.best_subject())                  # Math
print(ana.marks is rafi.marks)             # False: each has its own dict

try:
    ana.add_mark("Art", 150)
except ValueError as e:
    print("Rejected:", e)                  # the object protects its own data
```

**The shared-mutable trap, again:** never write `def __init__(self, marks={})`. It's the mutable default argument from Module 6, and every object would share one dict. Use `marks=None` and create the dict inside `__init__`.

## Part 6: Case studies

### Case 1: Bank account

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("starting balance cannot be negative")
        self.owner = owner
        self.balance = balance
        self.history = []                  # list of (type, amount)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount
        self.history.append(("deposit", amount))

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdrawal must be positive")
        if amount > self.balance:
            raise ValueError(f"insufficient funds: balance {self.balance}, requested {amount}")
        self.balance -= amount
        self.history.append(("withdraw", amount))

    def statement(self):
        print(f"--- {self.owner} ---")
        for kind, amount in self.history:
            print(f"{kind:<10}{amount:>8}")
        print(f"{'balance':<10}{self.balance:>8}")

acc = BankAccount("Ana", 1000)
acc.deposit(500)
acc.withdraw(200)
try:
    acc.withdraw(10_000)
except ValueError as e:
    print("Declined:", e)
acc.statement()
```

Compare it with the dict version in Part 1. The rules now live **with** the data.

### Case 2: Two objects interacting

```python
def transfer(source, target, amount):
    source.withdraw(amount)       # if this raises, the next line never runs: no money lost
    target.deposit(amount)

a = BankAccount("Ana", 500)
b = BankAccount("Rafi", 100)
transfer(a, b, 200)
print(a.balance, b.balance)       # 300 300
```

**Think:** What if `target.deposit` could fail *after* the withdrawal succeeded? How would you protect against losing money? (A good discussion for after Module 12.)

### Case 3: Rectangle (computing from state)

```python
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def scale(self, factor):
        self.width *= factor
        self.height *= factor

    def is_square(self):
        return self.width == self.height

r = Rectangle(3, 4)
print(r.area(), r.perimeter(), r.is_square())
r.scale(2)
print(r.width, r.height, r.area())
```

Notice `area` is *computed* from state, so it can never be out of sync with the width and height. Storing `self.area` separately would go stale when `scale` runs.

### Case 4: To-do list manager (objects inside a list)

```python
class Task:
    def __init__(self, task_id, title):
        self.id = task_id
        self.title = title
        self.done = False

    def complete(self):
        self.done = True

class TodoList:
    def __init__(self):
        self.tasks = []                 # a list of Task objects
        self._next_id = 1

    def add(self, title):
        task = Task(self._next_id, title)
        self._next_id += 1
        self.tasks.append(task)
        return task

    def find(self, task_id):
        for t in self.tasks:
            if t.id == task_id:
                return t
        return None

    def complete(self, task_id):
        task = self.find(task_id)
        if task is None:
            raise KeyError(f"no task with id {task_id}")
        task.complete()

    def pending(self):
        return [t for t in self.tasks if not t.done]

    def show(self):
        for t in self.tasks:
            print(f"[{'x' if t.done else ' '}] {t.id}. {t.title}")

todos = TodoList()
todos.add("Learn classes")
todos.add("Write tests")
todos.complete(1)
todos.show()
print(len(todos.pending()), "pending")
```

One object (`TodoList`) owns many other objects (`Task`). This is called **composition**, and it's how real programs are built.

### Case 5: Inventory with validation

```python
class Product:
    def __init__(self, name, price, stock=0):
        if price < 0:
            raise ValueError("price cannot be negative")
        self.name = name
        self.price = price
        self.stock = stock

    def sell(self, qty):
        if qty > self.stock:
            raise ValueError(f"only {self.stock} {self.name} left")
        self.stock -= qty
        return qty * self.price         # revenue from this sale

    def restock(self, qty):
        self.stock += qty

class Inventory:
    def __init__(self):
        self.products = {}              # name -> Product, for fast lookup

    def add_product(self, product):
        self.products[product.name] = product

    def sell(self, name, qty):
        product = self.products.get(name)
        if product is None:
            raise KeyError(f"unknown product: {name}")
        return product.sell(qty)

    def low_stock(self, threshold=5):
        return [p.name for p in self.products.values() if p.stock <= threshold]

    def total_value(self):
        return sum(p.price * p.stock for p in self.products.values())

inv = Inventory()
inv.add_product(Product("pen", 10, 100))
inv.add_product(Product("bag", 800, 3))
print(inv.sell("pen", 20))              # 200
print(inv.low_stock(), inv.total_value())
```

### Case 6: Objects and JSON (Module 10 meets classes)

JSON can't store objects directly, so convert to and from dicts.

```python
import json

class Student:
    def __init__(self, name, marks=None):
        self.name = name
        self.marks = marks if marks is not None else {}   # safe default

    def to_dict(self):
        return {"name": self.name, "marks": self.marks}

    @classmethod
    def from_dict(cls, data):           # an alternative constructor
        return cls(data["name"], data.get("marks"))

students = [Student("Ana", {"Math": 90}), Student("Rafi")]

text = json.dumps([s.to_dict() for s in students], indent=2)
print(text)

loaded = [Student.from_dict(d) for d in json.loads(text)]
print(loaded[0].name, loaded[0].marks)
```

`@classmethod` is explained properly in Module 12. For now, see that the class can build an object from a dict.

### Case 7: Game character (state changes over time)

```python
import random

class Character:
    def __init__(self, name, health=100, power=10):
        self.name = name
        self.health = health
        self.power = power

    def is_alive(self):
        return self.health > 0

    def attack(self, other):
        damage = random.randint(self.power // 2, self.power)
        other.health = max(0, other.health - damage)
        print(f"{self.name} hits {other.name} for {damage} (hp left: {other.health})")

hero = Character("Hero", power=15)
orc = Character("Orc", health=60, power=12)

while hero.is_alive() and orc.is_alive():
    hero.attack(orc)
    if orc.is_alive():
        orc.attack(hero)
print("Winner:", hero.name if hero.is_alive() else orc.name)
```

### Case 8: Aliasing: objects are shared by reference

```python
a = Counter(5)
b = a                       # NOT a copy: two names for one object
b.increment()
print(a.value)              # 6

c = Counter(a.value)        # a genuinely new object
c.increment()
print(a.value, c.value)

def bump(counter):          # functions can modify the object you pass in
    counter.increment(10)

bump(a)
print(a.value)              # 16
```

This is the same rule as lists and dicts in Module 7: assignment shares the object, and mutation changes it everywhere.

### Case 9: Printing an object (preview of Module 12)

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

p = Point(3, 4)
print(p)                    # <__main__.Point object at 0x...>: not helpful

class Point2(Point):        # inheritance preview: same data, plus a readable form
    def __str__(self):
        return f"Point({self.x}, {self.y})"

print(Point2(3, 4))         # Point(3, 4)
```

Module 12 teaches `__str__`, `__repr__`, class attributes, and more.

### Case 10: Class vs dict, a decision exercise

For each item, decide whether a **dict**, a **function**, or a **class** fits best, and why.

1. A one-off row from a JSON file that you only read.
2. A bank account that must never go negative.
3. A function that converts Celsius to Fahrenheit.
4. A game character with health, items, and actions.
5. A config of three settings.
6. A shopping cart with add, remove, and total behavior.

A rule of thumb: if you have **data plus rules or actions that must stay consistent**, use a class. For plain data, use a dict. For a pure calculation with no memory, use a function.

## Part 7: Debugging classes (reading errors)

```python
class Demo:
    def __init__(self, value):
        self.value = value
    def show(self):
        print(self.value)

# Predict the error for each, then check:
# Demo()                      # TypeError: missing required argument 'value'
# d = Demo(1); d.shw()        # AttributeError: no attribute 'shw'
# d.value()                   # TypeError: 'int' object is not callable
# Demo.show()                 # TypeError: missing 'self'
# print(value)                # NameError: you forgot 'self.' inside the class
```

| Symptom | Likely cause |
|---|---|
| `takes 1 positional argument but 2 were given` | forgot `self` in the method definition |
| `AttributeError: ... has no attribute 'x'` | never set `self.x`, or a typo, or a missing `self.` |
| `NameError` inside a method | wrote `value` instead of `self.value` |
| All objects change together | a shared mutable default, or a class-level list (Module 12) |
| Method returns `None` unexpectedly | forgot `return` |

## Thinking toolkit: designing a class

1. **Name the thing.** Use a singular noun: `Student`, `Account`, `Task`.
2. **List its state.** What must it remember? Those are the `self.` attributes.
3. **List its behaviors.** What can it do, or what can you ask it? Those are the methods.
4. **Decide the rules.** What states are invalid (negative balance, empty name)? Enforce them in `__init__` and the methods with `raise`.
5. **Separate stored from computed data.** Store only what can't be derived.
6. **Decide what the constructor needs.** Which values are required, and which have defaults?
7. **Think about who owns whom.** A `TodoList` has `Task`s. Prefer "has-a" (composition) before anything fancier.
8. **Test with two objects.** If creating a second object changes the first, you share state by accident.

## Common mistakes

- Forgetting `self` as the first parameter of a method.
- Forgetting `self.` when reading or writing an attribute (`balance += x` vs `self.balance += x`).
- Writing `def __init__(self): ... return something`. `__init__` must return nothing.
- Misspelling the dunders: `__init__` has two underscores on each side.
- Using a mutable default (`items=[]`) in `__init__`.
- Calling a method without parentheses (`acc.statement` does nothing, but `acc.statement()` runs it).
- Storing derived data that goes stale (`self.area` after the width changes).
- Treating `b = a` as a copy of an object.
- Putting `print` in methods that should `return`. Printing locks you out of reusing the result.
- Making a class when a function or dict is simpler. A class with only `__init__` and one method is often just a function.

## Mini tasks (`task11.py`)

For each task, create at least two objects and show that their states are independent.

1. **Predict and explain:** Write `Dog`, create `rex` and `bella`, call `rex.birthday()` twice, and print both ages. Write a one-line comment explaining why `bella` didn't change.
2. **`Temperature` class:** Store Celsius in `__init__`. Add `to_fahrenheit()` and `is_freezing()`. Make a method `warm_up(degrees)` that changes the state.
3. **`Circle` class:** Methods `area()`, `circumference()`, and `scale(factor)`. Reject a non-positive radius with `ValueError`.
4. **Upgrade the account:** Extend `BankAccount` with a minimum balance rule and a `last_transactions(n)` method. Write a loop that runs 10 random operations and prints each result, including declined ones.
5. **`Library` system:** `Book` (title, author, `is_borrowed`) and `Library` (a list of books with `add_book`, `borrow(title)`, `return_book(title)`, `available()`). Handle a missing title and an already-borrowed book with clear exceptions.
6. **Dict to class:** Take your Module 4 student list of dicts and rebuild it with a `Student` class and a `Classroom` class. Implement `average_by_dept()` and `top_student()`. Compare the two versions: which is easier to read, and which is easier to break?
7. **JSON persistence:** Save a `Classroom` to `classroom.json` and load it back, using `to_dict` and `from_dict` (Case 6). Handle a missing file.
8. **Aliasing check:** Make two names for one object, change it through one name, and explain what you see. Then use `copy.copy` and `copy.deepcopy` on an object that holds a list, and show the difference.
9. **Bug hunt:** Fix this class without running it first, then explain every bug:
   ```python
   class Cart:
       def __init__(items=[]):
           self.items = items
       def add(item):
           items.append(item)
       def total(self):
           for i in self.items:
               sum += i["price"]
   ```
10. **Bonus, `Stack` class:** `push`, `pop`, `peek`, `is_empty`, and `size`, backed by a list. Make `pop` on an empty stack raise a clear exception. Use it to check whether the brackets in `"{[()]}"` are balanced.
11. **Bonus, think:** In Module 7 you built `make_counter` with a closure, and here you built `Counter` as a class. Write down two things the class version does better and one thing the closure does more simply.

## Git checkpoint

```bash
git add .
git commit -m "Add module 11: OOP I, classes, objects, __init__, self"
git push
```

Say **next** for Module 12 (OOP II: class vs instance attributes, `__str__`, `__repr__`, `@classmethod`, `@staticmethod`, properties, and inheritance basics). If your bug-hunt answer or the dict-vs-class comparison feels unclear, paste it here for feedback.
