from __future__ import annotations
import os, re
from dataclasses import dataclass, field
from pathlib import Path

@dataclass
class ConfigDiff:
    only_in_a: dict[str, str] = field(default_factory=dict)
    only_in_b: dict[str, str] = field(default_factory=dict)
    value_differs: dict[str, tuple[str, str]] = field(default_factory=dict)

    def __str__(self):
        lines = []
        if self.only_in_a:
            lines.append(f"  Only in A ({len(self.only_in_a)}):")
            for k in sorted(self.only_in_a): lines.append(f"    - {k}={self.only_in_a[k][:40]}")
        if self.only_in_b:
            lines.append(f"  Only in B ({len(self.only_in_b)}):")
            for k in sorted(self.only_in_b): lines.append(f"    + {k}={self.only_in_b[k][:40]}")
        if self.value_differs:
            lines.append(f"  Value differs ({len(self.value_differs)}):")
            for k, (a, b) in sorted(self.value_differs.items()):
                lines.append(f"    ~ {k}: '{a[:30]}' → '{b[:30]}'")
        if not lines:
            return "configsync: environments are in sync ✓"
        return "configsync drift detected:\n" + "\n".join(lines)

    @property
    def is_synced(self) -> bool:
        return not (self.only_in_a or self.only_in_b or self.value_differs)

def _parse_env_file(path: str | Path) -> dict[str, str]:
    result = {}
    for line in Path(path).read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"): continue
        if "=" in line:
            k, _, v = line.partition("=")
            result[k.strip()] = v.strip().strip('"').strip("'")
    return result

def _parse_env_dict(d: dict) -> dict[str, str]:
    return {str(k): str(v) for k, v in d.items()}

def diff_envs(
    a: str | Path | dict,
    b: str | Path | dict,
    ignore_keys: list[str] | None = None,
    ignore_values: bool = False,
    print_report: bool = True,
) -> ConfigDiff:
    """
    Diff two environment configs. Accepts .env file paths or dicts.

    ::

        from configsync import diff_envs

        diff = diff_envs(".env.staging", ".env.production")
        print(diff)
        # configsync drift detected:
        #   Only in staging (2):  DEBUG=true, LOG_LEVEL=debug
        #   Value differs (1):    DATABASE_URL: 'postgres://...' → 'postgres://...'

        diff.is_synced  # False
    """
    load = lambda x: _parse_env_file(x) if isinstance(x, (str, Path)) else _parse_env_dict(x)
    map_a, map_b = load(a), load(b)
    ignore = set(ignore_keys or [])
    
    diff = ConfigDiff()
    all_keys = (set(map_a) | set(map_b)) - ignore
    for k in all_keys:
        if k in map_a and k not in map_b:
            diff.only_in_a[k] = map_a[k]
        elif k in map_b and k not in map_a:
            diff.only_in_b[k] = map_b[k]
        elif not ignore_values and map_a[k] != map_b[k]:
            diff.value_differs[k] = (map_a[k], map_b[k])
    
    if print_report:
        print(diff)
    return diff
