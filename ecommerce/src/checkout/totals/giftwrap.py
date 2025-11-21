from .base import TotalDecorator


class GiftWrapTotal(TotalDecorator):
    def total(self, subtotal: float) -> float:
        t = self.inner.total(subtotal)
        return t + 5.0
