from abc import ABC, abstractmethod


class OrderTotal(ABC):
    @abstractmethod
    def total(self, subtotal: float) -> float:
        raise NotImplementedError


class BaseTotal(OrderTotal):

    def total(self, subtotal: float) -> float:
        return subtotal


class TotalDecorator(OrderTotal):
    def __init__(self, inner: OrderTotal):
        self.inner = inner
