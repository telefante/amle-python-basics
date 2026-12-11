"""Cafe orders: the refactored functions from the 4_Functions challenge."""

menu = {"coffee": 2.80, "tea": 2.20, "cake": 3.50, "sandwich": 5.90}


def format_price(amount):
    """Return amount as a price label with two decimal places."""
    return f"{amount:.2f} EUR"


def order_subtotal(order, menu):
    """Return the total price of the items in order."""
    subtotal = 0
    for item in order:
        subtotal += menu[item]
    return subtotal


def apply_loyalty_discount(amount, has_card, rate=0.10):
    """Return amount with the loyalty discount applied when has_card is True."""
    if has_card:
        return amount - amount * rate
    return amount


def receipt_line(name, order, menu, has_card):
    """Return one receipt line, reusing the functions above."""
    subtotal = order_subtotal(order, menu)
    total = apply_loyalty_discount(subtotal, has_card)
    return f"{name}: {len(order)} items, total {format_price(total)}"


if __name__ == "__main__":
    print(receipt_line("Anna", ["coffee", "cake", "coffee"], menu, True))
    print(receipt_line("Ben", ["tea", "sandwich"], menu, False))
    print(receipt_line("Cara", ["coffee", "sandwich", "cake", "tea"], menu, True))
