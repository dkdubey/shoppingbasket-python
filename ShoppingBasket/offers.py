from decimal import Decimal
from collections import Counter

def apple_discount(basket, details):
    count = basket["Apples"]
    if count > 0:
        discount_per = Decimal("0.10") * Decimal("1.00")
        total = (discount_per * count).quantize(Decimal("0.01"))
        details.append(f"Apples 10% off: £{total}")
        return total
    return Decimal("0.00")

def soup_bread_offer(basket, details):
    soup_count = basket["Soup"]
    bread_count = basket["Bread"]
    eligible = min(soup_count // 2, bread_count)
    if eligible > 0:
        discount = (Decimal("0.80") / 2) * eligible
        discount = discount.quantize(Decimal("0.01"))
        details.append(f"Buy 2 soups get bread half price: £{discount}")
        return discount
    return Decimal("0.00")