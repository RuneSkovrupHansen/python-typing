type Price = int | float

def calculate_price(prices: list[Price], discount: float) -> None:
    return sum(prices) * discount

if __name__ == "__main__":

    discount = 0.95
    prices: list[Price] = [100, 200, 300]

    final_price: float = calculate_price(prices, discount)

    print(final_price)