# === Stage 43: Настройки из окружения ===
# Project: TheaterProps
import os
from typing import Any, Dict


PROJECT_PREFIX = "THEATERPROPS_"


def _as_bool(value: str) -> bool:
    return value.strip().lower() in {"1", "true", "yes", "on"}


def _as_int(value: str, default: int = 0) -> int:
    try:
        return int(str(value).strip())
    except (TypeError, ValueError):
        return default


def load_settings() -> Dict[str, Any]:
    settings: Dict[str, Any] = {}

    prefix_keys = [
        key for key in os.environ if key.startswith(PROJECT_PREFIX)
    ]

    for key in prefix_keys:
        raw = os.environ[key]
        normalized = key[len(PROJECT_PREFIX):]

        if normalized in {"DEBUG", "ENABLE", "ACTIVE", "ON", "USE"}:
            settings[normalized] = _as_bool(raw)
        elif normalized in {"COUNT", "MAX", "MIN", "LIMIT", "SIZE", "PORT", "ID"}:
            settings[normalized] = _as_int(raw)
        else:
            settings[normalized] = raw.strip()

    return settings


def get_int(key: str, default: int = 0) -> int:
    value = load_settings().get(key)
    return _as_int(value, default)


def get_bool(key: str, default: bool = False) -> bool:
    value = load_settings().get(key)
    return _as_bool(value) if value is not None else default


def get_str(key: str, default: str = "") -> str:
    value = load_settings().get(key)
    return value if value is not None else default


if __name__ == "__main__":
    print("TheaterProps settings:", load_settings())
