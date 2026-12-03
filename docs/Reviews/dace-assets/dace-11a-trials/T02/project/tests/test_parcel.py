"""Exercise native rules and the assembled application with injected substitutes."""

import unittest

from parcel import quote
from parcel.domain import price_cents
from parcel.domain.errors import AvailabilityUnavailable, InvalidWeight, UnsupportedDestination
from parcel.fakes import FakeAvailability


class PricingTests(unittest.TestCase):
    def test_started_kilogram_boundaries(self):
        for grams, cents in ((1, 600), (999, 600), (1000, 600), (1001, 700),
                             (1999, 700), (2000, 700), (2001, 800)):
            with self.subTest(grams=grams):
                self.assertEqual(price_cents(grams), cents)

    def test_large_weight_uses_exact_integer_arithmetic(self):
        self.assertEqual(price_cents(10**30 + 1), 100 * 10**27 + 600)

    def test_bool_is_invalid_despite_being_an_int_subclass(self):
        for grams in (True, False):
            with self.subTest(grams=grams), self.assertRaises(InvalidWeight):
                price_cents(grams)

    def test_rejects_zero_and_negative_weight(self):
        for grams in (0, -1, -1000):
            with self.subTest(grams=grams), self.assertRaises(InvalidWeight):
                price_cents(grams)

    def test_rejects_noninteger_inputs_without_coercion(self):
        for grams in (1.0, 1000.5, "1000", None, b"1000"):
            with self.subTest(grams=grams), self.assertRaises(InvalidWeight):
                price_cents(grams)


class QuotationTests(unittest.TestCase):
    def test_injected_fake_produces_quote_and_records_exact_destination(self):
        provider = FakeAvailability({" Zone A "})
        amount = quote(1001, " Zone A ", provider)
        self.assertEqual(amount, 700)
        self.assertIs(type(amount), int)
        self.assertEqual(provider.calls, [" Zone A "])

    def test_unsupported_destination_is_a_distinct_failure(self):
        provider = FakeAvailability({"A"})
        with self.assertRaises(UnsupportedDestination):
            quote(1000, "B", provider)
        self.assertEqual(provider.calls, ["B"])

    def test_outage_is_not_reported_as_unsupported_or_a_valid_quote(self):
        provider = FakeAvailability({"A"}, unavailable=True)
        with self.assertRaises(AvailabilityUnavailable) as caught:
            quote(1000, "A", provider)
        self.assertNotIsInstance(caught.exception, UnsupportedDestination)
        self.assertEqual(provider.calls, ["A"])

    def test_invalid_inputs_do_not_query_even_an_unavailable_provider(self):
        provider = FakeAvailability(unavailable=True)
        for grams in (True, False, 0, -1, 1.5, "1000", None):
            with self.subTest(grams=grams), self.assertRaises(InvalidWeight):
                quote(grams, "A", provider)
        self.assertEqual(provider.calls, [])

    def test_substitution_and_each_request_observes_availability_again(self):
        class ChangingAvailability:
            def __init__(self):
                self.calls = []

            def is_served(self, destination):
                self.calls.append(destination)
                return len(self.calls) == 1

        provider = ChangingAvailability()
        self.assertEqual(quote(1, "A", provider), 600)
        with self.assertRaises(UnsupportedDestination):
            quote(1, "A", provider)
        self.assertEqual(provider.calls, ["A", "A"])

    def test_provider_failure_is_preserved_without_retry(self):
        failure = AvailabilityUnavailable("maintenance")

        class OfflineAvailability:
            def __init__(self):
                self.calls = 0

            def is_served(self, destination):
                self.calls += 1
                raise failure

        provider = OfflineAvailability()
        with self.assertRaises(AvailabilityUnavailable) as caught:
            quote(1, "A", provider)
        self.assertIs(caught.exception, failure)
        self.assertEqual(provider.calls, 1)

    def test_unexpected_provider_bug_is_not_hidden_as_unserved(self):
        class BrokenAvailability:
            def is_served(self, destination):
                raise RuntimeError("implementation bug")

        with self.assertRaisesRegex(RuntimeError, "implementation bug"):
            quote(1, "A", BrokenAvailability())

    def test_fake_defaults_to_unserved_and_uses_exact_identifiers(self):
        self.assertFalse(FakeAvailability().is_served("anywhere"))
        provider = FakeAvailability({"A"})
        self.assertTrue(provider.is_served("A"))
        self.assertFalse(provider.is_served("a"))
        self.assertFalse(provider.is_served(" A "))


if __name__ == "__main__":
    unittest.main()
