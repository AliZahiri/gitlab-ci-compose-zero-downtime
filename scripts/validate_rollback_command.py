from __future__ import annotations

import re


_RELEASE_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}\Z")

def rollback_command_violations(commands: object) -> tuple[str, ...]:
    if not isinstance(commands, list) or not commands:
        return ('rollback_commands_must_be_a_non_empty_list',)
    violations: list[str] = []
    seen: set[str] = set()
    for position, command in enumerate(commands):
        prefix = f'command_{position}'
        if not isinstance(command, dict):
            violations.append(f'{prefix}:command_must_be_an_object')
            continue
        release_id = command.get('release_id')
        if not isinstance(release_id, str) or not release_id.strip():
            violations.append(f'{prefix}:release_id_is_required')
        elif not _RELEASE_ID.fullmatch(release_id):
            violations.append(f'{prefix}:release_id_must_be_a_bounded_identifier')
        elif release_id in seen:
            violations.append(f'{prefix}:release_id_must_be_unique')
        else:
            seen.add(release_id)
        if command.get('target_color') not in {'blue', 'green'}:
            violations.append(f'{prefix}:target_color_must_be_blue_or_green')
        if command.get('approved') is not True:
            violations.append(f'{prefix}:rollback_must_be_approved')
        if command.get('dry_run') is not True:
            violations.append(f'{prefix}:rollback_must_be_dry_run_before_execution')
    return tuple(violations)
