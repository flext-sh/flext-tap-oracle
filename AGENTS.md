# AGENTS.md — flext-tap-oracle

Law: `~/.agents/rules/law.md`. Workspace contract: the branch-matched
[FLEXT root](https://github.com/flext-sh/flext/blob/0.12.0-dev/AGENTS.md)
(`../AGENTS.md` inside the workspace). This file holds only this package's facts.

**Package:** `flext_tap_oracle` · deps: `flext-core`, `flext-db-oracle`,
`flext-meltano`, `flext-observability`

## Overview

Singer **tap** (extractor) for Oracle Database. Thin driver over `flext-meltano`
(ADR-006), delegating connectivity to `flext-db-oracle`.

## Structure

```text
src/flext_tap_oracle/
├── api.py            # FlextTapOracleService(FlextMeltanoTapServiceBase)
├── tap.py            # discovery commands + catalog generation
├── streams.py rules.json
├── constants.py typings.py protocols.py models.py utilities.py   # AUTO-GENERATED facets
└── _utilities/
```

## Code Map

| Symbol                  | Kind  | Location | Role                              |
| ----------------------- | ----- | -------- | --------------------------------- |
| `FlextTapOracleService` | class | `api.py` | `FlextMeltanoTapServiceBase`      |
| discovery               | code  | `tap.py` | command-driven catalog generation |

## Conventions (specific to this package)

- Discovery is **command-driven** (not a minimal tap class); `rules.json` + `streams.py`
  define stream topology.
- Oracle settings are namespaced — `settings.DbOracle.*`.
- Config/settings canonical pattern: ADR-005 (SSOT) and ADR-024 (DI config contract).
- Codemod governance (ast-grep + make mod): ADR-014.

## Commands

```bash
make check
make test # tests/unit
```
