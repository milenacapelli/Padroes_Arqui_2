from .gateway import PaymentGateway, PaymentResult


class BoletoGateway(PaymentGateway):
    def charge(self, amount: float) -> PaymentResult:
        print(f"[Boleto] Gerando boleto de R${amount:.2f}")
        return PaymentResult(ok=True, tid="BLT-000111")
