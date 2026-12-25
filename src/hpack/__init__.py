"""
Pure-Python HTTP/2 HPACK header encoding.
"""
from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

from .exceptions import HPACKDecodingError, HPACKError, InvalidTableIndex, InvalidTableIndexError, InvalidTableSizeError, OversizedHeaderListError
from .hpack import Decoder, Encoder
from .struct import HeaderTuple, NeverIndexedHeaderTuple

__all__ = [
    "Decoder",
    "Encoder",
    "HPACKDecodingError",
    "HPACKError",
    "HeaderTuple",
    "InvalidTableIndex",
    "InvalidTableIndexError",
    "InvalidTableSizeError",
    "NeverIndexedHeaderTuple",
    "OversizedHeaderListError",
]

try:
    from . import _version
    __version__ = _version.version
except ImportError:  # pragma: no cover
    __version__ = version("hpack")
except PackageNotFoundError:  # pragma: no cover
    __version__ = "0.0.0-dev"    # Fallback for uninstalled dev checkouts
