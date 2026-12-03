"""Expose parcel quotation without selecting an external implementation.

Importing this package performs no I/O or provider construction.
"""

from parcel.application import quote

__all__ = ["quote"]
