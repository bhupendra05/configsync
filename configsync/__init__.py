"""configsync — Diff .env / YAML / TOML configs across environments."""
from .syncer import diff_envs, ConfigDiff
__version__ = "0.1.0"
__all__ = ["diff_envs", "ConfigDiff"]
