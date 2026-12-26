# Add rollback command safety contract

<!-- daily-pr-task: rollback-command-safety-contract -->

Rollback metadata should identify a release and target color without turning an
unreviewed shell string into deployment input. This offline contract requires an
explicit blue/green target, a bounded release identifier of at most 128 ASCII
letters, digits, dots, hyphens, or underscores, approval evidence, and a dry-run
flag. It does not execute commands or change traffic.

## Portfolio Value

Makes rollback readiness reviewable and keeps the automation boundary deterministic before any traffic-changing command can be considered.

## Validation

Run python3 -m unittest discover -s tests and confirm approved dry-run blue/green
commands pass while unapproved, live, invalid, duplicate, whitespace-containing,
shell-like, or overlong release identifiers fail.
