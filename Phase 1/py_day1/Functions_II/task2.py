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