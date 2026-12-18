# --- 7A: skip unwanted values ---
for n in range(1, 11):
    if n % 3 == 0:
        continue                # skip multiples of 3
    print(n, end=" ")
print()

# --- 7B: skip bad data, process good data ---
raw = ["10", "abc", "25", "", "7"]
total = 0
for item in raw:
    if not item.isdigit():        # "abc" and "" fail this test
        print("Skipping:", repr(item))
        continue
    total += int(item)
print("Total of valid:", total)