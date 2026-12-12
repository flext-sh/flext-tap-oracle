# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Tap Oracle. Models package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_tap_oracle._models.base import FlextTapOracleModelsBase
    from flext_tap_oracle._models.params import FlextTapOracleModelsParams


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextTapOracleModelsBase": ".base",
    "FlextTapOracleModelsParams": ".params",
}
__all__ = ("FlextTapOracleModelsBase", "FlextTapOracleModelsParams")

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
