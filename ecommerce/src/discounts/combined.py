from .strategy import DiscountStrategy


class CombinedDiscount(DiscountStrategy):
    def __init__(self, *strategies: DiscountStrategy):
        self.strategies = strategies

    def calculate_discount(self, amount: float) -> float:
        total_discount = 0.0
        current_amount = amount
        for strategy in self.strategies:
            d = strategy.calculate_discount(current_amount)
            total_discount += d
            current_amount -= d
        return total_discount
