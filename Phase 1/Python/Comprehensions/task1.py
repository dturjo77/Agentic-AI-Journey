# --- 1A: loop vs comprehension ---
squares_loop = []
for n in range(1, 6):
    squares_loop.append(n ** 2)

squares = [n ** 2 for n in range(1, 6)]    # same result, one line
print(squares_loop == squares)             # True
print(squares)                             # [1, 4, 9, 16, 25]

# --- 1B: transform each item ---
names = ["ana", "rafi", "mim"]
print([n.title() for n in names])          # ['Ana', 'Rafi', 'Mim']
print([len(n) for n in names])             # [3, 4, 3]
print([c.upper() for c in "abc"])          # works on any iterable

# --- 1C: convert types ---
raw = ["10", "20", "30"]
print([int(x) for x in raw])               # [10, 20, 30]
print(sum(int(x) for x in raw))            # 60 (generator, see Part 7)