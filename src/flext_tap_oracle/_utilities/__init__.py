# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Tap Oracle. Utilities package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_tap_oracle._utilities.base import FlextTapOracleUtilitiesBase
    from flext_tap_oracle._utilities.client import FlextTapOracleUtilitiesClient


__all__: tuple[str, ...] = (
    "FlextTapOracleUtilitiesBase",
    "FlextTapOracleUtilitiesClient",
)

install_lazy_exports(
    __name__,
    globals(),
    {
        "FlextTapOracleUtilitiesBase": ".base",
        "FlextTapOracleUtilitiesClient": ".client",
    },
    public_exports=__all__,
    deferred_members=("FlextTapOracleUtilitiesClient",),
)
