from .strategy import DiscountStrategy


class FixedDiscount(DiscountStrategy):
    def __init__(self, value: float):
        self.value = value

    def calculate_discount(self, amount: float) -> float:
        return min(self.value, amount)
