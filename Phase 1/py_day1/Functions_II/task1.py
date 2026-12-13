# --- 1A: local vs global ---
x = "global"

def show():
    x = "local"          # a NEW local variable; does not touch the global one
    print("inside:", x)

show()
print("outside:", x)     # global
print("-" * 20)

# --- 1B: reading a global is fine ---
rate = 0.15
def add_tax(price):
    return price * (1 + rate)     # reads global 'rate' (found by LEGB)
print(add_tax(100))
print("-" * 20)

# --- 1C: locals disappear after the function ends ---
def make_temp():
    temp = 42
    return temp
make_temp()
# print(temp)            # NameError: 'temp' only existed inside the function
print("-" * 20)

# --- 1D: the UnboundLocalError trap ---
counter = 0
def increment_bad():
    counter = counter + 1        # Python sees the assignment, so 'counter' is local;
                                 # but it is read before it has a value
# increment_bad()                # UnboundLocalError
print("-" * 20)

# --- 1E: the global keyword (works, but avoid it) ---
counter = 0
def increment_global():
    global counter
    counter += 1
increment_global(); increment_global()
print(counter)                   # 2
print("-" * 20)

# --- 1F: better: pass in, return out ---
def increment(value):
    return value + 1
counter = increment(counter)
print(counter)                   # 3
print("-" * 20)

# --- 1G: shadowing built-ins (a classic bug) ---
nums = [3, 1, 2]
# sum = 10                       # now 'sum' is your int, not the built-in function
# print(sum(nums))               # TypeError: 'int' object is not callable
del_example = None               # (if you did shadow it: restart or `del sum`)

print("-" * 20)

# --- 1H: enclosing scope ---
def outer():
    message = "from outer"       # enclosing variable
    def inner():
        print(message)           # inner finds it through E in LEGB
    inner()
outer()
print("-" * 20)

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
print("-" * 50)
print("-" * 50)

# Puzzle 1
x = 5
def f():
    x = 10
f()
print(x)               # 5

# Puzzle 2
items = [1, 2]
def g():
    items.append(3)    # no assignment to the NAME 'items'
g()
print(items)           # [1,2,3]  (why no error? you are mutating, not rebinding)

# Puzzle 3
items = [1, 2]
def h():
    items = [9, 9]     # creates a new local name
h()
print(items)           # [1,2]

# Puzzle 4
def k():
    for i in range(3):
        pass
    print(i)           # 0  (do loop variables survive the loop?)
k()