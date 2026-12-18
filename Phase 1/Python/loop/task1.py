# --- 1A: loop over a list ---

fruits = ["apple", "banana", "cherry", "mango"]
for fu in fruits:
    print(f"I like {fu}!")


# --- 1B: loop over a string (each character) ---

for ch in "I am a Multi-Milionear":
    print(ch, end="")


# --- 1C: accumulator pattern (the most common loop pattern) ---

numbers = [4,8,14,56,7,8,9,10]
total = 0
for t in numbers:
    total += t

print("total:", total)
print("average:", total / len(numbers))
