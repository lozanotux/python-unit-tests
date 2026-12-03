def calculate_total(products: list, discount: float) -> tuple[float, float, float]:
    """
    Calculate total price from a list of products appliying a discount.

    Args:
        products (list): list of products
        discount (float): value of discoun (value must be between 0 and 1, ej: 0.1 for 10%)

    Returns:
        tuple: (total, total with discount applied, amount of discount)

    Raises:
        ValueError: if the discount value is out of range
    """
    if not 0 <= discount <= 1:
        raise ValueError("Discount value must be between 0 and 1")

    total = sum(product["price"] for product in products)
    discount_value = round(total * discount, 2)
    new_total = round(total * (1 - discount), 2)

    return total, new_total, discount_value