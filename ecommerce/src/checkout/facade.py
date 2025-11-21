from ..discounts.strategy import DiscountStrategy
from ..payments.factory import PaymentFactory
from .totals.base import BaseTotal
from .totals.shipping import ShippingTotal
from .totals.tax import TaxTotal
from .totals.giftwrap import GiftWrapTotal


class CheckoutFacade:
    def __init__(self, eventbus):
        self.eventbus = eventbus

    def place_order(self, order, payment_kind: str,
                    discount: DiscountStrategy, giftwrap: bool = False):
        discount_value = discount.calculate_discount(order.subtotal)
        discounted = order.subtotal - discount_value

        total_calc = TaxTotal(ShippingTotal(BaseTotal()))
        if giftwrap:
            total_calc = GiftWrapTotal(total_calc)

        total = total_calc.total(discounted)

        gateway = PaymentFactory.create(payment_kind)
        result = gateway.charge(total)
        if not result.ok:
            return {"ok": False, "msg": result.msg}

        self.eventbus.publish("order_confirmed",
                              order_id=order.id,
                              total=total)

        return {
            "ok": True,
            "order_id": order.id,
            "tid": result.tid,
            "subtotal": order.subtotal,
            "discount": discount_value,
            "total": total,
        }
