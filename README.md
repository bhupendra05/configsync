# configsync

> **Diff .env configs across environments. Find staging/prod drift instantly**

[![Python](https://img.shields.io/badge/python-3.10+-blue)](https://www.python.org)
[![PyPI](https://img.shields.io/pypi/v/configsync)](https://pypi.org/project/configsync)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

## Install

```bash
pip install configsync
```

## The problem

Your `.env.staging` has 47 variables. Your `.env.production` has 51. Nobody knows which 4 are different. A deploy fails because `REDIS_URL` exists in prod but not staging.

## Usage

```python
from configsync import diff_envs

diff = diff_envs(".env.staging", ".env.production")

# configsync drift detected:
#   Only in staging (2):  DEBUG=true, LOG_LEVEL=debug
#   Only in production (1): SENTRY_DSN=https://...
#   Value differs (1):    DATABASE_URL: 'postgres://staging-...' → 'postgres://prod-...'
```

### In CI

```bash
pip install configsync
python -c "
from configsync import diff_envs
diff = diff_envs('.env.example', '.env.production', ignore_keys=['SECRET_KEY'])
assert diff.is_synced, str(diff)
"
```

### Compare dicts

```python
diff_envs(
    {"HOST": "localhost", "PORT": "5432"},
    {"HOST": "prod-host",  "PORT": "5432"},
)
# Value differs (1): HOST: 'localhost' → 'prod-host'
```

## Architecture

```
configsync/
├── configsync/
│   ├── __init__.py   # public API
│   └── *.py          # core implementation
└── tests/
    └── test_*.py     # 4 passed — no API key needed
```

## License

MIT © [bhupendra05](https://github.com/bhupendra05)

---

*Part of the [bhupendra05 developer tools collection](https://github.com/bhupendra05)*
