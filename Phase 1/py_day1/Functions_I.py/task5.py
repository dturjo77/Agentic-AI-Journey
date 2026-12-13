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