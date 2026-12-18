# Module 14: Type Hints, Pydantic, Modules and Packages, Virtual Environments

**Files:** create a folder `py_day1/m14/` for the early parts, then follow the project layout in Part 4. Each part has a **Think first** box, so write down your prediction before you run the code. Do Part 6 (virtual environments) first, because Pydantic needs it.

## Why it matters

Your Module 1 to 12 scripts live in single files and use only built-in tools. Real projects are bigger. They are split across many files, use third-party libraries, and need data from files and APIs that can't be trusted. These four tools solve those problems:

- **Type hints** document what a function expects and returns. Editors and checkers like `mypy` can then catch mistakes before you run anything.
- **Pydantic** checks data at runtime. Type hints alone are never enforced by Python, so Pydantic turns them into real validation of JSON, API responses, and user input (Modules 9 and 10).
- **Modules and packages** split code into files and folders you can import, so no single file becomes a 2,000-line mess.
- **Virtual environments** give each project its own libraries, so one project's installs can't break another's.

The capstone uses all four.

## Part 1: Type hints

**Concept:** A type hint is a label on a variable, parameter, or return value. It says what type you intend. **Python ignores hints when running your code.** They help humans, editors, and tools.

```python
# --- 1A: basic hints ---
name: str = "Ana"
age: int = 21
price: float = 9.99
active: bool = True

def greet(name: str, times: int = 1) -> str:     # parameter types and return type
    return ("Hello, " + name + "! ") * times

def log(message: str) -> None:                   # returns nothing
    print(message)

print(greet("Ana", 2))

# --- 1B: hints are NOT enforced at runtime ---
print(greet(123, "x"))      # runs and may misbehave: no hint error appears
# A checker such as mypy WOULD flag this call before you run it.
```

**Think first:** What does `greet(123, 2)` do when you run it? Does Python complain about `123` being an `int` instead of a `str`? (It fails because `"Hello, " + 123` is a `TypeError`. That error comes from the `+`, not from the hint.)

### Hints for collections and optional values

```python
# --- 1C: collections (Python 3.9+ lets you use the built-in names directly) ---
scores: list[int] = [90, 85, 70]
ages: dict[str, int] = {"Ana": 21, "Rafi": 23}
point: tuple[float, float] = (23.8, 90.4)
unique_ids: set[int] = {1, 2, 3}
rows: list[dict[str, str]] = [{"name": "Ana"}]      # a nested shape, like JSON

# --- 1D: "this OR that", and "this OR None" ---
def find_user(user_id: int) -> dict[str, str] | None:     # Python 3.10+: X | None
    users = {1: {"name": "Ana"}}
    return users.get(user_id)
```

In Python 3.10 and later, `Optional[X]` can be written as `X | None`. They mean the same thing  [docs.python](https://docs.python.org//3.12/library/typing.html). mypy's documentation describes `T | None` as an *optional type*  [mypy.readthedocs](https://mypy.readthedocs.io/en/latest/kinds_of_types.html). If you must support older Python, use `from typing import Optional, Union`.

```python
from typing import Any, Callable, Literal, TypedDict, Optional

# --- 1E: functions as arguments (Module 7) ---
def apply(func: Callable[[int], int], values: list[int]) -> list[int]:
    return [func(v) for v in values]

# --- 1F: fixed choices ---
def set_level(level: Literal["low", "medium", "high"]) -> None:
    print("level:", level)

# --- 1G: the shape of a dict (JSON-style data from Module 4) ---
class StudentDict(TypedDict):
    name: str
    marks: int

record: StudentDict = {"name": "Ana", "marks": 90}

# --- 1H: Any = "I give up", use rarely ---
def debug(value: Any) -> None:
    print(repr(value))

# --- 1I: hints on classes (Modules 11 and 12) ---
class Account:
    def __init__(self, owner: str, balance: float = 0.0) -> None:
        self.owner: str = owner
        self.balance: float = balance
        self.history: list[tuple[str, float]] = []

    def deposit(self, amount: float) -> None:
        self.balance += amount
        self.history.append(("deposit", amount))

    def last(self) -> tuple[str, float] | None:
        return self.history[-1] if self.history else None
```

### Checking hints with mypy

```bash
pip install mypy
mypy m14_hints.py
```

```python
def double(n: int) -> int:
    return n * 2

double("5")        # mypy: Argument 1 has incompatible type "str"; expected "int"

def first(items: list[str]) -> str:
    return items[0] if items else None    # mypy: returns "None", expected "str"
```

That second example is a **real bug found by hints**. The function sometimes returns `None`, but it promised `str`. The honest hint is `-> str | None`, and then every caller must handle `None`.

### Dataclasses: classes with less boilerplate

```python
from dataclasses import dataclass, field

@dataclass
class Student:
    name: str
    age: int
    marks: dict[str, int] = field(default_factory=dict)   # safe mutable default (Module 6 trap!)

    def average(self) -> float:
        return sum(self.marks.values()) / len(self.marks) if self.marks else 0.0

s = Student("Ana", 21, {"Math": 90})
print(s)                         # Student(name='Ana', age=21, marks={'Math': 90}): __repr__ for free
print(s == Student("Ana", 21, {"Math": 90}))   # True: __eq__ for free
```

`@dataclass` writes `__init__`, `__repr__`, and `__eq__` from your hints. It still **doesn't validate** values: `Student(123, "old")` is accepted. That gap is where Pydantic comes in.

## Part 2: Pydantic (validating data)

**Concept:** Pydantic is a third-party library. You describe the shape of your data as a class with type hints, and Pydantic **checks and converts** incoming data to match. If the data is wrong, it raises a detailed `ValidationError`. It is ideal for JSON from files and APIs, which Modules 9 and 10 showed can be messy.

Install it inside your virtual environment (Part 6):

```bash
pip install pydantic
```

```python
from pydantic import BaseModel, ValidationError

# --- 2A: your first model ---
class User(BaseModel):
    id: int
    name: str
    email: str | None = None          # optional, default None
    active: bool = True               # default value

u = User(id=1, name="Ana")
print(u)                              # id=1 name='Ana' email=None active=True
print(u.name, u.active)

# --- 2B: automatic conversion (Pydantic's default "lax" mode) ---
u2 = User(id="42", name="Rafi", active="yes")     # strings converted
print(u2.id, type(u2.id))             # 42 <class 'int'>
print(u2.active)                      # True

# --- 2C: errors are collected and explained ---
try:
    User(id="abc", name=None)
except ValidationError as e:
    print(e.error_count(), "problems")
    for err in e.errors():
        print(err["loc"], "->", err["msg"])
```

Each error says **where** (`loc`), **what** (`msg`), and the error `type`. Compare that to your hand-written `validate_student` from Module 10, which took about 20 lines per model.

### Converting to and from dicts and JSON

```python
data = {"id": 1, "name": "Ana", "email": "ana@x.com"}

user = User.model_validate(data)                  # dict -> validated object
print(user.model_dump())                          # object -> dict
print(user.model_dump_json(indent=2))             # object -> JSON text

raw_json = '{"id": 2, "name": "Rafi"}'
user2 = User.model_validate_json(raw_json)        # JSON text -> validated object

print(user.model_dump(exclude={"email"}))         # leave out some fields
print(user.model_dump(exclude_none=True))         # drop None values
```

`model_dump()` returns a plain dictionary of the model's fields and values. In Pydantic v2 these are the methods to use. Many older tutorials show `.dict()`, `.json()`, and `parse_obj()` from v1, which are deprecated. [pydantic](https://pydantic.dev/docs/validation/2.0/usage/models/)

### Constraints with `Field`

```python
from pydantic import BaseModel, Field

class Product(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    price: float = Field(gt=0)                       # greater than 0
    stock: int = Field(default=0, ge=0)              # greater than or equal to 0
    tags: list[str] = Field(default_factory=list)    # fresh list per object (Module 6 trap solved)

try:
    Product(name="", price=-5)
except ValidationError as e:
    for err in e.errors():
        print(err["loc"], err["msg"])
```

### Custom validation

Custom rules use the `@field_validator` decorator. [documentation.suse](https://documentation.suse.com/sbp/devel-tools/pdf/SBP-pydantic_en.pdf)

```python
from pydantic import BaseModel, field_validator, model_validator

class Student(BaseModel):
    name: str
    marks: dict[str, float]

    @field_validator("name")
    @classmethod
    def clean_name(cls, value: str) -> str:
        value = " ".join(value.split()).title()      # Module 4 string skills
        if not value:
            raise ValueError("name cannot be blank")
        return value

    @field_validator("marks")
    @classmethod
    def marks_in_range(cls, value: dict[str, float]) -> dict[str, float]:
        bad = {k: v for k, v in value.items() if not 0 <= v <= 100}
        if bad:
            raise ValueError(f"marks out of range: {bad}")
        return value

    def average(self) -> float:                      # models can have normal methods too
        return sum(self.marks.values()) / len(self.marks) if self.marks else 0.0

s = Student(name="  ana   RAHMAN ", marks={"Math": "90", "Physics": 75})
print(s.name, s.marks, s.average())                  # cleaned name; "90" became 90.0

class DateRange(BaseModel):
    start: int
    end: int

    @model_validator(mode="after")                   # rule involving several fields
    def check_order(self):
        if self.end < self.start:
            raise ValueError("end must not be before start")
        return self
```

### Nested models (JSON shapes from Module 4)

```python
class Address(BaseModel):
    city: str
    zip: str | None = None

class Employee(BaseModel):
    name: str
    skills: list[str] = []                 # Pydantic copies defaults, so this one is safe
    address: Address | None = None

payload = {
    "name": "Ana",
    "skills": ["Python", "SQL"],
    "address": {"city": "Dhaka"},
}
emp = Employee.model_validate(payload)
print(emp.address.city)                    # attribute access, no more ["address"]["city"]
print(emp.model_dump())                    # back to nested dicts

# Errors point to the exact nested location:
try:
    Employee.model_validate({"name": "Rafi", "address": {"zip": 1234}})
except ValidationError as e:
    print([err["loc"] for err in e.errors()])   # [('address', 'city')]
```

**Think first:** Pydantic accepts `"90"` for a `float` field but rejects `"abc"`. What does that tell you about its approach? Would you want strict rejection of `"90"` for a financial app? (Look up `strict` mode in the Pydantic docs.)

### Dict vs dataclass vs Pydantic

| Feature | `dict` | `@dataclass` | Pydantic `BaseModel` |
|---|---|---|---|
| Typo-safe attributes | no | yes | yes |
| Validates data | no | no | **yes** |
| Converts types (`"5"` to `5`) | no | no | **yes** |
| Parses JSON directly | via `json` | via `json` | **built in** |
| Extra install | none | none | `pip install pydantic` |
| Best for | quick, trusted data | simple internal records | external or untrusted data |

## Part 3: Modules and packages

**Concept:**

- A **module** is a single `.py` file you can import.
- A **package** is a folder of modules, usually with an `__init__.py` file marking it as a package.
- **`import`** loads another file's names so you can use them.

### Making and importing a module

Create `m14/mathtools.py`:

```python
# mathtools.py
"""Small math helpers."""

PI = 3.14159

def area_circle(radius: float) -> float:
    return PI * radius ** 2

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    return all(n % d for d in range(2, int(n ** 0.5) + 1))

def _private_helper() -> None:          # leading _ means "internal"
    ...

if __name__ == "__main__":              # runs only when this file is executed directly
    print("Running mathtools directly")
    print(area_circle(2), is_prime(7))
```

Create `m14/use_math.py` in the same folder:

```python
# Different ways to import. Each one is useful in different situations.
import mathtools                              # use as mathtools.area_circle(2)
from mathtools import area_circle, is_prime   # use names directly
from mathtools import area_circle as circle_area   # rename on import
import mathtools as mt                        # short alias

print(mathtools.PI)
print(area_circle(3), is_prime(11), mt.PI)

# Standard library modules work the same way
import math, random, json, datetime, pathlib, collections
from collections import Counter, defaultdict

# AVOID: from mathtools import *   (pollutes your namespace, hides where names come from)
```

**`if __name__ == "__main__":`** Python sets `__name__` to `"__main__"` when you **run** a file, and to the module's name when it's **imported**. Importing `mathtools` therefore doesn't execute the demo code at the bottom. This is why Module 6 recommended a `main()` function.

**Think first:** Run `python mathtools.py`, then run `python use_math.py`. In which case does the line "Running mathtools directly" appear? Why?

### How Python finds modules

```python
import sys
print(sys.path)           # the list of folders Python searches, in order
print(mathtools.__file__) # exactly where it was loaded from
```

Python searches the script's folder first, then the standard library and installed packages. This leads to a classic bug:

```python
# If you create a file named random.py, json.py, or email.py in your project,
# `import random` loads YOUR file instead of the standard library.
# Symptom: AttributeError: partially initialized module 'random' has no attribute 'randint'
# Fix: rename your file (use names like random_utils.py) and delete the __pycache__ folder.
```

### Packages

Layout:

```
m14/
├── app.py
└── shapes/                  <- a package (folder)
    ├── __init__.py          <- marks it as a package; can be empty
    ├── circle.py
    ├── rectangle.py
    └── utils/
        ├── __init__.py
        └── formatting.py
```

`shapes/circle.py`:

```python
import math

def area(radius: float) -> float:
    return math.pi * radius ** 2
```

`shapes/rectangle.py`:

```python
def area(width: float, height: float) -> float:
    return width * height
```

`shapes/utils/formatting.py`:

```python
def money(value: float) -> str:
    return f"{value:,.2f} BDT"
```

`shapes/__init__.py` (optional convenience, runs when the package is imported):

```python
from .circle import area as circle_area           # relative import: "from this package"
from .rectangle import area as rectangle_area

__all__ = ["circle_area", "rectangle_area"]       # what `from shapes import *` exposes
```

`app.py`:

```python
import shapes
from shapes import circle, rectangle
from shapes.utils.formatting import money

print(shapes.circle_area(2))           # via __init__.py
print(circle.area(2), rectangle.area(3, 4))
print(money(1234567.891))
```

| Style | Example | Use when |
|---|---|---|
| Absolute import | `from shapes.utils.formatting import money` | default choice, clear everywhere |
| Relative import | `from .circle import area` / `from ..core import x` | modules inside the same package |

Relative imports work **only inside a package**. If you run a file inside a package directly (`python shapes/circle.py`), relative imports fail with `ImportError: attempted relative import with no known parent package`. Run from the project root instead:

```bash
python -m shapes.circle      # -m runs it as part of the package
python app.py
```

### Circular imports

```python
# a.py:  from b import fb   (and b.py: from a import fa)  -> ImportError
```

If two modules import each other, you usually have a design problem. Fix it by moving shared code into a third module, or by importing inside the function that needs it.

## Part 4: Project layout (putting it together)

```
task_manager/
├── .venv/                  <- virtual environment (NOT committed)
├── .gitignore
├── requirements.txt
├── README.md
├── main.py                 <- entry point: just starts the app
├── taskmgr/                <- your package
│   ├── __init__.py
│   ├── models.py           <- data shapes (Pydantic)
│   ├── storage.py          <- reading and writing JSON files
│   └── service.py          <- business logic
└── tests/
    └── test_models.py
```

**One responsibility per module** is the principle: models describe data, storage handles files, and service holds the rules.

`taskmgr/models.py`:

```python
from datetime import date
from typing import Literal

from pydantic import BaseModel, Field, field_validator


class Task(BaseModel):
    id: int = Field(gt=0)
    title: str = Field(min_length=1, max_length=100)
    priority: Literal["low", "medium", "high"] = "medium"
    done: bool = False
    due: date | None = None
    tags: list[str] = Field(default_factory=list)

    @field_validator("title")
    @classmethod
    def clean_title(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("title cannot be blank")
        return value
```

`taskmgr/storage.py`:

```python
import json
from pathlib import Path

from pydantic import ValidationError

from .models import Task


def load_tasks(path: Path) -> list[Task]:
    """Load and validate tasks. Invalid records are reported and skipped."""
    if not path.exists():
        return []
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise ValueError(f"{path} is corrupted: {e}") from e

    tasks: list[Task] = []
    for index, item in enumerate(raw):
        try:
            tasks.append(Task.model_validate(item))
        except ValidationError as e:
            print(f"record {index} skipped: {e.error_count()} problem(s)")
    return tasks


def save_tasks(path: Path, tasks: list[Task]) -> None:
    data = [t.model_dump(mode="json") for t in tasks]    # mode="json" turns dates into strings
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    tmp.replace(path)                                    # safe write, Module 9 style
```

`taskmgr/service.py`:

```python
from pathlib import Path

from .models import Task
from .storage import load_tasks, save_tasks


class TaskService:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.tasks: list[Task] = load_tasks(path)

    def add(self, title: str, **fields) -> Task:
        new_id = max((t.id for t in self.tasks), default=0) + 1
        task = Task(id=new_id, title=title, **fields)       # validation happens here
        self.tasks.append(task)
        save_tasks(self.path, self.tasks)
        return task

    def complete(self, task_id: int) -> None:
        for task in self.tasks:
            if task.id == task_id:
                task.done = True
                save_tasks(self.path, self.tasks)
                return
        raise KeyError(f"no task with id {task_id}")

    def pending(self) -> list[Task]:
        return [t for t in self.tasks if not t.done]
```

`taskmgr/__init__.py`:

```python
from .models import Task
from .service import TaskService

__all__ = ["Task", "TaskService"]
```

`main.py`:

```python
from pathlib import Path

from pydantic import ValidationError
from taskmgr import TaskService

def main() -> None:
    service = TaskService(Path(__file__).parent / "tasks.json")
    try:
        service.add("  Write report  ", priority="high", tags=["work"])
        service.add("", priority="urgent")           # two validation errors
    except ValidationError as e:
        for err in e.errors():
            print("Invalid:", err["loc"], err["msg"])
    for t in service.pending():
        print(t.id, t.title, t.priority)

if __name__ == "__main__":
    main()
```

Run it from the `task_manager/` folder with `python main.py`.

## Part 5: Testing your package quickly

`tests/test_models.py`:

```python
import pytest
from pydantic import ValidationError
from taskmgr.models import Task

def test_title_is_stripped():
    assert Task(id=1, title="  hi ").title == "hi"

def test_blank_title_rejected():
    with pytest.raises(ValidationError):
        Task(id=1, title="   ")

def test_bad_priority_rejected():
    with pytest.raises(ValidationError):
        Task(id=1, title="x", priority="urgent")
```

```bash
pip install pytest
python -m pytest
```

Run it from the project root. That is also why the package layout matters: `from taskmgr.models import Task` works because the root folder is on the path.

## Part 6: Virtual environments

**Concept:** A virtual environment is a private folder containing its own Python and its own installed packages. Without one, every `pip install` goes into your system Python, and two projects needing different versions of the same library will conflict. With one, each project is isolated. The module used to create and manage virtual environments is called `venv`. [docs.python](https://docs.python.org/3/tutorial/venv.html)

### Create, activate, install

Run these in your project folder:

```bash
# 1. Create (the folder name .venv is the common convention)
python -m venv .venv            # Linux/macOS; use `py -m venv .venv` on Windows [18]

# 2. Activate
.venv\Scripts\activate          # Windows cmd [16]
.\.venv\Scripts\Activate.ps1    # Windows PowerShell [19]
source .venv/bin/activate       # Linux/macOS [19]

# 3. Your prompt now starts with (.venv). Install into this environment only.
python -m pip install pydantic pytest

# 4. Inspect
python -m pip list
which python                    # Linux/macOS: should point inside .venv
where python                    # Windows
```

A virtual environment is activated through a script in its `bin` folder on POSIX or its `Scripts` folder on Windows. If PowerShell refuses to run the activation script, use `cmd` instead, or allow scripts for your user with `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. [docs.python](https://docs.python.org/3/library/venv.html)

Run `python -m pip` rather than plain `pip`. It guarantees pip belongs to the Python you're actually using.

### Save and rebuild an environment

```bash
python -m pip freeze > requirements.txt     # record exact versions [16]
deactivate                                  # leave the environment
```

`pip freeze` lists installed packages in the format `pip install` expects, and the common convention is to put that list in `requirements.txt`. A fresh copy of the project, or a new computer, rebuilds the environment like this: [docs.python](https://docs.python.org/3/tutorial/venv.html)

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

### What goes into Git

```
# .gitignore
.venv/
__pycache__/
*.pyc
.env
tasks.json
```

Commit `requirements.txt` but never `.venv/`. The environment is rebuilt from the requirements file, and it can contain thousands of files. Never commit `.env` files, which hold secrets such as API keys.

**Think first:** You install `pydantic` while the environment is **not** activated. Where did it go? Then you run your script from the activated terminal and get `ModuleNotFoundError: No module named 'pydantic'`. What happened, and how would you check which Python is running? (Print `sys.executable`.)

### Environment pitfalls

| Symptom | Likely cause | Fix |
|---|---|---|
| `ModuleNotFoundError` for an installed library | installed in a different Python | activate `.venv`, use `python -m pip install`, check `sys.executable` |
| Prompt lacks `(.venv)` | not activated | run the activate script again |
| VS Code ignores the environment | wrong interpreter selected | `Ctrl+Shift+P`, then "Python: Select Interpreter", and choose `.venv` |
| Moved or renamed the project folder and it broke | venvs hold absolute paths | delete `.venv` and recreate it from `requirements.txt` |
| Teammate gets different results | different library versions | share a pinned `requirements.txt` |

## Part 7: Case studies

### Case 1: Validate an API response (Module 9 meets Pydantic)

```python
import json
import urllib.request

from pydantic import BaseModel, ValidationError

class Geo(BaseModel):
    lat: float
    lng: float

class Address(BaseModel):
    city: str
    geo: Geo

class ApiUser(BaseModel):
    id: int
    name: str
    email: str
    address: Address

def fetch_users() -> list[ApiUser]:
    url = "https://jsonplaceholder.typicode.com/users"
    with urllib.request.urlopen(url, timeout=10) as response:
        raw = json.loads(response.read().decode("utf-8"))
    return [ApiUser.model_validate(item) for item in raw]    # extra fields are ignored by default

try:
    users = fetch_users()
    print(users[0].address.geo.lat)         # typed, autocompleted attribute access
except ValidationError as e:
    print("API changed shape:", e.error_count(), "errors")
```

When an API changes its shape, you get a clear error at the **boundary**, rather than a confusing `KeyError` 200 lines later.

### Case 2: Config loader with environment overrides

```python
import os
from pydantic import BaseModel, Field

class Settings(BaseModel):
    app_name: str = "TaskManager"
    debug: bool = False
    port: int = Field(default=8000, ge=1, le=65535)
    api_key: str | None = None

def load_settings() -> Settings:
    env = {
        "debug": os.environ.get("APP_DEBUG"),
        "port": os.environ.get("APP_PORT"),
        "api_key": os.environ.get("APP_API_KEY"),
    }
    env = {k: v for k, v in env.items() if v is not None}     # only set variables
    return Settings.model_validate(env)                       # strings "true", "9000" are converted

print(load_settings())
```

Environment variables are always strings. Pydantic converts `"true"` and `"9000"` for you. For bigger projects, the `pydantic-settings` package automates this.

### Case 3: Type hints finding a real bug

```python
def average(scores: list[int]) -> float:
    return sum(scores) / len(scores)

def best_name(students: dict[str, int]) -> str:
    return max(students, key=students.get) if students else None   # mypy: returns None, not str
```

Run `mypy` on this. Then decide: should `best_name([])` return `None`, or raise an exception? Both are valid designs, and the hint forces you to decide **explicitly** (Module 8 thinking).

### Case 4: Splitting a messy script into modules

You have one 300-line file that fetches data, cleans it, calculates statistics, and prints a report. Refactor it:

1. `fetch.py` has `get_data() -> list[dict]`.
2. `clean.py` has `clean(rows: list[dict]) -> list[Record]`.
3. `stats.py` has `summarise(records: list[Record]) -> Summary`.
4. `report.py` has `render(summary: Summary) -> str`.
5. `main.py` wires them: `print(render(summarise(clean(get_data()))))`.

Each module is now testable on its own. Swapping a CSV source for an API changes only `fetch.py`.

### Case 5: Shadowing bug

```python
# project/
#   random.py      <- you created this file for "random utilities"
#   game.py        <- import random; random.randint(1, 6)
```

**Predict the error** before running. Then write the fix and a rule you will follow for naming files. (The error is an `AttributeError`, because Python imports your `random.py` instead of the standard one. Rename your file.)

### Case 6: Pydantic as a gatekeeper for user input

```python
from pydantic import BaseModel, Field, ValidationError, field_validator

class Signup(BaseModel):
    username: str = Field(min_length=3, max_length=20, pattern=r"^[a-z0-9_]+$")
    age: int = Field(ge=13, le=120)
    password: str = Field(min_length=8)

    @field_validator("password")
    @classmethod
    def strong(cls, v: str) -> str:
        if not any(c.isdigit() for c in v) or not any(c.isupper() for c in v):
            raise ValueError("password needs a digit and an uppercase letter")
        return v

def ask() -> Signup:
    while True:
        try:
            return Signup(username=input("username: "),
                          age=input("age: "),            # a string, converted by Pydantic
                          password=input("password: "))
        except ValidationError as e:
            for err in e.errors():
                print(f"  {err['loc'][0]}: {err['msg']}")

signup = ask()
print("welcome", signup.username)
```

### Case 7: Reproducible environment drill

Do this as an exercise, with every command typed by you:

1. Create `drill1/` with its own `.venv`. Install `pydantic==2.*` and run a script that prints `pydantic.VERSION`.
2. Create `drill2/` with a fresh `.venv`. Install `requests` only.
3. In `drill2`, try `import pydantic`. Predict the result (`ModuleNotFoundError`), and explain why that **proves** the isolation works.
4. Freeze `drill1` to `requirements.txt`, delete `.venv`, rebuild from the file, and confirm your script still runs.

## Thinking toolkit

1. **Hints are communication.** Write them where a reader would otherwise ask "what is this?": function signatures, class attributes, and container contents.
2. **Validate at the boundary.** Trust data once it passes through Pydantic at the entrance (file, API, user input). Don't re-check it everywhere inside.
3. **Pick the lightest tool.** Use a plain `dict` for throwaway data, a `dataclass` for trusted internal records, and Pydantic for external data.
4. **One module, one job.** If you can't describe a file in one sentence without "and", split it.
5. **Make dependencies point one way.** Models depend on nothing, storage depends on models, and service depends on both. Circular imports signal tangled responsibilities.
6. **Never share the global Python.** One project, one environment, one `requirements.txt`.
7. **Name files carefully.** Avoid standard-library names such as `random`, `json`, `email`, `test`, and `types`.
8. **When imports fail, ask which Python is running.** `sys.executable` and `sys.path` answer most "module not found" mysteries.

## Common mistakes

- Believing that type hints stop wrong types at runtime. They don't.
- Using `Optional[int]` without handling `None`, or writing `-> str` when `None` is possible.
- Using Pydantic v1 syntax (`.dict()`, `.json()`, `@validator`) with v2. Use `model_dump()`, `model_dump_json()`, and `@field_validator`.
- Forgetting `@classmethod` under `@field_validator`.
- Accepting Pydantic's string coercion without checking whether strict behavior is needed.
- Mutating a validated model and assuming it re-validates. By default, assignment is **not** re-checked.
- Naming a file after a library (`pydantic.py`, `random.py`).
- Forgetting `__init__.py` in a package folder. Some tools tolerate this, but relative imports and tooling work best with it.
- Running a file inside a package directly, so relative imports break. Use `python -m package.module` from the project root.
- Running `pip install` with no environment activated.
- Committing `.venv/`, `__pycache__/`, or `.env` to Git.
- Writing `from module import *`.
- Updating packages without updating `requirements.txt`.

## Mini tasks

1. **Hint your old code:** Take five functions from Modules 6 to 8 and add full type hints, including `| None` where it fits. Run `mypy` and fix every complaint.
2. **Dataclass vs Pydantic:** Build a `Book` as a dataclass and as a Pydantic model. Feed both `Book("Python", "two hundred")`-style bad data. Write down which one catches it and which one doesn't.
3. **Validator lab:** A `Product` model that title-cases `name`, requires `price > 0`, and rejects duplicate tags (a `field_validator` on a `list[str]`). Write 5 valid and 5 invalid inputs, and print all error locations and messages for each invalid one.
4. **Nested JSON:** Take the `company` dict from Module 4 and create Pydantic models that parse it (`Company`, `Address`, `Geo`, `Employee`, `Contact`). Make missing emails valid by using `| None`.
5. **Round trip:** `model_dump_json()` your `Company` to a file, load it with `model_validate_json()`, and assert that the two objects are equal.
6. **Package build:** Create the `shapes` package from Part 3 with a `square.py` and a `triangle.py`. Add a `report.py` that imports from the others, and demonstrate both absolute and relative imports. Then deliberately cause the "no known parent package" error and fix it with `-m`.
7. **Task Manager:** Recreate the Part 4 project. Add `delete`, `by_priority(level)`, and `overdue(today)` to `TaskService`. Write at least six `pytest` tests, including invalid inputs.
8. **Environment drill:** Complete Case 7 and write the exact commands you used into `README.md`.
9. **Git setup:** Add `.gitignore`, commit the project without `.venv`, clone it into a fresh folder, rebuild the environment from `requirements.txt`, and run the tests. If anything fails, find out why.
10. **Bonus, API pipeline:** Fetch `/posts` and `/users` from JSONPlaceholder, validate both with Pydantic models, and produce `{user_name: number_of_posts}` as a typed `dict[str, int]`. Cache the result to a JSON file (Module 9, Case 8).
11. **Bonus, think hard:** Python lets `a: int = "hello"` run fine, but Pydantic raises an error for the equivalent field. In three sentences, explain what a type hint is, what Pydantic does with the same information, and when you would pay the cost of validating.

## Git checkpoint

```bash
git add .
git commit -m "Add module 14: type hints, pydantic, packages, virtual environments"
git push
```

Make sure `.venv/` is listed in `.gitignore` before you run `git add .`. If it's already tracked, remove it with `git rm -r --cached .venv`.

Say **next** for Module 13, the **Capstone** that combines everything. The Task Manager layout in Part 4 is a good starting skeleton. Or paste your `mypy` output or your `ValidationError` messages if you'd like help reading them.
