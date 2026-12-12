def calculate_subtotal(items: list[dict]) -> float:
    return round(sum(item["qty"] * item["price"] for item in items), 2)


def apply_tax(subtotal: float, tax_rate: float) -> float:
    if tax_rate < 0 or tax_rate > 1:
        raise ValueError("tax_rate must be between 0 and 1")
    return round(subtotal * (1 + tax_rate), 2)


def generate_total(items: list[dict], tax_rate: float = 0.075) -> float:
    subtotal = calculate_subtotal(items)
    return apply_tax(subtotal, tax_rate)
