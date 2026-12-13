# AUTO-GENERATED FILE — Regenerate with: make check
"""Tests.unit package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from tests.unit.test_enterprise_tap import TestsFlextTapOracleEnterpriseTap


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "TestsFlextTapOracleEnterpriseTap": ".test_enterprise_tap",
}
__all__ = ("TestsFlextTapOracleEnterpriseTap",)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
