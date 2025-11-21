from .base import TotalDecorator


class TaxTotal(TotalDecorator):
    def total(self, subtotal: float) -> float:
        t = self.inner.total(subtotal)
        tax = t * 0.09 
        return t + tax
