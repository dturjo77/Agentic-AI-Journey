def calculate_discount(price: float, percent: float = 10) -> float:
    """Return the price after applying a percentage discount.

    price   -- original price (>= 0)
    percent -- discount percentage, default 10
    """
    return price - price * percent / 100

print(calculate_discount(1000))
print(calculate_discount(1000, 25))
help(calculate_discount)                     # shows the docstring
print(calculate_discount.__doc__)
print("-" * 40)

def get_average(scores):
    return sum(scores) / len(scores) if scores else 0

def get_grade(avg):
    if avg >= 80: return "A"
    if avg >= 60: return "B"
    if avg >= 40: return "C"
    return "F"

def make_report(name, scores):
    avg = get_average(scores)               # calls another function
    return f"{name}: avg={avg:.1f}, grade={get_grade(avg)}"

print(make_report("Ana", [78, 85, 90]))
print(make_report("Mim", []))               # edge case handled