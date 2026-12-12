<!-- AUTO-GENERATED FILE — regenerate through `make check` from the workspace root. -->
<!-- Source of truth: `<workspace-root>/docs/guides/security.md`; adjust that workspace source, never this member projection. -->
<!-- Projection digest: sha256:0d482ac2300ea25bcfad163479e9fbe886f2a8060cd254eb0040fa1abee7f660; a hand edit fails make check. -->

# flext-tap-oracle - Security Guide

> Project profile: `flext-tap-oracle`

<!-- TOC START -->

- [Dependabot vulnerability governance](#dependabot-vulnerability-governance)

<!-- TOC END -->

Security practices are governed by project-specific policies and central architecture
ADRs.

Primary references:

- `docs/architecture/adr/README.md`
- `docs/architecture/baseline-v0.13.0.md`
- `docs/reports/dependabot-alerts-2026-06-24.md`

## Dependabot vulnerability governance

- The official security alert inventory is at:
  - `docs/reports/dependabot-alerts-2026-06-24.md`
- The current plan covers three fronts:
  - inventory alerts by severity and package,
  - group remediations into waves (critical/high first),
  - expand Dependabot to track Python modules with `pyproject.toml` in the monorepo.
- Security execution must record evidence per action (alert, fix commit, and closure
  status) in the bead tracker, without closing without a trail.
