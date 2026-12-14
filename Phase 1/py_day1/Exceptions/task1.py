# --- 1A: a deliberate crash with three function layers ---
def parse_age(text):
    return int(text)              # ValueError happens here

def read_user(raw):
    age = parse_age(raw["age"])   # called from here
    return {"age": age}

def main():
    data = {"age": "20"}          # 20 = twenty, but "twenty" would cause a crash
    print(read_user(data))        # called from here

main()