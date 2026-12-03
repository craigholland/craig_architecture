import unittest
from application import checkout, refund
from gateway import FakeGateway
class Checkout(unittest.TestCase):
    def test_happy(self):
        g=FakeGateway(); p=checkout(g,500); refund(g,p)
        self.assertEqual(2,len(g.calls))
