# --- 1A: simplest function: no input, no output value ---
def greet():
    print("Hello from a function!")

greet()          # the call; nothing runs until you do this
greet()          # reuse it as many times as you want

# --- 1B: one parameter ---
def greet_person(name):          # 'name' is a parameter
    print(f"Hello, {name}!")

greet_person("Ana")              # "Ana" is an argument
greet_person("Rafi")

# --- 1C: defining is not calling ---
def never_called():
    print("You will not see this")
# Nothing prints, because we never called it.

# --- 1D: a function must be defined BEFORE the line that calls it runs ---
# say_bye()          # NameError if called here, before the def below
def say_bye():
    print("Bye")
say_bye()            # fine