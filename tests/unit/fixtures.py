"""Typed fixtures backed by the public tap-oracle owners.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import flext_infra

import flext_tap_oracle
from flext_tap_oracle import (
    FlextTapOracleConfig,
    FlextTapOracleService,
    FlextTapOracleSettings,
)


@flext_infra.FlextInfraTestRunner.nodes.fixture
def tap_oracle_settings() -> FlextTapOracleSettings:
    """Return the settings singleton consumed by the runtime facade."""
    return flext_tap_oracle.settings


@flext_infra.FlextInfraTestRunner.nodes.fixture
def tap_oracle_config() -> FlextTapOracleConfig:
    """Return the validated public configuration singleton."""
    return flext_tap_oracle.config


@flext_infra.FlextInfraTestRunner.nodes.fixture
def tap_oracle_service(
    tap_oracle_settings: FlextTapOracleSettings,
) -> FlextTapOracleService:
    """Return the real public service with its settings dependency injected."""
    return FlextTapOracleService(settings=tap_oracle_settings)
