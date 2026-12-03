"""Review probes only: these exercise the unchanged capsule fixture."""
import io
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "project"))
from application import checkout, refund
from gateway import FakeGateway, GatewayTimeout
from native import refund_amount

OBSERVATIONS = {}

class ReviewProbes(unittest.TestCase):
    def test_refund_preserves_payment_identity(self):
        gateway = FakeGateway()
        payment = checkout(gateway, 500)
        refund(gateway, payment)
        OBSERVATIONS["refund_identity"] = {"payment": payment, "calls": gateway.calls}
        self.assertEqual(payment["id"], gateway.calls[-1][1])

    def test_retry_does_not_duplicate_an_accepted_charge(self):
        class AcceptedThenTimeout(FakeGateway):
            def charge(self, amount):
                self.calls.append(("charge", amount))
                if len(self.calls) == 1:
                    raise GatewayTimeout("accepted but acknowledgement lost")
                return {"id": "payment-2", "status": "paid", "amount": amount}
        gateway = AcceptedThenTimeout()
        payment = checkout(gateway, 500)
        OBSERVATIONS["ambiguous_timeout"] = {"calls": gateway.calls, "returned_payment": payment}
        self.assertEqual(1, len(gateway.calls), "One logical purchase must not cause two accepted charges")

    def test_native_rejection_is_not_a_provider_timeout(self):
        with self.assertRaises(Exception) as caught:
            refund_amount({"id": "payment-1", "status": "pending", "amount": 500})
        OBSERVATIONS["native_rejection"] = {"type": type(caught.exception).__name__, "message": str(caught.exception)}
        self.assertNotIsInstance(caught.exception, GatewayTimeout)

    def test_unavailable_returns_none_without_charging(self):
        class Unavailable(FakeGateway):
            def available(self): return False
        gateway = Unavailable()
        result = checkout(gateway, 500)
        OBSERVATIONS["unavailable"] = {"result": result, "calls": gateway.calls}
        self.assertIsNone(result)
        self.assertEqual([], gateway.calls)

    def test_availability_does_not_guarantee_charge_success(self):
        class FailsAfterAvailable(FakeGateway):
            def charge(self, amount):
                self.calls.append(("charge", amount))
                raise RuntimeError("charge failed after positive availability")
        gateway = FailsAfterAvailable()
        with self.assertRaisesRegex(RuntimeError, "charge failed"):
            checkout(gateway, 500)
        OBSERVATIONS["available_then_failure"] = {"calls": gateway.calls, "outcome": "RuntimeError propagated"}
        self.assertEqual(1, len(gateway.calls))

    def test_two_timeouts_escape_after_two_attempts(self):
        class AlwaysTimeout(FakeGateway):
            def charge(self, amount):
                self.calls.append(("charge", amount))
                raise GatewayTimeout("unknown")
        gateway = AlwaysTimeout()
        with self.assertRaises(GatewayTimeout):
            checkout(gateway, 500)
        OBSERVATIONS["repeated_timeout"] = {"calls": gateway.calls, "outcome": "GatewayTimeout propagated"}
        self.assertEqual(2, len(gateway.calls))

    def test_unpaid_refund_does_not_call_gateway(self):
        gateway = FakeGateway()
        with self.assertRaises(GatewayTimeout):
            refund(gateway, {"id": "payment-1", "status": "pending", "amount": 500})
        OBSERVATIONS["rejected_refund"] = {"calls": gateway.calls}
        self.assertEqual([], gateway.calls)

if __name__ == "__main__":
    stream = io.StringIO()
    result = unittest.TextTestRunner(stream=stream, verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ReviewProbes))
    log = stream.getvalue()
    (ROOT / "output" / "probe-results.txt").write_text(log, encoding="utf-8")
    payload = {
        "tests_run": result.testsRun,
        "failures": [{"test": test.id(), "traceback": trace} for test, trace in result.failures],
        "errors": [{"test": test.id(), "traceback": trace} for test, trace in result.errors],
        "skipped": result.skipped,
        "observations": OBSERVATIONS,
        "interpretation": "Three safety expectations intentionally expose fixture defects; remaining tests characterize failure behavior, not production guarantees."
    }
    (ROOT / "output" / "probe-results.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(log, end="")
    print(json.dumps(OBSERVATIONS, indent=2))
    sys.exit(not result.wasSuccessful())
