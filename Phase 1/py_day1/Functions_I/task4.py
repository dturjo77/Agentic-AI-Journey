# --- 5A: basic defaults ---
def power(base, exponent=2):
    return base ** exponent

print(power(5))        # 25  (default exponent)
print(power(5, 3))     # 125
print(power(2, exponent=10))
print("-" * 20)

# --- 5B: practical defaults ---
def greet(name, greeting="Hello", punctuation="!"):
    return f"{greeting}, {name}{punctuation}"

print(greet("Ana"))
print(greet("Ana", "Hi"))
print(greet("Ana", punctuation="?"))            # skip the middle one
print(greet("Ana", greeting="Welcome", punctuation="."))
print("-" * 20)

# def bad(a=1, b):   # SyntaxError: non-default argument follows default argument

# --- 5C: the mutable default trap (famous bug!) ---
def add_task_bad(task, tasks=[]):     # the list is created ONCE, at definition time
    tasks.append(task)
    return tasks

print(add_task_bad("a"))    # ['a']
print(add_task_bad("b"))    # ['a', 'b']   surprise! it remembered
print("-" * 20)

# Fix: use None as the default and create the list inside
def add_task(task, tasks=None):
    """Add a task to a list of tasks.

    task -- the task to add
    tasks -- the list of tasks (default: None)
    """
    if tasks is None:
        tasks = []
    tasks.append(task)
    return tasks

print(add_task("a"))        # ['a']
print(add_task("b"))        # ['b']
print(add_task.__doc__)