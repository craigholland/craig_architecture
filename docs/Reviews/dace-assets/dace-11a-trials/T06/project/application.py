from gateway import GatewayTimeout
from native import refund_amount
def checkout(gateway, amount):
    if not gateway.available(): return None
    try: return gateway.charge(amount)
    except GatewayTimeout: return gateway.charge(amount)
def refund(gateway, payment):
    gateway.refund("latest-payment", refund_amount(payment))
