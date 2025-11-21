from .gateway import PaymentGateway, PaymentResult


class PixGateway(PaymentGateway):
    def charge(self, amount: float) -> PaymentResult:
        print(f"[Pix] Processando pagamento de R${amount:.2f} via PIX")
        return PaymentResult(ok=True, tid="PIX-123456")
