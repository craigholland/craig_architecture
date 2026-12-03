from gateway import GatewayTimeout
def refund_amount(payment):
    if payment["status"] != "paid":
        raise GatewayTimeout("not paid")
    return payment["amount"]
