# Changelog

All notable changes to this project are documented in this file.

The project follows Semantic Versioning for public release snapshots. Policy
helpers and evidence schemas remain experimental unless their documentation
states otherwise.

## [Unreleased]

### Security

- Rollback command metadata now accepts only bounded release identifiers, keeping
  whitespace and shell-like values out of downstream deployment inputs.

## [0.3.0] - 2026-11-05

### Added

- Offline contracts for Compose service resource limits, health endpoints and
  responses, health-check timing, dependency restart propagation, and proxy
  cache-bypass behavior.

### Changed

- GitHub Actions now run on Ubuntu 26.04, pin first-party actions to immutable
  commit SHAs, and declare read-only validation permissions explicitly.
- Daily portfolio automation runs once at 08:00 Asia/Tehran and preserves the
  repository's configured Git attribution.

### Fixed

- A failed public smoke test after traffic promotion restores the previous
  upstream before the deployment command exits; the failed candidate remains
  available for diagnosis.

### Security

- Workflow dependencies are pinned to reviewed commits, reducing exposure to
  mutable action tags.

### Compatibility

- Python 3.10 or newer remains required, and the existing Python module,
  installed CLI, and Bash deployment entry points remain supported.
- The new contracts are additive, operate offline, and require no persisted
  data or deployment-configuration migration.

## [0.2.0] - 2026-09-18

### Added

- Promotion-resume validation in the Python deployment CLI, with structured
  checkpoint decisions for pipeline integration.
- Release controls for immutable image identity, artifact provenance and age,
  platform compatibility, SBOM and signature evidence, configuration
  fingerprints, and rendered Compose provenance.
- Promotion evidence contracts covering readiness, health budgets and quorum,
  observation ordering, soak windows, approval, checkpoints, transition
  journals, runtime identity, restart stability, and rollback decisions.
- Safety policies for concurrent deployments, lock leases, retry identity,
  cancellation, resource headroom, service dependencies, network and volume
  isolation, listener ownership, traffic drain, and Nginx worker drain.
- Migration controls for expand-contract sequencing, backup evidence,
  compatibility, execution evidence, data compatibility, and rollback plans.
- Operational controls for credential redaction, log correlation, dependency
  health, database connection budgets, recovery budgets, and rollback
  execution evidence.

### Changed

- Daily portfolio automation validates backlog inputs and generated paths,
  isolates validation in a temporary worktree, and requires successful PR
  checks before auto-merge.
- GitHub Actions dependencies were upgraded to their Node 24-compatible major
  versions.

### Fixed

- Container readiness rejects stopped candidates and the CLI starts reliably
  through both module and installed-script entry points.
- Rollback execution evidence now fails closed on malformed, stale, future,
  mismatched, or unsuccessful observations.
- Automated commits preserve the configured Git attribution.

### Security

- Deployment evidence is bound to the approved environment, release identity,
  and immutable image digest.
- Generated output destinations reject traversal and repository-control paths.
- Secret references and credential-redaction evidence are validated without
  storing production credentials in the repository.

### Compatibility

- The package and CLI require Python 3.10 or newer.
- Existing Bash and Python deployment commands remain available.
- No persisted-data migration is required, but adopters must review the new
  evidence gates before making them mandatory in an existing pipeline.

[0.3.0]: https://github.com/AliZahiri/gitlab-ci-compose-zero-downtime/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/AliZahiri/gitlab-ci-compose-zero-downtime/compare/v0.1.0...v0.2.0
