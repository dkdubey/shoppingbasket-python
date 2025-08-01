import sys
from basket import Basket

def main():
    if len(sys.argv) < 2:
        print("Usage: PriceBasket item1 item2 ...")
        return

    basket = Basket()
    for arg in sys.argv[1:]:
        basket.add_item(arg)

    basket.receipt()

if __name__ == "__main__":
    main()
