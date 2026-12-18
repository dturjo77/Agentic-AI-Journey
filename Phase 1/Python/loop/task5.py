# --- 5A: counter loop ---
count = 1
while count <= 5:
    print("Count:", count)
    count += 1                    # forget this line -> infinite loop

# --- 5B: input validation (very common real use) ---
age = int(input("Enter age (1-120): "))
while age < 1 or age > 120:
    print("Invalid!")
    age = int(input("Enter age (1-120): "))
print("Accepted:", age)

# --- 5C: sentinel loop (stop when user types a special value) ---
total = 0
entry = input("Add a number (or 'done'): ")
while entry != "done":
    total += float(entry)
    entry = input("Add a number (or 'done'): ")
print("Sum:", total)