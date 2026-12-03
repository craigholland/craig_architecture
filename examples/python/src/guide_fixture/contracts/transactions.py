"""Declare only the transaction behavior needed by this consuming application."""

from contextlib import AbstractContextManager
from typing import Protocol


class TransactionManager(Protocol):
    """Supply explicit logical scopes, with mechanics owned by infrastructure.

    The fixture selects joined nesting: caught inner failures poison the outer
    scope; nested scopes cannot change read-only mode. The outer scope alone
    commits/rolls back and releases resources on its owning worker. A failed
    commit acknowledgement can have unknown outcome; do not blindly retry it.
    A secondary cleanup failure must not replace the primary error or its
    outcome classification.
    """

    def transaction(self, *, read_only: bool = False) -> AbstractContextManager[None]:
        """Bound shared repository work and release resources on every exit.

        Args:
            read_only: Require the implementation's demonstrated write prevention.

        Returns:
            A context manager; successful writable outer exit commits staged work.

        Raises:
            TransactionRollbackOnly: A caught joined failure forbids partial success.
            TransactionScopeError: Resources/thread/scope are incompatible.
            ReadOnlyViolation: Nested mode or a write violates read-only selection.
            PersistenceFailure: Storage failed; inspect outcome_unknown before recovery.
        """
        ...
