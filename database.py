
class InvalidPriceDataError(Exception):
    """Ошибка некорректных данных о цене."""


class Database:
    def __init__(self):
        self.price_history = {}

    def record_price(self, product_id, price):
        if not isinstance(product_id, str) or not product_id.strip():
            raise InvalidPriceDataError("Invalid product ID")

        if not isinstance(price, (int, float)) or isinstance(price, bool) or price < 0:
            raise InvalidPriceDataError("Invalid price")

        if product_id not in self.price_history:
            self.price_history[product_id] = []

        self.price_history[product_id].append(price)

    def find_drops(self):
        drops = []

        for product_id, prices in self.price_history.items():
            if len(prices) < 2:
                continue

            previous_price = prices[-2]
            current_price = prices[-1]

            if current_price < previous_price:
                drops.append({
                    "product_id": product_id,
                    "old_price": previous_price,
                    "new_price": current_price
                })

        return drops
