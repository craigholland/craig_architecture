"""Own the fixture's application failure vocabulary without storage dependencies.

Native validation exceptions remain appropriate for malformed construction.
Infrastructure translates operational failures into these application concepts.
"""


class RequestNotFound(LookupError):
    """The requested UUID does not identify a stored request in this scope."""


class RequestAlreadyCollected(ValueError):
    """Cancellation was requested after collection made it invalid."""


class PersistenceFailure(RuntimeError):
    """Storage failed, with an explicit distinction for uncertain commit outcome.

    Attributes:
        outcome_unknown: True when commit may have succeeded despite lost acknowledgement.
            A later rollback attempt cannot establish that the earlier commit failed.
    """

    def __init__(self, message: str, *, outcome_unknown: bool = False):
        """Initialize application-level failure information without SDK payloads.

        Args:
            message: Application-facing description of the failed operation.
            outcome_unknown: Whether the committed result requires reconciliation.
        """
        super().__init__(message)
        self.outcome_unknown = outcome_unknown


class TransactionScopeError(RuntimeError):
    """An operation lacked its explicit transaction, or used the wrong worker."""


class TransactionRollbackOnly(RuntimeError):
    """A joined inner failure prevents the outer operation from committing."""


class ReadOnlyViolation(RuntimeError):
    """A write or incompatible nested mode was requested in a read-only scope."""
