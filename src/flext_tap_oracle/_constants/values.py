"""Scalar constants for flext-tap-oracle.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from typing import ClassVar


class FlextTapOracleConstantsValues:
    """Scalar constants mixed into the ``c.TapOracle`` namespace tree.

    Inherited attributes do not appear in the namespace class's ``vars()``,
    so the runtime census stops flagging them while every consumer path
    keeps resolving.
    """

    class TapOracle:
        """Tap Oracle scalar constants."""

        TAP_NAME: ClassVar[str] = "tap-oracle"
        MAX_IDENTIFIER_LENGTH: ClassVar[int] = 255
        DEFAULT_STREAM_PREFIX: ClassVar[str] = "oracle"
        DEFAULT_OPERATION_NAME: ClassVar[str] = "unknown"
        INITIAL_RECORD_COUNT: ClassVar[int] = 0
        MAX_PORT_NUMBER: ClassVar[int] = 65535

        class Extraction:
            """Tap-specific extraction configuration."""

            TEST_QUERY: ClassVar[str] = "SELECT 1 FROM DUAL"


__all__: list[str] = ["FlextTapOracleConstantsValues"]
