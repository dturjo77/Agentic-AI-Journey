# --- 4A: multiplication table ---
for i in range(1, 4):
    for j in range(1, 4):
        print(i * j, end="\t")    # \t is a tab
    print() 

# --- 4B: star pattern ---
for row in range(5, 0, -1):
    print("*" * row)

# --- 4C: list of lists (like a table) ---
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for row in matrix:
    for value in row:
        print(value, end=" ")
    print()