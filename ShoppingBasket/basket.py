from decimal import Decimal
from collections import Counter
from items import ITEMS
from offers import apple_discount, soup_bread_offer

class Basket:
    def __init__(self):
        self.items = Counter()
        self.subtotal = Decimal("0.00")
        self.discounts = []

    def add_item(self, item):
        item = item.capitalize()
        if item not in ITEMS:
            raise ValueError(f"Unknown item: {item}")
        self.items[item] += 1

    def compute_subtotal(self):
        self.subtotal = sum(ITEMS[item] * count for item, count in self.items.items())
        return self.subtotal.quantize(Decimal("0.01"))

    def compute_discounts(self):
        total_discount = Decimal("0.00")
        self.discounts = []
        for offer in [apple_discount, soup_bread_offer]:
            total_discount += offer(self.items, self.discounts)
        return total_discount.quantize(Decimal("0.01"))

    def receipt(self):
        subtotal = self.compute_subtotal()
        discount = self.compute_discounts()
        total = (subtotal - discount).quantize(Decimal("0.01"))

        print(f"Subtotal: £{subtotal}")
        if self.discounts:
            for line in self.discounts:
                print(line)
        else:
            print("(No offers available)")
        print(f"Total price: £{total}")
