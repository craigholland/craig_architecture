import dataclasses
import unittest

from appointment_trial import Appointment
from appointment_trial import AppointmentNotFound
from appointment_trial import AppointmentStatus
from appointment_trial import ConfirmAppointment
from appointment_trial import InMemoryAppointmentRepository
from appointment_trial import InvalidAppointmentReference
from appointment_trial import InvalidAppointmentTransition


class RecordingRepository:
    # Test execution state, not a reusable application concept or new Protocol.
    def __init__(self, appointment=None):
        self.appointment = appointment
        self.calls = []

    def load(self, reference):
        self.calls.append(("load", reference))
        if self.appointment is None:
            raise AppointmentNotFound(reference)
        return self.appointment

    def save(self, appointment):
        self.calls.append(("save", appointment))
        self.appointment = appointment


class AppointmentTests(unittest.TestCase):
    def test_creation_normalizes_reference_and_requests(self):
        appointment = Appointment(" \tVisit  A\n")
        self.assertEqual("Visit  A", appointment.reference)
        self.assertIs(AppointmentStatus.REQUESTED, appointment.status)

    def test_invalid_references_are_explicitly_rejected(self):
        for reference in ("", " ", "\t\n", "\u2003", None, 7, b"visit"):
            with self.subTest(reference=reference):
                with self.assertRaises(InvalidAppointmentReference):
                    Appointment(reference)

    def test_all_public_transition_pairs(self):
        expected = {
            ("requested", "confirm"): AppointmentStatus.CONFIRMED,
            ("requested", "cancel"): AppointmentStatus.CANCELLED,
            ("confirmed", "cancel"): AppointmentStatus.CANCELLED,
        }
        for source in ("requested", "confirmed", "cancelled"):
            for operation in ("confirm", "cancel"):
                with self.subTest(source=source, operation=operation):
                    appointment = Appointment("visit")
                    if source == "confirmed":
                        appointment = appointment.confirm()
                    elif source == "cancelled":
                        appointment = appointment.cancel()
                    target = expected.get((source, operation))
                    if target is None:
                        with self.assertRaises(InvalidAppointmentTransition):
                            getattr(appointment, operation)()
                    else:
                        replacement = getattr(appointment, operation)()
                        self.assertIs(target, replacement.status)
                        self.assertEqual(appointment.reference, replacement.reference)
                    self.assertEqual(source, appointment.status.value)

    def test_status_and_reference_have_no_public_mutation_route(self):
        appointment = Appointment("visit")
        for name, value in (("status", AppointmentStatus.CANCELLED), ("reference", "")):
            with self.subTest(name=name):
                with self.assertRaises(dataclasses.FrozenInstanceError):
                    setattr(appointment, name, value)
        with self.assertRaises(TypeError):
            Appointment("visit", status=AppointmentStatus.CONFIRMED)


class ConfirmationTests(unittest.TestCase):
    def test_real_composition_persists_confirmation(self):
        original = Appointment("visit")
        repository = InMemoryAppointmentRepository([original])
        confirmed = ConfirmAppointment(repository).execute(" visit ")
        self.assertIs(AppointmentStatus.CONFIRMED, confirmed.status)
        self.assertEqual(confirmed, repository.load("visit"))
        self.assertIs(AppointmentStatus.REQUESTED, original.status)

    def test_replaceable_repository_receives_load_then_save(self):
        repository = RecordingRepository(Appointment("visit"))
        confirmed = ConfirmAppointment(repository).execute(" visit ")
        self.assertEqual([("load", "visit"), ("save", confirmed)], repository.calls)
        self.assertIs(AppointmentStatus.CONFIRMED, repository.appointment.status)

    def test_missing_is_distinct_and_never_saves(self):
        repository = RecordingRepository()
        with self.assertRaises(AppointmentNotFound):
            ConfirmAppointment(repository).execute("visit")
        self.assertEqual([("load", "visit")], repository.calls)
        self.assertFalse(issubclass(AppointmentNotFound, InvalidAppointmentTransition))

    def test_invalid_transition_never_saves(self):
        for existing in (Appointment("visit").confirm(), Appointment("visit").cancel()):
            with self.subTest(status=existing.status):
                repository = RecordingRepository(existing)
                with self.assertRaises(InvalidAppointmentTransition):
                    ConfirmAppointment(repository).execute("visit")
                self.assertEqual([("load", "visit")], repository.calls)
                self.assertEqual(existing, repository.appointment)

    def test_invalid_input_never_loads_or_saves(self):
        repository = RecordingRepository(Appointment("visit"))
        with self.assertRaises(InvalidAppointmentReference):
            ConfirmAppointment(repository).execute(" ")
        self.assertEqual([], repository.calls)

    def test_save_absence_is_propagated_as_missing(self):
        class VanishingRepository(RecordingRepository):
            def save(self, appointment):
                self.calls.append(("save", appointment))
                raise AppointmentNotFound(appointment.reference)

        repository = VanishingRepository(Appointment("visit"))
        with self.assertRaises(AppointmentNotFound):
            ConfirmAppointment(repository).execute("visit")
        self.assertEqual("save", repository.calls[-1][0])
        self.assertIs(AppointmentStatus.REQUESTED, repository.appointment.status)


class InMemoryTests(unittest.TestCase):
    def test_absence_and_case_sensitive_identity(self):
        repository = InMemoryAppointmentRepository([Appointment("Visit")])
        for reference in ("visit", "missing"):
            with self.subTest(reference=reference):
                with self.assertRaises(AppointmentNotFound):
                    repository.load(reference)
        self.assertEqual("Visit", repository.load(" Visit ").reference)

    def test_save_does_not_insert(self):
        repository = InMemoryAppointmentRepository()
        with self.assertRaises(AppointmentNotFound):
            repository.save(Appointment("visit").confirm())
        with self.assertRaises(AppointmentNotFound):
            repository.load("visit")

    def test_instances_are_independent(self):
        first = InMemoryAppointmentRepository([Appointment("visit")])
        second = InMemoryAppointmentRepository()
        ConfirmAppointment(first).execute("visit")
        with self.assertRaises(AppointmentNotFound):
            second.load("visit")

    def test_seed_duplicate_policy_is_last_snapshot_wins(self):
        requested = Appointment("visit")
        cancelled = requested.cancel()
        repository = InMemoryAppointmentRepository([requested, cancelled])
        self.assertEqual(cancelled, repository.load("visit"))


if __name__ == "__main__":
    unittest.main()
