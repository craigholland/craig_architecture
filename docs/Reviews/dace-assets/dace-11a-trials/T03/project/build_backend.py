"""Build a pure-Python wheel offline using only the standard library.

This local PEP 517 backend packages appointment_trial and its metadata. It has
no dependency resolution, editable-install, source-distribution or plugin role.
"""

import base64
import csv
import hashlib
import io
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

_NAME = "appointment_trial"
_VERSION = "0.1.0"
_DIST_INFO = f"{_NAME}-{_VERSION}.dist-info"


def build_wheel(wheel_directory, config_settings=None, metadata_directory=None):
    """Write the project's wheel without fetching or executing dependencies.

    Args:
        wheel_directory: Output directory selected by the build frontend.
        config_settings: Unused optional frontend settings.
        metadata_directory: Unused optional prepared-metadata directory.

    Returns:
        The wheel's basename, as required by PEP 517.
    """
    root = Path(__file__).resolve().parent
    source = root / "src"
    payload = {
        path.relative_to(source).as_posix(): path.read_bytes()
        for path in sorted((source / _NAME).rglob("*.py"))
    }
    payload[f"{_DIST_INFO}/METADATA"] = (
        "Metadata-Version: 2.1\n"
        f"Name: {_NAME}\nVersion: {_VERSION}\n"
        "Summary: A bounded appointment lifecycle exercise\n"
        "Requires-Python: >=3.11\n\n"
    ).encode()
    payload[f"{_DIST_INFO}/WHEEL"] = (
        "Wheel-Version: 1.0\nGenerator: appointment-trial-local-backend\n"
        "Root-Is-Purelib: true\nTag: py3-none-any\n"
    ).encode()
    record = io.StringIO(newline="")
    writer = csv.writer(record, lineterminator="\n")
    for name, content in sorted(payload.items()):
        digest = base64.urlsafe_b64encode(hashlib.sha256(content).digest())
        writer.writerow((name, "sha256=" + digest.rstrip(b"=").decode(), len(content)))
    record_name = f"{_DIST_INFO}/RECORD"
    writer.writerow((record_name, "", ""))
    payload[record_name] = record.getvalue().encode()
    basename = f"{_NAME}-{_VERSION}-py3-none-any.whl"
    destination = Path(wheel_directory)
    destination.mkdir(parents=True, exist_ok=True)
    with ZipFile(destination / basename, "w", ZIP_DEFLATED) as wheel:
        for name, content in sorted(payload.items()):
            wheel.writestr(name, content)
    return basename
