from __future__ import annotations

from datetime import datetime


def _time(value: object) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        parsed = datetime.fromisoformat(value.replace('Z', '+00:00'))
    except ValueError:
        return None
    return parsed if parsed.tzinfo is not None and parsed.utcoffset() is not None else None


def promotion_probe_consistency_violations(probes: object, *, expected_release: str, now: datetime, maximum_age_seconds: int = 300) -> tuple[str, ...]:
    if not expected_release.strip() or now.tzinfo is None or now.utcoffset() is None or not isinstance(maximum_age_seconds, int) or isinstance(maximum_age_seconds, bool) or maximum_age_seconds < 1:
        raise ValueError('invalid promotion probe policy')
    if not isinstance(probes, list) or not probes:
        return ('probes_must_be_a_non_empty_list',)
    violations: list[str] = []
    seen: set[str] = set()
    for position, probe in enumerate(probes):
        prefix = f'probe_{position}'
        if not isinstance(probe, dict):
            violations.append(f'{prefix}:probe_must_be_an_object')
            continue
        color = probe.get('color')
        if color not in {'blue', 'green'}:
            violations.append(f'{prefix}:color_must_be_blue_or_green')
        elif color in seen:
            violations.append(f'{prefix}:color_must_be_unique')
        else:
            seen.add(color)
        if probe.get('release_id') != expected_release:
            violations.append(f'{prefix}:release_id_must_match_expected_release')
        status = probe.get('status_code')
        if not isinstance(status, int) or isinstance(status, bool) or not 200 <= status < 300:
            violations.append(f'{prefix}:status_code_must_be_success')
        observed_at = _time(probe.get('observed_at'))
        if observed_at is None or not 0 <= (now - observed_at).total_seconds() <= maximum_age_seconds:
            violations.append(f'{prefix}:observation_is_invalid_stale_or_future_dated')
    return tuple(violations)
