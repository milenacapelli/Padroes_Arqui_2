from .gateway import PaymentGateway
from .pix import PixGateway
from .creditcard import CreditCardGateway
from .boleto import BoletoGateway


class PaymentFactory:

    _kinds = {
        "pix": PixGateway,
        "card": CreditCardGateway,
        "boleto": BoletoGateway,
    }

    @classmethod
    def create(cls, kind: str) -> PaymentGateway:
        kind = kind.lower()
        if kind not in cls._kinds:
            raise ValueError(f"Tipo de pagamento desconhecido: {kind}")
        return cls._kinds[kind]()
