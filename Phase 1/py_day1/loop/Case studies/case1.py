rows = [
    {"name": "Ana",  "price": "120"},
    {"name": "Rafi", "price": "N/A"},
    {"name": "",     "price": "80"},
    {"name": "Mim",  "price": "200"},
]

clean = []
total = 0
for row in rows:
    if not row["name"]:                  # empty name -> skip
        continue
    if not row["price"].isdigit():       # bad price -> skip
        continue
    price = int(row["price"])
    clean.append({"name": row["name"], "price": price})
    total += price

print(clean)
print("Total:", total)