text = "  Hello, World!  "

# --- 2A: case and whitespace ---
print(text.strip())         # remove spaces from both ends
print(text.lstrip(), "|")   # left only
print(text.rstrip(), "|")   # right only
print("hello".upper(), "HELLO".lower())
print("hello world".title())        # Hello World
print("hello".capitalize())         # Hello
print("Hello".swapcase())           # hELLO
print("-" * 20)

# --- 2B: searching ---
s = "banana"
print(s.find("an"))         # 1   (index of first match, -1 if none)
print(s.rfind("an"))        # 3   (last match)
print(s.index("na"))        # 2   (like find, but ValueError if none)
print(s.count("a"))         # 3
print(s.startswith("ba"), s.endswith("na"))
print("-" * 20)

# --- 2C: replace, split, join ---
print("a-b-c".replace("-", "+"))        # a+b+c
words = "the quick brown fox".split()   # split on any whitespace
print(words)                            # ['the', 'quick', 'brown', 'fox']
print("a,b,c".split(","))               # ['a', 'b', 'c']
print("a,b,c".split(",", 1))            # ['a', 'b,c'], max one split
print("-".join(words))                  # the-quick-brown-fox
print("".join(["a", "b", "c"]))         # abc
print("line1\nline2".splitlines())       # ['line1', 'line2']
print("-" * 20)

# --- 2D: checking content ---
print("123".isdigit(), "12a".isdigit())
print("abc".isalpha(), "abc1".isalnum())
print("   ".isspace(), "Hello".istitle())
print("hello".islower(), "HELLO".isupper())
print('-' * 20)

# --- 2E: padding and alignment ---
print("7".zfill(3))              # 007
print("hi".center(11, "*"))      # ****hi****
print("hi".ljust(6, ".") + "|")  # hi....|
print("hi".rjust(6, ".") + "|")  # ....hi|