from .gateway import PaymentGateway, PaymentResult


class CreditCardGateway(PaymentGateway):
    def charge(self, amount: float) -> PaymentResult:
        print(f"[Cartão] Processando pagamento de R${amount:.2f} no crédito")
        return PaymentResult(ok=True, tid="CC-987654")
