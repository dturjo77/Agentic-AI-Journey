# --- 8A: prime checker ---
n = 29
for d in range(2, n):
    if n % d == 0:
        print(n, "is not prime, divisible by", d)
        break
else:                             # runs only if no break happened
    print(n, "is prime")

# --- 8B: search with not-found message ---
users = ["ana", "rafi", "mim"]
target = "sara"
for u in users:
    if u == target:
        print("Found!")
        break
else:
    print(target, "not found")