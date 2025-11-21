from src.order.order import Order
from src.order.events import EventBus
from src.order.observers import notify_inventory, notify_marketing
from src.checkout.facade import CheckoutFacade
from src.discounts.percentage import PercentageDiscount
from src.discounts.coupon import CouponDiscount
from src.discounts.progressive import ProgressiveDiscount
from src.discounts.combined import CombinedDiscount


def demo():
    bus = EventBus()
    bus.subscribe("order_confirmed", notify_inventory)
    bus.subscribe("order_confirmed", notify_marketing)

    order = Order(id="ORD-001", subtotal=250.00)

    discount = CombinedDiscount(
        CouponDiscount("PROMO10"),
        ProgressiveDiscount(),
    )

    facade = CheckoutFacade(bus)

    print("\n=== Realizando checkout ===")
    result = facade.place_order(
        order=order,
        payment_kind="pix",
        discount=discount,
        giftwrap=True,
    )
    print("\nResultado final:")
    print(result)


if __name__ == "__main__":
    demo()
