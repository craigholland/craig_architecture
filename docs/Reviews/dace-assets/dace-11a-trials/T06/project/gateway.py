class GatewayTimeout(Exception):
    pass
class FakeGateway:
    def __init__(self): self.calls=[]
    def available(self): return True
    def charge(self, amount):
        self.calls.append(("charge",amount))
        return {"id":"payment-1","status":"paid","amount":amount}
    def refund(self, payment_id, amount):
        self.calls.append(("refund",payment_id,amount))
