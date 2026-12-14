# Add promotion probe consistency gate

<!-- daily-pr-task: promotion-probe-consistency-gate -->

A deployment should not promote a color based on a probe that observed a different release. This offline gate validates that blue/green probe evidence carries the same release identifier, a bounded status code, and a recent timezone-aware observation. It does not make network calls or switch traffic.

## Portfolio Value

Prevents a blue-green promotion from trusting stale or cross-release health evidence, making the alert and rollback boundary explicit.

## Validation

Run python3 -m unittest discover -s tests and confirm matching recent success probes pass while stale, duplicate, failed, or cross-release evidence fails.
