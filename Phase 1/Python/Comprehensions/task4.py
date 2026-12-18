# --- 4A: all pairs (like nested loops) ---
pairs = []
for x in [1, 2, 3]:
    for y in ["a", "b"]:
        pairs.append((x, y))

pairs2 = [(x, y) for x in [1, 2, 3] for y in ["a", "b"]]
print(pairs == pairs2)       # True

# --- 4B: flatten a list of lists ---
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [value for row in matrix for value in row]
print(flat)                  # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# --- 4C: build a matrix (comprehension inside comprehension) ---
table = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print(table)                 # [[1, 2, 3], [2, 4, 6], [3, 6, 9]]

# --- 4D: transpose ---
print([[row[c] for row in matrix] for c in range(3)])

# --- 4E: safe grid (fixes the Module 3 aliasing trap) ---
grid = [[0] * 3 for _ in range(3)]    # independent rows
grid[0][0] = 1
print(grid)                           # only the first row changed