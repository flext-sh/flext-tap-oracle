"""Oracle Tap Client Services Utilities.

Utilities for Oracle tap operations: discovery, connection testing,
table filtering.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from collections.abc import Sequence
from typing import TYPE_CHECKING

from flext_db_oracle import FlextDbOracleModels
from flext_meltano import r, u

import flext_tap_oracle

if TYPE_CHECKING:
    from flext_db_oracle import FlextDbOracleApi

    from flext_tap_oracle import p


class FlextTapOracleUtilitiesClient:
    """Mixin providing Oracle tap client utility methods."""

    @staticmethod
    def _tap_oracle_client_discover_tables(
        oracle_api: FlextDbOracleApi,
        schema_name: str | None = None,
    ) -> p.Result[Sequence[FlextDbOracleModels.DbOracle.Table]]:
        """Execute Oracle table discovery using Layer 2 flext-db-oracle API.

        Args:
            oracle_api: flext-db-oracle API facade used to fetch tables.
            schema_name: Optional schema to discover; defaults to the
                database ``USER`` schema.

        Returns:
            The resulting ``p.Result[Sequence[FlextDbOracleModels.DbOracle.Table]]``.

        """

        def _run_tap_oracle_client_discover_tables() -> p.Result[
            Sequence[FlextDbOracleModels.DbOracle.Table]
        ]:
            target_schema = schema_name or "USER"
            u.fetch_logger(__name__).info(
                "Discovering Oracle tables in schema: %s",
                target_schema,
            )
            tables_result = oracle_api.fetch_tables(schema=target_schema)
            if tables_result.failure:
                error_msg = tables_result.error or "Table discovery failed"
                u.fetch_logger(__name__).warning(
                    "Oracle table discovery failed: %s",
                    error_msg,
                )
                return r[Sequence[FlextDbOracleModels.DbOracle.Table]].fail(error_msg)

            table_names = tables_result.value or []
            tables: Sequence[FlextDbOracleModels.DbOracle.Table] = [
                FlextDbOracleModels.DbOracle.Table(
                    name=name,
                    owner=target_schema,
                    columns=[],
                )
                for name in table_names
            ]

            u.fetch_logger(__name__).info(
                "Discovered %d Oracle tables in schema %s",
                len(tables),
                target_schema,
            )
            return r[Sequence[FlextDbOracleModels.DbOracle.Table]].ok(tables)

        try:
            return _run_tap_oracle_client_discover_tables()
        except flext_tap_oracle.c.Meltano.SINGER_SAFE_EXCEPTIONS as exc:
            u.fetch_logger(__name__).exception(
                "Oracle table discovery error",
            )
            return r[Sequence[FlextDbOracleModels.DbOracle.Table]].fail(
                f"Table discovery error in schema {schema_name}: {exc}",
            )

    @staticmethod
    def _tap_oracle_client_test_connection(
        oracle_api: FlextDbOracleApi,
    ) -> p.Result[bool]:
        """Execute Oracle connection test using Layer 2 flext-db-oracle API.

        Args:
            oracle_api: flext-db-oracle API facade used to test the connection.

        Returns:
            The resulting ``p.Result[bool]``.

        """

        def _run_tap_oracle_client_test_connection() -> p.Result[bool]:
            u.fetch_logger(__name__).info("Testing Oracle connection")
            test_result = oracle_api.test_connection()
            if test_result.success:
                u.fetch_logger(__name__).info(
                    "Oracle connection test successful",
                )
                return r[bool].ok(value=True)

            error_msg = test_result.error or "Connection test failed"
            u.fetch_logger(__name__).error(
                "Oracle connection test failed: %s",
                error_msg,
            )
            return r[bool].fail(error_msg)

        try:
            return _run_tap_oracle_client_test_connection()
        except flext_tap_oracle.c.Meltano.SINGER_SAFE_EXCEPTIONS as exc:
            u.fetch_logger(__name__).exception(
                "Oracle connection test error",
            )
            return r[bool].fail(f"Connection test error: {exc}", exception=exc)


__all__: list[str] = ["FlextTapOracleUtilitiesClient"]
