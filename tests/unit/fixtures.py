"""Typed fixtures backed by the public tap-oracle owners.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from flext_infra import FlextInfraTestRunner

from tests import (
    FlextTapOracleConfig,
    FlextTapOracleService,
    FlextTapOracleSettings,
    config,
    settings,
)


@FlextInfraTestRunner.nodes.fixture
def tap_oracle_settings() -> FlextTapOracleSettings:
    """Return the settings singleton consumed by the runtime facade."""
    return settings


@FlextInfraTestRunner.nodes.fixture
def tap_oracle_config() -> FlextTapOracleConfig:
    """Return the validated public configuration singleton."""
    return config


@FlextInfraTestRunner.nodes.fixture
def tap_oracle_service(
    tap_oracle_settings: FlextTapOracleSettings,
) -> FlextTapOracleService:
    """Return the real public service with its settings dependency injected."""
    return FlextTapOracleService(settings=tap_oracle_settings)
