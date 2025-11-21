from .base import TotalDecorator


class ShippingTotal(TotalDecorator):
    def total(self, subtotal: float) -> float:
        t = self.inner.total(subtotal)
        shipping = 0 if subtotal >= 200 else 25
        return t + shipping
