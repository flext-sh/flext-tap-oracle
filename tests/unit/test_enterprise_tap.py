"""Observable contracts of the public Oracle tap facade.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_db_oracle import FlextDbOracleSettings

import flext_tap_oracle
import tests
from flext_tap_oracle import FlextTapOracleConfig, FlextTapOracleSettings

if TYPE_CHECKING:
    from flext_tap_oracle import FlextTapOracleService
    from tests import t


class TestsFlextTapOracleEnterpriseTap:
    """Validate public settings, config, service, and stream behavior."""

    @staticmethod
    def test_settings_fixture_consumes_the_public_owner(
        tap_oracle_settings: FlextTapOracleSettings,
    ) -> None:
        """The fixture exposes production's typed settings singleton."""
        tests.tm.that(tap_oracle_settings, is_=FlextTapOracleSettings)
        tests.tm.that(
            tap_oracle_settings.model_dump(), eq=flext_tap_oracle.settings.model_dump()
        )

    @staticmethod
    def test_settings_round_trip_preserves_the_public_state(
        tap_oracle_settings: FlextTapOracleSettings,
    ) -> None:
        """Pydantic ingress preserves every value owned by settings."""
        restored = FlextTapOracleSettings.model_validate(
            tap_oracle_settings.model_dump(mode="python"),
        )

        tests.tm.that(restored.model_dump(), eq=tap_oracle_settings.model_dump())

    @staticmethod
    def test_settings_reuse_the_db_oracle_connection_owner(
        tap_oracle_settings: FlextTapOracleSettings,
    ) -> None:
        """Oracle connection scalars come from the flext-db-oracle owner by MRO."""
        tests.tm.that(tap_oracle_settings, is_=FlextDbOracleSettings)
        connection = tap_oracle_settings.DbOracle.model_dump()
        restored = FlextTapOracleSettings.model_validate({"DbOracle": connection})

        tests.tm.that(restored.DbOracle.model_dump(), eq=connection)

    @staticmethod
    def test_config_fixture_consumes_the_public_owner(
        tap_oracle_config: FlextTapOracleConfig,
    ) -> None:
        """The fixture exposes production's validated config singleton."""
        tests.tm.that(tap_oracle_config, is_=FlextTapOracleConfig)
        tests.tm.that(
            tap_oracle_config.model_dump(), eq=flext_tap_oracle.config.model_dump()
        )

    @staticmethod
    def test_service_executes_through_the_public_facade(
        tap_oracle_service: FlextTapOracleService,
    ) -> None:
        """The real service reports its own public tap identity."""
        result = tap_oracle_service.execute()

        tests.tm.ok(result)
        tests.tm.that(result.unwrap().get("service"), eq=tap_oracle_service.tap_name)

    @staticmethod
    def test_console_reports_native_singer_metadata(
        capsys: t.Tests.CaptureFixture[str],
        tap_oracle_service: FlextTapOracleService,
    ) -> None:
        """Render help and Singer metadata without an Oracle connection."""
        tests.tm.that(flext_tap_oracle.main(["--help"]), eq=0)
        tests.tm.that(capsys.readouterr().out, has="--discover")

        tests.tm.that(flext_tap_oracle.main(["--about", "--format", "json"]), eq=0)
        metadata = tests.u.json_dict_adapter().validate_json(capsys.readouterr().out)
        tests.tm.that(metadata["name"], eq=tap_oracle_service.tap_name)
        tests.tm.that(metadata["version"], eq=flext_tap_oracle.__version__)
        tests.tm.that(metadata["capabilities"], has="about")

    @staticmethod
    def test_stream_transform_preserves_numeric_and_converts_oracle_lobs() -> None:
        """The public stream facade applies Oracle's observable type contract."""
        cases = (
            ("NUMBER", 42, 42),
            ("CLOB", 42, "42"),
            ("NCLOB", 42, "42"),
            ("BLOB", 42, "42"),
        )
        for oracle_type, value, expected in cases:
            transformed = (
                flext_tap_oracle.FlextTapOracleStreams.OracleStream
            ).transform_oracle_types(
                {"VALUE": value},
                [tests.m.DbOracle.ColumnMetadata(name="VALUE", data_type=oracle_type)],
            )

            tests.tm.that(transformed["VALUE"], eq=expected)


__all__: list[str] = ["TestsFlextTapOracleEnterpriseTap"]
