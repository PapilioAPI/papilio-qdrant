from collections.abc import Mapping
from typing import cast


def differences(
    expected: Mapping[str, object], actual: Mapping[str, object], *, prefix: str = ""
) -> tuple[str, ...]:
    """Report declared values that differ, ignoring server-supplied defaults."""
    changed: list[str] = []
    for key, value in expected.items():
        path = f"{prefix}.{key}" if prefix else key
        current = actual.get(key)
        if isinstance(value, Mapping) and isinstance(current, Mapping):
            typed_value = cast(Mapping[str, object], value)
            typed_current = cast(Mapping[str, object], current)
            changes = differences(typed_value, typed_current, prefix=path)
            changed.extend(changes)
        elif key not in actual or value != current:
            changed.append(path)
    return tuple(changed)
