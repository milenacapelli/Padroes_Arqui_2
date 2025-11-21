def notify_inventory(order_id: str, total: float):
    print(f"[Estoque] Reservando itens do pedido {order_id} (total R${total:.2f})")


def notify_marketing(order_id: str, total: float):
    print(f"[Mkt] Pedido {order_id} confirmado. Enviar cupom pós-compra.")
