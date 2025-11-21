from .strategy import DiscountStrategy


class ProgressiveDiscount(DiscountStrategy):
    def calculate_discount(self, amount: float) -> float:
        if amount < 100:
            return amount * 0.05
        elif amount < 500:
            return amount * 0.10
        else:
            return amount * 0.15
