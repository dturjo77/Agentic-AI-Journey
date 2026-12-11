# --- 6A: search and stop at first match ---
numbers = [3, 7, 12, 5, 20, 9]
for n in numbers:
    if n % 2 == 0:
        print("First even number:", n)
        break                     # no need to check the rest


# --- 6B: "while True" with break (menu/retry pattern) ---
while True:
    cmd = input("Command (hi/quit): ").strip().lower()
    if cmd == "quit":
        print("Bye")
        break
    elif cmd == "hi":
        print("Hello!")
    else:
        print("Unknown command")