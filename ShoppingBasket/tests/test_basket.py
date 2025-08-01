import pytest
from basket import Basket

def capture_output(basket):
    from io import StringIO
    import sys
    output = StringIO()
    sys.stdout = output
    basket.receipt()
    sys.stdout = sys.__stdout__
    return output.getvalue()

def test_no_offers():
    b = Basket()
    b.add_item("Milk")
    output = capture_output(b)
    assert "Subtotal: £1.30" in output
    assert "(No offers available)" in output
    assert "Total price: £1.30" in output

def test_apple_discount():
    b = Basket()
    b.add_item("Apples")
    output = capture_output(b)
    assert "Subtotal: £1.00" in output
    assert "Apples 10% off: £0.10" in output
    assert "Total price: £0.90" in output

def test_soup_bread_offer():
    b = Basket()
    b.add_item("Soup")
    b.add_item("Soup")
    b.add_item("Bread")
    output = capture_output(b)
    assert "Buy 2 soups get bread half price: £0.40" in output
    assert "Total price: £1.70" in output

def test_all_offers():
    b = Basket()
    for item in ["Soup", "Soup", "Bread", "Apples"]:
        b.add_item(item)
    output = capture_output(b)
    assert "Subtotal: £3.10" in output
    assert "Apples 10% off: £0.10" in output
    assert "Buy 2 soups get bread half price: £0.40" in output
    assert "Total price: £2.60" in output
