"""Observable contracts of the public Oracle tap facade.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_db_oracle import FlextDbOracleSettings
from flext_infra import FlextInfraTestRunner

from flext_tap_oracle import __version__
from tests import (
    FlextTapOracleConfig,
    FlextTapOracleSettings,
    FlextTapOracleStreams,
    config,
    m,
    main,
    settings,
    tm,
    u,
)

if TYPE_CHECKING:
    from tests import FlextTapOracleService, t


class TestsFlextTapOracleEnterpriseTap:
    """Validate public settings, config, service, and stream behavior."""

    @staticmethod
    def test_settings_fixture_consumes_the_public_owner(
        tap_oracle_settings: FlextTapOracleSettings,
    ) -> None:
        """The fixture exposes production's typed settings singleton."""
        tm.that(tap_oracle_settings, is_=FlextTapOracleSettings)
        tm.that(tap_oracle_settings.model_dump(), eq=settings.model_dump())

    @staticmethod
    def test_settings_round_trip_preserves_the_public_state(
        tap_oracle_settings: FlextTapOracleSettings,
    ) -> None:
        """Pydantic ingress preserves every value owned by settings."""
        restored = FlextTapOracleSettings.model_validate(
            tap_oracle_settings.model_dump(mode="python"),
        )

        tm.that(restored.model_dump(), eq=tap_oracle_settings.model_dump())

    @staticmethod
    def test_settings_reuse_the_db_oracle_connection_owner(
        tap_oracle_settings: FlextTapOracleSettings,
    ) -> None:
        """Oracle connection scalars come from the flext-db-oracle owner by MRO."""
        tm.that(tap_oracle_settings, is_=FlextDbOracleSettings)
        connection = tap_oracle_settings.DbOracle.model_dump()
        restored = FlextTapOracleSettings.model_validate({"DbOracle": connection})

        tm.that(restored.DbOracle.model_dump(), eq=connection)

    @staticmethod
    def test_config_fixture_consumes_the_public_owner(
        tap_oracle_config: FlextTapOracleConfig,
    ) -> None:
        """The fixture exposes production's validated config singleton."""
        tm.that(tap_oracle_config, is_=FlextTapOracleConfig)
        tm.that(tap_oracle_config.model_dump(), eq=config.model_dump())

    @staticmethod
    def test_service_executes_through_the_public_facade(
        tap_oracle_service: FlextTapOracleService,
    ) -> None:
        """The real service reports its own public tap identity."""
        result = tap_oracle_service.execute()

        tm.ok(result)
        tm.that(result.unwrap().get("service"), eq=tap_oracle_service.tap_name)

    @staticmethod
    def test_refused_singer_instance_keeps_the_connection_out_of_the_error(
        tap_oracle_service: FlextTapOracleService,
    ) -> None:
        """The refusal names its cause and no value of the settings it received."""
        received = "value-of-the-connection"

        with FlextInfraTestRunner.nodes.raises(TypeError) as refused:
            tap_oracle_service.create_tap_instance({"DbOracle": {"host": received}})

        tm.that(str(refused.value), has="CLI dispatch", lacks=received)

    @staticmethod
    def test_console_reports_native_singer_metadata(
        capsys: t.Tests.CaptureFixture[str],
        tap_oracle_service: FlextTapOracleService,
    ) -> None:
        """Render help and Singer metadata without an Oracle connection."""
        tm.that(main(["--help"]), eq=0)
        tm.that(capsys.readouterr().out, has="--discover")

        tm.that(main(["--about", "--format", "json"]), eq=0)
        metadata = u.json_dict_adapter().validate_json(capsys.readouterr().out)
        tm.that(metadata["name"], eq=tap_oracle_service.tap_name)
        tm.that(metadata["version"], eq=__version__)
        tm.that(metadata["capabilities"], has="about")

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
            transformed = (FlextTapOracleStreams.OracleStream).transform_oracle_types(
                {"VALUE": value},
                [m.DbOracle.ColumnMetadata(name="VALUE", data_type=oracle_type)],
            )

            tm.that(transformed["VALUE"], eq=expected)


__all__: list[str] = ["TestsFlextTapOracleEnterpriseTap"]
