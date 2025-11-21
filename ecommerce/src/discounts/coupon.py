from .strategy import DiscountStrategy


class CouponDiscount(DiscountStrategy):
    def __init__(self, coupon_code: str):
        self.coupon_code = coupon_code.upper()
        self.valid_coupons = {
            "PROMO10": 0.10,
            "BLACKFRIDAY": 0.20,
            "FRETEGRATIS": 0.05,
        }

    def calculate_discount(self, amount: float) -> float:
        discount_percent = self.valid_coupons.get(self.coupon_code, 0)
        return amount * discount_percent
