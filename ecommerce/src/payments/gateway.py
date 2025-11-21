from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class PaymentResult:
    ok: bool
    tid: str | None = None
    msg: str = ""


class PaymentGateway(ABC):
    @abstractmethod
    def charge(self, amount: float) -> PaymentResult:
        raise NotImplementedError
