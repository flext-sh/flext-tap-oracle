"""FLEXT service orchestrator for tap-oracle.

Thin facade — all infrastructure from ``FlextMeltanoTapServiceBase`` via MRO.
The tap uses FlextMeltanoAbstractions (CLI dispatch), not singer_sdk.Tap.
``create_tap_instance`` is unsupported and raises ``TypeError`` — use CLI
dispatch instead.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from typing import TYPE_CHECKING, Annotated, Never, override

from flext_meltano import FlextMeltanoTapServiceBase

from flext_tap_oracle import c, m, p, t

if TYPE_CHECKING:
    from flext_tap_oracle import FlextTapOracleSettings


class FlextTapOracleService(FlextMeltanoTapServiceBase):
    """Orchestrator for tap-oracle. CLI dispatch, not Singer SDK."""

    tap_name: Annotated[
        t.NonEmptyStr,
        m.Field(description="Canonical Singer tap identifier."),
    ] = c.TapOracle.TAP_NAME

    def __init__(self, settings: FlextTapOracleSettings | None = None) -> None:
        """Expose the canonical settings bootstrap on the concrete tap facade.

        Args:
            settings: Optional concrete settings passed through to the service
                base bootstrap.

        """
        super().__init__(settings=settings)

    @override
    def create_tap_instance(
        self,
        _settings: p.Settings | t.JsonMapping | None = None,
    ) -> Never:
        """Not supported — use CLI dispatch via FlextTapOracleCli.

        Raises:
            TypeError: If tap-oracle uses CLI dispatch, not singer_sdk.Tap.

        """
        msg = f"tap-oracle uses CLI dispatch, not singer_sdk.Tap: {_settings!r}"
        raise TypeError(msg)


tap_oracle: FlextTapOracleService
"""The process-wide tap_oracle facade singleton; resolved on first read."""


def __getattr__(name: str) -> FlextTapOracleService:
    """Resolve the tap_oracle singleton only when it is read.

    Returns:
        The validated process-wide singleton.

    Raises:
        AttributeError: For any other name.

    """
    if name == "tap_oracle":
        return FlextTapOracleService.fetch_global()
    raise AttributeError(name)


__all__: list[str] = ["FlextTapOracleService", "tap_oracle"]
