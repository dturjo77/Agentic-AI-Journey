# --- 3A: basic ---
def show_profile(**info):
    print(info, type(info))
    for key, value in info.items():
        print(f"{key}: {value}")

show_profile(name="Ana", age=21, city="Dhaka")

# --- 3B: unpack a dict INTO keyword arguments with ** ---
user = {"name": "Rafi", "age": 23}
show_profile(**user)                         # same as name="Rafi", age=23

def create_user(name, age, city="Unknown"):
    return {"name": name, "age": age, "city": city}
print(create_user(**user))                   # dict keys must match parameter names

# --- 3C: merge defaults with overrides ---
def make_config(**overrides):
    config = {"debug": False, "port": 8000, "host": "localhost"}
    config.update(overrides)                 # caller's values win
    return config

print(make_config())
print(make_config(debug=True, port=9000))

# --- 3D: the full parameter order ---
def everything(a, b=2, *args, key="k", **kwargs):
    print(a, b, args, key, kwargs)

everything(1)
everything(1, 5, 6, 7, key="z", x=10, y=20)
# Order rule: positional, defaults, *args, keyword-only, **kwargs

def tracked_print(*args, **kwargs):
    print("[LOG]", end=" ")
    print(*args, **kwargs)                   # pass everything through unchanged

tracked_print("hello", "world", sep="-", end="!\n")